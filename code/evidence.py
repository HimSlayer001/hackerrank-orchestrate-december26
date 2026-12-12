"""Turn raw records into per (ad, scope) metrics for one request, cut off at as_of."""
import tools


def _f(x):
    return float(x) if x not in (None, "") else None


def _ok(value, op, limit):
    if value is None:
        return None
    return value <= limit if op == "<=" else value >= limit


def cell_metrics(req, scope, ad_id, dels):
    """Pool every delivery of one ad in one scope. Returns the metric cell plus the record ids behind it."""
    as_of, event, metric = req["as_of"], req["success_event"], req["secondary_metric"]
    spend = sum(d["spend_usd"] for d in dels)
    outs, pend_out, sec_n, sec_d, pend_sec, refs, other_events = 0, [], 0, 0, [], [], set()
    have_out = have_sec = False
    for d in dels:
        refs.append(d["delivery_id"])
        o = tools.outcomes(d["delivery_id"], as_of)
        other_events |= {k for k, v in o.items() if v["stage"] == "outcome" and k != event}
        r = o.get(event)
        if r:
            refs.append(r["report_id"])
            if r["count"] is None:
                pend_out.append(r["settles_on"])
            else:
                outs += r["count"]
                have_out = True
        s = tools.secondaries(d["delivery_id"], as_of).get(metric)
        if s:
            refs.append(s["report_id"])
            if s["numerator"] is None:
                pend_sec.append(s["settles_on"])
            else:
                sec_n += s["numerator"]
                sec_d += s["denominator"]
                have_sec = True
    # A pooled value is only settled when every delivery in the pool has settled.
    p_status = "pending" if pend_out else ("confirmed" if have_out else "unavailable")
    s_status = "pending" if pend_sec else ("confirmed" if have_sec and sec_d else "unavailable")
    cpo = round(spend / outs, 2) if p_status == "confirmed" and outs else None
    rate = round(100 * sec_n / sec_d, 2) if s_status == "confirmed" else None
    op, limit = req["secondary_operator"], _f(req["secondary_limit_pct"])
    return {
        "ad_variant_id": ad_id, "scope_id": scope["scope_id"], "spend_usd": round(spend, 2),
        "qualifying_outcomes": outs if p_status == "confirmed" else None,
        "cost_per_outcome": cpo, "primary_status": p_status if (cpo is not None or p_status != "confirmed") else "unavailable",
        "secondary_numerator": sec_n if s_status == "confirmed" else None, "secondary_denominator": sec_d or None,
        "secondary_value": rate, "secondary_status": s_status, "meets_limit": _ok(rate, op, limit),
        "pending_until": sorted(pend_out + pend_sec)[-1] if pend_out or pend_sec else None,
        "other_outcome_events": sorted(other_events), "refs": refs,
    }


def build(req):
    """Everything the planner may need for one request."""
    as_of, cid = req["as_of"], req["campaign_id"]
    ev = {"request": req, "brief": tools.get_brief(cid), "scopes": [], "cells": [], "ads": {}, "limits": [],
          "ab_tests": {}, "video_segments": [], "peer_ads": tools.peer_ads(cid)}
    for s in tools.get_scopes(req["case_id"]):
        ev["scopes"].append(s)
        dels = tools.deliveries(s["scope_id"], as_of)
        by_ad = {}
        for d in dels:
            by_ad.setdefault(d["ad_id"], []).append(d)
            for arm in tools.ab_arms(d["delivery_id"], as_of):
                ev["ab_tests"].setdefault(arm["comparison_id"], {})[(arm["arm_id"], d["delivery_id"])] = {**arm, "ad_id": d["ad_id"], "scope_id": s["scope_id"]}
            for seg in tools.video_segments(d["delivery_id"], as_of):
                ev["video_segments"].append({**seg, "ad_id": d["ad_id"], "scope_id": s["scope_id"]})
        for ad_id, ds in by_ad.items():
            ev["ads"].setdefault(ad_id, tools.get_ad(ad_id))
            ev["cells"].append({**cell_metrics(req, s, ad_id, ds), "deliveries": ds})
        for lim in tools.ad_limits(s["scope_id"], as_of).values():
            ev["limits"].append(lim)
    return ev
