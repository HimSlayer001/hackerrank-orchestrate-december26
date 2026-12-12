"""Evaluate a full agent run: deterministic checks on evidence, reasoning and decision, plus a model judge.

python3 code/evaluation/main.py                          # scored run: ./output.csv + code/runs/traces
python3 code/evaluation/main.py --requests dataset/sample_marketing_requests.csv --output code/runs/sample_output.csv \
    --traces code/runs/sample_traces --expected dataset/sample_output.csv --report code/runs/sample_evaluation.md
"""
import argparse
import csv
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import llm  # noqa: E402
import tools  # noqa: E402

ROOT = HERE.parent.parent
COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json", "creative_recommendations_json",
           "comparisons_json", "evidence_refs_json", "rationale"]
JUDGE = (HERE / "judge_system.md").read_text(encoding="utf-8")
REPORT_TABLES = {"outcome-report": ("outcome_reports", "report_id"), "secondary-report": ("secondary_reports", "report_id"),
                 "ad-limit": ("ad_limits", "limit_id"), "video-segment": ("video_segment_metrics", "segment_report_id")}
HARD = {"budget reconciles", "only eligible scopes funded", "scope caps respected",
        "funded ads have settled results within the secondary limit", "cited sources exist", "no evidence published after cutoff"}


def recompute(req, ad, scope_id):
    """Independent recomputation from raw tables (does not reuse the agent's evidence code)."""
    dels = tools.q("delivery_report", "select * from delivery_report where ad_id=? and scope_id=? and delivery_date<=?", (ad, scope_id, req["as_of"]))
    spend, outs, num, den, pending = 0.0, 0, 0, 0, False
    for d in dels:
        spend += d["spend_usd"]
        o = tools.q("outcome_reports", "select count from outcome_reports where delivery_id=? and event=? and reported_on<=? order by reported_on desc limit 1",
                    (d["delivery_id"], req["success_event"], req["as_of"]))
        s = tools.q("secondary_reports", "select numerator, denominator from secondary_reports where delivery_id=? and metric=? and reported_on<=? order by reported_on desc limit 1",
                    (d["delivery_id"], req["secondary_metric"], req["as_of"]))
        if not o or o[0]["count"] is None or not s or s[0]["numerator"] is None:
            pending = True
            continue
        outs += o[0]["count"]
        num, den = num + s[0]["numerator"], den + s[0]["denominator"]
    if pending or not dels or not outs or not den:
        return None
    rate = 100 * num / den
    lim = float(req["secondary_limit_pct"])
    return {"cpo": spend / outs, "rate": rate, "passes": rate <= lim + 1e-9 if req["secondary_operator"] == "<=" else rate >= lim - 1e-9}


def source_exists(sid, as_of):
    """(exists, published by cutoff) for a cited id."""
    prefix = sid.rsplit("_", 1)[0]
    if prefix in REPORT_TABLES:
        table, key = REPORT_TABLES[prefix]
        r = tools.q(table, f"select reported_on from {table} where {key}=?", (sid,))
        return (bool(r), bool(r) and r[0]["reported_on"] <= as_of)
    if prefix == "ab-test":
        r = tools.q("ab_tests", "select min(reported_on) d from ab_tests where comparison_id=?", (sid,))
        return (r[0]["d"] is not None, r[0]["d"] is not None and r[0]["d"] <= as_of)
    if prefix == "delivery":
        r = tools.q("delivery_report", "select delivery_date from delivery_report where delivery_id=?", (sid,))
        return (bool(r), bool(r) and r[0]["delivery_date"] <= as_of)
    if prefix == "scope":
        return (bool(tools.q("case_scopes", "select 1 from case_scopes where scope_id=?", (sid,))), True)
    if prefix == "ad":
        return (tools.get_ad(sid) is not None, True)
    return (sid.startswith("case_") or sid.startswith("campaign_") or sid.startswith("media/"), True)


def check_case(req, row, trace, expected=None):
    """Deterministic checks. Each check: (stage, name, ok, detail)."""
    out = []

    def add(stage, name, ok, detail=""):
        out.append((stage, name, bool(ok), detail))

    budget = float(req["budget_usd"])
    allocs = row["allocations_json"]
    scopes = {s["scope_id"]: s for s in tools.get_scopes(req["case_id"])}

    # Evidence
    add("evidence", "brief retrieved", tools.get_brief(req["campaign_id"]) != "", req["campaign_id"])
    refs = row["evidence_refs_json"]
    status = {r["source_id"]: source_exists(str(r.get("source_id")), req["as_of"]) for r in refs}
    bad = [s for s, (ok, _) in status.items() if not ok]
    late = [s for s, (ok, on_time) in status.items() if ok and not on_time]
    add("evidence", "cited sources exist", not bad, ", ".join(bad))
    add("evidence", "no evidence published after cutoff", not late, ", ".join(late))
    add("evidence", "every funded scope cited", all(a["scope"]["scope_id"] in status for a in allocs))

    # Reasoning
    mism = []
    for m in row["decision_metrics_json"]:
        rc = recompute(req, m["ad_variant_id"], m["scope"]["scope_id"])
        if rc and req["objective"] == "cost_per_outcome" and m["primary"]["value"] is not None and abs(rc["cpo"] - m["primary"]["value"]) > 0.02:
            mism.append(f"{m['ad_variant_id']}/{m['scope']['scope_id']} cpo {m['primary']['value']} vs {rc['cpo']:.2f}")
        if rc and m["secondary"]["meets_limit"] is not None and m["secondary"]["meets_limit"] != rc["passes"]:
            mism.append(f"{m['ad_variant_id']}/{m['scope']['scope_id']} limit check")
    add("reasoning", "metrics match independent recomputation", not mism, "; ".join(mism))
    analyzed = [c for c in row["comparisons_json"] if c.get("status") == "analyzed"]
    real = [c for c in analyzed if source_exists(c.get("comparison_id") or "", req["as_of"]) == (True, True)]
    add("reasoning", "analyzed comparisons are real and completed by cutoff", len(real) == len(analyzed))
    proposed = [c for c in row["comparisons_json"] if c.get("status") == "proposed"]
    add("reasoning", "proposed tests state arms, change, fixed items and decision rule",
        all(c.get("arms") and c.get("varied") and c.get("held_fixed") and c.get("decision_rule") for c in proposed))
    q = req["question"].lower()
    if proposed and any(k in q for k in ("per arm", " fee", "test price", "per-arm")):
        add("reasoning", "priced test reports cost and budget fit", all("estimated_cost_usd" in c and "fits_budget" in c for c in proposed))

    # Decision
    total = sum(a["allocation_usd"] for a in allocs)
    add("decision", "budget reconciles", abs(total + float(row["unallocated_budget_usd"]) - budget) < 0.01 and total <= budget + 1e-9,
        f"{total} + {row['unallocated_budget_usd']} vs {budget}")
    add("decision", "only eligible scopes funded", all(scopes.get(a["scope"]["scope_id"], {}).get("eligible") for a in allocs))
    per_scope = {}
    for a in allocs:
        per_scope[a["scope"]["scope_id"]] = per_scope.get(a["scope"]["scope_id"], 0) + a["allocation_usd"]
    add("decision", "scope caps respected",
        all(scopes[s]["max_spend_usd"] is None or v <= scopes[s]["max_spend_usd"] + 1e-9 for s, v in per_scope.items() if s in scopes))
    fails = [f"{a['ad_variant_id']}/{a['scope']['scope_id']}" for a in allocs
             if not (rc := recompute(req, a["ad_variant_id"], a["scope"]["scope_id"])) or not rc["passes"]]
    add("decision", "funded ads have settled results within the secondary limit", not fails, ", ".join(fails))
    add("decision", "agent verifier accepted the model plan", trace.get("final_source") == "model", "; ".join(trace.get("verifier_problems", [])))
    if expected is not None:
        exp = sorted((x["ad_variant_id"], x["scope"]["scope_id"], float(x["allocation_usd"])) for x in json.loads(expected["allocations_json"]))
        got = sorted((x["ad_variant_id"], x["scope"]["scope_id"], float(x["allocation_usd"])) for x in allocs)
        add("decision", "allocation matches worked sample", exp == got, f"expected {exp}, got {got}")
    return out


def judge(req, row, trace):
    """Model judge: does the written reasoning follow from the evidence the agent saw?"""
    scopes = [{k: s[k] for k in ("scope_id", "country", "region", "audience", "channel", "os", "language", "eligible", "max_spend_usd")}
              for s in tools.get_scopes(req["case_id"])]
    payload = {"request": req, "case_scopes": scopes, "plan": row, "baseline_plan": trace.get("baseline"),
               "verifier_problems": trace.get("verifier_problems")}
    try:
        reply = llm.call(json.dumps(payload, ensure_ascii=False, default=str), JUDGE, model="haiku", tag=f"judge:{req['case_id']}")
        return llm.parse_json(reply)
    except Exception as e:
        return {"verdict": "error", "reason": str(e)[:200]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", default=str(tools.DATA / "marketing_requests.csv"))
    ap.add_argument("--output", default=str(ROOT / "output.csv"))
    ap.add_argument("--traces", default=str(HERE.parent / "runs" / "traces"))
    ap.add_argument("--expected", help="worked plans to compare allocations against (samples only)")
    ap.add_argument("--report", default=str(HERE / "evaluation.md"))
    ap.add_argument("--no-judge", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    reqs = {r["case_id"]: r for r in tools.load_requests(a.requests)}
    rows = list(csv.DictReader(open(a.output, encoding="utf-8")))
    expected = {r["case_id"]: r for r in csv.DictReader(open(a.expected, encoding="utf-8"))} if a.expected else {}

    # File-level contract checks.
    header_ok = bool(rows) and list(rows[0].keys()) == COLUMNS
    ids = [r["case_id"] for r in rows]
    coverage_ok = sorted(ids) == sorted(reqs) and len(ids) == len(set(ids))
    for r in rows:
        for k in COLUMNS:
            if k.endswith("_json"):
                r[k] = json.loads(r[k])
                assert isinstance(r[k], list) and all(isinstance(x, dict) for x in r[k]), f"{r['case_id']} {k} must be an array of objects"

    def one(r):
        req = reqs[r["case_id"]]
        tp = Path(a.traces) / f"{r['case_id']}.json"
        trace = json.loads(tp.read_text()) if tp.exists() else {}
        checks = check_case(req, r, trace, expected.get(r["case_id"]))
        j = {"verdict": "skipped", "reason": ""} if a.no_judge else judge(req, r, trace)
        return r["case_id"], checks, j

    with ThreadPoolExecutor(a.workers) as ex:
        results = list(ex.map(one, rows))

    stats, body = {"pass": 0, "review": 0, "fail": 0}, []
    for cid, checks, j in sorted(results, key=lambda x: int(x[0].split("_")[1])):
        failed = [c for c in checks if not c[2]]
        verdict = "fail" if any(c[1] in HARD for c in failed) else ("review" if failed or j.get("verdict") not in ("pass", "skipped") else "pass")
        stats[verdict] += 1
        body += [f"## {cid}: {verdict}", ""]
        for stage in ("evidence", "reasoning", "decision"):
            cs = [c for c in checks if c[0] == stage]
            body.append(f"- {stage}: {sum(c[2] for c in cs)}/{len(cs)} checks pass"
                        + "".join(f"; FAILED {c[1]}" + (f" ({c[3]})" if c[3] else "") for c in cs if not c[2]))
        body += [f"- judge: {j.get('verdict')}: {j.get('reason', '')}", ""]
    match = [c for _, cs, _ in results for c in cs if c[1] == "allocation matches worked sample"]
    head = ["# Evaluation report", "",
            f"Run file: `{Path(a.output).name}`. Header matches contract: {header_ok}. Case coverage complete and unique: {coverage_ok} ({len(rows)} rows).", "",
            "Each case is checked in three stages. **Evidence**: brief retrieved, cited ids exist and were published by `as_of`, funded scopes cited. "
            "**Reasoning**: decision metrics match an independent recomputation from the raw tables, analyzed comparisons exist and completed by the cutoff, "
            "proposed tests name arms, change, fixed items and a decision rule (and cost and budget fit when the request prices the test). "
            "**Decision**: budget reconciles, only eligible scopes, scope caps, funded ads settled and within the secondary limit, and the agent's own verifier accepted the model plan. "
            "A model judge (Claude Haiku) then reads the request and plan and says whether the rationale, comparisons and creative claims follow from the evidence.", "",
            "Verdicts: **pass** = every check passes and the judge agrees; **review** = a soft issue (judge concern, or the agent fell back to its baseline); "
            "**fail** = a hard evidence or decision check failed.", "",
            f"Totals: {stats['pass']} pass, {stats['review']} review, {stats['fail']} fail."]
    if match:
        head.append(f"Allocation exact match against worked samples: {sum(c[2] for c in match)}/{len(match)}.")
    Path(a.report).write_text("\n".join(head + [""] + body) + "\n", encoding="utf-8")
    print("\n".join(head[-2:]))


if __name__ == "__main__":
    main()
