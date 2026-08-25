#!/usr/bin/env python3
"""M-03 (Q-20) prereg support: frozen reference numbers, CPU-only.

Rows (all 2D lattice L = 2*gap, legacy sweep-001 protocol: MESH_N=4,
BZI CC-9, GL-10 xi on [0, 6/gap_um]):
  R1 flat PEC        gap 0.7 nm   (scale certification)
  R2 flat Au bulk    gap 50 nm    (material-path anchor, rho_Au)
  R3 flat Ir bulk    gap 0.7 nm   (floor gap, bulk)
  R4 two free-standing Ir films t* = 0.5203 nm, gap 0.7 nm (N8 floor cell)

For each: converged reference E/A (analytic PEC / Lifshitz / symmetric-slab
TMM with lifshitz_ref eps models == SCUFF MATERIAL blocks) and the 2D-CC9
Brillouin-zone factor from the T1-28 model (scripts/t1_pec_quadrature_check.py
method), evaluated with the runner's own GL-10 xi grid. Predicted SCUFF/ref
= CC9_factor x MESH_RESIDUAL (sweep-001: measured/model = 1.02714/1.03430).
phi = E_film_pair / E_bulk_pair at the same gap (finite-thickness check).

Artifact: data/artifacts/t1_m03_prereg_calc.json
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import HBAR, C, eps_au, eps_ir, pec  # noqa: E402

T_STAR_NM = 0.5202843282806653       # N8 artifact t_star_corrected_nm
MESH_RESIDUAL = 1.02714 / 1.03430    # sweep-001 PEC controls vs CC9 model


def refl(material, xi, kap, t_m=None):
    """(r_TM, r_TE) of a half-space, or of a free-standing slab (t_m set)."""
    if material == "PEC":
        return 1.0, -1.0
    eps = {"Au": eps_au, "Ir": eps_ir}[material](xi)
    xc = xi / C
    k1 = np.sqrt(kap ** 2 + (eps - 1.0) * xc * xc)
    r_tm = (eps * kap - k1) / (eps * kap + k1)
    r_te = (kap - k1) / (kap + k1)
    if t_m is not None:
        ex = np.exp(-2.0 * k1 * t_m)
        r_tm = r_tm * (1.0 - ex) / (1.0 - r_tm * r_tm * ex)
        r_te = r_te * (1.0 - ex) / (1.0 - r_te * r_te * ex)
    return r_tm, r_te


def F(kx, ky, xi, material, gap_m, t_m=None):
    """sum_pol ln(1 - r^2 e^{-2 kap gap}) at transverse k, imaginary freq xi."""
    kap = np.sqrt(kx * kx + ky * ky + (xi / C) ** 2)
    e = np.exp(-2.0 * kap * gap_m)
    r_tm, r_te = refl(material, xi, kap, t_m)
    return np.log1p(-r_tm * r_tm * e) + np.log1p(-r_te * r_te * e)


def E_ref(material, gap_m, t_m=None):
    """Converged E/A (J/m^2): radial k integral + dense xi integral."""
    def g(xi):
        ks = np.geomspace(1e-4 / gap_m, 60.0 / gap_m, 2500)
        return integrate.trapezoid(F(ks, 0.0, xi, material, gap_m, t_m) * ks,
                                   ks) / (4.0 * np.pi ** 2)
    xm = 6.0 / gap_m * C            # runner xi_max in rad/s (6/gap_um scaled)
    xs = np.geomspace(xm * 1e-6, xm * 3.0, 2500)
    return HBAR * integrate.trapezoid([g(x) for x in xs], xs)


def cc_nodes(n):
    j = np.arange(n)
    x = np.cos(np.pi * j / (n - 1))
    w = np.zeros(n)
    for i in range(n):
        s = 0.0
        for k in range(1, (n - 1) // 2 + 1):
            s += (2.0 if 2 * k != n - 1 else 1.0) / (4.0 * k * k - 1) \
                 * np.cos(2.0 * np.pi * k * j[i] / (n - 1))
        w[i] = 2.0 / (n - 1) * (1.0 - s)
    w[0] /= 2.0
    w[-1] /= 2.0
    return x, w


def cc9_factor(material, gap_m, t_m=None, nsh=8):
    """(GL-10 xi + 2D CC-9 BZ folded) / (GL-10 xi + exact k): the BZ factor."""
    L = 2.0 * gap_m
    xm = 6.0 / gap_m * C
    nodes, wq = np.polynomial.legendre.leggauss(10)
    xi_g = 0.5 * xm * (nodes + 1.0)
    kb, g = np.pi / L, 2.0 * np.pi / L
    x, w = cc_nodes(9)
    ms = np.arange(-nsh, nsh + 1)
    gx = (kb * x[:, None] + ms[None, :] * g)          # (9, 17)
    num = den = 0.0
    for xi, wxi in zip(xi_g, wq):
        # CC-9 tensor over folded shells (vectorized over one axis)
        tot = 0.0
        for i in range(9):
            for m in ms:
                kx = kb * x[i] + m * g
                vals = F(kx, gx, xi, material, gap_m, t_m)   # broadcast (9,17)
                tot += (kb * w[i]) * np.sum((kb * w)[:, None] * vals)
        num += wxi * tot / (4.0 * np.pi ** 2)
        ks = np.geomspace(1e-4 / gap_m, 60.0 / gap_m, 2500)
        den += wxi * integrate.trapezoid(
            F(ks, 0.0, xi, material, gap_m, t_m) * ks, ks) / (2.0 * np.pi)
    return num / den


def main():
    t_m = T_STAR_NM * 1e-9
    rows = {
        "flat_pec_0p7": ("PEC", 0.7e-9, None),
        "flat_au_50": ("Au", 50e-9, None),
        "flat_ir_0p7": ("Ir", 0.7e-9, None),
        "film_ir_0p7": ("Ir", 0.7e-9, t_m),
    }
    out = {"t_star_nm": T_STAR_NM, "mesh_residual": MESH_RESIDUAL,
           "protocol": "2D lattice L=2*gap, MESH_N=4, BZI CC-9, GL-10 xi",
           "rows": {}}
    for name, (mat, gap, tt) in rows.items():
        e = E_ref(mat, gap, tt)
        f = cc9_factor(mat, gap, tt)
        pred = f * MESH_RESIDUAL
        out["rows"][name] = {
            "material": mat, "gap_nm": gap * 1e9,
            "t_nm": None if tt is None else tt * 1e9,
            "E_ref_J_m2": e, "cc9_factor": f,
            "predicted_scuff_over_ref": pred,
            "predicted_ci": [0.9 * pred, 1.1 * pred],
        }
        print(f"{name:<14} E_ref={e:.6e} J/m2  CC9={f:.4f}  "
              f"pred={pred:.4f}  CI=[{0.9*pred:.4f}, {1.1*pred:.4f}]")
    # sanity anchors
    out["sanity"] = {
        "pec_0p7_ref_over_analytic": out["rows"]["flat_pec_0p7"]["E_ref_J_m2"] / pec(0.7e-9),
        "rho_au_50": out["rows"]["flat_au_50"]["E_ref_J_m2"] / pec(50e-9),
        "cc9_pec_scale_invariance_vs_t128_50nm": out["rows"]["flat_pec_0p7"]["cc9_factor"] / 1.0343,
    }
    phi = out["rows"]["film_ir_0p7"]["E_ref_J_m2"] / out["rows"]["flat_ir_0p7"]["E_ref_J_m2"]
    phi_cc = phi * out["rows"]["film_ir_0p7"]["cc9_factor"] / out["rows"]["flat_ir_0p7"]["cc9_factor"]
    out["phi_tmm"] = phi
    out["phi_predicted_scuff"] = phi_cc
    out["phi_ci"] = [0.9 * phi_cc, 1.1 * phi_cc]
    print(f"\nsanity: PEC0.7 ref/analytic = {out['sanity']['pec_0p7_ref_over_analytic']:.4f}  "
          f"rho_Au(50) = {out['sanity']['rho_au_50']:.5f} (grid ref 0.35544)")
    print(f"phi_TMM = {phi:.4f}   phi_predicted_scuff = {phi_cc:.4f}  "
          f"CI [{0.9*phi_cc:.4f}, {1.1*phi_cc:.4f}]")
    (REPO / "data/artifacts/t1_m03_prereg_calc.json").write_text(
        json.dumps(out, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
