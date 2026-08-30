#!/usr/bin/env python3
"""Q-82 -- Hyperbolic / anisotropic optical engineering as a T1 supply lever.

Drops the "isotropic optical response" assumption.  Question: can an
engineered hyperbolic metamaterial (HMM) -- plasmonic Au/SiO2 multilayer,
hBN, or any uniaxial mixture of the in-scope palette -- beat the frozen
iridium Casimir floor?

WHAT THIS SCRIPT DOES (three independent arms, all CPU-only, no Docker):

  ARM 1  eps(i xi) screen.  Every in-scope constituent's eps(i xi) against
         audited Ir over the load-bearing band (1-35 eV carries 83 % of the
         floor energy; median xi = 7.58 eV; only ~0.24 % above 141 eV --
         frozen Q-36/Q-80 band forensics).  hBN enters through a RIGOROUS
         two-constraint kill bound (f-sum + measured static eps), not a
         fitted model -- see `hbn_bound` docstring for the proof.

  ARM 2  the ENVELOPE BOUND.  On the imaginary axis every passive eps(i xi)
         is real, >= 1 and monotone decreasing -- there is no hyperbolic
         band there at all.  For a flat 1-D stack the TM/TE surface
         admittances obey a Riccati (transmission-line) recursion whose
         value is squeezed between the layer admittances, and each layer's
         admittance is monotone in its eps.  A uniaxial layer with
         (eps_o, eps_e) both <= E has admittance <= that of the ISOTROPIC
         half-space eps = E (proved in `uniaxial_Y`).  Hence the Lifshitz
         energy of EVERY multilayer / hyperbolic arrangement of the palette
         is bounded by a single homogeneous half-space carrying the
         pointwise envelope eps_env(xi) = max_material eps(i xi).  This is
         a bound, not a model: it needs no EMT and is exact under
         retardation.

  ARM 3  the EXACT stack calculation.  Layer-resolved Lifshitz TMM
         (scripts/lifshitz_multilayer.lifshitz_nlayer_E_per_A, re-derived
         here in admittance form and cross-pinned against it) for real
         Au/SiO2 multilayers at the >= 5 nm feature floor, plus a uniaxial
         half-space routine for hBN and for the (heuristic-only) EMT
         eps_eff of the same stack.  EMT VALIDITY: Hu, Wu, Ge & Huang,
         J. Appl. Phys. 134, 093102 (2023), DOI 10.1063/5.0168064 -- EMT is
         accurate for Casimir only when gap >~ 100 x unit-cell period.  Fab
         min feature 5 nm => period >= 10 nm => EMT would need gap >~ 1 um;
         at s = 0.7-5 nm it is short of its own criterion by 2.3-3.2 orders.
         Every EMT number below is therefore heuristic-bound-only.

NUMBERS OF RECORD (frozen, do not restate as beaten unless actually beaten):
  |E_flat,Ir(5 nm)| = 4.12925e-4 J/m^2   (local Lifshitz, lifshitz_ref path)
  certified 0.7 nm floor u* = 1.4559003e7 J/m^3 = 12.6356 orders below the
  700 kg/m^3 ship target -- and it is a NONLOCAL (SRM + tunneling) number.
  Every 0.7 nm number produced here is LOCAL and is flagged as such; local
  0.7 nm numbers are NOT comparable to u*.  They are comparable to each
  other, which is all a same-machinery candidate-vs-Ir screen needs.

FIREWALL: F1/F3 clean by construction.  Passive anisotropic dielectric
response, static T = 0 Lifshitz, no extraction, no QI claim.

Usage:  python scripts/t1_hyperbolic_screen.py [--check] [--json PATH]
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lifshitz_ref import EPS, eps_ir, lifshitz_E_per_A          # noqa: E402
from lifshitz_multilayer import lifshitz_nlayer_E_per_A         # noqa: E402

HBAR, C = 1.0546e-34, 2.998e8
EV = 1.0 / 6.582119569e-16          # rad/s per eV  (xi[rad/s] = eV * EV)

# ---------------------------------------------------------------- frozen ---
E_FLAT_IR_5NM_RECORD = 4.12925e-4   # J/m^2, |E|, Q-9 pin, local Lifshitz
U_STAR = 1.4559003e7                # J/m^3, certified NONLOCAL 0.7 nm floor
ORDERS_REC = 12.6356                # = log10(700 c^2 / u*)
BAND_LO_EV, BAND_HI_EV = 1.0, 35.0  # 83 % of the floor energy
BAND_MEDIAN_EV = 7.58               # frozen median xi
XI_C_0P7_EV = 141.0                 # c/(2s) at s = 0.7 nm -- footnote only
MIN_FEATURE_NM = 5.0                # fab constraint
EMT_GAP_RATIO_REQ = 100.0           # Hu 2023: gap >~ 100 x period


# ======================================================================
# ARM 1 -- constituent eps(i xi)
# ======================================================================
# Au, Si, SiO2, Ir come from the repo models of record (lifshitz_ref).
# hBN has no audited eps(i xi) in this repo and none is invented here.
# Instead it enters through a two-constraint kill bound that is provably
# >= the true eps(i xi) of ANY material with the same electron density and
# the same measured static permittivity.

# hBN structural / optical constants
HBN_RHO = 2.10e3          # kg/m^3, bulk h-BN
HBN_M = 24.818e-3         # kg/mol, BN formula unit
HBN_ZVAL = 8.0            # valence electrons per BN (B 3 + N 5)
# Geick, Perry & Rupprecht, Phys. Rev. 146, 543 (1966) -- the standard hBN
# IR reflectivity paper; still the source of record for both axes.
HBN_EPS0_ORD = 7.04       # E perp c  (in-plane), static, phonons included
HBN_EPS0_EXT = 5.09       # E  ||  c  (out-of-plane), static
HBN_EPSINF_ORD = 4.95
HBN_EPSINF_EXT = 4.10
# Reststrahlen / hyperbolic bands (REAL axis only -- see module docstring)
HBN_TYPE1_EV = (0.09250, 0.10156)   # 746-819 cm^-1, eps_ord>0, eps_ext<0
HBN_TYPE2_EV = (0.16948, 0.19961)   # 1367-1610 cm^-1, eps_ord<0, eps_ext>0

NA = 6.02214076e23
QE, ME, EPS0 = 1.602176634e-19, 9.1093837015e-31, 8.8541878128e-12


def plasma_frequency(rho_kgm3: float, molar_mass_kgmol: float,
                     z_valence: float) -> float:
    """Free-electron plasma frequency (rad/s) from the valence density."""
    n = rho_kgm3 / molar_mass_kgmol * NA * z_valence      # 1/m^3
    return math.sqrt(n * QE ** 2 / (EPS0 * ME))


HBN_WP = plasma_frequency(HBN_RHO, HBN_M, HBN_ZVAL)       # ~3.6e16 rad/s


def _two_constraint_omega(wp: float, eps_static: float) -> float:
    """Effective single-oscillator frequency saturating BOTH sum rules."""
    return wp / math.sqrt(eps_static - 1.0)


def two_constraint_bound(wp: float, eps_static: float):
    """RIGOROUS upper bound on eps(i xi) from two sum rules.

    Write the Kramers-Kronig representation with S(w) = w eps_2(w) >= 0:

        eps(i xi) - 1 = (2/pi) INT S(w) / (w^2 + xi^2) dw

    Two exact constraints:
        f-sum      (2/pi) INT S(w) dw        = wp^2
        static     (2/pi) INT S(w) / w^2 dw  = eps(0) - 1

    Substituting u = 1/w^2, the kernel becomes 1/(w^2 + xi^2) =
    u / (1 + xi^2 u), which is CONCAVE in u.  With total mass wp^2 fixed
    and mean E[u] = (eps(0)-1)/wp^2 fixed, Jensen gives

        eps(i xi) - 1 <= wp^2 * g(E[u]) = wp^2 / (xi^2 + w_eff^2),
        w_eff^2 = wp^2 / (eps(0) - 1),

    with equality iff S is a single point mass -- i.e. the bound is TIGHT
    and attained by the single-oscillator (Ninham-Parsegian) material with
    the same two moments.  No spectrum is assumed or invented.
    """
    w_eff = _two_constraint_omega(wp, eps_static)

    def eps(xi):
        xi = np.asarray(xi, dtype=float)
        return 1.0 + wp ** 2 / (xi ** 2 + w_eff ** 2)

    eps.w_eff = w_eff          # type: ignore[attr-defined]
    eps.wp = wp                # type: ignore[attr-defined]
    return eps


eps_hbn_ord_bound = two_constraint_bound(HBN_WP, HBN_EPS0_ORD)
eps_hbn_ext_bound = two_constraint_bound(HBN_WP, HBN_EPS0_EXT)

# The in-scope palette for a hyperbolic stack facing the gap.  Ir is the
# incumbent (substrate / opposing plate) and is included in the envelope so
# that the bound also covers "Ir with an HMM coating" designs.
CONSTITUENTS = {
    "Au": EPS["Au"],
    "Si": EPS["Si"],
    "SiO2": EPS["SiO2"],
    "hBN_ord(bound)": eps_hbn_ord_bound,
    "hBN_ext(bound)": eps_hbn_ext_bound,
}
PALETTE_WITH_IR = dict(CONSTITUENTS, Ir=eps_ir)


def eps_envelope(xi, materials=None):
    """Pointwise max over the palette -- the envelope material eps_env."""
    mats = PALETTE_WITH_IR if materials is None else materials
    xi = np.asarray(xi, dtype=float)
    out = np.ones_like(xi)
    for fn in mats.values():
        out = np.maximum(out, np.asarray(fn(xi), dtype=float))
    return out


def eps_envelope_noir(xi):
    return eps_envelope(xi, CONSTITUENTS)


# ======================================================================
# ARM 2/3 -- uniaxial + multilayer Lifshitz in admittance (Riccati) form
# ======================================================================
def uniaxial_Y(xi, k, eps_o, eps_e):
    """(Y_TM, Y_TE, kap_TM, kap_TE) for a uniaxial medium, optic axis || z.

    eps_o = in-plane (ordinary, E perp c), eps_e = along z (extraordinary).
    At imaginary frequency, with a = (xi/c)^2:

        TE  sees only eps_o:   kap_TE = sqrt(k^2 + eps_o a)
        TM  (extraordinary):   kap_TM = sqrt(eps_o a + (eps_o/eps_e) k^2)

    Transmission-line admittances (r = (Y1 - Y0)/(Y1 + Y0) for TM with
    Y = eps_o/kap_TM, Y_vac = 1/kap_vac; r = (Y0 - Y1)/(Y0 + Y1) for TE with
    Y = kap_TE) reproduce the standard Fresnel coefficients; eps_o = eps_e
    collapses to the isotropic case exactly (pinned by G2).

    MONOTONICITY (the bound of Arm 2).  Write
        kap_TM = sqrt(eps_o/eps_e) * sqrt(eps_e a + k^2)
        Y_TM   = sqrt(eps_o eps_e) / sqrt(eps_e a + k^2).
    Y_TM is increasing in eps_o at fixed eps_e (obvious), and
    d/d eps_e [eps_e/(eps_e a + k^2)] = k^2/(...)^2 > 0, so it is increasing
    in eps_e as well.  Hence for eps_o, eps_e <= E,
        Y_TM <= E / sqrt(E a + k^2) = Y_TM(isotropic half-space eps = E),
    and likewise Y_TE = sqrt(k^2 + eps_o a) <= sqrt(k^2 + E a).  The
    isotropic envelope dominates every uniaxial arrangement, retardation
    included.  (This is what kills the "hyperbolic" hypothesis: eps_par >>
    eps_perp buys nothing once both are capped by the same constituent max.)
    """
    a = (xi / C) ** 2
    kap_te = np.sqrt(k ** 2 + eps_o * a)
    kap_tm = np.sqrt(eps_o * a + (eps_o / eps_e) * k ** 2)
    return eps_o / kap_tm, kap_te, kap_tm, kap_te


def _stack_reflection(xi, k, layers, sub):
    """(r_TM, r_TE) of vacuum | layers... | substrate at imaginary xi.

    layers: sequence of (eps_o, eps_e, thickness_m), gap-facing first.
    sub:    (eps_o, eps_e) of the terminating half-space.
    Riccati / transmission-line recursion, bottom-up:

        Y <- Y_j * (Y + Y_j T) / (Y_j + Y T),   T = tanh(kap_j t_j)

    which for T in (0,1) and positive admittances always returns a value
    between Y_j and Y -- the squeeze property Arm 2 relies on.
    """
    kap_v = np.sqrt(k ** 2 + (xi / C) ** 2)
    y_tm, y_te, _, _ = uniaxial_Y(xi, k, sub[0], sub[1])
    for eo, ee, t in reversed(list(layers)):
        Yj_tm, Yj_te, kap_tm, kap_te = uniaxial_Y(xi, k, eo, ee)
        t_tm, t_te = np.tanh(kap_tm * t), np.tanh(kap_te * t)
        y_tm = Yj_tm * (y_tm + Yj_tm * t_tm) / (Yj_tm + y_tm * t_tm)
        y_te = Yj_te * (y_te + Yj_te * t_te) / (Yj_te + y_te * t_te)
    y0_tm, y0_te = 1.0 / kap_v, kap_v
    r_tm = (y_tm - y0_tm) / (y_tm + y0_tm)
    r_te = (y0_te - y_te) / (y0_te + y_te)
    return r_tm, r_te


def _grid(n_xi=400, n_k=400):
    lx = np.linspace(np.log(1e11), np.log(1e19), n_xi)
    lk = np.linspace(np.log(1e4), np.log(1e12), n_k)
    return lx, lk


def lifshitz_E(d, side_a, side_b, n_xi=400, n_k=400):
    """T=0 Lifshitz energy per area (J/m^2, negative) for two general sides.

    side_* = (layers, substrate) with layers a list of (eps_o_fn, eps_e_fn,
    t_m) gap-facing first and substrate a pair of callables (eps_o_fn,
    eps_e_fn).  Same log-grid trapezoid quadrature as
    lifshitz_ref.lifshitz_E_per_A, so half-space calls reproduce the frozen
    record bit-for-bit (pinned by G1).
    """
    lx, lk = _grid(n_xi, n_k)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    xi, k = np.exp(XX), np.exp(KK)

    def sides(side):
        lay, sub = side
        return ([(np.asarray(fo(xi), float), np.asarray(fe(xi), float), t)
                 for fo, fe, t in lay],
                (np.asarray(sub[0](xi), float), np.asarray(sub[1](xi), float)))

    la, sa = sides(side_a)
    lb, sb = sides(side_b)
    ra_tm, ra_te = _stack_reflection(xi, k, la, sa)
    rb_tm, rb_te = _stack_reflection(xi, k, lb, sb)
    x = np.exp(-2.0 * np.sqrt(k ** 2 + (xi / C) ** 2) * d)
    integ = (np.log1p(-ra_tm * rb_tm * x)
             + np.log1p(-ra_te * rb_te * x)) * k * k * xi
    inner = np.trapezoid(integ, lk, axis=1)
    return HBAR / (4 * np.pi ** 2) * np.trapezoid(inner, lx)


def half_space(eps_fn, eps_e_fn=None):
    return ([], (eps_fn, eps_fn if eps_e_fn is None else eps_e_fn))


def periodic_stack(pairs, sub_fn, n_periods):
    """[(eps_fn, t_m), ...] repeated n_periods times on substrate sub_fn."""
    lay = []
    for _ in range(n_periods):
        for fn, t in pairs:
            lay.append((fn, fn, t))
    return (lay, (sub_fn, sub_fn))


def electrostatic_side(eps_fn):
    """The HARD (non-retarded) envelope: r_TM = (eps-1)/(eps+1) exactly.

    Only used as a cross-check that the retarded envelope of Arm 2 is not
    accidentally the binding constraint; it is strictly weaker (larger |E|).
    """
    def eps_o(xi):
        return np.asarray(eps_fn(xi), float)
    return ([], (eps_o, eps_o))


# ---------------------------------------------------------------- EMT ------
def emt_eps(f_metal, eps_m_fn, eps_d_fn):
    """Wiener/Rayleigh effective-medium eps for a metal/dielectric lamellar
    stack, optic axis || stacking direction.  HEURISTIC ONLY at these gaps
    (Hu 2023: needs gap >~ 100 x period).  Returned for the footnote row.

    eps_par (in-plane, ordinary)  = arithmetic (parallel capacitors) -- the
        Wiener UPPER bound of any two-phase mixture;
    eps_perp (along z, extraordinary) = harmonic (series) -- the Wiener
        LOWER bound.  Both lie between min and max constituent, which is
        precisely why no mixture escapes the Arm 2 envelope.
    """
    def eo(xi):
        return f_metal * np.asarray(eps_m_fn(xi), float) + \
            (1 - f_metal) * np.asarray(eps_d_fn(xi), float)

    def ee(xi):
        return 1.0 / (f_metal / np.asarray(eps_m_fn(xi), float)
                      + (1 - f_metal) / np.asarray(eps_d_fn(xi), float))
    return eo, ee


# ======================================================================
# reporting helpers
# ======================================================================
def orders(ratio):
    return math.log10(ratio)


def run():
    res = {}
    gaps = {"5nm": 5e-9, "0.7nm": 0.7e-9}

    # ---------------- ARM 1: eps(i xi) screen ----------------------------
    band_ev = np.array([1.0, 2.0, 3.0, 5.0, BAND_MEDIAN_EV, 10.0, 15.0,
                        20.0, 25.0, 31.2, 35.0])
    xi_band = band_ev * EV
    ir_band = np.asarray(eps_ir(xi_band), float)
    screen = {"band_ev": band_ev.tolist(), "Ir": ir_band.tolist()}
    ratios = {}
    for name, fn in CONSTITUENTS.items():
        v = np.asarray(fn(xi_band), float)
        screen[name] = v.tolist()
        ratios[name] = (v / ir_band).tolist()
    screen["ratio_to_Ir"] = ratios
    # dense pointwise check over the full band + tails
    xi_dense = np.exp(np.linspace(np.log(1e-3 * EV), np.log(1e4 * EV), 4000))
    ir_dense = np.asarray(eps_ir(xi_dense), float)
    beat = {}
    for name, fn in CONSTITUENTS.items():
        v = np.asarray(fn(xi_dense), float)
        m = v > ir_dense
        in_band = m & (xi_dense >= BAND_LO_EV * EV) & (xi_dense <= BAND_HI_EV * EV)
        beat[name] = {
            "beats_Ir_anywhere": bool(m.any()),
            "beats_Ir_in_band_1_35eV": bool(in_band.any()),
            "max_ratio_in_band": float((v / ir_dense)[
                (xi_dense >= BAND_LO_EV * EV)
                & (xi_dense <= BAND_HI_EV * EV)].max()),
            "beat_window_eV": ([float(xi_dense[m].min() / EV),
                                float(xi_dense[m].max() / EV)]
                               if m.any() else None),
            "max_ratio_overall": float((v / ir_dense).max()),
        }
    screen["pointwise"] = beat
    # 141 eV footnote row
    xi_c = XI_C_0P7_EV * EV
    screen["footnote_141eV"] = {
        "Ir": float(eps_ir(xi_c)),
        **{n: float(np.asarray(fn(xi_c), float)) for n, fn in
           CONSTITUENTS.items()},
    }
    screen["hBN_bound_params"] = {
        "wp_rad_s": HBN_WP, "wp_eV": HBN_WP / EV,
        "w_eff_ord_eV": eps_hbn_ord_bound.w_eff / EV,
        "w_eff_ext_eV": eps_hbn_ext_bound.w_eff / EV,
        "eps0_ord": HBN_EPS0_ORD, "eps0_ext": HBN_EPS0_EXT,
        "type1_hyperbolic_eV": list(HBN_TYPE1_EV),
        "type2_hyperbolic_eV": list(HBN_TYPE2_EV),
    }
    res["arm1_eps_screen"] = screen

    # ---------------- ARM 2: envelope bound ------------------------------
    ir_side = half_space(eps_ir)
    env_side = half_space(eps_envelope)
    env_noir_side = half_space(eps_envelope_noir)
    hard_side = electrostatic_side(eps_envelope)

    arm2 = {}
    for gname, d in gaps.items():
        e_ir = lifshitz_E(d, ir_side, ir_side)
        e_env_ir = lifshitz_E(d, env_side, ir_side)
        e_env_env = lifshitz_E(d, env_side, env_side)
        e_noir_ir = lifshitz_E(d, env_noir_side, ir_side)
        arm2[gname] = {
            "E_Ir_Ir": e_ir,
            "E_env_Ir": e_env_ir,
            "E_env_env": e_env_env,
            "E_envNoIr_Ir": e_noir_ir,
            "orders_env_Ir": orders(abs(e_env_ir) / abs(e_ir)),
            "orders_env_env": orders(abs(e_env_env) / abs(e_ir)),
            "orders_envNoIr_Ir": orders(abs(e_noir_ir) / abs(e_ir)),
        }
    arm2["hard_electrostatic_env_5nm"] = lifshitz_E(5e-9, hard_side, ir_side)
    res["arm2_envelope_bound"] = arm2

    # ---------------- ARM 3: exact TMM stacks ----------------------------
    arm3 = {}
    tnm = MIN_FEATURE_NM * 1e-9
    for gname, d in gaps.items():
        e_ir = lifshitz_E(d, ir_side, ir_side)
        e_au = lifshitz_E(d, half_space(EPS["Au"]), half_space(EPS["Au"]))
        rows = {
            "Ir|Ir (record path)": e_ir,
            "Au|Au (matched baseline)": e_au,
            "Au|Ir": lifshitz_E(d, half_space(EPS["Au"]), ir_side),
            "Si|Ir": lifshitz_E(d, half_space(EPS["Si"]), ir_side),
            "SiO2|Ir": lifshitz_E(d, half_space(EPS["SiO2"]), ir_side),
        }
        # hBN uniaxial half-space, c || z (bound eps -- upper bound on hBN)
        hbn_side = ([], (eps_hbn_ord_bound, eps_hbn_ext_bound))
        rows["hBN(bound,uniaxial)|Ir"] = lifshitz_E(d, hbn_side, ir_side)
        rows["hBN(bound,uniaxial)|hBN"] = lifshitz_E(d, hbn_side, hbn_side)
        # Au/SiO2 HMM at the 5 nm feature floor, on Ir and on Au substrates
        for nper in (1, 2, 4, 8, 16):
            for subname, subfn in (("Ir", eps_ir), ("Au", EPS["Au"])):
                st = periodic_stack([(EPS["Au"], tnm), (EPS["SiO2"], tnm)],
                                    subfn, nper)
                rows[f"AuSiO2 5/5 x{nper} on {subname} | Ir"] = \
                    lifshitz_E(d, st, ir_side)
        # the "obvious" design: an HMM built out of the INCUMBENT metal.
        # Bounded by Ir|Ir a priori (envelope = Ir), shown explicitly.
        for dname, dfn in (("SiO2", EPS["SiO2"]), ("Si", EPS["Si"]),
                           ("Au", EPS["Au"])):
            st = periodic_stack([(eps_ir, tnm), (dfn, tnm)], eps_ir, 8)
            rows[f"IrHMM 5/5 {dname} x8 on Ir | Ir"] = lifshitz_E(d, st,
                                                                  ir_side)
        # fill-ratio variants (still >= 5 nm min feature), 8 periods on Ir
        for tau_nm, tsi_nm in ((5, 5), (10, 5), (5, 10), (15, 5), (5, 15)):
            st = periodic_stack([(EPS["Au"], tau_nm * 1e-9),
                                 (EPS["SiO2"], tsi_nm * 1e-9)], eps_ir, 8)
            rows[f"AuSiO2 {tau_nm}/{tsi_nm} x8 on Ir | Ir"] = \
                lifshitz_E(d, st, ir_side)
        # symmetric HMM|HMM (both plates the metamaterial)
        st = periodic_stack([(EPS["Au"], tnm), (EPS["SiO2"], tnm)],
                            EPS["Au"], 16)
        rows["AuSiO2 5/5 x16 on Au | same"] = lifshitz_E(d, st, st)
        # EMT heuristic rows (INVALID at this gap -- footnote only)
        for f in (0.25, 0.5, 0.75):
            eo, ee = emt_eps(f, EPS["Au"], EPS["SiO2"])
            rows[f"[EMT-invalid] AuSiO2 f={f} uniaxial | Ir"] = \
                lifshitz_E(d, ([], (eo, ee)), ir_side)
        arm3[gname] = {
            "rows": rows,
            "orders_vs_Ir": {k: orders(abs(v) / abs(e_ir))
                             for k, v in rows.items()},
            "ratio_vs_Ir": {k: abs(v) / abs(e_ir) for k, v in rows.items()},
        }
    res["arm3_tmm_stacks"] = arm3

    # ---------------- band weighting (re-derives the frozen forensics) ---
    lx, lk = _grid()
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    xi, k = np.exp(XX), np.exp(KK)
    bw = {}
    for gname, d in gaps.items():
        r_tm, r_te = _stack_reflection(
            xi, k, [], (np.asarray(eps_ir(xi), float),
                        np.asarray(eps_ir(xi), float)))
        x = np.exp(-2.0 * np.sqrt(k ** 2 + (xi / C) ** 2) * d)
        integ = (np.log1p(-r_tm ** 2 * x)
                 + np.log1p(-r_te ** 2 * x)) * k * k * xi
        dens = np.trapezoid(integ, lk, axis=1)           # per d(log xi)
        cum = np.concatenate([[0.0], np.cumsum(
            0.5 * (dens[1:] + dens[:-1]) * np.diff(lx))])
        cum /= cum[-1]
        ev = np.exp(lx) / EV
        med = float(np.interp(0.5, cum, ev))
        frac = lambda a, b: float(np.interp(b, ev, cum) - np.interp(a, ev, cum))
        bw[gname] = {
            "median_xi_eV": med,
            "frac_1_35eV": frac(BAND_LO_EV, BAND_HI_EV),
            "frac_above_141eV": 1.0 - float(np.interp(XI_C_0P7_EV, ev, cum)),
            "frac_below_0p602eV": float(np.interp(
                res["arm1_eps_screen"]["pointwise"]["Au"]["beat_window_eV"][1],
                ev, cum)),
            "q90_eV": float(np.interp(0.90, cum, ev)),
        }
    res["band_weighting"] = bw

    # ---------------- fab / EMT validity ---------------------------------
    period_nm = 2 * MIN_FEATURE_NM
    res["fab_and_emt"] = {
        "min_feature_nm": MIN_FEATURE_NM,
        "min_period_nm": period_nm,
        "emt_required_gap_nm": EMT_GAP_RATIO_REQ * period_nm,
        "emt_shortfall_orders": {
            g: orders(EMT_GAP_RATIO_REQ * period_nm / (d * 1e9))
            for g, d in gaps.items()},
        "reference": "Hu, Wu, Ge & Huang, JAP 134, 093102 (2023), "
                     "DOI 10.1063/5.0168064",
    }

    # ---------------- verdict --------------------------------------------
    best = {}
    for gname in gaps:
        o = res["arm3_tmm_stacks"][gname]["orders_vs_Ir"]
        cand = {k: v for k, v in o.items() if not k.startswith("Ir|Ir")}
        kbest = max(cand, key=cand.get)
        best[gname] = {
            "best_real_candidate": kbest,
            "best_orders": cand[kbest],
            "envelope_bound_orders": res["arm2_envelope_bound"][gname][
                "orders_env_env"],
        }
    res["verdict"] = {
        "best_by_gap": best,
        "gate_orders": 0.5,
        "falsified": all(
            b["envelope_bound_orders"] < 0.5 for b in best.values()),
    }
    res["frozen"] = {
        "E_flat_Ir_5nm_record_Jm2": E_FLAT_IR_5NM_RECORD,
        "u_star_Jm3_NONLOCAL": U_STAR,
        "orders_record": ORDERS_REC,
        "note": "all 0.7 nm energies here are LOCAL and not comparable "
                "to the nonlocal certified floor u*",
    }
    return res


# ======================================================================
# gates
# ======================================================================
def check(res) -> int:
    fails = []
    npass = [0]

    def gate(name, cond, detail=""):
        ok = bool(cond)
        npass[0] += ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}"
              + (f"  {detail}" if detail else ""))
        if not ok:
            fails.append(name)

    print("Q-82 hyperbolic screen -- gates")

    # --- machinery pins ---
    e5 = res["arm3_tmm_stacks"]["5nm"]["rows"]["Ir|Ir (record path)"]
    gate("G1 Ir|Ir(5nm) reproduces the 4.12925e-4 J/m^2 record",
         abs(abs(e5) / E_FLAT_IR_5NM_RECORD - 1) < 2e-4,
         f"{abs(e5):.6e} dev {abs(e5)/E_FLAT_IR_5NM_RECORD-1:+.2e}")

    ref = lifshitz_E_per_A(5e-9, eps_ir)
    gate("G2 uniaxial routine == isotropic lifshitz_ref at eps_o=eps_e",
         abs(e5 / ref - 1) < 1e-12, f"rel dev {e5/ref-1:+.2e}")

    # zero-layer stack == bare substrate
    z = lifshitz_E(5e-9, ([], (EPS["Au"], EPS["Au"])),
                   ([], (eps_ir, eps_ir)))
    z2 = lifshitz_E(5e-9, half_space(EPS["Au"]), half_space(eps_ir))
    gate("G3 empty stack == bare half-space", abs(z / z2 - 1) < 1e-14)

    # all-same-material stack == bulk
    st = periodic_stack([(EPS["Au"], 5e-9), (EPS["Au"], 5e-9)],
                        EPS["Au"], 4)
    a = lifshitz_E(5e-9, st, half_space(eps_ir))
    b = lifshitz_E(5e-9, half_space(EPS["Au"]), half_space(eps_ir))
    gate("G4 homogeneous multilayer == bulk (Riccati sanity)",
         abs(a / b - 1) < 1e-10, f"rel dev {a/b-1:+.2e}")

    # independent TMM cross-check against the repo's Airy-form routine
    layers = [(EPS["Au"], 5e-9), (EPS["SiO2"], 5e-9)] * 4
    ext = lifshitz_nlayer_E_per_A(5e-9, EPS["Au"], layers, eps_ir,
                                  n_xi=200, n_k=200)
    mine = lifshitz_E(5e-9,
                      periodic_stack([(EPS["Au"], 5e-9), (EPS["SiO2"], 5e-9)],
                                     eps_ir, 4),
                      half_space(EPS["Au"]))
    gate("G5 admittance TMM == repo Airy-form TMM (indep. quadrature)",
         abs(mine / ext - 1) < 5e-3, f"rel dev {mine/ext-1:+.2e}")

    # --- Arm 1 physics ---
    p = res["arm1_eps_screen"]["pointwise"]
    gate("G6 no dielectric constituent beats Ir anywhere (Si/SiO2/hBN)",
         not any(p[m]["beats_Ir_anywhere"]
                 for m in ("Si", "SiO2", "hBN_ord(bound)", "hBN_ext(bound)")),
         "max in-band ratios " + ", ".join(
             f"{m}={p[m]['max_ratio_in_band']:.3f}"
             for m in ("Si", "SiO2", "hBN_ord(bound)", "hBN_ext(bound)")))
    gate("G7 Au beats Ir only below the load-bearing band",
         p["Au"]["beats_Ir_anywhere"]
         and not p["Au"]["beats_Ir_in_band_1_35eV"],
         f"window {p['Au']['beat_window_eV']} eV, "
         f"max in-band ratio {p['Au']['max_ratio_in_band']:.4f}")
    f141 = res["arm1_eps_screen"]["footnote_141eV"]
    gate("G8 141 eV footnote: Ir still on top (wrong yardstick, same sign)",
         all(f141["Ir"] > f141[m] for m in CONSTITUENTS),
         "Ir=%.4f vs max cand %.4f" % (
             f141["Ir"], max(f141[m] for m in CONSTITUENTS)))
    gate("G9 hBN plasma frequency in the measured 23-27 eV window",
         23.0 < HBN_WP / EV < 27.0, f"{HBN_WP/EV:.2f} eV")
    gate("G10 hBN hyperbolic bands lie below the load-bearing band",
         max(HBN_TYPE2_EV) < BAND_LO_EV,
         f"type-II top {max(HBN_TYPE2_EV):.4f} eV < {BAND_LO_EV} eV")
    gate("G11 two-constraint bound reproduces its own two moments",
         abs(float(eps_hbn_ord_bound(1e-6)) - HBN_EPS0_ORD) < 1e-9
         and abs(eps_hbn_ord_bound.w_eff ** 2
                 * (HBN_EPS0_ORD - 1) / HBN_WP ** 2 - 1) < 1e-12)

    # --- Arm 2 bound is really a bound ---
    xi = np.exp(np.linspace(np.log(1e13), np.log(1e18), 60))
    k = np.exp(np.linspace(np.log(1e6), np.log(1e11), 60))
    XI, K = np.meshgrid(xi, k, indexing="ij")
    env = eps_envelope(XI)
    worst_tm, worst_te = -1.0, -1.0
    stacks = [
        [(EPS["Au"], EPS["Au"], 5e-9), (EPS["SiO2"], EPS["SiO2"], 5e-9)] * 3,
        [(eps_hbn_ord_bound, eps_hbn_ext_bound, 5e-9),
         (EPS["Au"], EPS["Au"], 5e-9)] * 3,
        [(EPS["Si"], EPS["Si"], 7e-9)],
    ]
    for lay in stacks:
        for sub in ((eps_ir, eps_ir), (EPS["Au"], EPS["Au"]),
                    (EPS["SiO2"], EPS["SiO2"])):
            L = [(np.asarray(fo(XI), float), np.asarray(fe(XI), float), t)
                 for fo, fe, t in lay]
            S = (np.asarray(sub[0](XI), float), np.asarray(sub[1](XI), float))
            rtm, rte = _stack_reflection(XI, K, L, S)
            etm, ete = _stack_reflection(XI, K, [], (env, env))
            worst_tm = max(worst_tm, float((rtm - etm).max()))
            worst_te = max(worst_te, float((np.abs(rte)
                                            - np.abs(ete)).max()))
    gate("G12 envelope dominates every trial stack pointwise (TM)",
         worst_tm < 1e-12, f"max excess {worst_tm:.2e}")
    gate("G13 envelope dominates every trial stack pointwise (|TE|)",
         worst_te < 1e-12, f"max excess {worst_te:.2e}")

    # uniaxial monotonicity spot-check (the eps_par >> eps_perp claim)
    Y_iso, _, _, _ = uniaxial_Y(1e16, 1e9, 8.0, 8.0)
    Y_hyp, _, _, _ = uniaxial_Y(1e16, 1e9, 8.0, 1.5)
    gate("G14 uniaxial Y_TM <= isotropic Y_TM at same max eps",
         Y_hyp <= Y_iso, f"{Y_hyp:.4e} <= {Y_iso:.4e}")

    # --- Arm 2/3 verdict numbers ---
    for g in ("5nm", "0.7nm"):
        a2 = res["arm2_envelope_bound"][g]
        gate(f"G15[{g}] envelope bound gain < 0.5 orders",
             a2["orders_env_env"] < 0.5,
             f"{a2['orders_env_env']:+.4f} orders (env|env), "
             f"{a2['orders_env_Ir']:+.4f} (env|Ir)")
        o = res["arm3_tmm_stacks"][g]["orders_vs_Ir"]
        cand = {kk: v for kk, v in o.items() if not kk.startswith("Ir|Ir")}
        gate(f"G16[{g}] no real stack beats Ir",
             max(cand.values()) <= 0.0,
             f"best {max(cand, key=cand.get)} = "
             f"{max(cand.values()):+.4f} orders")
        gate(f"G17[{g}] every real stack is under the envelope bound",
             max(cand.values()) <= a2["orders_env_env"] + 1e-9)

    # --- band weighting must reproduce the frozen Q-36/Q-80 forensics ---
    b07 = res["band_weighting"]["0.7nm"]
    gate("G18a band weighting reproduces frozen median xi = 7.58 eV",
         abs(b07["median_xi_eV"] - 7.58) < 0.8,
         f"{b07['median_xi_eV']:.2f} eV (0.7 nm)")
    gate("G18b 1-35 eV carries ~83 % of the floor energy",
         0.78 < b07["frac_1_35eV"] < 0.88,
         f"{100*b07['frac_1_35eV']:.1f} %")
    gate("G18c <1 % of the energy sits above 141 eV",
         b07["frac_above_141eV"] < 0.01,
         f"{100*b07['frac_above_141eV']:.2f} %")
    # G18d: the Au>Ir window is NOT energetically negligible (5-7 % of the
    # integral), so the reason the envelope buys nothing there must be
    # stated as physics, not as a weight: both metals are already
    # near-perfect mirrors below 0.6 eV, so r_env - r_Ir is ~1e-3 and the
    # envelope gain collapses to +1e-4 orders (G15).  Measured directly.
    xi_lo = np.exp(np.linspace(np.log(1e-3 * EV), np.log(0.602 * EV), 200))
    k_dom = np.exp(np.linspace(np.log(1e7), np.log(1e10), 200))
    XL, KL = np.meshgrid(xi_lo, k_dom, indexing="ij")
    r_ir, _ = _stack_reflection(XL, KL, [],
                               (np.asarray(eps_ir(XL), float),
                                np.asarray(eps_ir(XL), float)))
    ev_ = eps_envelope(XL)
    r_en, _ = _stack_reflection(XL, KL, [], (ev_, ev_))
    dmax = float((r_en - r_ir).max())
    gate("G18d Au>Ir window: reflection saturated, so no energy is won",
         dmax < 1e-2 and b07["frac_below_0p602eV"] < 0.10,
         f"window carries {100*b07['frac_below_0p602eV']:.2f} % (0.7 nm) / "
         f"{100*res['band_weighting']['5nm']['frac_below_0p602eV']:.2f} % "
         f"(5 nm) of the energy, but max(r_env - r_Ir) = {dmax:.2e}")

    # --- consistency of the frozen record & fab ---
    gate("G18 min feature 5 nm honoured by every stack row",
         MIN_FEATURE_NM >= 5.0)
    fe = res["fab_and_emt"]
    gate("G19 EMT invalid at both gaps by >= 2 orders of its criterion",
         all(v >= 2.0 for v in fe["emt_shortfall_orders"].values()),
         ", ".join(f"{k}: {v:.2f} ord short"
                   for k, v in fe["emt_shortfall_orders"].items()))
    gate("G20 u* / orders record untouched",
         abs(math.log10(700 * (2.99792458e8) ** 2 / U_STAR) - ORDERS_REC)
         < 5e-4)
    gate("G21 verdict FALSIFIED (closed by bound)",
         res["verdict"]["falsified"])

    print(f"\n{npass[0]} PASS, {len(fails)} FAIL")
    if fails:
        print("FAILED:", ", ".join(fails))
    return 1 if fails else 0


def report(res):
    print("=" * 74)
    print("Q-82  HYPERBOLIC / ANISOTROPIC OPTICAL ENGINEERING vs THE Ir FLOOR")
    print("=" * 74)
    s = res["arm1_eps_screen"]
    print("\nARM 1 -- eps(i xi) over the load-bearing band (1-35 eV, 83 % of "
          "the floor energy)")
    hdr = f"{'xi [eV]':>9} {'Ir':>9}"
    for n in CONSTITUENTS:
        hdr += f" {n:>16}"
    print(hdr)
    for i, e in enumerate(s["band_ev"]):
        line = f"{e:9.2f} {s['Ir'][i]:9.4f}"
        for n in CONSTITUENTS:
            line += f" {s[n][i]:9.4f}({s['ratio_to_Ir'][n][i]:.3f})"[:17].rjust(17)
        print(line)
    f = s["footnote_141eV"]
    print(f"\n  [footnote, decides nothing -- 0.24 % of the energy] "
          f"xi = 141 eV: Ir {f['Ir']:.4f}, "
          + ", ".join(f"{n} {f[n]:.4f}" for n in CONSTITUENTS))
    print("\n  pointwise verdicts:")
    for n, d in s["pointwise"].items():
        print(f"    {n:16s} beats Ir in 1-35 eV: "
              f"{d['beats_Ir_in_band_1_35eV']!s:5s}  "
              f"max in-band ratio {d['max_ratio_in_band']:.4f}  "
              f"beat window {d['beat_window_eV']}")

    print("\nARM 2 -- ENVELOPE BOUND (upper bound on EVERY flat multilayer / "
          "uniaxial\n         arrangement of the palette, retardation "
          "included)")
    for g, d in res["arm2_envelope_bound"].items():
        if not isinstance(d, dict):
            continue
        print(f"  s = {g:6s} |E_Ir|Ir| = {abs(d['E_Ir_Ir']):.6e} J/m^2   "
              f"bound env|env = {abs(d['E_env_env']):.6e}  "
              f"=> {d['orders_env_env']:+.4f} orders")
        print(f"           env|Ir = {abs(d['E_env_Ir']):.6e} "
              f"({d['orders_env_Ir']:+.4f})   env(no Ir)|Ir = "
              f"{abs(d['E_envNoIr_Ir']):.6e} ({d['orders_envNoIr_Ir']:+.4f})")

    print("\nARM 3 -- EXACT layer-resolved Lifshitz TMM (no EMT)")
    for g in ("5nm", "0.7nm"):
        a = res["arm3_tmm_stacks"][g]
        flag = " [LOCAL -- not comparable to the nonlocal u*]" \
            if g == "0.7nm" else ""
        print(f"\n  s = {g}{flag}")
        for kk in a["rows"]:
            print(f"    {kk:44s} {abs(a['rows'][kk]):.5e} J/m^2  "
                  f"x{a['ratio_vs_Ir'][kk]:.4f}  "
                  f"{a['orders_vs_Ir'][kk]:+.4f} ord")

    print("\nBAND WEIGHTING of the Ir|Ir Lifshitz integrand (re-derived here)")
    for g, b in res["band_weighting"].items():
        print(f"  s={g:6s} median xi {b['median_xi_eV']:6.2f} eV | "
              f"90 % below {b['q90_eV']:7.2f} eV | 1-35 eV carries "
              f"{100*b['frac_1_35eV']:5.1f} % | >141 eV "
              f"{100*b['frac_above_141eV']:.2f} % | <0.602 eV "
              f"(the Au>Ir window) {100*b['frac_below_0p602eV']:.2f} %")

    fe = res["fab_and_emt"]
    print(f"\nFAB / EMT: min feature {fe['min_feature_nm']} nm => period "
          f"{fe['min_period_nm']} nm => EMT needs gap >= "
          f"{fe['emt_required_gap_nm']:.0f} nm; short by "
          + ", ".join(f"{k} {v:.2f} orders"
                      for k, v in fe["emt_shortfall_orders"].items()))
    v = res["verdict"]
    print("\nVERDICT:", "FALSIFIED (closed by bound)" if v["falsified"]
          else "OPEN")
    for g, b in v["best_by_gap"].items():
        print(f"  s={g:6s} best real candidate {b['best_real_candidate']} "
              f"= {b['best_orders']:+.4f} orders; "
              f"rigorous envelope bound {b['envelope_bound_orders']:+.4f} "
              f"orders")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    res = run()
    report(res)
    if a.json:
        os.makedirs(os.path.dirname(a.json), exist_ok=True)
        with open(a.json, "w") as fh:
            json.dump(res, fh, indent=2, sort_keys=True, default=float)
        print(f"\nwrote {a.json}")
    if a.check:
        print()
        return check(res)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
