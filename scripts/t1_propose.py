#!/usr/bin/env python3
"""T1 search loop, propose step: v2 eta-ridge surrogate -> sweep-004 candidates.

Blueprint 20+40 loop, iteration 1. The v2 material-coupled ridge
(data/surrogate/eta_ridge.json, LOO CV 2.2% median) is evaluated over the
measured domain (lam/d in [0.5,4], h/d in [0.2,1], gaps 50-100 nm,
Au/Si/SiO2) to locate the in-domain optimum, then extrapolated onto the
manufacturable expansion grid (h/d up to 1.6, lam/d down to 0.25) to
pre-register predictions that sweep-004 will score against SCUFF truth.

Manufacturability constraints (CLAUDE.md, min feature >= 5 nm):
  - min local gap  d - h/2 >= 5 nm   (corrugation crest to flat plate)
  - min lateral feature lam/2 >= 5 nm
Objective: most-negative E/A = eta * exact_flat_reference(material, gap).
Both E/A (J/m^2) and mean energy density u = (E/A)/d (J/m^3) are reported.

Output: data/t1_surrogate/sweep-004-predictions.json (pre-registered).
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import EPS, lifshitz_E_per_A  # noqa: E402

MODEL = json.loads((REPO / "data" / "surrogate" / "eta_ridge.json").read_text())
EPS0 = MODEL["eps0"]
COEF = np.array(MODEL["coef"])

MIN_FEATURE_M = 5e-9


def p_of(material):
    e0 = EPS0[material]
    return 0.0 if e0 is None else 1.0 - (e0 - 1.0) / (e0 + 1.0)


def predict_log10_eta(hod, lod, material):
    h, l, p = hod, np.log10(lod), p_of(material)
    feats = np.array([1, h, h * h, l, l * l, h * l, h * h * l, h * l * l,
                      p * h, p * h * h, p * h * l, p * l])
    return float(feats @ COEF)


def feasible(gap_nm, lod, hod):
    d = gap_nm * 1e-9
    return (d - hod * d / 2.0) >= MIN_FEATURE_M and (lod * d / 2.0) >= MIN_FEATURE_M


def evaluate(material, gap_nm, lod, hod):
    eta = 10.0 ** predict_log10_eta(hod, lod, material)
    ref = lifshitz_E_per_A(gap_nm * 1e-9, EPS[material])
    e_per_a = eta * ref
    return {"material": material, "gap_nm": gap_nm, "lam_over_d": lod,
            "h_over_d": hod, "eta_pred": round(eta, 4),
            "E_per_A_J_m2": e_per_a,
            "u_mean_J_m3": e_per_a / (gap_nm * 1e-9),
            "min_local_gap_nm": gap_nm * (1 - hod / 2.0),
            "min_lateral_feature_nm": gap_nm * lod / 2.0}


def main() -> int:
    # 1. In-domain optimum (dense grid over the LOO-validated box)
    in_domain = []
    for mat, gap in itertools.product(("Au", "Si", "SiO2"), (50, 100)):
        for lod in np.geomspace(0.5, 4, 25):
            for hod in np.linspace(0.2, 1.0, 17):
                if feasible(gap, lod, hod):
                    in_domain.append(evaluate(mat, gap, float(lod), float(hod)))
    in_domain.sort(key=lambda r: r["E_per_A_J_m2"])
    best = in_domain[0]
    on_boundary = (best["h_over_d"] >= 1.0 - 1e-9 or best["lam_over_d"] <= 0.5 + 1e-9)

    # 2. Pre-registered extrapolation predictions on the sweep-004 grid
    grid_004 = [
        ("Au", 50, 0.25, 0.5), ("Au", 50, 0.25, 1.0),
        ("Au", 50, 0.5, 1.3), ("Au", 50, 0.5, 1.6),
        ("Au", 50, 1.0, 1.3), ("Au", 50, 1.0, 1.6),
        ("Si", 50, 0.5, 1.6), ("SiO2", 50, 0.5, 1.6),
    ]
    preds = []
    for mat, gap, lod, hod in grid_004:
        assert feasible(gap, lod, hod), f"infeasible: {mat} {gap} {lod} {hod}"
        preds.append(evaluate(mat, gap, lod, hod))

    out = {
        "purpose": "T1 loop iter 1: pre-registered v2-ridge predictions for "
                   "sweep-004 (extrapolation OUTSIDE the LOO-validated box; "
                   "scoring these vs SCUFF truth is the loop's key metric)",
        "model": "eta_ridge.json v2 (LOO CV median 2.2%, max 15.6% IN-domain)",
        "in_domain_optimum": best,
        "in_domain_optimum_on_boundary": on_boundary,
        "in_domain_top5": in_domain[:5],
        "sweep_004_predictions": preds,
        "constraints": {"min_feature_m": MIN_FEATURE_M,
                        "rules": ["d-h/2 >= 5nm", "lam/2 >= 5nm"]},
    }
    dest = REPO / "data" / "t1_surrogate" / "sweep-004-predictions.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")

    print(f"in-domain optimum: {best['material']} gap={best['gap_nm']}nm "
          f"lam/d={best['lam_over_d']:.3g} h/d={best['h_over_d']:.3g} "
          f"eta={best['eta_pred']:.3f} E/A={best['E_per_A_J_m2']:.4e} J/m2 "
          f"u={best['u_mean_J_m3']:.4e} J/m3 (boundary={on_boundary})")
    for r in preds:
        print(f"  sweep-004 pred: {r['material']:4s} lod={r['lam_over_d']:<5g}"
              f"hod={r['h_over_d']:<4g} eta={r['eta_pred']:7.3f} "
              f"E/A={r['E_per_A_J_m2']:.4e} min_gap={r['min_local_gap_nm']:.0f}nm")
    print(f"wrote {dest.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
