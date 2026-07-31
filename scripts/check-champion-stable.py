#!/usr/bin/env python3
"""T1-14b readiness gate: has the CMA-ES champion in a run's evals.jsonl
gone stable, or is it still improving?

Usage:
    python scripts/check-champion-stable.py [--dir DATA_DIR] [--n N]

Exit 0 (stable, safe to --verify-winner) if the champion has not been
beaten in the last N unique completed evals, OR if summary.json shows
the run already exhausted its max_evals budget (see budget-exhaustion
note below). Exit 1 (still improving, hold) otherwise. Prints a
one-line status either way.

This is a necessary-but-not-sufficient gate: T1-14b also requires the
run to be finished/paused and the Docker container free (single-owner
convention) -- this script only answers the "would freezing the
champion right now be premature" question from the eval trace itself.

Budget-exhaustion short-circuit (T1-23, 2026-07-31): a run whose raw
eval count already reached its meta.max_evals cannot produce any more
evals regardless of how recently the champion improved -- run-001 hit
this exact case (n_evals=64 >= max_evals=60, yet only 2/15 unique
evals since its last champion). Applying the plain N-since-improvement
rule to a budget-exhausted run would hold verify-winner forever, since
"more evals" that would satisfy N are never coming. So when
summary.json exists and reports n_evals >= meta.max_evals, this script
reports STABLE unconditionally -- the N-since-improvement rule is only
meaningful for a run that could still produce more evals (e.g. an
early es.stop() exit before the budget was spent).
"""
import argparse
import json
import sys
from pathlib import Path

DEFAULT_N = 15  # see docs/t1-run-001-trajectory-analysis.md Part B for justification


def load_unique_ok(path: Path):
    """Dedup by config_hash in file order. `n` is not a reliable unique
    key post-resume (some labels get reused for a different genome after
    a checkpoint restart) -- file/append order is the reliable proxy for
    chronological order."""
    seen = set()
    uniq = []
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("status") != "ok" or "n" not in row:
            continue
        h = row["config_hash"]
        if h in seen:
            continue
        seen.add(h)
        uniq.append(row)
    return uniq


def champion_gap(uniq):
    """Returns (champion_row, champion_idx, evals_since, total_unique)."""
    best = None
    best_idx = -1
    for i, row in enumerate(uniq):
        if best is None or row["eta"] > best["eta"]:
            best = row
            best_idx = i
    evals_since = len(uniq) - 1 - best_idx
    return best, best_idx, evals_since, len(uniq)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", default="data/t1_cmaes/run-001",
                     help="run directory containing evals.jsonl")
    ap.add_argument("--n", type=int, default=DEFAULT_N,
                     help="stability threshold: unique completed evals "
                          "without a new champion (default %(default)s)")
    args = ap.parse_args(argv)

    evals_path = Path(args.dir) / "evals.jsonl"
    if not evals_path.exists():
        print(f"NO DATA: {evals_path} does not exist", file=sys.stderr)
        return 2

    uniq = load_unique_ok(evals_path)
    if not uniq:
        print("NO DATA: zero unique completed evals", file=sys.stderr)
        return 2

    champ, champ_idx, evals_since, total = champion_gap(uniq)

    summary_path = Path(args.dir) / "summary.json"
    if summary_path.exists():
        summary = json.loads(summary_path.read_text())
        n_evals = summary.get("n_evals")
        max_evals = summary.get("meta", {}).get("max_evals")
        if n_evals is not None and max_evals is not None and n_evals >= max_evals:
            print(f"STABLE (budget exhausted): champion n={champ['n']} "
                  f"eta={champ['eta']:.3f} config_hash={champ['config_hash']} -- "
                  f"run spent {n_evals}/{max_evals} evals, no more coming "
                  f"({evals_since}/{args.n} unique evals since last "
                  "improvement, N-rule overridden)")
            return 0

    stable = evals_since >= args.n
    verdict = "STABLE" if stable else "STILL IMPROVING"
    print(f"{verdict}: champion n={champ['n']} eta={champ['eta']:.3f} "
          f"config_hash={champ['config_hash']} -- "
          f"{evals_since}/{args.n} unique evals since last improvement "
          f"({total} unique evals total)")
    return 0 if stable else 1


if __name__ == "__main__":
    raise SystemExit(main())
