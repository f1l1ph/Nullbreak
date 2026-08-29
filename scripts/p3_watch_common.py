#!/usr/bin/env python3
"""Shared plumbing for the P3 standing literature watch (Q-73).

One query matrix (`scripts/p3_watch_queries.json`), three source lanes
(`p3_watch_arxiv.py`, `p3_watch_openalex.py`, `p3_watch_scholar.py`).  This
module holds everything the lanes agree on: config loading, green-control
validation, expected-hit-range arithmetic, run-JSON writing and the
baseline diff that IS the monthly signal.

Companion to the FROZEN protocol `docs/lit-watch-protocol.md` (Q-25): that
doc owns the four scan areas, the classification rubric and the report
format.  This module owns only the deterministic search step.

stdlib only (no new dependencies).
"""
from __future__ import annotations

import json
import math
import os
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
CONFIG = os.path.join(HERE, "p3_watch_queries.json")
DEFAULT_OUTDIR = os.path.join(REPO, "data", "artifacts", "q73")

# exit codes (shared by all three lanes)
EXIT_OK = 0
EXIT_INVALID = 2        # a green control returned 0 / ERR -> pipe broken
EXIT_BLOCKED = 3        # source refused us (HTTP 429 etc.) -> use fallback lane


# --------------------------------------------------------------------------
# config
# --------------------------------------------------------------------------
def load_config(path: str = CONFIG) -> dict:
    with open(path) as f:
        return json.load(f)


def iter_queries(cfg: dict, source: str, areas=None):
    """Yield (area_key, query_dict) for every query that has a `source` key."""
    for area, blk in cfg["areas"].items():
        if areas and area not in areas:
            continue
        for q in blk["queries"]:
            if q.get(source):
                yield area, q


# --------------------------------------------------------------------------
# expected hit ranges
# --------------------------------------------------------------------------
def expected_range(recent12) -> tuple:
    """Expected NEW hits in one month, from a measured 12-month count.

    lambda = recent12 / 12 is the measured monthly arrival rate.  The band is
    a deliberately crude Poisson upper tail, lambda + 2*sqrt(lambda) + 2,
    rounded up: it is a "this is normal" band, not a statistical test.  A
    month above the band is a REVIEW trigger, never a result by itself.
    Returns (lo, hi, lam) with lo always 0 -- a quiet month is normal.
    """
    if not isinstance(recent12, (int, float)):
        return (0, None, None)
    lam = recent12 / 12.0
    hi = int(math.ceil(lam + 2.0 * math.sqrt(lam) + 2.0))
    return (0, hi, round(lam, 3))


# --------------------------------------------------------------------------
# green controls
# --------------------------------------------------------------------------
def validate(rows: list) -> tuple:
    """A run is VALID only if every green control returned a positive count.

    A control at 0 means the query pipe is broken (API change, blocked IP,
    boolean parser degradation) -- the run's zeros are then meaningless and
    must NOT be read as "no new literature".
    """
    bad = []
    for r in rows:
        if not r.get("control"):
            continue
        c = r.get("count")
        if not isinstance(c, int) or c <= 0:
            bad.append(f"{r['id']}={c!r}")
    return (len(bad) == 0, bad)


# --------------------------------------------------------------------------
# run output
# --------------------------------------------------------------------------
def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_run(outdir: str, source: str, cfg: dict, rows: list,
              extra: dict | None = None, tag: str = "") -> str:
    os.makedirs(outdir, exist_ok=True)
    ok, bad = validate(rows)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_id = f"p3-{source}-{stamp}" + (f"-{tag}" if tag else "")
    payload = {
        "run": {
            "run_id": run_id,
            "source": source,
            "timestamp": now_iso(),
            "config_version": cfg.get("config_version"),
            "valid": ok,
            "invalid_controls": bad,
            "protocol": "docs/p3-literature-watch-protocol.md (Q-73); "
                        "rubric+report of record: docs/lit-watch-protocol.md "
                        "(Q-25, FROZEN)",
        },
        "rows": rows,
    }
    if extra:
        payload["run"].update(extra)
    path = os.path.join(outdir, f"{run_id}.json")
    with open(path, "w") as f:
        json.dump(payload, f, indent=1)
    return path


# --------------------------------------------------------------------------
# baseline diff -- the monthly signal
# --------------------------------------------------------------------------
def diff_baseline(baseline_path: str, rows: list) -> dict:
    """Compare this run against a recorded baseline run of the same source.

    Two independent signals per query:
      * `new_ids` -- ids in this run's newest-N window that the baseline did
        not have.  Exact, but only sees the newest N.
      * `count_delta` -- total count now minus then.  Catches the case where
        more than N items arrived (then new_ids is a floor, not the truth).
    `over_band` marks count_delta above the recorded expected range.
    """
    with open(baseline_path) as f:
        base = json.load(f)
    bmap = {r["id"]: r for r in base.get("rows", [])}
    out = {"baseline_run": base.get("run", {}).get("run_id"),
           "baseline_timestamp": base.get("run", {}).get("timestamp"),
           "baseline_valid": base.get("run", {}).get("valid"),
           "queries": []}
    for r in rows:
        b = bmap.get(r["id"])
        if b is None:
            out["queries"].append({"id": r["id"], "status": "NEW-QUERY",
                                   "count": r.get("count")})
            continue
        bids = {n.get("id") for n in (b.get("newest") or [])}
        new = [n for n in (r.get("newest") or []) if n.get("id") not in bids]
        delta = None
        if isinstance(r.get("count"), int) and isinstance(b.get("count"), int):
            delta = r["count"] - b["count"]
        hi = (b.get("expected_range") or [None, None])[1]
        over = (delta is not None and hi is not None and delta > hi)
        truncated = (delta is not None and len(r.get("newest") or []) > 0
                     and delta > len(r.get("newest") or []))
        out["queries"].append({
            "id": r["id"], "area": r.get("area"), "control": r.get("control"),
            "count": r.get("count"), "baseline_count": b.get("count"),
            "count_delta": delta, "expected_hi": hi, "over_band": over,
            "newest_window_truncated": truncated,
            "new_ids": new,
        })
    out["n_new"] = sum(len(q.get("new_ids") or []) for q in out["queries"])
    out["n_over_band"] = sum(1 for q in out["queries"] if q.get("over_band"))
    return out


def print_diff(d: dict) -> None:
    print(f"\n=== BASELINE DIFF vs {d['baseline_run']} "
          f"({d['baseline_timestamp']}, valid={d['baseline_valid']}) ===")
    for q in d["queries"]:
        if q.get("status") == "NEW-QUERY":
            print(f"{q['id']:10s} NEW-QUERY (no baseline) count={q['count']}")
            continue
        flag = ""
        if q.get("over_band"):
            flag += " [OVER-BAND]"
        if q.get("newest_window_truncated"):
            flag += " [WINDOW-TRUNCATED: raise --newest]"
        if not q["new_ids"] and not flag:
            continue
        print(f"{q['id']:10s} {str(q['baseline_count']):>7s} -> "
              f"{str(q['count']):>7s} (delta {q['count_delta']}, "
              f"band<= {q['expected_hi']}){flag}")
        for n in q["new_ids"]:
            print(f"    NEW {n.get('date','?'):10s} {n.get('id','?'):18s} "
                  f"{(n.get('title') or '')[:80]}")
    print(f"--- {d['n_new']} new items in the newest-N windows, "
          f"{d['n_over_band']} queries over band ---")


def sleep_polite(seconds: float) -> None:
    time.sleep(seconds)
