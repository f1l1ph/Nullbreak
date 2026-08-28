#!/usr/bin/env python3
"""Q-62: the FM-proximity hypothesis (Ir/Fe bilayer near the Fe Curie point).

QUESTION
--------
Can a ferromagnetic Fe layer proximate to the Ir spine, operated near
T_C = 1043 K, enhance |E_Casimir| at the s = 0.7 nm floor gap by more than
+0.05 orders (log10) over the pure-Ir baseline?

PRE-REGISTERED GATE (fixed before any number was computed):
    Delta_log10 |E| (best Ir/Fe bilayer, any T)  -  log10 |E| (flat Ir pair)
        >  +0.05   ->  hypothesis SURVIVES, design a SCUFF-EM verification point
        <= +0.05   ->  NULL, no container time

FROZEN PRECEDENT THIS SCRIPT MUST NOT CONTRADICT
------------------------------------------------
STATE.md "The mu != 1 escape hatch is CLOSED (2026-08-03)", report
`data/research/agent_reports/theorist/2026-08-03-mu-neq1.md`:
  * every demonstrated magnetic material gives mu(i xi_c) - 1 <= 1.1e-7 at
    the 5 nm probe frequency, worth x1.0001;
  * the KK tail of a magnetic resonance scales as (w0/xi)^2, so a
    ferromagnet with mu(0) ~ 1e5 at <= GHz does WORSE than a THz
    metamaterial with mu(0) = 2;
  * Proposition M1: any passive flat magnetodielectric pair obeys
    |E/A| <= |E_PEC(s)|.
Channel A below is the 0.7 nm re-anchor of that verdict, not a re-litigation.

STRUCTURE
---------
  Channel A   mu(i xi):     magnetic permeability, incl. the FMR sum-rule
                            bound and the critical-slowing-down argument.
  Channel A0  n = 0 term:   the ONLY place mu(0) enters Lifshitz theory at
                            full strength (finite T, classical Matsubara).
  Channel B   geometry:     the Fe-for-Ir surface swap, bilayer thickness scan.
  Channel C   eps(i xi):    the legitimate T_C-adjacent electric effects --
                            C1 spin-disorder Drude damping, C2 exchange-
                            splitting redistribution (f-sum conserving),
                            C3 the measured T_C optical anomaly.
  Channel D   sensitivity:  d ln|E| / d ln(eps-1), band resolved, and the
                            uniform delta_eps that WOULD clear the gate.

Fe eps(i xi) is built with the SCREEN-GRADE pipeline of
`scripts/t1_material_screen.py` (Ordal 1988 far-IR Drude tail + Werner 2009
REELS 0.5-70.5 eV + Henke Fe to 30 keV) -- the identical recipe the repo
already uses for W. The Fe CFG/SOLID entries are INJECTED at runtime; the
committed screen file is not edited, so the frozen screen verdict map is
untouched.

Usage:
    python scripts/t1_q62_fm_proximity.py --validate   # gates only
    python scripts/t1_q62_fm_proximity.py --all        # full run
    python scripts/t1_q62_fm_proximity.py --all --json # + artifact
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import t1_material_screen as MS                                    # noqa: E402
from t1_kk_core import (HBAR_EVS, drude_tail_ixi, eps_ixi, hwp1,   # noqa: E402
                        n_eff)
from t1_ir_eps_ixi import eps_ir_fit                               # noqa: E402
from lifshitz_ref import (HBAR, C, K_B, lifshitz_E_per_A,          # noqa: E402
                          lifshitz_E_per_A_T, pec)
from lifshitz_multilayer import lifshitz_coated_E_per_A            # noqa: E402

S_FLOOR = 0.7e-9                       # m, the record floor gap
XI_MED = 7.58 / HBAR_EVS               # rad/s, measured median xi at 0.7 nm
XI_C07 = C / (2 * S_FLOOR)             # rad/s, naive 141 eV probe
T_C_FE = 1043.0                        # K, Fe Curie temperature
DEX_FE = 2.0                           # eV, Fe 3d exchange splitting
GATE_ORDERS = 0.05                     # PRE-REGISTERED

# ---------------------------------------------------------------------------
# Fe: inject into the screen pipeline (does not touch the committed screen)
# ---------------------------------------------------------------------------
MS.SOLID["Fe"] = (7.874e3, 55.845e-3, 26)
MS.CFG["Fe"] = dict(
    dir="fe", henke=["henke-fe.nff"],
    branches=[("ordal-1988-fe.txt", 0.05, 1.86),
              ("werner-2009-fe.txt", 1.86, 70.5)],
    tail_fit=("ordal-1988-fe.txt", 0.04), bridges=[],
    note="Ordal 1988 far-IR + Werner 2009 REELS 0.5-70.5 eV + Henke Fe. "
         "Identical recipe to the committed W row.")


def build_fe():
    grid, eps2, tail, seams, tail_e = MS.build_material("Fe")
    return grid, eps2, tail, seams, tail_e


def eps_from(grid, eps2, tail):
    return MS.make_eps_fn(grid, eps2, tail)


# ---------------------------------------------------------------------------
# magnetodielectric Lifshitz (mu != 1), same quadrature as the 2026-08-03 report
# ---------------------------------------------------------------------------
def E_md(d, eps_a, mu_a, eps_b=None, mu_b=None, n_xi=120, n_k=120):
    eps_b = eps_a if eps_b is None else eps_b
    mu_b = mu_a if mu_b is None else mu_b
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xis, dxi = (C / (2 * d)) * u / (1 - u), (C / (2 * d)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra, dkap = (1 / (2 * d)) * v / (1 - v), (1 / (2 * d)) * wv / (1 - v) ** 2
    tot = 0.0
    for x, dx in zip(xis, dxi):
        kap, k02 = x / C + kap_extra, (x / C) ** 2
        ea, ma, eb, mb = eps_a(x), mu_a(x), eps_b(x), mu_b(x)
        k1a = np.sqrt(kap ** 2 + (ea * ma - 1.0) * k02)
        k1b = np.sqrt(kap ** 2 + (eb * mb - 1.0) * k02)
        ra_tm = (ea * kap - k1a) / (ea * kap + k1a)
        ra_te = (ma * kap - k1a) / (ma * kap + k1a)
        rb_tm = (eb * kap - k1b) / (eb * kap + k1b)
        rb_te = (mb * kap - k1b) / (mb * kap + k1b)
        ex = np.exp(-2.0 * kap * d)
        tot += dx * float(np.dot(dkap, kap * (np.log1p(-ra_tm * rb_tm * ex)
                                              + np.log1p(-ra_te * rb_te * ex))))
    return HBAR / (4 * np.pi ** 2) * tot


ONE = lambda xi: 1.0                                              # noqa: E731
mu_lorentz = lambda F, w0: (lambda xi: 1.0 + F / (1.0 + (xi / w0) ** 2))  # noqa


# ---------------------------------------------------------------------------
# eps2 perturbations for the T_C channel (all f-sum-aware)
# ---------------------------------------------------------------------------
def eps_split_ixi(xi_rad, grid, eps2, tail, a_eV, lo, hi):
    """eps(i xi) after an EXACTLY f-sum-conserving exchange split of width 2a.

    The KK integral is  eps(i xi) - 1 = (2/pi) INT_0^inf g(w)/(w^2+xi^2) dw
    with the f-sum density g(w) = w eps2(w), which is EVEN under w -> -w
    (eps2 is odd).  Splitting a band into two sub-bands at +/- a is, on the
    real line, the convolution  G -> 1/2 [G(.-a) + G(.+a)];  substituting and
    changing variables moves the split onto the KERNEL:

        1/(w^2+xi^2)  ->  1/2 [ 1/((w+a)^2+xi^2) + 1/((w-a)^2+xi^2) ]

    applied only for w in [lo, hi].  No resampling of eps2 -> no leakage of
    Drude weight across the window edge (the bug in the first draft, which
    inflated the f-sum by x2.7), and INT g dw is conserved IDENTICALLY:
    only the second moment moves, by a^2 * (window weight).  This is exactly
    the quantity eps(i xi) responds to at xi above the band.
    """
    xi = np.atleast_1d(np.asarray(xi_rad, float)) * HBAR_EVS
    g = grid * eps2
    W = (grid >= lo) & (grid <= hi)
    k0 = 1.0 / (grid[None, :] ** 2 + xi[:, None] ** 2)
    ka = 0.5 * (1.0 / ((grid[None, :] + a_eV) ** 2 + xi[:, None] ** 2)
                + 1.0 / ((grid[None, :] - a_eV) ** 2 + xi[:, None] ** 2))
    K = np.where(W[None, :], ka, k0)
    out = 1.0 + (2 / np.pi) * np.trapezoid((grid * g)[None, :] * K,
                                           np.log(grid), axis=1)
    if tail is not None:
        out = out + drude_tail_ixi(xi, grid[0], *tail)
    return out


def make_split_eps_fn(grid, eps2, tail, a_eV, lo, hi):
    xi_g = np.geomspace(1e11, 1e19, 600)
    vals = eps_split_ixi(xi_g, grid, eps2, tail, a_eV, lo, hi)
    lg, lv = np.log(xi_g), np.log(np.maximum(vals - 1.0, 1e-300))

    def fn(xi):
        xi = np.asarray(xi, dtype=float)
        return 1.0 + np.exp(np.interp(np.log(xi), lg, lv))
    return fn


def scale_eps2_band(grid, eps2, q, lo, hi):
    """Non-conserving generous bracket: eps2 -> eps2*(1+q) inside [lo,hi]."""
    out = eps2.copy()
    m = (grid >= lo) & (grid <= hi)
    out[m] = out[m] * (1.0 + q)
    return out


def add_lorentz_eps2(grid, eps2, w0, gamma, peak):
    """Add a Lorentzian absorption band of peak height `peak` at w0."""
    return eps2 + peak * (gamma / 2.0) ** 2 / ((grid - w0) ** 2 + (gamma / 2.0) ** 2)


# ---------------------------------------------------------------------------
def band_sensitivity(eps_fn, d, bands, delta=0.05):
    """d ln|E| / d ln(eps-1) restricted to each [lo,hi] eV band (central diff)."""
    E0 = lifshitz_E_per_A(d, eps_fn)
    out = []
    for lo, hi in bands:
        def mk(sgn):
            def f(xi):
                xi = np.asarray(xi, float)
                e = eps_fn(xi)
                eV = xi * HBAR_EVS
                w = np.where((eV >= lo) & (eV <= hi), 1.0 + sgn * delta, 1.0)
                return 1.0 + (e - 1.0) * w
            return f
        Ep, Em = lifshitz_E_per_A(d, mk(+1)), lifshitz_E_per_A(d, mk(-1))
        S = (np.log(abs(Ep)) - np.log(abs(Em))) / (2 * np.log1p(delta))
        out.append((lo, hi, float(S)))
    return E0, out


# ---------------------------------------------------------------------------
def validate(verbose=True):
    """Gate battery. Returns (n_fail, info)."""
    fails = []
    info = {}
    grid, eps2, tail, seams, tail_e = build_fe()
    fn = eps_from(grid, eps2, tail)
    Z = MS.SOLID["Fe"][2]
    ne = n_eff(grid, eps2, hwp1(MS.n_unit("Fe")))[-1] + tail_e
    info["fe_tail_wp_eV"], info["fe_tail_gamma_eV"] = float(tail[0]), float(tail[1])
    info["fe_n_eff"] = float(ne)

    g1 = ne / Z
    ok = 0.85 <= g1 <= 1.15
    if verbose:
        print(f"  G1 Fe f-sum n_eff+tail = {ne:6.2f} vs Z=26   ratio {g1:.3f}"
              f"  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G1")

    e_inf = fn(1e20) - 1
    ok = e_inf < 1e-3
    if verbose:
        print(f"  G2 Fe eps(i 1e20)-1 = {e_inf:.2e}  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G2")

    for nm, Ej, r in seams:
        ok = 0.4 <= r <= 2.5
        if verbose:
            print(f"  G3 seam {nm:<18s} at {Ej:7.2f} eV ratio {r:.3f}"
                  f"  [{'PASS' if ok else 'FAIL'}]")
        if not ok:
            fails.append(f"G3:{nm}")
    info["fe_seams"] = [(nm, float(Ej), float(r)) for nm, Ej, r in seams]

    direct = eps_ixi(np.array([XI_MED]), grid, eps2, tail)[0]
    d0 = abs(fn(XI_MED) / direct - 1)
    ok = d0 < 5e-3
    if verbose:
        print(f"  G0 interp vs direct KK at xi_med: dev {d0*100:.4f}%"
              f"  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G0")

    # G4: Johnson & Christy 1974 is an INDEPENDENT Fe spine over 0.64-6.6 eV.
    # Cross-check eps2 there (different lab, method, decade vs Werner REELS).
    E_jc, e2_jc, _ = MS.load_nk(MS.DATA / "fe" / "johnson-1974-fe.txt")
    m = (E_jc > 1.0) & (E_jc < 6.0)
    ref = MS.loglog_interp(E_jc[m], grid, eps2)
    med = float(np.median(ref / e2_jc[m]))
    ok = 0.6 <= med <= 1.7
    if verbose:
        print(f"  G4 spine A vs Johnson&Christy 1-6 eV: median ratio {med:.3f}"
              f"  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G4")
    info["fe_vs_jc_median_ratio"] = med

    # G5: mu=1 reproduction -- E_md must reproduce lifshitz_E_per_A on Ir
    e_md = E_md(S_FLOOR, eps_ir_fit, ONE)
    e_ref = lifshitz_E_per_A(S_FLOOR, eps_ir_fit)
    dev = abs(e_md / e_ref - 1)
    ok = dev < 3e-3
    if verbose:
        print(f"  G5 E_md(mu=1) vs lifshitz_ref on Ir @0.7nm: dev {dev*100:.4f}%"
              f"  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G5")

    # G6: Proposition M1 CI gate -- no magnetodielectric row may beat PEC.
    worst = 0.0
    for F, w0 in ((1e5, 1e10), (1e7, 1e8), (1.0, 1e13)):
        r = E_md(S_FLOOR, eps_ir_fit, mu_lorentz(F, w0), n_xi=60, n_k=60) / pec(S_FLOOR)
        worst = max(worst, r)
    ok = worst <= 1.0
    if verbose:
        print(f"  G6 M1 CI gate max |E|/|E_PEC| = {worst:.4f}"
              f"  [{'PASS' if ok else 'FAIL - SOLVER BUG (F3)'}]")
    if not ok:
        fails.append("G6")
    info["m1_gate_max_ratio"] = float(worst)

    # G7: bilayer t -> 0 must reduce to the bare Ir half-space
    e_t0 = lifshitz_coated_E_per_A(S_FLOOR, eps_ir_fit, eps_from(*build_fe()[:3]),
                                   eps_ir_fit, 0.0, n_xi=64, n_k=64)
    e_ir = lifshitz_coated_E_per_A(S_FLOOR, eps_ir_fit, eps_ir_fit, eps_ir_fit,
                                   1e-9, n_xi=64, n_k=64)
    dev = abs(e_t0 / e_ir - 1)
    ok = dev < 1e-9
    if verbose:
        print(f"  G7 bilayer t->0 == bare Ir: dev {dev:.2e}"
              f"  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G7")

    # G8: the C2 split kernel must conserve the f-sum IDENTICALLY.  At
    # xi -> inf, eps(i xi) - 1 -> (2/pi) INT g dw / xi^2, so the split and
    # unsplit curves must agree there to machine-ish precision.  A failure
    # means spectral weight was created -- exactly the first-draft bug.
    xi_hi = 1e5 / HBAR_EVS
    a = eps_ixi(np.array([xi_hi]), grid, eps2, tail)[0] - 1.0
    b = eps_split_ixi(np.array([xi_hi]), grid, eps2, tail, 1.0, 0.0, 35.0)[0] - 1.0
    dev = abs(b / a - 1)
    ok = dev < 1e-6
    if verbose:
        print(f"  G8 C2 split f-sum conservation at 100 keV: dev {dev:.2e}"
              f"  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G8")
    info["c2_fsum_dev"] = float(dev)

    # G9: the second moment MUST move by exactly a^2 * (window weight).
    # Read it off the xi^-4 coefficient of the same expansion.
    xi_t = 300.0 / HBAR_EVS
    e0 = eps_ixi(np.array([xi_t]), grid, eps2, tail)[0] - 1.0
    es = eps_split_ixi(np.array([xi_t]), grid, eps2, tail, 1.0, 0.0, 35.0)[0] - 1.0
    g = grid * eps2
    W = (grid >= 0.0) & (grid <= 35.0)
    m0w = np.trapezoid((grid * g)[W], np.log(grid[W]))
    pred = -(2 / np.pi) * (1.0 ** 2) * m0w / (300.0 ** 4)
    ok = abs((es - e0) / pred - 1) < 0.25
    if verbose:
        print(f"  G9 C2 2nd-moment law: measured {es-e0:.4e} vs predicted"
              f" {pred:.4e} (ratio {(es-e0)/pred:.4f})  [{'PASS' if ok else 'FAIL'}]")
    if not ok:
        fails.append("G9")
    info["c2_second_moment_ratio"] = float((es - e0) / pred)

    return len(fails), info, fails


# ---------------------------------------------------------------------------
def run(write_json=False):
    print("=" * 78)
    print("Q-62  FM-PROXIMITY HYPOTHESIS  (Ir/Fe bilayer near T_C, s = 0.7 nm)")
    print(f"PRE-REGISTERED GATE: enhancement > +{GATE_ORDERS} orders (log10)")
    print("=" * 78)
    out = {"gate_orders": GATE_ORDERS, "s_m": S_FLOOR}

    print("\n[GATES]")
    nfail, ginfo, flist = validate()
    out["gates_failed"] = flist
    out.update(ginfo)
    if nfail:
        print(f"  !! {nfail} gate(s) failed: {flist}")

    grid, eps2, tail, seams, tail_e = build_fe()
    eps_fe = eps_from(grid, eps2, tail)

    # ---- baselines -------------------------------------------------------
    print("\n[0] BASELINES at s = 0.700 nm")
    E_ir = lifshitz_E_per_A(S_FLOOR, eps_ir_fit)
    E_fe = lifshitz_E_per_A(S_FLOOR, eps_fe)
    E_pec = pec(S_FLOOR)
    grid_ir, eps2_ir, tail_ir, _, _ = MS.build_material("Ir")
    E_ir_screen = lifshitz_E_per_A(S_FLOOR, eps_from(grid_ir, eps2_ir, tail_ir))
    print(f"  eps(i xi) at xi_med = 7.58 eV : Ir {eps_ir_fit(np.array([XI_MED]))[0]:8.3f}"
          f"   Fe {eps_fe(XI_MED):8.3f}")
    print(f"  eps(i xi) at 141 eV (naive)   : Ir {eps_ir_fit(np.array([XI_C07]))[0]:8.4f}"
          f"   Fe {eps_fe(XI_C07):8.4f}")
    print(f"  |E| Ir (record fit)  = {abs(E_ir):.4e} J/m^2   "
          f"({abs(E_ir/E_pec)*100:5.2f} % of PEC)")
    print(f"  |E| Ir (screen-grade)= {abs(E_ir_screen):.4e} J/m^2   "
          f"(consistency {E_ir_screen/E_ir:.4f})")
    print(f"  |E| Fe (screen-grade)= {abs(E_fe):.4e} J/m^2   "
          f"({abs(E_fe/E_pec)*100:5.2f} % of PEC)")
    d_fe = np.log10(abs(E_fe) / abs(E_ir))
    d_fe_s = np.log10(abs(E_fe) / abs(E_ir_screen))
    print(f"  Fe-for-Ir SURFACE SWAP: {d_fe:+.4f} orders vs record Ir, "
          f"{d_fe_s:+.4f} orders like-for-like (both screen-grade)")
    out.update(E_ir=float(E_ir), E_fe=float(E_fe), E_ir_screen=float(E_ir_screen),
               E_pec=float(E_pec), swap_orders=float(d_fe),
               swap_orders_like=float(d_fe_s),
               eps_ir_xi_med=float(eps_ir_fit(np.array([XI_MED]))[0]),
               eps_fe_xi_med=float(eps_fe(XI_MED)))

    # ---- channel A: mu ---------------------------------------------------
    print("\n[A] mu(i xi) CHANNEL  (0.7 nm re-anchor of the frozen 2026-08-03 verdict)")
    # FMR sum-rule bound: the whole magnetic spectral weight of a ferromagnet
    # sits below w_M = gamma * 4 pi M_s (Fe: 4 pi M_s = 21.5 kG, gamma/2pi =
    # 2.8 MHz/Oe -> 60.2 GHz).  mu(i xi) - 1 <= (w_M / xi)^2 at xi >> w_M.
    f_M = 2.8e6 * 21.5e3                       # Hz, = gamma/2pi * 4 pi M_s
    w_M = 2 * np.pi * f_M
    for label, xi in (("xi_med = 7.58 eV", XI_MED), ("xi_c = 141 eV", XI_C07)):
        print(f"  FMR sum-rule bound  mu(i {label}) - 1  <=  {(w_M/xi)**2:.2e}")
    out["mu_bound_xi_med"] = float((w_M / XI_MED) ** 2)
    out["mu_bound_xi_c"] = float((w_M / XI_C07) ** 2)
    rows = []
    for label, F, w0 in (("Fe ferromagnetic resonance (mu0=1e5, 1.6 GHz)", 1e5, 1e10),
                         ("Fe near T_C, chi x100 with critical slowing", 1e7, 1e8),
                         ("Fe near T_C, chi x100 at FIXED w0 (unphysical)", 1e7, 1e10),
                         ("best demonstrated THz metamaterial (mu0=2)", 1.0, 1e13)):
        mu = mu_lorentz(F, w0)
        r = E_md(S_FLOOR, eps_ir_fit, mu) / E_md(S_FLOOR, eps_ir_fit, ONE)
        dmu = F / (1 + (XI_MED / w0) ** 2)
        print(f"  {label:<46s} mu(i xi_med)-1 = {dmu:.2e}  ratio {r:.9f}"
              f"  = {np.log10(r):+.3e} orders")
        rows.append(dict(label=label, F=F, w0=w0, dmu_xi_med=float(dmu),
                         ratio=float(r), orders=float(np.log10(r))))
    out["mu_rows"] = rows
    print("  NOTE: the KK tail invariant is F*w0^2. Critical slowing down at T_C"
          "\n        lowers w0 at least as fast as chi rises, so approaching T_C"
          "\n        makes this channel WEAKER, not stronger.")

    # ---- channel A0: the n = 0 Matsubara term ----------------------------
    print("\n[A0] n = 0 CLASSICAL TERM  (the only full-strength mu(0) entry point)")
    frac = (K_B * 300.0 * 1.2020569 / (16 * np.pi * S_FLOOR ** 2)) / abs(E_pec)
    print(f"  ideal-metal n=0 weight at 0.7 nm, 300 K : {frac:.3e} of |E_PEC|")
    E_T = lifshitz_E_per_A_T(S_FLOOR, eps_ir_fit, 300.0)
    print(f"  |E(300 K)| / |E(T=0)| for Ir            : {E_T/E_ir:.6f}")
    print(f"  UPPER BOUND on any mu(0) effect (n=0 TE turned fully on, x2):"
          f"  {np.log10(1+frac):+.2e} orders")
    out["n0_weight_frac"] = float(frac)
    out["n0_upper_bound_orders"] = float(np.log10(1 + frac))

    # ---- channel B: bilayer geometry -------------------------------------
    print("\n[B] BILAYER GEOMETRY  Fe(t) on Ir, gap-facing")
    print(f"  {'t (nm)':>8} {'|E| (J/m^2)':>14} {'vs flat Ir (orders)':>21}")
    E_ir_c = lifshitz_coated_E_per_A(S_FLOOR, eps_ir_fit, eps_ir_fit, eps_ir_fit,
                                     5e-9, n_xi=64, n_k=64)
    bil = []
    for t_nm in (0.0, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0, 5.0):
        e = lifshitz_coated_E_per_A(S_FLOOR, eps_ir_fit, eps_fe, eps_ir_fit,
                                    t_nm * 1e-9, n_xi=64, n_k=64)
        o = np.log10(abs(e) / abs(E_ir_c))
        print(f"  {t_nm:8.2f} {abs(e):14.5e} {o:+21.4f}")
        bil.append(dict(t_nm=t_nm, E=float(e), orders=float(o)))
    out["bilayer"] = bil
    out["bilayer_best_orders"] = float(max(b["orders"] for b in bil))
    print(f"  BEST bilayer thickness: {max(bil, key=lambda b: b['orders'])['t_nm']} nm"
          f"  ({out['bilayer_best_orders']:+.4f} orders) -- t = 0 IS pure Ir")

    # ---- channel D: sensitivity ------------------------------------------
    print("\n[D] SENSITIVITY  S = d ln|E| / d ln(eps-1), flat Fe pair @ 0.7 nm")
    bands = [(0.0, 1.0), (1.0, 5.0), (5.0, 10.0), (10.0, 35.0), (35.0, 1e5),
             (0.0, 1e5)]
    _, sens = band_sensitivity(eps_fe, S_FLOOR, bands)
    for lo, hi, S in sens:
        print(f"  band {lo:7.1f} - {hi:<9.1f} eV : S = {S:.4f}")
    S_tot = sens[-1][2]
    need = GATE_ORDERS * np.log(10) / S_tot
    print(f"  UNIFORM delta_eps/(eps-1) needed to clear the +{GATE_ORDERS} gate:"
          f"  {need*100:.1f} %")
    out["sensitivity"] = [dict(lo=lo, hi=hi, S=S) for lo, hi, S in sens]
    out["delta_eps_needed_pct"] = float(need * 100)

    # ---- channel C: the eps(i xi) route through the magnetic transition ---
    print("\n[C] eps(i xi) CHANNEL -- T_C-adjacent ELECTRIC effects on Fe")
    crows = []

    # C1 spin-disorder resistivity -> Drude damping
    print("  C1 spin-disorder resistivity (de Gennes-Friedel) -> Drude gamma")
    for fac in (2.0, 5.0, 10.0, 20.0):
        fn = eps_from(grid, eps2, (tail[0], tail[1] * fac))
        e = lifshitz_E_per_A(S_FLOOR, fn)
        o = np.log10(abs(e) / abs(E_fe))
        print(f"     gamma x{fac:<5.1f} ({tail[1]*fac:.4f} eV): {o:+.5f} orders")
        crows.append(dict(model="C1_drude_gamma", param=fac, orders=float(o)))

    # C2 exchange-splitting redistribution (EXACTLY f-sum conserving)
    print("  C2 exchange-splitting redistribution, f-sum conserving (kernel form)")
    print("     |D| = the FM->PM change in splitting. Sign of the reported number"
          "\n     is for UN-splitting (PM side gains); splitting costs the same.")
    for D, lo, hi in ((1.0, 0.0, 10.0), (2.0, 0.0, 10.0), (2.0, 0.0, 35.0),
                      (4.0, 0.0, 35.0)):
        fn = make_split_eps_fn(grid, eps2, tail, D / 2.0, lo, hi)
        e = lifshitz_E_per_A(S_FLOOR, fn)
        o = -np.log10(abs(e) / abs(E_fe))     # un-split = reverse the sign
        print(f"     D = {D:.1f} eV over {lo}-{hi} eV: {o:+.5f} orders"
              f"   [eps(i xi_med) {fn(XI_MED):.4f} vs {E_fe and eps_fe(XI_MED):.4f}]")
        crows.append(dict(model="C2_exchange_split", param=D, window=[lo, hi],
                          orders=float(o)))

    # C3 the measured T_C optical anomaly (Ni 1.5-1.96 eV feature)
    print("  C3 measured T_C optical anomaly (Ni-scale feature at 1.5-2.0 eV)")
    print("     [NON-conserving: weight is ADDED, deliberately generous]")
    for w0, gam, peak in ((1.96, 0.5, 0.5), (1.96, 0.5, 2.0), (1.5, 1.0, 5.0)):
        e2p = add_lorentz_eps2(grid, eps2, w0, gam, peak)
        fn = eps_from(grid, e2p, tail)
        e = lifshitz_E_per_A(S_FLOOR, fn)
        o = np.log10(abs(e) / abs(E_fe))
        print(f"     Lorentz w0={w0} eV, FWHM={gam} eV, peak d_eps2={peak}:"
              f" {o:+.5f} orders")
        crows.append(dict(model="C3_TC_anomaly", w0=w0, gamma=gam, peak=peak,
                          orders=float(o)))

    # C4 blunt non-conserving bracket: uniform eps2 boost in the d-band window
    print("  C4 blunt bracket: uniform eps2 x(1+q) over 1-10 eV (f-sum VIOLATED)")
    for q in (0.05, 0.10, 0.25):
        fn = eps_from(grid, scale_eps2_band(grid, eps2, q, 1.0, 10.0), tail)
        e = lifshitz_E_per_A(S_FLOOR, fn)
        o = np.log10(abs(e) / abs(E_fe))
        print(f"     q = {q*100:4.0f} %: {o:+.5f} orders")
        crows.append(dict(model="C4_uniform_boost", param=q, orders=float(o)))
    out["eps_channel"] = crows
    out["eps_channel_best_orders"] = float(max(r["orders"] for r in crows))

    # ---- temperature scaling ---------------------------------------------
    print("\n[T] TEMPERATURE DEPENDENCE of the eps_xx magnetic term")
    print("  Any magnetic contribution to the DIAGONAL eps is even in M:")
    print("  d_eps_xx ~ M(T)^2 = M0^2 (1 - T/T_C)^(2 beta), beta = 0.365"
          " (3D Heisenberg).")
    beta = 0.365
    trow = []
    for red in (0.5, 0.2, 0.1, 0.01, 1e-3, 1e-4):
        f = red ** (2 * beta)
        print(f"   1 - T/T_C = {red:<7.4g}  (T = {T_C_FE*(1-red):7.1f} K):"
              f"  d_eps_xx / d_eps_xx(T=0) = {f:.4f}")
        trow.append(dict(reduced_t=red, T_K=float(T_C_FE * (1 - red)), frac=float(f)))
    out["temperature_scaling"] = trow

    # ---- verdict ----------------------------------------------------------
    print("\n" + "=" * 78)
    defens = [r for r in crows if r["model"] != "C4_uniform_boost"]
    best_eps = max(r["orders"] for r in defens)          # defensible only
    best_blunt = max(r["orders"] for r in crows)
    out["eps_channel_best_defensible_orders"] = float(best_eps)
    out["eps_channel_best_blunt_orders"] = float(best_blunt)
    best_mu = max(r["orders"] for r in out["mu_rows"])
    need_tot = (GATE_ORDERS - out["swap_orders"]) * np.log(10) / S_tot
    print(f"  to clear the gate the eps channel alone would need a UNIFORM"
          f"\n  {need_tot*100:.1f} % lift of (eps-1) at every frequency"
          f" (swap penalty included)")
    out["delta_eps_needed_incl_swap_pct"] = float(need_tot * 100)
    best_geom = out["bilayer_best_orders"]
    # the honest total: the Fe surface must be there for any FM effect at all
    total_best = out["swap_orders"] + max(0.0, best_eps) + max(0.0, best_mu) \
        + out["n0_upper_bound_orders"]
    print(f"  best mu-channel        : {best_mu:+.6f} orders")
    print(f"  n=0 mu(0) upper bound  : {out['n0_upper_bound_orders']:+.6f} orders")
    print(f"  best eps-channel (T_C) : {best_eps:+.6f} orders  [defensible: C1-C3]")
    print(f"  blunt f-sum-VIOLATING  : {best_blunt:+.6f} orders  [C4, not defensible]")
    print(f"  Fe-for-Ir surface swap : {out['swap_orders']:+.6f} orders")
    print(f"  best bilayer geometry  : {best_geom:+.6f} orders (t=0 -> pure Ir)")
    total_blunt = out["swap_orders"] + max(0.0, best_blunt) + max(0.0, best_mu) \
        + out["n0_upper_bound_orders"]
    print(f"  ------------------------------------------------")
    print(f"  MOST GENEROUS TOTAL    : {total_best:+.6f} orders vs flat Ir")
    print(f"  ... with the C4 bracket: {total_blunt:+.6f} orders vs flat Ir")
    out["most_generous_total_blunt_orders"] = float(total_blunt)
    fired = total_blunt > GATE_ORDERS
    print(f"  GATE (> +{GATE_ORDERS}) : {'FIRED' if fired else 'NOT FIRED -> NULL'}")
    out.update(best_mu_orders=float(best_mu), best_eps_orders=float(best_eps),
               best_geom_orders=float(best_geom),
               most_generous_total_orders=float(total_best), gate_fired=bool(fired))
    print("=" * 78)

    if write_json:
        p = ROOT / "data" / "artifacts" / "q62"
        p.mkdir(parents=True, exist_ok=True)
        (p / "fm_proximity.json").write_text(json.dumps(out, indent=2))
        print(f"  artifact -> {p / 'fm_proximity.json'}")
    return 0 if not nfail else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.validate and not a.all:
        n, _, f = validate()
        print(f"\n{'ALL GATES PASS' if not n else f'{n} FAILED: {f}'}")
        return 0 if not n else 1
    return run(write_json=a.json)


if __name__ == "__main__":
    raise SystemExit(main())
