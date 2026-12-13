"""Write evaluation/usage_report.md from the usage log of the full scored run.

python3 code/evaluation/usage.py --log code/runs/scored_usage.jsonl --requests 500
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = {"plan": "planner (one call per request)", "judge": "evaluator judge (one call per request)", "media": "creative description (one-off, cached)"}


def summarize(path):
    agg = defaultdict(lambda: {"calls": 0, "in": 0, "cache_read": 0, "cache_write": 0, "out": 0, "cost": 0.0})
    for line in open(path):
        r = json.loads(line)
        step = r["tag"].split(":")[0]
        for model, u in r["models"].items():
            a = agg[(step, model)]
            a["calls"] += 1
            a["in"] += u["inputTokens"] or 0
            a["cache_read"] += u["cacheReadInputTokens"] or 0
            a["cache_write"] += u["cacheCreationInputTokens"] or 0
            a["out"] += u["outputTokens"] or 0
            a["cost"] += u["costUSD"] or 0
    return agg


def table(agg, n):
    rows = ["| Step | Provider / model | Calls | Input tokens (incl. cache) | Output tokens | Total tokens | Est. cost USD |",
            "| --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    tot = {"calls": 0, "inp": 0, "out": 0, "cost": 0.0}
    for (step, model), a in sorted(agg.items()):
        inp = a["in"] + a["cache_read"] + a["cache_write"]
        rows.append(f"| {STEP.get(step, step)} | Anthropic / {model} | {a['calls']} | {inp:,} | {a['out']:,} | {inp + a['out']:,} | {a['cost']:.2f} |")
        tot["calls"] += a["calls"]; tot["inp"] += inp; tot["out"] += a["out"]; tot["cost"] += a["cost"]
    rows.append(f"| **Total** | | {tot['calls']} | {tot['inp']:,} | {tot['out']:,} | {tot['inp'] + tot['out']:,} | {tot['cost']:.2f} |")
    rows.append("")
    rows.append(f"Per request ({n} requests): {(tot['inp'] + tot['out']) / n:,.0f} tokens, ${tot['cost'] / n:.4f}.")
    return rows, tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default=str(HERE.parent / "runs" / "scored_usage.jsonl"))
    ap.add_argument("--media-log", default=str(HERE.parent / "runs" / "media_usage.jsonl"))
    ap.add_argument("--requests", type=int, default=500)
    a = ap.parse_args()
    lines = ["# Token usage and cost report", "",
             "Run: the full scored run over `dataset/marketing_requests.csv` that produced the submitted `output.csv`, plus the evaluator run over it.",
             "Models are called through the Claude Code CLI (`claude -p --output-format json`), which reports tokens and list-price cost per call; "
             "these figures are summed from that log. Input tokens include prompt-cache reads and writes.",
             "The log covers everything spent to produce the submitted file: the planner run was interrupted once and resumed "
             "(finished cases were reused from their traces), one case was redone after a JSON parse fix, four cases were redone after "
             "post-cutoff citations were filtered, and the evaluator judge ran twice (before and after that fix).", "",
             "## Scored run", ""]
    rows, _ = table(summarize(a.log), a.requests)
    lines += rows
    if Path(a.media_log).exists():
        lines += ["", "## One-off creative descriptions (cached in `media/descriptions.json`, reused by every run)", ""]
        mrows, _ = table(summarize(a.media_log), a.requests)
        lines += mrows[:-1] + ["Amortized over the requests above; not repeated on later runs."]
    (HERE / "usage_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
