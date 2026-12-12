"""Deterministic baseline plan: fund the best limit-passing ad per eligible scope, cheapest first, within every cap."""
import math


def _cap(lim, cpo):
    caps = []
    if lim:
        caps.append(lim["max_spend_usd"])
        if lim["remaining_capacity"] is not None and cpo:
            caps.append(lim["remaining_capacity"] * cpo)
    caps = [c for c in caps if c is not None]
    return min(caps) if caps else math.inf


def candidates(ev):
    req = ev["request"]
    scopes = {s["scope_id"]: s for s in ev["scopes"]}
    limits = {(l["scope_id"], l["ad_id"]): l for l in ev["limits"]}
    out = []
    for c in ev["cells"]:
        s, ad = scopes[c["scope_id"]], ev["ads"].get(c["ad_variant_id"])
        if not s["eligible"] or not ad or ad["ad_source"] != "campaign" or ad["campaign_id"] != req["campaign_id"]:
            continue
        if c["primary_status"] != "confirmed" or c["meets_limit"] is not True:
            continue
        out.append({**c, "cap": _cap(limits.get((c["scope_id"], c["ad_variant_id"])), c["cost_per_outcome"])})
    return out


def baseline(ev):
    budget = float(ev["request"]["budget_usd"])
    cands = sorted(candidates(ev), key=lambda c: (c["cost_per_outcome"], c["scope_id"]))
    room = {s["scope_id"]: s["max_spend_usd"] if s["max_spend_usd"] is not None else math.inf for s in ev["scopes"]}
    allocs, left = [], budget
    for c in cands:  # cheapest first; a scope's leftover room goes to its next-best ad
        amt = math.floor(min(c["cap"], room[c["scope_id"]], left))
        if amt <= 0:
            continue
        allocs.append({"ad_variant_id": c["ad_variant_id"], "scope": {"scope_id": c["scope_id"]}, "allocation_usd": amt})
        room[c["scope_id"]] -= amt
        left -= amt
    return allocs, round(left, 2)
