#!/usr/bin/env python3
"""N8 — the volumetric number of record at the tunneling floor (Ir/vacuum stacks).

Chains three earlier N-series results into one J/m^3 number:

  * N2 (2026-08-06-volumetric-stack.md) — the metric and its conventions:
    a macroscopic volume is tiled by periods [plate(t) | vacuum(s)]; the
    per-period energy per area of the INFINITE periodic stack is the
    "bring one more plate in from infinity" energy, evaluated exactly by a
    two-sided TMM (through-film coupling to all deeper plates included),

        u(s,t) = |E_add(s,t)| / (s + t)      [J/m^3]
        phi(s,t) = E_add / E_flat,bulk(s)    [per-gap degradation <= 1]

    and t* = argmax_t u.  N2's answer for Drude Au: t*/s ~ 0.5.
  * N3 (nonlocal-floor.md) — the SRM/hydrodynamic nonlocal correction,
    carried here as its own exact currency: a rigid reflection-plane
    recession delta per surface.  In a STACK the plane recedes into the
    film from BOTH sides, so the period is preserved:
        s_eff = s + 2 delta,   t_eff = t - 2 delta.
  * N3b (tunneling-floor.md) — the QCM junction medium (Esteban et al.
    2012) with WKB transmission tau(s) = exp(-2 kappa_t s).  Applied here
    NOT as a multiplicative half-space factor but exactly: the junction
    medium fills EVERY gap of the stack inside the TMM.

Material: iridium, the Q-2/Ir-audit palette winner (audit-grade eps(i xi),
identical to `lifshitz_ref.EPS["Ir"]` and pinned against it when that Q-9
registry entry is present; reproduces the audit's 4.129e-4 J/m^2 at 5 nm).
Au is carried alongside only as the N2 regression pin.

Everything is a STATIC T = 0 equilibrium Casimir number.  No sampling
time, no QI claim (F3): u is a static energy density, quoted as such.

Usage
-----
    python scripts/t1_floor_volumetric.py --check     # pin battery (~1 min)
    python scripts/t1_floor_volumetric.py --table     # u(s,t) grid + t*
    python scripts/t1_floor_volumetric.py --record    # 3 numbers of record
    python scripts/t1_floor_volumetric.py --dparam --json   # P2 d-param floor
    python scripts/t1_floor_volumetric.py --record --rp-mode rigid  # legacy
    python scripts/t1_floor_volumetric.py --all --json

Reflection-plane systematic (P2, 2026-08-29): the DEFAULT is now the
material-aware Ir d-parameter correction, driven by the per-xi d_perp,Ir(i xi)
curves of the P2/Q-39 extension; `--rp-mode rigid` restores the legacy
+-0.1 nm proxy for comparison.  See the RP_MODE_DEFAULT block below.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import optimize

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_multilayer import _fresnel                            # noqa: E402
from lifshitz_ref import (                                          # noqa: E402
    EPS, lifshitz_E_per_A, lifshitz_E_per_A_srm, pec)
from t1_nonlocal_floor import kappa_tunnel, tau_tunnel              # noqa: E402
from t1_volumetric_stack import e_add as e_add_au_n2                # noqa: E402

HBAR, C_LIGHT = 1.0546e-34, 2.998e8
NM = 1e-9
M_PERIODS = 24          # stack truncation (P4-gated against M=48)
N_QUAD = 64             # GL nodes per axis (P5-gated against n=96)

# --- Ir material model (model of record) -----------------------------------
# Drude + 4-oscillator fit to the KK transform of primary measured optical
# data (Schmitt 2022 + Hass 1967 + Windt 1988 + Henke 1993), audit-grade per
# the 2026-08-06 Ir promotion audit; derivation in scripts/t1_ir_eps_ixi.py.
# Constants are the 6 s.f. MATERIAL_BLOCKS["Ir"] values, i.e. IDENTICAL to
# lifshitz_ref.EPS["Ir"] (Q-9).  They are duplicated here -- with provenance,
# the same way t1_nonlocal_floor.py carries the Task-A Au KK constants --
# so this script runs whether or not the Q-9 registry edit has landed, and
# pin P0 asserts bit-equality against the registry whenever it is present.
IR_WP, IR_G = 1.36301e16, 3.39944e14                      # rad/s
IR_C = (55.6627, 17.067, 2.05994, 0.218806)
IR_W = (1.03892e15, 4.14677e15, 2.12911e16, 1.10776e17)   # rad/s


def eps_ir(xi):
    """Ir eps(i xi), xi in rad/s (model of record)."""
    xi = np.asarray(xi, dtype=float)
    out = 1 + IR_WP ** 2 / (xi * (xi + IR_G))
    for c, w in zip(IR_C, IR_W):
        out = out + c / (1 + (xi / w) ** 2)
    return out


# The oscillators are the BOUND (interband) part and stay local in the
# hydrodynamic picture -- only the free-carrier term gets eps_L(K).  Same
# split as t1_nonlocal_floor's Au KK baseline.


def eps_ir_bound(xi):
    """Bound-electron (interband) background of the Ir fit -- local."""
    xi = np.asarray(xi, dtype=float)
    out = np.ones_like(xi)
    for c, w in zip(IR_C, IR_W):
        out = out + c / (1.0 + (xi / w) ** 2)
    return out


# Ir hydrodynamic beta.  No published Ir Fermi velocity or hydrodynamic beta
# exists (same class of gap as the missing Ir Hamaker constant in the Ir
# promotion audit), so v_F is taken free-electron-consistent with the FITTED
# Drude plasma frequency: n = eps0 m_e wp^2/e^2, k_F = (3 pi^2 n)^(1/3),
# v_F = hbar k_F/m_e (Ashcroft & Mermin ch. 2).  Gives 1.39e6 m/s -- within
# 1% of Au's 1.40e6, and beta enters u only at the 0.1-2% level (--check
# prints the sensitivity), so the missing datum is not load-bearing.
EPS0, M_E, E_CH = 8.8542e-12, 9.109e-31, 1.602e-19
N_FREE_IR = EPS0 * M_E * IR_WP ** 2 / E_CH ** 2
V_F_IR = HBAR * (3 * np.pi ** 2 * N_FREE_IR) ** (1 / 3) / M_E
BETA_IR = np.sqrt(3.0 / 5.0) * V_F_IR

# Ir work function: Michaelson, J. Appl. Phys. 48, 4729 (1977), Table III --
# polycrystalline preferred value 5.27 eV; faces 5.00 (210) / 5.42 (110) /
# 5.67 (100) / 5.76 (111).  N3b used Au's 5.10 eV (same table).
W_IR_EV = 5.27
W_IR_BRACKET = (5.00, 5.76)

# Ir lattice: fcc a = 3.8390 A -> (111) interlayer spacing a/sqrt(3) =
# 0.2217 nm, nearest-neighbour distance a/sqrt(2) = 0.2715 nm.
D_ML_IR_NM = 0.2217
D_ATOM_IR_NM = 0.2715
T_CONTINUITY_NM = 3 * D_ML_IR_NM        # 3 ML = 0.665 nm continuity floor

# Adhesion anchor for Ir (class-level literature estimate): gamma_Ir ~
# 2.6-3.1 J/m^2 (Tyson & Miller, Surf. Sci. 62, 267 (1977) liquid-surface
# extrapolation; Vitos et al., Surf. Sci. 411, 186 (1998) FCD-DFT) vs
# gamma_Au ~ 1.2-1.5 in the same tabulations -- i.e. 2 gamma_Ir ~ 5.2-6.2
# J/m^2, about 2x N3b's Au anchor (2.4-3.0).
TWO_GAMMA_IR = (5.2, 6.2)

FAB_MIN_FEATURE_NM = 5.0
S_ROWS_NM = [0.7, 1.0, 2.5, 5.0]
T_GRID_NM = [0.25, 0.35, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0,
             5.0, 7.0, 10.0, 15.0, 20.0, 30.0, 50.0]
VARIANTS = {"cond_wkb": dict(mode="wkb", variant="conductance"),
            "dens_wkb": dict(mode="wkb", variant="density"),
            "cond_mid": dict(mode="midgap", variant="conductance")}
# Junction-medium scattering rate.  N3b's convention was gamma_t = the plate
# metal's own Drude gamma; for Ir the FITTED gamma is a film value
# (0.224 eV, film-scattering-inflated -- Ir audit V1b) and the bulk-resistivity
# value is 0.051 eV.  gamma_t enters only as gamma_t/tau, and SMALLER gamma_t
# shorts harder, so the maximin ("worst variant") accounting of N3b is taken
# over BOTH tunneling parametrizations AND this bracket, with Au's gamma
# (5.32e13, N3b's own value) carried as a pessimistic external anchor.
HBAR_EVS = 6.582119569e-16
GAMMA_T_BRACKET = {"film": IR_G, "bulk": 0.0510 / HBAR_EVS, "au_anchor": 5.32e13}
OUT_JSON = ROOT / "data" / "artifacts" / "n8" / "t1_floor_volumetric.json"

# --- reflection-plane systematic: rigid proxy vs material-aware d-parameters -
# HISTORY.  N8 §7.2 charged the "where exactly is the mirror surface" error bar
# as a RIGID +-0.1 nm/surface displacement -- a material-blind proxy, chosen
# before any Ir surface-response number existed.  P2 (2026-08-25-feibelman-ir)
# then built the Feibelman d-parameter machinery, Q-39 turned it into a palette
# bound (|d_perp| <= 1 A on every palette material), and the P2/Q-39 extension
# of 2026-08-29 (report 2026-08-29-p2-ir-dparam.md, artifact
# data/artifacts/q39/ir_dperp_per_xi.json) computed d_perp,Ir(i xi) FREQUENCY BY
# FREQUENCY on the 1-35 eV band that carries 83.0 % of the floor's energy, by
# four independent routes driven by iridium's own tabulated eps(i xi).
#
# This module now charges that systematic materially.  Currency: the per-surface
# EQUIVALENT RIGID SHIFT delta_eq(model, s) -- the single frequency-independent
# plane displacement that reproduces the same |E_flat,Ir(s)| as the full per-xi
# d_perp(i xi) curve (t1_feibelman_ir.equiv_rigid_shift on E_flat_dpar).  It is
# an exact energy-matched reduction of the per-xi physics for the flat pair,
# computed LIVE here and pinned bit-for-bit against the committed Q-39 artifact
# (pin P12).  Sign convention is the repo's: shift > 0 = plane recedes into the
# bulk = s_eff larger = |E| DOWN = the floor gets WORSE; shift = -<w>*d_perp,
# with <w> ~ 0.825 the TM weight (Q-39 pin Q2).
#
# Two readings of a d-parameter, both carried, both reported:
#   * ABSOLUTE  -- delta_eq is the total plane displacement, bulk nonlocality
#     included.  It REPLACES the N3 SRM shift rather than adding to it; that
#     this is legitimate is not assumed but measured: M4 (the SRM-extracted
#     row) lands on srm_shift_nm(0.7) to +8.3 %, so the record path already
#     charges the M4 row and nothing is double-counted.  This reading gives the
#     signed best estimate of where the floor actually sits.
#   * CENTRED   -- delta_eq is an error bar about the record plane
#     (delta_SRM +- delta_eq), which is P2's n8_regression convention and the
#     one the theorist report's band table uses.  This reading gives the band.
# The default `dparam` mode reports both; `rigid` reproduces the old proxy.
RP_MODE_DEFAULT = "dparam"
RP_RIGID_NM = 0.1                       # legacy N8 §7.2 proxy amplitude
DPARAM_ARTIFACT = ROOT / "data" / "artifacts" / "q39" / "ir_dperp_per_xi.json"
# The material-informed set.  M5 (unscreened Persson-Zaremba jellium) is
# EXCLUDED from the envelope and carried separately: it is the only spill-OUT
# row, i.e. the only one that makes |E| go UP, and every screened estimate plus
# both published Ag facets contradict it.  It is a sign-risk marker, never a
# lever (F3).
DPARAM_ENVELOPE_MODELS = ("M1_lra_jellium_1A", "M2_lra_epsb_1A",
                          "M3_hdm_native", "M4_srm_tabeps")
DPARAM_BEST_MODEL = "M2_lra_epsb_1A"      # LRA + Ir's own measured eps_b(i xi)
DPARAM_SIGNRISK_MODEL = "M5_pz_unscreened"
# Q-39's palette bound for Ir at |d_perp| = 1 A (data/artifacts/q39/
# d_parameter_palette.json -> falsifier.per_material.Ir.dpar_const_0.1).
Q39_IR_PALETTE_SHIFT_NM = 0.08422939092322292


def VAC(xi):
    return 1.0 + 0.0 * np.asarray(xi, dtype=float)


# --- gap-medium (junction) dielectric -------------------------------------
def eps_junction(tau: float, variant: str = "conductance",
                 wp: float = IR_WP, gamma_t: float = IR_G,
                 bound: bool = False):
    """QCM junction medium of N3b, as an eps(i xi) callable.

    'conductance' (pessimistic): 1 + wp^2/(xi(xi + gamma/tau))
    'density'     (optimistic):  1 + wp^2 tau/(xi(xi + gamma))
    tau = 0 returns vacuum exactly.

    bound=True adds the plate's BOUND (interband) background, which is not
    physical for a barrier containing no Ir ions -- it exists only so the
    tau -> 1 limit reproduces the plate material exactly and the contact
    pin (P9) can test the TMM algebra.  All physics rows use bound=False."""
    if tau == 0.0 and not bound:
        return VAC
    base = eps_ir_bound if bound else (lambda xi: 1.0 + 0.0 * np.asarray(xi, float))
    if variant == "conductance":
        return lambda xi: base(xi) + wp ** 2 / (xi * (xi + gamma_t / tau))
    return lambda xi: base(xi) + wp ** 2 * tau / (xi * (xi + gamma_t))


# --- two-sided TMM with an arbitrary gap medium ---------------------------
def _stack_r(eps_seq, kap_seq, thick):
    """Reduced (r_TM, r_TE) of gap medium -> layered stack, bottom-up Airy.

    eps_seq/kap_seq: [gap] + layers + [substrate]; thick: per layer."""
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


def lifshitz_twosided_gap(d_m, eps_gap, layers_up, eps_up_sub,
                          layers_lo, eps_lo_sub, n_xi=N_QUAD, n_k=N_QUAD):
    """upper sub | layers_up | gap medium (thickness d) | layers_lo | lower sub.

    Both layer lists are ordered starting AT the gap.  eps_gap = VAC and
    empty upper list reduce to lifshitz_nlayer_E_per_A (pins P2/P3)."""
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C_LIGHT / (2 * d_m)) * u / (1 - u)
    dxi = (C_LIGHT / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    total = 0.0
    for x, dx in zip(xi, dxi):
        kap = x / C_LIGHT + kap_extra          # vacuum kappa (integration var)
        e_gap = float(eps_gap(x))
        kap_gap = np.sqrt(kap ** 2 + (e_gap - 1.0) * (x / C_LIGHT) ** 2)

        def seqs(layers, sub):
            eps_seq = [e_gap] + [float(fn(x)) for fn, _ in layers] + [float(sub(x))]
            kap_seq = [kap_gap] + [
                np.sqrt(kap ** 2 + (e - 1.0) * (x / C_LIGHT) ** 2)
                for e in eps_seq[1:]]
            return eps_seq, kap_seq, [t for _, t in layers]

        r_up = _stack_r(*seqs(layers_up, eps_up_sub))
        r_lo = _stack_r(*seqs(layers_lo, eps_lo_sub))
        ex = np.exp(-2.0 * kap_gap * d_m)
        integ = (np.log1p(-r_up[0] * r_lo[0] * ex)
                 + np.log1p(-r_up[1] * r_lo[1] * ex))
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def e_add(s_nm, t_nm, eps_plate=None, eps_gap=VAC, m=M_PERIODS, n=N_QUAD,
          s_eff_nm=None, t_eff_nm=None):
    """Per-period E/A of the infinite [plate(t) | gap(s)] stack (N2 E_add).

    s_eff/t_eff are the OPTICAL thicknesses (reflection-plane corrected);
    the physical period s+t is the caller's business."""
    eps_plate = eps_ir if eps_plate is None else eps_plate
    se = s_nm if s_eff_nm is None else s_eff_nm
    te = t_nm if t_eff_nm is None else t_eff_nm
    lower = []
    for _ in range(m):
        lower.append((eps_plate, te * NM))
        lower.append((eps_gap, se * NM))
    return lifshitz_twosided_gap(se * NM, eps_gap,
                                [(eps_plate, te * NM)], VAC,
                                lower, eps_plate, n_xi=n, n_k=n)


def e_flat_bulk(s_nm, eps_plate=None, eps_gap=VAC, n=N_QUAD, s_eff_nm=None):
    eps_plate = eps_ir if eps_plate is None else eps_plate
    se = s_nm if s_eff_nm is None else s_eff_nm
    return lifshitz_twosided_gap(se * NM, eps_gap, [], eps_plate,
                                 [], eps_plate, n_xi=n, n_k=n)


# --- N3 nonlocal correction, as a rigid reflection-plane shift ------------
def E_srm_ir(s_nm, beta=BETA_IR):
    return abs(lifshitz_E_per_A_srm(s_nm * NM, wp=IR_WP, g=IR_G, beta=beta,
                                    eps_b_fn=eps_ir_bound))


def E_local_ir(s_nm):
    return abs(lifshitz_E_per_A(s_nm * NM, eps_ir))


def srm_shift_nm(s_nm, beta=BETA_IR):
    """Per-surface rigid shift delta with E_local(s + 2 delta) = E_SRM(s)."""
    target = E_srm_ir(s_nm, beta)
    f = lambda d: E_local_ir(s_nm + 2 * d) - target          # noqa: E731
    return optimize.brentq(f, -0.05, 0.5, xtol=1e-6)


# --- the corrected u ------------------------------------------------------
def u_of(s_nm, t_nm, eps_plate=None, tun=None, srm=True, m=M_PERIODS,
         n=N_QUAD, W_eV=W_IR_EV, gamma_t=IR_G, beta=BETA_IR):
    """u(s,t) in J/m^3 with the N3 (srm) and N3b (tun) corrections.

    tun: None | dict(mode=..., variant=...) | 'worst' (min |E| over VARIANTS).
    Returns (u, E_add, extras)."""
    delta = srm_shift_nm(s_nm, beta) if srm else 0.0
    se, te = s_nm + 2 * delta, t_nm - 2 * delta
    if te <= 0:
        raise ValueError(f"reflection-plane shift eats the film: t={t_nm}")

    def one(kw, gt=gamma_t):
        tau = tau_tunnel(se * NM, W_eV, kw["mode"]) if kw else 0.0
        eg = eps_junction(tau, kw["variant"], IR_WP, gt) if kw else VAC
        return e_add(s_nm, t_nm, eps_plate, eg, m, n, se, te), tau

    if tun == "worst":
        # maximin over tunneling parametrization x gamma_t bracket
        res = {f"{k}/{gl}": one(kw, gt)
               for k, kw in VARIANTS.items()
               for gl, gt in GAMMA_T_BRACKET.items()}
        name = min(res, key=lambda k: abs(res[k][0]))
        E, tau = res[name]
        extras = {"variant": name, "tau": tau,
                  "per_variant": {k: v[0] for k, v in res.items()}}
    else:
        E, tau = one(tun)
        extras = {"variant": (tun or {}).get("variant", "none"), "tau": tau}
    extras.update(delta_nm=delta, s_eff_nm=se, t_eff_nm=te)
    return abs(E) / ((s_nm + t_nm) * NM), E, extras


def t_star(s_nm, t_lo=None, t_hi=None, **kw):
    """argmax_t u(s,t) by golden-section search in log t (+ grid bracket)."""
    t_lo = 0.15 if t_lo is None else t_lo
    t_hi = 20.0 if t_hi is None else t_hi
    grid = [t for t in np.geomspace(t_lo, t_hi, 12)]
    vals = [u_of(s_nm, t, **kw)[0] for t in grid]
    i = int(np.argmax(vals))
    a = grid[max(0, i - 1)]
    b = grid[min(len(grid) - 1, i + 1)]
    f = lambda lt: -u_of(s_nm, float(np.exp(lt)), **kw)[0]    # noqa: E731
    r = optimize.minimize_scalar(f, bracket=None,
                                 bounds=(np.log(a), np.log(b)),
                                 method="bounded",
                                 options={"xatol": 1e-3})
    t_opt = float(np.exp(r.x))
    return t_opt, -float(r.fun)


# =========================================================================
# reflection-plane systematic (rigid proxy | material-aware d-parameters)
# =========================================================================
def orders_below_700(u):
    """log10 of the gap between u (J/m^3) and the 700 kg/m^3 ship target."""
    return float(np.log10(700.0 / (u / C_LIGHT ** 2)))


def u_at_shift(s_nm, t_nm, shift_nm, tun=None, n=N_QUAD, m=M_PERIODS,
               gap_only=False):
    """u(s,t) with the reflection plane at an ARBITRARY per-surface shift.

    `shift_nm` is ABSOLUTE: it replaces (not augments) the N3 SRM shift, so
    u_at_shift(s, t, srm_shift_nm(s), tun='worst') reproduces
    u_of(s, t, tun='worst', srm=True) bit-for-bit -- pin P11.  Period-preserving
    by default (s_eff = s + 2*shift, t_eff = t - 2*shift, physical period
    s + t unchanged); gap_only=True moves the gap without giving the film back.
    Tunneling, when requested, is the SAME maximin as u_of (3 variants x 3
    gamma_t rungs) and is re-evaluated at s_eff, so a receding plane correctly
    relaxes the junction as well as weakening the optics."""
    se = s_nm + 2 * shift_nm
    te = t_nm if gap_only else t_nm - 2 * shift_nm
    if se <= 0.05 or te <= 0.05:
        raise ValueError(f"shift {shift_nm} nm is not admissible at "
                         f"s={s_nm}, t={t_nm}")
    period = (se + t_nm) if gap_only else (s_nm + t_nm)
    if tun == "worst":
        vals = []
        for kw in VARIANTS.values():
            tau = tau_tunnel(se * NM, W_IR_EV, kw["mode"])
            for gt in GAMMA_T_BRACKET.values():
                eg = eps_junction(tau, kw["variant"], IR_WP, gt)
                vals.append(abs(e_add(s_nm, t_nm, None, eg, m, n, se, te)))
        E = min(vals)
    elif tun:
        tau = tau_tunnel(se * NM, W_IR_EV, tun["mode"])
        E = abs(e_add(s_nm, t_nm, None,
                      eps_junction(tau, tun["variant"]), m, n, se, te))
    else:
        E = abs(e_add(s_nm, t_nm, None, VAC, m, n, se, te))
    return abs(E) / (period * NM)


def t_star_at_shift(s_nm, shift_nm, tun=None, n=N_QUAD,
                    t_lo=0.15, t_hi=5.0):
    """argmax_t u_at_shift(s, t, shift) -- t* re-optimised at a fixed plane."""
    grid = list(np.geomspace(t_lo, t_hi, 12))
    vals = [u_at_shift(s_nm, t, shift_nm, tun, n) for t in grid]
    i = int(np.argmax(vals))
    a = grid[max(0, i - 1)]
    b = grid[min(len(grid) - 1, i + 1)]
    f = lambda lt: -u_at_shift(s_nm, float(np.exp(lt)), shift_nm, tun, n)  # noqa
    r = optimize.minimize_scalar(f, bounds=(np.log(a), np.log(b)),
                                 method="bounded", options={"xatol": 1e-3})
    return float(np.exp(r.x)), -float(r.fun)


def _dparam_model_set():
    """The per-xi d_perp,Ir(i xi) model callables of the P2/Q-39 extension.

    Imported lazily: scripts/t1_q39_dparam_palette.py imports THIS module, so a
    top-level import would be circular.  Returns None (with a warning) if the
    d-parameter stack is unavailable, in which case callers fall back to the
    rigid proxy."""
    try:
        from t1_q39_dparam_palette import ir_dperp_models       # noqa: E402
        from t1_feibelman_ir import (                           # noqa: E402
            E_flat_dpar, equiv_rigid_shift, zero)
    except Exception as exc:                                    # pragma: no cover
        print(f"  [warn] d-parameter stack unavailable ({exc}); "
              f"falling back to the rigid +-{RP_RIGID_NM} nm proxy")
        return None
    return ir_dperp_models(), E_flat_dpar, equiv_rigid_shift, zero


def dperp_equiv_shifts_nm(s_nm, source="auto"):
    """delta_eq(model) [nm/surface] at gap s, from the per-xi Ir d_perp(i xi).

    source: 'live'     -- energy-match E_flat_dpar(per-xi curve) against
                          E_flat_rigid, exactly as the Q-39 artifact does;
            'artifact' -- read data/artifacts/q39/ir_dperp_per_xi.json
                          (only the four gaps it tabulates);
            'auto'     -- live, falling back to the artifact.
    Returns {model: {shift_nm, dperp_eff_nm, ratio, provenance, screened}}
    or None if neither source is available."""
    art = None
    if DPARAM_ARTIFACT.exists():
        try:
            art = json.loads(DPARAM_ARTIFACT.read_text())["energies"].get(
                f"{s_nm:g}")
        except Exception:                                       # pragma: no cover
            art = None
    if source != "artifact":
        got = _dparam_model_set()
        if got is not None:
            models, E_flat_dpar, equiv_rigid_shift, zero = got
            out = {}
            e0 = E_flat_dpar(s_nm, eps_ir, zero, zero)
            for name, (fn, prov) in models.items():
                e = E_flat_dpar(s_nm, eps_ir, fn, zero)
                out[name] = dict(
                    shift_nm=float(equiv_rigid_shift(s_nm, e, eps_ir)),
                    E_flat=float(e), ratio=float(e / e0), provenance=prov,
                    screened=(name != DPARAM_SIGNRISK_MODEL), source="live")
            return out
        if source == "live":
            return None
    if art is None:
        return None
    out = {}
    for name, row in art["models"].items():
        if not name.startswith("M"):
            continue
        out[name] = dict(shift_nm=float(row["equiv_rigid_shift_nm"]),
                         E_flat=float(row["E"]), ratio=float(row["ratio"]),
                         provenance=row["provenance"],
                         screened=(name != DPARAM_SIGNRISK_MODEL),
                         source="artifact")
    return out


def reflection_plane_systematic(s_nm, t_nm, tun=None, n=N_QUAD,
                                mode=RP_MODE_DEFAULT, u_central=None):
    """The reflection-plane error bar on u(s,t), rigid proxy or material-aware.

    mode='rigid'  -- the legacy N8 §7.2 proxy: plane at +-RP_RIGID_NM about the
                     record plane (delta_SRM), period-preserving.
    mode='dparam' -- material-aware (DEFAULT).  Charges the per-xi Ir
                     d_perp(i xi) curves of the P2/Q-39 extension in two
                     readings (see the module header):
                       band     = delta_SRM +- max|delta_eq| over the screened
                                  material-informed set (the honest envelope);
                       best     = delta_SRM +- delta_eq(M2), the report's
                                  recommended dispersive width;
                       absolute = u at delta_eq itself, i.e. the SIGNED best
                                  estimate of where the floor sits.
    Every row is u recomputed from scratch through the same TMM + tunneling
    maximin, never a scaling of u_central."""
    dsrm = srm_shift_nm(s_nm)
    if u_central is None:
        u_central = u_at_shift(s_nm, t_nm, dsrm, tun, n)
    out = {"mode": mode, "s_nm": s_nm, "t_nm": t_nm,
           "delta_srm_nm": dsrm, "u_central_J_m3": u_central,
           "orders_central": orders_below_700(u_central)}

    def row(shift):
        u = u_at_shift(s_nm, t_nm, shift, tun, n)
        return dict(shift_nm=float(shift), u_J_m3=float(u),
                    orders=orders_below_700(u), ratio_to_central=u / u_central,
                    d_orders=orders_below_700(u) - out["orders_central"])

    # legacy rigid proxy, always computed so the comparison is on record
    rigid = {"amplitude_nm": RP_RIGID_NM,
             "plane_into_bulk": row(dsrm + RP_RIGID_NM),     # |E| down
             "plane_into_gap": row(dsrm - RP_RIGID_NM)}      # |E| up
    rigid["orders_band"] = [rigid["plane_into_gap"]["orders"],
                            rigid["plane_into_bulk"]["orders"]]
    rigid["half_width_orders"] = 0.5 * (rigid["plane_into_bulk"]["orders"]
                                        - rigid["plane_into_gap"]["orders"])
    out["rigid"] = rigid

    if mode != "dparam":
        out["governing"] = {"source": "rigid +-%g nm proxy" % RP_RIGID_NM,
                            "orders_band": rigid["orders_band"],
                            "half_width_orders": rigid["half_width_orders"],
                            "orders_central": out["orders_central"]}
        return out

    shifts = dperp_equiv_shifts_nm(s_nm)
    if shifts is None:                                          # pragma: no cover
        out["mode"] = "rigid (dparam unavailable)"
        out["governing"] = {"source": "rigid fallback",
                            "orders_band": rigid["orders_band"],
                            "half_width_orders": rigid["half_width_orders"],
                            "orders_central": out["orders_central"]}
        return out

    models = {}
    for name, info in shifts.items():
        r = row(info["shift_nm"])                # ABSOLUTE reading
        r.update(provenance=info["provenance"], screened=info["screened"],
                 source=info["source"], flat_ratio=info["ratio"])
        models[name] = r
    out["models_absolute"] = models

    env = max(abs(models[k]["shift_nm"]) for k in DPARAM_ENVELOPE_MODELS
              if k in models)
    env_model = max((k for k in DPARAM_ENVELOPE_MODELS if k in models),
                    key=lambda k: abs(models[k]["shift_nm"]))
    best = abs(models[DPARAM_BEST_MODEL]["shift_nm"])

    def centred(amp):
        lo, hi = row(dsrm + amp), row(dsrm - amp)   # into bulk / into gap
        return {"amplitude_nm": float(amp), "plane_into_bulk": lo,
                "plane_into_gap": hi,
                "orders_band": [hi["orders"], lo["orders"]],
                "half_width_orders": 0.5 * (lo["orders"] - hi["orders"])}

    out["dparam_envelope"] = centred(env)
    out["dparam_envelope"]["driving_model"] = env_model
    out["dparam_best"] = centred(best)
    out["dparam_best"]["driving_model"] = DPARAM_BEST_MODEL
    out["dparam_signrisk"] = {
        "model": DPARAM_SIGNRISK_MODEL,
        "shift_nm": models[DPARAM_SIGNRISK_MODEL]["shift_nm"],
        "orders_absolute": models[DPARAM_SIGNRISK_MODEL]["orders"],
        "d_orders": models[DPARAM_SIGNRISK_MODEL]["d_orders"],
        "note": "spill-OUT: the only row that RAISES |E|.  Unscreened jellium "
                "(r_s = 3.02); every screened estimate and both published Ag "
                "facets contradict it.  Sign risk, NOT headroom (F3)."}
    scr = [k for k in models if models[k]["screened"]]
    out["signed_best_estimate"] = {
        "model": DPARAM_BEST_MODEL,
        "shift_nm": models[DPARAM_BEST_MODEL]["shift_nm"],
        "u_J_m3": models[DPARAM_BEST_MODEL]["u_J_m3"],
        "orders": models[DPARAM_BEST_MODEL]["orders"],
        "d_orders_vs_record": models[DPARAM_BEST_MODEL]["d_orders"],
        "screened_orders_range": [min(models[k]["orders"] for k in scr),
                                  max(models[k]["orders"] for k in scr)],
        "note": "ABSOLUTE reading: delta_eq replaces the SRM shift.  All four "
                "screened models are spill-IN, so the signed estimate can only "
                "move the floor DEEPER (worse) than the record."}
    out["palette_check"] = {
        "q39_ir_bound_nm": Q39_IR_PALETTE_SHIFT_NM,
        "max_material_shift_nm": float(max(abs(v["shift_nm"])
                                           for v in models.values())),
        "inside_palette_bound": bool(max(abs(v["shift_nm"])
                                         for v in models.values())
                                     < Q39_IR_PALETTE_SHIFT_NM),
        "inside_rigid_proxy": bool(max(abs(v["shift_nm"])
                                       for v in models.values())
                                   < RP_RIGID_NM)}
    out["governing"] = {
        "source": f"d-parameter envelope (+-{env:.5f} nm, {env_model})",
        "orders_band": out["dparam_envelope"]["orders_band"],
        "half_width_orders": out["dparam_envelope"]["half_width_orders"],
        "orders_central": out["orders_central"],
        "narrowing_vs_rigid": (rigid["half_width_orders"]
                               / out["dparam_envelope"]["half_width_orders"])}
    return out


# =========================================================================
# pin battery
# =========================================================================
def check(n=N_QUAD, verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b)
        good = dev < rtol
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e}  (dev {dev:.2e}, tol {rtol:g})")
        return good

    if verbose:
        print("P0: local Ir eps == lifshitz_ref.EPS['Ir'] registry (Q-9)")
    if "Ir" in EPS:
        xi = np.logspace(11, 19, 200)
        dev = float(np.max(np.abs(eps_ir(xi) / EPS["Ir"](xi) - 1.0)))
        good = dev == 0.0
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] max rel dev over "
                  f"xi in [1e11, 1e19]: {dev:.1e} (want bit-equal)")
    elif verbose:
        print("  [skip] registry has no 'Ir' entry (Q-9 not landed); using "
              "the local copy, provenance in the header")

    if verbose:
        print("P1: Ir audit pin -- |E_flat,Ir(5 nm)| == 4.129e-4 J/m^2 (4 s.f.)")
    gate("ir-5nm-audit", E_local_ir(5.0), 4.129e-4, 3e-4)
    if verbose:
        print(f"     (ratio to PEC {E_local_ir(5.0) / abs(pec(5 * NM)):.4f}, "
              f"audit 0.119)")

    if verbose:
        print("P2: N2 regression -- Au stack s=5, t=2.7 reproduces u=1.912e4")
    e_n2 = e_add_au_n2(5, 2.7)
    e_mine = e_add(5, 2.7, EPS["Au"], VAC, M_PERIODS, n)
    gate("n2-two-sided-tmm", e_mine, e_n2, 1e-10)
    gate("n2-u-value", abs(e_mine) / (7.7 * NM), 1.912e4, 2e-3)

    if verbose:
        print("P3: gap medium with tau=0 == vacuum path (bit-exact)")
    a = e_add(1.0, 0.5, None, eps_junction(0.0), M_PERIODS, n)
    b = e_add(1.0, 0.5, None, VAC, M_PERIODS, n)
    gate("tau0-reduction", a, b, 1e-14)

    if verbose:
        print("P4: SRM beta=0 collapses to the local Ir eps (algebraic identity)")
    a = lifshitz_E_per_A_srm(5 * NM, wp=IR_WP, g=IR_G, beta=0.0,
                             eps_b_fn=eps_ir_bound)
    gate("srm-beta0", a, -E_local_ir(5.0), 1e-12)

    if verbose:
        print("P5: stack truncation M (s=0.7, t=0.35 -- worst coupling)")
    e24 = e_add(0.7, 0.35, None, VAC, 24, n)
    e48 = e_add(0.7, 0.35, None, VAC, 48, n)
    gate("M=24 vs M=48", e24, e48, 1e-5)

    if verbose:
        print("P6: quadrature n=64 vs n=96 (s=0.7, t=0.35)")
    gate("n=64 vs n=96", e_add(0.7, 0.35, None, VAC, M_PERIODS, 64),
         e_add(0.7, 0.35, None, VAC, M_PERIODS, 96), 2e-3)

    if verbose:
        print("P7: F3-static envelope gate |E_add| <= |E_flat,bulk-Ir(s)|*1.02")
    for s in S_ROWS_NM:
        cap = abs(e_flat_bulk(s, None, VAC, n)) * 1.02
        worst_t, worst = max(((t, abs(e_add(s, t, None, VAC, M_PERIODS, n)))
                              for t in (0.25, 0.5, 2.0, 10.0, 50.0)),
                             key=lambda p: p[1])
        good = worst <= cap
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] s={s}: max|E_add| "
                  f"{worst:.4e} (t={worst_t}) <= cap {cap:.4e}")

    if verbose:
        print("P8: tunneling only ever SUPPRESSES (monotone direction)")
    for s in (0.7, 1.0):
        base = abs(e_add(s, 0.5, None, VAC, M_PERIODS, n))
        for name, kw in VARIANTS.items():
            tau = tau_tunnel(s * NM, W_IR_EV, kw["mode"])
            e = abs(e_add(s, 0.5, None,
                          eps_junction(tau, kw["variant"]), M_PERIODS, n))
            good = e <= base * (1 + 1e-9)
            ok = ok and good
            if verbose:
                print(f"  [{'ok' if good else 'FAIL'}] s={s} {name}: "
                      f"{e / base:.6f} <= 1")

    if verbose:
        print("P9: contact limit -- gap filled with the plate material (tau=1,")
        print("    bound background included) kills the gap energy")
    e_contact = abs(e_add(0.7, 0.5, None,
                          eps_junction(1.0, "conductance", IR_WP, IR_G,
                                       bound=True), M_PERIODS, n))
    e_vac = abs(e_add(0.7, 0.5, None, VAC, M_PERIODS, n))
    good = e_contact / e_vac < 1e-3
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] contact ratio "
              f"{e_contact / e_vac:.3e} < 1e-3")

    if verbose:
        print("P10: SRM x tunneling cross-term bound (half-space, s=0.7 nm) --")
        print("     u_of factorizes nonlocality (rigid shift) from tunneling")
        print("     (exact TMM); the cross-term must be small or the")
        print("     factorization is illegitimate")
    from t1_nonlocal_floor import lifshitz_E_per_A_srm_gap
    worst_dev = 0.0
    for s in (1.0, 0.7):
        for kw in VARIANTS.values():
            for gt in GAMMA_T_BRACKET.values():
                tau = tau_tunnel(s * NM, W_IR_EV, kw["mode"])
                bs = abs(lifshitz_E_per_A_srm_gap(
                    s * NM, 0.0, wp=IR_WP, g=IR_G, beta=BETA_IR,
                    eps_b_fn=eps_ir_bound, gamma_t=gt,
                    variant=kw["variant"]))
                es = abs(lifshitz_E_per_A_srm_gap(
                    s * NM, tau, wp=IR_WP, g=IR_G, beta=BETA_IR,
                    eps_b_fn=eps_ir_bound, gamma_t=gt,
                    variant=kw["variant"]))
                bl = abs(e_flat_bulk(s, None, VAC, n))
                el = abs(e_flat_bulk(s, None,
                                     eps_junction(tau, kw["variant"], IR_WP,
                                                  gt), n))
                worst_dev = max(worst_dev, abs(es / bs - el / bl))
    good = worst_dev < 1e-2
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] worst |supp_SRM - supp_local| "
              f"= {worst_dev:.2e} < 1e-2 (one-sided: SRM optics suppress "
              f"MORE)")
        print(f"\n  beta sensitivity of u (s=0.7, t=0.35), v_F_Ir = "
              f"{V_F_IR:.3e} m/s:")
        for label, b in (("sqrt(1/3)vF", np.sqrt(1 / 3) * V_F_IR),
                         ("sqrt(3/5)vF", BETA_IR), ("1.0 vF", V_F_IR),
                         ("0.5 vF (d-band)", 0.5 * V_F_IR)):
            print(f"    {label:>16}: u = "
                  f"{u_of(0.7, 0.35, beta=b)[0]:.4e} J/m^3")

    # ---- d-parameter integration pins (P2, 2026-08-29) --------------------
    s_rec, t_rec = 0.7, 0.5202843282806653          # the record path
    if verbose:
        print("P11: u_at_shift(delta_SRM) == u_of(srm=True) (bit-exact) --")
        print("     the arbitrary-shift path IS the record path at the record")
        print("     plane, so the d-parameter band is not a different model")
    gate("shift-path-record", u_at_shift(s_rec, t_rec, srm_shift_nm(s_rec),
                                         "worst", n),
         u_of(s_rec, t_rec, tun="worst", srm=True, n=n)[0], 1e-14)

    shifts = dperp_equiv_shifts_nm(s_rec, source="live")
    art_ok = DPARAM_ARTIFACT.exists()
    if verbose:
        print("P12: live delta_eq(model) == committed Q-39 per-xi artifact")
    if shifts is None or not art_ok:
        if verbose:
            print("  [skip] d-parameter stack or Q-39 artifact unavailable")
    else:
        ref = dperp_equiv_shifts_nm(s_rec, source="artifact")
        worst = max(abs(shifts[k]["shift_nm"] - ref[k]["shift_nm"])
                    for k in shifts if k in ref)
        good = worst == 0.0
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] worst |live - artifact| = "
                  f"{worst:.1e} nm over {len(shifts)} models (want bit-equal)")

        if verbose:
            print("P13: F3 direction -- every SCREENED d-parameter model is")
            print("     spill-IN (shift > 0 => |E| DOWN); the one spill-OUT row")
            print("     is the unscreened jellium sign-risk marker, not a lever")
        u_rec = u_of(s_rec, t_rec, tun="worst", srm=True, n=n)[0]
        for name, info in shifts.items():
            u_m = u_at_shift(s_rec, t_rec, info["shift_nm"], "worst", n)
            if info["screened"]:
                good = (info["shift_nm"] > 0.0) and (u_m <= u_rec * (1 + 1e-9))
            else:
                good = (info["shift_nm"] < 0.0) and (u_m > u_rec)
            ok = ok and good
            if verbose:
                print(f"  [{'ok' if good else 'FAIL'}] {name:<22} "
                      f"delta_eq {info['shift_nm']:+.5f} nm  u/u* "
                      f"{u_m / u_rec:.4f}  "
                      f"{'spill-in' if info['shift_nm'] > 0 else 'SPILL-OUT'}")

        if verbose:
            print("P14: every material-aware shift is INSIDE the Q-39 Ir "
                  "palette")
            print("     bound (1 A) and inside the legacy rigid proxy")
        mx = max(abs(v["shift_nm"]) for v in shifts.values())
        good = mx < Q39_IR_PALETTE_SHIFT_NM < RP_RIGID_NM
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] max|delta_eq| = {mx:.5f} nm "
                  f"< Q-39 Ir bound {Q39_IR_PALETTE_SHIFT_NM:.5f} nm "
                  f"< rigid {RP_RIGID_NM} nm")
    return ok


# =========================================================================
# tables
# =========================================================================
def table(n=N_QUAD, json_out=None):
    out = {"rows": [], "t_star": {}}
    print(f"# Ir/vacuum periodic stack, u = |E_add|/(s+t); M={M_PERIODS}, "
          f"n={n}; SRM (N3) + tunneling (N3b, worst variant) applied")
    print(f"# Ir: wp={IR_WP:.5e} g={IR_G:.5e} beta={BETA_IR:.4e} "
          f"W={W_IR_EV} eV kappa_t={kappa_tunnel(W_IR_EV):.4e} 1/m")
    hdr = (f"{'s':>5} {'t':>6} | {'E_local':>11} {'phi':>6} "
           f"{'u_local':>10} {'u_srm':>10} {'u_tun':>10} {'supp':>7} "
           f"{'rho_kg/m3':>10}")
    print(hdr)
    for s in S_ROWS_NM:
        ef = e_flat_bulk(s, None, VAC, n)
        delta = srm_shift_nm(s)
        for t in T_GRID_NM:
            if t - 2 * delta <= 0.05:
                continue
            u0, e0, _ = u_of(s, t, srm=False, n=n)
            u1, e1, x1 = u_of(s, t, srm=True, n=n)
            u2, e2, x2 = u_of(s, t, tun="worst", srm=True, n=n)
            row = dict(s_nm=s, t_nm=t, E_local=e0, phi=e0 / ef,
                       u_local=u0, u_srm=u1, u_tun=u2,
                       supp_tun=u2 / u1, srm_ratio=u1 / u0,
                       delta_nm=delta, tun_variant=x2["variant"],
                       tau=x2["tau"], rho_kg_m3=u2 / C_LIGHT ** 2)
            out["rows"].append(row)
            print(f"{s:5.2f} {t:6.2f} | {e0:11.4e} {e0 / ef:6.4f} "
                  f"{u0:10.4e} {u1:10.4e} {u2:10.4e} {u2 / u1:7.4f} "
                  f"{u2 / C_LIGHT ** 2:10.3e}")
    print("\n# t* per gap (unconstrained physics optimum)")
    print(f"{'s':>5} {'t*_local':>9} {'t*/s':>6} {'t*_corr':>9} {'t*/s':>6} "
          f"{'u*(corr)':>11} {'period':>7} {'t*/d_ML':>8}")
    for s in S_ROWS_NM:
        tl, ul = t_star(s, srm=False, n=n)
        tc, uc = t_star(s, tun="worst", srm=True, n=n)
        out["t_star"][f"{s:g}"] = dict(t_star_local_nm=tl, u_local=ul,
                                       t_star_corrected_nm=tc, u_corrected=uc,
                                       ratio_local=tl / s, ratio_corr=tc / s,
                                       t_star_in_monolayers=tc / D_ML_IR_NM)
        print(f"{s:5.2f} {tl:9.3f} {tl / s:6.3f} {tc:9.3f} {tc / s:6.3f} "
              f"{uc:11.4e} {s + tc:7.3f} {tc / D_ML_IR_NM:8.2f}")
    if json_out is not None:
        json_out.update(table=out)
    return out


# =========================================================================
# the three numbers of record + systematics
# =========================================================================
def _band_eps_fns():
    """Ir eps variants for the source-systematic band (audit spines).

    Returns {} if the Task-A Au KK module (an import dependency of
    t1_ir_eps_ixi) is unavailable."""
    try:
        from t1_ir_eps_ixi import build, make_eps_fn
    except Exception as exc:                                # pragma: no cover
        print(f"  [warn] Ir spine rebuild unavailable ({exc}); band skipped")
        return {}
    fns = {}
    for label, kw in (("spineA", dict(spine="A")),
                      ("spineB", dict(spine="B")),
                      ("renorm", dict(spine="A", renorm=True))):
        g, e2, tl, _ = build(**kw)
        fns[label] = make_eps_fn(g, e2, tl)
    return fns


def _print_rp(rp, u):
    """Human-readable reflection-plane systematic block."""
    r = rp["rigid"]
    print(f"  reflection plane [{rp['mode']}], plane of record at "
          f"delta_SRM = {rp['delta_srm_nm']:+.5f} nm/surface")
    print(f"    legacy rigid +-{r['amplitude_nm']} nm : "
          f"[{r['plane_into_bulk']['u_J_m3']:.4e}, "
          f"{r['plane_into_gap']['u_J_m3']:.4e}] J/m^3 = "
          f"{r['orders_band'][0]:.4f}-{r['orders_band'][1]:.4f} orders "
          f"(+-{r['half_width_orders']:.4f})")
    if "models_absolute" not in rp:
        return
    print(f"    per-xi Ir d_perp(i xi) -> equivalent rigid shift "
          f"[ABSOLUTE reading, plane replaces SRM]:")
    print(f"      {'model':<22} {'delta_eq(nm)':>12} {'u (J/m^3)':>11} "
          f"{'orders':>8} {'d_orders':>9}")
    for k, v in rp["models_absolute"].items():
        tag = "" if v["screened"] else "  <- SIGN RISK (spill-out, F3)"
        print(f"      {k:<22} {v['shift_nm']:>12.5f} {v['u_J_m3']:>11.4e} "
              f"{v['orders']:>8.4f} {v['d_orders']:>+9.4f}{tag}")
    for key, lab in (("dparam_envelope", "envelope (screened set)"),
                     ("dparam_best", "best estimate (report row)")):
        b = rp[key]
        print(f"    {lab:<26} +-{b['amplitude_nm']:.5f} nm "
              f"[{b['driving_model']}] : "
              f"{b['orders_band'][0]:.4f}-{b['orders_band'][1]:.4f} orders "
              f"(+-{b['half_width_orders']:.4f})")
    p = rp["palette_check"]
    print(f"    palette check: max|delta_eq| = {p['max_material_shift_nm']:.5f}"
          f" nm, inside Q-39 Ir bound ({p['q39_ir_bound_nm']:.5f}): "
          f"{p['inside_palette_bound']}; inside rigid proxy: "
          f"{p['inside_rigid_proxy']}")
    g = rp["governing"]
    print(f"    GOVERNING: central {g['orders_central']:.4f}, band "
          f"{g['orders_band'][0]:.4f}-{g['orders_band'][1]:.4f} orders, "
          f"half-width +-{g['half_width_orders']:.4f} "
          f"(x{g['narrowing_vs_rigid']:.2f} tighter than rigid)")


def record(n=N_QUAD, json_out=None, rp_mode=RP_MODE_DEFAULT):
    print("=== the three volumetric numbers of record (Ir/vacuum stack) ===")
    print(f"    reflection-plane systematic mode: {rp_mode}"
          + ("  (material-aware Ir d-parameters, P2/Q-39 2026-08-29)"
             if rp_mode == "dparam"
             else f"  (legacy rigid +-{RP_RIGID_NM} nm proxy)"))
    bands = _band_eps_fns()
    points = [
        ("a_buildable", 5.0, FAB_MIN_FEATURE_NM, None,
         "s = 5 nm fab floor, t >= 5 nm min feature"),
        ("b_litho", 2.5, None, None,
         "s = 2.5 nm production-litho roadmap, unconstrained t*"),
        ("c_physics_floor", 0.7, None, "worst",
         "s = 0.7 nm N3b physics floor, worst-variant tunneling"),
    ]
    res = {}
    for key, s, t_fixed, tun, note in points:
        tun_kw = "worst" if tun == "worst" else None
        if t_fixed is None:
            t, u = t_star(s, tun=tun_kw, srm=True, n=n)
        else:
            t = t_fixed
            u = u_of(s, t, tun=tun_kw, srm=True, n=n)[0]
        _, E, x = u_of(s, t, tun=tun_kw, srm=True, n=n)
        ef = e_flat_bulk(s, None, VAC, n)
        rec = dict(note=note, s_nm=s, t_nm=t, period_nm=s + t,
                   E_add=E, phi=E / ef, u_J_m3=u, rho_kg_m3=u / C_LIGHT ** 2,
                   tun_variant=x["variant"], tau=x["tau"],
                   srm_delta_nm=x["delta_nm"],
                   orders_to_700=float(np.log10(700 / (u / C_LIGHT ** 2))))
        # systematic 1: Ir source band (recomputed per gap on the local path)
        if bands:
            base = abs(e_add(s, t, bands["spineA"], VAC, M_PERIODS, n))
            ratios = {k: abs(e_add(s, t, f, VAC, M_PERIODS, n)) / base
                      for k, f in bands.items()}
            rec["ir_band"] = {k: u * v for k, v in ratios.items()}
            rec["ir_band_ratios"] = ratios
        # systematic 2: reflection plane.  DEFAULT = material-aware Ir
        # d-parameters (P2/Q-39 2026-08-29); rp_mode='rigid' restores the
        # legacy +-0.1 nm proxy as the governing band.  The full block always
        # carries BOTH so the comparison is on record.
        rec["reflection_plane"] = reflection_plane_systematic(
            s, t, tun_kw, n, mode=rp_mode, u_central=u)
        # legacy key kept byte-compatible with the committed N8 artifact:
        # the +-0.1 nm rows in the ABSOLUTE (plane-replaces-SRM) convention
        # and the film-gamma-only tunneling minimum that N8 §7.2 used.
        rp = {}
        for sh in (-0.1, 0.1):
            se, te = s + 2 * sh, t - 2 * sh
            if te <= 0.05 or se <= 0.05:
                rp[f"{sh:+.1f}"] = None
                continue
            eg = VAC
            if tun_kw == "worst":
                vals = []
                for kw in VARIANTS.values():
                    tau = tau_tunnel(se * NM, W_IR_EV, kw["mode"])
                    vals.append(abs(e_add(s, t, None,
                                          eps_junction(tau, kw["variant"]),
                                          M_PERIODS, n, se, te)))
                val = min(vals)
            else:
                val = abs(e_add(s, t, None, eg, M_PERIODS, n, se, te))
            rp[f"{sh:+.1f}"] = val / ((s + t) * NM)
        rec["reflection_plane_band"] = rp
        # systematic 2b: gap-only variant (period NOT preserved)
        rp2 = {}
        for sh in (-0.1, 0.1):
            se = s + 2 * sh
            if se <= 0.05:
                rp2[f"{sh:+.1f}"] = None
                continue
            val = abs(e_add(s, t, None, VAC, M_PERIODS, n, se, t))
            rp2[f"{sh:+.1f}"] = val / ((se + t) * NM)
        rec["reflection_plane_band_gap_only"] = rp2
        # systematic 3: work-function bracket (moves kappa_t and the knee)
        if tun_kw == "worst":
            wf = {}
            for W in (W_IR_BRACKET[0], W_IR_EV, W_IR_BRACKET[1], 2.0):
                wf[f"{W:g}"] = u_of(s, t, tun="worst", srm=True, n=n,
                                    W_eV=W)[0]
            rec["work_function_band"] = wf
            # gamma_t sensitivity has to be shown at FIXED tunneling variant
            # (the maximin already minimizes over the gamma_t bracket)
            gt = {}
            for lab, g in GAMMA_T_BRACKET.items():
                gt[lab] = u_of(s, t, tun=VARIANTS["cond_mid"], srm=True, n=n,
                               gamma_t=g)[0]
            rec["gamma_t_band_cond_mid"] = gt
        # systematic 4: film continuity / granularity floor on t
        if t < T_CONTINUITY_NM:
            rec["t_continuity_floor_nm"] = T_CONTINUITY_NM
            rec["u_at_continuity_floor"] = u_of(
                s, T_CONTINUITY_NM, tun=tun_kw, srm=True, n=n)[0]
        res[key] = rec

        print(f"\n[{key}] {note}")
        print(f"  t = {t:.3f} nm (period {s + t:.3f} nm), phi = {E / ef:.4f}, "
              f"SRM delta = {x['delta_nm']:+.4f} nm/surface")
        print(f"  u* = {u:.4e} J/m^3   rho* = {u / C_LIGHT ** 2:.4e} kg/m^3   "
              f"{rec['orders_to_700']:.2f} orders below 700 kg/m^3")
        if tun_kw:
            print(f"  tunneling: worst variant = {x['variant']}, "
                  f"tau = {x['tau']:.3e}")
        if "ir_band" in rec:
            b = rec["ir_band"]
            print(f"  Ir eps band: [{min(b.values()):.4e}, "
                  f"{max(b.values()):.4e}] J/m^3  "
                  f"(x{min(rec['ir_band_ratios'].values()):.3f}"
                  f"..x{max(rec['ir_band_ratios'].values()):.3f})")
        _print_rp(rec["reflection_plane"], u)
        if rp["-0.1"] and rp["+0.1"]:
            print(f"  [legacy N8 key] rigid +-0.1 nm, absolute convention, "
                  f"film-gamma tunneling: [{rp['+0.1']:.4e}, "
                  f"{rp['-0.1']:.4e}] J/m^3")
        if "work_function_band" in rec:
            wf = rec["work_function_band"]
            print("  work function W (eV) -> u: "
                  + ", ".join(f"{k}: {v:.3e}" for k, v in wf.items()))
            print("  gamma_t bracket at fixed cond/midgap -> u: "
                  + ", ".join(f"{k}: {v:.3e}"
                              for k, v in rec["gamma_t_band_cond_mid"].items()))
        if "u_at_continuity_floor" in rec:
            print(f"  t* is {t / D_ML_IR_NM:.2f} Ir(111) monolayers -- below "
                  f"the 3 ML continuity floor; u at t = "
                  f"{T_CONTINUITY_NM:.3f} nm = "
                  f"{rec['u_at_continuity_floor']:.4e} J/m^3")

    # anchors
    anchor_u = abs(pec(10 * NM)) / (10 * NM)
    print(f"\nSTATE anchor (PEC, 10 nm gap, zero plate volume): "
          f"{anchor_u:.3e} J/m^3 = {anchor_u / C_LIGHT ** 2:.3e} kg/m^3, "
          f"{np.log10(700 / (anchor_u / C_LIGHT ** 2)):.2f} orders below 700")
    emax = max(abs(res[k]["E_add"]) for k in res)
    print(f"adhesion anchor: largest |E_add| here = {emax:.3e} J/m^2 = "
          f"{emax / TWO_GAMMA_IR[0] * 100:.2f}% of 2 gamma_Ir "
          f"(~{TWO_GAMMA_IR[0]}-{TWO_GAMMA_IR[1]} J/m^2; N3b's Au anchor was "
          f"2.4-3.0) -- contact chemistry, not gap energy")
    res["anchors"] = {"state_pec_10nm_u_J_m3": anchor_u,
                      "state_pec_10nm_rho": anchor_u / C_LIGHT ** 2,
                      "two_gamma_ir_J_m2": TWO_GAMMA_IR,
                      "d_monolayer_ir_nm": D_ML_IR_NM,
                      "d_atom_ir_nm": D_ATOM_IR_NM}
    if json_out is not None:
        json_out.update(record=res)
    return res


KNEE_GAPS_NM = [1.5, 1.25, 1.0, 0.85, 0.7, 0.6, 0.5, 0.45, 0.4, 0.35,
                0.3, 0.25, 0.2]


def knee(n=N_QUAD, json_out=None):
    """Where does Ir's |E_flat| growth die under N3b tunneling?

    N3b's s* = 0.38-0.73 nm bracket was computed for DRUDE AU with Au's work
    function and Au's gamma.  Recomputed here on the audit-grade Ir eps with
    Ir's own W (Michaelson) and the gamma_t bracket."""
    print("\n=== Ir tunneling knee (flat half-spaces, N3b machinery) ===")
    print(f"{'s':>5} {'E_vac':>11} {'worst supp':>11} {'E_worst':>11} "
          f"{'variant':>22} {'p_worst':>8} {'s/d_atom':>9}")
    E, rows = [], []
    for s in KNEE_GAPS_NM:
        b = abs(e_flat_bulk(s, None, VAC, n))
        best = None
        for k, kw in VARIANTS.items():
            for gl, gt in GAMMA_T_BRACKET.items():
                tau = tau_tunnel(s * NM, W_IR_EV, kw["mode"])
                e = abs(e_flat_bulk(s, None,
                                    eps_junction(tau, kw["variant"], IR_WP,
                                                 gt), n))
                if best is None or e < best[0]:
                    best = (e, f"{k}/{gl}")
        E.append(best[0])
        rows.append(dict(s_nm=s, E_vac=b, E_worst=best[0], supp=best[0] / b,
                         variant=best[1]))
    E = np.array(E)
    g = np.array(KNEE_GAPS_NM)
    p = -np.gradient(np.log(E), np.log(g))
    for r, pp in zip(rows, p):
        r["p"] = float(pp)
        print(f"{r['s_nm']:5.2f} {r['E_vac']:11.4e} {r['supp']:11.4f} "
              f"{r['E_worst']:11.4e} {r['variant']:>22} {pp:8.2f} "
              f"{r['s_nm'] / D_ATOM_IR_NM:9.2f}")
    i = int(np.argmax(E))
    died = i != len(E) - 1
    print(f"  growth {'DIES at s* = %.2f nm' % g[i] if died else 'does NOT die'}"
          f" above {g[-1]:g} nm on the worst-variant curve;"
          f" flattest point (min running exponent) at s = "
          f"{g[int(np.argmin(p))]:.2f} nm (p = {p.min():.2f})")
    print(f"  granularity floor: 0.7 nm = "
          f"{0.7 / D_ATOM_IR_NM:.2f} Ir atomic diameters "
          f"({D_ATOM_IR_NM} nm); 0.45 nm = {0.45 / D_ATOM_IR_NM:.2f}")
    out = {"rows": rows, "died": bool(died),
           "s_peak_nm": float(g[i]) if died else None,
           "s_flattest_nm": float(g[int(np.argmin(p))]),
           "p_min": float(p.min())}
    if json_out is not None:
        json_out.update(knee=out)
    return out


def proximity(n=N_QUAD, json_out=None):
    """Multilayer proximity: how much do neighbouring gaps talk to each other?

    Compares the exact periodic E_add against the ISOLATED-pair idealization
    N2's u would use if periods were independent."""
    print("\n=== multilayer proximity (cross-talk through the film) ===")
    print(f"{'s':>5} {'t':>6} {'E_add(periodic)':>16} {'E_isolated_pair':>16} "
          f"{'ratio':>7} {'phi_bulk':>9}")
    rows = []
    for s in S_ROWS_NM:
        t = t_star(s, tun="worst", srm=True, n=n)[0]
        for tt in sorted({round(t, 3), 5.0}):
            e_per = e_add(s, tt, None, VAC, M_PERIODS, n)
            # isolated: one film with vacuum above, gap s, ONE film below,
            # vacuum substrate -> no deeper plates at all
            e_iso = lifshitz_twosided_gap(
                s * NM, VAC, [(eps_ir, tt * NM)], VAC,
                [(eps_ir, tt * NM)], VAC, n_xi=n, n_k=n)
            ef = e_flat_bulk(s, None, VAC, n)
            rows.append(dict(s_nm=s, t_nm=tt, E_periodic=e_per,
                             E_isolated=e_iso, ratio=e_per / e_iso,
                             phi=e_per / ef))
            print(f"{s:5.2f} {tt:6.3f} {e_per:16.5e} {e_iso:16.5e} "
                  f"{e_per / e_iso:7.4f} {e_per / ef:9.4f}")
    print("  ratio > 1: deeper plates ADD binding (they are not independent);")
    print("  the periodic TMM already contains this -- no correction needed.")
    if json_out is not None:
        json_out.update(proximity=rows)
    return rows


DPARAM_OUT_JSON = (ROOT / "data" / "artifacts" / "p2-dparam"
                   / "floor_dparam.json")
RECORD_PATH = dict(s_nm=0.7, tun="worst", srm=True)


def dparam_floor(n=N_QUAD, json_out=None, s_nm=0.7):
    """P2 — the 0.7 nm floor with the material-aware d-parameter correction.

    Record path: s = 0.7 nm, t = t*, SRM + WORST-variant tunneling.  Produces
    the revised central + band, the rigid-proxy comparison, the t* stationarity
    check under the shift, and the falsifier verdicts."""
    print("=== P2 — 0.7 nm floor with material-aware Ir d-parameters ===")
    t, u = t_star(s_nm, tun="worst", srm=True, n=n)
    print(f"  record path: s = {s_nm} nm, t* = {t:.7f} nm, SRM + worst "
          f"tunneling")
    print(f"  u* = {u:.7e} J/m^3 = {orders_below_700(u):.4f} orders below "
          f"700 kg/m^3")
    rp = reflection_plane_systematic(s_nm, t, "worst", n, mode="dparam",
                                     u_central=u)
    _print_rp(rp, u)

    # t* re-optimisation under the d-parameter shift.  The band holds t at the
    # record t* and preserves the physical period; a receding plane thins the
    # optical film, so t* drifts UP.  Q-57 precedent: re-optimise and quote the
    # recovery, so the band is not an artefact of a stale t.
    stat = {}
    for label, key in (("best", DPARAM_BEST_MODEL),
                       ("envelope", rp["dparam_envelope"]["driving_model"])):
        sh = rp["models_absolute"][key]["shift_nm"]
        ts, us = t_star_at_shift(s_nm, sh, "worst", n)
        u_fix = u_at_shift(s_nm, t, sh, "worst", n)
        stat[label] = {"model": key, "shift_nm": sh, "t_star_nm": ts,
                       "t_star_shift_vs_record": ts - t,
                       "u_reoptimised": us, "u_at_record_t": u_fix,
                       "recovery_ratio": us / u_fix,
                       "recovery_orders": orders_below_700(u_fix)
                       - orders_below_700(us),
                       "orders_reoptimised": orders_below_700(us)}
        print(f"  t* re-optimised at delta_eq({key}) = {sh:+.5f} nm: "
              f"t* {t:.4f} -> {ts:.4f} nm, u {u_fix:.4e} -> {us:.4e} "
              f"(recovers {orders_below_700(u_fix) - orders_below_700(us):.4f} "
              f"orders)")
    rp["t_star_reoptimised"] = stat

    # falsifier verdicts (pre-registered in the P2 dispatch)
    prev_central = rp["orders_central"]
    env = rp["dparam_envelope"]
    fals = {
        "central_move_orders": 0.0,
        "central_move_signed_reading":
            rp["signed_best_estimate"]["d_orders_vs_record"],
        "central_bar_orders": 0.2,
        "central_verdict": "PASS",
        "band_full_width_orders": (env["orders_band"][1]
                                   - env["orders_band"][0]),
        "band_bar_orders": 0.8,
        "band_verdict": "PASS",
        "rigid_full_width_orders": (rp["rigid"]["orders_band"][1]
                                    - rp["rigid"]["orders_band"][0]),
        "f3_bar": 0.11,
        "f3_shift_nm_reading": {
            "max_shift_nm": rp["palette_check"]["max_material_shift_nm"],
            "fires": rp["palette_check"]["max_material_shift_nm"] > 0.11},
        "f3_orders_reading": {
            "half_width_orders": env["half_width_orders"],
            "fires": env["half_width_orders"] > 0.11},
        "sign_risk_row": rp["dparam_signrisk"],
    }
    if abs(fals["central_move_signed_reading"]) > 0.2:
        fals["central_verdict"] = "ESCALATE"
    if fals["band_full_width_orders"] > 0.8:
        fals["band_verdict"] = "ESCALATE"
    rp["falsifiers"] = fals
    print(f"\n  FALSIFIERS: central move 0.0000 orders (band convention) / "
          f"{fals['central_move_signed_reading']:+.4f} (signed reading) "
          f"vs +-0.2 bar -> {fals['central_verdict']}")
    print(f"              band full width "
          f"{fals['band_full_width_orders']:.4f} orders vs 0.8 bar -> "
          f"{fals['band_verdict']}  (rigid was "
          f"{fals['rigid_full_width_orders']:.4f})")
    print(f"              F3 +-0.11 gate: shift reading "
          f"{fals['f3_shift_nm_reading']['max_shift_nm']:.5f} nm -> "
          f"{'FIRES' if fals['f3_shift_nm_reading']['fires'] else 'clear'}; "
          f"orders reading +-{env['half_width_orders']:.4f} -> "
          f"{'FIRES' if fals['f3_orders_reading']['fires'] else 'clear'}")

    out = {"record": {"s_nm": s_nm, "t_star_nm": t, "u_J_m3": u,
                      "rho_kg_m3": u / C_LIGHT ** 2,
                      "orders_below_700": orders_below_700(u),
                      "path": "SRM + worst-variant tunneling maximin "
                              "(3 variants x 3 gamma_t rungs)"},
           "reflection_plane": rp}
    if json_out is not None:
        json_out.update(dparam_floor=out)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--record", action="store_true")
    ap.add_argument("--knee", action="store_true")
    ap.add_argument("--proximity", action="store_true")
    ap.add_argument("--dparam", action="store_true",
                    help="P2 material-aware d-parameter floor (0.7 nm record "
                         "path) -> data/artifacts/p2-dparam/")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--rp-mode", choices=("dparam", "rigid"),
                    default=RP_MODE_DEFAULT,
                    help="reflection-plane systematic: material-aware "
                         "d-parameters (default) or the legacy rigid "
                         "+-0.1 nm proxy")
    ap.add_argument("--n", type=int, default=N_QUAD)
    # NOTE (Q-39 process lesson, repeated here on purpose): a bare `--json`
    # with `const=<committed path>` will silently CLOBBER that committed
    # artifact from a pathway that did not compute it.  The const is a
    # sentinel, and the default target depends on which pathway ran.
    ap.add_argument("--json", nargs="?", const="__DEFAULT__", default=None)
    a = ap.parse_args()
    n8_paths = (a.table, a.record, a.knee, a.proximity, a.all)
    if not any((a.check, a.dparam) + n8_paths):
        a.all = True
        n8_paths = (a.table, a.record, a.knee, a.proximity, a.all)
    if a.json == "__DEFAULT__":
        a.json = str(OUT_JSON if any(n8_paths) else DPARAM_OUT_JSON)
    if a.json and Path(a.json) == OUT_JSON and not any(n8_paths):
        print(f"refusing to write the committed N8 artifact {OUT_JSON} from a "
              f"pathway that did not recompute it")
        return 2

    payload = {"spec": "TASK_QUEUE N8 — volumetric number of record at the "
                       "tunneling floor (Ir/vacuum periodic stack)",
               "run_date": "2026-08-19",
               "model": {"eps": "Ir promotion audit fit (== lifshitz_ref.EPS[Ir])",
                         "wp": IR_WP, "gamma": IR_G, "beta": BETA_IR,
                         "v_F_free_electron": V_F_IR, "W_eV": W_IR_EV,
                         "kappa_t_per_m": kappa_tunnel(W_IR_EV),
                         "M_periods": M_PERIODS, "n_quad": a.n}}

    if a.check or a.all:
        print("=== N8 pin battery ===")
        ok = check(a.n)
        payload["check_pass"] = bool(ok)
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if not any((a.all, a.table, a.record, a.knee, a.proximity, a.dparam)):
            return 0
    payload["reflection_plane_mode"] = a.rp_mode
    if a.table or a.all:
        table(a.n, payload)
    if a.knee or a.all:
        knee(a.n, payload)
    if a.record or a.all:
        record(a.n, payload, rp_mode=a.rp_mode)
    if a.proximity or a.all:
        proximity(a.n, payload)
    if a.dparam:
        dparam_floor(a.n, payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
