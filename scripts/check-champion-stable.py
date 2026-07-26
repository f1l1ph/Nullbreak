#!/usr/bin/env python3
"""T1-14b readiness gate: has the CMA-ES champion in a run's evals.jsonl
gone stable, or is it still improving?

Usage:
    python scripts/check-champion-stable.py [--dir DATA_DIR] [--n N]

Exit 0 (stable, safe to --verify-winner) if the champion has not been
beaten in the last N unique completed evals. Exit 1 (still improving,
hold) otherwise. Prints a one-line status either way.

This is a necessary-but-not-sufficient gate: T1-14b also requires the
run to be finished/paused and the Docker container free (single-owner
convention) -- this script only answers the "would freezing the
champion right now be premature" question from the eval trace itself.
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
    stable = evals_since >= args.n
    verdict = "STABLE" if stable else "STILL IMPROVING"
    print(f"{verdict}: champion n={champ['n']} eta={champ['eta']:.3f} "
          f"config_hash={champ['config_hash']} -- "
          f"{evals_since}/{args.n} unique evals since last improvement "
          f"({total} unique evals total)")
    return 0 if stable else 1


if __name__ == "__main__":
    raise SystemExit(main())
