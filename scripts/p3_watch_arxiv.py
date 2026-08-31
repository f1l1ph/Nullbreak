#!/usr/bin/env python3
"""P3 standing literature watch -- arXiv lane (Q-73).

PRIMARY lane.  One request per query returns both the total hit count and
the newest N entries (id / title / submission date), so a monthly run is a
count-diff plus an explicit list of new preprints.

TOOLING RULES baked in (Q-45 / Q-68 / Q-70 lessons, STATE.md):
  * HTTPS only -- `http://export.arxiv.org` 301s to a 0-byte body that mimics
    "no results" (frozen Q-45 lesson).
  * max_results >= 1 always -- max_results=0 answers HTTP 500, and retrying
    that earns an HTTP 429 IP block (Q-68).
  * >= 8 s between requests, strictly sequential.  NEVER run an ad-hoc arXiv
    query while this battery is in flight (Q-70: two mid-battery curls cost a
    429 stretch).
  * --newest defaults to 12 (Q-89, 2026-08-31).  The 2026-08-29 calibration
    was taken at 5; a diff of a 12-window run against a 5-window baseline
    prints window-expansion artifacts as NEW (Q-87 s7.1) -- diff against a
    baseline taken at the same --newest.
  * an HTTP 500 is NOT a zero.  Errors are recorded as "ERR ...", and a green
    control that is not a positive integer marks the whole run INVALID.

Usage
  calibration / first run:
    python scripts/p3_watch_arxiv.py --rate --outdir data/artifacts/q73
  monthly run (the P3 signal):
    python scripts/p3_watch_arxiv.py --outdir data/artifacts/q73 \
        --baseline data/artifacts/q73/<calibration-run>.json

Exit: 0 valid, 2 INVALID (green control failed), 3 source blocked.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, timedelta

import p3_watch_common as C

API = "https://export.arxiv.org/api/query?"
SPACING = 8.0                      # seconds between requests -- do not lower
SOURCE = "arxiv"

_ENTRY = re.compile(r"<entry>(.*?)</entry>", re.S)
_TOTAL = re.compile(r"opensearch:totalResults[^>]*>(\d+)<")


def _field(blob: str, tag: str) -> str:
    m = re.search(rf"<{tag}>(.*?)</{tag}>", blob, re.S)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def fetch(query: str, newest: int = 5, retries: int = 3):
    """Return (count, [newest entries]).  count is int or 'ERR ...' string."""
    url = API + urllib.parse.urlencode({
        "search_query": query, "start": 0, "max_results": max(1, newest),
        "sortBy": "submittedDate", "sortOrder": "descending"})
    last = "no-count"
    for a in range(retries):
        try:
            d = urllib.request.urlopen(url, timeout=90).read().decode()
            m = _TOTAL.search(d)
            if not m:
                last = "no totalResults in body"
            else:
                items = []
                for blob in _ENTRY.findall(d)[:newest]:
                    aid = _field(blob, "id").rsplit("/", 1)[-1]
                    items.append({"id": aid,
                                  "title": _field(blob, "title")[:200],
                                  "date": _field(blob, "published")[:10]})
                return int(m.group(1)), items
        except Exception as e:                       # noqa: BLE001
            last = str(e)
            if "429" in last:
                return f"ERR 429 {last}", []
        if a < retries - 1:
            time.sleep(30 * (a + 1))                 # back off hard
    return f"ERR {last}", []


def rate_window(months: int = 12) -> str:
    """arXiv submittedDate window covering the last `months` months."""
    end = date.today()
    start = end - timedelta(days=int(30.44 * months))
    return (f"submittedDate:[{start:%Y%m%d}0000 TO {end:%Y%m%d}2359]")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=C.DEFAULT_OUTDIR)
    ap.add_argument("--config", default=C.CONFIG)
    ap.add_argument("--newest", type=int, default=12,
                    help="how many newest entries to record per query "
                         "(default 12 since Q-89; the Q-73 calibration was "
                         "taken at 5 and hid ranks 6-12 of C-1/C-2, which is "
                         "where Fewster-Thompson 2301.01698 sat -- Q-87 s7.1)")
    ap.add_argument("--rate", action="store_true",
                    help="also measure a 12-month count per non-control "
                         "query -> expected monthly hit range (calibration)")
    ap.add_argument("--baseline", default=None,
                    help="baseline run JSON to diff against (monthly signal)")
    ap.add_argument("--areas", default=None,
                    help="comma-separated subset, e.g. a_ir_optics,c_qei")
    ap.add_argument("--tag", default="")
    ap.add_argument("--spacing", type=float, default=SPACING)
    a = ap.parse_args()

    if a.spacing < SPACING:
        print(f"refusing spacing < {SPACING}s (arXiv 429 rule)",
              file=sys.stderr)
        return 1

    cfg = C.load_config(a.config)
    areas = set(a.areas.split(",")) if a.areas else None
    todo = list(C.iter_queries(cfg, SOURCE, areas))
    win = rate_window(12)
    rows, blocked = [], False

    print(f"P3 arXiv watch: {len(todo)} queries, spacing {a.spacing}s, "
          f"rate probe {'ON' if a.rate else 'off'} (window {win})")
    for area, q in todo:
        expr = q[SOURCE]
        count, newest = fetch(expr, a.newest)
        if isinstance(count, str) and "429" in count:
            blocked = True
        row = {"id": q["id"], "area": area, "label": q.get("label"),
               "control": bool(q.get("control")), "source": SOURCE,
               "query": expr, "count": count, "newest": newest,
               "fetched": C.now_iso()}
        print(f"{q['id']:10s} {'CTRL' if row['control'] else '    '} "
              f"{str(count):>8s}  {expr}", flush=True)
        if newest:
            print(f"      newest {newest[0]['date']} {newest[0]['id']} "
                  f"{newest[0]['title'][:70]}")
        rows.append(row)
        time.sleep(a.spacing)

        if a.rate and not row["control"] and not blocked:
            rc, _ = fetch(f"({expr}) AND {win}", 1)
            row["recent12"] = rc
            lo, hi, lam = C.expected_range(rc)
            row["expected_range"] = [lo, hi]
            row["expected_monthly_lambda"] = lam
            print(f"           rate12={rc}  lambda={lam}/mo  "
                  f"expected band 0..{hi}")
            time.sleep(a.spacing)

    extra = {"rate_window": win if a.rate else None,
             "newest_n": a.newest, "spacing_s": a.spacing,
             "blocked": blocked}
    path = C.write_run(a.outdir, SOURCE, cfg, rows, extra, a.tag)
    ok, bad = C.validate(rows)
    print(f"\nwrote {path}")
    if not ok:
        print(f"RUN INVALID -- green controls failed: {bad}\n"
              "  Zeros in this run mean nothing; fix the pipe and re-run.",
              file=sys.stderr)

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
