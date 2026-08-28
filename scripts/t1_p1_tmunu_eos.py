#!/usr/bin/env python3
"""P1 Test 1 — Casimir T^{mu nu} vs the warp-metric equation of state.

Two halves, both CPU-only, no Docker, no SCUFF:

  A) SUPPLY.  The full static Casimir stress tensor (rho, p_par, p_z) for
     (a) the flat Ir/vacuum half-space pair at s = 0.7 nm and
     (b) the N8 periodic Ir/vacuum stack (s = 0.7 nm, t* = 0.520 nm),
     on the Q-18 machinery (scripts/t1_stress_tensor.py) and on the N8
     record path (SRM + worst-variant tunneling, scripts/t1_floor_volumetric).
     Conventions are Q-18's, restated in the report:
       p_z    = T_zz in the gap = -dE/ds        (EXACT; constant across the
                gap by static momentum conservation)
       rho_bar= E/s                              (gap-ATTRIBUTED mean density;
                exact only for PEC -- part of the interaction energy lives
                inside dispersive mirrors)
       p_par  = (rho_bar - p_z)/2                (EM tracelessness in the
                vacuum gap: -rho + 2 p_par + p_z = 0)
       eta    = p_z/rho_bar = -dln|E|/dln s      (3 exactly for PEC)

  B) DEMAND.  The Alcubierre-class warp wall's own stress tensor, computed
     from the 4-metric by an independent numerical Einstein-tensor routine
     (4th-order finite differences on the analytic metric), decomposed in the
     Eulerian frame into (rho, momentum density j^i, principal stresses
     p_1..p_3) and reduced to the dimensionless equation of state w_i =
     p_i/rho.  Gated against the closed-form Alcubierre energy density.

  C) The comparison the repo has never written down: does the Casimir stress
     tensor have the SHAPE a warp source needs, independently of the ~30-order
     magnitude gap?

Static T = 0 equilibrium Casimir numbers throughout.  The warp side is a
CLASSICAL Einstein-tensor source, not a quantum expectation value -- no QI
claim is made or implied here (F3); see docs/qi-analysis.md for the QI ledger.

Usage:
    python scripts/t1_p1_tmunu_eos.py --check          # gate battery
    python scripts/t1_p1_tmunu_eos.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import lifshitz_E_per_A, pec                     # noqa: E402
import t1_floor_volumetric as n8                                   # noqa: E402
from t1_stress_tensor import (                                     # noqa: E402
    lifshitz_P_per_A, pec_pressure, stack_gap_E, stack_gap_pressure)

NM = 1e-9
HBAR = 1.0546e-34
C_L = 2.998e8
G_N = 6.674e-11
KAPPA = C_L ** 4 / (8.0 * np.pi * G_N)      # T_{mu nu} = KAPPA * G_{mu nu}

S_FLOOR_NM = 0.7
T_STAR_NM = 0.520                            # N8 section 3 corrected t*
OUT_JSON = ROOT / "data" / "artifacts" / "p1" / "tmunu_eos.json"


# =========================================================================
# A.  supply side -- Casimir stress tensor
# =========================================================================
def eos_from(rho: float, p_z: float) -> dict:
    """Complete the gap stress tensor from (rho_bar, p_z) by EM tracelessness."""
    p_par = 0.5 * (rho - p_z)
    return dict(rho=rho, p_z=p_z, p_par=p_par,
                eta=p_z / rho, w_z=p_z / rho, w_par=p_par / rho,
                trace=-rho + 2 * p_par + p_z,
                nec_z=rho + p_z, nec_par=rho + p_par)


def flat_pair(s_nm: float = S_FLOOR_NM) -> dict:
    """Flat Ir/vacuum half-space pair, local eps of record."""
    d = s_nm * NM
    E = lifshitz_E_per_A(d, n8.eps_ir)
    p_z = lifshitz_P_per_A(d, n8.eps_ir)
    out = dict(config="flat Ir|vacuum|Ir half-space pair", s_nm=s_nm,
               E_per_A=E, E_pec=pec(d), p_z_pec=pec_pressure(d))
    out.update(eos_from(E / d, p_z))
    out["ratio_to_pec_E"] = E / pec(d)
    return out


def stack_local(s_nm: float = S_FLOOR_NM, t_nm: float = T_STAR_NM) -> dict:
    """N8 periodic stack, LOCAL eps (no SRM, no tunneling) -- Q-18 path."""
    d, cell = s_nm * NM, (s_nm + t_nm) * NM
    E = n8.e_add(s_nm, t_nm)
    p_z = stack_gap_pressure(s_nm, t_nm)
    gap = eos_from(E / d, p_z)
    out = dict(config="N8 periodic Ir/vacuum stack (local eps)",
               s_nm=s_nm, t_nm=t_nm, period_nm=s_nm + t_nm, E_add=E,
               gap=gap,
               rho_cell=E / cell,
               p_par_cell=gap["p_par"] * s_nm / (s_nm + t_nm),
               p_z_cell=p_z)             # T_zz is continuous through the films
    out["w_z_cell"] = out["p_z_cell"] / out["rho_cell"]
    out["w_par_cell"] = out["p_par_cell"] / out["rho_cell"]
    out["nec_z_cell"] = out["rho_cell"] + out["p_z_cell"]
    out["nec_par_cell"] = out["rho_cell"] + out["p_par_cell"]
    return out


def _E_record(s_nm: float, t_nm: float) -> float:
    """|E_add| on the N8 record path: SRM shift + worst-variant tunneling."""
    return abs(n8.u_of(s_nm, t_nm, tun="worst", srm=True)[1])


def stack_record(s_nm: float = S_FLOOR_NM, t_nm: float = T_STAR_NM,
                 rel_h: float = 0.02) -> dict:
    """N8 record path (the 12.64-order floor).  p_z by central difference of
    E_record(s) at FIXED film thickness -- SRM shift and tunneling tau are
    re-evaluated at the displaced gap, i.e. the full s-dependence is carried."""
    d, cell = s_nm * NM, (s_nm + t_nm) * NM
    E = -_E_record(s_nm, t_nm)                 # sign: binding, E < 0
    h = rel_h * s_nm
    p_z = ((_E_record(s_nm + h, t_nm) - _E_record(s_nm - h, t_nm))
           / (2 * h * NM))                     # -d(-|E|)/ds = +d|E|/ds  (<0)
    gap = eos_from(E / d, p_z)
    out = dict(config="N8 periodic Ir/vacuum stack (RECORD path: SRM+tunnel)",
               s_nm=s_nm, t_nm=t_nm, period_nm=s_nm + t_nm, E_add=E,
               u_record=abs(E) / cell, gap=gap,
               rho_cell=E / cell, p_z_cell=p_z,
               p_par_cell=gap["p_par"] * s_nm / (s_nm + t_nm))
    out["w_z_cell"] = out["p_z_cell"] / out["rho_cell"]
    out["w_par_cell"] = out["p_par_cell"] / out["rho_cell"]
    out["nec_z_cell"] = out["rho_cell"] + out["p_z_cell"]
    out["nec_par_cell"] = out["rho_cell"] + out["p_par_cell"]
    out["orders_to_700kg"] = float(
        np.log10(700.0 / (abs(E) / cell / C_L ** 2)))
    return out


# =========================================================================
# B.  demand side -- Alcubierre wall stress tensor from the 4-metric
# =========================================================================
def alcubierre_g(X, R, sigma, beta):
    """g_{mu nu}(x0=ct, x, y, z) for the Alcubierre metric (c = 1 in these
    coordinates; beta = v/c).  Bubble centre at x = beta*x0."""
    x0, x, y, z = X
    rs = np.sqrt((x - beta * x0) ** 2 + y ** 2 + z ** 2)
    f = ((np.tanh(sigma * (rs + R)) - np.tanh(sigma * (rs - R)))
         / (2.0 * np.tanh(sigma * R)))
    g = np.zeros((4, 4))
    g[0, 0] = -1.0 + beta ** 2 * f ** 2
    g[0, 1] = g[1, 0] = -beta * f
    g[1, 1] = g[2, 2] = g[3, 3] = 1.0
    return g


def alcubierre_f_prime(rs, R, sigma):
    """df/dr_s, closed form."""
    return (sigma * (np.cosh(sigma * (rs + R)) ** -2
                     - np.cosh(sigma * (rs - R)) ** -2)
            / (2.0 * np.tanh(sigma * R)))


def alcubierre_rho_analytic(x, y, z, R, sigma, beta):
    """Closed-form Eulerian energy density (J/m^3), Hamiltonian constraint."""
    rs = np.sqrt(x ** 2 + y ** 2 + z ** 2)
    fp = alcubierre_f_prime(rs, R, sigma)
    return -(C_L ** 4 / (32.0 * np.pi * G_N)) * beta ** 2 * \
        (y ** 2 + z ** 2) / rs ** 2 * fp ** 2


_W4 = (np.array([1, -8, 0, 8, -1]) / 12.0, np.array([-2, -1, 0, 1, 2]))
_W4_2 = (np.array([-1, 16, -30, 16, -1]) / 12.0, np.array([-2, -1, 0, 1, 2]))


def _derivs(gfun, X, h):
    """(g, d1[a], d2[a][b]) by 4th-order central differences on the analytic g."""
    X = np.asarray(X, float)
    g = gfun(X)
    d1 = np.zeros((4, 4, 4))
    d2 = np.zeros((4, 4, 4, 4))
    w1, o1 = _W4
    w2, o2 = _W4_2
    for a in range(4):
        acc = np.zeros((4, 4))
        for w, o in zip(w1, o1):
            if w:
                Y = X.copy(); Y[a] += o * h[a]
                acc += w * gfun(Y)
        d1[a] = acc / h[a]
        acc = np.zeros((4, 4))
        for w, o in zip(w2, o2):
            Y = X.copy(); Y[a] += o * h[a]
            acc += w * gfun(Y)
        d2[a, a] = acc / h[a] ** 2
    for a in range(4):
        for b in range(a + 1, 4):
            acc = np.zeros((4, 4))
            for wa, oa in zip(w1, o1):
                if not wa:
                    continue
                for wb, ob in zip(w1, o1):
                    if not wb:
                        continue
                    Y = X.copy(); Y[a] += oa * h[a]; Y[b] += ob * h[b]
                    acc += wa * wb * gfun(Y)
            d2[a, b] = d2[b, a] = acc / (h[a] * h[b])
    return g, d1, d2


def einstein_tensor(gfun, X, h):
    """G_{mu nu} at X for an analytic metric gfun (units: 1/length^2)."""
    g, d1, d2 = _derivs(gfun, X, h)
    gi = np.linalg.inv(g)
    # d1 gi[a]^{ls} = -gi^{la} d1[a]_{ab} gi^{bs}
    d1gi = np.einsum("lp,apq,qs->als", gi, d1, gi) * -1.0
    # Gamma^l_{mn}
    Gam = 0.5 * np.einsum(
        "ls,msn->lmn", gi,
        np.einsum("msn->msn", d1)                      # d_m g_{sn}
        + np.einsum("nsm->msn", d1)                    # d_n g_{sm}
        - np.einsum("smn->msn", d1))                   # d_s g_{mn}
    # d_r Gamma^l_{mn}
    A = (np.einsum("msn->msn", d1) + np.einsum("nsm->msn", d1)
         - np.einsum("smn->msn", d1))                  # A[m,s,n]
    dA = (np.einsum("rmsn->rmsn", d2) + np.einsum("rnsm->rmsn", d2)
          - np.einsum("rsmn->rmsn", d2))
    dGam = 0.5 * (np.einsum("rls,msn->rlmn", d1gi, A)
                  + np.einsum("ls,rmsn->rlmn", gi, dA))
    # R^r_{s m n} = d_m Gam^r_{n s} - d_n Gam^r_{m s} + Gam^r_{m l}Gam^l_{n s}
    #               - Gam^r_{n l}Gam^l_{m s}
    Riem = (np.einsum("mrns->rsmn", dGam) - np.einsum("nrms->rsmn", dGam)
            + np.einsum("rml,lns->rsmn", Gam, Gam)
            - np.einsum("rnl,lms->rsmn", Gam, Gam))
    Ric = np.einsum("msmn->sn", Riem)
    Rs = float(np.einsum("sn,sn->", gi, Ric))
    return Ric - 0.5 * g * Rs, g, gi


def warp_eos(R=9.46, sigma=0.953, beta=0.1, point=None, h_rel=2e-3,
             gfun=None, label="alcubierre"):
    """Eulerian decomposition of T_{mu nu} at the wall point of peak |rho|."""
    if gfun is None:
        def gfun(X):
            return alcubierre_g(X, R, sigma, beta)
    if point is None:
        point = (0.0, 0.0, R, 0.0)              # (x0, x, y, z): equatorial wall
    h = np.full(4, h_rel / sigma)
    G, g, gi = einstein_tensor(gfun, np.asarray(point, float), h)
    T = KAPPA * G                                # J/m^3 (x^0 = ct)

    # Eulerian normal: n_mu = (-alpha,0,0,0) with alpha = 1 for Alcubierre
    alpha = float(np.sqrt(-1.0 / gi[0, 0]))
    n_lo = np.array([-alpha, 0.0, 0.0, 0.0])
    n_up = gi @ n_lo
    rho = float(np.einsum("mn,m,n->", T, n_up, n_up))
    # spatial projector h^m_n = delta + n^m n_n  (n_i = 0 => S_ij = T_ij)
    S = T[1:, 1:]
    gam = g[1:, 1:]
    gam_i = np.linalg.inv(gam)
    Smix = gam_i @ S                              # S^i_j
    pv = np.sort(np.linalg.eigvalsh(0.5 * (Smix + Smix.T)))
    # momentum density j_i = -T_{mu nu} n^mu h^nu_i
    j = np.array([-float(np.einsum("mn,m->n", T, n_up)[i + 1]) for i in range(3)])
    j_norm = float(np.sqrt(j @ gam_i @ j))

    # exact NEC minimum over null directions (numerical, dense sphere)
    nec_min = _nec_min(T, g, gi)

    out = dict(label=label, R=R, sigma=sigma, beta=beta, point=list(point),
               alpha=alpha, rho=rho, S_trace=float(np.trace(Smix)),
               p_principal=[float(v) for v in pv],
               w_principal=[float(v / rho) for v in pv],
               j_norm=j_norm, j_over_rho=float(j_norm / abs(rho)),
               nec_min=nec_min,
               T4_trace=float(np.einsum("mn,mn->", gi, T)))
    out["rho_analytic"] = float(alcubierre_rho_analytic(
        point[1] - beta * point[0], point[2], point[3], R, sigma, beta))
    out["rho_dev"] = (abs(rho / out["rho_analytic"] - 1.0)
                      if out["rho_analytic"] != 0.0 else abs(rho))
    return out


def wall_scan(R=9.46, sigma=0.953, beta=0.1, n=41, h_rel=2e-3):
    """|rho| and |j| along the equatorial radius through the wall.

    The peak-|rho| point r = R is also the point where f'' = 0, so the LOCAL
    momentum density there is anomalously small.  This scan gives the honest
    wall-wide maxima."""
    def gfun(X):
        return alcubierre_g(X, R, sigma, beta)
    rs = np.linspace(R - 3.0 / sigma, R + 3.0 / sigma, n)
    h = np.full(4, h_rel / sigma)
    rows = []
    for r in rs:
        G, g, gi = einstein_tensor(gfun, np.array([0.0, 0.0, r, 0.0]), h)
        T = KAPPA * G
        n_lo = np.array([-1.0, 0.0, 0.0, 0.0])
        n_up = gi @ n_lo
        rho = float(np.einsum("mn,m,n->", T, n_up, n_up))
        Tn = np.einsum("mn,m->n", T, n_up)
        j = np.array([-float(Tn[i + 1]) for i in range(3)])
        rows.append(dict(r=float(r), rho=rho, j=float(np.linalg.norm(j))))
    rmax = max(rows, key=lambda q: abs(q["rho"]))
    jmax = max(rows, key=lambda q: q["j"])
    return dict(rows=rows, rho_peak=rmax["rho"], j_peak=jmax["j"],
                r_rho_peak=rmax["r"], r_j_peak=jmax["r"],
                j_peak_over_rho_peak=abs(jmax["j"] / rmax["rho"]))


def _pack(rho, j, pv):
    """Euclidean 10-vector of an Eulerian-frame T^{mu nu} in principal axes.

    Components counted with their tensor multiplicity (T^{0i} twice)."""
    return np.array([rho, np.sqrt(2.0) * j[0], np.sqrt(2.0) * j[1],
                     np.sqrt(2.0) * j[2], pv[0], pv[1], pv[2]])


def shape_overlap(rho_c, p_par, p_z, warp):
    """Best-case cosine between the Casimir and warp stress tensors.

    Shape only (scale-invariant).  The Casimir stack's orientation is free, so
    the plate normal is placed along whichever warp principal axis maximises
    the overlap; its momentum density is identically zero, which is itself a
    hard, unremovable mismatch with any warp source that carries T^{0i}."""
    pw = np.array(warp["p_principal"])
    jw = warp["j_norm"]
    vw = np.array([warp["rho"], np.sqrt(2.0) * jw, 0.0, 0.0, *pw])
    best = None
    for k in range(3):
        pc = [p_par, p_par, p_par]
        pc[k] = p_z
        vc = np.array([rho_c, 0.0, 0.0, 0.0, *pc])
        cos = float(vc @ vw / (np.linalg.norm(vc) * np.linalg.norm(vw)))
        if best is None or cos > best[0]:
            best = (cos, k)
    # ceiling if the warp source needed no momentum density at all
    vw0 = np.array([warp["rho"], 0.0, 0.0, 0.0, *pw])
    best0 = max(
        float(np.array([rho_c, 0, 0, 0,
                        *[p_z if i == k else p_par for i in range(3)]]) @ vw0
              / (np.linalg.norm([rho_c, *[p_z if i == k else p_par
                                          for i in range(3)]])
                 * np.linalg.norm(vw0)))
        for k in range(3))
    return dict(cos=best[0], axis=int(best[1]), cos_no_momentum=best0,
                angle_deg=float(np.degrees(np.arccos(
                    max(-1.0, min(1.0, best[0]))))))


def residual(rho_c, p_par, p_z, warp):
    """What is left over after the best least-squares Casimir subtraction.

    Scale the Casimir tensor by lambda* = <T_c,T_w>/||T_c||^2 (optimal in the
    Euclidean Eulerian-frame norm), orient it optimally, and report the
    residual that some OTHER source would still have to supply."""
    pw = np.array(warp["p_principal"])
    jw = warp["j_norm"]
    vw = np.array([warp["rho"], np.sqrt(2.0) * jw, 0.0, 0.0, *pw])
    best = None
    for k in range(3):
        pc = np.array([p_par, p_par, p_par])
        pc[k] = p_z
        vc = np.array([rho_c, 0.0, 0.0, 0.0, *pc])
        lam = float(vc @ vw / (vc @ vc))
        res = vw - lam * vc
        frac = float(np.linalg.norm(res) / np.linalg.norm(vw))
        if best is None or frac < best["residual_frac"]:
            best = dict(axis=int(k), lam=lam, residual_frac=frac,
                        residual_rho=float(res[0]),
                        residual_j=float(res[1] / np.sqrt(2.0)),
                        residual_p=[float(v) for v in res[4:]],
                        casimir_rho_used=float(lam * rho_c))
    # NEC of the residual along its own principal axes
    best["residual_nec"] = [best["residual_rho"] + p
                            for p in best["residual_p"]]
    return best


def _nec_min(T, g, gi, n_dir=4000, seed=0):
    """min over null k of T_{mu nu}k^mu k^nu, normalised by (k^0)^2 = 1."""
    rng = np.random.default_rng(seed)
    u = rng.normal(size=(n_dir, 3))
    u /= np.linalg.norm(u, axis=1)[:, None]
    best = np.inf
    for d in u:
        # k^mu = (1, lam*d) with g_{mn}k^m k^n = 0 -> solve quadratic in lam
        a = float(d @ g[1:, 1:] @ d)
        b = 2.0 * float(g[0, 1:] @ d)
        c = float(g[0, 0])
        disc = b * b - 4 * a * c
        if disc < 0:
            continue
        for lam in ((-b + np.sqrt(disc)) / (2 * a),
                    (-b - np.sqrt(disc)) / (2 * a)):
            k = np.concatenate(([1.0], lam * d))
            best = min(best, float(k @ T @ k))
    return best


# =========================================================================
# gates
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, tol, absolute=False):
        nonlocal ok
        dev = abs(a - b) if absolute else abs(a / b - 1.0)
        good = dev < tol
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e} (dev {dev:.2e}, tol {tol:g})")
        return good

    if verbose:
        print("G1  PEC limit of the supply machinery (eps = 1e8, 100 nm)")
    big = lambda xi: np.full_like(np.asarray(xi, float), 1e8)   # noqa: E731
    gate("PEC energy", lifshitz_E_per_A(100 * NM, big), pec(100 * NM), 5e-3)
    gate("PEC pressure", lifshitz_P_per_A(100 * NM, big),
         pec_pressure(100 * NM), 5e-3)
    if verbose:
        print("    PEC EOS must be eta = 3, w_par = -1, rho + p_par = 0")
    e = eos_from(pec(100 * NM) / (100 * NM), pec_pressure(100 * NM))
    gate("PEC eta", e["eta"], 3.0, 5e-3)
    gate("PEC w_par", e["w_par"], -1.0, 5e-3)

    if verbose:
        print("G2  Ir audit pin |E_flat(5 nm)| = 4.12925e-4 J/m^2")
    gate("ir-5nm", abs(lifshitz_E_per_A(5 * NM, n8.eps_ir)), 4.12925e-4, 3e-3)

    if verbose:
        print("G3  pair p_z direct integral vs -dE/ds at 0.7 nm")
    d, hh = 0.7 * NM, 0.005 * 0.7 * NM
    fd = -(lifshitz_E_per_A(d + hh, n8.eps_ir)
           - lifshitz_E_per_A(d - hh, n8.eps_ir)) / (2 * hh)
    gate("p_z(0.7nm)", lifshitz_P_per_A(d, n8.eps_ir), fd, 5e-3)

    if verbose:
        print("G4  reproduce the committed Q-18 artifact rows (0.7 nm)")
    art = ROOT / "data" / "t2_demand" / "t1_stress_tensor.json"
    if art.exists():
        a = json.loads(art.read_text())
        pr = [r for r in a["pair"] if r["s_nm"] == 0.7][0]
        st = [r for r in a["stack"] if r["s_nm"] == 0.7][0]
        fp, sl = flat_pair(), stack_local()
        gate("Q-18 pair rho_bar", fp["rho"], pr["rho_bar"], 1e-9)
        gate("Q-18 pair p_z", fp["p_z"], pr["p_z"], 1e-9)
        gate("Q-18 pair p_par", fp["p_par"], pr["p_par"], 1e-9)
        gate("Q-18 stack rho_cell", sl["rho_cell"], st["rho_cell"], 1e-9)
        gate("Q-18 stack p_z(gap)", sl["p_z_cell"], st["p_z_gap"], 1e-6)
        gate("Q-18 stack p_par_cell", sl["p_par_cell"], st["p_par_cell"], 1e-6)
    elif verbose:
        print("  [skip] Q-18 artifact absent")

    if verbose:
        print("G5  N8 record pin: u*(0.7, 0.520) on the record path")
    u = n8.u_of(0.7, T_STAR_NM, tun="worst", srm=True)[0]
    gate("u*(0.7,0.520)", u, 1.4559003e7, 2e-4)

    if verbose:
        print("G6  stack gap pressure -> pair pressure as t -> 50 nm")
    gate("stack->pair p_z", stack_gap_pressure(5.0, 50.0),
         lifshitz_P_per_A(5 * NM, n8.eps_ir), 3e-2)

    if verbose:
        print("G7  warp side: numerical Einstein tensor vs closed-form rho")
    w = warp_eos()
    gate("Alcubierre rho (num vs analytic)", w["rho"], w["rho_analytic"], 1e-6)
    if verbose:
        print("    step-size stability of the numerical Einstein tensor")
    w2 = warp_eos(h_rel=5e-4)
    gate("rho h-stability (x4 step)", w2["rho"], w["rho"], 1e-4)
    gate("p1 h-stability (x4 step)", w2["p_principal"][0],
         w["p_principal"][0], 1e-4)
    gate("w1 h-stability (x4 step)", w2["w_principal"][0],
         w["w_principal"][0], 1e-4)

    if verbose:
        print("G8  warp side: flat-space sanity (beta = 0 => exactly Minkowski,")
        print("    so whatever survives is the FD round-off floor of the routine)")
    w0 = warp_eos(beta=0.0)
    floor = max(abs(w0["rho"]), max(abs(np.array(w0["p_principal"]))))
    signal = max(abs(w["rho"]), max(abs(np.array(w["p_principal"]))))
    good = floor / signal < 1e-6
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] noise floor {floor:.2e} J/m^3 "
              f"= {floor / signal:.1e} of the beta=0.1 signal (< 1e-6)")

    if verbose:
        print("G8b thin-wall limit: the Alcubierre wall EOS must converge to")
        print("    w = (+3, +1, -1) and trace T^mu_mu = 2 rho as sigma*R -> inf")
    prev = None
    for sR in (100.0, 1000.0, 10000.0):
        wt = warp_eos(R=sR / 10.0, sigma=10.0, beta=0.1)
        prev = wt
        if verbose:
            print(f"    sigma*R = {sR:8g}: w = "
                  + ", ".join(f"{v:+.5f}" for v in wt["w_principal"])
                  + f"   trace/rho = {wt['T4_trace'] / wt['rho']:+.5f}")
    gate("thin-wall w_1", prev["w_principal"][0], 3.0, 1e-4)
    gate("thin-wall w_2", prev["w_principal"][1], 1.0, 1e-3)
    gate("thin-wall w_3", prev["w_principal"][2], -1.0, 1e-3)
    gate("thin-wall trace/rho", prev["T4_trace"] / prev["rho"], 2.0, 1e-3)

    if verbose:
        print("G9  F3 direction gates (no |E|-increasing, no QI-violating claim)")
    fp, sl, sr = flat_pair(), stack_local(), stack_record()
    good = (fp["rho"] < 0 and fp["p_z"] < 0 and fp["p_par"] > 0
            and sl["rho_cell"] < 0 and sr["rho_cell"] < 0
            and abs(sr["rho_cell"]) < abs(sl["rho_cell"]))
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] signs (rho<0, p_z<0, p_par>0) "
              f"and record path SUPPRESSES vs local "
              f"({abs(sr['rho_cell'] / sl['rho_cell']):.4f} <= 1)")
    good = abs(fp["trace"] / fp["rho"]) < 1e-12
    ok = ok and good
    if verbose:
        print(f"  [{'ok' if good else 'FAIL'}] tracelessness identity residual "
              f"{abs(fp['trace'] / fp['rho']):.1e}")
    return ok


# =========================================================================
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if not (a.check or a.all):
        a.all = True

    payload = {"spec": "P1 Test 1 -- Casimir T^{mu nu} vs warp EOS",
               "run_date": "2026-08-29",
               "conventions": {
                   "p_z": "T_zz in the gap = -dE/ds (exact, constant across gap)",
                   "rho_bar": "E/s, gap-attributed mean density (exact for PEC)",
                   "p_par": "(rho_bar - p_z)/2 from EM tracelessness in the gap",
                   "cell": "N8 period = s + t; rho_cell = E_add/(s+t)",
                   "warp": "classical Einstein-tensor source, Eulerian frame"}}

    print("=== P1-T1 gate battery ===")
    ok = check()
    payload["check_pass"] = bool(ok)
    print(f"\ngates: {'PASS' if ok else 'FAIL'}")
    if not ok:
        print("refusing to report numbers")
        return 1
    if a.check and not a.all:
        return 0

    fp, sl, sr = flat_pair(), stack_local(), stack_record()
    payload["supply"] = {"flat_pair_0p7nm": fp, "stack_local": sl,
                         "stack_record": sr}

    print("\n=== A. Casimir stress tensor (J/m^3 unless noted) ===")
    print(f"{'config':<42} {'rho':>11} {'p_par':>11} {'p_z':>11} "
          f"{'eta':>6} {'w_par':>7}")
    print(f"{'flat Ir pair, s=0.7 nm (gap)':<42} {fp['rho']:>11.4e} "
          f"{fp['p_par']:>11.4e} {fp['p_z']:>11.4e} {fp['eta']:>6.3f} "
          f"{fp['w_par']:>7.3f}")
    print(f"{'N8 stack local, gap-attributed':<42} {sl['gap']['rho']:>11.4e} "
          f"{sl['gap']['p_par']:>11.4e} {sl['gap']['p_z']:>11.4e} "
          f"{sl['gap']['eta']:>6.3f} {sl['gap']['w_par']:>7.3f}")
    print(f"{'N8 stack local, per CELL (s+t)':<42} {sl['rho_cell']:>11.4e} "
          f"{sl['p_par_cell']:>11.4e} {sl['p_z_cell']:>11.4e} "
          f"{sl['w_z_cell']:>6.3f} {sl['w_par_cell']:>7.3f}")
    print(f"{'N8 stack RECORD path, per CELL':<42} {sr['rho_cell']:>11.4e} "
          f"{sr['p_par_cell']:>11.4e} {sr['p_z_cell']:>11.4e} "
          f"{sr['w_z_cell']:>6.3f} {sr['w_par_cell']:>7.3f}")
    print(f"  PEC reference EOS: eta = 3, w_par = -1, rho + p_par = 0")
    print(f"  record |u| = {sr['u_record']:.4e} J/m^3 "
          f"= {sr['u_record'] / C_L**2:.4e} kg/m^3, "
          f"{sr['orders_to_700kg']:.3f} orders below 700 kg/m^3")
    print(f"  NEC: pair rho+p_z = {fp['nec_z']:.4e}, "
          f"rho+p_par = {fp['nec_par']:.4e}")
    print(f"       cell rho+p_z = {sr['nec_z_cell']:.4e}, "
          f"rho+p_par = {sr['nec_par_cell']:.4e}")

    print("\n=== B. Alcubierre wall EOS (Eulerian frame, equatorial wall) ===")
    warps = []
    for lab, R, sg, bt in (("gen_alc best (R=9.46, sig=0.953)", 9.46, 0.953, 0.1),
                           ("champion-scale wall (R=5, sig=2.36)", 5.0, 2.36, 0.1),
                           ("thin wall (R=100, sig=10)", 100.0, 10.0, 0.1),
                           ("relativistic (R=100, sig=10, v=0.99c)",
                            100.0, 10.0, 0.99)):
        w = warp_eos(R=R, sigma=sg, beta=bt, label=lab)
        warps.append(w)
        print(f"{lab}")
        print(f"    rho = {w['rho']:.4e} J/m^3  (analytic dev "
              f"{w['rho_dev']:.1e})")
        print(f"    principal stresses p_i = "
              + ", ".join(f"{v:.4e}" for v in w["p_principal"]))
        print(f"    w_i = p_i/rho          = "
              + ", ".join(f"{v:+.4f}" for v in w["w_principal"]))
        print(f"    |j|/|rho| = {w['j_over_rho']:.4f} (dimensionless: "
              f"momentum density / energy density)")
        print(f"    trace T^mu_mu = {w['T4_trace']:.4e} "
              f"(EM vacuum would be 0); NEC min = {w['nec_min']:.4e}")
    payload["demand"] = warps

    print("\n=== C. shape comparison (dimensionless EOS) ===")
    wa = warps[0]
    print(f"{'source':<38} {'w_1':>9} {'w_2':>9} {'w_3':>9} {'sum w':>9} "
          f"{'|j|/rho':>9}")
    print(f"{'Casimir flat Ir pair (gap)':<38} {fp['w_par']:>9.4f} "
          f"{fp['w_par']:>9.4f} {fp['eta']:>9.4f} "
          f"{2 * fp['w_par'] + fp['eta']:>9.4f} {0.0:>9.4f}")
    print(f"{'Casimir N8 cell (record path)':<38} {sr['w_par_cell']:>9.4f} "
          f"{sr['w_par_cell']:>9.4f} {sr['w_z_cell']:>9.4f} "
          f"{2 * sr['w_par_cell'] + sr['w_z_cell']:>9.4f} {0.0:>9.4f}")
    for w in warps:
        ws = w["w_principal"]
        print(f"{w['label'][:38]:<38} {ws[0]:>9.4f} {ws[1]:>9.4f} "
              f"{ws[2]:>9.4f} {sum(ws):>9.4f} {w['j_over_rho']:>9.4f}")
    gapmag = np.log10(abs(wa["rho"]) / sr["u_record"])
    print(f"\nmagnitude gap |rho_warp| / |u_Casimir,record| = "
          f"10^{gapmag:.2f}")

    print("\nshape overlap (scale-free cosine, plate normal free to rotate):")
    ov = {}
    for name, rc, pp, pz in (
            ("flat Ir pair (gap)", fp["rho"], fp["p_par"], fp["p_z"]),
            ("N8 cell (record)", sr["rho_cell"], sr["p_par_cell"],
             sr["p_z_cell"]),
            ("ideal PEC gap", -1.0, 1.0, -3.0)):
        for w in warps:
            o = shape_overlap(rc, pp, pz, w)
            ov[f"{name} vs {w['label']}"] = o
            print(f"  {name:<22} vs {w['label'][:34]:<34} "
                  f"cos = {o['cos']:+.4f} ({o['angle_deg']:5.1f} deg), "
                  f"cos_no_momentum = {o['cos_no_momentum']:+.4f}")
    payload["overlap"] = ov

    print("\nleast-squares residual after the best Casimir subtraction")
    print("  (Casimir scaled by lambda*, oriented optimally; residual is what")
    print("   some OTHER source must still supply):")
    resid = {}
    for name, rc, pp, pz in (
            ("flat Ir pair (gap)", fp["rho"], fp["p_par"], fp["p_z"]),
            ("N8 cell (record)", sr["rho_cell"], sr["p_par_cell"],
             sr["p_z_cell"]),
            ("ideal PEC gap", -1.0, 1.0, -3.0)):
        for w in warps:
            r = residual(rc, pp, pz, w)
            resid[f"{name} vs {w['label']}"] = r
            nec = min(r["residual_nec"])
            print(f"  {name:<22} vs {w['label'][:34]:<34} "
                  f"residual = {r['residual_frac'] * 100:5.1f}% of "
                  f"||T_warp||, min(rho+p)_residual = {nec:+.3e} J/m^3 "
                  f"({'NEC-VIOLATING' if nec < 0 else 'NEC-ok'})")
    payload["residual"] = resid

    print("\nwall scan (equatorial radius, gen_alc parameters):")
    ws = wall_scan()
    print(f"  peak |rho| = {abs(ws['rho_peak']):.4e} J/m^3 at r = "
          f"{ws['r_rho_peak']:.4f} m")
    print(f"  peak |j|   = {ws['j_peak']:.4e} J/m^3 at r = "
          f"{ws['r_j_peak']:.4f} m  -> |j|max/|rho|max = "
          f"{ws['j_peak_over_rho_peak']:.4f}")
    payload["wall_scan"] = {k: v for k, v in ws.items() if k != "rows"}
    payload["wall_scan"]["rows"] = ws["rows"]

    payload["comparison"] = {
        "magnitude_gap_orders": float(gapmag),
        "casimir_w": [fp["w_par"], fp["w_par"], fp["eta"]],
        "casimir_cell_w": [sr["w_par_cell"], sr["w_par_cell"], sr["w_z_cell"]],
        "warp_w": wa["w_principal"],
        "warp_j_over_rho": wa["j_over_rho"]}

    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
