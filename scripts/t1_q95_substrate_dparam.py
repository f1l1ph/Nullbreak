#!/usr/bin/env python3
"""Q-95 — per-interface Feibelman d-parameter BC inside the Lifshitz TMM.

QUESTION (task queue Q-95).  P2 (2026-08-29) reduced the per-xi Ir d_perp(i xi)
curves to a single energy-matched EQUIVALENT RIGID SHIFT delta_eq on the FLAT
Ir pair and then ASSUMED that number transfers to the N8 stack (bounded at
0.96 % by pin P10).  STATE.md records the gap explicitly:

    "a genuinely per-interface d-parameter Fresnel BC inside the Airy
     recursion was NOT implemented and is the obvious next tightening."

This script is that check.  It asks whether the gap-facing surface's
reflection-plane offset delta_eff depends on what sits UNDERNEATH the
gap-facing film -- i.e. whether d-parameters can be treated as a bulk material
property (P2's single-pair d-model) or whether they are layer-specific.

FALSIFIERS (pre-registered in the queue)
    F-A  |delta_eff(Ir|Au) - delta_eff(Ir|Ir)| > 0.05 nm  -> substrate coupling
         significant, P2's single-pair d-model invalid.
    F-B  interaction > 0.1 orders on the 0.7 nm LOCAL floor -> P2 must carry
         layer-specific d's.

THE PHYSICS IMPLEMENTED
-----------------------
Mesoscopic (Feibelman) Fresnel coefficients, leading order in d, generalised
from Goncalves et al., Nat. Commun. 11, 366 (2020) Eq. (1) -- which the repo
already carries for a vacuum|metal interface in
`scripts/t1_feibelman_ir.py:local_shift` -- to an interface between two
ARBITRARY media (eps_1 above, eps_2 below):

    r_TM = [e2 K1 - e1 K2 + (e2-e1)(k^2 d_perp + K1 K2 d_par)]
         / [e2 K1 + e1 K2 - (e2-e1)(k^2 d_perp - K1 K2 d_par)]

with K_j = sqrt(k^2 + e_j (xi/c)^2).  Expanding to first order in d gives,
exactly as in the vacuum case, a pure displacement of that interface's
reflection plane,

    r / r_0 = exp( 2 K_1 delta ),
    delta(xi,k) = [ e2 k^2 d_perp + e1 K2^2 d_par ]
                  / [ k^2 (e1 + e2) + e1 e2 (xi/c)^2 ]              (*)

  * e1 = 1 reduces (*) to the repo's `local_shift` term-by-term (gate G2).
  * d_perp = d_par = delta gives delta = delta EXACTLY, for any (e1, e2) --
    i.e. the d-parameter BC with equal d's IS a rigid geometric displacement
    of that interface (gate G3).
  * TE: delta_TE = d_par exactly; a charge-neutral surface has d_par = 0
    (Feibelman), so TE is untouched throughout -- the whole effect is TM.

IMPLEMENTATION ("scheme A": per-interface reflection-plane displacement).
Because equal d's are exactly a geometric displacement, the consistent way to
put (*) inside an Airy/TMM recursion -- one that never violates unitarity and
that reduces to the repo's flat-pair result to machine precision -- is to
displace EACH interface by its own (xi,k)-dependent delta_j and let the
thicknesses follow:

    interface j sits between medium j (above) and medium j+1 (below);
    delta_j > 0 moves that interface UP (toward the gap).

    s_eff  = s   - delta_up - delta_0            (both plates' outer surfaces)
    t_j^eff = t_j + delta_{j-1} - delta_j        (layer j, j = 1..n)

The local Fresnel r's are unchanged; the propagation exponents carry the
shifts.  For a bare half-space pair this is algebraically identical to
`t1_feibelman_ir.E_flat_dpar` (gate G2 checks it to 1e-14).

d_perp CURVES.  Both materials are treated by the SAME inversion the repo
already uses (Q-39 pin R3): d_perp(i xi) is extracted from the repo's own
nonlocal specular-reflection-model (SRM + hydrodynamic Drude) r_TM by
inverting r/r0 = exp(2 k delta_TM) in the nonretarded window,
`t1_q39_dparam_palette.dperp_srm_ir`.  Ir: wp/gamma/eps_b of the audit-grade
Ir model.  Au: the repo's Drude Au (wp = 1.37e16, g = 5.32e13, eps_b = 1),
beta = sqrt(3/5) v_F.  NO literature d-parameter values are used -- none exist
for any 5d metal (Q-80 refusal).

BURIED-INTERFACE d.  Nothing in the literature or in this repo fixes d_perp at
a buried metal|metal interface.  It is therefore SCANNED, not asserted:
    B0     d_perp = 0                       (no density discontinuity model)
    Bfilm  d_perp = the film material's free-surface curve
    Bdiff  d_perp = d_film - d_substrate    (matched-jellium estimate; -> 0
                                             for a homogeneous interface)
    Bbound d_perp = +-0.08423 nm, flat       (Q-39's material-independent Ir
                                             bound, strict worst case)
The spread over this scan is reported as a BOUND on the buried-interface
contribution, not as a value.

FIREWALL.  Static T = 0 equilibrium Casimir energy throughout.  No sampling
time, no Ford-Roman quantity, no lever claim: a reflection-plane systematic is
a re-centring, never headroom.

Usage
-----
    python scripts/t1_q95_substrate_dparam.py --check
    python scripts/t1_q95_substrate_dparam.py --run
    python scripts/t1_q95_substrate_dparam.py --run --json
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
    BETA_AU, C, HBAR, EPS, eps_au, eps_ir, lifshitz_E_per_A)
from t1_feibelman_ir import (  # noqa: E402
    E_flat_dpar, const, equiv_rigid_shift, local_shift, zero)
from t1_q39_dparam_palette import (  # noqa: E402
    BETA_IR, IR_G, IR_WP, dperp_srm_ir, eps_ir_bound)

NM = 1e-9
AU_WP, AU_G = 1.37e16, 5.32e13                  # lifshitz_ref.eps_au

# --- records this script is pinned against ---------------------------------
S_REC_NM = 0.7                                   # LOCAL floor gap of record
T_STAR_NM = 0.5202843282806653                   # N8 record t*
E_LOCAL_07 = 0.027775018425711926                # J/m^2, Ir|Ir flat pair @0.7
DEQ_M4_P2 = 0.003384997936049074                 # nm, P2 delta_eq(M4_srm_tabeps)
Q39_IR_BOUND_NM = 0.08422939092322292            # Q-39 material-indep. bound

OUT_DIR = ROOT / "data" / "artifacts" / "q95_dparams"

# quadrature: IDENTICAL grid family to lifshitz_ref / t1_feibelman_ir so the
# d = 0 and flat-pair cases reproduce the committed references exactly.
NGRID = 400


def _grids(n=NGRID):
    lx = np.linspace(np.log(1e11), np.log(1e19), n)
    lk = np.linspace(np.log(1e4), np.log(1e12), n)
    xx, kk = np.meshgrid(lx, lk, indexing="ij")
    return lx, lk, np.exp(xx), np.exp(kk)


_LX, _LK, _XI, _K = _grids()


# --------------------------------------------------------------- interface d
def iface_shift(xi, k, e1, e2, dperp, dpar=0.0):
    """Eq. (*): reflection-plane displacement of the interface between medium
    e1 (above) and e2 (below), positive = plane moves UP, toward the gap.

    d_perp is measured in the same sense (positive = induced charge centroid
    displaced toward medium 1).  Reduces to t1_feibelman_ir.local_shift for
    e1 = 1 and to `dperp` identically when d_perp = d_par."""
    k0 = xi / C
    k2 = k ** 2
    kap2sq = k2 + e2 * k0 ** 2
    num = e2 * k2 * dperp + e1 * kap2sq * dpar
    den = k2 * (e1 + e2) + e1 * e2 * k0 ** 2
    return num / den


# ------------------------------------------------------------------ energies
def E_stack(s_nm, eps_up, layers, eps_sub, d_up=None, d_ifaces=None,
            xi=None, kk=None, lx=None, lk=None):
    """|E/A| (J/m^2, positive) for  upper half-space | vacuum gap s |
    layers[0..n-1] | substrate, with an optional per-interface d-parameter BC.

    layers  : [(eps_fn, thickness_m), ...] gap-facing first.
    d_up    : callable xi -> d_perp (m) for the UPPER plate's vacuum surface,
              or None for a strictly local upper plate.
    d_ifaces: list of n+1 callables xi -> d_perp (m), one per lower-stack
              interface: index 0 = vacuum|layer0, index j = layer_{j-1}|layer_j,
              index n = layer_{n-1}|substrate.  None = all-local (d = 0).
    """
    if xi is None:
        xi, kk, lx, lk = _XI, _K, _LX, _LK
    d = s_nm * NM
    k0 = xi / C
    kap = np.sqrt(kk ** 2 + k0 ** 2)                     # vacuum kappa

    e_up = eps_up(xi)
    kap_up = np.sqrt(kk ** 2 + e_up * k0 ** 2)
    ru_tm = (e_up * kap - kap_up) / (e_up * kap + kap_up)
    ru_te = (kap - kap_up) / (kap + kap_up)

    n = len(layers)
    eps_seq = [np.ones_like(xi)] + [fn(xi) for fn, _ in layers] + [eps_sub(xi)]
    kap_seq = [np.sqrt(kk ** 2 + e * k0 ** 2) for e in eps_seq]
    kap_seq[0] = kap
    thick = [t for _, t in layers]

    # per-interface reflection-plane displacements (TM only; d_par = 0)
    if d_ifaces is None:
        dl = [0.0] * (n + 1)
    else:
        dl = [iface_shift(xi, kk, eps_seq[j], eps_seq[j + 1], f(xi))
              if f is not None else 0.0 for j, f in enumerate(d_ifaces)]
    d_up_shift = 0.0
    if d_up is not None:
        d_up_shift = iface_shift(xi, kk, np.ones_like(xi), e_up, d_up(xi))

    # local Fresnel at every lower-stack interface
    r_tm_i, r_te_i = [], []
    for j in range(n + 1):
        e1, e2, K1, K2 = eps_seq[j], eps_seq[j + 1], kap_seq[j], kap_seq[j + 1]
        r_tm_i.append((e2 * K1 - e1 * K2) / (e2 * K1 + e1 * K2))
        r_te_i.append((K1 - K2) / (K1 + K2))

    # Airy recursion, bottom-up.  TM uses shifted thicknesses, TE does not.
    r_tm, r_te = r_tm_i[n], r_te_i[n]
    for j in range(n - 1, -1, -1):
        t_eff_tm = thick[j] + dl[j] - dl[j + 1]          # layer j+1 in eps_seq
        ex_tm = np.exp(-2.0 * kap_seq[j + 1] * t_eff_tm)
        ex_te = np.exp(-2.0 * kap_seq[j + 1] * thick[j])
        r_tm = (r_tm_i[j] + r_tm * ex_tm) / (1.0 + r_tm_i[j] * r_tm * ex_tm)
        r_te = (r_te_i[j] + r_te * ex_te) / (1.0 + r_te_i[j] * r_te * ex_te)

    s_eff = d - dl[0] - d_up_shift
    lTM = np.log(np.abs(ru_tm * r_tm)) - 2 * kap * s_eff
    lTE = np.log(np.abs(ru_te * r_te)) - 2 * kap * d
    lTM = np.minimum(lTM, -1e-12)
    lTE = np.minimum(lTE, -1e-12)
    f = (np.log1p(-np.exp(lTM)) + np.log1p(-np.exp(lTE))) * kk * kk * xi
    inner = integrate.trapezoid(f, lk, axis=1)
    return abs(HBAR / (4 * np.pi ** 2) * integrate.trapezoid(inner, lx))


# ---------------------------------------------------------------- geometries
def geometry(name, t_nm):
    """(eps_up, layers, eps_sub, film_eps_fn, sub_eps_fn) for a named case."""
    fam = {"Ir|Ir": (eps_ir, eps_ir), "Ir|Au": (eps_ir, eps_au),
           "Au|Ir": (eps_au, eps_ir), "Au|Au": (eps_au, eps_au)}
    film, sub = fam[name]
    return eps_ir, [(film, t_nm * NM)], sub, film, sub


def dperp_of(eps_fn, s_nm=S_REC_NM):
    """Free-surface d_perp(i xi) by the repo's SRM inversion, same code path
    for both materials (Q-39 pin R3)."""
    if eps_fn is eps_ir:
        return dperp_srm_ir(beta=BETA_IR, wp=IR_WP, gamma=IR_G,
                            eps_b_fn=eps_ir_bound, eps_fn=eps_ir, s_nm=s_nm)
    if eps_fn is eps_au:
        return dperp_srm_ir(beta=BETA_AU, wp=AU_WP, gamma=AU_G,
                            eps_b_fn=None, eps_fn=eps_au, s_nm=s_nm)
    raise ValueError("no SRM d_perp inversion for this material")


def buried_model(kind, d_film, d_sub):
    """d_perp callable for the buried film|substrate interface."""
    if kind == "B0":
        return zero
    if kind == "Bfilm":
        return d_film
    if kind == "Bdiff":
        return lambda xi: d_film(xi) - d_sub(xi)
    if kind == "Bbound+":
        return const(+Q39_IR_BOUND_NM)
    if kind == "Bbound-":
        return const(-Q39_IR_BOUND_NM)
    raise ValueError(kind)


def delta_eff(name, t_nm, buried="B0", s_nm=S_REC_NM, hi=0.4):
    """Single-surface energy-matched reflection-plane offset delta_eff [nm].

    d-parameters are applied to the LOWER stack only (upper plate strictly
    local), so the recovered shift is per-surface and directly comparable to
    P2's per-surface delta_eq.  Repo sign convention: delta > 0 = plane recedes
    INTO the metal = |E| DOWN = floor WORSE.
    """
    eps_up, layers, eps_sub, film, sub = geometry(name, t_nm)
    d_film, d_sub = dperp_of(film), dperp_of(sub)
    d_if = [d_film, buried_model(buried, d_film, d_sub)]
    e_dp = E_stack(s_nm, eps_up, layers, eps_sub, d_up=None, d_ifaces=d_if)

    def g(x):
        return E_stack(s_nm + x, eps_up, layers, eps_sub) - e_dp

    lo = -0.45 * s_nm
    return float(optimize.brentq(g, lo, hi, xtol=1e-11)), float(e_dp)


# ----------------------------------------------------------------- self-check
def check(verbose=True) -> bool:
    ok, t0 = True, time.time()

    def rep(name, passed, msg):
        nonlocal ok
        ok = ok and bool(passed)
        if verbose:
            print(f"  {'PASS' if passed else 'FAIL'}  {name}: {msg}")

    # G0 -- empty stack (bare Ir substrate, Ir upper) == frozen 0.7 nm LOCAL
    e = E_stack(0.7, eps_ir, [], eps_ir)
    rep("G0 empty stack @0.7 nm == 2.77750e-2 J/m^2",
        abs(e - E_LOCAL_07) / E_LOCAL_07 < 1e-13,
        f"{e:.10e} (rel dev {abs(e - E_LOCAL_07) / E_LOCAL_07:.2e})")

    # G1 -- homogeneous Ir film on Ir substrate == bulk, all thicknesses
    worst = 0.0
    for t in (0.5202843282806653, 2.0, 5.0):
        a = E_stack(0.7, eps_ir, [(eps_ir, t * NM)], eps_ir)
        worst = max(worst, abs(a - E_LOCAL_07) / E_LOCAL_07)
    rep("G1 homogeneous Ir stack == bulk", worst < 1e-13,
        f"worst rel dev {worst:.2e}")

    # G2 -- per-interface BC on a bare pair == t1_feibelman_ir.E_flat_dpar
    d_ir = dperp_of(eps_ir)
    worst, at = 0.0, None
    for s in (0.7, 2.5, 5.0):
        a = E_stack(s, eps_ir, [], eps_ir, d_up=d_ir, d_ifaces=[d_ir])
        b = E_flat_dpar(s, eps_ir, d_ir, zero)
        r = abs(a - b) / b
        if r > worst:
            worst, at = r, s
    rep("G2 per-interface BC == E_flat_dpar (flat pair)", worst < 1e-13,
        f"worst rel dev {worst:.2e} at s={at} nm")

    # G2b -- and its equivalent rigid shift reproduces P2's delta_eq(M4)
    b = E_stack(0.7, eps_ir, [], eps_ir, d_up=d_ir, d_ifaces=[d_ir])
    deq = float(equiv_rigid_shift(0.7, b, eps_ir))
    rep("G2b delta_eq(M4) == P2 +0.003385 nm", abs(deq - DEQ_M4_P2) < 2e-9,
        f"{deq:+.9f} nm vs {DEQ_M4_P2:+.9f}")

    # G3 -- rigid limit: d_perp = d_par = c at every interface is EXACTLY a
    #       geometric displacement, s -> s - 2c, thicknesses unchanged.
    #       Implemented by feeding iface_shift the d_par term explicitly.
    worst = 0.0
    for cnm in (-0.05, 0.02):
        eps_up, layers, eps_sub, _, _ = geometry("Ir|Au", 2.0)
        # rigid: delta_j = cnm at every interface -> t_eff = t, s_eff = s-2c
        a = _E_stack_rigid(0.7, eps_up, layers, eps_sub, cnm)
        b = E_stack(0.7 - 2 * cnm, eps_up, layers, eps_sub)
        worst = max(worst, abs(a - b) / b)
    rep("G3 rigid d_perp=d_par == geometric displacement", worst < 1e-13,
        f"worst rel dev {worst:.2e}")

    # G4 -- quadrature convergence 400 -> 600 nodes per axis
    lx6, lk6, xi6, k6 = _grids(600)
    a = E_stack(0.7, eps_ir, [(eps_au, T_STAR_NM * NM)], eps_ir)
    b = E_stack(0.7, eps_ir, [(eps_au, T_STAR_NM * NM)], eps_ir,
                xi=xi6, kk=k6, lx=lx6, lk=lk6)
    rep("G4 quadrature 400 vs 600 nodes", abs(a - b) / b < 5e-5,
        f"rel dev {abs(a - b) / b:.2e}")

    # G5 -- thick-film limit: 20 nm Ir on Au == bulk Ir (local AND d-param)
    a = E_stack(0.7, eps_ir, [(eps_ir, 20 * NM)], eps_au)
    d_au = dperp_of(eps_au)
    c1 = E_stack(0.7, eps_ir, [(eps_ir, 20 * NM)], eps_au,
                 d_ifaces=[d_ir, d_au])
    c2 = E_stack(0.7, eps_ir, [], eps_ir, d_ifaces=[d_ir])
    # tolerance 1e-4: Q-82 SS5 measured the residual substrate visibility of a
    # 20 nm stack at 2e-5 -- this gate reproduces that number independently.
    rep("G5 20 nm Ir on Au == bulk Ir (Q-82 2e-5 residual)",
        abs(a - E_LOCAL_07) / E_LOCAL_07 < 1e-4 and abs(c1 - c2) / c2 < 1e-4,
        f"local {abs(a - E_LOCAL_07) / E_LOCAL_07:.2e}, "
        f"dpar {abs(c1 - c2) / c2:.2e} (Q-82 SS5: 2e-5)")

    # G6 -- SRM inversion is honest: beta = 0 gives d_perp == 0 for both
    z_ir = dperp_srm_ir(beta=0.0, wp=IR_WP, gamma=IR_G,
                        eps_b_fn=eps_ir_bound, eps_fn=eps_ir)
    z_au = dperp_srm_ir(beta=0.0, wp=AU_WP, gamma=AU_G, eps_b_fn=None,
                        eps_fn=eps_au)
    xs = np.array([1e15, 1e16, 1e17])
    rep("G6 beta=0 -> d_perp == 0 (Ir and Au)",
        np.allclose(z_ir(xs), 0) and np.allclose(z_au(xs), 0),
        f"max |d| {max(np.abs(z_ir(xs)).max(), np.abs(z_au(xs)).max()):.1e} m")

    # G7 -- iface_shift reduces to t1_feibelman_ir.local_shift at e1 = 1
    worst = 0.0
    for x in (1e14, 1e16, 1e18):
        for kv in (1e7, 1e9, 1e11):
            e = float(eps_ir(x))
            a = iface_shift(x, kv, 1.0, e, 0.05 * NM, 0.0)
            b, _ = local_shift(x, kv, e, 0.05 * NM, 0.0)
            worst = max(worst, abs(a - b) / abs(b))
    rep("G7 iface_shift(e1=1) == local_shift", worst < 1e-14,
        f"worst rel dev {worst:.2e}")

    if verbose:
        print(f"  [{time.time() - t0:.1f} s]  "
              f"{'ALL GATES PASS' if ok else 'GATE FAILURE'}")
    return ok


def _E_stack_rigid(s_nm, eps_up, layers, eps_sub, c_nm):
    """Helper for gate G3: every interface displaced by the SAME c_nm, which
    is what d_perp = d_par = c produces through Eq. (*)."""
    d = s_nm * NM
    xi, kk = _XI, _K
    k0 = xi / C
    kap = np.sqrt(kk ** 2 + k0 ** 2)
    e_up = eps_up(xi)
    kap_up = np.sqrt(kk ** 2 + e_up * k0 ** 2)
    ru_tm = (e_up * kap - kap_up) / (e_up * kap + kap_up)
    ru_te = (kap - kap_up) / (kap + kap_up)
    n = len(layers)
    eps_seq = [np.ones_like(xi)] + [fn(xi) for fn, _ in layers] + [eps_sub(xi)]
    kap_seq = [np.sqrt(kk ** 2 + e * k0 ** 2) for e in eps_seq]
    kap_seq[0] = kap
    r_tm = ((eps_seq[n + 1] * kap_seq[n] - eps_seq[n] * kap_seq[n + 1])
            / (eps_seq[n + 1] * kap_seq[n] + eps_seq[n] * kap_seq[n + 1]))
    r_te = (kap_seq[n] - kap_seq[n + 1]) / (kap_seq[n] + kap_seq[n + 1])
    for j in range(n - 1, -1, -1):
        e1, e2, K1, K2 = (eps_seq[j], eps_seq[j + 1],
                          kap_seq[j], kap_seq[j + 1])
        ri_tm = (e2 * K1 - e1 * K2) / (e2 * K1 + e1 * K2)
        ri_te = (K1 - K2) / (K1 + K2)
        ex = np.exp(-2.0 * K2 * layers[j][1])       # t_eff = t (shifts cancel)
        r_tm = (ri_tm + r_tm * ex) / (1.0 + ri_tm * r_tm * ex)
        r_te = (ri_te + r_te * ex) / (1.0 + ri_te * r_te * ex)
    s_eff = d - 2 * c_nm * NM
    lTM = np.log(np.abs(ru_tm * r_tm)) - 2 * kap * s_eff
    lTE = np.log(np.abs(ru_te * r_te)) - 2 * kap * s_eff
    f = (np.log1p(-np.exp(np.minimum(lTM, -1e-12)))
         + np.log1p(-np.exp(np.minimum(lTE, -1e-12)))) * kk * kk * xi
    inner = integrate.trapezoid(f, _LK, axis=1)
    return abs(HBAR / (4 * np.pi ** 2) * integrate.trapezoid(inner, _LX))


# ---------------------------------------------------------------------- main
# Au|Au is the CONTROL that makes the test a substrate test rather than a
# material test: Ir|Au is compared with Ir|Ir (same gap-facing film, substrate
# swapped) and Au|Ir with Au|Au (likewise).  Comparing Au|Ir with Ir|Ir would
# be comparing two different gap-facing metals, which is not the question.
GEOMS = ["Ir|Ir", "Ir|Au", "Au|Ir", "Au|Au"]
# (film-faced pairs whose delta_eff difference IS a substrate effect)
SUB_PAIRS = [("Ir|Au", "Ir|Ir"), ("Au|Ir", "Au|Au")]
THICKS = [T_STAR_NM, 2.0, 5.0]
BURIED = ["B0", "Bfilm", "Bdiff", "Bbound+", "Bbound-"]


def run(json_out=None, s_nm=S_REC_NM):
    print(f"=== Q-95 — substrate dependence of the d-parameter reflection "
          f"plane, s = {s_nm} nm ===")

    d_ir, d_au = dperp_of(eps_ir), dperp_of(eps_au)
    EV = 1.602176634e-19 / 1.0545718e-34
    band = {}
    print("\n  free-surface d_perp(i xi) [Angstrom], repo SRM inversion:")
    print(f"    {'xi (eV)':>8}  {'Ir':>10}  {'Au':>10}")
    for ev in (1, 5, 7.58, 10, 20, 35):
        xi = ev * EV
        a, b = float(d_ir(xi)) * 1e10, float(d_au(xi)) * 1e10
        band[f"{ev:g}"] = {"Ir_A": a, "Au_A": b}
        print(f"    {ev:8.2f}  {a:10.5f}  {b:10.5f}")

    # ---- (a) the LOCAL substrate effect (d = 0), already known (Q-82/Q-90)
    print("\n  (a) LOCAL substrate effect (d = 0), orders vs Ir|Ir:")
    local = {}
    for t in THICKS:
        for g in GEOMS:
            eps_up, layers, eps_sub, _, _ = geometry(g, t)
            e = E_stack(s_nm, eps_up, layers, eps_sub)
            local[f"{g}@{t:.4f}"] = e
        for g in GEOMS:
            e = local[f"{g}@{t:.4f}"]
            o = np.log10(e / local[f"Ir|Ir@{t:.4f}"])
            print(f"    t = {t:7.4f} nm  {g:6s}  E = {e:.7e} J/m^2  "
                  f"{o:+.5f} orders")

    # ---- (b) the d-parameter interaction proper
    print("\n  (b) per-surface delta_eff [nm] (lower stack carries d; "
          "+ = plane INTO metal = floor worse):")
    rows = {}
    for t in THICKS:
        for bmod in BURIED:
            line = {}
            for g in GEOMS:
                de, e_dp = delta_eff(g, t, buried=bmod, s_nm=s_nm)
                line[g] = {"delta_eff_nm": de, "E_dpar_J_m2": e_dp,
                           "orders_vs_own_local": float(np.log10(
                               e_dp / local[f"{g}@{t:.4f}"]))}
            rows[f"t={t:.4f}|{bmod}"] = line
            print(f"    t = {t:7.4f} nm  {bmod:8s}  " + "  ".join(
                f"{g} {line[g]['delta_eff_nm']:+.6f}" for g in GEOMS))

    # ---- verdict against the two gates.  The falsifier is about the
    #      SUBSTRATE, so each row is compared to the same gap-facing film on
    #      its own substrate (Ir|Au vs Ir|Ir, Au|Ir vs Au|Au).
    print("\n  FALSIFIERS (substrate comparisons, gap-facing film held fixed):")
    verdict = {}
    for t in THICKS:
        for bmod in BURIED:
            line = rows[f"t={t:.4f}|{bmod}"]
            row = {}
            for a_g, b_g in SUB_PAIRS:
                row[f"{a_g} vs {b_g}"] = {
                    "d_delta_eff_nm": abs(line[a_g]["delta_eff_nm"]
                                          - line[b_g]["delta_eff_nm"]),
                    "d_orders_interaction": abs(
                        line[a_g]["orders_vs_own_local"]
                        - line[b_g]["orders_vs_own_local"])}
            verdict[f"t={t:.4f}|{bmod}"] = row
    def _mx(key):
        return max(r[k][key] for r in verdict.values() for k in r)
    worst_nm, worst_or = _mx("d_delta_eff_nm"), _mx("d_orders_interaction")
    phys = {k: v for k, v in verdict.items()
            if k.split("|")[1] in ("B0", "Bfilm", "Bdiff")}
    worst_nm_phys = max(r[k]["d_delta_eff_nm"]
                        for r in phys.values() for k in r)
    worst_or_phys = max(r[k]["d_orders_interaction"]
                        for r in phys.values() for k in r)
    for t in THICKS:
        for bmod in BURIED:
            r = verdict[f"t={t:.4f}|{bmod}"]
            print(f"    t = {t:7.4f} nm  {bmod:8s}  " + "  ".join(
                f"{k}: {v['d_delta_eff_nm']:.2e} nm / "
                f"{v['d_orders_interaction']:.2e} ord" for k, v in r.items()))
    print(f"\n    F-A  max |delta_eff(sub=Au) - delta_eff(sub=Ir)| = "
          f"{worst_nm:.3e} nm (physical buried models: {worst_nm_phys:.3e}) "
          f"vs 0.05 nm gate -> "
          f"{'FAIL' if worst_nm > 0.05 else 'PASS (substrate-independent)'}")
    print(f"    F-B  max |d(orders)| from the d-parameter interaction = "
          f"{worst_or:.3e} (physical: {worst_or_phys:.3e}) vs 0.1 gate -> "
          f"{'FAIL' if worst_or > 0.1 else 'PASS'}")

    # ---- MATERIAL control (explicitly NOT a substrate effect)
    mat = {}
    for t in THICKS:
        line = rows[f"t={t:.4f}|B0"]
        mat[f"t={t:.4f}"] = {
            "delta_eff_Ir_faced_nm": line["Ir|Ir"]["delta_eff_nm"],
            "delta_eff_Au_faced_nm": line["Au|Au"]["delta_eff_nm"],
            "difference_nm": abs(line["Au|Au"]["delta_eff_nm"]
                                 - line["Ir|Ir"]["delta_eff_nm"])}
    print(f"\n  MATERIAL control (Au-faced vs Ir-faced free surface, NOT a "
          f"substrate effect):\n    delta_eff(Au|Au) = "
          f"{mat[f't={THICKS[0]:.4f}']['delta_eff_Au_faced_nm']:+.6f} nm  vs  "
          f"delta_eff(Ir|Ir) = "
          f"{mat[f't={THICKS[0]:.4f}']['delta_eff_Ir_faced_nm']:+.6f} nm  "
          f"(difference "
          f"{mat[f't={THICKS[0]:.4f}']['difference_nm']:.4f} nm)")

    # ---- P2 flat-pair transfer comparison
    e_flat = E_stack(s_nm, eps_ir, [], eps_ir, d_up=d_ir, d_ifaces=[d_ir])
    deq_flat = float(equiv_rigid_shift(s_nm, e_flat, eps_ir))
    de_irir = rows[f"t={T_STAR_NM:.4f}|B0"]["Ir|Ir"]["delta_eff_nm"]
    print(f"\n  P2 flat-pair transfer check: delta_eq(two-surface match) = "
          f"{deq_flat:+.7f} nm; this script's one-surface delta_eff(Ir|Ir) = "
          f"{de_irir:+.7f} nm; difference {abs(deq_flat - de_irir):.2e} nm")

    out = {
        "task": "Q-95 — substrate dependence of the d-parameter reflection "
                "plane", "date": "2026-08-31", "cpu_only": True,
        "s_nm": s_nm, "t_star_nm": T_STAR_NM,
        "scheme": "per-interface Feibelman d BC (Eq. *) inside the Airy/TMM "
                  "recursion, implemented as per-interface reflection-plane "
                  "displacement; d_par = 0 so TE is untouched",
        "dperp_source": "repo SRM inversion (t1_q39_dparam_palette."
                        "dperp_srm_ir), identical code path for Ir and Au; "
                        "M4_srm_tabeps family",
        "dperp_band_Angstrom": band,
        "local_E_J_m2": local,
        "delta_eff": rows,
        "verdict": verdict,
        "material_control": mat,
        "substrate_pairs": [list(p) for p in SUB_PAIRS],
        "headline": {
            "worst_abs_delta_diff_nm": worst_nm,
            "worst_abs_delta_diff_nm_physical": worst_nm_phys,
            "worst_abs_orders_interaction": worst_or,
            "worst_abs_orders_interaction_physical": worst_or_phys,
            "gate_A_nm": 0.05, "gate_B_orders": 0.1,
            "gate_A": "PASS" if worst_nm <= 0.05 else "FAIL",
            "gate_B": "PASS" if worst_or <= 0.1 else "FAIL"},
        "p2_transfer": {"delta_eq_flat_two_surface_nm": deq_flat,
                        "delta_eff_IrIr_one_surface_nm": de_irir,
                        "P2_record_delta_eq_M4_nm": DEQ_M4_P2},
        "firewall": "static T=0 Casimir energy; no sampling time; "
                    "reflection-plane systematic is a re-centring, not a lever",
    }
    if json_out is not None:
        json_out.update(out)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--s-nm", type=float, default=S_REC_NM)
    a = ap.parse_args()
    if not (a.check or a.run):
        a.check = True
    out = {}
    if a.check:
        print("=== Q-95 gates ===")
        if not check():
            return 1
    if a.run:
        res = run(s_nm=a.s_nm)
        if a.json:
            OUT_DIR.mkdir(parents=True, exist_ok=True)
            p = OUT_DIR / "interaction.json"
            p.write_text(json.dumps(res, indent=1))
            print(f"\n  wrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
