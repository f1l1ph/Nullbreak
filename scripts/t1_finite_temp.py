#!/usr/bin/env python3
"""Finite-temperature (Matsubara) Lifshitz energies for the T1 floor.

Question: does T = 300 K move the T1 numbers of record -- the flat bulk-Ir
pair energy and the N8 per-period stack energy E_add -- at all?

Machinery
---------
* `lifshitz_ref.lifshitz_E_per_A_T` (added with this task) is the flat-plate
  Matsubara sum: same Fresnel algebra, same log-k grid (1e4-1e12, 400 pts)
  as the T = 0 `lifshitz_E_per_A`, with the continuous xi-integral replaced by
  sum'_{n>=0} at xi_n = 2 pi n k_B T / hbar and the n = 0 term weighted 1/2.
* This script adds the STACK version: the identical two-sided TMM of
  `t1_floor_volumetric.lifshitz_twosided_gap` (bottom-up Airy recursion over
  [Ir plate(t) | vacuum gap(s)] periods), with the Gauss-Legendre xi nodes
  replaced by Matsubara nodes and the same GL kappa quadrature retained.
  Pin P2 feeds the GL nodes back in and reproduces `e_add` to 1e-12.

Why the T = 0 baseline is recomputed here
-----------------------------------------
The finite-T sum IS the trapezoidal rule for the T = 0 integral with step
xi_1.  At nm gaps the thermal effect is O(1e-5) or smaller, i.e. far below
the difference between two independent quadrature schemes (the committed
T = 0 routines use a 400-pt log-xi trapezoid or GL-64 and differ from each
other at the 1e-5..1e-3 level).  So every ratio quoted here uses a T = 0
baseline obtained by driving the SAME pipeline to zero step (Richardson over
sub = 1, 2, 4, 8, 16: `sub` divides the Matsubara step while everything else
is byte-identical).  The committed T = 0 routines are carried alongside as
cross-quadrature pins, not as the ratio denominator.

Scope / caveats
---------------
* This is the free energy F (the Matsubara sum is the free energy); at these
  gaps F, U and the T = 0 energy differ by the same O(1e-5).
* BARE stack: no SRM reflection-plane shift, no tunneling junction medium.
  Both are multiplicative corrections that act on the reflection coefficients
  at fixed geometry and are themselves T-independent to leading order, so
  they cancel in the T-dependence RATIO reported here.  Absolute stack
  numbers here are therefore NOT the N8 numbers of record.
* Drude n = 0 prescription (the repo's model of record): r_TM(0) = 1,
  r_TE(0) = 0.  The Drude-vs-plasma n = 0 controversy is noted in the report;
  the plasma prescription would ADD a positive n = 0 TE term, and the report
  bounds the effect either way.

Usage
-----
    python scripts/t1_finite_temp.py --check      # pin battery (~15 min)
    python scripts/t1_finite_temp.py --table      # the ratio table
    python scripts/t1_finite_temp.py --plots
    python scripts/t1_finite_temp.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_multilayer import _fresnel                            # noqa: E402
from lifshitz_ref import (                                          # noqa: E402
    C, HBAR, K_B, K_GRID, XI_CUT_FACTOR, _richardson, eps_ir,
    lifshitz_E_per_A, lifshitz_E_per_A_T, lifshitz_E_per_A_T0_matsubara,
    matsubara_spacing, pec, thermal_wavelength)
from t1_floor_volumetric import (                                   # noqa: E402
    M_PERIODS, N_QUAD, VAC, e_add, e_flat_bulk)

NM = 1e-9
T_ROOM = 300.0
SUBS = (1, 2, 4, 8, 16)
ZETA3 = 1.2020569031595943

# t of record per gap (N8 t*/s, extended below 1 nm by M-03 floor forensics).
# The stack T-ratio DOES depend on t (a thinner Ir film loses TM reflectivity
# faster in xi) -- pin P6 measures that dependence and its t -> inf limit
# instead of asserting it away, and the report quotes t explicitly.
T_STAR_RATIO = {0.7: 0.743, 1.0: 0.70, 5.0: 0.597}
S_ROWS_NM = [0.7, 1.0, 5.0]
GAP_SCAN_NM = [0.7, 1.0, 2.5, 5.0, 10.0, 25.0, 50.0, 100.0, 250.0, 500.0,
               1000.0]
T_SCAN_K = [10.0, 30.0, 77.0, 150.0, 300.0, 600.0, 1200.0]
T_MEAS_MIN = 150.0          # below this the T=0 Richardson residual dominates

OUT_DIR = ROOT / "data" / "artifacts" / "t1_finite_temp"
OUT_JSON = OUT_DIR / "t1_finite_temp.json"


# =========================================================================
# adaptive k grid (the fixed 1e4-1e12 grid is a nm-gap grid)
# =========================================================================
def k_grid_for(d_m, base=K_GRID):
    """Default log-k grid, extended downward only when the gap is so large
    that 2 k_lo d is no longer small (mu-m gaps).  Density held at the base
    grid's 50 points/decade."""
    k_lo = min(base[0], 0.01 / (2 * d_m))
    dec = np.log10(base[1] / k_lo)
    n = max(base[2], int(round(dec * base[2] / np.log10(base[1] / base[0]))))
    return (k_lo, base[1], n)


# =========================================================================
# stack: Matsubara-node TMM (xi-vectorized)
# =========================================================================
def _stack_kernel(xi, s_m, t_m, eps_plate, m_per, kap_extra, xi_probe=1.0):
    """kappa-integrand of the periodic [plate(t)|vacuum(s)] stack.

    Returns array (n_xi, n_kap) = kappa * [log_TM + log_TE], exactly the
    integrand of t1_floor_volumetric.lifshitz_twosided_gap for the bare
    (vacuum-gap) stack.  xi entries <= 0 are the n = 0 Matsubara term: the
    kinematic k0 is set to 0 (so kappa_plate -> kappa, r_TM -> (e-1)/(e+1)
    -> 1 for Drude, r_TE -> 0) and eps is evaluated at xi_probe."""
    xi = np.atleast_1d(np.asarray(xi, dtype=float))[:, None]
    zero = xi <= 0.0
    xi_eps = np.where(zero, xi_probe, xi)
    e = np.asarray(eps_plate(xi_eps), dtype=float)
    k0 = np.where(zero, 0.0, xi) / C              # vacuum: -> 0 at n = 0
    kap = k0 + kap_extra[None, :]                 # vacuum kappa (gap medium)
    kap_p = np.sqrt(kap**2 + (e - 1.0) * (xi_eps / C)**2)
    one = np.ones_like(e)
    r_up = _stack_r([one, e, one], [kap, kap_p, kap], [t_m])
    r_lo = _stack_r([one] + [e, one] * m_per + [e],
                    [kap] + [kap_p, kap] * m_per + [kap_p],
                    [t_m, s_m] * m_per)
    ex = np.exp(-2.0 * kap * s_m)
    return kap * (np.log1p(-r_up[0] * r_lo[0] * ex)
                  + np.log1p(-r_up[1] * r_lo[1] * ex))


def _stack_r(eps_seq, kap_seq, thick):
    """Bottom-up Airy reduction -- identical algebra to
    t1_floor_volumetric._stack_r, broadcast over (n_xi, n_kap)."""
    n = len(thick)
    r_tm, r_te = _fresnel(eps_seq[n], eps_seq[n + 1],
                          kap_seq[n], kap_seq[n + 1])
    for i in range(n - 1, -1, -1):
        ri_tm, ri_te = _fresnel(eps_seq[i], eps_seq[i + 1],
                                kap_seq[i], kap_seq[i + 1])
        ex = np.exp(-2.0 * kap_seq[i + 1] * thick[i])
        r_tm = (ri_tm + r_tm * ex) / (1.0 + ri_tm * r_tm * ex)
        r_te = (ri_te + r_te * ex) / (1.0 + ri_te * r_te * ex)
    return r_tm, r_te


def _kap_quad(s_m, n_kap):
    v, wv = np.polynomial.legendre.leggauss(n_kap)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    return (1 / (2 * s_m)) * v / (1 - v), (1 / (2 * s_m)) * wv / (1 - v)**2


def stack_E_add_xi(xi_nodes, xi_weights, s_nm, t_nm, eps_plate=eps_ir,
                   m_per=M_PERIODS, n_kap=N_QUAD, chunk=2048, xi_probe=1.0):
    """Generic xi-quadrature of the stack E_add (J/m^2).  Feeding the GL
    nodes/weights of lifshitz_twosided_gap reproduces e_add (pin P2)."""
    s_m, t_m = s_nm * NM, t_nm * NM
    kap_extra, dkap = _kap_quad(s_m, n_kap)
    xi_nodes = np.asarray(xi_nodes, dtype=float)
    xi_weights = np.asarray(xi_weights, dtype=float)
    total = 0.0
    for i in range(0, xi_nodes.size, chunk):
        sl = slice(i, i + chunk)
        ker = _stack_kernel(xi_nodes[sl], s_m, t_m, eps_plate, m_per,
                            kap_extra, xi_probe)
        total += float(np.dot(ker @ dkap, xi_weights[sl]))
    return HBAR / (4 * np.pi**2) * total


def stack_E_add_T(s_nm, t_nm, T, sub=1, eps_plate=eps_ir, m_per=M_PERIODS,
                  n_kap=N_QUAD, xi_max=None, chunk=2048):
    """Per-period stack E_add (J/m^2) at temperature T -- Matsubara sum."""
    delta = matsubara_spacing(T) / sub
    if xi_max is None:
        xi_max = XI_CUT_FACTOR * C / (s_nm * NM)
    n_max = int(np.ceil(xi_max / delta))
    nodes = np.arange(0, n_max + 1, dtype=float) * delta
    w = np.full(nodes.size, delta)
    w[0] = 0.5 * delta                              # the prime on the sum
    return stack_E_add_xi(nodes, w, s_nm, t_nm, eps_plate, m_per, n_kap,
                          chunk)


def stack_E_add_T0(s_nm, t_nm, T_ref=T_ROOM, subs=SUBS, **kw):
    vals = [stack_E_add_T(s_nm, t_nm, T_ref, sub=s, **kw) for s in subs]
    e0, p, res = _richardson(vals, list(subs))
    return e0, {"subs": list(subs), "vals": vals, "p": p,
                "rel_residual": res, "T_ref": T_ref}


# =========================================================================
# analytic limits
# =========================================================================
def classical_n0_TM(d_m, T):
    """Classical (high-T / large-d) limit when only the n = 0 TM mode
    survives -- i.e. Drude metals AND any finite-eps dielectric:
    -zeta(3) k_B T/(16 pi d^2).  This is the n = 0 term with weight 1/2,
    r_TM = 1, r_TE = 0, since int k dk ln(1-e^{-2kd}) = -zeta(3)/(4 d^2)."""
    return -ZETA3 * K_B * T / (16 * np.pi * d_m**2)


def classical_ideal_metal(d_m, T):
    """Classical limit for an IDEAL metal, where the n = 0 TE mode reflects
    too: exactly twice classical_n0_TM.  The factor 2 between these two is
    the whole Drude-vs-plasma/ideal n = 0 controversy in the classical
    regime."""
    return 2.0 * classical_n0_TM(d_m, T)


def ideal_metal_F(d_m, T, m_max=20000):
    """EXACT ideal-metal (r_TM^2 = r_TE^2 = 1) Lifshitz free energy per area.

    Doing the kappa integral and then the n-sum analytically inside the
    Matsubara sum,

        F/A = -(k_B T/(4 pi d^2)) [ zeta(3)/2 + sum_{m>=1} (
                  (t/m^2) x_m/(1-x_m)^2 + (1/m^3) x_m/(1-x_m) ) ],
        x_m = e^{-m t},   t = 4 pi d k_B T/(hbar c) = 2 xi_1 d / c,

    which needs no quadrature at all.  The summand behaves as 2/(m^4 t) for
    m << 1/t, so ~1e3 terms suffice at any temperature.  T -> 0 gives the PEC
    energy -pi^2 hbar c/(720 d^3) and d >> lambda_T gives the classical
    -zeta(3) k_B T/(8 pi d^2); both are pinned.  This is the clean
    ideal-metal reference curve -- an eps = 1e8 dielectric is NOT one, because
    its TE reflection only switches on above xi ~ c k/sqrt(eps), a feature
    narrower than xi_1 that the Matsubara sum then under-resolves."""
    t = 2.0 * matsubara_spacing(T) * d_m / C
    m = np.arange(1, m_max + 1, dtype=float)
    with np.errstate(under="ignore"):
        x = np.exp(-m * t)
        omx = -np.expm1(-m * t)                    # 1 - x_m, accurate for t<<1
        s = float(np.sum((t / m**2) * x / omx**2 + (1.0 / m**3) * x / omx))
    return -(K_B * T / (4 * np.pi * d_m**2)) * (0.5 * ZETA3 + s)


def ideal_metal_ratio(d_m, T, **kw):
    """|F_ideal(T)|/|F_ideal(0)| -- fully analytic, no Richardson."""
    return ideal_metal_F(d_m, T, **kw) / pec(d_m)


def eps_ir_plasma(xi):
    """Ir with the PLASMA prescription (gamma -> 0) -- the other side of the
    Drude/plasma n = 0 controversy.  Same oscillators, same wp."""
    from lifshitz_ref import IR_C, IR_W, IR_WP
    xi = np.asarray(xi, dtype=float)
    out = 1 + IR_WP**2 / xi**2
    for c, w in zip(IR_C, IR_W):
        out = out + c / (1 + (xi / w)**2)
    return out


def n0_term_flat(d_m, T, eps_fn):
    """The n = 0 Matsubara term alone (J/m^2) for a flat pair."""
    grid = k_grid_for(d_m)
    lk = np.linspace(np.log(grid[0]), np.log(grid[1]), grid[2])
    from lifshitz_ref import _flat_I
    I0 = float(_flat_I(np.zeros(1), d_m, eps_fn, np.exp(lk), lk)[0])
    return HBAR * matsubara_spacing(T) / (4 * np.pi**2) * 0.5 * I0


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
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.8e} vs "
                  f"{b:.8e} (dev {dev:.2e} < {rtol:g}) {note}")
        return good

    from lifshitz_ref import _flat_I
    d5 = 5 * NM

    if verbose:
        print("P0: n = 0 handling -- analytic limit == full algebra at "
              "xi = 1 rad/s")
    lk = np.linspace(np.log(K_GRID[0]), np.log(K_GRID[1]), K_GRID[2])
    k = np.exp(lk)
    for name, fn in (("Ir(Drude)", eps_ir),
                     ("SiO2(dielectric)", __import__("lifshitz_ref").eps_sio2)):
        a = float(_flat_I(np.zeros(1), d5, fn, k, lk, 1.0, "analytic")[0])
        b = float(_flat_I(np.zeros(1), d5, fn, k, lk, 1.0, "tiny")[0])
        gate(f"n0-analytic-vs-tiny-{name}", a, b, 1e-12)
    if verbose:
        print("     and the Drude n = 0 term is the ideal-metal one "
              "(r_TM = 1, r_TE = 0):")
    a = float(_flat_I(np.zeros(1), d5, eps_ir, k, lk)[0])
    gate("n0-drude-is-ideal", a, -ZETA3 / (4 * d5**2), 1e-6,
         "-zeta(3)/(4 d^2); the residual IS the log-k trapezoid error")

    if verbose:
        print("P1: low-T limit -- E(10 K) reproduces lifshitz_E_per_A "
              "(5 nm, Ir), tol 0.5%")
    e10 = lifshitz_E_per_A_T(d5, eps_ir, 10.0)
    gate("lowT-vs-T0-integral", e10, lifshitz_E_per_A(d5, eps_ir), 5e-3)

    if verbose:
        print("P2: stack Matsubara machinery == e_add when fed the GL nodes")
    u, wu = np.polynomial.legendre.leggauss(N_QUAD)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    for s_nm, t_nm in ((5.0, 2.985), (0.7, 0.5201)):
        xi = (C / (2 * s_nm * NM)) * u / (1 - u)
        dxi = (C / (2 * s_nm * NM)) * wu / (1 - u)**2
        a = stack_E_add_xi(xi, dxi, s_nm, t_nm)
        b = e_add(s_nm, t_nm, eps_ir, VAC, M_PERIODS, N_QUAD)
        gate(f"stack-GL-vs-e_add-s{s_nm}", a, b, 1e-12)

    if verbose:
        print("P3: n_max convergence -- xi cutoff tail < 1e-6 relative")
    for d_nm, fn in ((5.0, lifshitz_E_per_A_T), (0.7, lifshitz_E_per_A_T)):
        d = d_nm * NM
        a = fn(d, eps_ir, T_ROOM, xi_max=XI_CUT_FACTOR * C / d)
        b = fn(d, eps_ir, T_ROOM, xi_max=2 * XI_CUT_FACTOR * C / d)
        gate(f"flat-ximax-tail-{d_nm}nm", a, b, 1e-9)
    a = stack_E_add_T(0.7, 0.5201, T_ROOM)
    b = stack_E_add_T(0.7, 0.5201, T_ROOM,
                      xi_max=2 * XI_CUT_FACTOR * C / (0.7 * NM))
    gate("stack-ximax-tail-0.7nm", a, b, 1e-9)

    if verbose:
        print("P4: classical high-T/large-d limit -- eps = 1e8, 300 K.")
        print("    A large-eps DIELECTRIC has r_TE(0) = 0, so its classical")
        print("    limit is the TM-only -zeta(3) k_B T/(16 pi d^2) (an ideal")
        print("    metal, with n=0 TE reflecting, is exactly twice that).")

    def ideal_eps(xi):
        return np.full_like(np.asarray(xi, dtype=float), 1e8)

    for d, tol in ((5e-6, 0.05), (20e-6, 5e-3)):
        a = lifshitz_E_per_A_T(d, ideal_eps, T_ROOM, k_grid=k_grid_for(d))
        gate(f"classical-limit-{d * 1e6:g}um", a, classical_n0_TM(d, T_ROOM),
             tol, f"(2 pi d/lambda_T = "
                  f"{2 * np.pi * d / thermal_wavelength(T_ROOM):.2f})")
    if verbose:
        print("    ideal-metal closed form (analytic, no quadrature): "
              "T->0 -> PEC, d>>lambda_T -> classical")
    gate("ideal-closedform-PEC-limit", ideal_metal_F(0.7 * NM, T_ROOM),
         pec(0.7 * NM), 1e-9)
    gate("ideal-closedform-classical-limit", ideal_metal_F(50e-6, T_ROOM),
         classical_ideal_metal(50e-6, T_ROOM), 1e-6)

    if verbose:
        print("P5: T = 0 self-consistency -- Richardson limit of the "
              "Matsubara ladder vs the committed T = 0 routines")
    for d_nm in (0.7, 5.0):
        d = d_nm * NM
        e0, _ = _baseline("flat", d_nm)
        gate(f"flat-T0-limit-vs-integral-{d_nm}nm", e0,
             lifshitz_E_per_A(d, eps_ir), 1e-3)
    e0, _ = _baseline("stack", 5.0)
    gate("stack-T0-limit-vs-GL64", e0,
         e_add(5.0, 2.985, eps_ir, VAC, M_PERIODS, N_QUAD), 3e-3)

    if verbose:
        print("P6: thick-film limit -- as t -> inf the stack ratio must")
        print("    converge to the flat-pair ratio at the same gap.  (The")
        print("    T-ratio is NOT t-independent: a thinner Ir film loses TM")
        print("    reflectivity faster in xi, which is exactly what the")
        print("    Euler-Maclaurin defect measures.  The t-dependence is")
        print("    reported as a systematic, not asserted away.)")
    e0f, inff = _baseline("flat", 5.0)
    r_flat = inff["vals"][0] / e0f
    e0, info = stack_E_add_T0(5.0, 120.0)
    gate("stack-thickfilm-limit", info["vals"][0] / e0, r_flat, 1e-6,
         f"(phi = {e0 / e0f:.4f})")
    if verbose:
        print("     t-dependence of the ratio at s = 5 nm (systematic):")
    r = {}
    for t_nm in (2.0, 2.985, 5.0, 15.0, 40.0):
        e0, info = (_baseline("stack", 5.0) if t_nm == 2.985
                    else stack_E_add_T0(5.0, t_nm))
        r[t_nm] = info["vals"][0] / e0
        if verbose:
            print(f"       t = {t_nm:6.3f} nm: {r[t_nm]:.9f}")
    res["stack-ratio-vs-t"] = r

    if verbose:
        print("P6b: stack truncation M and kappa quadrature do not move the "
              "ratio")
    base = r[2.985]
    for M, nk in ((12, 64), (24, 32), (24, 96)):
        e0, info = stack_E_add_T0(5.0, 2.985, m_per=M, n_kap=nk)
        gate(f"stack-ratio-M{M}-nkap{nk}", info["vals"][0] / e0, base, 1e-6)

    if verbose:
        print("P7: F3 -- no thermal enhancement anomaly: |F(T)| stays within "
              "0.1% of |F(0)| at every nm gap, and the free energy stays "
              "negative")
    for d_nm in S_ROWS_NM:
        e0, info = _baseline("flat", d_nm)
        ratio = info["vals"][0] / e0
        good = bool(info["vals"][0] < 0 and abs(ratio - 1) < 1e-3)
        ok = ok and good
        res[f"f3-{d_nm}nm"] = {"ratio": ratio, "pass": good}
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] flat {d_nm} nm: "
                  f"|F(300)|/|F(0)| = {ratio:.9f}")

    if verbose:
        print("P8: mechanism -- the measured shift IS the Euler-Maclaurin")
        print("    trapezoid defect  dF = -(hbar/4pi^2)(xi_1^2/12) I'(0),")
        print("    with I'(0) decomposed into TM (positive, ~1/d^2) and TE")
        print("    (negative, gap-independent = the Drude TE turn-on).")
    for d_nm in S_ROWS_NM:
        d = d_nm * NM
        e0, info = _baseline("flat", d_nm)
        meas = info["vals"][0] - e0
        em = em_defect(d, eps_ir, T_ROOM)
        good = bool(abs(em["dF"] / meas - 1.0) < 0.45)
        ok = ok and good
        res[f"euler-maclaurin-{d_nm}nm"] = {"measured_dF": meas, **em,
                                            "pass": good}
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {d_nm} nm: predicted dF = "
                  f"{em['dF']:+.4e} vs measured {meas:+.4e} "
                  f"(I'_TM = {em['dI_TM']:+.4e}, I'_TE = "
                  f"{em['dI_TE']:+.4e} J/m^2 per rad/s)")
    return ok, res


def em_defect(d_m, eps_fn, T, rel_h=1e-3):
    """Euler-Maclaurin prediction of F(T) - F(0), polarization-resolved.

    Sum'_{n} with step h differs from the integral by -(h^2/12) I'(0)
    (I -> 0 at infinity), so dF = -(hbar/4pi^2)(xi_1^2/12) I'(0)."""
    from lifshitz_ref import _flat_I
    grid = k_grid_for(d_m)
    lk = np.linspace(np.log(grid[0]), np.log(grid[1]), grid[2])
    k = np.exp(lk)
    h = matsubara_spacing(T) * rel_h
    out = {}
    for pol, other in (("TM", "TE"), ("TE", "TM")):
        def one(xi):
            return _flat_I(xi, d_m, eps_fn, k, lk, pol_only=pol)
        f = [float(one(np.array([j * h]))[0]) for j in (0, 1, 2)]
        out[f"dI_{pol}"] = (-3 * f[0] + 4 * f[1] - f[2]) / (2 * h)
        out[f"I0_{pol}"] = f[0]
    dI = out["dI_TM"] + out["dI_TE"]
    out["dI"] = dI
    out["dF"] = -(HBAR / (4 * np.pi**2)) * (matsubara_spacing(T)**2 / 12) * dI
    return out


# =========================================================================
# the table
# =========================================================================
def table(json_out=None, verbose=True):
    rows = []
    print(f"# lambda_T(300 K) = {thermal_wavelength(T_ROOM) * 1e6:.3f} um; "
          f"xi_1(300 K) = {matsubara_spacing(T_ROOM):.4e} rad/s")
    print("# T = 0 baseline = Richardson limit of the SAME Matsubara "
          f"pipeline (sub = {SUBS})")
    print("# stack = BARE [Ir(t)|vac(s)] periodic stack, per-period E_add "
          "(no SRM, no tunneling)")
    print(f"\n{'s(nm)':>6} {'kind':>6} {'t(nm)':>7} {'|E(0)|':>13} "
          f"{'|E(300K)|':>13} {'ratio':>14} {'1-ratio':>11} "
          f"{'d_orders':>10} {'p':>6}")
    for s_nm in S_ROWS_NM:
        d = s_nm * NM
        t_nm = T_STAR_RATIO[s_nm] * s_nm
        for kind in ("flat", "stack"):
            t0 = time.time()
            e0, info = _baseline(kind, s_nm)
            if kind == "flat":
                extra = {"E_T0_committed": lifshitz_E_per_A(d, eps_ir),
                         "em_dF": em_defect(d, eps_ir, T_ROOM)["dF"]}
                tt = None
            else:
                extra = {"E_T0_committed": e_add(s_nm, t_nm, eps_ir, VAC,
                                                 M_PERIODS, N_QUAD),
                         "em_dF": em_defect_stack(s_nm, t_nm, T_ROOM)["dF"]}
                tt = t_nm
            eT = info["vals"][0]
            ratio = eT / e0
            # numerical uncertainty on (1 - ratio): re-extrapolate from the
            # shorter ladder and take the shift as the error bar
            e0s, _, _ = _richardson(info["vals"][:-1], list(SUBS[:-1]))
            row = dict(s_nm=s_nm, kind=kind, t_nm=tt, E_T0=e0, E_300K=eT,
                       ratio=ratio, one_minus_ratio=1 - ratio,
                       one_minus_ratio_shortladder=1 - eT / e0s,
                       delta_orders=abs(np.log10(abs(ratio))),
                       richardson_p=info["p"],
                       richardson_rel_residual=info["rel_residual"],
                       n0_term=n0_term_flat(d, T_ROOM, eps_ir)
                       if kind == "flat" else None,
                       seconds=time.time() - t0, **extra)
            rows.append(row)
            print(f"{s_nm:6.2f} {kind:>6} "
                  f"{('%.4f' % tt) if tt else '     -':>7} "
                  f"{abs(e0):13.6e} {abs(eT):13.6e} {ratio:14.10f} "
                  f"{1 - ratio:+11.3e} {abs(np.log10(abs(ratio))):10.2e} "
                  f"{info['p']:6.2f}")
    if json_out is not None:
        json_out["table"] = rows
    return rows


def gap_scan(json_out=None):
    """Ratio vs gap at 300 K, flat Ir, out to 1 um (crossover to thermal
    relevance).  PEC/ideal metal carried as the material-independent
    reference curve."""
    print("\n# ratio vs gap at 300 K (flat pair), extended to 1 um")
    print(f"{'s(nm)':>8} {'2pi s/lam_T':>12} {'|F(0)|':>12} {'|F(300)|':>12} "
          f"{'ratio_Ir':>13} {'ratio_ideal':>13} {'ratio_plasma':>13} "
          f"{'n0 frac':>9}")
    rows = []
    lam = thermal_wavelength(T_ROOM)
    for s_nm in GAP_SCAN_NM:
        d = s_nm * NM
        kw = {"k_grid": k_grid_for(d)}
        e0, info = lifshitz_E_per_A_T0_matsubara(d, eps_ir, T_ROOM, SUBS, **kw)
        p0, infop = lifshitz_E_per_A_T0_matsubara(d, eps_ir_plasma, T_ROOM,
                                                  SUBS, **kw)
        r = info["vals"][0] / e0
        rp = infop["vals"][0] / p0
        ri = ideal_metal_ratio(d, T_ROOM)
        n0f = n0_term_flat(d, T_ROOM, eps_ir) / info["vals"][0]
        rows.append(dict(s_nm=s_nm, F_T0=e0, F_300K=info["vals"][0], ratio=r,
                         ratio_ideal=ri, ratio_plasma=rp, n0_fraction=n0f,
                         F_T0_plasma=p0,
                         two_pi_s_over_lambda_T=2 * np.pi * d / lam))
        print(f"{s_nm:8.1f} {2 * np.pi * d / lam:12.4e} {abs(e0):12.5e} "
              f"{abs(info['vals'][0]):12.5e} {r:13.9f} {ri:13.9f} "
              f"{rp:13.9f} {n0f:9.4f}")
    if json_out is not None:
        json_out["gap_scan"] = rows
    return rows


def temp_scan(json_out=None):
    """1 - |F(T)|/|F(0)| vs T for the three gaps, flat and stack.

    Measured points are quoted only where they are resolved: the T = 0
    baseline is a Richardson limit whose own residual is ~1e-8 relative, so
    below ~150 K the measured deviation (which falls as T^2) stops being
    separable from the extrapolation.  The analytic Euler-Maclaurin law
    dF = -(hbar xi_1^2/48 pi^2) I'(0) has no extrapolation error at all and
    is carried down to 10 K as the curve; the measured points validate it."""
    print("\n# 1 - |F(T)|/|F(0)| vs T  (measured >= "
          f"{T_MEAS_MIN:g} K; power law fitted, extrapolated below)")
    rows = []
    for s_nm in S_ROWS_NM:
        d = s_nm * NM
        t_nm = T_STAR_RATIO[s_nm] * s_nm
        e0f = _baseline("flat", s_nm)[0]
        e0s = _baseline("stack", s_nm)[0]
        meas = {}
        for T in [x for x in T_SCAN_K if x >= T_MEAS_MIN]:
            meas[T] = (1 - lifshitz_E_per_A_T(d, eps_ir, T) / e0f,
                       1 - stack_E_add_T(s_nm, t_nm, T) / e0s)
        Ts = np.array(sorted(meas))
        fits = []
        for j in (0, 1):
            y = np.array([meas[T][j] for T in Ts])
            q, lna = np.polyfit(np.log(Ts), np.log(np.abs(y)), 1)
            fits.append((q, np.exp(lna), np.sign(y[0])))
        # independent mechanism cross-check (leading Euler-Maclaurin term)
        emf = em_defect(d, eps_ir, T_ROOM)["dF"] / e0f
        ems = em_defect_stack(s_nm, t_nm, T_ROOM)["dF"] / e0s
        print(f"  s = {s_nm} nm (stack t = {t_nm:.4f} nm): fitted exponent "
              f"q = {fits[0][0]:.3f} (flat) / {fits[1][0]:.3f} (stack); "
              f"EM/measured at 300 K = {-emf / meas[T_ROOM][0]:.2f} / "
              f"{-ems / meas[T_ROOM][1]:.2f}")
        for T in T_SCAN_K:
            row = dict(s_nm=s_nm, t_nm=t_nm, T=T,
                       fit_flat=fits[0][2] * fits[0][1] * T**fits[0][0],
                       fit_stack=fits[1][2] * fits[1][1] * T**fits[1][0],
                       q_flat=fits[0][0], q_stack=fits[1][0],
                       em_flat=emf * (T / T_ROOM)**2,
                       em_stack=ems * (T / T_ROOM)**2)
            if T in meas:
                row["one_minus_ratio_flat"] = meas[T][0]
                row["one_minus_ratio_stack"] = meas[T][1]
                print(f"    T = {T:7.1f} K   flat 1-r = {meas[T][0]:+.4e}"
                      f"   stack 1-r = {meas[T][1]:+.4e}")
            rows.append(row)
    if json_out is not None:
        json_out["temp_scan"] = rows
    return rows


_BASE_CACHE = {}


def _baseline(kind, s_nm):
    """Cached T = 0 Richardson baseline (value, info) for a row."""
    key = (kind, s_nm)
    if key not in _BASE_CACHE:
        if kind == "flat":
            _BASE_CACHE[key] = lifshitz_E_per_A_T0_matsubara(
                s_nm * NM, eps_ir, T_ROOM, SUBS)
        else:
            _BASE_CACHE[key] = stack_E_add_T0(s_nm,
                                              T_STAR_RATIO[s_nm] * s_nm)
    return _BASE_CACHE[key]


def em_defect_stack(s_nm, t_nm, T, rel_h=1e-3, m_per=M_PERIODS,
                    n_kap=N_QUAD):
    """Euler-Maclaurin defect for the periodic stack (see em_defect)."""
    s_m, t_m = s_nm * NM, t_nm * NM
    kap_extra, dkap = _kap_quad(s_m, n_kap)
    h = matsubara_spacing(T) * rel_h

    def I(xi):
        ker = _stack_kernel(np.array([xi]), s_m, t_m, eps_ir, m_per,
                            kap_extra)
        return float((ker @ dkap)[0])

    f = [I(j * h) for j in (0, 1, 2)]
    dI = (-3 * f[0] + 4 * f[1] - f[2]) / (2 * h)
    return {"dI": dI, "I0": f[0],
            "dF": -(HBAR / (4 * np.pi**2))
                  * (matsubara_spacing(T)**2 / 12) * dI}


# =========================================================================
# plots
# =========================================================================
def plots(temp_rows, gap_rows, out_dir=OUT_DIR):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out_dir.mkdir(parents=True, exist_ok=True)
    colors = {0.7: "tab:red", 1.0: "tab:orange", 5.0: "tab:blue"}

    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    for s_nm in S_ROWS_NM:
        rs = [r for r in temp_rows if r["s_nm"] == s_nm]
        for fit, meas, ls, lab in (
                ("fit_flat", "one_minus_ratio_flat", "-", "flat Ir pair"),
                ("fit_stack", "one_minus_ratio_stack", "--",
                 "stack $E_{add}$")):
            q = rs[0]["q_flat" if fit == "fit_flat" else "q_stack"]
            ax.plot([r["T"] for r in rs], [abs(r[fit]) for r in rs], ls,
                    color=colors[s_nm], lw=1.4,
                    label=f"s = {s_nm} nm, {lab} (q = {q:.2f})")
            mr = [r for r in rs if meas in r]
            ax.plot([r["T"] for r in mr], [abs(r[meas]) for r in mr],
                    "o", ms=5, color=colors[s_nm], mfc="none")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("T (K)")
    ax.set_ylabel(r"$|\,1 - |F(T)|/|F(0)|\,|$")
    ax.set_title("Thermal correction to the T1 floor quantities (Ir, Drude)\n"
                 r"circles: measured; lines: fitted $\propto T^q$"
                 " (extrapolated below 150 K)")
    ax.axvline(T_ROOM, color="k", ls=":", lw=1)
    ax.text(T_ROOM * 1.05, ax.get_ylim()[0] * 3, "300 K", fontsize=8)
    ax.grid(alpha=0.3, which="both")
    ax.legend(fontsize=7.5, ncol=2, loc="lower right")
    fig.tight_layout()
    p1 = out_dir / "thermal-correction-vs-T.png"
    fig.savefig(p1, dpi=140)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.2, 5.0))
    s = [r["s_nm"] for r in gap_rows]
    ax.plot(s, [abs(1 - r["ratio"]) for r in gap_rows], "-", lw=1.4,
            color="tab:red", label="Ir (Drude), flat pair")
    for r in gap_rows:                       # open marker: |F(T)| > |F(0)|
        ax.plot([r["s_nm"]], [abs(1 - r["ratio"])], "o", ms=5,
                color="tab:red",
                mfc="tab:red" if (1 - r["ratio"]) > 0 else "none")
    ax.plot(s, [abs(1 - r["ratio_plasma"]) for r in gap_rows], "-^", ms=4,
            color="tab:green", label="Ir (plasma n=0 prescription)")
    ax.plot(s, [abs(1 - r["ratio_ideal"]) for r in gap_rows], "-s", ms=4,
            color="tab:grey", label="ideal metal (exact closed form)")
    lam_nm = thermal_wavelength(T_ROOM) / NM
    ax.axvline(lam_nm, color="k", ls=":", lw=1)
    ax.text(lam_nm * 0.55, 1e-6, r"$\lambda_T = 7.63\ \mu$m", rotation=90,
            fontsize=8)
    ax.axvline(lam_nm / (2 * np.pi), color="k", ls="--", lw=1)
    ax.text(lam_nm / (2 * np.pi) * 0.55, 1e-6, r"$\lambda_T/2\pi$",
            rotation=90, fontsize=8)
    for x in S_ROWS_NM:
        ax.axvline(x, color="tab:blue", lw=0.6, alpha=0.5)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("gap s (nm)")
    ax.set_ylabel(r"$|\,1 - |F(300\,\mathrm{K})|/|F(0)|\,|$")
    ax.set_title("Thermal correction vs gap at 300 K: the T1 working gaps\n"
                 "(0.7-5 nm) are thermally immune.  Open Ir markers: "
                 r"$|F(T)|>|F(0)|$")
    ax.grid(alpha=0.3, which="both")
    ax.legend(fontsize=9)
    fig.tight_layout()
    p2 = out_dir / "thermal-correction-vs-gap.png"
    fig.savefig(p2, dpi=140)
    plt.close(fig)
    print(f"\nwrote {p1}\nwrote {p2}")
    return [str(p1), str(p2)]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--scan", action="store_true")
    ap.add_argument("--plots", action="store_true")
    ap.add_argument("--replot", action="store_true",
                    help="re-render the figures from the committed JSON")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if a.replot:
        d = json.loads(Path(a.json or OUT_JSON).read_text())
        plots(d["temp_scan"], d["gap_scan"])
        return 0
    if not any((a.check, a.table, a.scan, a.plots, a.all)):
        a.all = True

    payload = {"spec": "finite-temperature (Matsubara) Lifshitz for the T1 "
                       "floor quantities",
               "run_date": time.strftime("%Y-%m-%d"),
               "model": {"material": "Ir (audit-grade eps(i xi), Drude + 4 "
                                     "oscillators; == lifshitz_ref.EPS['Ir'])",
                         "n0_prescription": "Drude (r_TM = 1, r_TE = 0)",
                         "T_K": T_ROOM, "subs": list(SUBS),
                         "M_periods": M_PERIODS, "n_kap": N_QUAD,
                         "k_grid": list(K_GRID),
                         "xi_cut_factor": XI_CUT_FACTOR,
                         "xi_1_300K": matsubara_spacing(T_ROOM),
                         "lambda_T_300K_m": thermal_wavelength(T_ROOM),
                         "t_over_s": T_STAR_RATIO},
               "caveats": ["free energy F, not internal energy U",
                           "BARE stack (no SRM shift, no tunneling): the "
                           "corrections are T-independent at leading order "
                           "and cancel in the ratio",
                           "Drude n=0 prescription is the model of record; "
                           "plasma would add a positive n=0 TE term"]}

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
    tr = gr = None
    if a.table or a.all:
        table(payload)
    if a.scan or a.all or a.plots:
        tr = temp_scan(payload)
        gr = gap_scan(payload)
    if a.plots or a.all:
        payload["plots"] = plots(tr, gr)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"wrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
