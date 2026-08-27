#!/usr/bin/env python3
"""Q-38 -- finite-temperature Lifshitz at T2 demand-side scales.

Extends scripts/t1_finite_temp.py (Matsubara free energy, 2026-08-26) from
the T1 working gaps (0.7-5 nm) to the T2 pocket scale s in {0.5, 1, 5} um:

(1) Lifshitz ENERGY and PRESSURE for the flat bulk-Au pair and the periodic
    [Ir(t)|vac(s)] N8-type stack at T = 0 and T = 300 K, with the full
    stress decomposition of record (Q-18 t1_stress_tensor.py conventions:
    p_z = -dF/ds, rho_bar = F/s gap-attributed, p_par = (rho_bar - p_z)/2
    from EM tracelessness, eta = p_z/rho_bar).  Ratios F(300)/F(0) and
    p(300)/p(0) per row.  The INTERNAL energy U = F - T dF/dT is carried
    alongside F: in the classical regime the free-energy gain is entropic
    (U_classical -> 0) and T00 -- the quantity T2 demand is stated in -- is
    U-like, not F-like.

(2) The three T2 family classes with on-disk demand triples (lentz_smoothed,
    gen_alcubierre, warp_shell; frozen numbers from
    data/t2_demand/demand_vs_ceiling.json): Ford-Roman ceiling A/tau^4 at
    both temperatures and the % shift of the demand-vs-ceiling ratio.
    Both rho_req (classical GR solve of a metric ansatz) and the vacuum
    worldline-QI ceiling are temperature-independent as used on the record;
    the shift is identically zero and is COMPUTED as such, not asserted --
    the T-dependent member of the T2 comparison is the SUPPLY, quantified
    in part (1) and via the ambient blackbody density.

Verify-briefs corrections (dispatch vs frozen record) are listed in the
report; the load-bearing one: the dispatch's "vdb_pocket" has no on-disk
rho_req/tau (S1-B runs 2026-08-28..09-05), so the third family class on
disk (warp_shell) is used instead.

T = 0 baselines are Richardson limits of the SAME Matsubara pipeline
(sub = 1..16), per the finite-temp method note of record: differencing
against an independently-quadratured T = 0 routine measures quadrature,
not temperature.  At um gaps the thermal term is O(1)-to-dominant, so this
matters less than at nm gaps, but the pipeline is kept identical.

Usage
-----
    python scripts/t2_finite_temp.py --check          # pin battery (~2 min)
    python scripts/t2_finite_temp.py --all --json     # full artifact
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import (                                          # noqa: E402
    C, HBAR, K_B, K_GRID, XI_CUT_FACTOR, _flat_I, _richardson, eps_au,
    eps_ir, lifshitz_E_per_A, matsubara_spacing, pec, thermal_wavelength)
from t1_finite_temp import (                                        # noqa: E402
    _kap_quad, _stack_r, ideal_metal_F, k_grid_for, stack_E_add_T,
    stack_E_add_xi)
from t1_floor_volumetric import M_PERIODS, N_QUAD, e_add, VAC       # noqa: E402
from lifshitz_multilayer import _fresnel                            # noqa: E402
import t1_stress_tensor as q18                                      # noqa: E402

NM, UM = 1e-9, 1e-6
T_ROOM = 300.0
SUBS = (1, 2, 4, 8, 16)
ZETA3 = 1.2020569031595943
S_ROWS_UM = [0.5, 1.0, 5.0]
# Stack film thickness: t/s frozen at the large-gap end of the N8 t* rule
# (0.597 at s = 5 nm, m03-forensics).  At um gaps t = 0.3-3 um >> the Ir
# skin depth c/w_p ~ 22 nm, so the stack sits in the thick-film limit and
# the choice is uncritical; pin P6 measures the residual t-dependence.
T_OVER_S = 0.597
A_QI = 3 * HBAR / (32 * np.pi**2 * C**3)      # 3.7178e-62 J s^4/m^3 (Q-18)
A_RAD = 7.5657e-16                            # J/m^3 K^4 blackbody constant
DT_U = 10.0                                   # K, central step for U = F-T dF/dT

OUT_DIR = ROOT / "data" / "artifacts" / "q38"
OUT_JSON = OUT_DIR / "finite_temp_t2.json"
DEMAND_JSON = ROOT / "data" / "t2_demand" / "demand_vs_ceiling.json"

# The three family classes with on-disk demand triples (frozen Q-18 rows).
FAMILY_ROWS = ["lentz_smoothed champion", "gen_alcubierre best",
               "warp_shell_tov best"]


# =========================================================================
# flat pair: Matsubara PRESSURE (mirrors lifshitz_ref._flat_I / .._E_per_A_T)
# =========================================================================
def _flat_P(xi, d, eps_fn, k, lk, xi_probe=1.0, n0_mode="analytic"):
    """Inner pressure integral I_P(xi) = int k dk 2 kappa sum_p r^2 x/(1-r^2 x),
    same Fresnel algebra, n = 0 handling and log-k trapezoid as _flat_I."""
    xi = np.atleast_1d(np.asarray(xi, dtype=float))[:, None]
    zero = xi <= 0.0
    xi_eps = np.where(zero, xi_probe, xi)
    xi_kin = xi_eps if n0_mode == "tiny" else np.where(zero, 0.0, xi)
    e = np.asarray(eps_fn(xi_eps), dtype=float)
    k0 = xi_kin / C
    k0m = xi_eps / C
    kap = np.sqrt(k**2 + k0**2)
    kap1 = np.sqrt(k**2 + e * k0m**2)
    rTM = (e * kap - kap1) / (e * kap + kap1)
    rTE = (kap - kap1) / (kap + kap1)
    x = np.exp(-2 * kap * d)
    f = 2 * kap * (rTM**2 * x / (1 - rTM**2 * x)
                   + rTE**2 * x / (1 - rTE**2 * x))
    return integrate.trapezoid(f * k * k, lk, axis=1)


def lifshitz_P_per_A_T(d, eps_fn, T, sub=1, xi_max=None, k_grid=None,
                       xi_probe=1.0, n0_mode="analytic", chunk=4096):
    """Gap T_zz (J/m^3, negative = attraction) at temperature T: the exact
    -dF/dd of lifshitz_E_per_A_T, obtained by differentiating the log1p
    integrand analytically (Q-18 lifshitz_P_per_A pattern, Matsubara sum)."""
    if k_grid is None:
        k_grid = k_grid_for(d)
    delta = matsubara_spacing(T) / sub
    if xi_max is None:
        xi_max = XI_CUT_FACTOR * C / d
    n_max = int(np.ceil(xi_max / delta))
    lk = np.linspace(np.log(k_grid[0]), np.log(k_grid[1]), k_grid[2])
    k = np.exp(lk)
    total = 0.5 * float(_flat_P(np.zeros(1), d, eps_fn, k, lk,
                                xi_probe, n0_mode)[0])
    for start in range(1, n_max + 1, chunk):
        ns = np.arange(start, min(start + chunk, n_max + 1), dtype=float)
        total += float(np.sum(_flat_P(ns * delta, d, eps_fn, k, lk,
                                      xi_probe, n0_mode)))
    return -HBAR * delta / (4 * np.pi**2) * total


def flat_F_T(d, eps_fn, T, sub=1, **kw):
    """lifshitz_E_per_A_T with the adaptive um-gap k grid."""
    from lifshitz_ref import lifshitz_E_per_A_T
    kw.setdefault("k_grid", k_grid_for(d))
    return lifshitz_E_per_A_T(d, eps_fn, T, sub=sub, **kw)


def _rich(fn, subs=SUBS):
    vals = [fn(s) for s in subs]
    v0, p, res = _richardson(vals, list(subs))
    return v0, {"subs": list(subs), "vals": vals, "p": p, "rel_residual": res}


# =========================================================================
# stack: gap-resolved energy + pressure kernels (t1_finite_temp._stack_kernel
# with the varied gap d decoupled from the frozen deep-stack period s)
# =========================================================================
def _stack_gap_kernel(xi, d_m, s_m, t_m, eps_plate, m_per, kap_extra,
                      xi_probe=1.0, deriv=False):
    """kappa-integrand of [vac | Ir(t) | gap d | frozen (Ir t | vac s)-stack].

    deriv=False: kappa * sum_p log1p(-R_p x)      (energy; d = s -> E_add)
    deriv=True : 2 kappa^2 * sum_p R_p x/(1-R_p x)  (= -d/dd of the above)
    Frozen-deep-stack derivative isolates the pressure in ONE gap (Q-18
    stack_gap_pressure convention)."""
    xi = np.atleast_1d(np.asarray(xi, dtype=float))[:, None]
    zero = xi <= 0.0
    xi_eps = np.where(zero, xi_probe, xi)
    e = np.asarray(eps_plate(xi_eps), dtype=float)
    k0 = np.where(zero, 0.0, xi) / C
    kap = k0 + kap_extra[None, :]
    kap_p = np.sqrt(kap**2 + (e - 1.0) * (xi_eps / C)**2)
    one = np.ones_like(e)
    r_up = _stack_r([one, e, one], [kap, kap_p, kap], [t_m])
    r_lo = _stack_r([one] + [e, one] * m_per + [e],
                    [kap] + [kap_p, kap] * m_per + [kap_p],
                    [t_m, s_m] * m_per)
    ex = np.exp(-2.0 * kap * d_m)
    if deriv:
        return 2 * kap**2 * (r_up[0] * r_lo[0] * ex
                             / (1 - r_up[0] * r_lo[0] * ex)
                             + r_up[1] * r_lo[1] * ex
                             / (1 - r_up[1] * r_lo[1] * ex))
    return kap * (np.log1p(-r_up[0] * r_lo[0] * ex)
                  + np.log1p(-r_up[1] * r_lo[1] * ex))


def stack_gap_quad_xi(xi_nodes, xi_weights, d_nm, s_nm, t_nm, deriv=False,
                      eps_plate=eps_ir, m_per=M_PERIODS, n_kap=N_QUAD,
                      chunk=2048):
    """xi-quadrature of the gap-resolved stack energy (J/m^2) or, with
    deriv=True, pressure p_z = -dE/dd (J/m^3)."""
    d_m, s_m, t_m = d_nm * NM, s_nm * NM, t_nm * NM
    kap_extra, dkap = _kap_quad(s_m, n_kap)
    xi_nodes = np.asarray(xi_nodes, dtype=float)
    xi_weights = np.asarray(xi_weights, dtype=float)
    total = 0.0
    for i in range(0, xi_nodes.size, chunk):
        sl = slice(i, i + chunk)
        ker = _stack_gap_kernel(xi_nodes[sl], d_m, s_m, t_m, eps_plate,
                                m_per, kap_extra, deriv=deriv)
        total += float(np.dot(ker @ dkap, xi_weights[sl]))
    pref = HBAR / (4 * np.pi**2) * total
    return -pref if deriv else pref


def _matsubara_nodes(T, sub, xi_max):
    delta = matsubara_spacing(T) / sub
    n_max = int(np.ceil(xi_max / delta))
    nodes = np.arange(0, n_max + 1, dtype=float) * delta
    w = np.full(nodes.size, delta)
    w[0] = 0.5 * delta
    return nodes, w


def stack_gap_T(d_nm, s_nm, t_nm, T, sub=1, deriv=False, xi_max=None, **kw):
    if xi_max is None:
        xi_max = XI_CUT_FACTOR * C / (s_nm * NM)
    nodes, w = _matsubara_nodes(T, sub, xi_max)
    return stack_gap_quad_xi(nodes, w, d_nm, s_nm, t_nm, deriv=deriv, **kw)


# =========================================================================
# derived rows (Q-18 conventions)
# =========================================================================
def internal_U(F_fn, T, dT=DT_U):
    """U = F - T dF/dT by central difference (F(T) is smooth; the xi_max
    tail crossing n_max is < 1e-9 by pin P5)."""
    return F_fn(T) - T * (F_fn(T + dT) - F_fn(T - dT)) / (2 * dT)


def stress_row(F0, F300, P0, P300, s_m, U300=None):
    def one(F, P):
        rho = F / s_m
        return dict(rho_bar=rho, p_z=P, p_par=0.5 * (rho - P),
                    eta=P / rho, nec_z=rho + P, nec_par=rho + 0.5 * (rho - P))

    r0, r300 = one(F0, P0), one(F300, P300)
    out = dict(F_T0=F0, F_300K=F300, ratio_F=F300 / F0,
               p_z_T0=P0, p_z_300K=P300, ratio_p_z=P300 / P0,
               ratio_p_par=r300["p_par"] / r0["p_par"],
               T0=r0, T300=r300)
    if U300 is not None:
        out["U_300K"] = U300
        out["ratio_U"] = U300 / F0
        out["rho_U_300K"] = U300 / s_m
    return out


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True):
    ok = True
    res = {}

    def gate(name, a, b, rtol, note=""):
        nonlocal ok
        dev = abs(a - b) / abs(b) if b else abs(a - b)
        good = bool(dev < rtol)
        ok = ok and good
        res[name] = {"a": float(a), "b": float(b), "dev": float(dev),
                     "tol": rtol, "pass": good}
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e} (dev {dev:.2e} < {rtol:g}) {note}")
        return good

    if verbose:
        print("P1: pressure kernel == -dF/ds (fixed xi_max across the "
              "difference), Au + Ir stack, T = 300 K and sub = 8")
    for d_um, eps_fn, tag in ((0.5, eps_au, "Au0.5um"), (5.0, eps_au,
                                                         "Au5um")):
        d = d_um * UM
        xm = XI_CUT_FACTOR * C / d
        for sub in (1, 8):
            h = 1e-3 * d
            fd = -(flat_F_T(d + h, eps_fn, T_ROOM, sub, xi_max=xm,
                            k_grid=k_grid_for(d))
                   - flat_F_T(d - h, eps_fn, T_ROOM, sub, xi_max=xm,
                              k_grid=k_grid_for(d))) / (2 * h)
            gate(f"flat-pz-vs-fd-{tag}-sub{sub}",
                 lifshitz_P_per_A_T(d, eps_fn, T_ROOM, sub, xi_max=xm),
                 fd, 2e-3)
    s_nm = 0.5 * UM / NM
    t_nm = T_OVER_S * s_nm
    h = 1e-3 * s_nm
    fd = -(stack_gap_T(s_nm + h, s_nm, t_nm, T_ROOM)
           - stack_gap_T(s_nm - h, s_nm, t_nm, T_ROOM)) / (2 * h * NM)
    gate("stack-pz-vs-fd-0.5um", stack_gap_T(s_nm, s_nm, t_nm, T_ROOM,
                                             deriv=True), fd, 2e-3)

    if verbose:
        print("P2: T -> 0 limits vs the committed T = 0 machinery")
    d = 100 * NM
    big = lambda xi: np.full_like(np.asarray(xi, float), 1e8)  # noqa: E731
    p0, _ = _rich(lambda s: lifshitz_P_per_A_T(d, big, T_ROOM, s))
    gate("pz-T0-PEC-100nm", p0, q18.pec_pressure(d), 5e-3)
    p0, _ = _rich(lambda s: lifshitz_P_per_A_T(5 * NM, eps_ir, T_ROOM, s,
                                               k_grid=K_GRID))
    gate("pz-T0-vs-Q18-Ir-5nm", p0, q18.lifshitz_P_per_A(5 * NM, eps_ir),
         1e-2, "(Q-18 direct integral, independent grids)")
    e0, _ = _rich(lambda s: flat_F_T(5 * NM, eps_au, T_ROOM, s,
                                     k_grid=K_GRID))
    gate("F-T0-vs-integral-Au-5nm", e0, lifshitz_E_per_A(5 * NM, eps_au),
         1e-3)

    if verbose:
        print("P3: stack machinery -- gap kernel at d = s == stack_E_add_T "
              "== e_add on GL nodes; T0 pressure vs Q-18 stack pressure")
    a = stack_gap_T(5.0, 5.0, 2.984, T_ROOM)
    gate("stack-gapkernel-vs-EaddT-5nm", a,
         stack_E_add_T(5.0, 2.984, T_ROOM), 1e-12)
    u, wu = np.polynomial.legendre.leggauss(N_QUAD)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C / (2 * 5.0 * NM)) * u / (1 - u)
    dxi = (C / (2 * 5.0 * NM)) * wu / (1 - u)**2
    gate("stack-gapkernel-GL-vs-e_add", stack_gap_quad_xi(xi, dxi, 5.0, 5.0,
                                                          2.984),
         e_add(5.0, 2.984, eps_ir, VAC, M_PERIODS, N_QUAD), 1e-12)
    p0, _ = _rich(lambda s: stack_gap_T(5.0, 5.0, 2.984, T_ROOM, sub=s,
                                        deriv=True))
    gate("stack-pz-T0-vs-Q18", p0, q18.stack_gap_pressure(5.0, 2.984), 1e-2,
         "(Q-18 frozen-stack FD, GL xi)")

    if verbose:
        print("P4: classical limits at 20 um, eps = 1e8, 300 K "
              "(TM-only n = 0: F = -z3 kT/16 pi d^2, p = -z3 kT/8 pi d^3)")
    d = 20 * UM
    gate("classical-F-20um", flat_F_T(d, big, T_ROOM),
         -ZETA3 * K_B * T_ROOM / (16 * np.pi * d**2), 5e-3)
    gate("classical-P-20um", lifshitz_P_per_A_T(d, big, T_ROOM),
         -ZETA3 * K_B * T_ROOM / (8 * np.pi * d**3), 5e-3)

    if verbose:
        print("P5: xi_max tail < 1e-9 at the um rows (Matsubara "
              "convergence -- the [FABLE] dispatch gate)")
    for d_um in S_ROWS_UM:
        d = d_um * UM
        a = flat_F_T(d, eps_au, T_ROOM)
        b = flat_F_T(d, eps_au, T_ROOM, xi_max=2 * XI_CUT_FACTOR * C / d)
        gate(f"flat-ximax-tail-{d_um}um", a, b, 1e-9)
    n1 = int(np.ceil(XI_CUT_FACTOR * C / (0.5 * UM)
                     / matsubara_spacing(T_ROOM)))
    res["n_max_300K_0.5um"] = n1
    if verbose:
        print(f"     (n_max at 0.5 um / 300 K = {n1}; at 5 um = "
              f"{int(np.ceil(XI_CUT_FACTOR * C / (5 * UM) / matsubara_spacing(T_ROOM)))}"
              " -- few-term sums ARE the semiclassical physics, not a "
              "breakdown)")

    if verbose:
        print("P6: stack thick-film limit at um gaps -- t doubled moves the "
              "300 K stack ratio < 1e-4 (t >> skin depth)")
    s_nm = 1.0 * UM / NM
    r1 = (stack_gap_T(s_nm, s_nm, T_OVER_S * s_nm, T_ROOM)
          / _rich(lambda s: stack_gap_T(s_nm, s_nm, T_OVER_S * s_nm, T_ROOM,
                                        sub=s))[0])
    r2 = (stack_gap_T(s_nm, s_nm, 2 * T_OVER_S * s_nm, T_ROOM)
          / _rich(lambda s: stack_gap_T(s_nm, s_nm, 2 * T_OVER_S * s_nm,
                                        T_ROOM, sub=s))[0])
    gate("stack-ratio-t-doubling-1um", r1, r2, 1e-4)

    if verbose:
        print("P7: F3 -- free energy negative (binding) and p_z negative "
              "(attractive) at every row/T; ideal-metal closed form brackets "
              "the Ir ratio at 5 um")
    for d_um in S_ROWS_UM:
        d = d_um * UM
        F = flat_F_T(d, eps_au, T_ROOM)
        P = lifshitz_P_per_A_T(d, eps_au, T_ROOM)
        good = bool(F < 0 and P < 0)
        ok = ok and good
        res[f"f3-signs-{d_um}um"] = {"F": F, "P": P, "pass": good}
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] Au {d_um} um: F = "
                  f"{F:.3e} J/m^2, p_z = {P:.3e} J/m^3")
    d = 5 * UM
    r_ideal = ideal_metal_F(d, T_ROOM) / pec(d)
    e0, info = _rich(lambda s: flat_F_T(d, eps_au, T_ROOM, s))
    r_au = info["vals"][0] / e0
    good = bool(0.2 < r_au / r_ideal < 5.0)
    ok = ok and good
    res["ideal-bracket-5um"] = {"r_au": r_au, "r_ideal": r_ideal,
                                "pass": good}
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] ratio(5 um): Au {r_au:.4f} "
              f"vs ideal-metal closed form {r_ideal:.4f} (same order)")
    return ok, res


# =========================================================================
# part 1 table
# =========================================================================
def table(json_out=None):
    rows = []
    lam = thermal_wavelength(T_ROOM)
    print(f"# lambda_T(300 K) = {lam * 1e6:.3f} um; the T2 pocket gaps "
          f"straddle lambda_T/2pi = {lam / (2 * np.pi) * 1e6:.3f} um")
    print("# T = 0 = Richardson limit of the same Matsubara pipeline "
          f"(sub = {SUBS}); U = F - T dF/dT at 300 K")
    print(f"\n{'s(um)':>6} {'kind':>9} {'|F(0)|':>11} {'|F(300)|':>11} "
          f"{'F-ratio':>9} {'|pz(0)|':>11} {'|pz(300)|':>11} {'pz-ratio':>9} "
          f"{'U/F0':>7} {'eta0':>6} {'eta300':>7}")
    for s_um in S_ROWS_UM:
        d = s_um * UM
        xm = XI_CUT_FACTOR * C / d

        # ---- flat Au pair ----
        F0, infoF = _rich(lambda s: flat_F_T(d, eps_au, T_ROOM, s))
        P0, infoP = _rich(lambda s: lifshitz_P_per_A_T(d, eps_au, T_ROOM, s))
        F300, P300 = infoF["vals"][0], infoP["vals"][0]
        U300 = internal_U(lambda T: flat_F_T(d, eps_au, T, xi_max=xm), T_ROOM)
        row = dict(s_um=s_um, kind="au_pair",
                   richardson=dict(pF=infoF["p"], resF=infoF["rel_residual"],
                                   pP=infoP["p"], resP=infoP["rel_residual"]),
                   **stress_row(F0, F300, P0, P300, d, U300))
        rows.append(row)

        # ---- Ir stack (per-period E_add, per-gap p_z, thick-film regime) --
        s_nm = s_um * UM / NM
        t_nm = T_OVER_S * s_nm
        F0s, infoFs = _rich(lambda s: stack_gap_T(s_nm, s_nm, t_nm, T_ROOM,
                                                  sub=s))
        P0s, infoPs = _rich(lambda s: stack_gap_T(s_nm, s_nm, t_nm, T_ROOM,
                                                  sub=s, deriv=True))
        F300s, P300s = infoFs["vals"][0], infoPs["vals"][0]
        U300s = internal_U(lambda T: stack_gap_T(s_nm, s_nm, t_nm, T),
                           T_ROOM)
        srow = dict(s_um=s_um, kind="ir_stack", t_um=t_nm * NM / UM,
                    cell_um=(s_nm + t_nm) * NM / UM,
                    rho_cell_300K=F300s / ((s_nm + t_nm) * NM),
                    richardson=dict(pF=infoFs["p"],
                                    resF=infoFs["rel_residual"],
                                    pP=infoPs["p"],
                                    resP=infoPs["rel_residual"]),
                    **stress_row(F0s, F300s, P0s, P300s, d, U300s))
        rows.append(srow)

        for r in (row, srow):
            print(f"{s_um:6.1f} {r['kind']:>9} {abs(r['F_T0']):11.4e} "
                  f"{abs(r['F_300K']):11.4e} {r['ratio_F']:9.4f} "
                  f"{abs(r['p_z_T0']):11.4e} {abs(r['p_z_300K']):11.4e} "
                  f"{r['ratio_p_z']:9.4f} {r['ratio_U']:7.4f} "
                  f"{r['T0']['eta']:6.3f} {r['T300']['eta']:7.3f}")
    if json_out is not None:
        json_out["pocket_scale_table"] = rows
    return rows


# =========================================================================
# part 2: demand triples vs Ford-Roman ceiling at both temperatures
# =========================================================================
def demand_vs_ceiling(pocket_rows, json_out=None):
    frozen = json.loads(DEMAND_JSON.read_text())
    fam = {r["family"]: r for r in frozen["families"]}
    print("\n# T2 demand vs Ford-Roman ceiling at T = 0 and T = 300 K")
    print("# rho_req: classical GR solve (T-independent); ceiling A/tau^4: "
          "vacuum worldline QI, no T in the bound -> shift computed = 0")
    print(f"# thermal time hbar/(k_B 300K) = "
          f"{HBAR / (K_B * T_ROOM):.3e} s vs family tau0 below")
    out = []
    for name in FAMILY_ROWS:
        r = fam[name]
        tau = r["tau0_s"]
        ceiling = A_QI / tau**4                       # no T dependence
        ratio = {T: r["t00"] / ceiling for T in (0.0, T_ROOM)}
        shift = 100.0 * (ratio[T_ROOM] / ratio[0.0] - 1.0)
        row = dict(family=name, rho_req=r["t00"], tau0_s=tau,
                   delta_m=r["delta_m"],
                   ceiling_T0=ceiling, ceiling_300K=ceiling,
                   orders_above_ceiling=float(np.log10(ratio[0.0])),
                   ratio_shift_pct=shift,
                   tau_over_thermal_time=tau / (HBAR / (K_B * T_ROOM)),
                   src=r["src"])
        out.append(row)
        print(f"{name:<26} rho_req = {r['t00']:.3e}  tau0 = {tau:.2e} s  "
              f"ceiling = {ceiling:.3e}  QI+{row['orders_above_ceiling']:.1f} "
              f"orders  shift(300K) = {shift:+.4f} %")

    # The T-dependent member of the comparison: the supply at pocket scale.
    bb = A_RAD * T_ROOM**4
    supply = []
    for r in pocket_rows:
        if r["kind"] != "au_pair":
            continue
        supply.append(dict(
            s_um=r["s_um"], rho_F_T0=r["T0"]["rho_bar"],
            rho_F_300K=r["T300"]["rho_bar"], rho_U_300K=r["rho_U_300K"],
            shift_F_pct=100.0 * (r["ratio_F"] - 1.0),
            shift_U_pct=100.0 * (r["ratio_U"] - 1.0),
            blackbody_over_F300=abs(bb / r["T300"]["rho_bar"])))
    print(f"\n# supply side (the member that DOES move): flat-Au "
          f"gap-attributed rho_bar; ambient blackbody = {bb:.3e} J/m^3")
    for s in supply:
        print(f"  s = {s['s_um']:4.1f} um: |rho_F| {abs(s['rho_F_T0']):.3e} "
              f"-> {abs(s['rho_F_300K']):.3e} (F {s['shift_F_pct']:+.2f} %, "
              f"U {s['shift_U_pct']:+.2f} %); blackbody/|rho| = "
              f"{s['blackbody_over_F300']:.2f}x")
    if json_out is not None:
        json_out["demand_vs_ceiling_T"] = out
        json_out["supply_side_shift"] = supply
        json_out["blackbody_300K_J_m3"] = bb
    return out, supply


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if not any((a.check, a.table, a.all)):
        a.all = True

    payload = {"spec": "Q-38 finite-temperature Lifshitz at T2 demand-side "
                       "scales (energy + pressure at um pocket gaps; "
                       "demand-vs-ceiling T-shift)",
               "run_date": time.strftime("%Y-%m-%d"),
               "model": {"pair": "flat bulk-Au (lifshitz_ref.eps_au, Drude "
                                 "n0: r_TM=1, r_TE=0)",
                         "stack": f"[Ir(t)|vac(s)] x {M_PERIODS}, t/s = "
                                  f"{T_OVER_S} (thick-film regime; pin P6)",
                         "T_K": T_ROOM, "subs": list(SUBS),
                         "xi_cut_factor": XI_CUT_FACTOR,
                         "A_qi": A_QI, "families": FAMILY_ROWS,
                         "conventions": "Q-18 t1_stress_tensor: p_z = -dF/ds"
                                        " (frozen deep stack), rho_bar = F/s"
                                        ", p_par = (rho_bar - p_z)/2, "
                                        "U = F - T dF/dT"},
               "corrections_vs_dispatch": [
                   "vdb_pocket has no on-disk rho_req/tau (S1-B runs "
                   "2026-08-28..09-05); third on-disk family class "
                   "warp_shell substituted (frozen Q-18 row)",
                   "on-disk worldtube durations are 1.4e-8..1.8e-7 s "
                   "(Delta/(0.1c)), not hour-scale",
                   "xi_c at um gaps is ~0.1 eV (c/2s), i.e. 1000x LOWER "
                   "than at nm gaps, not '0.6 keV, 100x higher'"]}

    if a.check or a.all:
        print("=== pin battery ===")
        ok, res = check()
        payload["check_pass"] = bool(ok)
        payload["checks"] = res
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if a.check and not a.all:
            return 0
    if a.table or a.all:
        rows = table(payload)
        demand_vs_ceiling(rows, payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"wrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
