#!/usr/bin/env python3
"""P3 standing literature watch -- OpenAlex lane (Q-73).

SECONDARY lane: catches journal-only work that never reaches arXiv, and
carries OA status per hit.

TOOLING RULES baked in (Q-68 / Q-70 lessons, STATE.md):
  * ALWAYS `filter=title_and_abstract.search:` -- the plain `search=`
    parameter is relevance-fuzzy and its counts are meaningless.
  * <= 3 conjuncts per expression (the boolean parser silently degrades to
    an empty set above ~4 with parenthesised disjunctions).
  * OpenAlex IP-blocks this box.  A 429 is HOUR-scale: staged 75/300/900 s
    cooldowns did NOT clear it (Q-70).  So on 429 this lane ABORTS
    immediately with exit 3 and tells you to run the Semantic Scholar
    fallback -- it does not sit in a retry loop.

Usage
    python scripts/p3_watch_openalex.py --outdir data/artifacts/q73
    python scripts/p3_watch_openalex.py --baseline <calibration-run>.json

Exit: 0 valid, 2 INVALID (green control failed), 3 BLOCKED (run the
Semantic Scholar lane instead: scripts/p3_watch_scholar.py).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

import p3_watch_common as C

BASE = "https://api.openalex.org/works"
MAIL = "filipmasarik04@gmail.com"          # OpenAlex polite pool
SINCE = "2015-01-01"                       # corpus is century-deep; window it
SPACING = 1.5
SOURCE = "openalex"


def fetch(expr: str, newest: int = 5, since: str = SINCE):
    """Return (count, [newest]) or ('BLOCKED', []) on 429."""
    f = f"title_and_abstract.search:{expr},from_publication_date:{since}"
    p = {"filter": f, "per_page": max(1, newest),
         "sort": "publication_date:desc", "mailto": MAIL}
    url = BASE + "?" + urllib.parse.urlencode(p)
    try:
        d = json.loads(urllib.request.urlopen(url, timeout=60).read())
    except Exception as e:                           # noqa: BLE001
        if "429" in str(e):
            return "BLOCKED", []
        return f"ERR {e}", []
    items = []
    for w in (d.get("results") or [])[:newest]:
        loc = w.get("best_oa_location") or {}
        items.append({
            "id": (w.get("doi") or w.get("id") or "").replace(
                "https://doi.org/", ""),
            "title": (w.get("title") or "")[:200],
            "date": w.get("publication_date"),
            "oa_status": (w.get("open_access") or {}).get("oa_status"),
            "oa_url": loc.get("pdf_url") or loc.get("landing_page_url"),
            "cited_by": w.get("cited_by_count"),
        })
    return d.get("meta", {}).get("count"), items


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=C.DEFAULT_OUTDIR)
    ap.add_argument("--config", default=C.CONFIG)
    ap.add_argument("--newest", type=int, default=5)
    ap.add_argument("--since", default=SINCE)
    ap.add_argument("--rate", action="store_true",
                    help="also measure a 12-month count per non-control query")
    ap.add_argument("--baseline", default=None)
    ap.add_argument("--areas", default=None)
    ap.add_argument("--tag", default="")
    ap.add_argument("--spacing", type=float, default=SPACING)
    a = ap.parse_args()

    cfg = C.load_config(a.config)
    areas = set(a.areas.split(",")) if a.areas else None
    todo = list(C.iter_queries(cfg, SOURCE, areas))
    rows, blocked = [], False
    rate_since = (__import__("datetime").date.today()
                  - __import__("datetime").timedelta(days=365)).isoformat()

    print(f"P3 OpenAlex watch: {len(todo)} queries, since {a.since}")
    for area, q in todo:
        expr = q[SOURCE]
        count, newest = fetch(expr, a.newest, a.since)
        if count == "BLOCKED":
            blocked = True
            print(f"{q['id']:10s} HTTP 429 -- OpenAlex has blocked this box. "
                  "Aborting (block is hour-scale, Q-70).", file=sys.stderr)
            rows.append({"id": q["id"], "area": area, "control":
                         bool(q.get("control")), "source": SOURCE,
                         "query": expr, "count": "ERR 429 blocked",
                         "newest": [], "fetched": C.now_iso()})
            break
        row = {"id": q["id"], "area": area, "label": q.get("label"),
               "control": bool(q.get("control")), "source": SOURCE,
               "query": expr, "count": count, "newest": newest,
               "fetched": C.now_iso()}
        print(f"{q['id']:10s} {'CTRL' if row['control'] else '    '} "
              f"{str(count):>8s}  {expr}", flush=True)
        for t in newest[:2]:
            print(f"      [{t['date']}] {str(t['oa_status']):8s} "
                  f"{t['title'][:80]}")
        rows.append(row)
        time.sleep(a.spacing)

        if a.rate and not row["control"]:
            rc, _ = fetch(expr, 1, rate_since)
            if rc == "BLOCKED":
                blocked = True
                break
            row["recent12"] = rc
            lo, hi, lam = C.expected_range(rc)
            row["expected_range"] = [lo, hi]
            row["expected_monthly_lambda"] = lam
            print(f"           rate12={rc}  lambda={lam}/mo  band 0..{hi}")
            time.sleep(a.spacing)

    extra = {"since": a.since, "newest_n": a.newest, "blocked": blocked,
             "rate_since": rate_since if a.rate else None}
    path = C.write_run(a.outdir, SOURCE, cfg, rows, extra, a.tag)
    ok, bad = C.validate(rows)
    print(f"\nwrote {path}")
    if blocked:
        print("OPENALEX BLOCKED -> run the fallback lane:\n"
              f"  python scripts/p3_watch_scholar.py --outdir {a.outdir}",
              file=sys.stderr)
        return C.EXIT_BLOCKED
    if not ok:
        print(f"RUN INVALID -- green controls failed: {bad}", file=sys.stderr)

    if a.baseline:
        d = C.diff_baseline(a.baseline, rows)
        C.print_diff(d)
        with open(path) as f:
            payload = json.load(f)
        payload["diff"] = d
        with open(path, "w") as f:
            json.dump(payload, f, indent=1)

    return C.EXIT_OK if ok else C.EXIT_INVALID


if __name__ == "__main__":
    sys.exit(main())
