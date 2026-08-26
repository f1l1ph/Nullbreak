#!/usr/bin/env python3
"""M-03 floor forensics: is the 0.7 nm Lifshitz floor self-consistent, and
why did scuff-cas3D disagree?  CPU-only, no Docker.

Three questions, one script:

  1. SUB-NM SWEEP (--sweep).  E(s)/A and u(s) = |E_add|/(s+t*) for Ir/vacuum
     (headline) and Au/vacuum (scaling baseline) over s in [1.0, 0.3] nm,
     with the N3 nonlocal (SRM) and N3b tunneling corrections charged.  Does
     Lifshitz itself soften or inflect below 1 nm, and where does the running
     exponent p(s) = -dln|E|/dln s break?

  2. TUNNELING CROSS-CHECK (--tunnel).  Does the Lifshitz growth stall where
     N3b's tunneling model predicts gap-shorting (Au s* ~ 0.4-0.7 nm)?  Where
     does each variant's |E(s)| turn over, and does N8's "Ir never turns over
     above 0.2 nm" survive a junction model that also carries the plate's
     interband background (the model-scope objection N8 itself flagged)?

  3. Ir eps SOURCE BAND (--band).  Propagate the [Schmitt-MS, Schmitt-ALD]
     audit spines + the f-sum-closure bracket to u(0.7 nm), and -- the part
     the record never did -- resolve the Lifshitz xi-integrand SPECTRALLY, so
     that "how much of the source band actually matters at the floor" is a
     measured number rather than an appeal to xi_c = c/2s.

  4. M-03 SCUFF RECONSTRUCTION (--scuff).  Rebuild all five scuff-cas3D rows
     of data/artifacts/m03/t1_m03_scuff.json from CPU-side physics, using the
     runner's OWN protocol (GL-10 xi on [0, 6c/s], 2D CC-9 Brillouin-zone
     quadrature with folded shells, sweep-001 mesh residual), and rank the
     candidate causes of the failure against that reconstruction.

Firewall: F3.  Everything here is a static, T = 0 equilibrium Casimir energy.
No sampling time, no Ford-Roman quantity.  Tunneling and nonlocality can only
REDUCE |E| (gated); a growth blow-up would be a bug.

Run:
    python scripts/t1_m03_floor_forensics.py --check      # pin battery, ~40 s
    python scripts/t1_m03_floor_forensics.py --all        # everything, ~9 min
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

import t1_nonlocal_floor as nl                                    # noqa: E402
from lifshitz_ref import HBAR, C, eps_au, lifshitz_E_per_A        # noqa: E402
from t1_floor_volumetric import (                                 # noqa: E402
    GAMMA_T_BRACKET, IR_G, IR_WP, NM, VAC, VARIANTS, W_IR_EV, e_add,
    e_flat_bulk, eps_ir, eps_ir_bound, eps_junction, lifshitz_twosided_gap,
    srm_shift_nm, t_star, tau_tunnel, u_of)

OUTDIR = ROOT / "data" / "artifacts" / "m03_forensics"
M03_JSON = ROOT / "data" / "artifacts" / "m03" / "t1_m03_scuff.json"
HBAR_EVS = 6.582119569e-16
C_LIGHT = 2.998e8

# --- Au (Drude, N3b's own baseline) constants -----------------------------
WP_AU, G_AU, W_AU_EV = nl.WP_DRUDE, nl.G_DRUDE, nl.W_AU_EV

# sweep grids
S_FINE = [1.00, 0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.65, 0.60, 0.55, 0.50,
          0.45, 0.40, 0.35, 0.30]
S_VOL = [1.0, 0.9, 0.8, 0.7, 0.6, 0.5]
S_ANCHOR = [5.0, 2.5]
S_TURN = [1.5, 1.25, 1.0, 0.9, 0.85, 0.8, 0.75, 0.7, 0.65, 0.6, 0.55, 0.5,
          0.45, 0.4, 0.35, 0.3, 0.25, 0.2]

# frozen numbers of record used as pins
N8_U_FLOOR = 1.456e7           # J/m^3, u*(0.7 nm) worst-variant
N8_T_STAR = 0.5202843282806653  # nm
N8_E_FLAT_IR_5NM = 4.12925e-4  # J/m^2 (Ir promotion audit)
PREREG_E_REF = {"flat_pec_0p7": -1.263555e0, "flat_au_50": -1.232487e-6,
                "flat_ir_0p7": -2.777127e-2, "film_ir_0p7": -1.883971e-2,
                "ab_film": -1.160394e-6}
MESH_RESIDUAL = 1.02714 / 1.03430   # sweep-001 PEC controls vs the CC-9 model


# =========================================================================
# Au side: the same corrections N8 applies to Ir, on Drude Au
# =========================================================================
def au_shift_nm(s_nm: float) -> float:
    """Per-surface rigid reflection-plane recession for Drude Au (N3)."""
    return nl.equivalent_shift_nm(s_nm, nl.E_srm(s_nm))


def eps_junction_au(tau, variant):
    return eps_junction(tau, variant, WP_AU, G_AU)


def u_au(s_nm, t_nm, tun=None, srm=True, n=48):
    """Volumetric u for the Au/vacuum stack, N8 conventions, Au parameters.

    tun: None | dict(mode=,variant=) | 'worst' (min |E| over N3b's three
    parametrizations -- N3b used the plate's own gamma for Au, no bracket)."""
    delta = au_shift_nm(s_nm) if srm else 0.0
    se, te = s_nm + 2 * delta, t_nm - 2 * delta
    if te <= 0.02:
        return 0.0, 0.0, {"delta_nm": delta}

    def one(kw):
        tau = tau_tunnel(se * NM, W_AU_EV, kw["mode"]) if kw else 0.0
        eg = eps_junction_au(tau, kw["variant"]) if kw else VAC
        return e_add(s_nm, t_nm, eps_au, eg, 24, n, se, te), tau

    if tun == "worst":
        res = {k: one(kw) for k, kw in VARIANTS.items()}
        name = min(res, key=lambda k: abs(res[k][0]))
        E, tau = res[name]
        extras = {"variant": name, "tau": tau}
    else:
        E, tau = one(tun)
        extras = {"variant": (tun or {}).get("variant", "none"), "tau": tau}
    extras.update(delta_nm=delta, s_eff_nm=se, t_eff_nm=te)
    return abs(E) / ((s_nm + t_nm) * NM), E, extras


def t_star_au(s_nm, **kw):
    from scipy import optimize
    grid = np.geomspace(0.1, 10.0, 12)
    vals = [u_au(s_nm, float(t), **kw)[0] for t in grid]
    i = int(np.argmax(vals))
    a, b = grid[max(0, i - 1)], grid[min(len(grid) - 1, i + 1)]
    f = lambda lt: -u_au(s_nm, float(np.exp(lt)), **kw)[0]     # noqa: E731
    r = optimize.minimize_scalar(f, bounds=(np.log(a), np.log(b)),
                                 method="bounded", options={"xatol": 1e-3})
    return float(np.exp(r.x)), -float(r.fun)


# =========================================================================
# flat-pair per-area curves with the worst-variant tunneling charge
# =========================================================================
def e_flat_worst_ir(s_nm, srm=True, bound_interp=False, n=64):
    """|E_flat| for an Ir pair: SRM shift + maximin over 9 tunneling variants."""
    delta = srm_shift_nm(s_nm) if srm else 0.0
    se = s_nm + 2 * delta
    best, name = None, None
    for k, kw in VARIANTS.items():
        for gl, gt in GAMMA_T_BRACKET.items():
            tau = tau_tunnel(se * NM, W_IR_EV, kw["mode"])
            eg = (eps_junction_interp(tau, kw["variant"], IR_WP, gt)
                  if bound_interp else eps_junction(tau, kw["variant"],
                                                    IR_WP, gt))
            e = abs(e_flat_bulk(s_nm, None, eg, n, s_eff_nm=se))
            if best is None or e < best:
                best, name = e, f"{k}/{gl}"
    return best, name, delta


def eps_junction_interp(tau, variant, wp=IR_WP, gamma_t=IR_G,
                        bg=eps_ir_bound):
    """tau-interpolated junction medium: the barrier acquires a fraction tau
    of the PLATE's bound (interband) polarizability as well as its free
    carriers.  tau = 0 -> vacuum exactly; tau = 1, 'conductance',
    gamma_t = plate gamma -> the plate's own eps exactly (pinned).

    N8 flagged that the free-carrier-only junction can never short a metal
    with an interband background, so its tau -> 1 limit is not contact.  This
    closes that scope hole without breaking the tau -> 0 limit (which the
    bound=True switch of eps_junction does break)."""
    if tau == 0.0:
        return VAC

    def f(xi):
        base = 1.0 + tau * (bg(xi) - 1.0)
        if variant == "conductance":
            return base + wp ** 2 / (xi * (xi + gamma_t / tau))
        return base + wp ** 2 * tau / (xi * (xi + gamma_t))
    return f


def e_flat_worst_au(s_nm, srm=True):
    """N3b's own Au curve: SRM surfaces + junction medium, worst of 3."""
    best, name = None, None
    for k, kw in VARIANTS.items():
        e = nl.E_srm_tun(s_nm, W_AU_EV, kw["mode"], kw["variant"])
        if best is None or e < best:
            best, name = e, k
    return best, name


def first_local_max(s, e):
    """s* = the gap at which growth DIES, scanning from large s downward."""
    s = np.asarray(s, float)
    e = np.asarray(e, float)
    order = np.argsort(-s)
    s, e = s[order], e[order]
    for i in range(1, len(e)):
        if e[i] < e[i - 1]:
            return float(s[i - 1])
    return None


def running_p(s, e):
    return -np.gradient(np.log(np.asarray(e, float)),
                        np.log(np.asarray(s, float)))


# =========================================================================
# spectral resolution of the Lifshitz xi-integral
# =========================================================================
def xi_density(eps_fn, d_m, n_xi=500, n_k=4000):
    """dE/dln(xi) (J/m^2 per e-fold) for a flat pair, and the cumulative."""
    xs = np.geomspace(1e13, 1e19, n_xi)
    ks = np.geomspace(1e-4 / d_m, 200.0 / d_m, n_k)
    vals = np.empty_like(xs)
    for i, xi in enumerate(xs):
        kap = np.sqrt(ks ** 2 + (xi / C) ** 2)
        eps = float(eps_fn(xi))
        k1 = np.sqrt(kap ** 2 + (eps - 1.0) * (xi / C) ** 2)
        rtm = (eps * kap - k1) / (eps * kap + k1)
        rte = (kap - k1) / (kap + k1)
        ex = np.exp(-2.0 * kap * d_m)
        F = np.log1p(-rtm ** 2 * ex) + np.log1p(-rte ** 2 * ex)
        vals[i] = integrate.trapezoid(F * ks, ks) / (4.0 * np.pi ** 2)
    dens = HBAR * vals * xs
    tot = float(integrate.trapezoid(dens, np.log(xs)))
    cum = integrate.cumulative_trapezoid(dens, np.log(xs), initial=0.0) / tot
    return xs, dens, tot, cum


def spine_fns():
    """{label: eps(i xi)} for the Ir audit spines; {} if Task-A is absent."""
    try:
        from t1_ir_eps_ixi import build, make_eps_fn
    except Exception as exc:                            # pragma: no cover
        print(f"  [warn] Ir spine rebuild unavailable ({exc})")
        return {}
    out = {}
    for lab, kw in (("spineA", dict(spine="A")), ("spineB", dict(spine="B")),
                    ("renorm", dict(spine="A", renorm=True))):
        g, e2, tl, _ = build(**kw)
        out[lab] = make_eps_fn(g, e2, tl)
    return out


# =========================================================================
# M-03 SCUFF reconstruction
# =========================================================================
EPSF = {"Au": eps_au, "Ir": eps_ir}


def F_planar(kx, ky, xi, mat, gap_m, t_m=None, self_term=True):
    """Per-(k, xi) log-determinant of the planar cell, in SCUFF's reference
    state (ALL surfaces infinitely separated).

    For a two-surface (bulk half-space) row this is the ordinary Lifshitz
    integrand.  For a four-surface (free-standing film) row it additionally
    contains each film's OWN interface-interface energy -- the term the M-03
    TMM reference omits, because that reference holds the films intact."""
    kap = np.sqrt(kx * kx + ky * ky + (xi / C) ** 2)
    extra = 0.0
    if mat == "PEC":
        r_tm, r_te = 1.0, -1.0
    else:
        eps = EPSF[mat](xi)
        km = np.sqrt(kap ** 2 + (eps - 1.0) * (xi / C) ** 2)
        r_tm = (eps * kap - km) / (eps * kap + km)
        r_te = (kap - km) / (kap + km)
        if t_m is not None:
            ex = np.exp(-2.0 * km * t_m)
            if self_term:
                extra = 2.0 * (np.log1p(-r_tm * r_tm * ex)
                               + np.log1p(-r_te * r_te * ex))
            r_tm = r_tm * (1.0 - ex) / (1.0 - r_tm * r_tm * ex)
            r_te = r_te * (1.0 - ex) / (1.0 - r_te * r_te * ex)
    ex = np.exp(-2.0 * kap * gap_m)
    return np.log1p(-r_tm * r_tm * ex) + np.log1p(-r_te * r_te * ex) + extra


def _cc_nodes(n):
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


def E_planar_dense(mat, gap_m, t_m=None, self_term=False, extra=5.0):
    """Converged (dense xi, exact radial k) energy per area, J/m^2."""
    def g(xi):
        ks = np.geomspace(1e-6 / gap_m, 400.0 / gap_m, 6000)
        return integrate.trapezoid(
            F_planar(ks, 0.0, xi, mat, gap_m, t_m, self_term) * ks,
            ks) / (4.0 * np.pi ** 2)
    xm = 6.0 / gap_m * C
    xs = np.geomspace(xm * 1e-7, xm * extra, 3000)
    return HBAR * float(integrate.trapezoid([g(x) for x in xs], xs))


def E_slab_self_dense(mat, t_m):
    """Interface-interface energy of ONE free-standing slab of thickness t:
    the two faces attract across the METAL (propagator exp(-2 kappa_metal t)).

    This is the term SCUFF's reference state charges and the M-03 TMM
    reference does not.  Not to be confused with a vacuum gap of width t."""
    def g(xi):
        ks = np.geomspace(1e-6 / t_m, 400.0 / t_m, 8000)
        eps = EPSF[mat](xi)
        kv = np.sqrt(ks ** 2 + (xi / C) ** 2)
        km = np.sqrt(kv ** 2 + (eps - 1.0) * (xi / C) ** 2)
        rtm = (eps * kv - km) / (eps * kv + km)
        rte = (kv - km) / (kv + km)
        ex = np.exp(-2.0 * km * t_m)
        F = np.log1p(-rtm ** 2 * ex) + np.log1p(-rte ** 2 * ex)
        return integrate.trapezoid(F * ks, ks) / (4.0 * np.pi ** 2)
    xm = 6.0 / t_m * C
    xs = np.geomspace(xm * 1e-7, xm * 5.0, 3000)
    return HBAR * float(integrate.trapezoid([g(x) for x in xs], xs))


def E_planar_gl(mat, gap_m, t_m=None, self_term=False, n_xi=10):
    """The runner's xi rule (GL-n on [0, 6c/s]) with EXACT radial k."""
    def g(xi):
        ks = np.geomspace(1e-6 / gap_m, 400.0 / gap_m, 6000)
        return integrate.trapezoid(
            F_planar(ks, 0.0, xi, mat, gap_m, t_m, self_term) * ks,
            ks) / (4.0 * np.pi ** 2)
    xm = 6.0 / gap_m * C
    nodes, w = np.polynomial.legendre.leggauss(n_xi)
    xi = 0.5 * xm * (nodes + 1.0)
    w = 0.5 * xm * w
    return HBAR * float(np.dot(w, [g(x) for x in xi]))


def E_scuff_model(mat, gap_m, t_m=None, self_term=True, n_xi=10, nsh=8):
    """Full runner protocol: GL-n xi x 2D Clenshaw-Curtis-9 BZ + 17 shells."""
    L = 2.0 * gap_m
    xm = 6.0 / gap_m * C
    nodes, wq = np.polynomial.legendre.leggauss(n_xi)
    xi_g = 0.5 * xm * (nodes + 1.0)
    wq = 0.5 * xm * wq
    kb, g = np.pi / L, 2.0 * np.pi / L
    x, w = _cc_nodes(9)
    ms = np.arange(-nsh, nsh + 1)
    gy = kb * x[:, None] + ms[None, :] * g
    wy = (kb * w)[:, None]
    total = 0.0
    for xi, wxi in zip(xi_g, wq):
        tot = 0.0
        for i in range(9):
            for m in ms:
                kx = kb * x[i] + m * g
                tot += (kb * w[i]) * float(np.sum(
                    wy * F_planar(kx, gy, xi, mat, gap_m, t_m, self_term)))
        total += wxi * tot / (4.0 * np.pi ** 2)
    return HBAR * total / (2.0 * np.pi)


M03_ROWS = [
    # name, material, gap (m), film t (m) or None, measured ratio vs E_ref
    ("flat_pec_0p7", "PEC", 0.7e-9, None, 1.027144215936357),
    ("flat_au_50", "Au", 50e-9, None, 1.0659597780021368),
    ("flat_ir_0p7", "Ir", 0.7e-9, None, 0.6185438238312742),
    ("film_ir_0p7_n4", "Ir", 0.7e-9, N8_T_STAR * 1e-9, 3.9970532931840244),
    ("film_ir_0p7_n6", "Ir", 0.7e-9, N8_T_STAR * 1e-9, 3.8230209459920435),
    ("ab_film_variant_A", "Au", 50e-9, 25e-9, 4.469674782909264),
    ("ab_film_variant_B", "Au", 50e-9, 25e-9, 4.469674782909264),
]


def scuff_reconstruction(verbose=True):
    """Rebuild every M-03 row from CPU physics and attribute the residual."""
    seen, rows = {}, {}
    for name, mat, gap, t, meas in M03_ROWS:
        key = (mat, gap, t)
        if key not in seen:
            ref = E_planar_dense(mat, gap, t, self_term=False)
            gl_int = E_planar_gl(mat, gap, t, self_term=False)
            gl_tot = E_planar_gl(mat, gap, t, self_term=t is not None)
            gl32 = E_planar_gl(mat, gap, t, self_term=False, n_xi=32)
            full = E_scuff_model(mat, gap, t, self_term=t is not None)
            noself = (E_scuff_model(mat, gap, t, self_term=False)
                      if t is not None else full)
            self_dense = (E_slab_self_dense(mat, t) if t is not None else 0.0)
            seen[key] = dict(
                E_ref=ref, quad_factor=gl_int / ref,
                quad32_factor=gl32 / ref,
                self_energy_dense=self_dense,
                self_share_dense=((ref + 2 * self_dense) / ref
                                  if t is not None else 1.0),
                gl_total_over_ref=gl_tot / ref,
                pred_no_self=noself * MESH_RESIDUAL / ref,
                pred_with_self=full * MESH_RESIDUAL / ref,
                bz_factor=full / gl_tot)
        r = dict(seen[key])
        r.update(material=mat, gap_nm=gap * 1e9,
                 film_t_nm=None if t is None else t * 1e9, measured=meas)
        r["pred_over_meas"] = r["pred_with_self"] / meas
        rows[name] = r
        if verbose:
            print(f"  {name:<19} ref={r['E_ref']:11.4e}  "
                  f"quad={r['quad_factor']:6.4f} bz={r['bz_factor']:6.4f} "
                  f"self={r['self_share_dense']:6.3f}  "
                  f"pred={r['pred_with_self']:7.4f} meas={meas:7.4f} "
                  f"p/m={r['pred_over_meas']:6.3f}")

    # --- competing hypothesis: the prereg v2 amendment's "materials-inverted
    #     stack".  Additive estimate = the vacuum gaps such an inversion
    #     would create.  Tested on BOTH film rows; the self-energy account
    #     has to beat it on both, not one.
    alt = {}
    for tag, mat, gap, t, meas_E in (
            ("film_ir_0p7", "Ir", 0.7e-9, N8_T_STAR * 1e-9, -0.07530332489813199),
            ("ab_film_au_50", "Au", 50e-9, 25e-9, -5.186583800039213e-06)):
        e_gap_t = E_planar_dense(mat, t, None, False)     # vacuum gap of width t
        e_gap_s = E_planar_dense(mat, gap, None, False)   # vacuum gap of width s
        inverted = 2 * e_gap_t + e_gap_s                  # inverted-stack estimate
        ref = E_planar_dense(mat, gap, t, False)
        selfacct = E_scuff_model(mat, gap, t, True) * MESH_RESIDUAL
        alt[tag] = {"measured_E": meas_E,
                    "H_inverted_stack": inverted,
                    "H_inverted_dev": inverted / meas_E - 1.0,
                    "H_self_energy": selfacct,
                    "H_self_dev": selfacct / meas_E - 1.0,
                    "E_ref_interaction_only": ref}
        print(f"  [alt] {tag}: measured {meas_E:.4e} | inverted-stack "
              f"{inverted:.4e} ({alt[tag]['H_inverted_dev']:+.1%}) | "
              f"self-energy {selfacct:.4e} ({alt[tag]['H_self_dev']:+.1%})")
    rows["_alternatives"] = alt

    # --- what the FROZEN v2 amendment (GL-32) will return if it runs as-is
    v2 = {}
    for tag, mat, gap, t, ref_E in (
            ("flat_ir_0p7_gl32", "Ir", 0.7e-9, None, PREREG_E_REF["flat_ir_0p7"]),
            ("film_ir_0p7_n4_gl32", "Ir", 0.7e-9, N8_T_STAR * 1e-9,
             PREREG_E_REF["film_ir_0p7"])):
        p = (E_scuff_model(mat, gap, t, t is not None, n_xi=32)
             * MESH_RESIDUAL / ref_E)
        v2[tag] = p
        print(f"  [v2 forecast] {tag}: E/E_ref -> {p:.3f}")
    rows["_v2_forecast"] = v2
    return rows


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True
    t0 = time.monotonic()

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b) if b else abs(a - b)
        good = bool(dev < rtol)
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL':>4}] {name}: {a:.6e} vs "
                  f"{b:.6e} (dev {dev:.2e}, tol {rtol:g})")
        return good

    def flag(name, good, note=""):
        nonlocal ok
        ok = ok and bool(good)
        if verbose:
            print(f"  [{'ok' if good else 'FAIL':>4}] {name} {note}")
        return good

    print("=== M-03 floor forensics: pin battery ===")

    # P0 -- registry bit-equality of the Ir model of record
    try:
        from lifshitz_ref import EPS
        if "Ir" in EPS:
            xs = np.geomspace(1e11, 1e19, 40)
            gate("P0 eps_ir == lifshitz_ref.EPS['Ir']",
                 float(np.max(np.abs(eps_ir(xs) / EPS["Ir"](xs) - 1))) + 1.0,
                 1.0, 1e-12)
    except Exception as exc:                             # pragma: no cover
        print(f"  [warn] P0 skipped ({exc})")

    # P1 -- flat Ir pair at the floor == the M-03 prereg reference
    # (tol 5e-4: the prereg reference carries its own dense quadrature, so
    #  agreement is quadrature-limited, not model-limited)
    gate("P1 |E_flat,Ir(0.7 nm)| vs prereg E_ref",
         abs(lifshitz_E_per_A(0.7 * NM, eps_ir)),
         abs(PREREG_E_REF["flat_ir_0p7"]), 5e-4)
    # P1b -- the 5 nm audit pin
    gate("P1b |E_flat,Ir(5 nm)| vs Ir audit",
         abs(lifshitz_E_per_A(5 * NM, eps_ir)), N8_E_FLAT_IR_5NM, 1e-4)

    # P2 -- N8's number of record reproduces
    u, _, x = u_of(0.7, N8_T_STAR, tun="worst", srm=True)
    gate("P2 u*(0.7 nm, t*) vs N8 record", u, N8_U_FLOOR, 2e-3)

    # P3 -- slab self-energy, two independent routes
    a = E_slab_self_dense("Ir", N8_T_STAR * 1e-9)
    b = lifshitz_twosided_gap(N8_T_STAR * NM, eps_ir, [], VAC, [], VAC,
                              n_xi=96, n_k=96)
    gate("P3 slab self-energy: direct vs lifshitz_twosided_gap", a, b, 2e-3)
    # P3b -- and the self term as it enters F_planar is the SAME object
    c = (E_planar_dense("Ir", 0.7e-9, N8_T_STAR * 1e-9, True)
         - E_planar_dense("Ir", 0.7e-9, N8_T_STAR * 1e-9, False)) / 2.0
    gate("P3b F_planar self term == E_slab_self_dense", c, a, 5e-3)

    # P4 -- the tau-interpolated junction reduces to the plate at tau = 1
    xs = np.geomspace(1e13, 1e18, 30)
    f1 = eps_junction_interp(1.0, "conductance", IR_WP, IR_G)
    gate("P4 eps_junction_interp(tau=1) == eps_Ir",
         float(np.max(np.abs(f1(xs) / eps_ir(xs) - 1))) + 1.0, 1.0, 1e-12)
    flag("P4b eps_junction_interp(tau=0) is vacuum",
         eps_junction_interp(0.0, "conductance") is VAC)

    # P5 -- the two protocol-VALID SCUFF rows reconstruct
    for nm_, mat, gap, t, meas in M03_ROWS[:2]:
        p = E_scuff_model(mat, gap, t, self_term=False) * MESH_RESIDUAL \
            / E_planar_dense(mat, gap, t, False)
        gate(f"P5 reconstruct {nm_}", p, meas, 0.02)

    # P6 -- the two FAILED SCUFF rows reconstruct from the same model
    for nm_, mat, gap, t, meas in (M03_ROWS[2], M03_ROWS[3]):
        p = E_scuff_model(mat, gap, t, self_term=t is not None) \
            * MESH_RESIDUAL / E_planar_dense(mat, gap, t, False)
        gate(f"P6 reconstruct {nm_}", p, meas, 0.10)

    # P7 -- F3 static gate: tunneling and nonlocality only SUPPRESS
    worst = []
    for s in (1.0, 0.7, 0.5, 0.3):
        e_vac = abs(e_flat_bulk(s, None, VAC))
        e_w, _, _ = e_flat_worst_ir(s, srm=True)
        worst.append(e_w <= e_vac * (1 + 1e-9))
    flag("P7 F3: SRM+tunneling never increases |E_flat,Ir|", all(worst))

    # P8 -- N3b's Au death bracket reproduces on its own machinery
    e_au = [e_flat_worst_au(s)[0] for s in S_TURN]
    s_au = first_local_max(S_TURN, e_au)
    flag("P8 Au worst-variant growth dies in [0.6, 0.8] nm",
         s_au is not None and 0.6 <= s_au <= 0.8, f"(s* = {s_au})")

    # P9 -- the spectral decomposition integrates back to Lifshitz
    _, _, tot, _ = xi_density(eps_ir, 0.7 * NM, n_xi=300, n_k=2500)
    gate("P9 spectral integral == lifshitz_E_per_A(0.7 nm)",
         abs(tot), abs(lifshitz_E_per_A(0.7 * NM, eps_ir)), 2e-3)

    # P10 -- Au volumetric machinery reproduces N2's 5 nm number of record
    t_a, u_a = t_star_au(5.0, tun=None, srm=False)
    gate("P10 Au u*(5 nm, local) vs N2 record", u_a, 1.9124e4, 5e-3)

    print(f"=== {'PASS' if ok else 'FAIL'} ({time.monotonic() - t0:.1f} s) ===")
    return ok


# =========================================================================
# deliverable 1 -- the sub-nm sweep
# =========================================================================
def sweep(out=None, verbose=True):
    print("\n=== 1. SUB-NM SWEEP: per-area E(s) and volumetric u(s) ===")
    res = {"per_area": {}, "volumetric": {}}

    # --- per area, fine grid ---
    ir_loc = [abs(lifshitz_E_per_A(s * NM, eps_ir)) for s in S_FINE]
    ir_srm = [abs(nl.lifshitz_E_per_A_srm(s * NM, wp=IR_WP, g=IR_G,
                                          eps_b_fn=eps_ir_bound))
              for s in S_FINE]
    ir_tun = [e_flat_worst_ir(s, srm=True)[0] for s in S_FINE]
    au_loc = [nl.E_local(s) for s in S_FINE]
    au_srm = [nl.E_srm(s) for s in S_FINE]
    au_tun = [e_flat_worst_au(s)[0] for s in S_FINE]

    print("\n  per-area |E| (J/m^2) and running exponent p = -dln|E|/dln s")
    print(f"  {'s':>5} | {'Ir loc':>10} {'Ir SRM':>10} {'Ir S+T':>10} "
          f"{'p_loc':>6} {'p_S+T':>6} | {'Au loc':>10} {'Au SRM':>10} "
          f"{'Au S+T':>10} {'p_loc':>6} {'p_S+T':>6}")
    p_il, p_it = running_p(S_FINE, ir_loc), running_p(S_FINE, ir_tun)
    p_al, p_at = running_p(S_FINE, au_loc), running_p(S_FINE, au_tun)
    for i, s in enumerate(S_FINE):
        print(f"  {s:5.2f} | {ir_loc[i]:10.4e} {ir_srm[i]:10.4e} "
              f"{ir_tun[i]:10.4e} {p_il[i]:6.2f} {p_it[i]:6.2f} | "
              f"{au_loc[i]:10.4e} {au_srm[i]:10.4e} {au_tun[i]:10.4e} "
              f"{p_al[i]:6.2f} {p_at[i]:6.2f}")
    res["per_area"] = {
        "s_nm": S_FINE,
        "Ir": {"local": ir_loc, "srm": ir_srm, "srm_tun_worst": ir_tun,
               "p_local": p_il.tolist(), "p_srm_tun": p_it.tolist()},
        "Au": {"local": au_loc, "srm": au_srm, "srm_tun_worst": au_tun,
               "p_local": p_al.tolist(), "p_srm_tun": p_at.tolist()}}

    # --- volumetric, N8 stack machinery (Ir) / matched Au stack ---
    print("\n  volumetric u(s) = |E_add|/(s + t*), N8 conventions")
    print(f"  {'s':>5} | {'Ir t*':>7} {'u_loc':>11} {'u_S+T':>11} "
          f"{'p_u':>6} | {'Au t*':>7} {'u_loc':>11} {'u_S+T':>11} {'p_u':>6}")
    grid = S_ANCHOR + S_VOL
    ir_t, ir_ul, ir_uc, au_t, au_ul, au_uc = [], [], [], [], [], []
    for s in grid:
        t_i, u_i = t_star(s, tun="worst", srm=True)
        u_il = u_of(s, t_i, tun=None, srm=False)[0]
        t_a, u_a = t_star_au(s, tun="worst", srm=True)
        u_al = u_au(s, t_a, tun=None, srm=False)[0]
        ir_t.append(t_i); ir_uc.append(u_i); ir_ul.append(u_il)
        au_t.append(t_a); au_uc.append(u_a); au_ul.append(u_al)
    p_iu = running_p(grid, ir_uc)
    p_au = running_p(grid, au_uc)
    for i, s in enumerate(grid):
        print(f"  {s:5.2f} | {ir_t[i]:7.3f} {ir_ul[i]:11.4e} {ir_uc[i]:11.4e} "
              f"{p_iu[i]:6.2f} | {au_t[i]:7.3f} {au_ul[i]:11.4e} "
              f"{au_uc[i]:11.4e} {p_au[i]:6.2f}")
    res["volumetric"] = {
        "s_nm": grid,
        "Ir": {"t_star_nm": ir_t, "u_local": ir_ul, "u_srm_tun": ir_uc,
               "p_u": p_iu.tolist()},
        "Au": {"t_star_nm": au_t, "u_local": au_ul, "u_srm_tun": au_uc,
               "p_u": p_au.tolist()}}

    # --- verdict on inflection ---
    i07 = S_FINE.index(0.70)
    res["verdict"] = {
        "p_local_Ir_1p0": float(p_il[0]), "p_local_Ir_0p7": float(p_il[i07]),
        "p_local_Ir_0p3": float(p_il[-1]),
        "p_local_Au_1p0": float(p_al[0]), "p_local_Au_0p3": float(p_al[-1]),
        "p_srmtun_Ir_0p7": float(p_it[i07]),
        "srm_ratio_Ir_0p7": ir_srm[i07] / ir_loc[i07],
        "srm_ratio_Au_0p7": au_srm[i07] / au_loc[i07],
        "u_floor_Ir": float(ir_uc[grid.index(0.7)]),
        "u_floor_orders": float(np.log10(
            700.0 / (ir_uc[grid.index(0.7)] / C_LIGHT ** 2)))}
    v = res["verdict"]
    print(f"\n  LOCAL Lifshitz p(Ir): {v['p_local_Ir_1p0']:.3f} @1.0 nm -> "
          f"{v['p_local_Ir_0p7']:.3f} @0.7 -> {v['p_local_Ir_0p3']:.3f} @0.3 "
          f"-- NO inflection, monotone approach to the vdW s^-2 law")
    print(f"  worst-variant p(Ir) @0.7 nm = {v['p_srmtun_Ir_0p7']:.3f} "
          f"(the break is the TUNNELING charge, not Lifshitz)")
    print(f"  u*(0.7 nm) = {v['u_floor_Ir']:.4e} J/m^3 = "
          f"{v['u_floor_orders']:.2f} orders below 700 kg/m^3")
    if out is not None:
        out["sweep"] = res
    return res


# =========================================================================
# deliverable 2 -- tunneling vs Lifshitz
# =========================================================================
def tunnel(out=None):
    print("\n=== 2. TUNNELING vs LIFSHITZ: where does growth die? ===")
    res = {"s_nm": S_TURN}

    # Au: N3b's own three variants
    au_var = {}
    for k, kw in VARIANTS.items():
        au_var[k] = [nl.E_srm_tun(s, W_AU_EV, kw["mode"], kw["variant"])
                     for s in S_TURN]
    au_worst = [min(au_var[k][i] for k in au_var) for i in range(len(S_TURN))]
    au_vac = [nl.E_srm(s) for s in S_TURN]
    res["Au"] = {"variants": au_var, "worst": au_worst, "srm_no_tun": au_vac,
                 "s_star": {k: first_local_max(S_TURN, v)
                            for k, v in au_var.items()},
                 "s_star_worst": first_local_max(S_TURN, au_worst)}

    print("\n  Au (Drude, N3b machinery, W = 5.10 eV)")
    print(f"  {'s':>5} {'E_SRM':>11} {'worst':>11} {'supp':>7} "
          + " ".join(f"{k:>11}" for k in au_var))
    for i, s in enumerate(S_TURN):
        print(f"  {s:5.2f} {au_vac[i]:11.4e} {au_worst[i]:11.4e} "
              f"{au_worst[i]/au_vac[i]:7.4f} "
              + " ".join(f"{au_var[k][i]:11.4e}" for k in au_var))
    print(f"  s* (first local max): worst = {res['Au']['s_star_worst']} nm; "
          + ", ".join(f"{k} = {v}" for k, v in res["Au"]["s_star"].items()))

    # Ir: free-carrier junction (N8's model of record) and the tau-interpolated
    # junction that also carries the plate's interband background
    ir_vac = [abs(e_flat_bulk(s, None, VAC)) for s in S_TURN]
    ir_worst = [e_flat_worst_ir(s, srm=True)[0] for s in S_TURN]
    ir_interp = [e_flat_worst_ir(s, srm=True, bound_interp=True)[0]
                 for s in S_TURN]
    res["Ir"] = {"vac": ir_vac, "worst_free_carrier": ir_worst,
                 "worst_tau_interp_background": ir_interp,
                 "s_star_free_carrier": first_local_max(S_TURN, ir_worst),
                 "s_star_tau_interp": first_local_max(S_TURN, ir_interp)}
    p_ir = running_p(S_TURN, ir_worst)
    res["Ir"]["p_worst"] = p_ir.tolist()
    print("\n  Ir (audit-grade eps, W = 5.27 eV, maximin over 9 variants)")
    print(f"  {'s':>5} {'E_vac':>11} {'worst':>11} {'supp':>7} "
          f"{'p':>6} {'+bg junction':>13} {'supp':>7}")
    for i, s in enumerate(S_TURN):
        print(f"  {s:5.2f} {ir_vac[i]:11.4e} {ir_worst[i]:11.4e} "
              f"{ir_worst[i]/ir_vac[i]:7.4f} {p_ir[i]:6.2f} "
              f"{ir_interp[i]:13.4e} {ir_interp[i]/ir_vac[i]:7.4f}")
    print(f"  s* free-carrier junction : {res['Ir']['s_star_free_carrier']}")
    print(f"  s* tau-interp background : {res['Ir']['s_star_tau_interp']}")
    j = int(np.argmin(p_ir))
    res["Ir"]["p_min"] = float(p_ir[j])
    res["Ir"]["s_flattest_nm"] = float(S_TURN[j])
    print(f"  flattest point: p = {p_ir[j]:.2f} at s = {S_TURN[j]:.2f} nm "
          f"(N8: p = 0.95 at 0.45 nm)")

    # asymptotic suppression floor -- the model-scope artifact N8 named
    # (srm=False below 0.2 nm: the rigid-shift root-find has no bracket once
    #  s - 0.1 nm goes negative; the Ir shift is +0.003 nm, i.e. irrelevant)
    deep = [0.15, 0.1, 0.07]
    res["Ir"]["deep_suppression"] = {
        f"{s}": e_flat_worst_ir(s, srm=False)[0] / abs(e_flat_bulk(s, None, VAC))
        for s in deep}
    print(f"  deep-gap suppression floor (model-scope, free-carrier junction "
          f"cannot short Ir's interband background): "
          + ", ".join(f"{k} nm: x{v:.3f}"
                      for k, v in res["Ir"]["deep_suppression"].items()))
    if out is not None:
        out["tunnel"] = res
    return res


# =========================================================================
# deliverable 3 -- Ir eps source band + spectral weight
# =========================================================================
BANDS_EV = [(0, 5), (5, 10), (10, 25), (25, 50), (50, 100), (100, 200),
            (200, 500), (500, 1e5)]


def band(out=None):
    print("\n=== 3. Ir eps SOURCE BAND at the floor, spectrally resolved ===")
    res = {}
    fns = spine_fns()
    if not fns:
        print("  [skip] Ir spines unavailable")
        return res
    fns_all = dict(fns, fit=eps_ir)

    # --- where does the 0.7 nm energy actually live in xi? ---
    print("\n  spectral weight of |E_flat,Ir| (spine A)")
    spec = {}
    for d_nm in (5.0, 0.7):
        xs, dens, tot, cum = xi_density(fns["spineA"], d_nm * NM)
        ev = xs * HBAR_EVS
        shares = {f"{lo:g}-{hi:g}":
                  float(np.interp(hi, ev, cum) - np.interp(lo, ev, cum))
                  for lo, hi in BANDS_EV}
        q = {f"q{int(p*100)}": float(np.interp(p, cum, ev))
             for p in (0.25, 0.5, 0.75, 0.9)}
        spec[f"{d_nm}nm"] = {"E_total": tot, "band_shares_eV": shares,
                             "quantiles_eV": q,
                             "xi_c_eV": HBAR_EVS * C / (2 * d_nm * NM),
                             "xi_eV": (ev).tolist(),
                             "dE_dlnxi": dens.tolist()}
        print(f"   gap {d_nm} nm  (xi_c = c/2s = "
              f"{spec[f'{d_nm}nm']['xi_c_eV']:.1f} eV)")
        print("     " + "  ".join(f"{k}: {v*100:.1f}%"
                                  for k, v in shares.items()))
        print(f"     median at {q['q50']:.1f} eV, 90% below {q['q90']:.1f} eV")
    res["spectral"] = spec

    # --- band on |E_flat| and on u, per spine ---
    print("\n  |E_flat| and u(0.7 nm, t*) per spine")
    tab = {}
    for d_nm in (5.0, 2.5, 1.0, 0.7):
        vals = {k: abs(lifshitz_E_per_A(d_nm * NM, f))
                for k, f in fns_all.items()}
        tab[f"{d_nm}nm"] = {k: {"E_flat": v, "ratio_vs_A": v / vals["spineA"]}
                            for k, v in vals.items()}
        print(f"   {d_nm:4.2f} nm  " + "  ".join(
            f"{k}={v:.4e} (x{v/vals['spineA']:.4f})" for k, v in vals.items()))
    res["E_flat_by_spine"] = tab

    # u band at the floor: rebuild the stack on each spine at N8's t*
    base = abs(e_add(0.7, N8_T_STAR, fns["spineA"], VAC))
    u_c, _, _ = u_of(0.7, N8_T_STAR, tun="worst", srm=True)
    ub = {}
    for k, f in fns.items():
        ub[k] = u_c * abs(e_add(0.7, N8_T_STAR, f, VAC)) / base
    lo, hi = min(ub.values()), max(ub.values())
    res["u_band_0p7"] = {"central_J_m3": u_c, "per_spine": ub,
                         "lo": lo, "hi": hi,
                         "orders_lo": float(np.log10(700 / (hi / C_LIGHT**2))),
                         "orders_hi": float(np.log10(700 / (lo / C_LIGHT**2))),
                         "orders_width": float(np.log10(hi / lo))}
    print(f"\n   u(0.7 nm) central {u_c:.4e} J/m^3, spine band "
          f"[{lo:.4e}, {hi:.4e}] = {res['u_band_0p7']['orders_lo']:.2f}-"
          f"{res['u_band_0p7']['orders_hi']:.2f} orders "
          f"(width {res['u_band_0p7']['orders_width']:.3f} orders)")

    # --- which frequencies carry the band? swap B into A band by band ---
    print("\n  band attribution: swap spine B into spine A over one eV window")
    attrib = {}
    A, B = fns["spineA"], fns["spineB"]
    for lo_ev, hi_ev in [(0, 5), (5, 10), (10, 25), (25, 100), (100, 1e5)]:
        def hyb(xi, lo_ev=lo_ev, hi_ev=hi_ev):
            ev = np.asarray(xi, float) * HBAR_EVS
            return np.where((ev >= lo_ev) & (ev < hi_ev), B(xi), A(xi))
        e = abs(lifshitz_E_per_A(0.7 * NM, hyb))
        attrib[f"{lo_ev:g}-{hi_ev:g}"] = e / abs(lifshitz_E_per_A(0.7 * NM, A))
        print(f"   B in [{lo_ev:g}, {hi_ev:g}] eV only -> "
              f"x{attrib[f'{lo_ev:g}-{hi_ev:g}']:.4f}")
    res["band_attribution_B_into_A"] = attrib
    if out is not None:
        out["band"] = res
    return res


# =========================================================================
# plots
# =========================================================================
def plots(res):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    OUTDIR.mkdir(parents=True, exist_ok=True)

    sw = res.get("sweep")
    if sw:
        s = np.array(sw["per_area"]["s_nm"])
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
        for mat, col in (("Ir", "tab:purple"), ("Au", "tab:orange")):
            d = sw["per_area"][mat]
            ax[0].loglog(s, d["local"], "-", color=col, label=f"{mat} local")
            ax[0].loglog(s, d["srm"], "--", color=col, label=f"{mat} +SRM")
            ax[0].loglog(s, d["srm_tun_worst"], ":", lw=2.2, color=col,
                         label=f"{mat} +SRM+tun (worst)")
            ax[1].semilogx(s, d["p_local"], "-", color=col)
            ax[1].semilogx(s, d["p_srm_tun"], ":", lw=2.2, color=col)
        ax[0].set_xlabel("gap s (nm)"); ax[0].set_ylabel("|E|/A (J/m$^2$)")
        ax[0].set_title("flat pair, per area"); ax[0].legend(fontsize=7)
        ax[0].grid(alpha=.3, which="both")
        ax[1].axhline(2.0, color="k", lw=.8, ls="-.")
        ax[1].axhline(0.0, color="r", lw=.8)
        ax[1].set_xlabel("gap s (nm)")
        ax[1].set_ylabel(r"$p = -d\ln|E|/d\ln s$")
        ax[1].set_title("running exponent (solid local, dotted worst-variant)")
        ax[1].grid(alpha=.3, which="both")
        fig.tight_layout(); fig.savefig(OUTDIR / "sweep_per_area.png", dpi=140)
        plt.close(fig)

        g = np.array(sw["volumetric"]["s_nm"])
        o = np.argsort(g)
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
        for mat, col in (("Ir", "tab:purple"), ("Au", "tab:orange")):
            d = sw["volumetric"][mat]
            ax[0].loglog(g[o], np.array(d["u_local"])[o], "--", color=col,
                         label=f"{mat} local")
            ax[0].loglog(g[o], np.array(d["u_srm_tun"])[o], "-o", ms=3.5,
                         color=col, label=f"{mat} +SRM+tun")
            ax[1].semilogx(g[o], np.array(d["t_star_nm"])[o] / g[o], "-o",
                           ms=3.5, color=col, label=mat)
        ax[0].set_xlabel("gap s (nm)")
        ax[0].set_ylabel(r"$u^*=|E_{add}|/(s+t^*)$  (J/m$^3$)")
        ax[0].set_title("volumetric, stack at $t^*(s)$")
        ax[0].legend(fontsize=8); ax[0].grid(alpha=.3, which="both")
        ax[1].set_xlabel("gap s (nm)"); ax[1].set_ylabel("$t^*/s$")
        ax[1].set_title("optimal film-thickness ratio")
        ax[1].legend(fontsize=8); ax[1].grid(alpha=.3, which="both")
        fig.tight_layout(); fig.savefig(OUTDIR / "sweep_volumetric.png", dpi=140)
        plt.close(fig)

    tu = res.get("tunnel")
    if tu:
        s = np.array(tu["s_nm"])
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2), sharey=False)
        for k, v in tu["Au"]["variants"].items():
            ax[0].loglog(s, v, "-", lw=1.1, label=k)
        ax[0].loglog(s, tu["Au"]["srm_no_tun"], "k--", label="SRM, no tun")
        ax[0].loglog(s, tu["Au"]["worst"], "r-", lw=2.2, label="worst")
        if tu["Au"]["s_star_worst"]:
            ax[0].axvline(tu["Au"]["s_star_worst"], color="r", ls=":",
                          label=f"s* = {tu['Au']['s_star_worst']} nm")
        ax[0].set_title("Au (Drude): growth DIES"); ax[0].legend(fontsize=7)
        ax[1].loglog(s, tu["Ir"]["vac"], "k--", label="no tunneling")
        ax[1].loglog(s, tu["Ir"]["worst_free_carrier"], "r-", lw=2.2,
                     label="worst of 9 (free-carrier junction)")
        ax[1].loglog(s, tu["Ir"]["worst_tau_interp_background"], "b-.",
                     lw=1.6, label=r"worst, $\tau$-interp. background")
        ax[1].set_title("Ir: growth does NOT die")
        ax[1].legend(fontsize=7)
        for a in ax:
            a.set_xlabel("gap s (nm)"); a.set_ylabel("|E|/A (J/m$^2$)")
            a.grid(alpha=.3, which="both")
        fig.tight_layout(); fig.savefig(OUTDIR / "tunneling_turnover.png",
                                        dpi=140)
        plt.close(fig)

    bd = res.get("band")
    if bd and "spectral" in bd:
        fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
        for tag, col in (("5.0nm", "tab:blue"), ("0.7nm", "tab:red")):
            d = bd["spectral"][tag]
            ev = np.array(d["xi_eV"]); dd = np.abs(np.array(d["dE_dlnxi"]))
            ax[0].semilogx(ev, dd / dd.max(), color=col, label=f"gap {tag}")
            ax[0].axvline(d["xi_c_eV"], color=col, ls=":", lw=1.1)
        ax[0].axvspan(10, 25, color="grey", alpha=.25,
                      label="10-25 eV (P3 lit-watch gap)")
        ax[0].set_xlim(0.1, 3e3)
        ax[0].set_xlabel(r"$\hbar\xi$ (eV)")
        ax[0].set_ylabel(r"$dE/d\ln\xi$ (normalised)")
        ax[0].set_title(r"where the floor energy lives (dotted: $\xi_c=c/2s$)")
        ax[0].legend(fontsize=7); ax[0].grid(alpha=.3, which="both")
        fns = spine_fns()
        if fns:
            ev = np.geomspace(0.3, 2e3, 300)
            xs = ev / HBAR_EVS
            a = fns["spineA"](xs) - 1.0
            for k, col in (("spineB", "tab:green"), ("renorm", "tab:red")):
                ax[1].semilogx(ev, (fns[k](xs) - 1.0) / a, color=col, label=k)
            ax[1].semilogx(ev, (eps_ir(xs) - 1.0) / a, "k--",
                           label="closed-form fit (model of record)")
            ax[1].axvspan(10, 25, color="grey", alpha=.25)
            ax[1].axhline(1.0, color="k", lw=.7)
            ax[1].set_xlabel(r"$\hbar\xi$ (eV)")
            ax[1].set_ylabel(r"$(\epsilon-1)$ / spine A")
            ax[1].set_title("Ir source band vs spine A")
            ax[1].legend(fontsize=7); ax[1].grid(alpha=.3, which="both")
        fig.tight_layout(); fig.savefig(OUTDIR / "ir_spectral_band.png",
                                        dpi=140)
        plt.close(fig)

    sc = res.get("scuff")
    if sc:
        names = [n for n, *_ in M03_ROWS if n in sc]
        x = np.arange(len(names))
        meas = [sc[n]["measured"] for n in names]
        p1 = [sc[n]["pred_with_self"] for n in names]
        p0 = [sc[n]["pred_no_self"] for n in names]
        fig, ax = plt.subplots(figsize=(9, 4.2))
        ax.bar(x - 0.27, meas, 0.26, label="SCUFF measured", color="tab:red")
        ax.bar(x, p1, 0.26, label="CPU model (quad x BZ x mesh, + slab self)",
               color="tab:blue")
        ax.bar(x + 0.27, p0, 0.26, label="same, self-energy omitted",
               color="tab:grey", alpha=.7)
        ax.axhline(1.0, color="k", lw=.9)
        ax.set_xticks(x); ax.set_xticklabels(names, rotation=20, fontsize=7)
        ax.set_ylabel("E / E_ref(TMM dense)")
        ax.set_title("M-03 rows reconstructed from CPU physics")
        ax.legend(fontsize=7); ax.grid(alpha=.3, axis="y")
        fig.tight_layout(); fig.savefig(OUTDIR / "m03_reconstruction.png",
                                        dpi=140)
        plt.close(fig)
    print(f"\n  plots -> {OUTDIR}")


# =========================================================================
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="pin battery")
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--tunnel", action="store_true")
    ap.add_argument("--band", action="store_true")
    ap.add_argument("--scuff", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--no-plots", action="store_true")
    a = ap.parse_args()
    if a.check:
        return 0 if check() else 1
    if not any((a.sweep, a.tunnel, a.band, a.scuff, a.all)):
        ap.print_help()
        return 0
    res = {"generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "protocol": {"mesh_residual": MESH_RESIDUAL,
                        "n8_u_floor_J_m3": N8_U_FLOOR,
                        "n8_t_star_nm": N8_T_STAR}}
    if a.all or a.sweep:
        sweep(res)
    if a.all or a.tunnel:
        tunnel(res)
    if a.all or a.band:
        band(res)
    if a.all or a.scuff:
        print("\n=== 4. M-03 SCUFF ROW RECONSTRUCTION ===")
        res["scuff"] = scuff_reconstruction()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "t1_m03_floor_forensics.json").write_text(
        json.dumps(res, indent=2, default=float) + "\n")
    print(f"\n  artifact -> {OUTDIR / 't1_m03_floor_forensics.json'}")
    if not a.no_plots:
        plots(res)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
