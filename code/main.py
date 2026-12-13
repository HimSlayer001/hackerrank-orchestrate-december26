"""Run the campaign agent on every request and write output.csv.

python3 code/main.py                                   # 500 scored requests -> ./output.csv
python3 code/main.py --requests dataset/sample_marketing_requests.csv --out code/runs/sample_output.csv
"""
import argparse
import csv
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agent  # noqa: E402
import tools  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json", "creative_recommendations_json",
           "comparisons_json", "evidence_refs_json", "rationale"]


def to_csv_row(row):
    return {k: json.dumps(v, ensure_ascii=False, separators=(",", ":")) if k.endswith("_json") else v for k, v in row.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--requests", default=str(tools.DATA / "marketing_requests.csv"))
    ap.add_argument("--out", default=str(ROOT / "output.csv"))
    ap.add_argument("--traces", default=str(Path(__file__).resolve().parent / "runs" / "traces"))
    ap.add_argument("--cases", nargs="*", help="only these case ids")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    reqs = tools.load_requests(a.requests)
    if a.cases:
        reqs = [r for r in reqs if r["case_id"] in a.cases]

    def one(r):
        done = Path(a.traces) / f"{r['case_id']}.json"
        # Resume an interrupted run: a finished trace already holds the row.
        row = json.loads(done.read_text())["row"] if done.exists() else agent.run_case(r, a.traces)
        print(r["case_id"], "done", flush=True)
        return row

    with ThreadPoolExecutor(a.workers) as ex:
        rows = list(ex.map(one, reqs))
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(to_csv_row(r) for r in rows)
    print(f"wrote {len(rows)} rows to {a.out}")


if __name__ == "__main__":
    main()
