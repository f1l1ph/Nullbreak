#!/usr/bin/env python3
"""Q-39 — Feibelman d-parameter reflection-plane palette: Au, Si, SiO2 (+ Ir).

CPU-only. No Docker, no SCUFF-EM. Built ENTIRELY on the validated P2 machinery
(`scripts/t1_feibelman_ir.py`, 11 pins) — every energy here goes through the
same `E_flat_dpar` / `E_flat_rigid` / `equiv_rigid_shift` code paths that were
pinned against `lifshitz_ref` and against the committed P2 artifact. This
script only widens the MATERIAL axis.

WHY THIS EXISTS
---------------
The repo's rigid +-0.1 nm reflection-plane proxy was re-derived for Ir by P2
(2026-08-25-feibelman-ir.md): with the actual d-parameter boundary condition
the same +-1 Angstrom of surface uncertainty is worth an equivalent rigid
shift of only ~0.03 nm (dispersive) / <=0.083 nm (strict, no dispersion),
because (i) a charge-neutral surface has d_par = 0 so TE stops responding and
TM is weighted by eps k^2/[k^2(eps+1) + eps(xi/c)^2] < 1, and (ii) d_perp(i
xi) must decay above the plasma scale by Kramers-Kronig. Q-39 drops the
assumption that this Ir-only result transfers to the fab palette {Au, Si,
SiO2}: Au has different Wigner-Seitz radius and interband background, Si is a
semiconductor, SiO2 is a wide-gap insulator.

THE CLOSED-FORM LOCAL PLANE SHIFT (P2, restated -- MATERIAL-INDEPENDENT)
------------------------------------------------------------------------
Expanding the retarded d-parameter Fresnel coefficients (Goncalves et al.,
Nat. Commun. 11, 366 (2020), Eq. (1)) to first order in d, each reflection
coefficient changes by a pure plane displacement r/r0 = exp(2 kappa_d delta):

    delta_TM(xi,k) = [ eps k^2 d_perp + kappa_m^2 d_par ]
                     / [ k^2 (eps + 1) + eps (xi/c)^2 ]
    delta_TE(xi,k) = d_par                     (exactly, at every xi and k)

The derivation never uses a Drude form -- eps(i xi) enters only as the local
bulk response, so the SAME closed form holds for a semiconductor or an
insulator. What changes per material is the WEIGHT: nonretarded limit
delta_TM/d_perp -> eps/(eps+1), i.e. ~0.82 for Ir/Au, ~0.9 falling fast for
Si, and only 0.5-0.79 for SiO2 (eps(0) = 3.8). Two mathematical consequences
this script pins for ALL palette materials:

  * 0 < delta_TM/d_perp < 1 pointwise (pin Q2)  =>  for |d_perp| <= 0.1 nm
    and d_par = 0 the equivalent rigid shift is STRICTLY below 0.1 nm at any
    gap, for ANY local eps -- the rigid +-0.1 nm proxy is a rigorous upper
    bound on the d-parameter band, material-independently (pin Q7).
  * d_perp = d_par = delta reproduces the rigid shift exactly (pin Q1), so
    the proxy and the formalism share one convention: repo shift = -d_perp.

DISPERSION MODELS  [est]
------------------------
No d-parameters are published for Si or SiO2 (and for Au only class-level
numbers, see the report). Amplitudes are therefore swept as free parameters;
dispersion shapes, used only to show how much they FURTHER narrow the band:
  * LRA (Mortensen 2021 Eq. 13, KK-normalised, as P2):
        d_perp(i xi) = z0 * [1 - Xi arctan(1/Xi)],  Xi = xi/w_d
  * HDM (hydrodynamic, the "hydrodynamic Si" of the Q-39 brief): the
    hydrodynamic-model d_perp = -beta/sqrt(wp^2 - w(w+ig)) continued to
    imaginary frequency,
        d_perp(i xi) = z0 / sqrt(1 + Xi^2),   z0 = -beta/wp  (always < 0)
    with beta = sqrt(3/5) v_F from the VALENCE electron gas.
Dispersion scales are the free-electron plasma frequencies computed from the
valence electron densities [calc]; for Si (16.6 eV) and SiO2 (22.1 eV) these
land on the measured EELS valence-plasmon energies, which is the physical
scale at which the surface response must die. The frequency-INDEPENDENT
(const-d) rows are strict upper bounds on the effect and carry NO dispersion
assumption -- the falsifier verdict rests on those alone.

FIREWALL. Static T = 0 equilibrium Casimir energy throughout. No sampling
time, no Ford-Roman quantity. Classical Fresnel algebra only (per the Q-39
dispatch note). Any |E|-increasing branch is a systematic band edge, never a
lever.

PER-XI EXTENSION (2026-08-29, P2-Ir axis)
-----------------------------------------
The palette pathway above sweeps the AMPLITUDE of a frequency-independent (or
one-parameter-shape) d_perp and asks how big the equivalent rigid shift can
get.  It never asks what d_perp(i xi) actually IS, frequency by frequency, for
the material that carries the floor.  `--perxi` adds that axis for IRIDIUM on
the floor's own source band xi = 1..35 eV, using models that consume the
repo's audit-grade tabulated eps_Ir(i xi) instead of a free amplitude:

  M1 lra_jellium  d_perp(i xi) = z0 [1 - Xi arctan(1/Xi)]      (repo baseline
     shape, Mortensen 2021 Eq. (12a) at i xi with the KK normalisation a = z0)
  M2 lra_epsb     Mortensen 2021 Eq. (16a) -- the SAME LRA model with the
     interband background eps_+ = eps_b,Ir(i xi) restored -- continued to
     i xi in closed form here.  Reduces to M1 BIT-EXACTLY at eps_b = 1,
     gamma = 0 (pin R1), so this is an extension of the existing convention,
     not a fork.
  M3 hdm_native   d_perp(i xi) = -beta/sqrt(wp^2 + xi(xi+gamma)), beta =
     sqrt(3/5) v_F(Ir).  Same closed form the palette pathway already uses for
     Si, evaluated at Ir's own free-electron scales -- parameter-free.
  M4 srm_tabeps   d_perp(i xi) EXTRACTED from the repo's own nonlocal
     (specular-reflection + hydrodynamic) r_TM by inverting the P2 local-shift
     relation in the nonretarded window,
         d_perp(i xi) = [ln|r_SRM/r_local| / (2k)] (eps+1)/eps ,
     with eps = eps_Ir(i xi) tabulated and eps_b,Ir(i xi) inside the SRM.
     This is the only route here that is driven end-to-end by measured-data
     eps; it is a LOWER bound on |d_perp| because SRM has no surface density
     profile at all (P2 section 3.3).
  M5 pz_lowfreq   Persson-Apell/Persson-Zaremba universal low-frequency form
     d_perp(w) = zeta + i (w/wp) xi_c  continued to w = i xi:
         d_perp(i xi) = zeta - xi_c (xi/wp) ,
     with the jellium r_s = 3 values zeta = 0.8 A, xi_c = 0.3 A quoted for
     hbar wp = 9.07 eV -- Ir's fitted wp is 8.97 eV, i.e. r_s = 3.02.  Valid
     only for xi << wp; carried as an UNSCREENED reference, not a prediction.
  X1 lorentz_ag/na  Zhang & Ding, PRL 134, 146901 (2025), SI Table S1: the
     published KK-consistent modified-Lorentz fits to d_perp(w) for Ag(100),
     Ag(111) (ALP-RPA data of Optica 8, 710) and Na (SCHDM), continued to
     i xi in closed form.  NOT iridium -- these are the only published
     d_perp(i xi) curves for real metals that exist, and they set the
     amplitude class the palette bracket is being compared against.

FIREWALL. Static T = 0 equilibrium Casimir energy throughout. No sampling
time, no Ford-Roman quantity. Classical Fresnel algebra only (per the Q-39
dispatch note). Any |E|-increasing branch is a systematic band edge, never a
lever.

Usage
-----
    python scripts/t1_q39_dparam_palette.py --check      # pins, ~30 s
    python scripts/t1_q39_dparam_palette.py --all --json # tables + artifact
    python scripts/t1_q39_dparam_palette.py --perxi --json  # Ir d(i xi) band
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import optimize

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import (  # noqa: E402
    C, HBAR, IR_WP, EPS, lifshitz_E_per_A, pec, eps_ir, srm_r_coeffs,
)
from t1_feibelman_ir import (  # noqa: E402
    E_flat_dpar, E_flat_rigid, const, zero, dperp_lra, equiv_rigid_shift,
    local_shift, GAPS_NM,
)
from t1_floor_volumetric import (  # noqa: E402
    IR_G, BETA_IR, V_F_IR, N_FREE_IR, eps_ir_bound, E_srm_ir, srm_shift_nm,
)

NM = 1e-9
E_CH = 1.602176634e-19                 # C (SI exact)
M_E = 9.1093837015e-31                 # kg
EPS0 = 8.8541878128e-12                # F/m
EV = E_CH / 1.0546e-34                 # rad/s per eV (repo hbar convention)

# ---- valence-electron plasma scales [calc] --------------------------------
# Au: the Drude wp of the repo's own eps_au (lifshitz_ref) -- 9.0 eV.
AU_WP = 1.37e16
# Si: diamond cubic a = 5.431 A, 8 atoms/cell, 4 valence e-/atom.
N_SI = 8 * 4 / (5.431e-10) ** 3                       # 2.00e29 m^-3
SI_WP = float(np.sqrt(N_SI * E_CH ** 2 / (EPS0 * M_E)))   # 2.52e16 = 16.6 eV
SI_VF = float(1.0546e-34 * (3 * np.pi ** 2 * N_SI) ** (1 / 3) / M_E)
SI_BETA = float(np.sqrt(3.0 / 5.0)) * SI_VF
SI_Z0_HDM_NM = -SI_BETA / SI_WP / NM                  # -0.064 nm [calc]
# SiO2: rho = 2.20 g/cm^3, M = 60.08 g/mol, 16 valence e-/formula unit.
N_SIO2 = 2.20e3 / 60.08e-3 * 6.02214076e23 * 16       # 3.53e29 m^-3
SIO2_WP = float(np.sqrt(N_SIO2 * E_CH ** 2 / (EPS0 * M_E)))  # 22.1 eV

MATERIALS = {
    # name: (eps_fn, dispersion scale w_d rad/s, native dispersion model)
    "Au":   (EPS["Au"],   AU_WP,   "lra"),
    "Ir":   (EPS["Ir"],   IR_WP,   "lra"),
    "Si":   (EPS["Si"],   SI_WP,   "hdm"),
    "SiO2": (EPS["SiO2"], SIO2_WP, "hdm"),
}

RIGID_NM = [-0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15]
DPERP_NM = [-0.3, -0.15, -0.1, -0.05, 0.05, 0.1, 0.15, 0.3]

P2_ARTIFACT = ROOT / "data" / "artifacts" / "t1_feibelman_ir.json"
OUT_DEFAULT = ROOT / "data" / "artifacts" / "q39" / "d_parameter_palette.json"
# the per-xi extension writes its OWN artifact; the committed palette artifact
# above is deliberately left byte-untouched (P2 sub-nm precedent)
PERXI_OUT = ROOT / "data" / "artifacts" / "q39" / "ir_dperp_per_xi.json"

FALSIFIER = ("<= +-0.1 nm equivalent rigid shift for |d_perp| <= 1 A on every "
             "palette material -> uniform, P2's rigid +-0.1 nm conservative; "
             "any material > +-0.15 nm -> material-specific bounds")


def dperp_hdm(z0_nm, wd):
    """Hydrodynamic-model d_perp continued to i*xi: z0 / sqrt(1 + Xi^2)."""
    def f(xi):
        Xi = np.asarray(xi, float) / wd
        return z0_nm * NM / np.sqrt(1.0 + Xi ** 2)
    return f


def dperp_model(kind, z0_nm, wd):
    return dperp_lra(z0_nm, wp=wd) if kind == "lra" else dperp_hdm(z0_nm, wd)


# =========================================================================
# PER-XI d_Ir(i xi) PATHWAY  (2026-08-29 extension; palette pathway above is
# untouched and still the falsifier of record)
# =========================================================================
XI_EV_BAND = list(range(1, 36))            # the floor's source band, 1..35 eV
A_BOHR = 5.29177210903e-11                 # m
IR_WP_EV = IR_WP / EV
# free-electron Wigner-Seitz radius of the Ir conduction gas implied by the
# FITTED Drude wp (same construction as t1_floor_volumetric's V_F_IR) -- used
# only to say which jellium row the Persson-Zaremba constants belong to.
IR_RS = float((3.0 / (4.0 * np.pi * N_FREE_IR)) ** (1 / 3) / A_BOHR)

# Persson & Apell, PRB 27, 6058 (1983) / Persson & Zaremba, PRB 30, 5669
# (1984); values as quoted for r_s = 3 (hbar wp = 9.07 eV) by Goncalves et
# al., Nat. Commun. 12, 3271 (2021), arXiv:2008.07613 (text above Eq. 3).
PZ_ZETA_A, PZ_XI_A, PZ_WP_EV = 0.8, 0.3, 9.07

# Zhang & Ding, PRL 134, 146901 (2025), arXiv:2403.11849, SI Table S1 and the
# paragraph below it.  d_perp(w) = sum_j (f_j - i g'_j w)/(w_j^2 - w(w+i g_j)),
# f_j and g'_j in nm eV^2, w_j and g_j in eV.  Continued to w = i xi this is
#     d_perp(i xi) = sum_j (f_j + g'_j xi) / (w_j^2 + xi (xi + g_j))   [nm]
# which is real -- these are the ONLY published d_perp(i xi) curves for real
# metals.  Ag from the ALP-RPA data of Optica 8, 710 (2021); Na from SCHDM.
DPERP_LORENTZ = {
    "Ag(100)": [(-0.02485, -0.0883, 4.148645, 2.594482),
                (-0.00606, 0.001514, 3.884249, 0.013458),
                (-0.30622, 0.008441, 3.821321, 0.089689)],
    "Ag(111)": [(-0.57189, -0.35423, 4.130138, 8.22803),
                (0.043227, -0.01596, 3.514258, 1.276212),
                (-0.22827, -0.01438, 3.867799, 0.137907)],
    "Na": [(1.13569, 0.0, 4.55, 0.177)],
}


def dperp_lra_epsb(z0_nm, wp=IR_WP, gamma=IR_G, eps_b_fn=eps_ir_bound):
    """Mortensen et al. 2021 Eq. (16a) (LRA with an interband background
    eps_+ = eps_b(i xi), vacuum eps_d = 1) continued to w = i xi.

    With Om = w/wp and Om~ = sqrt(Om(Om + i Gamma)), the continuation w -> i xi
    gives Om~ = i y with y = sqrt(xi(xi+gamma))/wp, so arctanh(Om~^-1 u) ->
    -i arctan(u/y) and every term of Eq. (16a) becomes real:

        d_perp(i xi)/a = C_perp * [ T1 + T2 + T3 ]
        C_perp = 1/[1 + (eps_b - 1) y^2]
        T1     = (1 + eps_b y^2)/(1 + y^2) * (z0/a)
        T2     = -(y/sqrt(eps_b)) [ arctan(1/(y sqrt(eps_b)))
                                    - arctan(tanh(z0/a)/(y sqrt(eps_b))) ]
        T3     = -(eps_m/(eps_m + 1 - eps_b)) y arctan(tanh(z0/a)/y)
        eps_m  = eps_b + wp^2/(xi(xi+gamma))

    The KK normalisation of the palette pathway (a = z0, which also forces
    d_par = C_par (z0 - a) = 0) is kept, so z0/a = 1 and the SHAPE is
    amplitude-independent: the signed amplitude z0 multiplies it.  At
    eps_b = 1 and gamma = 0 this collapses ALGEBRAICALLY to the repo's
    `dperp_lra` (pin R1, dev 0.0e+00) -- extension, not fork.
    """
    def f(xi):
        xi = np.asarray(xi, float)
        eb = np.asarray(eps_b_fn(xi), float)
        D = xi * (xi + gamma)
        y2 = D / wp ** 2
        y = np.sqrt(y2)
        em = eb + wp ** 2 / D
        t = np.tanh(1.0)
        se = np.sqrt(eb)
        cperp = 1.0 / (1.0 + (eb - 1.0) * y2)
        t1 = (1.0 + eb * y2) / (1.0 + y2)
        t2 = -(y / se) * (np.arctan(1.0 / (y * se)) - np.arctan(t / (y * se)))
        t3 = -(em / (em + 1.0 - eb)) * y * np.arctan(t / y)
        return z0_nm * NM * cperp * (t1 + t2 + t3)
    return f


def dperp_hdm_ir(beta=BETA_IR, wp=IR_WP, gamma=IR_G):
    """Hydrodynamic d_perp = -beta/sqrt(wp^2 - w(w+i gamma)) at w = i xi.
    Identical closed form to the palette pathway's `dperp_hdm` (Si), with Ir's
    own free-electron beta = sqrt(3/5) v_F.  No free amplitude."""
    def f(xi):
        xi = np.asarray(xi, float)
        return -beta / np.sqrt(wp ** 2 + xi * (xi + gamma))
    return f


def dperp_srm_ir(beta=BETA_IR, wp=IR_WP, gamma=IR_G, eps_b_fn=eps_ir_bound,
                 eps_fn=eps_ir, s_nm=0.7, ret_factor=3.0):
    """d_perp(i xi) extracted from the repo's own nonlocal (SRM +
    hydrodynamic) r_TM by inverting the P2 local-shift relation.

    P2: r/r0 = exp(2 kappa delta_TM), delta_TM -> d_perp eps/(eps+1) in the
    nonretarded limit.  So

        d_perp(i xi) = [ ln|r_SRM/r_local| / (2k) ] * (eps + 1)/eps

    evaluated in the window xi/c << k << q_s = wp/beta (= 1.27e10 1/m for Ir,
    i.e. 1/q_s = 0.079 nm).  k is pinned at the floor's dominant wavevector
    k* = 1/(2s), floored at ret_factor * xi/c so the nonretarded weight is the
    right one at every xi.  Both r's use the SAME tabulated eps_b, so the
    ratio isolates the nonlocal surface term.  beta = 0 gives exactly 0.
    """
    kstar = 1.0 / (2.0 * s_nm * NM)

    def f(xi):
        xi = np.asarray(xi, float)
        e = np.asarray(eps_fn(xi), float)
        k = np.maximum(kstar, ret_factor * xi / C)
        rn, _ = srm_r_coeffs(xi, k, wp=wp, g=gamma, beta=beta,
                             eps_b_fn=eps_b_fn)
        rl, _ = srm_r_coeffs(xi, k, wp=wp, g=gamma, beta=0.0,
                             eps_b_fn=eps_b_fn)
        return np.log(np.abs(rn / rl)) / (2.0 * k) * (e + 1.0) / e
    return f


def dperp_lorentz(terms):
    """Zhang & Ding SI Eq. (S5.1) continued to i xi (real by construction).
    `terms` = [(f_j, gp_j, w_j, g_j)] in (nm eV^2, nm eV^2, eV, eV)."""
    def f(xi):
        x = np.asarray(xi, float) / EV                      # rad/s -> eV
        out = np.zeros_like(x)
        for fj, gp, wj, gj in terms:
            out = out + (fj + gp * x) / (wj ** 2 + x * (x + gj))
        return out * NM
    return f


def dperp_pz(zeta_A=PZ_ZETA_A, xi_A=PZ_XI_A, wp_eV=PZ_WP_EV):
    """Persson-Apell/Persson-Zaremba universal low-frequency asymptote
    d_perp(w) ~ zeta + i (w/wp) xi_c, continued to w = i xi:
        d_perp(i xi) = zeta - xi_c (xi/wp).
    Valid only for xi << wp; the caller must carry that flag."""
    def f(xi):
        x = np.asarray(xi, float) / EV
        return (zeta_A - xi_A * x / wp_eV) * 0.1 * NM       # A -> m
    return f


def ir_dperp_models():
    """The per-xi d_Ir(i xi) model set (name -> (callable, provenance))."""
    return {
        "M1_lra_jellium_1A": (dperp_lra(-0.1, wp=IR_WP),
                              "repo baseline shape, z0 = -1 A [est amplitude]"),
        "M2_lra_epsb_1A": (dperp_lra_epsb(-0.1),
                           "Mortensen Eq.(16a) with eps_b,Ir(i xi) tabulated, "
                           "z0 = -1 A [est amplitude]"),
        "M3_hdm_native": (dperp_hdm_ir(),
                          "hydrodynamic, beta = sqrt(3/5) v_F(Ir) [calc], no "
                          "free amplitude"),
        "M4_srm_tabeps": (dperp_srm_ir(),
                          "extracted from SRM r_TM on tabulated eps_Ir(i xi) "
                          "[calc]; LOWER bound (no density profile)"),
        "M5_pz_unscreened": (dperp_pz(),
                             "Persson-Zaremba jellium r_s = 3 asymptote "
                             "[published calc]; valid xi << wp; UNSCREENED"),
    }


def effective_uniform_dperp(s_nm, eps_fn, E_target, lo=-0.45, hi=0.45):
    """The single frequency-INDEPENDENT d_perp reproducing |E| = E_target.
    This is the apples-to-apples comparator for the palette-uniform row."""
    g = lambda v: E_flat_dpar(s_nm, eps_fn, const(v), zero) - E_target  # noqa
    return optimize.brentq(g, lo, hi, xtol=1e-10)


def xi_band_weight(s_nm, eps_fn=eps_ir, lo_eV=1.0, hi_eV=35.0):
    """Fraction of |E_flat(s)| carried by xi in [lo, hi] eV -- how much of the
    floor's energy the 1-35 eV band actually covers."""
    from t1_feibelman_ir import _XI, _K, _KAP, LK, LX, _fresnel_parts
    from scipy import integrate as _int
    eps = eps_fn(_XI)
    _, _, _, r0tm, r0te = _fresnel_parts(_XI, _K, eps)
    lp = -2 * _KAP * (s_nm * NM)
    f = (np.log1p(-np.exp(2 * np.log(np.abs(r0tm)) + lp))
         + np.log1p(-np.exp(2 * np.log(np.abs(r0te)) + lp))) * _K * _K * _XI
    dEdlogxi = np.abs(_int.trapezoid(f, LK, axis=1))
    cum = np.concatenate([[0.0], _int.cumulative_trapezoid(dEdlogxi, LX)])
    tot = cum[-1]
    xis = _XI[:, 0] / EV
    lo = float(np.interp(lo_eV, xis, cum))
    hi = float(np.interp(hi_eV, xis, cum))
    med = float(np.interp(0.5 * tot, cum, xis))
    return {"band_eV": [lo_eV, hi_eV], "fraction_in_band": (hi - lo) / tot,
            "median_xi_eV": med,
            "fraction_below_band": lo / tot, "fraction_above_band":
            1.0 - hi / tot}


# ---------------------------------------------------------------- self-check
def check(verbose: bool = True) -> bool:
    ok, t0 = True, time.time()

    def rep(name, passed, msg):
        nonlocal ok
        ok = ok and bool(passed)
        if verbose:
            print(f"  {'PASS' if passed else 'FAIL'}  {name}: {msg}")

    # Q0 -- d = 0 reproduces lifshitz_ref for every palette material
    worst = 0.0
    for name, (fn, _, _) in MATERIALS.items():
        for s in GAPS_NM:
            a = E_flat_dpar(s, fn, zero, zero)
            b = abs(lifshitz_E_per_A(s * NM, fn))
            worst = max(worst, abs(a - b) / b)
    rep("Q0 d=0 == lifshitz_ref (4 materials x 4 gaps)", worst < 1e-14,
        f"worst rel dev {worst:.2e}")

    # Q1 -- rigid identity d_perp = d_par = delta == rigid(-delta), all mats
    worst = 0.0
    for name, (fn, _, _) in MATERIALS.items():
        for dd in (-0.1, 0.1):
            a = E_flat_dpar(0.7, fn, const(dd), const(dd))
            b = E_flat_rigid(0.7, -dd, fn)
            worst = max(worst, abs(a - b) / b)
    rep("Q1 d_perp=d_par=delta == rigid(-delta), all materials",
        worst < 1e-12, f"worst rel dev {worst:.2e}")

    # Q2 -- 0 < delta_TM/d_perp < 1 POINTWISE for every material (the
    #       material-independent upper-bound theorem the verdict rests on)
    wmin, wmax = 1.0, 0.0
    for name, (fn, _, _) in MATERIALS.items():
        for xi in (1e12, 1e14, 3e15, 1e16, 1e17, 1e18):
            for k in (1e5, 1e7, 5e8, 1e10, 1e11):
                e = float(fn(xi))
                w = float(local_shift(xi, k, e, 1.0, 0.0)[0])
                wmin, wmax = min(wmin, w), max(wmax, w)
    rep("Q2 pointwise 0 < delta_TM/d_perp < 1, all materials",
        0.0 < wmin and wmax < 1.0,
        f"range [{wmin:.3e}, 1 - {1.0 - wmax:.3e}]")

    # Q3 -- |E| monotone increasing in d_perp at the floor gap, all materials
    good = True
    for name, (fn, _, _) in MATERIALS.items():
        Es = [E_flat_dpar(0.7, fn, const(v), zero)
              for v in (-0.15, -0.1, 0.0, 0.1, 0.15)]
        good = good and all(Es[i] < Es[i + 1] for i in range(4))
    rep("Q3 |E| monotone in d_perp, all materials", good, "4/4" if good else "")

    # Q4 -- Ir cross-pin against the committed P2 artifact (same code path)
    if P2_ARTIFACT.exists():
        p2 = json.loads(P2_ARTIFACT.read_text())
        r = p2["flat"]["rows"]["0.7"]
        a = E_flat_dpar(0.7, EPS["Ir"], const(-0.1), zero)
        b = E_flat_dpar(0.7, EPS["Ir"], dperp_lra(-0.1), zero)
        d1 = abs(a - r["dpar_const"]["-0.1"]["E"]) / r["dpar_const"]["-0.1"]["E"]
        d2 = abs(b - r["dpar_lra"]["-0.1"]["E"]) / r["dpar_lra"]["-0.1"]["E"]
        rep("Q4 Ir cross-pin vs committed P2 artifact", max(d1, d2) < 1e-9,
            f"const {d1:.2e}, LRA {d2:.2e}")
    else:
        rep("Q4 Ir cross-pin vs committed P2 artifact", False,
            "artifact missing -- run t1_feibelman_ir.py --all --json first")

    # Q5 -- |E|/|E_PEC| in (0, 1) for every material and gap
    good, rng = True, [1.0, 0.0]
    for name, (fn, _, _) in MATERIALS.items():
        for s in GAPS_NM:
            r = E_flat_dpar(s, fn, zero, zero) / abs(pec(s * NM))
            rng = [min(rng[0], r), max(rng[1], r)]
            good = good and 0.0 < r < 1.0
    rep("Q5 |E|/|E_PEC| in (0,1) everywhere", good,
        f"range [{rng[0]:.4f}, {rng[1]:.4f}]")

    # Q6 -- dispersion-model limits: d(i0) = z0, d(i inf) -> 0 (both shapes)
    good = True
    for kind, wd in (("lra", AU_WP), ("hdm", SI_WP)):
        f = dperp_model(kind, -0.1, wd)
        good = good and abs(f(wd * 1e-6) / NM + 0.1) < 1e-4 \
            and abs(f(wd * 1e4) / NM) < 1e-4
    rep("Q6 dispersion models: d(i0)=z0, d(i inf)=0", good, "lra+hdm")

    # Q7 -- THE FALSIFIER'S MATHEMATICAL HALF: for |d_perp| = 0.1 nm (no
    #       dispersion = strict upper bound) the equivalent rigid shift is
    #       < 0.1 nm for every material at every gap
    worst, at = 0.0, None
    for name, (fn, _, _) in MATERIALS.items():
        for s in GAPS_NM:
            for dp in (-0.1, 0.1):
                e = E_flat_dpar(s, fn, const(dp), zero)
                d_eq = abs(equiv_rigid_shift(s, e, fn))
                if d_eq > worst:
                    worst, at = d_eq, (name, s, dp)
    rep("Q7 |d_perp|=0.1 nm -> equiv rigid shift < 0.1 nm, all materials",
        worst < 0.1, f"worst {worst:.4f} nm at {at}")

    # Q8 -- dielectric weight suppression: SiO2's TM weight at the floor is
    #       BELOW every metal's (the local limit is approached from below)
    ws = {}
    for name, (fn, _, _) in MATERIALS.items():
        diag = {}
        E_flat_dpar(0.7, fn, const(-0.1), zero, diag=diag)
        ws[name] = diag["mean_weight_TM"]
    rep("Q8 SiO2 TM weight below all metals at 0.7 nm",
        ws["SiO2"] < min(ws["Au"], ws["Ir"]),
        ", ".join(f"{k} {v:.3f}" for k, v in ws.items()))

    # Q9 -- Si HDM scale sanity: z0 = -beta/wp lands sub-Angstrom [calc]
    rep("Q9 Si hydrodynamic z0 = -beta/wp sub-Angstrom",
        -0.1 < SI_Z0_HDM_NM < 0.0,
        f"z0 = {SI_Z0_HDM_NM:.4f} nm (beta = {SI_BETA:.3e} m/s, "
        f"wp = {SI_WP / EV:.2f} eV)")

    # ---- per-xi extension pins (R*) --------------------------------------
    # R1 -- Mortensen Eq.(16a) reduces ALGEBRAICALLY to Eq.(12a) = the repo's
    #       dperp_lra at eps_b = 1, gamma = 0.  The whole extension rests on
    #       this: it is the same model with the background restored.
    one = lambda xi: np.ones_like(np.asarray(xi, float))     # noqa: E731
    f16 = dperp_lra_epsb(-0.1, gamma=0.0, eps_b_fn=one)
    f12 = dperp_lra(-0.1, wp=IR_WP)
    worst = max(abs(float(f16(x * EV)) - float(f12(x * EV))) / NM
                for x in XI_EV_BAND)
    rep("R1 Eq.(16a)|eps_b=1,g=0 == dperp_lra (Eq.12a), 1-35 eV",
        worst < 1e-15, f"worst |dev| {worst:.2e} nm")

    # R2 -- every per-xi model is KK-admissible: d(i xi) -> 0 as xi -> inf
    bad = []
    for nm_, (fn, _) in ir_dperp_models().items():
        if nm_ == "M5_pz_unscreened":      # low-xi asymptote, not a KK model
            continue
        hi_ = abs(float(np.atleast_1d(fn(1e19))[0])) / NM
        if hi_ > 2e-3:
            bad.append(f"{nm_} {hi_:.2e}")
    rep("R2 per-xi models decay at high xi (KK)", not bad,
        "4/4 below 2e-3 nm at xi = 1e19 rad/s" if not bad else ", ".join(bad))

    # R3 -- the SRM-extracted d_perp REPRODUCES the repo's own N3/N8 SRM
    #       energy at the floor gap.  This is the tabulated-eps route's
    #       validation: if the SRM's nonlocality is a d-parameter effect, the
    #       reconstruction must land on E_srm_ir(0.7).
    e_srm = E_srm_ir(0.7)
    e_rec = E_flat_dpar(0.7, eps_ir, dperp_srm_ir(), zero)
    dev = abs(e_rec - e_srm) / e_srm
    rep("R3 SRM d_perp reconstruction == E_srm_ir(0.7 nm)", dev < 5e-3,
        f"{e_rec:.6e} vs {e_srm:.6e}, dev {dev:.2e}")

    # R3b -- and its equivalent rigid shift lands on srm_shift_nm(0.7)
    a = equiv_rigid_shift(0.7, e_rec, eps_ir)
    b = srm_shift_nm(0.7)
    rep("R3b SRM d_perp equiv shift == srm_shift_nm(0.7 nm)",
        abs(a - b) / b < 0.15, f"{a:.6f} vs {b:.6f} nm ({100*(a/b-1):+.1f}%)")

    # R4 -- ALL per-xi Ir models are sub-Angstrom on the source band, i.e.
    #       strictly INSIDE the palette pathway's 1 A working amplitude
    mx, at = 0.0, None
    for nm_, (fn, _) in ir_dperp_models().items():
        for x in XI_EV_BAND:
            v = abs(float(np.atleast_1d(fn(x * EV))[0])) / NM
            if v > mx:
                mx, at = v, (nm_, x)
    rep("R4 |d_Ir(i xi)| <= 1 A for every model on 1-35 eV", mx <= 0.1,
        f"worst {mx * 10:.4f} A at {at}")

    # R5 -- Zhang & Ding continuation: the only published d(i xi) for real
    #       metals is sub-Angstrom and spill-IN for both Ag facets on the band
    ok5, rng = True, [9.9, -9.9]
    for key in ("Ag(100)", "Ag(111)"):
        fn = dperp_lorentz(DPERP_LORENTZ[key])
        for x in XI_EV_BAND:
            v = float(np.atleast_1d(fn(x * EV))[0]) / NM * 10
            rng = [min(rng[0], v), max(rng[1], v)]
            ok5 = ok5 and (-1.0 < v < 0.0)
    rep("R5 Zhang-Ding Ag d_perp(i xi) sub-A and spill-IN, 1-35 eV", ok5,
        f"range [{rng[0]:.4f}, {rng[1]:.4f}] A")

    # R6 -- F3 direction gate: every spill-IN per-xi model LOWERS |E| vs
    #       d = 0, i.e. makes the floor number WORSE.  No |E|-increasing
    #       branch may hide in the new pathway.
    e0 = E_flat_dpar(0.7, eps_ir, zero, zero)
    bad = []
    for nm_, (fn, _) in ir_dperp_models().items():
        neg = all(float(np.atleast_1d(fn(x * EV))[0]) < 0 for x in XI_EV_BAND)
        e = E_flat_dpar(0.7, eps_ir, fn, zero)
        if neg and not e < e0:
            bad.append(nm_)
    rep("R6 F3: spill-in models strictly reduce |E| at 0.7 nm", not bad,
        "ok" if not bad else ", ".join(bad))

    # R7 -- palette-uniform row of record is UNCHANGED by the extension
    #       (Q-39 report section 3.3: Ir const-d 1 A -> delta_eq 0.0825 nm)
    d825 = abs(equiv_rigid_shift(
        0.7, E_flat_dpar(0.7, eps_ir, const(-0.1), zero), eps_ir))
    rep("R7 palette-uniform Ir row unchanged (0.0825 nm at 1 A)",
        abs(d825 - 0.0825) < 5e-4, f"{d825:.4f} nm")

    if verbose:
        print(f"  --- {'PASS' if ok else 'FAIL'} in {time.time() - t0:.1f} s")
    return ok


# ------------------------------------------------------------------- tables
def material_tables() -> dict:
    out = {}
    for name, (fn, wd, kind) in MATERIALS.items():
        rows = {}
        for s in GAPS_NM:
            E0 = E_flat_dpar(s, fn, zero, zero)
            Ep = abs(pec(s * NM))
            row = {"E0_J_per_m2": E0, "E_pec_J_per_m2": Ep,
                   "ratio_to_pec": E0 / Ep,
                   "rigid": {}, "dpar_const": {}, "dpar_disp": {}}
            for sh in RIGID_NM:
                e = E_flat_rigid(s, sh, fn)
                row["rigid"][f"{sh:+g}"] = {
                    "shift_nm": sh, "E": e, "ratio": e / E0,
                    "ratio_to_pec": e / Ep}
            for dp in DPERP_NM:
                diag = {}
                e = E_flat_dpar(s, fn, const(dp), zero, diag=diag)
                row["dpar_const"][f"{dp:+g}"] = {
                    "d_perp_nm": dp, "E": e, "ratio": e / E0,
                    "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, fn),
                    "mean_weight_TM": diag.get("mean_weight_TM")}
                e = E_flat_dpar(s, fn, dperp_model(kind, dp, wd), zero)
                row["dpar_disp"][f"{dp:+g}"] = {
                    "z0_nm": dp, "model": kind, "wd_rad_s": wd,
                    "E": e, "ratio": e / E0,
                    "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, fn)}
            rows[f"{s:g}"] = row
        out[name] = {"wd_rad_s": wd, "wd_eV": wd / EV,
                     "dispersion_model": kind, "rows": rows}
        # Si extra: the hydrodynamic model's OWN amplitude [calc]
        if name == "Si":
            s_rows = {}
            for s in GAPS_NM:
                E0 = out[name]["rows"][f"{s:g}"]["E0_J_per_m2"]
                e = E_flat_dpar(s, fn, dperp_hdm(SI_Z0_HDM_NM, SI_WP), zero)
                s_rows[f"{s:g}"] = {
                    "E": e, "ratio": e / E0,
                    "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, fn)}
            out[name]["hdm_native_z0_nm"] = SI_Z0_HDM_NM
            out[name]["hdm_native"] = s_rows
    return out


def falsifier_table(tabs: dict) -> dict:
    """Max |equivalent rigid shift| per material for |d_perp| = 1.0 / 1.5 A,
    const-d (strict upper bound, no dispersion assumption) and dispersive."""
    out = {}
    for name in MATERIALS:
        row = {}
        for amp in (0.1, 0.15):
            for kindkey in ("dpar_const", "dpar_disp"):
                mx = 0.0
                for s in GAPS_NM:
                    r = tabs[name]["rows"][f"{s:g}"][kindkey]
                    for sign in ("+", "-"):
                        mx = max(mx, abs(
                            r[f"{sign}{amp:g}"]["equiv_rigid_shift_nm"]))
                row[f"{kindkey}_{amp:g}"] = mx
        row["conservative_at_1A"] = row["dpar_const_0.1"] < 0.1
        row["exceeds_0p15_at_1p5A"] = row["dpar_const_0.15"] > 0.15
        out[name] = row
    verdict = all(v["conservative_at_1A"] for v in out.values())
    return {"statement": FALSIFIER, "per_material": out,
            "uniform_and_conservative_at_1A": verdict}


def print_tables(tabs: dict, fals: dict) -> None:
    print("\n=== |E_flat(s)| / |E_PEC(s)| at delta = 0 ===")
    print(f"{'s (nm)':>7} " + " ".join(f"{m:>9}" for m in MATERIALS))
    for s in GAPS_NM:
        print(f"{s:7.2f} " + " ".join(
            f"{tabs[m]['rows'][f'{s:g}']['ratio_to_pec']:9.4f}"
            for m in MATERIALS))

    print("\n=== rigid-shift band: |E(delta)|/|E(0)| - 1 at delta = -+0.15 nm "
          "(free parameter) ===")
    print(f"{'s (nm)':>7} " + " ".join(f"{m:>19}" for m in MATERIALS))
    for s in GAPS_NM:
        cells = []
        for m in MATERIALS:
            r = tabs[m]["rows"][f"{s:g}"]["rigid"]
            cells.append(f"{100 * (r['+0.15']['ratio'] - 1):+8.1f}%/"
                         f"{100 * (r['-0.15']['ratio'] - 1):+8.1f}%")
        print(f"{s:7.2f} " + " ".join(f"{c:>19}" for c in cells))

    print("\n=== d-parameter band, |d_perp| = 0.1 nm, d_par = 0 ===")
    print("   (const = strict upper bound; disp = with KK-decay model)")
    for m in MATERIALS:
        print(f"  {m} (w_d = {tabs[m]['wd_eV']:.1f} eV, "
              f"{tabs[m]['dispersion_model']}):")
        print(f"{'s (nm)':>9} {'const band':>20} {'disp band':>20} "
              f"{'d_eq const':>11} {'d_eq disp':>10} {'<w_TM>':>7}")
        for s in GAPS_NM:
            r = tabs[m]["rows"][f"{s:g}"]
            c, d = r["dpar_const"], r["dpar_disp"]
            print(f"{s:9.2f} "
                  f"{100 * (c['-0.1']['ratio'] - 1):+8.1f}%/"
                  f"{100 * (c['+0.1']['ratio'] - 1):+8.1f}%  "
                  f"{100 * (d['-0.1']['ratio'] - 1):+8.1f}%/"
                  f"{100 * (d['+0.1']['ratio'] - 1):+8.1f}%  "
                  f"{abs(c['-0.1']['equiv_rigid_shift_nm']):11.4f} "
                  f"{abs(d['-0.1']['equiv_rigid_shift_nm']):10.4f} "
                  f"{c['-0.1']['mean_weight_TM']:7.3f}")

    print("\n=== Si hydrodynamic native amplitude "
          f"z0 = -beta/wp = {SI_Z0_HDM_NM:.4f} nm [calc] ===")
    for s in GAPS_NM:
        r = tabs["Si"]["hdm_native"][f"{s:g}"]
        print(f"{s:7.2f}  ratio {r['ratio']:.4f}  "
              f"d_eq {r['equiv_rigid_shift_nm']:+.4f} nm")

    print("\n=== FALSIFIER: max |equivalent rigid shift| over gaps and signs "
          "===")
    print(f"{'material':>9} {'const@1A':>9} {'disp@1A':>8} {'const@1.5A':>11} "
          f"{'disp@1.5A':>10}  verdict")
    for m, r in fals["per_material"].items():
        v = ("<= 0.1 conservative" if r["conservative_at_1A"]
             else "EXCEEDS 0.1")
        print(f"{m:>9} {r['dpar_const_0.1']:9.4f} {r['dpar_disp_0.1']:8.4f} "
              f"{r['dpar_const_0.15']:11.4f} {r['dpar_disp_0.15']:10.4f}  {v}")
    print(f"  uniform & conservative at |d_perp| <= 1 A: "
          f"{fals['uniform_and_conservative_at_1A']}")


# ------------------------------------------------- per-xi tables (extension)
def ir_perxi_tables(gaps=(0.7, 1.0, 2.5, 5.0)) -> dict:
    models = ir_dperp_models()
    rows = {}
    for x in XI_EV_BAND:
        xi = x * EV
        r = {"xi_eV": x, "xi_rad_s": xi, "eps_Ir": float(eps_ir(xi)),
             "eps_b_Ir": float(eps_ir_bound(xi)), "d_perp_A": {}}
        for nm_, (fn, _) in models.items():
            r["d_perp_A"][nm_] = float(np.atleast_1d(fn(xi))[0]) / NM * 10
        for key, terms in DPERP_LORENTZ.items():
            r["d_perp_A"][f"X1_{key}"] = float(
                np.atleast_1d(dperp_lorentz(terms)(xi))[0]) / NM * 10
        rows[str(x)] = r

    # energies + the apples-to-apples comparator against the palette row
    ener = {}
    for s in gaps:
        e0 = E_flat_dpar(s, eps_ir, zero, zero)
        row = {"E0_J_per_m2": e0, "models": {}}
        for nm_, (fn, prov) in models.items():
            e = E_flat_dpar(s, eps_ir, fn, zero)
            row["models"][nm_] = {
                "provenance": prov, "E": e, "ratio": e / e0,
                "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, eps_ir),
                "effective_uniform_dperp_nm":
                    effective_uniform_dperp(s, eps_ir, e),
            }
        # the palette-uniform reference row (|d_perp| = 1 A, const)
        for sgn in (-0.1, 0.1):
            e = E_flat_dpar(s, eps_ir, const(sgn), zero)
            row["models"][f"palette_const_{sgn:+g}nm"] = {
                "provenance": "Q-39 palette-uniform row (strict bound)",
                "E": e, "ratio": e / e0,
                "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, eps_ir),
                "effective_uniform_dperp_nm": sgn,
            }
        ener[f"{s:g}"] = row
    return {"xi_band_eV": XI_EV_BAND, "per_xi": rows, "energies": ener,
            "band_weight": {f"{s:g}": xi_band_weight(s) for s in gaps}}


def print_perxi(t: dict) -> None:
    ks = ["M1_lra_jellium_1A", "M2_lra_epsb_1A", "M3_hdm_native",
          "M4_srm_tabeps", "M5_pz_unscreened", "X1_Ag(100)", "X1_Ag(111)",
          "X1_Na"]
    print("\n=== d_perp(i xi) for IRIDIUM on the floor's source band "
          "[Angstrom] ===")
    print("  M1 repo LRA shape @ z0=-1A | M2 + eps_b,Ir(i xi) | M3 HDM native")
    print("  M4 SRM on tabulated eps (LOWER bound) | M5 PZ jellium "
          "(UNSCREENED, xi<<wp)")
    print("  X1 = Zhang-Ding published fits, NOT iridium (amplitude class)\n")
    print(f"{'xi(eV)':>6} {'eps_Ir':>9} {'eps_b':>7} " +
          " ".join(f"{k.split('_', 1)[1][:9]:>9}" for k in ks))
    for x in t["xi_band_eV"]:
        r = t["per_xi"][str(x)]
        print(f"{x:6d} {r['eps_Ir']:9.2f} {r['eps_b_Ir']:7.2f} " +
              " ".join(f"{r['d_perp_A'][k]:9.4f}" for k in ks))

    print("\n=== band coverage: fraction of |E_flat,Ir(s)| carried by "
          "1-35 eV ===")
    print(f"{'s (nm)':>7} {'in band':>9} {'below':>8} {'above':>8} "
          f"{'median xi (eV)':>15}")
    for s, w in t["band_weight"].items():
        print(f"{float(s):7.2f} {w['fraction_in_band']:9.4f} "
              f"{w['fraction_below_band']:8.4f} {w['fraction_above_band']:8.4f}"
              f" {w['median_xi_eV']:15.2f}")

    print("\n=== per-xi models vs the PALETTE-UNIFORM row (|d_perp| = 1 A) ===")
    for s, r in t["energies"].items():
        print(f"\n  s = {float(s):.2f} nm   |E(d=0)| = {r['E0_J_per_m2']:.5e} "
              f"J/m^2")
        print(f"{'model':<26} {'|E|/|E0|':>10} {'delta_eq (nm)':>14} "
              f"{'d_eff uniform (A)':>18} {'vs 1 A':>9}")
        for nm_, m in r["models"].items():
            du = m["effective_uniform_dperp_nm"] * 10
            print(f"{nm_:<26} {m['ratio']:10.4f} "
                  f"{m['equiv_rigid_shift_nm']:14.5f} {du:18.4f} "
                  f"{abs(du):9.4f}")


# ------------------------------------------------------------------- driver
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--perxi", action="store_true",
                    help="per-xi d_Ir(i xi) band, 1-35 eV (own artifact)")
    ap.add_argument("--json", nargs="?", const=str(OUT_DEFAULT), default=None)
    args = ap.parse_args()
    if not (args.check or args.all or args.perxi):
        args.all = True

    print("=== Q-39 self-check ===")
    ok = check()
    if args.check:
        return 0 if ok else 1
    if not ok:
        raise SystemExit("self-check FAILED — refusing to report numbers")

    if args.perxi:
        t = ir_perxi_tables()
        print_perxi(t)
        out = {
            "task": "P2/Q-39 extension — per-xi d_Ir(i xi), 1-35 eV",
            "date": "2026-08-29", "cpu_only": True, "self_check_pass": ok,
            "conventions": {
                "d_perp_nm": "positive = spill-OUT = plane into the gap = "
                             "stronger binding; repo rigid shift = -d_perp",
                "d_par": "0 (charge neutrality); delta_TE = d_par exactly",
                "normalisation": "LRA models keep the palette KK "
                                 "normalisation a = z0 (=> d_par = 0)",
            },
            "sources": {
                "lra_epsb": "Mortensen et al., Nanophotonics 10, 3647 (2021), "
                            "arXiv:2103.00162, Eq. (16a) [eps_+ generalised], "
                            "continued to i xi here",
                "lra_jellium": "same, Eq. (12a) — the palette baseline",
                "hdm": "hydrodynamic d_perp = -beta/sqrt(wp^2 - w(w+i g))",
                "srm": "Kliewer-Fuchs SRM via lifshitz_ref.srm_r_coeffs on "
                       "the audit-grade eps_Ir / eps_b,Ir tables",
                "pz": "Persson & Apell, PRB 27, 6058 (1983); Persson & "
                      "Zaremba, PRB 30, 5669 (1984) [erratum PRB 32, 6916 "
                      "(1985)]; r_s = 3 values as quoted by Goncalves et al., "
                      "Nat. Commun. 12, 3271 (2021), arXiv:2008.07613",
                "lorentz_fits": "Zhang & Ding, PRL 134, 146901 (2025), "
                                "arXiv:2403.11849, SI Table S1 (Ag(100), "
                                "Ag(111)) + SCHDM Na coefficients",
                "ir_d_parameters_published": False,
            },
            "ir_scales": {"wp_eV": IR_WP_EV, "gamma_eV": IR_G / EV,
                          "v_F_m_s": V_F_IR, "beta_m_s": BETA_IR,
                          "n_free_m3": N_FREE_IR, "r_s": IR_RS,
                          "eps_b_static": float(eps_ir_bound(1e10)),
                          "q_s_per_m": IR_WP / BETA_IR},
            "lorentz_terms": DPERP_LORENTZ,
        }
        out.update(t)
        # NEVER write the committed palette artifact from this branch: only an
        # explicit non-default --json path overrides PERXI_OUT.
        p = (Path(args.json) if (args.json and args.json != str(OUT_DEFAULT))
             else PERXI_OUT)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(out, indent=2) + "\n")
        print(f"\nwrote {p}")
        if not args.all:
            return 0

    result = {
        "task": "Q-39 — Feibelman d-parameter reflection-plane palette",
        "date": "2026-08-27",
        "cpu_only": True,
        "self_check_pass": ok,
        "conventions": {
            "rigid_shift_nm": "positive = plane INTO the bulk, "
                              "s_eff = s + 2*shift",
            "d_perp_nm": "positive = spill-OUT = plane into the gap = "
                         "stronger binding; repo shift = -d_perp",
            "d_par": "0 throughout (charge neutrality); delta_TE = d_par "
                     "exactly, so TE does not respond",
        },
        "sources": {
            "formalism": "Goncalves et al., Nat. Commun. 11, 366 (2020) "
                         "Eq. (1); local-shift reduction: P2, "
                         "2026-08-25-feibelman-ir.md §1.2",
            "machinery": "scripts/t1_feibelman_ir.py (11 pins) on "
                         "scripts/lifshitz_ref.py grids",
            "dispersion": "LRA: Mortensen et al., Nanophotonics 10, 3647 "
                          "(2021) Eq. (13); HDM: hydrodynamic d_perp = "
                          "-beta/sqrt(wp^2 - w^2) at i*xi",
            "valence_plasma_scales": {
                "Au_eV": AU_WP / EV, "Ir_eV": IR_WP / EV,
                "Si_eV": SI_WP / EV, "SiO2_eV": SIO2_WP / EV,
                "note": "Si/SiO2 computed from valence electron density "
                        "[calc]; land on measured EELS valence plasmons",
            },
        },
        "si_hdm": {"n_valence_m3": N_SI, "v_F_m_s": SI_VF,
                   "beta_m_s": SI_BETA, "z0_nm": SI_Z0_HDM_NM},
    }
    tabs = material_tables()
    fals = falsifier_table(tabs)
    result["materials"] = tabs
    result["falsifier"] = fals
    print_tables(tabs, fals)

    if args.json:
        p = Path(args.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(result, indent=2) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
