#!/usr/bin/env python3
"""T1-27: re-fit the P1 c-law against the MATERIAL-AWARE PFA.

`docs/p1-c-law-grade.md` fits eta = a * eta_pfa^b on run-001's deep evals
and extrapolates to the trapezoid bound-corner ceiling. That regression
uses `Profile.eta_pfa()`, which applies PEC d^-3 local-gap scaling while
`eta` is normalised to a REAL-MATERIAL flat baseline -- so the fitted
exponent absorbs the material-dispersion factor on top of any genuine
diffraction law. At the champion `eta_pfa` = 271.92 even EXCEEDS the
proven closest-approach ceiling of 158.35 (see
data/research/agent_reports/theorist/2026-08-02_report.md), i.e. it is
not a valid reference at depth.

This script re-runs the same regression against `eta_pfa_material` (the
Derjaguin average of the same material's flat Lifshitz energy) and
reports both, plus the extrapolation to the bound corner under each --
checked against the G-CA ceiling, which any extrapolation must respect.

CPU-only, no Docker.

Usage:
    python scripts/t1_claw_refit.py            # fits + ceiling extrapolation
    python scripts/t1_claw_refit.py --quick    # skip the bound-corner scan
"""
from __future__ import annotations

import argparse
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "foundry" / "src"))

from foundry.profile_mesh import trapezoid                     # noqa: E402
from t1_closest_approach_bound import (eta_max,                # noqa: E402
                                       eta_pfa_material)

GAP_NM, LOD, MATERIAL = 50.0, 1.0, "Au"
DEEP_CUT = 50.0        # eta_pfa_PEC > 50, the T1-17 "deep eval" definition


def deep_evals(run: str = "run-001"):
    """Unique successful evals with eta_pfa_PEC > DEEP_CUT."""
    seen = {}
    path = ROOT / "data/t1_cmaes" / run / "evals.jsonl"
    for ln in path.read_text().splitlines():
        if not ln.strip():
            continue
        rec = json.loads(ln)
        if "meta" in rec or rec.get("status") not in ("ok", "QC_FLAG"):
            continue
        if "eta" in rec and rec.get("params"):
            seen[rec["config_hash"]] = rec
    out = []
    for rec in seen.values():
        p = rec["params"]
        prof = trapezoid(p["hod"], LOD, p["f"], p["alpha_deg"], p["r_nm"], GAP_NM)
        e_pec = prof.eta_pfa()
        if e_pec > DEEP_CUT:
            out.append((rec["eta"], e_pec,
                        eta_pfa_material(prof, GAP_NM, MATERIAL), p["hod"]))
    return np.array(sorted(out, key=lambda r: r[1])), len(seen)


def powerlaw(x, y):
    """Fit y = a x^b in log-log. Returns (a, b, R2, se_b)."""
    lx, ly = np.log(x), np.log(y)
    b, la = np.polyfit(lx, ly, 1)
    resid = ly - (la + b * lx)
    r2 = 1.0 - np.sum(resid ** 2) / np.sum((ly - ly.mean()) ** 2)
    se = np.sqrt(np.sum(resid ** 2) / (len(x) - 2) / np.sum((lx - lx.mean()) ** 2))
    return float(np.exp(la)), float(b), float(r2), float(se)


def bound_corner(n_coarse: int = 9, n_fine: int = 7):
    """Max-eta_pfa geometry inside the CMA-ES search box (the 'ceiling').

    Coarse scan over the normalised [0,1]^4 box (constraints live in
    to_physical), then a local refinement around the winner.
    """
    from t1_cmaes import make_profile, to_physical

    def scan(centres, half):
        best = None
        axes = [np.clip(np.linspace(c - half, c + half, n_fine), 0, 1)
                if half else np.linspace(0, 1, n_coarse) for c in centres]
        for x in product(*axes):
            try:
                phys = to_physical(list(x))
                prof = make_profile(phys)
                ep = prof.eta_pfa()
            except Exception:                      # infeasible geometry
                continue
            if best is None or ep > best[0]:
                best = (ep, list(x), phys, prof)
        return best

    best = scan([None] * 4, 0)
    for half in (0.12, 0.03):
        best = scan(best[1], half) or best
    return best


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()

    D, n_all = deep_evals()
    eta, e_pec, e_mat, hod = D[:, 0], D[:, 1], D[:, 2], D[:, 3]
    print(f"run-001: {n_all} unique successful evals, "
          f"{len(D)} deep (eta_pfa_PEC > {DEEP_CUT:g})\n")

    print(f"{'eta':>8}{'pfa_PEC':>10}{'pfa_MAT':>9}{'g_PEC':>8}{'g_MAT':>8}"
          f"{'hod':>8}{'eta_max':>9}{'fill':>7}{'headrm':>8}")
    for e, ep, em, h in D:
        emax = eta_max(GAP_NM, h, MATERIAL)
        # fill  = how much of the ceiling the LOCAL-ADDITIVE part already claims
        # headrm = the largest g_MAT the ceiling still permits at this geometry
        print(f"{e:>8.3f}{ep:>10.2f}{em:>9.2f}{e/ep:>8.3f}{e/em:>8.3f}"
              f"{h:>8.4f}{emax:>9.2f}{em / emax:>7.3f}{emax / em:>8.3f}")

    a1, b1, r21, se1 = powerlaw(e_pec, eta)
    a2, b2, r22, se2 = powerlaw(e_mat, eta)
    print(f"\nc-law vs eta_pfa PEC : eta = {a1:.4f} * X^{b1:.4f}  "
          f"R2={r21:.4f}  b 95% CI [{b1 - 1.96 * se1:.3f}, {b1 + 1.96 * se1:.3f}]")
    print(f"c-law vs eta_pfa MAT : eta = {a2:.4f} * X^{b2:.4f}  "
          f"R2={r22:.4f}  b 95% CI [{b2 - 1.96 * se2:.3f}, {b2 + 1.96 * se2:.3f}]")

    g_pec, g_mat = eta / e_pec, eta / e_mat
    print(f"\ng_PEC: mean {g_pec.mean():.4f} sd {g_pec.std():.4f} "
          f"cv {100 * g_pec.std() / g_pec.mean():.1f}%  "
          f"range [{g_pec.min():.3f}, {g_pec.max():.3f}]")
    print(f"g_MAT: mean {g_mat.mean():.4f} sd {g_mat.std():.4f} "
          f"cv {100 * g_mat.std() / g_mat.mean():.1f}%  "
          f"range [{g_mat.min():.3f}, {g_mat.max():.3f}]")

    if args.quick:
        return 0

    ep_c, _x, phys, prof = bound_corner()
    em_c = eta_pfa_material(prof, GAP_NM, MATERIAL)
    ceil = eta_max(GAP_NM, phys["hod"], MATERIAL)
    print(f"\nbound-corner ceiling geometry: hod={phys['hod']:.4f} "
          f"f={phys['f']:.4f} alpha={phys['alpha_deg']:.2f} r={phys['r_nm']:.3f}")
    print(f"  eta_pfa_PEC = {ep_c:.1f}   eta_pfa_MAT = {em_c:.2f}   "
          f"s_min = {(1 - prof.max_z()) * GAP_NM:.3f} nm")
    print(f"  G-CA ceiling eta_max = {ceil:.2f}  <-- any extrapolation must respect this")
    print(f"  PFA fill = {em_c / ceil:.3f}  =>  the ceiling permits g_MAT <= "
          f"{ceil / em_c:.3f}, but the deep evals measure {g_mat.mean():.3f}")

    print("\nextrapolation to the bound corner:")
    for lbl, val in (("PEC-fit      ", a1 * ep_c ** b1),
                     ("MAT-fit      ", a2 * em_c ** b2),
                     ("const-g_MAT  ", g_mat.mean() * em_c)):
        flag = "  *** EXCEEDS G-CA CEILING" if val > ceil else ""
        print(f"  {lbl}: eta = {val:7.1f}   ({val / ceil:5.1%} of ceiling){flag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
