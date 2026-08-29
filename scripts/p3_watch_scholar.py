#!/usr/bin/env python3
"""P3 standing literature watch -- Semantic Scholar lane (Q-73).

FALLBACK lane for OpenAlex.  OpenAlex IP-blocks this box and its 429s are
HOUR-scale (staged 75/300/900 s cooldowns did not clear one -- Q-70), so the
protocol does not wait it out: it switches source.  This lane carries its own
green controls, so a switched run is still a valid run.

Endpoint: `/graph/v1/paper/search/bulk` -- a boolean-query endpoint that
returns a real `total` (unlike the relevance-ranked `/paper/search`).  Query
syntax: `+` = AND, `|` = OR, `-` = NOT, `"..."` = phrase.  No API key needed;
the unauthenticated pool is shared, so keep >= 3 s spacing and expect the
occasional short 429 (retried here, unlike OpenAlex's hour-scale block).

Usage
    python scripts/p3_watch_scholar.py --outdir data/artifacts/q73
    python scripts/p3_watch_scholar.py --baseline <calibration-run>.json

Exit: 0 valid, 2 INVALID (green control failed), 3 blocked.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

import p3_watch_common as C

BULK = "https://api.semanticscholar.org/graph/v1/paper/search/bulk?"
FIELDS = "title,year,publicationDate,externalIds,openAccessPdf"
YEARS = "2015-"                    # corpus is century-deep; window it
SPACING = 3.0
SOURCE = "scholar"


def fetch(expr: str, newest: int = 5, years: str = YEARS, retries: int = 3):
    url = BULK + urllib.parse.urlencode({
        "query": expr, "fields": FIELDS, "year": years,
        "sort": "publicationDate:desc"})
    last = "unknown"
    for a in range(retries):
        try:
            d = json.loads(urllib.request.urlopen(url, timeout=90).read())
            items = []
            for p in (d.get("data") or [])[:newest]:
                ext = p.get("externalIds") or {}
                ident = (("arXiv:" + ext["ArXiv"]) if ext.get("ArXiv")
                         else ext.get("DOI") or p.get("paperId", ""))
                items.append({
                    "id": ident,
                    "title": (p.get("title") or "")[:200],
                    "date": p.get("publicationDate") or str(p.get("year")),
                    "oa_url": (p.get("openAccessPdf") or {}).get("url"),
                })
            return d.get("total"), items
        except Exception as e:                       # noqa: BLE001
            last = str(e)
            if "429" in last and a < retries - 1:
                time.sleep(10 * (a + 1))             # S2 429s are short-scale
                continue
            if a == retries - 1:
                return f"ERR {last}", []
            time.sleep(5)
    return f"ERR {last}", []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=C.DEFAULT_OUTDIR)
    ap.add_argument("--config", default=C.CONFIG)
    ap.add_argument("--newest", type=int, default=5)
    ap.add_argument("--years", default=YEARS)
    ap.add_argument("--baseline", default=None)
    ap.add_argument("--areas", default=None)
    ap.add_argument("--tag", default="")
    ap.add_argument("--spacing", type=float, default=SPACING)
    a = ap.parse_args()

    cfg = C.load_config(a.config)
    areas = set(a.areas.split(",")) if a.areas else None
    todo = list(C.iter_queries(cfg, SOURCE, areas))
    rows, blocked = [], False

    print(f"P3 Semantic Scholar watch: {len(todo)} queries, years {a.years}")
    for area, q in todo:
        expr = q[SOURCE]
        count, newest = fetch(expr, a.newest, a.years)
        if isinstance(count, str) and "429" in count:
            blocked = True
        row = {"id": q["id"], "area": area, "label": q.get("label"),
               "control": bool(q.get("control")), "source": SOURCE,
               "query": expr, "count": count, "newest": newest,
               "fetched": C.now_iso()}
        print(f"{q['id']:10s} {'CTRL' if row['control'] else '    '} "
              f"{str(count):>8s}  {expr}", flush=True)
        for t in newest[:2]:
            print(f"      [{t['date']}] {t['id'][:28]:28s} "
                  f"{t['title'][:60]}")
        rows.append(row)
        time.sleep(a.spacing)

    extra = {"years": a.years, "newest_n": a.newest, "blocked": blocked,
             "role": "fallback lane for OpenAlex (Q-70 hour-scale 429s)"}
    path = C.write_run(a.outdir, SOURCE, cfg, rows, extra, a.tag)
    ok, bad = C.validate(rows)
    print(f"\nwrote {path}")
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

    if blocked:
        return C.EXIT_BLOCKED
    return C.EXIT_OK if ok else C.EXIT_INVALID


if __name__ == "__main__":
    sys.exit(main())
