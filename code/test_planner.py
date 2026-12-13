"""Self-check without model calls: the baseline planner and the verifier agree with the 37 worked samples.

python3 code/test_planner.py
"""
import csv
import json

import agent
import evidence
import planner
import tools

reqs = {r["case_id"]: r for r in tools.load_requests(tools.DATA / "sample_marketing_requests.csv")}
for row in csv.DictReader(open(tools.DATA / "sample_output.csv", encoding="utf-8")):
    req = reqs[row["case_id"]]
    ev = evidence.build(req)
    allocs, left = planner.baseline(ev)
    expected = json.loads(row["allocations_json"])
    key = lambda xs: sorted((x["ad_variant_id"], x["scope"]["scope_id"], float(x["allocation_usd"])) for x in xs)
    assert key(allocs) == key(expected), (row["case_id"], allocs, expected)
    assert abs(left - float(row["unallocated_budget_usd"])) < 0.01, row["case_id"]
    assert agent.verify_allocations(expected, req, ev) == [], row["case_id"]
print(f"ok: baseline and verifier agree with all {len(reqs)} worked samples")
