#!/usr/bin/env python3
"""Retrain the T1 surrogate on sweep-001 + sweep-002 (Phase 7 item 3).

EXECUTION-GATED: refuses to run until sweep-002 has enough clean corrugated
rows (default 20; --min-rows/--force to adjust) — designing the script now,
running it when the sweep completes, per dispatch.

Holdout design (first HONEST generalization number): train on flat rows +
Au corrugated; hold out the Si and SiO2 corrugated rows (material-transfer
holdout, the split blueprint 40 prescribes). Reports train interpolation
error AND holdout error separately — the holdout number is the one that
matters.
"""
import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "surrogate" / "src"))
import numpy as np                                  # noqa: E402
from surrogate.data import load_sweeps              # noqa: E402
from surrogate.model import apply, save_params      # noqa: E402
from surrogate.train import train                   # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-rows", type=int, default=20)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--steps", type=int, default=4000)
    args = ap.parse_args()

    ds = load_sweeps(REPO / "data/t1_surrogate/sweep-001.jsonl",
                     REPO / "data/t1_surrogate/sweep-002.jsonl")
    n_corr = sum(1 for r in ds["rows"] if r.get("geometry_id") == 1)
    if n_corr < args.min_rows and not args.force:
        print(f"GATED: only {n_corr} clean corrugated rows "
              f"(< {args.min_rows}); sweep-002 still running? "
              f"(qc-skipped: {ds['n_skipped_qc']})")
        return 3

    holdout = np.array([r.get("geometry_id") == 1 and r["material"] in ("Si", "SiO2")
                        for r in ds["rows"]])
    Xtr, ytr = ds["X"][~holdout], ds["y"][~holdout]
    Xho, yho = ds["X"][holdout], ds["y"][holdout]
    params, hist = train(Xtr, ytr, steps=args.steps, seed=0,
                         log_path=REPO / "data/surrogate/training-log.jsonl",
                         log_extra={"phase": "sweep002-retrain",
                                    "n_holdout": int(holdout.sum())})
    save_params(params, REPO / "data/surrogate/params.json")
    print(f"train: {hist[-1]['median_rel_err']:.2%} median rel err "
          f"({len(ytr)} rows)")
    if holdout.sum():
        pred = np.array(apply(params, Xho.astype("float32")))
        rel = np.abs(10.0**pred - 10.0**yho) / 10.0**yho
        print(f"HOLDOUT (Si+SiO2 corrugated, n={holdout.sum()}): "
              f"median rel err {np.median(rel):.2%} — the honest number")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
