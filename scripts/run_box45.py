#!/usr/bin/env python3
"""Box-45 program: unclipped re-search + offset-averaged continuum (S3 ruling).

Phase A — re-search lentz_smoothed on the 45 m domain (Ns=37, matched
dx=1.25), seeds 1..3 x 150 evals, utility objective. PROTOCOL CHANGE,
documented: ar capped at 1.5 (box-30 bound 1.8 would still clip on box 45 —
template y-extent 3*scale*ar must stay <= the 22.5 m half-width). Everything
else identical to the box-30 protocol.

Phase B — boundary-cleanliness audit of the winner (standing check since the
domain-clipping falsifier): max |g0i|/v on the six faces.

Phase C — offset-averaged continuum, box-45 winner vs stock Lentz, K=4
seeded offsets x Ns in {37, 49, 61, 73} (dx 1.25 -> 0.63; shorter lever arm
than box-30's dx 0.375 — reported honestly; Ns > 73 on this domain is not
affordable on 2 cores).

All phases resumable; results under data/t2_search/box45/.
"""

import dataclasses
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
from ignition.search import run_search, violation_score           # noqa: E402
import ignition.driver as drv                                     # noqa: E402
from fit_continuum import analyze                                  # noqa: E402

DOMAIN, V = 45.0, 0.1
NS_SEARCH = 37                    # dx = 1.25, matched to box-30/Ns-25
NS_LADDER = (37, 49, 61, 73)      # dx 1.25 -> 0.63
SEEDS = (1, 2, 3)
EVALS = 150
K_OFFSETS = 4
OFFSET_SEED = 20260711
OUT = REPO / "data/t2_search/box45"

# ar capped: 3 * scale_max * ar_max = 3*5*1.5 = 22.5 m = half-width (tapered
# by smoothing at the extreme corner; winner is audited in Phase B).
B45 = dataclasses.replace(
    FAMILIES["lentz_smoothed"],
    name="lentz_smoothed_b45",
    bounds={"scaleL_c": (2.5, 5.0), "smoothS_c": (0.0, 2.5),
            "ar_c": (0.6, 1.5)},
    reference={"Ns": NS_SEARCH, "domain": DOMAIN, "v": V},
)


def _utility(result) -> float:
    return violation_score(result) / result["transport"]["volume"]


def phase_a() -> dict:
    best, best_seed = None, None
    for seed in SEEDS:
        out_dir = OUT / f"search-seed{seed}"
        summary_file = out_dir / "summary.json"
        if summary_file.exists():
            s = json.loads(summary_file.read_text())
            print(f"[A] seed {seed}: already done "
                  f"(best {s['best']['score']:.5f})", flush=True)
        else:
            print(f"[A] seed {seed}: searching ({EVALS} evals)...", flush=True)
            s = run_search(EVALS, seed=seed, out_dir=out_dir, family=B45,
                           utility=True)
            print(f"[A] seed {seed}: best {s['best']['score']:.5f} "
                  f"params {s['best']['params']}", flush=True)
        if best is None or s["best"]["score"] < best["score"]:
            best, best_seed = s["best"], seed
    print(f"[A] WINNER (seed {best_seed}): utility={best['score']:.5f} "
          f"params={best['params']}", flush=True)
    (OUT / "winner.json").write_text(json.dumps(
        {"seed": best_seed, **best}, indent=2) + "\n")
    return best


def phase_b(params: dict) -> None:
    fam = B45
    plist = "; ".join(f"{k}={float(v)!r}" for k, v in params.items())
    script = f"""
addpath('/opt/warpfactory-octave-shims');
addpath(genpath('/opt/warp-factory'));
Ns={NS_SEARCH}; gs={DOMAIN/(NS_SEARCH-1)!r}; v={V}; Nt=1; m=1;
gridSize=[1,Ns,Ns,Ns];
wc=[1,(Ns+1)/2*gs,(Ns+1)/2*gs,(Ns+1)/2*gs]; gsc=[1,gs,gs,gs];
{plist};
{fam.code}
mx = 0;
for c = 2:4
  g = squeeze(metric.tensor{{1,c}}(1,:,:,:));
  f = [g(1,:,:)(:); g(end,:,:)(:); g(:,1,:)(:); g(:,end,:)(:); g(:,:,1)(:); g(:,:,end)(:)];
  mx = max(mx, max(abs(f)));
end
out.max_boundary_shift_over_v = mx / v;
printf('@@@JSON_START@@@\\n%s\\n@@@JSON_END@@@\\n', jsonencode(out));
"""
    r = drv._run_octave(script, drv.OCTAVE_IMAGE, 900)
    val = r["max_boundary_shift_over_v"]
    print(f"[B] winner boundary |shift|/v = {val:.2e} "
          f"({'CLEAN' if val < 1e-3 else 'NOT CLEAN — flag in report'})",
          flush=True)
    (OUT / "boundary_audit.json").write_text(json.dumps(r, indent=2) + "\n")


def phase_c(params: dict) -> None:
    rows_file = OUT / "offset_rows.jsonl"
    done = set()
    if rows_file.exists():
        for ln in rows_file.read_text().splitlines():
            r = json.loads(ln)
            done.add((r["Ns"], r["k"]))
    rng = np.random.default_rng(OFFSET_SEED)
    offsets = {ns: rng.random((K_OFFSETS, 3)) for ns in NS_LADDER}

    for ns in NS_LADDER:
        dx = DOMAIN / (ns - 1)
        for k in range(K_OFFSETS):
            if (ns, k) in done:
                continue
            off = {key: float(u * dx) for key, u in
                   zip(("offX", "offY", "offZ"), offsets[ns][k])}
            grid = {"Ns": ns, "gridScale": dx, "v": V, **off}
            t0 = time.monotonic()
            champ = evaluate_family(B45, {**grid, **params})
            stock = evaluate_metric("lentz", {**grid, "scale": 5.0})
            row = {"Ns": ns, "k": k, "offsets": off,
                   "margin_utility": _utility(stock) - _utility(champ),
                   "champ_utility": _utility(champ),
                   "stock_utility": _utility(stock),
                   "wall_s": round(time.monotonic() - t0, 1)}
            with rows_file.open("a") as fh:
                fh.write(json.dumps(row) + "\n")
            print(f"[C] Ns={ns} k={k}: margin={row['margin_utility']:+.5f} "
                  f"({row['wall_s']}s)", flush=True)

    rows = [json.loads(ln) for ln in rows_file.read_text().splitlines()]
    agg = []
    for ns in NS_LADDER:
        ms = [r["margin_utility"] for r in rows if r["Ns"] == ns]
        agg.append({"Ns": ns, "dx": DOMAIN / (ns - 1),
                    "margin_utility": float(np.mean(ms)),
                    "margin_std": float(np.std(ms, ddof=1)),
                    "n_offsets": len(ms),
                    "all_positive": bool(all(m > 0 for m in ms))})
    (OUT / "offset_averaged.json").write_text(json.dumps(
        {"resolutions": agg, "candidate": params,
         "reference_family": "lentz (stock)", "domain": DOMAIN,
         "seed": OFFSET_SEED}, indent=2) + "\n")
    fit = analyze(OUT / "offset_averaged.json")
    (OUT / "offset_averaged_fit.json").write_text(json.dumps(fit, indent=2) + "\n")
    for a in agg:
        print(f"[C] Ns={a['Ns']:>2}: mean {a['margin_utility']:+.5f} "
              f"±{a['margin_std']:.5f} all_pos={a['all_positive']}", flush=True)
    print(f"[C] box-45 continuum: c={fit['extrapolated_margin']} "
          f"CI={fit['ci95']} survives={fit['verdict_survives_continuum']}")
    print("[C] box-30 reference: c=+0.0077 CI [+0.0048, +0.0106]")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    best = phase_a()
    phase_b(best["params"])
    phase_c(best["params"])
    print("BOX45 PROGRAM DONE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
