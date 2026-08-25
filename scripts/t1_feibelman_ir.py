#!/usr/bin/env python3
"""P2 — Feibelman d-parameter analysis of the Ir reflection-plane systematic.

CPU-only. No Docker, no SCUFF-EM. Built on the validated `lifshitz_ref.py`
quadrature and (for the stack) on `t1_floor_volumetric.py`'s N8 TMM.

WHY THIS EXISTS
---------------
The N8 number of record (Ir/vacuum periodic stack, s = 0.7 nm, u = 1.456e7
J/m^3 = 12.64 orders below 700 kg/m^3) carries a DOMINANT systematic from the
reflection-plane convention: a RIGID, frequency-independent +-0.1 nm/surface
displacement moves u by -53.8% / +141.9%
(`data/research/agent_reports/theorist/2026-08-06-floor-volumetric.md` §7.2).
That band is a PROXY. The physically correct object is the pair of Feibelman
surface-response functions d_perp(w), d_par(w). This script replaces the rigid
proxy with the actual d-parameter boundary condition inside the Lifshitz
integral, so the band can be re-derived rather than assumed.

THE BOUNDARY CONDITION
----------------------
Mesoscopic (Feibelman-d-parameter) Fresnel coefficients, leading order in d --
Goncalves et al., Nat. Commun. 11, 366 (2020), arXiv:1904.09279, Eq. (1):

  r_tm = [e_m k_d - e_d k_m + (e_m-e_d)(q^2 d_perp + k_d k_m d_par)]
       / [e_m k_d + e_d k_m - (e_m-e_d)(q^2 d_perp - k_d k_m d_par)]
  r_te = [k_d - k_m + (e_m-e_d) k0^2 d_par]
       / [k_d + k_m - (e_m-e_d) k0^2 d_par]

with k_j = sqrt(q^2 - e_j k0^2). Its nonretarded limit (k_d, k_m -> q)
reproduces Rodriguez Echarri et al., Optica 8, 710 (2021) Eq. (1a) and the
r_p^wd of Zhang & Ding, PRL 134, 146901 (2025) / arXiv:2403.11849. Continued
to w = i*xi: k0^2 -> -(xi/c)^2 and k_j -> sqrt(k^2 + e_j (xi/c)^2), which are
exactly `lifshitz_ref`'s `kap` (= kappa_d, e_d = 1) and `kap1` (= kappa_m).

THE EXACT REDUCTION TO A LOCAL PLANE SHIFT  (derived here; pins P1/P1b/P1c)
--------------------------------------------------------------------------
Expanding Eq. (1) to first order in d, the (xi, k)-resolved relative change of
each reflection coefficient is a pure plane displacement,

    r / r_0  =  exp( 2 * kappa_d * delta(xi, k) ) ,

with a CLOSED, POLE-FREE, BOUNDED local shift (positive = plane displaced
OUTWARD, into the gap):

    delta_TM(xi, k) = [ eps k^2 d_perp + kappa_m^2 d_par ]
                      / [ k^2 (eps + 1) + eps (xi/c)^2 ]
    delta_TE(xi, k) = d_par                       (exactly, for all xi, k)

Two consequences that this script uses and tests:

  * d_perp = d_par = delta  =>  delta_TM = delta_TE = delta EXACTLY, i.e. the
    repo's rigid proxy IS the d-parameter formalism with d_perp = d_par. So
        repo `shift` (into the bulk)  ==  -d_perp   (when d_par = d_perp)
        d_perp > 0 = spill-OUT = plane into the gap = STRONGER binding
        d_perp < 0 = spill-IN  = plane into the metal = WEAKER binding
  * A charge-neutral metal surface has d_par = 0 (Feibelman; Optica 8, 710
    (2021) §2 for the (100)/SRM cases), so the PHYSICAL case is d_perp != 0
    with d_par = 0 -- and then
        delta_TM = d_perp * eps k^2 / [k^2(eps+1) + eps (xi/c)^2]  <  d_perp
        delta_TE = 0
    i.e. TE stops moving altogether and TM moves by an eps- and
    retardation-weighted FRACTION of d_perp (-> d_perp only as eps -> inf and
    k >> xi/c). This is the first of two reasons the rigid band OVERSTATES the
    true d-parameter effect.

The exponentiated form is used for the production numbers because it is exact
in the rigid limit and cannot produce |r| > 1; the as-published rational form
of Eq. (1) is also computed, with a q|d| <= K_MAX validity mask, and the
spread between the two is reported as the model-order systematic. Eq. (1) has
a SPURIOUS POLE at (eps-1) q^2 d_perp ~ eps kappa_d, i.e. at q|d_perp| ~ 1 --
which is exactly the edge of its own gradient-expansion validity, and which
the 0.7 nm gap reaches for |d_perp| = 1 Angstrom. See the report §7.

DISPERSION MODEL FOR d_perp(i xi)  [est]
----------------------------------------
No d-parameters have ever been computed or measured for Ir (see the report
§2). The dispersion SHAPE is taken from the closed form of Mortensen et al.,
Nanophotonics 10, 3647 (2021), arXiv:2103.00162, Eq. (13) (local-response
approximation on a smooth tanh^2 equilibrium density profile), analytically
continued to imaginary frequency:

    d_perp(Om) = z0 + (a*Om/2)[ ln|(Om-1)/(Om+1)| + i pi Theta(1-Om) ]
      --(Om -> i*Xi)-->   d_perp(i Xi) = z0 - a * Xi * arctan(1/Xi)

with Om = w/w_p. Imposing d_perp(i*xi -> inf) = 0 -- required by the
Kramers-Kronig representation d_perp(i xi) = (2/pi) int w Im d_perp(w) /
(w^2 + xi^2) dw (Persson & Apell; measured form Eq. (5a) of arXiv:2409.16616)
-- forces a = z0, which simultaneously gives the model's d_par = z0 - a = 0,
i.e. charge neutrality. The result is a ONE-parameter family

    d_perp(i xi) = z0 * f(Xi),  f(Xi) = 1 - Xi*arctan(1/Xi),  Xi = xi/w_p
    f(0) = 1,  f(1) = 1 - pi/4 = 0.2146,  f(Xi >> 1) -> 1/(3 Xi^2)

with z0 = d_perp(0) the static induced-charge centroid, the single unmeasured
amplitude. f decays above w_p -- the second reason the rigid band overstates.

FIREWALL. Everything here is static, T = 0 equilibrium Casimir energy. No
sampling time, no Ford-Roman quantity. A result that makes |E| larger is a
re-centred systematic, never a lever (roadmap: P2 is worth <= +-0.4 orders).

Usage
-----
    python scripts/t1_feibelman_ir.py --check          # 10 pins, ~10 s
    python scripts/t1_feibelman_ir.py --flat           # flat-pair tables
    python scripts/t1_feibelman_ir.py --stack          # N8 stack transfer
    python scripts/t1_feibelman_ir.py --all --json     # everything + artifact
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import integrate, optimize

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import (  # noqa: E402
    C, HBAR, IR_WP, EPS, eps_ir, lifshitz_E_per_A,
)

NM = 1e-9
C_SI = 2.99792458e8
RHO_TARGET = 700.0                          # kg/m^3 ship target (CLAUDE.md)

GAPS_NM = [0.7, 1.0, 2.5, 5.0]
# repo convention: positive = plane recedes INTO THE BULK = weaker binding
RIGID_SHIFTS_NM = [-0.3, -0.1, -0.05, -0.003, 0.0, 0.003, 0.05, 0.1, 0.3]
# Feibelman convention: positive d_perp = spill-OUT = stronger binding
DPERP_NM = [-0.3, -0.1, -0.05, -0.003, 0.0, 0.003, 0.05, 0.1, 0.3]

# N8 anchors (2026-08-06-floor-volumetric.md §0, §3, §7.2)
N8_FLOOR = {"s_nm": 0.7, "t_nm": 0.52, "u_J_per_m3": 1.456e7, "orders": 12.64}
N8_STACK_T = {0.7: 0.52, 1.0: 0.698, 2.5: 1.635, 5.0: 2.984}
N8_PLANE_BAND = {0.7: (-0.538, +1.419), 2.5: (-0.211, +0.290),
                 5.0: (-0.095, +0.116)}          # period-preserving, +-0.1 nm

OUT_DEFAULT = ROOT / "data" / "artifacts" / "t1_feibelman_ir.json"

# validity limit of the leading-order rational form (q*|d|); Eq. (1) has a
# spurious pole at q|d_perp| ~ 1, so the mask must sit safely below it
K_MAX = 0.5

# quadrature grids -- IDENTICAL to lifshitz_ref.lifshitz_E_per_A so that the
# d = 0 case reproduces the committed reference to machine precision
LX = np.linspace(np.log(1e11), np.log(1e19), 400)
LK = np.linspace(np.log(1e4), np.log(1e12), 400)
_XX, _KK = np.meshgrid(LX, LK, indexing="ij")
_XI, _K = np.exp(_XX), np.exp(_KK)
_KAP = np.sqrt(_K ** 2 + (_XI / C) ** 2)


# ---------------------------------------------------------------- reflection
def _fresnel_parts(xi, k, eps):
    """(k0, kappa_d, kappa_m, r0_TM, r0_TE) at imaginary frequency, eps_d=1."""
    k0 = xi / C
    kap = np.sqrt(k ** 2 + k0 ** 2)                 # kappa_d
    kap1 = np.sqrt(k ** 2 + eps * k0 ** 2)          # kappa_m
    r0TM = (eps * kap - kap1) / (eps * kap + kap1)
    r0TE = (kap - kap1) / (kap + kap1)
    return k0, kap, kap1, r0TM, r0TE


def local_shift(xi, k, eps, dperp, dpar):
    """(delta_TM, delta_TE): the (xi,k)-resolved OUTWARD plane displacement
    equivalent to the d-parameters, to first order in d. Pole-free, and exact
    (all orders) when d_perp = d_par."""
    k0 = xi / C
    kap1sq = k ** 2 + eps * k0 ** 2
    dTM = (eps * k ** 2 * dperp + kap1sq * dpar) \
        / (k ** 2 * (eps + 1.0) + eps * k0 ** 2)
    dTE = dpar * np.ones_like(np.asarray(dTM, float))
    return dTM, dTE


def r_dpar_rational(xi, k, eps, dperp, dpar):
    """As-published leading-order (r_TM, r_TE), Goncalves Eq. (1)."""
    k0, kap, kap1, _, _ = _fresnel_parts(xi, k, eps)
    em1 = eps - 1.0
    A = k ** 2 * dperp
    B = kap * kap1 * dpar
    rTM = (eps * kap - kap1 + em1 * (A + B)) / (eps * kap + kap1 - em1 * (A - B))
    rTE = (kap - kap1 - em1 * k0 ** 2 * dpar) / (kap + kap1 + em1 * k0 ** 2 * dpar)
    return rTM, rTE


# ------------------------------------------------------------------- energies
def E_flat_dpar(s_nm, eps_fn, dperp_fn, dpar_fn, rational=False, diag=None):
    """|E/A| (J/m^2, positive) for two identical half-spaces at gap s_nm with
    Feibelman d-parameter boundary conditions.

    dperp_fn / dpar_fn: callables xi (rad/s) -> d in METRES.
    rational=False (default) uses the exponentiated local-shift form;
    rational=True uses the as-published Eq. (1) with a q|d| <= K_MAX mask.
    """
    d = s_nm * NM
    eps = eps_fn(_XI)
    dp = dperp_fn(_XI)
    dl = dpar_fn(_XI)
    log_prop = -2 * _KAP * d
    _, _, _, r0TM, r0TE = _fresnel_parts(_XI, _K, eps)
    l0TM = 2 * np.log(np.abs(r0TM)) + log_prop
    l0TE = 2 * np.log(np.abs(r0TE)) + log_prop

    if not rational:
        dTM, dTE = local_shift(_XI, _K, eps, dp, dl)
        lTM = l0TM + 4 * _KAP * dTM
        lTE = l0TE + 4 * _KAP * dTE
        invalid = np.zeros_like(lTM, dtype=bool)
    else:
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            rTM, rTE = r_dpar_rational(_XI, _K, eps, dp, dl)
            lTM = 2 * np.log(np.abs(rTM)) + log_prop
            lTE = 2 * np.log(np.abs(rTE)) + log_prop
        dmax = np.maximum(np.abs(dp), np.abs(dl))
        invalid = ((_K * dmax > K_MAX) | ~np.isfinite(lTM) | ~np.isfinite(lTE))
        lTM = np.where(invalid, l0TM, lTM)
        lTE = np.where(invalid, l0TE, lTE)

    over = (lTM >= 0.0) | (lTE >= 0.0)
    if diag is not None:
        w = _K ** 2 * _XI * np.exp(np.maximum(l0TM, l0TE))
        tot = w.sum()
        diag["masked_frac_weight"] = float(w[invalid].sum() / tot)
        diag["over_unity_frac_weight"] = float(w[over].sum() / tot)
        diag["max_log_r2x"] = float(np.nanmax(np.maximum(lTM, lTE)))
        # weight-averaged |delta_TM| / |d_perp| (the eps/retardation weight)
        if not rational:
            nz = np.abs(dp) > 0
            if nz.any():
                ww = w * nz
                diag["mean_weight_TM"] = float(
                    (np.abs(dTM) * ww).sum() / (np.abs(dp) * ww).sum())
    # never let the (out-of-validity) correction unbind the vacuum
    lTM = np.where(over, np.minimum(l0TM, -1e-9), lTM)
    lTE = np.where(over, np.minimum(l0TE, -1e-9), lTE)

    f = (np.log1p(-np.exp(lTM)) + np.log1p(-np.exp(lTE))) * _K * _K * _XI
    inner = integrate.trapezoid(f, LK, axis=1)
    return abs(HBAR / (4 * np.pi ** 2) * integrate.trapezoid(inner, LX))


def E_flat_rigid(s_nm, shift_nm, eps_fn):
    """Repo rigid proxy: gap relabelling s -> s + 2*shift (exact identity)."""
    return abs(lifshitz_E_per_A((s_nm + 2 * shift_nm) * NM, eps_fn))


def const(v_nm):
    return lambda xi: np.full_like(np.asarray(xi, float), v_nm * NM)


def zero(xi):
    return np.zeros_like(np.asarray(xi, float))


def dperp_lra(z0_nm, wp=IR_WP):
    """Mortensen 2021 Eq. (13) continued to i*xi, with a = z0 (KK-forced):
        d_perp(i xi) = z0 * [ 1 - Xi arctan(1/Xi) ],   Xi = xi / wp."""
    def f(xi):
        Xi = np.asarray(xi, float) / wp
        return z0_nm * NM * (1.0 - Xi * np.arctan(1.0 / Xi))
    return f


def equiv_rigid_shift(s_nm, E_target, eps_fn, hi=0.45):
    """The rigid `shift` (into the bulk) reproducing |E| = E_target at s_nm."""
    g = lambda x: E_flat_rigid(s_nm, x, eps_fn) - E_target      # noqa: E731
    return optimize.brentq(g, -0.49 * s_nm, hi, xtol=1e-10)


# ---------------------------------------------------------------- self-check
def check(verbose: bool = True) -> bool:
    ok, t0 = True, time.time()

    def rep(name, passed, msg):
        nonlocal ok
        ok = ok and bool(passed)
        if verbose:
            print(f"  {'PASS' if passed else 'FAIL'}  {name}: {msg}")

    # P0 -- d = 0 reproduces lifshitz_ref (Ir and Au, all gaps)
    worst = 0.0
    for s in GAPS_NM + [50.0]:
        for fn in (eps_ir, EPS["Au"]):
            a = E_flat_dpar(s, fn, zero, zero)
            b = abs(lifshitz_E_per_A(s * NM, fn))
            worst = max(worst, abs(a - b) / b)
    rep("P0 d=0 == lifshitz_ref", worst < 1e-14, f"worst rel dev {worst:.2e}")

    # P1 -- d_perp = d_par = delta is EXACTLY the rigid shift -delta (energies)
    worst, at = 0.0, None
    for s in GAPS_NM:
        for dd in (-0.1, -0.05, 0.05, 0.1):
            a = E_flat_dpar(s, eps_ir, const(dd), const(dd))
            b = E_flat_rigid(s, -dd, eps_ir)
            rel = abs(a - b) / b
            if rel > worst:
                worst, at = rel, (s, dd)
    rep("P1 d_perp=d_par=delta == rigid(-delta)", worst < 1e-12,
        f"worst rel dev {worst:.2e} at s={at[0]} nm, d={at[1]:+g} nm")

    # P1b -- pointwise: local_shift == delta for d_perp = d_par, all (xi,k)
    worst = 0.0
    for xi in (1e12, 1e14, 3e15, 1e17, 1e18):
        for k in (1e5, 1e7, 5e8, 1e10, 1e11):
            for fn in (eps_ir, EPS["Au"], EPS["SiO2"]):
                e = float(fn(xi))
                a, b = local_shift(xi, k, e, 0.07 * NM, 0.07 * NM)
                worst = max(worst, abs(a / (0.07 * NM) - 1),
                            abs(b / (0.07 * NM) - 1))
    rep("P1b pointwise local_shift(d,d) == d", worst < 1e-14,
        f"worst rel dev {worst:.2e}")

    # P1c -- the exponentiated form agrees with the as-published rational form
    #        to O(d^2) where the latter is in validity
    devs = []
    for s in GAPS_NM:
        a = E_flat_dpar(s, eps_ir, const(-0.01), zero)
        b = E_flat_dpar(s, eps_ir, const(-0.01), zero, rational=True)
        devs.append(abs(a - b) / b)
    rep("P1c exponentiated vs as-published @ d_perp=-0.01 nm",
        max(devs) < 5e-3, f"worst {max(devs):.2e}")

    # P2 -- nonretarded eps-weight: delta_TM/d_perp -> eps/(eps+1) = (1+r0)/2
    worst = 0.0
    for xi in (1e14, 1e15, 1e16, 1e17):
        k = 1e4 * xi / C
        e = float(eps_ir(xi))
        _, _, _, r0TM, _ = _fresnel_parts(xi, k, e)
        a, _ = local_shift(xi, k, e, 1.0, 0.0)
        worst = max(worst, abs(a - (1 + r0TM) / 2) / ((1 + r0TM) / 2))
    rep("P2 nonretarded weight == (1+r_p0)/2 == eps/(eps+1)", worst < 1e-7,
        f"worst rel dev {worst:.2e}")

    # P3 -- Ir audit pin: |E_flat,Ir(5 nm)| = 4.129e-4 J/m^2 (4 s.f.)
    e5 = E_flat_dpar(5.0, eps_ir, zero, zero)
    rep("P3 Ir 5 nm audit pin", abs(e5 - 4.129e-4) / 4.129e-4 < 5e-4,
        f"{e5:.5e} J/m^2 vs 4.129e-4")

    # P4 -- the weight -> 1 only as eps -> inf (PEC limit)
    xi = 1e15
    k = 1e4 * xi / C
    ws = [float(local_shift(xi, k, e, 1.0, 0.0)[0]) for e in (10, 1e3, 1e6, 1e9)]
    rep("P4 weight monotone -> 1 as eps -> inf",
        all(ws[i] < ws[i + 1] for i in range(3)) and abs(ws[-1] - 1) < 1e-7,
        " < ".join(f"{w:.6f}" for w in ws))

    # P5 -- with d_par = 0 the response is SAME SIGN but strictly WEAKER than
    #       the rigid shift of the same magnitude (the whole point of P2)
    rows, good = [], True
    for s in GAPS_NM:
        E0 = E_flat_dpar(s, eps_ir, zero, zero)
        Ed = E_flat_dpar(s, eps_ir, const(0.1), zero)
        Er = E_flat_rigid(s, -0.1, eps_ir)
        a, b = (Ed - E0) / E0, (Er - E0) / E0
        rows.append((a, b))
        good = good and (0 < a < b)
    rep("P5 d_par=0 same sign, strictly weaker than rigid", good,
        "; ".join(f"{a * 100:+.1f}% vs {b * 100:+.1f}%" for a, b in rows))

    # P6 -- LRA dispersion model limits
    f = dperp_lra(-0.1)
    lim0, limi = f(1e10) / NM, f(1e19) / NM
    rep("P6 LRA model limits", abs(lim0 + 0.1) < 1e-6 and abs(limi) < 1e-4,
        f"d(i0) = {lim0:.6f} nm (want -0.1), d(i inf) = {limi:.2e} nm (want 0)")

    # P7 -- no |r|^2 e^{-2 kappa s} >= 1 anywhere in the exponentiated model
    worst = 0.0
    for s in GAPS_NM:
        for dv in (-0.3, -0.1, 0.1, 0.3):
            diag = {}
            E_flat_dpar(s, eps_ir, const(dv), zero, diag=diag)
            worst = max(worst, diag["over_unity_frac_weight"])
    rep("P7 exponentiated model never unbinds the vacuum", worst == 0.0,
        f"worst |r|^2 x >= 1 weight fraction {worst:.2e}")

    # P8 -- monotonicity in d_perp (a physical sanity gate)
    Es = [E_flat_dpar(0.7, eps_ir, const(v), zero)
          for v in (-0.2, -0.1, 0.0, 0.1, 0.2)]
    rep("P8 |E| monotone increasing in d_perp",
        all(Es[i] < Es[i + 1] for i in range(4)),
        " < ".join(f"{e:.4e}" for e in Es))

    if verbose:
        print(f"  --- {'PASS' if ok else 'FAIL'} in {time.time() - t0:.1f} s")
    return ok


# --------------------------------------------------------------- flat tables
def flat_tables() -> dict:
    out = {"gaps_nm": GAPS_NM, "rows": {}}
    for s in GAPS_NM:
        E0 = E_flat_dpar(s, eps_ir, zero, zero)
        row = {"E0_J_per_m2": E0, "rigid": {}, "dpar_const": {}, "dpar_lra": {}}
        for sh in RIGID_SHIFTS_NM:
            e = E_flat_rigid(s, sh, eps_ir)
            row["rigid"][f"{sh:+g}"] = {"shift_nm": sh, "E": e, "ratio": e / E0}
        for dp in DPERP_NM:
            diag = {}
            e = E_flat_dpar(s, eps_ir, const(dp), zero, diag=diag)
            er = E_flat_dpar(s, eps_ir, const(dp), zero, rational=True,
                             diag=(d2 := {}))
            row["dpar_const"][f"{dp:+g}"] = {
                "d_perp_nm": dp, "E": e, "ratio": e / E0,
                "E_rational": er, "ratio_rational": er / E0,
                "equiv_rigid_shift_nm": (equiv_rigid_shift(s, e, eps_ir)
                                         if dp else 0.0),
                "mean_weight_TM": diag.get("mean_weight_TM"),
                "rational_masked_frac_weight": d2.get("masked_frac_weight"),
            }
        for z0 in DPERP_NM:
            diag = {}
            e = E_flat_dpar(s, eps_ir, dperp_lra(z0), zero, diag=diag)
            row["dpar_lra"][f"{z0:+g}"] = {
                "z0_nm": z0, "E": e, "ratio": e / E0,
                "equiv_rigid_shift_nm": (equiv_rigid_shift(s, e, eps_ir)
                                         if z0 else 0.0),
                "mean_weight_TM": diag.get("mean_weight_TM"),
            }
        out["rows"][f"{s:g}"] = row
    return out


def print_flat(t: dict) -> None:
    print("\n=== |E_flat,Ir(s)| — three reflection-plane models ===")
    print("rigid  shift > 0 = plane INTO the bulk (repo convention)")
    print("dpar   d_perp > 0 = spill-OUT (== rigid shift < 0); d_par = 0\n")
    print(f"{'s (nm)':>7} {'|E| d=0 (J/m^2)':>17}  "
          f"{'rigid -+0.1':>18}  {'dpar const -+0.1':>20}  "
          f"{'dpar LRA -+0.1':>20}")
    for s in GAPS_NM:
        r = t["rows"][f"{s:g}"]
        rg, dc, dl = r["rigid"], r["dpar_const"], r["dpar_lra"]
        print(f"{s:7.2f} {r['E0_J_per_m2']:17.5e}  "
              f"{100 * (rg['+0.1']['ratio'] - 1):+8.1f}%/"
              f"{100 * (rg['-0.1']['ratio'] - 1):+8.1f}%  "
              f"{100 * (dc['-0.1']['ratio'] - 1):+9.1f}%/"
              f"{100 * (dc['+0.1']['ratio'] - 1):+9.1f}%  "
              f"{100 * (dl['-0.1']['ratio'] - 1):+9.1f}%/"
              f"{100 * (dl['+0.1']['ratio'] - 1):+9.1f}%")
    print("\n  equivalent rigid shift (nm/surface) for |d_perp| = 0.1 nm, and "
          "the suppression vs the rigid proxy:")
    print(f"{'s (nm)':>7} {'const d_perp':>13} {'LRA z0':>10} "
          f"{'const/0.1':>11} {'LRA/0.1':>9} {'<w_TM> const':>13}")
    for s in GAPS_NM:
        r = t["rows"][f"{s:g}"]
        a = r["dpar_const"]["-0.1"]["equiv_rigid_shift_nm"]
        b = r["dpar_lra"]["-0.1"]["equiv_rigid_shift_nm"]
        w = r["dpar_const"]["-0.1"]["mean_weight_TM"]
        print(f"{s:7.2f} {a:13.4f} {b:10.4f} {a / 0.1:11.3f} "
              f"{b / 0.1:9.3f} {w:13.3f}")
    print("\n  model-order check (exponentiated vs as-published rational, "
          "|d_perp| = 0.1 nm):")
    for s in GAPS_NM:
        r = t["rows"][f"{s:g}"]["dpar_const"]["-0.1"]
        print(f"{s:7.2f}   ratio {r['ratio']:.4f} vs {r['ratio_rational']:.4f}"
              f"   (masked weight {r['rational_masked_frac_weight']:.2e})")


# --------------------------------------------------------------- stack (N8)
def stack_tables(deltas_nm) -> dict:
    """u(s, t*) of the N8 Ir/vacuum stack under a rigid per-surface shift,
    period-preserving (s_eff = s + 2*delta, t_eff = t - 2*delta) -- exactly
    N8 §7.2's convention. Tunneling OFF: these are RATIOS and N8 §5 shows the
    tunneling charge is <= 6.3% and essentially delta-independent."""
    from t1_floor_volumetric import e_add                     # noqa: E402
    out = {}
    for s, t in N8_STACK_T.items():
        u0 = abs(e_add(s, t)) / ((s + t) * NM)
        row = {"s_nm": s, "t_nm": t, "u0_J_per_m3": u0, "deltas": {}}
        for d in deltas_nm:
            if t - 2 * d <= 0.05:
                continue
            u = abs(e_add(s, t, s_eff_nm=s + 2 * d, t_eff_nm=t - 2 * d)) \
                / ((s + t) * NM)
            row["deltas"][f"{d:+g}"] = {"delta_nm": d, "u": u, "ratio": u / u0}
        out[f"{s:g}"] = row
    return out


def u_n8(s_nm, t_nm, delta_nm, tun_worst=False):
    """N8's u(s,t) at an ARBITRARY per-surface rigid shift, period-preserving.

    Reproduces `t1_floor_volumetric.u_of` exactly except that `delta` is an
    argument instead of being fixed to the SRM value."""
    import t1_floor_volumetric as FV                          # noqa: E402
    se, te = s_nm + 2 * delta_nm, t_nm - 2 * delta_nm
    if te <= 0:
        raise ValueError("shift eats the film")
    if not tun_worst:
        E = FV.e_add(s_nm, t_nm, None, FV.VAC, s_eff_nm=se, t_eff_nm=te)
    else:
        best = None
        for kw in FV.VARIANTS.values():
            for gt in FV.GAMMA_T_BRACKET.values():
                tau = FV.tau_tunnel(se * NM, FV.W_IR_EV, kw["mode"])
                eg = FV.eps_junction(tau, kw["variant"], FV.IR_WP, gt)
                E = FV.e_add(s_nm, t_nm, None, eg, s_eff_nm=se, t_eff_nm=te)
                if best is None or abs(E) < abs(best):
                    best = E
        E = best
    return abs(E) / ((s_nm + t_nm) * NM)


def n8_regression() -> dict:
    """Reproduce N8 §7.2's published period-preserving plane band EXACTLY.

    N8 centres the +-0.1 nm band on its SRM-corrected baseline (delta_SRM),
    and charges worst-variant tunneling at the floor. Both are reproduced
    here so the machinery is validated before it is used to replace the band.
    """
    import t1_floor_volumetric as FV                          # noqa: E402
    pts = [(0.7, 0.52, True), (2.5, 1.635, False), (5.0, 5.0, False)]
    out = {}
    for s, t, tun in pts:
        dsrm = FV.srm_shift_nm(s)
        u0 = u_n8(s, t, dsrm, tun)
        lo = u_n8(s, t, dsrm + 0.1, tun) / u0        # plane INTO the bulk
        hi = u_n8(s, t, dsrm - 0.1, tun) / u0        # plane INTO the gap
        tgt = N8_PLANE_BAND.get(s)
        out[f"{s:g}"] = {
            "s_nm": s, "t_nm": t, "tunneling_worst": tun,
            "delta_srm_nm": dsrm, "u_srm_J_per_m3": u0,
            "band_pm0.1": [lo - 1, hi - 1],
            "n8_published": list(tgt) if tgt else None,
            "dev_pp": ([100 * ((lo - 1) - tgt[0]), 100 * ((hi - 1) - tgt[1])]
                       if tgt else None),
        }
    return out


def dispersion_sensitivity(s_nm=0.7, z0_nm=-0.1) -> dict:
    """How much of the band-collapse is the dispersion-scale choice?

    w_d -> inf recovers the frequency-independent d_perp (strict upper bound
    on the effect); smaller w_d kills it faster. w_d = w_p is the LRA model's
    own scale; the Bennett/surface-plasmon scale is LOWER (measured at
    2.4-2.5 eV for Au, arXiv:2409.16616), so w_p is the conservative choice.
    """
    E0 = E_flat_dpar(s_nm, eps_ir, zero, zero)
    rows = {}
    for f in (0.25, 0.5, 1.0, 2.0, 4.0):
        e = E_flat_dpar(s_nm, eps_ir, dperp_lra(z0_nm, wp=f * IR_WP), zero)
        rows[f"{f:g}"] = {
            "wd_over_wp": f, "ratio": e / E0,
            "equiv_rigid_shift_nm": equiv_rigid_shift(s_nm, e, eps_ir),
        }
    e = E_flat_dpar(s_nm, eps_ir, const(z0_nm), zero)
    rows["inf"] = {"wd_over_wp": None, "ratio": e / E0,
                   "equiv_rigid_shift_nm": equiv_rigid_shift(s_nm, e, eps_ir)}
    return {"s_nm": s_nm, "z0_nm": z0_nm, "rows": rows}


def orders_below(u):
    return float(np.log10(RHO_TARGET / (u / C_SI ** 2)))


# ------------------------------------------------------------------- driver
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--flat", action="store_true")
    ap.add_argument("--stack", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_DEFAULT), default=None)
    args = ap.parse_args()
    if not any((args.check, args.flat, args.stack, args.all)):
        args.all = True

    result = {
        "task": "P2 — Feibelman reflection-plane analysis for Ir",
        "date": "2026-08-25",
        "cpu_only": True,
        "conventions": {
            "rigid_shift_nm": "positive = plane INTO the bulk, s_eff = s+2*shift",
            "d_perp_nm": "positive = spill-OUT (centroid outside the jellium "
                         "edge) = plane into the gap = stronger binding",
            "map": "d_perp = d_par = delta  <=>  rigid shift = -delta "
                   "(EXACT; pins P1/P1b)",
        },
        "sources": {
            "fresnel_retarded": "Goncalves et al., Nat. Commun. 11, 366 (2020), "
                                "arXiv:1904.09279, Eq. (1)",
            "fresnel_nonretarded": "Rodriguez Echarri et al., Optica 8, 710 "
                                   "(2021), Eq. (1a); Zhang & Ding, PRL 134, "
                                   "146901 (2025) / arXiv:2403.11849, r_p^wd",
            "dispersion_model": "Mortensen et al., Nanophotonics 10, 3647 "
                                "(2021), arXiv:2103.00162, Eq. (13)",
            "kk_and_measurement": "arXiv:2409.16616 (PNAS 2025) Eq. (5a); "
                                  "Persson & Apell",
        },
        "ir_d_parameters_published": False,
        "K_MAX_validity": K_MAX,
    }

    print("=== P2 self-check ===")
    ok = check()
    result["self_check_pass"] = ok
    if args.check:
        return 0 if ok else 1
    if not ok:
        raise SystemExit("self-check FAILED — refusing to report numbers")

    if args.flat or args.all:
        t = flat_tables()
        print_flat(t)
        result["flat"] = t

    if args.stack or args.all:
        eq = {}
        if "flat" in result:
            for s in GAPS_NM:
                eq[s] = {
                    "const": result["flat"]["rows"][f"{s:g}"]["dpar_const"]
                    ["-0.1"]["equiv_rigid_shift_nm"],
                    "lra": result["flat"]["rows"][f"{s:g}"]["dpar_lra"]
                    ["-0.1"]["equiv_rigid_shift_nm"],
                }
        deltas = sorted({-0.1, -0.05, 0.0, 0.05, 0.1,
                         *[round(v, 5) for d in eq.values() for v in d.values()]})
        st = stack_tables(deltas)
        result["stack"] = {"rows": st, "equiv_shifts": eq}
        print("\n=== N8 STACK u(s, t*) under a rigid per-surface shift "
              "(period-preserving) ===")
        print(f"{'s (nm)':>7} {'t (nm)':>7} {'u0 (J/m^3)':>13} "
              f"{'-0.1 nm':>10} {'+0.1 nm':>10}   N8 §7.2 regression target")
        for s in GAPS_NM:
            r = st[f"{s:g}"]
            hi = r["deltas"]["-0.1"]["ratio"]
            lo = r["deltas"]["+0.1"]["ratio"]
            tgt = N8_PLANE_BAND.get(s)
            tt = (f"[{tgt[0] * 100:+.1f}%, {tgt[1] * 100:+.1f}%]" if tgt else "-")
            print(f"{s:7.2f} {r['t_nm']:7.3f} {r['u0_J_per_m3']:13.4e} "
                  f"{100 * (lo - 1):+9.1f}% {100 * (hi - 1):+9.1f}%   {tt}")

        reg = n8_regression()
        result["n8_regression"] = reg
        print("\n=== N8 §7.2 REGRESSION (SRM-centred band, tunneling as N8) ===")
        print(f"{'s (nm)':>7} {'t (nm)':>7} {'d_SRM':>8} {'this run':>20} "
              f"{'N8 published':>20} {'dev (pp)':>16}")
        for s in (0.7, 2.5, 5.0):
            r = reg[f"{s:g}"]
            b, p, d = r["band_pm0.1"], r["n8_published"], r["dev_pp"]
            print(f"{s:7.2f} {r['t_nm']:7.3f} {r['delta_srm_nm']:8.4f} "
                  f"[{b[0] * 100:+6.1f}%,{b[1] * 100:+7.1f}%] "
                  f"[{p[0] * 100:+6.1f}%,{p[1] * 100:+7.1f}%] "
                  f"[{d[0]:+6.2f},{d[1]:+6.2f}]")

        ds = dispersion_sensitivity()
        result["dispersion_sensitivity"] = ds
        print("\n=== DISPERSION-SCALE SENSITIVITY (s = 0.7 nm, z0 = -0.1 nm) ===")
        print(f"{'w_d / w_p':>10} {'|E| ratio':>11} {'equiv rigid shift (nm)':>24}")
        for k in ("0.25", "0.5", "1", "2", "4", "inf"):
            r = ds["rows"][k]
            print(f"{k:>10} {r['ratio']:11.4f} {r['equiv_rigid_shift_nm']:24.4f}")

        # headline floor bracket, in N8's own convention
        s, t = 0.7, 0.52
        import t1_floor_volumetric as FV                      # noqa: E402
        dsrm = FV.srm_shift_nm(s)
        u_ref = N8_FLOOR["u_J_per_m3"]
        d_lra = result["flat"]["rows"]["0.7"]["dpar_lra"]["-0.1"][
            "equiv_rigid_shift_nm"]
        d_const = result["flat"]["rows"]["0.7"]["dpar_const"]["-0.1"][
            "equiv_rigid_shift_nm"]
        scen = {
            "rigid_+-0.1 (N8, current)": 0.1,
            "d-par const |d_perp|=0.1 nm": d_const,
            "d-par LRA |z0|=0.1 nm": d_lra,
            "d-par LRA |z0|=0.3 nm": result["flat"]["rows"]["0.7"]["dpar_lra"]
            ["-0.3"]["equiv_rigid_shift_nm"],
        }
        head = {}
        for tun in (False, True):
            u0 = u_n8(s, t, dsrm, tun)
            for name, mag in scen.items():
                lo = u_n8(s, t, dsrm + mag, tun) / u0
                hi = u_n8(s, t, dsrm - mag, tun) / u0
                key = f"{name} [tun {'recharged' if tun else 'frozen (N8)'}]"
                head[key] = {
                    "equiv_shift_nm": mag,
                    "tunneling_recharged": tun,
                    "band_frac": [lo - 1, hi - 1],
                    "u_lo_J_per_m3": lo * u_ref, "u_hi_J_per_m3": hi * u_ref,
                    "orders_lo": orders_below(hi * u_ref),
                    "orders_hi": orders_below(lo * u_ref),
                }
        result["floor_bracket"] = {
            "n8_central_u_J_per_m3": u_ref,
            "n8_central_orders": N8_FLOOR["orders"],
            "scenarios": head,
        }
        print("\n=== FLOOR BRACKET at s = 0.7 nm "
              "(N8 central u = 1.456e7 J/m^3 = 12.64 orders) ===")
        print(f"{'scenario':<48} {'+-shift':>8} {'band':>20} "
              f"{'u range (J/m^3)':>24} {'orders':>15}")
        for name, h in head.items():
            print(f"{name:<48} {h['equiv_shift_nm']:8.4f} "
                  f"[{h['band_frac'][0] * 100:+6.1f}%,"
                  f"{h['band_frac'][1] * 100:+7.1f}%] "
                  f"[{h['u_lo_J_per_m3']:.2e},{h['u_hi_J_per_m3']:.2e}] "
                  f"{h['orders_lo']:.2f}-{h['orders_hi']:.2f}")

    if args.json:
        p = Path(args.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(result, indent=2) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
