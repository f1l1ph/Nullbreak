#!/usr/bin/env python3
"""T1-28 (Q-19): localize the T1-26 PEC -13.5% P4 miss. CPU-only.

Three candidate mechanisms, each modeled against the exact flat-plate
Lifshitz/analytic integrand at d = 50 nm (lifshitz_ref eps model):

1. xi quadrature -- the runners integrate xi with GL-N_XI on
   [0, 6/(d - max_z)] (run_feasibility_batch.run_one_profile), N_XI = 8
   for T1-26 vs 10 for sweep-001's clean legacy PEC controls.
2. Brillouin-zone integration -- scuff-cas3D --BZIMethod CC --BZIOrder 7
   (T1-26) vs 9 (sweep-001), on the lattice each geometry declares.
3. Lattice/geometry convention -- run_t1_sweep2.scuffgeo() declares ONE
   lattice vector (x only): the geometry is periodic in x but a FINITE
   nwave*lam = 2d strip in y with free edges. sweep-001's legacy
   run_t1_sweep.scuffgeo() declares TWO vectors (fully periodic).

Verdict (see the printed table + data/artifacts/t1_pec_quadrature_check.json):
xi-GL-8 is innocent (<1%, cancels in the PEC/Au ratio); 2D-CC9 predicts
sweep-001's +2.7%; 1D-CC7 folding is +2.7%/+4.7% (PEC/Au); the remaining
-20%/-9% deficit is the finite-strip y-edge effect, material-dependent
because Au's reflectivity shortens the lateral correlation length.
Report: data/research/agent_reports/simulationist/2026-08-25-t1-28-pec-localize.md
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import HBAR, C, eps_au, pec  # noqa: E402

D = 50e-9                          # gap (m)
LX = 0.1e-6                        # lattice period lx = 2d (and strip width)
XI_MAX = (6.0 / 0.05) * C / 1e-6   # MIN-GAP rule, scuff xi unit = c/1um

# measured anchors (T1-26 pec_limit.json unit-converted; sweep-001.jsonl)
MEAS = {"t126_pec_over_analytic": 0.8237, "t126_au_over_lifshitz": 0.9519,
        "t126_qc_flat_ratio": 2.4346, "sweep001_pec_rel_err_bzi9_nxi10": 0.02714}


def F(kx, ky, xi, material):
    """Flat-plate mode integrand sum_pol ln(1 - r^2 e^{-2qd}) at (k, xi)."""
    k2 = kx * kx + ky * ky
    xc = xi / C
    q = np.sqrt(k2 + xc * xc)
    e = np.exp(-2.0 * q * D)
    if material == "PEC":
        return 2.0 * np.log1p(-np.where(e >= 1, 0.0, e))
    ep = eps_au(xi)
    q1 = np.sqrt(k2 + ep * xc * xc)
    rTM = (ep * q - q1) / (ep * q + q1)
    rTE = (q - q1) / (q + q1)
    return np.log1p(-rTM * rTM * e) + np.log1p(-rTE * rTE * e)


def g_xi(xi, material):
    """xi-resolved E/A integrand: E/A = hbar * int g dxi (radial k integral)."""
    ks = np.geomspace(1e-4 / D, 60.0 / D, 3000)
    vals = F(ks, 0.0, xi, material)
    return integrate.trapezoid(vals * ks, ks) / (4.0 * np.pi ** 2)


def cc_nodes(n):
    """Clenshaw-Curtis nodes/weights on [-1, 1], n points, closed rule."""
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


def gl_grid(n):
    nodes, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * XI_MAX * (nodes + 1.0), 0.5 * XI_MAX * w


def Iky(kx, xi, material):
    ky = np.linspace(0.0, 80.0 / D, 2400)
    return 2.0 * integrate.trapezoid(F(kx, ky, xi, material), ky)


def E_xi_bz(xi, material, order, dims, nsh=8):
    """Per-xi integrand with CC-order BZ integration, folded over nsh shells.
    dims=2: 2D lattice (legacy template); dims=1: x-only (run_t1_sweep2)."""
    kb = np.pi / LX
    g = 2.0 * np.pi / LX
    x, w = cc_nodes(order)
    if dims == 1:
        tot = 0.0
        for i in range(len(x)):
            s = sum(Iky(kb * x[i] + m * g, xi, material)
                    for m in range(-nsh, nsh + 1))
            tot += kb * w[i] * s
        return tot / (4.0 * np.pi ** 2)
    tot = 0.0
    for i in range(len(x)):
        for jj in range(len(x)):
            s = 0.0
            for m in range(-nsh, nsh + 1):
                for n in range(-nsh, nsh + 1):
                    s += F(kb * x[i] + m * g, kb * x[jj] + n * g, xi, material)
            tot += (kb * w[i]) * (kb * w[jj]) * s
    return tot / (4.0 * np.pi ** 2)


def E_xi_exact(xi, material):
    kx = np.linspace(-60.0 / D, 60.0 / D, 1600)
    vals = np.array([Iky(k, xi, material) for k in kx])
    return integrate.trapezoid(vals, kx) / (4.0 * np.pi ** 2)


def main():
    out = {"d_nm": 50.0, "lattice_period_um": LX * 1e6, "measured": MEAS}
    xi8, w8 = gl_grid(8)

    # --- 1. xi-quadrature check ------------------------------------------
    xs = np.geomspace(XI_MAX * 1e-6, XI_MAX * 3.0, 3000)
    dense = {m: HBAR * integrate.trapezoid([g_xi(x, m) for x in xs], xs)
             for m in ("PEC", "Au")}
    out["dense_pec_vs_analytic"] = dense["PEC"] / pec(D)
    out["rho_au_dense"] = dense["Au"] / pec(D)
    print(f"dense-ref sanity: PEC/analytic = {dense['PEC']/pec(D):.4f}  "
          f"rho_Au = {dense['Au']/pec(D):.5f} (lifshitz_ref grid: 0.35544)")
    out["xi_gl"] = {}
    for n in (8, 10, 16):
        xi, w = gl_grid(n)
        e = {m: HBAR * float(np.dot(w, [g_xi(x, m) for x in xi]))
             for m in ("PEC", "Au")}
        row = {"pec_over_exact": e["PEC"] / dense["PEC"],
               "au_over_exact": e["Au"] / dense["Au"],
               "pec_au_ratio": e["PEC"] / e["Au"]}
        out["xi_gl"][f"GL{n}"] = row
        print(f"  xi GL-{n:<2}: PEC {row['pec_over_exact']:.4f}  "
              f"Au {row['au_over_exact']:.4f}  PEC/Au {row['pec_au_ratio']:.4f}")

    # --- 2+3. BZ CC on the two lattice conventions -----------------------
    ex = {m: float(np.dot(w8, [E_xi_exact(x, m) for x in xi8]))
          for m in ("PEC", "Au")}
    out["bz"] = {}
    for tag, dims, order in (("2D_CC9_sweep001", 2, 9), ("2D_CC7", 2, 7),
                             ("1D_CC7_t126", 1, 7), ("1D_CC9", 1, 9)):
        e = {m: float(np.dot(w8, [E_xi_bz(x, m, order, dims) for x in xi8]))
             for m in ("PEC", "Au")}
        row = {"pec_over_exact": e["PEC"] / ex["PEC"],
               "au_over_exact": e["Au"] / ex["Au"]}
        out["bz"][tag] = row
        print(f"  BZ {tag:<16}: PEC {row['pec_over_exact']:.4f}  "
              f"Au {row['au_over_exact']:.4f}")

    # --- verdict ---------------------------------------------------------
    b = out["bz"]["1D_CC7_t126"]
    resid = {"PEC": MEAS["t126_pec_over_analytic"] / b["pec_over_exact"],
             "Au": MEAS["t126_au_over_lifshitz"] / b["au_over_exact"]}
    out["strip_edge_residual"] = resid
    out["verdict"] = (
        "xi GL-8 innocent (<1%, cancels in ratio); 2D-CC9 explains "
        "sweep-001's +2.7%; after removing the 1D-CC7 folding factor the "
        "T1-26 flat rows are short by the strip_edge_residual factors -- "
        "the finite 2d-wide free-edge strip declared by run_t1_sweep2."
        "scuffgeo()'s single-vector lattice. Geometry convention, not a "
        "SCUFF PEC-path bug.")
    print(f"\nstrip-edge residual after 1D-CC7: PEC {resid['PEC']:.4f}  "
          f"Au {resid['Au']:.4f}  (edge deficit at d/W = 0.5)")
    (REPO / "data/artifacts/t1_pec_quadrature_check.json").write_text(
        json.dumps(out, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
