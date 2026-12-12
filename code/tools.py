"""Evidence tools: read-only queries over the dataset, always cut off at the request's as_of date."""
import csv
import re
import sqlite3
import threading
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "dataset"


_local = threading.local()


def _db(name):
    """One read-only connection per thread and database (sqlite connections are not thread-safe)."""
    conns = _local.__dict__.setdefault("conns", {})
    if name not in conns:
        conns[name] = sqlite3.connect(f"file:{DATA / name}.sqlite?mode=ro", uri=True)
        conns[name].row_factory = sqlite3.Row
    return conns[name]


def q(db, sql, args=()):
    return [dict(r) for r in _db(db).execute(sql, args)]


def load_requests(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


@lru_cache(None)
def brief_index():
    """campaign_id -> brief markdown. Briefs name their campaign id in the text."""
    out = {}
    for p in sorted((DATA / "campaign_briefs").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        m = re.search(r"campaign_\d+", text)
        if m:
            out[m.group()] = (p.stem, text)
    return out


def get_brief(campaign_id):
    return brief_index().get(campaign_id, (None, ""))[1]


def get_scopes(case_id):
    return q("case_scopes", "select * from case_scopes where case_id=? order by scope_id", (case_id,))


def get_ad(ad_id):
    rows = q("ads", "select * from ads where ad_id=?", (ad_id,))
    return rows[0] if rows else None


def deliveries(scope_id, as_of):
    return q("delivery_report", "select * from delivery_report where scope_id=? and delivery_date<=? order by delivery_date, delivery_id",
             (scope_id, as_of))


def latest_reports(db, table, key, delivery_id, as_of):
    """Latest snapshot per event/metric published by as_of."""
    rows = q(db, f"select * from {table} where delivery_id=? and reported_on<=? order by reported_on", (delivery_id, as_of))
    out = {}
    for r in rows:
        out[r[key]] = r
    return out


def outcomes(delivery_id, as_of):
    return latest_reports("outcome_reports", "outcome_reports", "event", delivery_id, as_of)


def secondaries(delivery_id, as_of):
    return latest_reports("secondary_reports", "secondary_reports", "metric", delivery_id, as_of)


def future_reports(delivery_id, as_of):
    """Reports published after the cutoff: only used to say what is still pending, never to decide."""
    a = q("outcome_reports", "select report_id, event as name, reported_on from outcome_reports where delivery_id=? and reported_on>?", (delivery_id, as_of))
    b = q("secondary_reports", "select report_id, metric as name, reported_on from secondary_reports where delivery_id=? and reported_on>?", (delivery_id, as_of))
    return a + b


def ad_limits(scope_id, as_of):
    rows = q("ad_limits", "select * from ad_limits where scope_id=? and reported_on<=? and effective_on<=? order by reported_on",
             (scope_id, as_of, as_of))
    out = {}
    for r in rows:  # latest limit per ad wins
        out[r["ad_id"]] = r
    return out


def ab_arms(delivery_id, as_of):
    return q("ab_tests", "select * from ab_tests where delivery_id=? and reported_on<=?", (delivery_id, as_of))


def ab_test(comparison_id, as_of):
    return q("ab_tests", "select * from ab_tests where comparison_id=? and reported_on<=? order by arm_id, delivery_id", (comparison_id, as_of))


def video_segments(delivery_id, as_of):
    return q("video_segment_metrics", "select * from video_segment_metrics where delivery_id=? and reported_on<=? order by segment_start_ms",
             (delivery_id, as_of))


def peer_ads(campaign_id):
    return q("ads", "select * from ads where campaign_id=? and ad_source='peer'", (campaign_id,))
