#!/usr/bin/env python3
"""Task AC verdict checks: attribute the warp_shell_aniso search win.

The 80-eval joint (Gamma, lambda) intensity search beat the warp_shell_poly
champion 73.62 vs 73.72 with lambda=0.109 — but the elite's lambda scatters
0.07-0.86 (tiny score spread) and Rthick moved to its bound, so the gain
needs attribution before any claim. Three container solves:

1. re-run the winner verbatim (determinism guard, Task-X protocol);
2. the winner's exact geometry at lambda=0 (isolates the anisotropy
   contribution from the geometry move);
3. the winner on box-45 at matched dx (Ns=37, gs=1.25) — Rthick at bound
   puts R2 ~ 14.9 m on a 15 m half-width, the geometry class where the
   domain-clipping falsifier fired (quote peaks only, per Task X).

Writes data/t2_search/family-warp_shell_aniso-intens-seed1/attribution_check.json.
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "ignition"))
from ignition.metrics.families import FAMILIES, evaluate_family  # noqa: E402
from ignition.search import _driver_params, intensity_score      # noqa: E402

RUN = REPO / "data/t2_search/family-warp_shell_aniso-intens-seed1"
WINNER = {
    "Mshell_an": 3.5630608470869647e+27,
    "R1_an": 7.906137387476487,
    "Rthick_an": 6.996231526486076,
    "Gamma_an": 1.836453600117954,
    "lambda_an": 0.10913519129479252,
    "smoothF_an": 325.8564451093909,
}


def solve(tag, phys, reference):
    fam = FAMILIES["warp_shell_aniso"]
    params = _driver_params(phys, reference)
    res = evaluate_family(fam, params)
    ec = res["energy_conditions"]
    out = {
        "tag": tag, "params": phys, "reference": reference,
        "score": intensity_score(res),
        "nec_min": ec["nec_min"], "wec_min": ec["wec_min"],
        "volume": res["transport"]["volume"],
        "neg_energy": res["energy_density"]["negative"],
    }
    print(f"{tag}: score={out['score']:.5f} nec_min={out['nec_min']:.4e} "
          f"vol={out['volume']:.3f}", flush=True)
    return out


def main() -> int:
    fam = FAMILIES["warp_shell_aniso"]
    ref30 = dict(fam.reference)
    # matched-dx unclipped domain: gs = 30/24 = 45/36 = 1.25
    ref45 = {**ref30, "Ns": 37, "domain": 45.0}

    lam0 = {**WINNER, "lambda_an": 0.0}
    checks = [
        solve("winner_rerun_box30", WINNER, ref30),
        solve("lambda0_box30", lam0, ref30),
        solve("winner_box45_matched_dx", WINNER, ref45),
    ]
    rerun, l0 = checks[0], checks[1]
    summary = {
        "search_best_score": 73.62410,
        "poly_champion_score": 73.71560,
        "rerun_reproduces": abs(rerun["score"] - 73.62410) < 5e-4,
        "lambda_contribution_score": rerun["score"] - l0["score"],
        "lambda_contribution_nec_pct":
            (abs(rerun["nec_min"]) - abs(l0["nec_min"])) / abs(l0["nec_min"]),
        "box45_nec_shift_pct":
            (abs(checks[2]["nec_min"]) - abs(rerun["nec_min"]))
            / abs(rerun["nec_min"]),
        "checks": checks,
    }
    out = RUN / "attribution_check.json"
    out.write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k != "checks"},
                     indent=1))
    print(f"wrote {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
