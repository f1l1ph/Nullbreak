#!/usr/bin/env python3
"""Grid-offset-averaged continuum sweep (Task I) — the rigorous margin CI.

The existing continuum fit treats grid-alignment oscillation (the bubble
beating against cell boundaries; measured ~3.6% NEC perturbation per sub-cell
offset) as iid noise. This runs K seeded random sub-cell offsets per
resolution, evaluates champion AND stock at the SAME offset (paired design —
the margin differences out common-mode alignment error), averages the margin
per Ns, and re-fits scripts/fit_continuum.py's models on the averaged points
with honest per-Ns spread reported.

Cost: len(NS_LIST) x K x 2 solves. Default (6 Ns x 4 offsets) = 48 solves
~ 1.5-2 h on the 2-core box. Resumable per (Ns, k): completed rows are read
back from the JSONL and skipped.

Usage: python scripts/run_offset_continuum.py [--k 4] [--seed 20260710]
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "scripts"))

from ignition.metrics.families import FAMILIES, evaluate_family  # noqa: E402
from ignition.driver import evaluate_metric                       # noqa: E402
from ignition.search import violation_score                       # noqa: E402
from fit_continuum import analyze                                  # noqa: E402

CHAMPION = {"scaleL_c": 5.0, "smoothS_c": 0.424, "ar_c": 1.77}
LENTZ_SCALE = 5.0
DOMAIN, V = 30.0, 0.1
NS_LIST = (25, 33, 41, 49, 57, 65, 73, 81)
OUT_DIR = REPO / "data/t2_search/continuum"
ROWS = OUT_DIR / "offset_rows.jsonl"


def _utility(result) -> float:
    return violation_score(result) / result["transport"]["volume"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=4, help="offsets per resolution")
    ap.add_argument("--seed", type=int, default=20260710)
    args = ap.parse_args()

    fam = FAMILIES["lentz_smoothed"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    done = set()
    if ROWS.exists():
        for ln in ROWS.read_text().splitlines():
            r = json.loads(ln)
            done.add((r["Ns"], r["k"]))

    rng = np.random.default_rng(args.seed)
    # draw ALL offsets up front so resumption reproduces the same sequence
    offsets = {ns: rng.random((args.k, 3)) for ns in NS_LIST}

    for ns in NS_LIST:
        dx = DOMAIN / (ns - 1)
        for k in range(args.k):
            if (ns, k) in done:
                print(f"skip Ns={ns} k={k} (logged)", flush=True)
                continue
            off = {key: float(u * dx) for key, u in
                   zip(("offX", "offY", "offZ"), offsets[ns][k])}
            grid = {"Ns": ns, "gridScale": dx, "v": V, **off}
            t0 = time.monotonic()
            champ = evaluate_family(fam, {**grid, **CHAMPION})
            stock = evaluate_metric("lentz", {**grid, "scale": LENTZ_SCALE})
            row = {
                "Ns": ns, "k": k, "offsets": off,
                "champ_utility": _utility(champ),
                "stock_utility": _utility(stock),
                "margin_utility": _utility(stock) - _utility(champ),
                "champ_nec": champ["energy_conditions"]["nec_min"],
                "stock_nec": stock["energy_conditions"]["nec_min"],
                "wall_s": round(time.monotonic() - t0, 1),
            }
            with ROWS.open("a") as fh:
                fh.write(json.dumps(row) + "\n")
            print(f"Ns={ns} k={k}: margin={row['margin_utility']:+.5f} "
                  f"({row['wall_s']}s)", flush=True)

    # aggregate: offset-mean margin per Ns (+ spread), re-fit continuum models
    rows = [json.loads(ln) for ln in ROWS.read_text().splitlines()]
    agg = []
    for ns in NS_LIST:
        ms = [r["margin_utility"] for r in rows if r["Ns"] == ns]
        agg.append({"Ns": ns, "dx": DOMAIN / (ns - 1),
                    "margin_utility": float(np.mean(ms)),
                    "margin_std": float(np.std(ms, ddof=1)) if len(ms) > 1 else None,
                    "n_offsets": len(ms),
                    "all_positive": bool(all(m > 0 for m in ms))})
    report = {"resolutions": agg, "candidate": CHAMPION,
              "reference_family": "lentz (stock)", "seed": args.seed}
    (OUT_DIR / "offset_averaged.json").write_text(json.dumps(report, indent=2) + "\n")

    fit = analyze(OUT_DIR / "offset_averaged.json")
    (OUT_DIR / "offset_averaged_fit.json").write_text(json.dumps(fit, indent=2) + "\n")
    for a in agg:
        sd = f"±{a['margin_std']:.5f}" if a["margin_std"] else ""
        print(f"Ns={a['Ns']:>2}: mean margin {a['margin_utility']:+.5f} {sd} "
              f"(n={a['n_offsets']}, all_positive={a['all_positive']})")
    print(f"offset-averaged continuum: c={fit['extrapolated_margin']} "
          f"CI95={fit['ci95']} survives={fit['verdict_survives_continuum']}")
    print("compare parametric (single-alignment) fit: c=+0.00683 "
          "CI [+0.00244, +0.01122]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
