#!/usr/bin/env python3
"""Q-51 -- graphene monolayer on the T1 Ir floor plates: does a 2D Dirac
overlayer buy anything?

Hypothesis under test (TASK_QUEUE Q-51): graphene's massless-Dirac band
structure gives an "anomalous polarization at optical/UV frequencies not
available in bulk metals", so a graphene monolayer on the Ir plates could
raise the effective surface response and deepen the T1 Casimir floor.

What this script does
---------------------
1. Builds graphene's eps(i xi) three ways, all through the standard thin-slab
   map used in the Casimir-graphene literature (and already recorded in
   docs/t1-weyl-casimir-literature.md Sec.4a):

       eps_gr(i xi) = 1 + sigma_2D(i xi) / (eps0 xi t_g),  t_g = 0.335 nm

   * MODEL A  "universal / constant-conductivity": sigma_2D = sigma0 =
     e^2/(4 hbar) at every frequency.  This is the literature's constant
     conductivity model (Dirac cone, mu = 0, T = 0), where sigma(i xi) is
     exactly sigma0.  It is quantitatively good only up to ~2-3 eV; carried
     here EXTRAPOLATED to all xi as the deliberately generous bracket.
   * MODEL B  "f-sum anchored" (model of record for this task): a
     Kramers-Kronig transform of an explicit Re sigma_2D(omega) built from
     (i) the measured universal plateau below ~3 eV, (ii) the excitonic
     pi->pi* peak at 4.6 eV, (iii) the sigma->sigma* band around 14 eV,
     (iv) the C 1s core at ~290 eV, with the oscillator strengths fixed
     BY CONSTRUCTION to 1 / 3 / 2 electrons per carbon atom.
   * CEILING  "f-sum ceiling": the rigorous upper bound obtained by moving
     the entire valence + core spectral weight to omega -> 0,
         chi_A(i xi) <= 2 W_tot / (pi eps0 xi^2),   W_tot = int Re sigma dw.
     No causal passive graphene can exceed this at any xi.

2. Compares those against the Ir eps(i xi) MODEL OF RECORD
   (t1_floor_volumetric.eps_ir) both volumetrically (eps - 1) and -- the
   quantity that actually decides a surface overlayer -- as AREAL
   susceptibility per nanometre of occupied thickness.

3. Prices the overlayer on the exact N8/Q-37 record path
   (s = 0.7 nm, t* = 0.5203 nm, Ir/vacuum periodic stack) with three
   geometries, using the same two-sided TMM the record uses:
       P1  graphene slab (0.335 nm) on each film face, vacuum gap held at
           the 0.7 nm granularity floor  -> period grows by 2 t_g
       P2  zero-thickness graphene sheet at its measured physisorption
           height h = 0.338 nm above Ir(111)  -> period grows by 2(h)
       C1  zero-thickness sheet sitting AT the Ir surface, zero standoff,
           zero volume -- the Q-34-style "granted every impossible factor"
           ceiling arm.  This is the only |E|-increasing arm and it is
           graded as a conditional ceiling, never as headroom.

4. Grades the VC verdict's pre-registered T1 reopening falsifier
   "eps(i xi) >> Ir above 100 eV" (data/vc/2026-09-12-t1-verdict.md) at
   xi = 141 eV -- and ONLY there; per m03-floor-forensics the 141 eV point
   carries 0.77 % of the floor energy, so the physics is priced over the
   real 1-35 eV source band instead (Q-36 precedent).

Everything is a static T = 0 equilibrium Casimir number.  No sampling time,
no QI claim (F3).  No Docker, no solver runs.

Usage
-----
    python scripts/t1_graphene_ir.py --check      # pin battery (~90 s)
    python scripts/t1_graphene_ir.py --eps        # eps(i xi) comparison table
    python scripts/t1_graphene_ir.py --rtm        # r_TM shift map
    python scripts/t1_graphene_ir.py --floor      # delta-u on the record path
    python scripts/t1_graphene_ir.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_multilayer import _fresnel                              # noqa: E402
from t1_floor_volumetric import (                                     # noqa: E402
    NM, VAC, e_add, eps_ir, lifshitz_twosided_gap, t_star, u_of)

HBAR = 1.0546e-34
HBAR_EVS = 6.582119569e-16
EPS0 = 8.8542e-12
M_E = 9.109e-31
E_CH = 1.602e-19
C_LIGHT = 2.998e8

# --- graphene structural constants ----------------------------------------
# C-C bond 1.42 A (graphene lattice a = 2.46 A); 2 atoms per (3 sqrt3/2) a_cc^2
# cell -> n_atom = 3.818e19 m^-2.  Slab-map thickness t_g = graphite
# interlayer spacing 0.335 nm -- the value used throughout the Casimir-
# graphene literature and in docs/t1-weyl-casimir-literature.md Sec.4a.
A_CC = 1.42e-10
N_ATOM_2D = 2.0 / ((3 * np.sqrt(3) / 2) * A_CC ** 2)
T_G = 0.335e-9
T_G_NM = 0.335
# graphene/Ir(111) physisorption height, 3.38 A (Busse et al., PRL 107,
# 036101 (2011); Hamalainen et al., PRB 88, 201406(R) (2013) moire 0.04-0.06
# nm corrugation on top of it).  Ir(111) is the canonical epitaxial graphene
# substrate -- the ONE piece of good news for this hypothesis.
H_PHYSISORB_NM = 0.338
SIGMA0 = E_CH ** 2 / (4 * HBAR)          # universal conductivity, 6.084e-5 S

# f-sum weight of ONE electron per carbon atom, expressed as the frequency
# width it would occupy at sigma0:  int Re sigma dw = pi e^2 n_2D / (2 m).
W_PER_ELECTRON = np.pi * E_CH ** 2 * N_ATOM_2D / (2 * M_E) / SIGMA0   # rad/s
W_PER_ELECTRON_EV = W_PER_ELECTRON * HBAR_EVS                        # 18.279 eV

# --- Model B spectral placement (literature-anchored, see report Sec.3) ----
# pi band: Dirac plateau + excitonic pi->pi* saddle-point peak at 4.6 eV
# (Kravets 2010 PRB 81 155413; Mak 2011 PRL 106 046401 -- measured peak
# absorbance ~9-11 % vs the 2.3 % universal value, i.e. ~4-5 sigma0).
# The optical sum rule for graphite saturates near 8 eV at 1 electron/atom.
PI_PLATEAU_EV, PI_PLATEAU_W_EV = 8.5, 1.0
PI_PEAK_EV, PI_PEAK_G_EV = 4.6, 2.4
SIGMA_PEAK_EV, SIGMA_PEAK_G_EV = 14.0, 9.0     # sigma->sigma*, 3 e/atom
CORE_PEAK_EV, CORE_PEAK_G_EV = 290.0, 60.0     # C 1s, 2 e/atom
N_E_PI, N_E_SIGMA, N_E_CORE = 1.0, 3.0, 2.0

# --- record path (N8 / Q-37 / tunneling-verify) ---------------------------
S_REC_NM, T_REC_NM = 0.7, 0.5203
U_REC = 1.4559003e7                # J/m^3, bit-identical across Q-37 and Q-46
ORDERS_REC = 12.636
S_BUILD_NM = T_BUILD_NM = 5.0      # buildable cell (min feature 5 nm)
XI_VC_EV = 141.0                   # the VC falsifier's quoted xi_c
BAND_EV = (1.0, 35.0)              # m03-forensics floor source band
BAND_MEDIAN_EV = 7.6               # median of the 0.7 nm source band
BAND_P90_EV = 31.2                 # 90 % of floor energy below this

OUT_JSON = ROOT / "data" / "artifacts" / "q51" / "graphene_ir.json"


def rad(ev):
    return np.asarray(ev, float) / HBAR_EVS


def evf(r):
    return np.asarray(r, float) * HBAR_EVS


# =========================================================================
# graphene sheet conductivity models
# =========================================================================
def _lorentz(w, w0, g):
    return (g / 2) / np.pi / ((w - w0) ** 2 + (g / 2) ** 2)


_W_GRID = np.geomspace(1e-4, 3e4, 300_000)     # eV, for KK + normalisation


def _norm(shape_fn, target_ev):
    """Scale a shape so that its integral over omega > 0 equals target_ev."""
    return target_ev / float(np.trapezoid(shape_fn(_W_GRID), _W_GRID))


def sigma_over_sigma0(w_ev):
    """Model B:  Re sigma_2D(omega) / sigma0, f-sum anchored by construction."""
    w = np.asarray(w_ev, float)

    def plateau(x):
        z = np.clip((x - PI_PLATEAU_EV) / PI_PLATEAU_W_EV, -50, 50)
        return 1.0 / (1.0 + np.exp(z))

    w_plat = float(np.trapezoid(plateau(_W_GRID), _W_GRID))
    a_pi = _norm(lambda x: _lorentz(x, PI_PEAK_EV, PI_PEAK_G_EV),
                 max(N_E_PI * W_PER_ELECTRON_EV - w_plat, 0.0))
    a_si = _norm(lambda x: _lorentz(x, SIGMA_PEAK_EV, SIGMA_PEAK_G_EV),
                 N_E_SIGMA * W_PER_ELECTRON_EV)
    a_co = _norm(lambda x: _lorentz(x, CORE_PEAK_EV, CORE_PEAK_G_EV),
                 N_E_CORE * W_PER_ELECTRON_EV)
    return (plateau(w)
            + a_pi * _lorentz(w, PI_PEAK_EV, PI_PEAK_G_EV)
            + a_si * _lorentz(w, SIGMA_PEAK_EV, SIGMA_PEAK_G_EV)
            + a_co * _lorentz(w, CORE_PEAK_EV, CORE_PEAK_G_EV))


def f_sum_total_ev():
    """int (Re sigma/sigma0) dw over the model, in eV (want 6 x 18.279)."""
    return float(np.trapezoid(sigma_over_sigma0(_W_GRID), _W_GRID))


# --- areal susceptibility chi_A(i xi) = (eps_slab - 1) t_g ----------------
_CHI_CACHE = {}


def _chi_grid():
    """Cached KK transform of Model B on a log xi grid + cubic interpolant."""
    if "B" not in _CHI_CACHE:
        f = sigma_over_sigma0(_W_GRID)
        wr = rad(_W_GRID)
        xg = np.geomspace(1e11, 1e21, 900)
        # blocked over xi rows: the full (900, 300k) integrand is ~2.2 GB and
        # OOMs this 3.7 GB box; 32-row blocks are ~77 MB and bit-identical.
        chi = np.empty_like(xg)
        for i in range(0, xg.size, 32):
            blk = xg[i:i + 32, None]
            integ = SIGMA0 * f[None, :] / (wr[None, :] ** 2 + blk ** 2)
            chi[i:i + 32] = np.trapezoid(integ, wr, axis=1)
        chi *= 2.0 / (np.pi * EPS0)
        _CHI_CACHE["B"] = (xg, chi)
    return _CHI_CACHE["B"]


def chi_A_B(xi):
    """Model B areal susceptibility [m]; log-log interpolation of the KK grid."""
    xg, chi = _chi_grid()
    x = np.clip(np.asarray(xi, float), xg[0], xg[-1])
    return np.exp(np.interp(np.log(x), np.log(xg), np.log(chi)))


def chi_A_A(xi):
    """Model A (constant sigma0, extrapolated): sigma0/(eps0 xi)."""
    return SIGMA0 / (EPS0 * np.asarray(xi, float))


def chi_A_ceiling(xi):
    """Rigorous f-sum ceiling: all spectral weight moved to omega -> 0."""
    w_tot = f_sum_total_ev() / HBAR_EVS * SIGMA0        # int Re sigma dw
    return 2.0 * w_tot / (np.pi * EPS0 * np.asarray(xi, float) ** 2)


def _mk_eps(chi_fn, thick_m):
    """Slab permittivity of a layer of thickness `thick_m` carrying chi_A."""
    def eps(xi):
        return 1.0 + np.asarray(chi_fn(xi), float) / thick_m
    return eps


EPS_GR_B = _mk_eps(chi_A_B, T_G)
EPS_GR_A = _mk_eps(chi_A_A, T_G)
EPS_GR_CEIL = _mk_eps(chi_A_ceiling, T_G)


# =========================================================================
# stack machinery: graphene-coated Ir films in the N8 periodic geometry
# =========================================================================
def e_add_coated(s_nm, t_nm, chi_fn, tg_nm=T_G_NM, h_nm=0.0, m=24, n=64):
    """Per-period E/A of [ (gr | h | Ir(t) | h | gr) | vac(s) ]_infinite.

    tg_nm is the graphene layer's geometric thickness (0.335 nm slab map, or
    -> 0 for the zero-thickness sheet limit); h_nm is a vacuum standoff
    between the sheet and the Ir (0 for the slab map, 0.338 for the measured
    graphene/Ir(111) physisorption height).  Same two-sided TMM and the same
    'bring one more plate in from infinity' convention as
    t1_floor_volumetric.e_add."""
    eps_g = _mk_eps(chi_fn, tg_nm * NM)

    def film():
        lay = [(eps_g, tg_nm * NM)]
        if h_nm > 0:
            lay.append((VAC, h_nm * NM))
        lay.append((eps_ir, t_nm * NM))
        if h_nm > 0:
            lay.append((VAC, h_nm * NM))
        lay.append((eps_g, tg_nm * NM))
        return lay

    lower = []
    for _ in range(m):
        lower += film() + [(VAC, s_nm * NM)]
    return lifshitz_twosided_gap(s_nm * NM, VAC, film(), VAC,
                                 lower, eps_ir, n_xi=n, n_k=n)


def period_coated(s_nm, t_nm, tg_nm=T_G_NM, h_nm=0.0):
    return s_nm + t_nm + 2 * tg_nm + 2 * h_nm


# --- non-retarded r_TM for a coated half-space ----------------------------
def r_tm_coated(xi, k, chi_fn=None, tg_nm=T_G_NM, h_nm=0.0, eps_sub=eps_ir):
    """Exact (retarded) TM reflection of vacuum | [gr | h] | Ir half-space."""
    xi = float(xi)
    k0 = xi / C_LIGHT
    layers = []
    if chi_fn is not None:
        layers.append((_mk_eps(chi_fn, tg_nm * NM), tg_nm * NM))
        if h_nm > 0:
            layers.append((VAC, h_nm * NM))
    eps_seq = [1.0] + [float(fn(xi)) for fn, _ in layers] + [float(eps_sub(xi))]
    kap = np.sqrt(k ** 2 + 0.0)
    kap_seq = [np.sqrt(k ** 2 + (e - 1.0) * k0 ** 2) for e in eps_seq]
    n = len(layers)
    r, _ = _fresnel(eps_seq[n], eps_seq[n + 1], kap_seq[n], kap_seq[n + 1])
    for i in range(n - 1, -1, -1):
        ri, _ = _fresnel(eps_seq[i], eps_seq[i + 1], kap_seq[i], kap_seq[i + 1])
        ex = np.exp(-2.0 * kap_seq[i + 1] * layers[i][1])
        r = (ri + r * ex) / (1.0 + ri * r * ex)
    del kap
    return float(r)


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol, note=""):
        nonlocal ok
        dev = abs(a - b) / abs(b) if b != 0 else abs(a)
        good = dev < rtol
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.7e} vs "
                  f"{b:.7e} (dev {dev:.2e}, tol {rtol:g}) {note}")
        return good

    if verbose:
        print("P0: record reproduction -- u_of(0.7, 0.5203, worst tun, SRM)")
    u, _, _ = u_of(S_REC_NM, T_REC_NM, tun="worst", srm=True)
    gate("N8/Q-37 record", u, U_REC, 1e-6)
    if verbose:
        print(f"       = {np.log10(700 / (u / C_LIGHT ** 2)):.3f} orders "
              f"(record {ORDERS_REC})")

    if verbose:
        print("P1: universal conductivity sigma0 = e^2/(4 hbar) = pi e^2/(2h)")
    gate("sigma0", SIGMA0, np.pi * E_CH ** 2 / (2 * 2 * np.pi * HBAR), 1e-12)
    gate("1/sigma0 [kOhm]", 1.0 / SIGMA0 / 1e3, 16.44, 2e-3)

    if verbose:
        print("P2: Model B f-sum -- total weight == 6 electrons/atom")
    gate("f-sum", f_sum_total_ev(), 6 * W_PER_ELECTRON_EV, 5e-3,
         f"({W_PER_ELECTRON_EV:.3f} eV per e/atom)")

    if verbose:
        print("P3: Model B pi->pi* peak height vs measured 4-5 sigma0")
        pk = float(sigma_over_sigma0(np.array([PI_PEAK_EV]))[0])
        lo = float(sigma_over_sigma0(np.array([1.5]))[0])
        good = 3.5 <= pk <= 5.5 and abs(lo - 1.0) < 0.9
        ok = ok and good
        print(f"  [{'ok' if good else 'FAIL'}] sigma(4.6 eV)/sigma0 = {pk:.2f} "
              f"in [3.5, 5.5]; sigma(1.5 eV)/sigma0 = {lo:.2f} (universal ~1)")

    if verbose:
        print("P4: Model B respects the rigorous f-sum ceiling at every xi;")
        print("    Model A VIOLATES it above the sum-rule exhaustion energy")
    xg = np.geomspace(rad(0.1), rad(1000.0), 400)
    b, cc, a = chi_A_B(xg), chi_A_ceiling(xg), chi_A_A(xg)
    good = bool(np.all(b <= cc * (1 + 1e-9)))
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] max chi_B/chi_ceiling = "
              f"{float(np.max(b / cc)):.4f} <= 1")
    viol = evf(xg[a > cc])
    good = viol.size > 0 and 50.0 < viol.min() < 200.0
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] Model A exceeds the ceiling "
              f"above xi = {viol.min():.1f} eV (expect ~60-140 eV)")

    if verbose:
        print("P5: high-xi asymptote -- chi_A -> n_2D e^2/(eps0 m xi^2)")
    x = rad(3000.0)
    want = N_ATOM_2D * 6.0 * E_CH ** 2 / (EPS0 * M_E * x ** 2)
    gate("chi_A(3 keV)", float(chi_A_B(x)), want, 5e-2)

    if verbose:
        print("P6: coated-stack TMM with a TRANSPARENT overlayer (chi_A = 0)")
        print("    reduces to the bare N8 stack: at finite t_g the geometry")
        print("    IS the bare stack at gap s + 2 t_g (different xi/k grid,")
        print("    so quadrature-level tolerance); as t_g -> 0 it is the")
        print("    bare stack at gap s on the same grid.")
    z = lambda xi: np.zeros_like(np.asarray(xi, float))      # noqa: E731
    a1 = e_add_coated(S_REC_NM, T_REC_NM, z, T_G_NM, 0.0, 8, 40)
    b1 = e_add(S_REC_NM + 2 * T_G_NM, T_REC_NM, None, VAC, 8, 40)
    gate("transparent slab == bare @ s+2t_g", a1, b1, 1e-4)
    a2 = e_add_coated(S_REC_NM, T_REC_NM, z, 1e-6, 0.0, 8, 40)
    b2 = e_add(S_REC_NM, T_REC_NM, None, VAC, 8, 40)
    gate("transparent t_g->0 == bare @ s", a2, b2, 1e-4)

    if verbose:
        print("P7: zero-thickness-sheet limit converges as t_g -> 0")
    vals = [e_add_coated(S_REC_NM, T_REC_NM, chi_A_B, d, 0.0, 8, 40)
            for d in (0.02, 0.01, 0.005)]
    gate("sheet limit 0.01 vs 0.005 nm", vals[1], vals[2], 5e-3)

    if verbose:
        print("P8: F3 direction gate -- every PHYSICALLY-PLACED graphene arm")
        print("    must give u <= the bare record (overlayer costs volume)")
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, 8, 40)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    for lab, tg, h in (("slab 0.335 nm", T_G_NM, 0.0),
                       ("sheet @ 0.338 nm standoff", 0.01, H_PHYSISORB_NM)):
        e = e_add_coated(S_REC_NM, T_REC_NM, chi_A_B, tg, h, 8, 40)
        uu = abs(e) / (period_coated(S_REC_NM, T_REC_NM, tg, h) * NM)
        good = uu <= u0
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {lab}: u/u_bare = "
                  f"{uu / u0:.4f} <= 1")

    if verbose:
        print("P9: non-retarded sheet identity -- a 2D sheet on eps_s acts as")
        print("    eps_s -> eps_s + k chi_A  (derived in report Sec.4)")
    xi, k = rad(BAND_MEDIAN_EV), 1.0 / (S_REC_NM * NM)
    chi = float(chi_A_B(xi))
    es = float(eps_ir(xi))
    want = (k * chi + es - 1) / (k * chi + es + 1)
    got = r_tm_coated(xi, k, chi_A_B, 1e-4, 0.0)
    gate("sheet r_TM identity", got, want, 3e-3)

    return ok


# =========================================================================
# reports
# =========================================================================
EPS_ROWS_EV = [1.0, 2.0, 4.6, 7.6, 10.0, 15.0, 20.0, 25.0, 31.2, 50.0,
               100.0, 141.0, 200.0]


def eps_table(json_out=None):
    print("\n=== eps(i xi): graphene (slab map, t_g = 0.335 nm) vs Ir ===")
    print("eps-1 is the VOLUMETRIC susceptibility; chi_A/t is the same number")
    print("read as areal susceptibility per nm of occupied thickness -- the")
    print("quantity a surface OVERLAYER has to win on.")
    hdr = (f"{'xi[eV]':>8} {'eps_Ir-1':>10} {'grB-1':>9} {'grA-1':>9} "
           f"{'ceil-1':>9} {'Ir/grB':>7} {'Ir/ceil':>8} {'chiA_B[nm]':>11}")
    print(hdr)
    rows = []
    for e in EPS_ROWS_EV:
        x = rad(e)
        ir = float(eps_ir(x)) - 1.0
        cb, ca, cc = (float(chi_A_B(x)), float(chi_A_A(x)),
                      float(chi_A_ceiling(x)))
        b, a, c = cb / T_G, ca / T_G, cc / T_G
        rows.append(dict(xi_eV=e, eps_ir_m1=ir, gr_B_m1=b, gr_A_m1=a,
                         ceiling_m1=c, ratio_ir_over_B=ir / b,
                         ratio_ir_over_ceiling=ir / c, chi_A_B_nm=cb / NM))
        print(f"{e:8.1f} {ir:10.4f} {b:9.4f} {a:9.4f} {c:9.4f} "
              f"{ir / b:7.2f} {ir / c:8.2f} {cb / NM:11.4f}")
    inband = [r for r in rows if BAND_EV[0] <= r["xi_eV"] <= BAND_EV[1]]
    worst = min(inband, key=lambda r: r["ratio_ir_over_B"])
    print(f"\n  in the floor source band {BAND_EV[0]}-{BAND_EV[1]} eV "
          f"(m03-forensics: median {BAND_MEDIAN_EV} eV, 90 % below "
          f"{BAND_P90_EV} eV):")
    print(f"    Ir beats graphene at EVERY xi; narrowest margin x"
          f"{worst['ratio_ir_over_B']:.2f} at {worst['xi_eV']:g} eV")
    vc = [r for r in rows if r["xi_eV"] == XI_VC_EV][0]
    print(f"\n  VC reopening falsifier point xi = {XI_VC_EV:g} eV "
          f"(0.77 % of floor energy):")
    print(f"    Ir {vc['eps_ir_m1']:.4f} vs graphene(B) {vc['gr_B_m1']:.4f} "
          f"= x{vc['ratio_ir_over_B']:.2f} in Ir's favour;")
    print(f"    even the rigorous f-sum CEILING {vc['ceiling_m1']:.4f} is "
          f"x{vc['ratio_ir_over_ceiling']:.2f} below Ir.")
    print(f"    (Model A -- constant sigma0 extrapolated -- gives "
          f"{vc['gr_A_m1']:.4f}, i.e. x{vc['gr_A_m1'] / vc['eps_ir_m1']:.2f} "
          f"Ir, but it exceeds its own f-sum ceiling by "
          f"x{vc['gr_A_m1'] / vc['ceiling_m1']:.2f} there and is unphysical.)")
    out = dict(rows=rows, band_eV=BAND_EV, worst_in_band=worst, vc_point=vc,
               f_sum_total_eV=f_sum_total_ev(),
               f_sum_per_electron_eV=W_PER_ELECTRON_EV,
               n_atom_2D=N_ATOM_2D, sigma0_S=SIGMA0)
    if json_out is not None:
        json_out["eps"] = out
    return out


RTM_XI_EV = [2.0, 4.6, 7.6, 15.0, 31.2, 141.0]


def rtm_table(json_out=None):
    print("\n=== TM reflection coefficient: Ir/vacuum vs Ir/graphene/vacuum ===")
    print("k fixed at the Lifshitz-dominant transverse wavevector 1/s for")
    print("s = 0.7 nm (k = 1.429e9 1/m); half-space Ir (upper bound on the")
    print("substrate's own response -- the record's film is thinner).")
    k = 1.0 / (S_REC_NM * NM)
    print(f"{'xi[eV]':>8} {'r_bare':>9} {'r_slab':>9} {'r_sheet0':>9} "
          f"{'r_phys':>9} {'d_slab':>9} {'d_sheet0':>9} {'d_phys':>9} "
          f"{'k*chiA':>8}")
    rows = []
    for e in RTM_XI_EV:
        x = rad(e)
        r0 = r_tm_coated(x, k, None)
        rs = r_tm_coated(x, k, chi_A_B, T_G_NM, 0.0)
        rz = r_tm_coated(x, k, chi_A_B, 1e-4, 0.0)
        rp = r_tm_coated(x, k, chi_A_B, 1e-4, H_PHYSISORB_NM)
        kc = k * float(chi_A_B(x))
        rows.append(dict(xi_eV=e, r_bare=r0, r_slab=rs, r_sheet0=rz,
                         r_physisorbed=rp, d_slab=rs / r0 - 1,
                         d_sheet0=rz / r0 - 1, d_phys=rp / r0 - 1, k_chi_A=kc))
        print(f"{e:8.1f} {r0:9.5f} {rs:9.5f} {rz:9.5f} {rp:9.5f} "
              f"{rs / r0 - 1:+8.2%} {rz / r0 - 1:+8.2%} {rp / r0 - 1:+8.2%} "
              f"{kc:8.3f}")
    print("  d_* are relative shifts in r_TM.  r_phys keeps the Ir surface")
    print("  where it is and adds the sheet 0.338 nm INTO the gap: the")
    print("  reflection plane of the pair moves out, which is why its")
    print("  same-gap r_TM gain does not survive the period accounting.")
    if json_out is not None:
        json_out["rtm"] = rows
    return rows


def floor_arms(m=24, n=64, json_out=None):
    print("\n=== delta-u on the record path (s = 0.7 nm, t* = 0.5203 nm) ===")
    u_rec, _, _ = u_of(S_REC_NM, T_REC_NM, tun="worst", srm=True, m=m, n=n)
    print(f"  PIN: u_record = {u_rec:.7e} J/m^3 "
          f"(committed {U_REC:.7e}, dev {abs(u_rec / U_REC - 1):.2e})")
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, m, n)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    print(f"  local (uncorrected) baseline for the transfer ratios: "
          f"E_add = {e0:.6e} J/m^2, u = {u0:.6e} J/m^3")
    arms = [
        ("P1 slab 0.335 nm on each face, gap held at 0.7 nm",
         chi_A_B, T_G_NM, 0.0, "physical"),
        ("P1a same, Model A (generous eps)",
         chi_A_A, T_G_NM, 0.0, "physical"),
        ("P1b same, f-sum-ceiling eps (impossible-generous)",
         chi_A_ceiling, T_G_NM, 0.0, "ceiling"),
        ("P2 zero-thickness sheet at 0.338 nm physisorption height",
         chi_A_B, 0.005, H_PHYSISORB_NM, "physical"),
        ("C1 zero-thickness, zero-standoff sheet ON the Ir surface",
         chi_A_B, 0.005, 0.0, "ceiling"),
        ("C1b same with the f-sum-ceiling eps",
         chi_A_ceiling, 0.005, 0.0, "ceiling"),
    ]
    rows = []
    print(f"\n{'arm':<58} {'period':>7} {'E/E0':>7} {'u/u0':>7} "
          f"{'d orders':>9} {'class':>9}")
    for lab, chi, tg, h, cls in arms:
        e = e_add_coated(S_REC_NM, T_REC_NM, chi, tg, h, m, n)
        per = period_coated(S_REC_NM, T_REC_NM, tg, h)
        u = abs(e) / (per * NM)
        d = float(np.log10(u / u0))
        rows.append(dict(arm=lab, period_nm=per, E_add=e, E_ratio=e / e0,
                         u=u, u_ratio=u / u0, d_orders=d, klass=cls,
                         u_on_record_path=u_rec * (u / u0),
                         orders_on_record_path=ORDERS_REC - d))
        print(f"{lab:<58} {per:7.4f} {e / e0:7.4f} {u / u0:7.4f} "
              f"{d:+9.4f} {cls:>9}")
    print("\n  d orders < 0 means the floor gets SHALLOWER (worse).")
    print("  Transferred to the record path (12.636 orders below 700 kg/m^3):")
    for r in rows:
        print(f"    {r['arm'][:52]:<52} -> {r['orders_on_record_path']:.3f} "
              f"orders  [{r['klass']}]")

    # marginal test: what does the record's own t* say about ANY overlayer?
    print("\n  MARGINAL TEST (why any weaker-per-nm overlayer must lose):")
    print("  t* is defined by du/dt = 0, i.e. one more nm of Ir exactly pays")
    print("  for the nm of period it costs.  Adding a layer with LESS")
    print("  susceptibility per nm than Ir therefore fails the same test.")
    tsc = []
    for t in (0.35, 0.45, T_REC_NM, 0.60, 0.764, 1.00):
        e = e_add(S_REC_NM, t, None, VAC, m, n)
        uu = abs(e) / ((S_REC_NM + t) * NM)
        tsc.append(dict(t_nm=t, u=uu, ratio=uu / u0))
        print(f"    t_Ir = {t:6.3f} nm  u = {uu:.5e}  ({uu / u0:6.4f} x)")
    x = rad(BAND_MEDIAN_EV)
    chi_gr = float(chi_A_B(x))
    t_equiv = chi_gr / (float(eps_ir(x)) - 1.0)
    print(f"    at the band median {BAND_MEDIAN_EV} eV a graphene monolayer "
          f"carries chi_A = {chi_gr / NM:.3f} nm,")
    print(f"    which {t_equiv / NM:.3f} nm of Ir supplies -- graphene needs "
          f"{T_G_NM / (t_equiv / NM):.2f}x the thickness for the same chi_A.")

    # re-optimised Ir core under a graphene coating
    print("\n  Re-optimised Ir core thickness UNDER a 0.335 nm graphene coat:")
    best = None
    scan = []
    for t in (0.0, 0.1, 0.2, 0.3, 0.4, T_REC_NM, 0.7, 1.0, 1.5):
        e = e_add_coated(S_REC_NM, t, chi_A_B, T_G_NM, 0.0, m, n)
        per = period_coated(S_REC_NM, t, T_G_NM, 0.0)
        uu = abs(e) / (per * NM)
        scan.append(dict(t_nm=t, u=uu, ratio=uu / u0))
        if best is None or uu > best[1]:
            best = (t, uu)
        print(f"    t_Ir = {t:6.3f} nm  period = {per:6.4f}  u = {uu:.5e}  "
              f"({uu / u0:6.4f} x)")
    print(f"    best coated cell: t_Ir = {best[0]:.3f} nm, u = {best[1]:.5e} "
          f"= {best[1] / u0:.4f} x the bare record "
          f"({np.log10(best[1] / u0):+.4f} orders)")

    out = dict(u_record=u_rec, u_record_committed=U_REC,
               u_local_baseline=u0, arms=rows, t_scan_bare=tsc,
               t_scan_coated=scan,
               best_coated=dict(t_nm=best[0], u=best[1], ratio=best[1] / u0),
               chi_equiv_ir_nm=t_equiv / NM, m=m, n=n)
    if json_out is not None:
        json_out["floor"] = out
    return out


def buildable_arm(m=24, n=64, json_out=None):
    print("\n=== buildable cell (s = t = 5 nm, min-feature rule) ===")
    e0 = e_add(S_BUILD_NM, T_BUILD_NM, None, VAC, m, n)
    u0 = abs(e0) / ((S_BUILD_NM + T_BUILD_NM) * NM)
    print(f"  bare: E_add = {e0:.6e} J/m^2, u = {u0:.6e} J/m^3, "
          f"{np.log10(700 / (u0 / C_LIGHT ** 2)):.3f} orders (local path)")
    rows = []
    for lab, chi, tg, h in (("graphene slab 0.335 nm", chi_A_B, T_G_NM, 0.0),
                            ("sheet @ 0.338 nm standoff", chi_A_B, 0.005,
                             H_PHYSISORB_NM),
                            ("zero-volume sheet (ceiling)", chi_A_B, 0.005,
                             0.0)):
        e = e_add_coated(S_BUILD_NM, T_BUILD_NM, chi, tg, h, m, n)
        per = period_coated(S_BUILD_NM, T_BUILD_NM, tg, h)
        u = abs(e) / (per * NM)
        rows.append(dict(arm=lab, u=u, ratio=u / u0,
                         d_orders=float(np.log10(u / u0))))
        print(f"  {lab:<32} u/u0 = {u / u0:7.4f}  "
              f"({np.log10(u / u0):+.4f} orders)")
    print("  At 5 nm the transverse wavevector is 7x smaller, so k*chi_A "
          "drops\n  by the same factor and the overlayer is even more "
          "strongly dominated.")
    if json_out is not None:
        json_out["buildable"] = dict(u_bare=u0, arms=rows)
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--eps", action="store_true")
    ap.add_argument("--rtm", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--buildable", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--m", type=int, default=24)
    ap.add_argument("--n", type=int, default=64)
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if not any((a.check, a.eps, a.rtm, a.floor, a.buildable, a.all)):
        a.all = True

    payload = {"spec": "TASK_QUEUE Q-51 -- graphene monolayer on the Ir floor "
                       "plates: eps(i xi), r_TM coupling, delta-u, feasibility",
               "work_date": "2026-08-28",
               "model": {"t_g_nm": T_G_NM, "h_physisorb_nm": H_PHYSISORB_NM,
                         "sigma0_S": SIGMA0, "n_atom_2D_m2": N_ATOM_2D,
                         "f_sum_per_electron_eV": W_PER_ELECTRON_EV,
                         "record": {"s_nm": S_REC_NM, "t_nm": T_REC_NM,
                                    "u_J_m3": U_REC, "orders": ORDERS_REC}}}
    if a.check or a.all:
        print("=== Q-51 pin battery ===")
        ok = check()
        payload["check_pass"] = bool(ok)
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if a.check and not a.all:
            return 0
    if a.eps or a.all:
        eps_table(payload)
    if a.rtm or a.all:
        rtm_table(payload)
    if a.floor or a.all:
        floor_arms(a.m, a.n, payload)
    if a.buildable or a.all:
        buildable_arm(a.m, a.n, payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
