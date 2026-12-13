"""Campaign agent: gather evidence with tools, let the model plan, verify the plan against hard limits, write the row."""
import json
import re
from pathlib import Path

import evidence
import llm
import planner
import tools

HERE = Path(__file__).resolve().parent
SYSTEM = (HERE / "prompts" / "planner_system.md").read_text(encoding="utf-8")
MEDIA = json.loads((HERE / "media" / "descriptions.json").read_text()) if (HERE / "media" / "descriptions.json").exists() else {}
ID_RE = re.compile(r"\b(?:ad|delivery|scope|ab-test|outcome-report|secondary-report|ad-limit|video-segment)_\d+\b")


def _after_cutoff(sid, as_of):
    """A report the model cited that was published after the cutoff: never evidence for today's plan."""
    for table, key in (("outcome_reports", "report_id"), ("secondary_reports", "report_id"), ("ad_limits", "limit_id")):
        r = tools.q(table, f"select reported_on from {table} where {key}=?", (sid,))
        if r:
            return r[0]["reported_on"] > as_of
    return False


def _num(x):
    x = round(float(x), 2)
    return int(x) if x == int(x) else x


def _ad_view(ad):
    if not ad:
        return None
    return {k: ad[k] for k in ("ad_id", "campaign_id", "ad_source", "brand", "cta", "ad_copy", "media_path")} | {
        "media_description": MEDIA.get(ad["media_path"])}


def _delivery_view(d, as_of):
    o = tools.outcomes(d["delivery_id"], as_of)
    s = tools.secondaries(d["delivery_id"], as_of)
    return {**{k: d[k] for k in ("delivery_id", "scope_id", "ad_id", "delivery_date", "impressions", "clicks", "interactions", "video_starts", "spend_usd")},
            "outcome_reports": [{k: r[k] for k in ("report_id", "event", "stage", "count", "reported_on", "settles_on", "measurement_definition")} for r in o.values()],
            "secondary_reports": [{k: r[k] for k in ("report_id", "metric", "numerator", "denominator", "window_days", "reported_on", "settles_on")} for r in s.values()],
            "reports_after_cutoff": tools.future_reports(d["delivery_id"], as_of)}


def _referenced(req, ev):
    """Records the question names that sit outside the case scopes (e.g. a reference extract)."""
    known = {d["delivery_id"] for c in ev["cells"] for d in c["deliveries"]}
    out = []
    peer_dels = [d["delivery_id"] for a in ev["peer_ads"]
                 for d in tools.q("delivery_report", "select delivery_id from delivery_report where ad_id=? and delivery_date<=?", (a["ad_id"], req["as_of"]))]
    for rid in sorted(set(ID_RE.findall(req["question"])) | set(peer_dels)):
        if rid.startswith("delivery_") and rid not in known:
            for d in tools.q("delivery_report", "select * from delivery_report where delivery_id=?", (rid,)):
                scope = tools.q("case_scopes", "select * from case_scopes where scope_id=?", (d["scope_id"],))
                out.append({"delivery": _delivery_view(d, req["as_of"]), "scope": scope[0] if scope else None,
                            "ad": _ad_view(tools.get_ad(d["ad_id"])),
                            "video_segments": tools.video_segments(rid, req["as_of"])})
        if rid.startswith("ad_") and rid not in ev["ads"]:
            out.append({"ad": _ad_view(tools.get_ad(rid))})
    return out


def pack(req, ev, base_allocs, base_left):
    as_of = req["as_of"]
    cells = [{k: v for k, v in c.items() if k not in ("deliveries", "refs")} for c in ev["cells"]]
    return {
        "request": req,
        "campaign_brief": ev["brief"],
        "scopes": ev["scopes"],
        "metric_cells_pooled_by_ad_and_scope": cells,
        "deliveries": [_delivery_view(d, as_of) for c in ev["cells"] for d in c["deliveries"]],
        "ad_limits_published_by_cutoff": ev["limits"],
        "ab_test_arms": [a for t in ev["ab_tests"].values() for a in t.values()],
        "video_segments": ev["video_segments"],
        "ads": [_ad_view(a) for a in ev["ads"].values()],
        "peer_ads": [_ad_view(a) for a in ev["peer_ads"]],
        "records_named_in_question": _referenced(req, ev),
        "baseline_plan": {"allocations": base_allocs, "unallocated_budget_usd": base_left,
                          "rule": "cheapest confirmed cost per outcome that meets the secondary limit, per eligible scope, within scope caps and the latest ad limit"},
    }


def verify_allocations(allocs, req, ev):
    """Hard limits no plan may break. Returns a list of problems (empty = ok)."""
    problems = []
    budget = float(req["budget_usd"])
    scopes = {s["scope_id"]: s for s in ev["scopes"]}
    limits = {(l["scope_id"], l["ad_id"]): l for l in ev["limits"]}
    cells = {(c["ad_variant_id"], c["scope_id"]): c for c in ev["cells"]}
    per_scope = {}
    for a in allocs:
        ad, sid, amt = a["ad_variant_id"], a["scope"]["scope_id"], a["allocation_usd"]
        s, ad_row, cell = scopes.get(sid), ev["ads"].get(ad) or tools.get_ad(ad), cells.get((ad, sid))
        if not isinstance(amt, (int, float)) or amt <= 0:
            problems.append(f"{ad}/{sid}: amount {amt} not positive")
            continue
        if not s or not s["eligible"]:
            problems.append(f"{sid} is not an eligible scope for this case")
        if not ad_row or ad_row["ad_source"] != "campaign" or ad_row["campaign_id"] != req["campaign_id"]:
            problems.append(f"{ad} is not a campaign ad for {req['campaign_id']}")
        if not cell or cell["meets_limit"] is not True or cell["primary_status"] != "confirmed":
            problems.append(f"{ad}/{sid} lacks a confirmed primary result that meets the secondary limit")
        lim = limits.get((sid, ad))
        if lim and lim["max_spend_usd"] is not None and amt > lim["max_spend_usd"] + 1e-9:
            problems.append(f"{ad}/{sid}: {amt} exceeds ad limit {lim['limit_id']} of {lim['max_spend_usd']}")
        per_scope[sid] = per_scope.get(sid, 0) + amt
    for sid, tot in per_scope.items():
        cap = scopes.get(sid, {}).get("max_spend_usd")
        if cap is not None and tot > cap + 1e-9:
            problems.append(f"{sid}: total {tot} exceeds scope cap {cap}")
    if sum(per_scope.values()) > budget + 1e-9:
        problems.append(f"total {sum(per_scope.values())} exceeds budget {budget}")
    return problems


def decision_metrics(req, ev, unit_values):
    """Every campaign ad with results in an eligible scope, with primary and secondary status."""
    obj, out = req["objective"], []
    limit = float(req["secondary_limit_pct"]) if req["secondary_limit_pct"] else None
    scopes = {s["scope_id"]: s for s in ev["scopes"]}
    default_value = (float(req["outcome_value_usd"] or 0) - float(req["incentive_cost_usd"] or 0)) if req["outcome_value_usd"] else None
    for c in ev["cells"]:
        ad = ev["ads"].get(c["ad_variant_id"])
        if not scopes[c["scope_id"]]["eligible"] or not ad or ad["ad_source"] != "campaign":
            continue
        n, status = c["qualifying_outcomes"], c["primary_status"]
        if obj == "cost_per_outcome":
            prim = {"name": "cost_per_outcome", "value": c["cost_per_outcome"], "unit": "USD"}
        elif obj == "max_confirmed_outcomes":
            prim = {"name": "max_confirmed_outcomes", "value": n, "unit": "count"}
        else:
            v = unit_values.get(c["ad_variant_id"], default_value)
            prim = {"name": "net_value", "value": round(n * v - c["spend_usd"], 2) if n is not None and v is not None else None, "unit": "USD"}
        if prim["value"] is None and status == "confirmed":
            status = "unavailable"
        prim["status"] = status
        out.append({"ad_variant_id": c["ad_variant_id"], "scope": {"scope_id": c["scope_id"]}, "spend_usd": c["spend_usd"],
                    "qualifying_outcomes": n, "primary": prim,
                    "secondary": {"name": req["secondary_metric"], "value": c["secondary_value"], "unit": "percent",
                                  "status": c["secondary_status"], "operator": req["secondary_operator"], "limit": limit,
                                  "meets_limit": c["meets_limit"]}})
    return out


def base_refs(req, ev, allocs):
    """Citations for the request, the scopes and the reports behind each metric; delivery rows for funded ads."""
    refs = [{"source_id": req["case_id"], "detail": f"Budget ${float(req['budget_usd']):g}, objective {req['objective']}, "
             f"{req['secondary_metric']} {req['secondary_operator']} {req['secondary_limit_pct']}%, cutoff {req['as_of']}."}]
    funded = {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in allocs}
    for s in ev["scopes"]:
        if not s["eligible"]:
            refs.append({"source_id": s["scope_id"], "detail": f"{s['region'] or s['country']} ({s['audience']}, {s['channel']}) is not eligible for this booking."})
        else:
            refs.append({"source_id": s["scope_id"], "detail": f"Eligible placement in {s['region'] or s['country']}. Spend cap ${s['max_spend_usd']:g}."
                         if s["max_spend_usd"] is not None else f"Eligible placement in {s['region'] or s['country']}."})
    for c in ev["cells"]:
        ad = ev["ads"].get(c["ad_variant_id"])
        if not ad or ad["ad_source"] != "campaign":
            continue
        for d in c["deliveries"]:
            o = tools.outcomes(d["delivery_id"], req["as_of"]).get(req["success_event"])
            s = tools.secondaries(d["delivery_id"], req["as_of"]).get(req["secondary_metric"])
            if o:
                refs.append({"source_id": o["report_id"], "detail": f"{c['ad_variant_id']} in {c['scope_id']}: "
                             + (f"{o['count']} qualifying outcomes on ${d['spend_usd']:g} spend." if o["count"] is not None else f"outcome count pending until {o['settles_on']}.")})
            if s:
                refs.append({"source_id": s["report_id"], "detail": f"{c['ad_variant_id']} in {c['scope_id']}: "
                             + (f"{s['numerator']} of {s['denominator']} over {s['window_days']} days." if s["numerator"] is not None else f"pending, expected {s['settles_on']}.")})
            if (c["ad_variant_id"], c["scope_id"]) in funded:
                refs.append({"source_id": d["delivery_id"], "detail": f"{d['ad_id']} ran on {d['delivery_date']}: ${d['spend_usd']:g} spent, {d['impressions']} impressions, {d['clicks']} clicks."})
    for l in ev["limits"]:
        if (l["ad_id"], l["scope_id"]) in funded:
            cap = f"max ${l['max_spend_usd']:g}" if l["max_spend_usd"] is not None else f"{l['remaining_capacity']} outcomes of capacity"
            refs.append({"source_id": l["limit_id"], "detail": f"{l['ad_id']} in {l['scope_id']}: {cap}. {l['reason']}"})
    return refs


def run_case(req, trace_dir=None):
    ev = evidence.build(req)
    base_allocs, base_left = planner.baseline(ev)
    p = pack(req, ev, base_allocs, base_left)
    prompt = "Evidence pack for one request (JSON):\n" + json.dumps(p, default=str, ensure_ascii=False)
    trace = {"case_id": req["case_id"], "tools_called": ["get_request", "get_brief", "get_scopes", "deliveries", "outcomes",
             "secondaries", "ad_limits", "ab_arms", "video_segments", "get_ad", "peer_ads", "media_descriptions"],
             "baseline": {"allocations": base_allocs, "unallocated": base_left}}
    try:
        reply = llm.call(prompt, SYSTEM, model="sonnet", tag=f"plan:{req['case_id']}")
        plan = llm.parse_json(reply)
        trace["model_plan"] = plan
    except Exception as e:  # keep the run going; the baseline is always a valid plan
        plan, trace["model_error"] = {}, str(e)
    allocs = [{"ad_variant_id": a["ad_variant_id"], "scope": {"scope_id": a.get("scope_id") or a.get("scope", {}).get("scope_id")},
               "allocation_usd": _num(a["allocation_usd"])} for a in plan.get("allocations", []) if a.get("allocation_usd")]
    problems = verify_allocations(allocs, req, ev) if "allocations" in plan else ["model returned no allocations"]
    trace["verifier_problems"] = problems
    if problems:
        allocs = base_allocs
    trace["final_source"] = "baseline" if problems else "model"
    left = round(float(req["budget_usd"]) - sum(a["allocation_usd"] for a in allocs), 2)
    unit_values = {k: float(v) for k, v in (plan.get("unit_values") or {}).items() if v is not None}
    refs = base_refs(req, ev, allocs)
    seen = {r["source_id"] for r in refs}
    refs += [r for r in plan.get("extra_evidence_refs", []) if isinstance(r, dict) and r.get("source_id") not in seen
             and not _after_cutoff(str(r.get("source_id")), req["as_of"])]
    row = {
        "case_id": req["case_id"],
        "allocations_json": allocs,
        "unallocated_budget_usd": _num(left),
        "decision_metrics_json": decision_metrics(req, ev, unit_values),
        "creative_recommendations_json": [x for x in plan.get("creative_recommendations", []) if isinstance(x, dict)],
        "comparisons_json": [x for x in plan.get("comparisons", []) if isinstance(x, dict)],
        "evidence_refs_json": refs,
        "rationale": plan.get("rationale") or "Funded the cheapest ads that meet the secondary limit in each eligible scope, within caps.",
    }
    if trace_dir:
        Path(trace_dir).mkdir(parents=True, exist_ok=True)
        (Path(trace_dir) / f"{req['case_id']}.json").write_text(json.dumps({**trace, "row": row}, default=str, indent=1, ensure_ascii=False))
    return row
