#!/usr/bin/env python3
"""M-03 corrected re-run (Q-33 -> Q-32): frozen v3 reference numbers, CPU-only.

Applies the two Q-28 forensics fixes (theorist/2026-08-26-m03-floor-forensics.md
section 5.4) to the M-03 floor-cell protocol:

  FIX 1 (reference): grade the raw four-surface film row against the
     SCUFF-reference-state energy  E_ref_corr = E_interaction + 2*E_self,
     where E_self is one free-standing slab's own interface-interface
     energy (the term scuff-cas3D charges and the TMM reference omits).
  FIX 2 (observable, the load-bearing one): run the SAME film geometry at
     two gaps -- 0.7 nm and 7.0 nm -- holding period (L = 1.4 nm), mesh and
     the GL-32 xi grid fixed.  The self terms are gap-independent and cancel
     exactly in E(0.7) - E(7.0), so the difference is the pure interaction
     energy and phi becomes directly measurable.

Also predicts the BZ-order trend (CC-9 -> 11 -> 13) on the flat Ir row, the
largest surviving systematic (Q-28 rank 3; T1-28/Q-19 requirement).

Everything is computed with the forensics reconstruction model (imported,
not re-implemented) and pinned against the forensics artifact numbers.

Artifact: data/artifacts/m03_scuff_corrected/prereg_calc.json
Run:   python scripts/t1_m03_corrected_calc.py --all     (~10-20 min)
Check: python scripts/t1_m03_corrected_calc.py --check   (pins only, faster)
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from t1_m03_floor_forensics import (                              # noqa: E402
    C, HBAR, MESH_RESIDUAL, N8_T_STAR, PREREG_E_REF, E_planar_dense,
    E_slab_self_dense, F_planar, _cc_nodes)

OUTDIR = REPO / "data" / "artifacts" / "m03_scuff_corrected"

GAP_NEAR = 0.7e-9
GAP_FAR = 7.0e-9                 # 10x: residual interaction ~1%, TMM-predicted
T_M = N8_T_STAR * 1e-9
L_FIXED = 2.0 * GAP_NEAR         # period frozen at the NEAR row's L = 2*gap
XI_MAX = 6.0 / GAP_NEAR * C      # xi grid frozen at the NEAR row's rule
N_XI = 32

# pins from data/artifacts/m03_forensics/t1_m03_floor_forensics.json (Q-28)
PIN = {
    "e_self": -0.05061750029712894,
    "v2_flat": 1.016313256189371,
    "v2_film": 6.227566756307122,
    "e_ref_flat_dense": -0.027774973505448823,
    "e_ref_film_dense": -0.01884344376672639,
}


def E_scuff_model_g(mat, gap_m, t_m=None, self_term=True, n_xi=N_XI,
                    L=None, xi_max=None, cc_order=9, nsh=8):
    """Forensics E_scuff_model generalized: explicit period L, xi_max and
    Clenshaw-Curtis BZ order (defaults reproduce the forensics model)."""
    if L is None:
        L = 2.0 * gap_m
    if xi_max is None:
        xi_max = 6.0 / gap_m * C
    nodes, wq = np.polynomial.legendre.leggauss(n_xi)
    xi_g = 0.5 * xi_max * (nodes + 1.0)
    wq = 0.5 * xi_max * wq
    kb, g = np.pi / L, 2.0 * np.pi / L
    x, w = _cc_nodes(cc_order)
    ms = np.arange(-nsh, nsh + 1)
    gy = kb * x[:, None] + ms[None, :] * g
    wy = (kb * w)[:, None]
    total = 0.0
    for xi, wxi in zip(xi_g, wq):
        tot = 0.0
        for i in range(cc_order):
            for m in ms:
                kx = kb * x[i] + m * g
                tot += (kb * w[i]) * float(np.sum(
                    wy * F_planar(kx, gy, xi, mat, gap_m, t_m, self_term)))
        total += wxi * tot / (4.0 * np.pi ** 2)
    return HBAR * total / (2.0 * np.pi)


def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b)
        good = dev < rtol
        ok &= good
        if verbose:
            print(f"  [{'PASS' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e} (dev {dev:.1e}, rtol {rtol:.0e})")
        return good

    gate("E_self(Ir slab t*)", E_slab_self_dense("Ir", T_M), PIN["e_self"], 1e-3)
    gate("dense E_ref flat Ir 0.7", E_planar_dense("Ir", GAP_NEAR),
         PIN["e_ref_flat_dense"], 1e-3)
    gate("dense E_ref film int 0.7", E_planar_dense("Ir", GAP_NEAR, T_M),
         PIN["e_ref_film_dense"], 1e-3)
    v2f = (E_scuff_model_g("Ir", GAP_NEAR, None, False)
           * MESH_RESIDUAL / PREREG_E_REF["flat_ir_0p7"])
    gate("v2 forecast flat (GL-32)", v2f, PIN["v2_flat"], 1e-6)
    v2m = (E_scuff_model_g("Ir", GAP_NEAR, T_M, True)
           * MESH_RESIDUAL / PREREG_E_REF["film_ir_0p7"])
    gate("v2 forecast film (GL-32)", v2m, PIN["v2_film"], 1e-6)
    # FIX-2 exact-cancellation identity: self terms drop out of the model
    # difference (same L, same xi grid) to machine precision
    a = E_scuff_model_g("Ir", GAP_FAR, T_M, True, L=L_FIXED, xi_max=XI_MAX)
    b = E_scuff_model_g("Ir", GAP_FAR, T_M, False, L=L_FIXED, xi_max=XI_MAX)
    n_t = E_scuff_model_g("Ir", GAP_NEAR, T_M, True)
    n_i = E_scuff_model_g("Ir", GAP_NEAR, T_M, False)
    gate("self-term cancellation in delta", (n_t - a), (n_i - b), 1e-9)
    print(f"check: {'ALL PASS' if ok else 'FAILURES PRESENT'}")
    return ok


def compute(verbose=True) -> dict:
    e_self = E_slab_self_dense("Ir", T_M)
    e_int_near = PREREG_E_REF["film_ir_0p7"]        # frozen v1 reference
    e_int_far = E_planar_dense("Ir", GAP_FAR, T_M)  # dense TMM, interaction
    e_ref_corr = e_int_near + 2.0 * e_self
    d_e_ref = e_int_near - e_int_far

    m_flat = E_scuff_model_g("Ir", GAP_NEAR, None, False)
    m_near = E_scuff_model_g("Ir", GAP_NEAR, T_M, True)
    m_far = E_scuff_model_g("Ir", GAP_FAR, T_M, True, L=L_FIXED, xi_max=XI_MAX)
    m11 = E_scuff_model_g("Ir", GAP_NEAR, None, False, cc_order=11)
    m13 = E_scuff_model_g("Ir", GAP_NEAR, None, False, cc_order=13)

    def band(center, half=0.10):
        return [round((1 - half) * center, 4), round((1 + half) * center, 4)]

    p1 = m_flat * MESH_RESIDUAL / PREREG_E_REF["flat_ir_0p7"]
    p2 = m_near * MESH_RESIDUAL / e_ref_corr
    p3 = (m_near - m_far) * MESH_RESIDUAL / d_e_ref
    phi = (m_near - m_far) / m_flat
    phi_tmm = d_e_ref / PREREG_E_REF["flat_ir_0p7"]
    out = {
        "protocol": {
            "gap_near_nm": GAP_NEAR * 1e9, "gap_far_nm": GAP_FAR * 1e9,
            "t_star_nm": N8_T_STAR, "period_um_fixed": L_FIXED * 1e6,
            "xi_rule": "GL-32 on [0, 6/gap_near_um], BOTH gaps",
            "bzi": "CC-9 (trend rows CC-11/CC-13)",
            "mesh_residual": MESH_RESIDUAL,
        },
        "references": {
            "E_ref_flat_J_m2": PREREG_E_REF["flat_ir_0p7"],
            "E_ref_film_interaction_J_m2": e_int_near,
            "E_self_slab_J_m2": e_self,
            "E_ref_film_corrected_J_m2": e_ref_corr,
            "E_int_far_J_m2": e_int_far,
            "dE_ref_J_m2": d_e_ref,
            "far_gap_residual_share": e_int_far / e_int_near,
        },
        "model_totals_J_m2": {
            "flat_gl32_cc9": m_flat, "film_near_gl32_cc9": m_near,
            "film_far_gl32_cc9": m_far,
            "flat_gl32_cc11": m11, "flat_gl32_cc13": m13,
        },
        "predictions": {
            "P1_flat_over_ref": {"center": round(p1, 4), "ci": band(p1)},
            "P2_film_over_corrected_ref": {"center": round(p2, 4),
                                           "ci": band(p2)},
            "P3_delta_over_dE_ref": {"center": round(p3, 4), "ci": band(p3)},
            "P4_phi_delta_over_flat": {"center": round(phi, 4),
                                       "ci": band(phi),
                                       "phi_tmm": round(phi_tmm, 4)},
            "P5_mesh_drift_n6_n4": {"center": 1.000, "ci": [0.90, 1.10]},
            "P6_bz_trend": {"cc11_over_cc9": round(m11 / m_flat, 4),
                            "cc13_over_cc9": round(m13 / m_flat, 4),
                            "note": "informational, non-blocking"},
        },
    }
    if verbose:
        print(json.dumps(out["references"], indent=2))
        print(json.dumps(out["predictions"], indent=2))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    if args.check or not args.all:
        return 0 if check() else 1
    if not check():
        print("pins FAILED -- not writing artifact")
        return 1
    out = compute()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "prereg_calc.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"wrote {OUTDIR / 'prereg_calc.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
