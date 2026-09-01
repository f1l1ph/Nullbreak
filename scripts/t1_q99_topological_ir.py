#!/usr/bin/env python3
"""Q-99 -- topological / Dirac surface states on Ir: can d-band engineering
at the gap-facing surface beat bulk Ir's eps(i xi)?

Falsifier (queue Q-99): does a surface-state eps_eff(i xi) beat bulk Ir's
eps(i xi) by >= 0.05 orders in |E_flat| at s = 0.7 nm (also checked at 5 nm)?

Everything here is a 2D SHEET CONDUCTIVITY sigma_s(i xi) placed at the
Ir/vacuum interface on top of the FROZEN bulk Ir eps(i xi)
(lifshitz_ref.eps_ir).  Two plates, both engineered, identical -- the same
"two identical half-spaces" convention as the frozen Ir anchors
(4.129e-4 J/m^2 at 5 nm; 2.778e-2 J/m^2 local / 2.649e-2 worst-tunneling at
0.7 nm, foundry/tests/test_ir_dielectric.py + N8 sec.6).

Sheet-modified Fresnel coefficients (derived in the report sec.2; pinned by
gates G1/G2/G4/G5 below).  With chi_A(i xi) = sigma_s(i xi)/(eps0 xi) the
AREAL susceptibility [m], kappa_j = sqrt(k^2 + eps_j xi^2/c^2), k0 = xi/c:

  sheet directly on a substrate eps_s (zero standoff, zero volume):
    r_TM = (eps_s kap0 - kap_s + chi_A kap0 kap_s)
           / (eps_s kap0 + kap_s + chi_A kap0 kap_s)
    r_TE = (kap0 - kap_s - chi_A k0^2) / (kap0 + kap_s + chi_A k0^2)

  sheet at z = 0, vacuum standoff h, substrate below (used for the honest
  "one Ir layer removed and re-emitted as a sheet" redistribution arm):
    rho    = r_s e^{-2 kap0 h}                       (r_s = bare Fresnel)
    P_TM   = (1+rho)/(1-rho) + chi_A kap0   -> r_TM = (P-1)/(P+1)
    Q_TE   = (1-rho)/(1+rho) + chi_A k0^2/kap0 -> r_TE = (1-Q)/(1+Q)

Spectral-weight bookkeeping (the whole verdict rests on this): a surface
state CANNOT ADD ELECTRONS.  It can only redistribute the oscillator
strength that already belongs to the top atomic layer of Ir.  The
model-free ceiling is therefore the f-sum of ONE Ir(111) atomic layer's
valence electrons, granted to the sheet in its most favourable possible
spectral placement (all weight at omega -> 0).

No Docker, no SCUFF, no solver.  Static T = 0 equilibrium Casimir energies
only; no sampling time, no QI claim (F3).

Usage:
    python scripts/t1_q99_topological_ir.py --check
    python scripts/t1_q99_topological_ir.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import C, HBAR, eps_ir, lifshitz_E_per_A, pec  # noqa: E402
from lifshitz_ref import IR_G                                     # noqa: E402

HBAR_EVS = 6.582119569e-16
EPS0 = 8.8542e-12
M_E = 9.109e-31
QE = 1.602e-19

# ---- frozen anchors (do not edit; see module docstring) -------------------
E_IR_5NM = 4.129e-4           # J/m^2, |E_flat,Ir(5 nm)|, audit-grade
E_IR_FLOOR_LOCAL = 2.778e-2   # J/m^2, |E_flat,Ir(0.7 nm)|, local
E_IR_FLOOR_CORR = 2.649e-2    # J/m^2, worst-variant tunneling charged (N8)
XI_MEDIAN_EV = 7.58           # median of the 0.7 nm floor source band (Q-80)
XI_BAND_EV = (1.0, 35.0)      # 83.00 % of the 0.7 nm floor energy
GATE_ORDERS = 0.05            # Q-99 falsifier threshold

# ---- Ir(111) structure ---------------------------------------------------
A_IR = 3.839e-10              # fcc lattice constant, m (CRC)
N_ATOM_111 = 4.0 / (np.sqrt(3.0) * A_IR ** 2)     # atoms/m^2 in a (111) plane
D_111 = A_IR / np.sqrt(3.0)                       # (111) interlayer spacing, m
Z_VAL = 9.0                                       # Ir 5d^7 6s^2 valence e/atom
N_E_LAYER = Z_VAL * N_ATOM_111                    # valence e/m^2, one layer

# ---- Dirac / graphene constants -----------------------------------------
SIGMA0_GR = QE ** 2 / (4 * HBAR)      # graphene universal sigma (g = 4)
SIGMA0_1CONE = QE ** 2 / (16 * HBAR)  # ONE non-degenerate Dirac cone (g = 1)

OUT_JSON = ROOT / "data" / "artifacts" / "q99" / "t1_q99_topological_ir.json"


def rad(ev):
    return np.asarray(ev, float) / HBAR_EVS


# =========================================================================
# sheet conductivity models -> chi_A(i xi) [metres]
# =========================================================================
def chi_of_sigma(sigma_fn):
    """chi_A(i xi) = sigma_s(i xi) / (eps0 xi)."""
    def chi(xi):
        xi = np.asarray(xi, float)
        return np.asarray(sigma_fn(xi), float) / (EPS0 * xi)
    return chi


def chi_zero(xi):
    return np.zeros_like(np.asarray(xi, float))


def f_sum_weight(n_s, m_star):
    """W = int_0^inf Re sigma(omega) domega = pi n_s e^2 / (2 m*)  [S rad/s].

    Areal (2D) form of the optical f-sum rule.  For the model-free ceiling
    m* = m_e (bare mass): the band-restricted sum rule with m* < m_e borrows
    weight from higher bands and is itself capped by the bare-mass total."""
    return np.pi * n_s * QE ** 2 / (2.0 * m_star)


def chi_delta_at_zero(n_s, m_star=M_E):
    """ALL the weight W at omega -> 0 (undamped Drude limit).  This is the
    pointwise MAXIMUM of chi_A(i xi) over every causal, passive placement of
    the same weight:  chi_A(i xi) = 2 W / (pi eps0 xi^2)."""
    W = f_sum_weight(n_s, m_star)

    def chi(xi):
        xi = np.asarray(xi, float)
        return 2.0 * W / (np.pi * EPS0 * xi ** 2)
    return chi


def chi_delta_at(w0_ev, n_s, m_star=M_E):
    """All the weight W in a delta-oscillator at omega_0:
    chi_A(i xi) = (2/(pi eps0)) W / (w0^2 + xi^2)."""
    W = f_sum_weight(n_s, m_star)
    w0 = float(rad(w0_ev))

    def chi(xi):
        xi = np.asarray(xi, float)
        return 2.0 * W / (np.pi * EPS0 * (w0 ** 2 + xi ** 2))
    return chi


def chi_drude(n_s, m_star, gamma):
    """2D Drude sheet: sigma(i xi) = n_s e^2 / (m* (xi + gamma)).
    gamma -> 0 recovers chi_delta_at_zero (pinned by gate G6b)."""
    def sigma(xi):
        xi = np.asarray(xi, float)
        return n_s * QE ** 2 / (m_star * (xi + gamma))
    return chi_of_sigma(sigma)


def chi_drude_cut(n_s, m_star, gamma, w_cut_ev):
    """Band-limited Drude: Re sigma(w) = sigma_DC gamma^2/(gamma^2+w^2) for
    w < w_cut, 0 above -- a surface band of finite width carries NO spectral
    weight above its own band width.  Closed form of the KK integral:

      chi_A(i xi) = (2 sigma_DC gamma^2)/(pi eps0 (xi^2 - gamma^2))
                    * [ arctan(w_c/gamma)/gamma - arctan(w_c/xi)/xi ]
    """
    sigma_dc = n_s * QE ** 2 / (m_star * gamma)
    wc = float(rad(w_cut_ev))

    def chi(xi):
        xi = np.asarray(xi, float)
        den = xi ** 2 - gamma ** 2
        den = np.where(np.abs(den) < 1e-6 * xi ** 2, 1e-6 * xi ** 2, den)
        val = (np.arctan(wc / gamma) / gamma - np.arctan(wc / xi) / xi) / den
        return 2.0 * sigma_dc * gamma ** 2 * val / (np.pi * EPS0)
    return chi


def chi_dirac_interband(g=1.0, w_cut_ev=None):
    """Massless-Dirac interband sheet response.

    T = 0, mu = 0, g = g_s g_v the cone degeneracy:
        Re sigma_inter(omega) = g e^2 / (16 hbar)   for all omega > 0.
    graphene g = 4 -> e^2/(4 hbar) (the repo's SIGMA0); a single
    non-degenerate topological surface Dirac cone has g = 1, i.e. exactly
    ONE QUARTER of graphene.  On the imaginary axis the constant continues
    to itself; with a band cutoff w_c (no interband weight above the band
    width) the KK transform is
        sigma(i xi) = (2 sigma_uni / pi) arctan(w_c / xi).
    """
    s_uni = g * QE ** 2 / (16.0 * HBAR)
    if w_cut_ev is None:
        return chi_of_sigma(lambda xi: np.full_like(np.asarray(xi, float),
                                                    s_uni))
    wc = float(rad(w_cut_ev))
    return chi_of_sigma(
        lambda xi: (2.0 * s_uni / np.pi)
        * np.arctan(wc / np.asarray(xi, float)))


def chi_sum(*chis):
    def chi(xi):
        return sum(np.asarray(c(xi), float) for c in chis)
    return chi


# =========================================================================
# Fresnel coefficients
# =========================================================================
def _kappas(xi, k, eps_s):
    k0 = xi / C
    kap0 = np.sqrt(k ** 2 + k0 ** 2)
    kaps = np.sqrt(k ** 2 + eps_s * k0 ** 2)
    return k0, kap0, kaps


def r_bare(xi, k, eps_fn=eps_ir):
    e = eps_fn(xi)
    k0, kap0, kaps = _kappas(xi, k, e)
    return ((e * kap0 - kaps) / (e * kap0 + kaps),
            (kap0 - kaps) / (kap0 + kaps))


def r_sheet(xi, k, chi_fn, eps_fn=eps_ir):
    """Zero-thickness sheet sitting AT the substrate surface (h = 0)."""
    e = eps_fn(xi)
    chi = np.asarray(chi_fn(xi), float)
    k0, kap0, kaps = _kappas(xi, k, e)
    rtm = ((e * kap0 - kaps + chi * kap0 * kaps)
           / (e * kap0 + kaps + chi * kap0 * kaps))
    rte = ((kap0 - kaps - chi * k0 ** 2) / (kap0 + kaps + chi * k0 ** 2))
    return rtm, rte


def r_sheet_standoff(xi, k, chi_fn, h, eps_fn=eps_ir):
    """Sheet at z = 0, vacuum standoff h, substrate below."""
    e = eps_fn(xi)
    chi = np.asarray(chi_fn(xi), float)
    k0, kap0, kaps = _kappas(xi, k, e)
    ex = np.exp(-2.0 * kap0 * h)
    rho_tm = ((e * kap0 - kaps) / (e * kap0 + kaps)) * ex
    rho_te = ((kap0 - kaps) / (kap0 + kaps)) * ex
    P = (1.0 + rho_tm) / (1.0 - rho_tm) + chi * kap0
    rtm = (P - 1.0) / (P + 1.0)
    Q = (1.0 - rho_te) / (1.0 + rho_te) + chi * k0 ** 2 / kap0
    rte = (1.0 - Q) / (1.0 + Q)
    return rtm, rte


def r_layer(xi, k, eps_lay_fn, t, eps_fn=eps_ir):
    """Finite-thickness modified surface layer of thickness t on eps_fn."""
    e = eps_fn(xi)
    el = eps_lay_fn(xi)
    k0, kap0, kaps = _kappas(xi, k, e)
    kapl = np.sqrt(k ** 2 + el * k0 ** 2)
    r01_tm = (el * kap0 - kapl) / (el * kap0 + kapl)
    r01_te = (kap0 - kapl) / (kap0 + kapl)
    r12_tm = (e * kapl - el * kaps) / (e * kapl + el * kaps)
    r12_te = (kapl - kaps) / (kapl + kaps)
    ex = np.exp(-2.0 * kapl * t)
    return ((r01_tm + r12_tm * ex) / (1.0 + r01_tm * r12_tm * ex),
            (r01_te + r12_te * ex) / (1.0 + r01_te * r12_te * ex))


# =========================================================================
# Lifshitz energy for two identical plates with arbitrary r(xi, k)
# =========================================================================
# Exactly the grids of lifshitz_ref.lifshitz_E_per_A so that passing r_bare
# reproduces the frozen Ir anchor BIT-FOR-BIT (gate G0).
LX = np.linspace(np.log(1e11), np.log(1e19), 400)
LK = np.linspace(np.log(1e4), np.log(1e12), 400)
_XX, _KK = np.meshgrid(LX, LK, indexing="ij")
_XI, _K = np.exp(_XX), np.exp(_KK)
_KAP = np.sqrt(_K ** 2 + (_XI / C) ** 2)


def E_flat_r(d, r_fn, **kw):
    """Casimir energy per area (J/m^2, negative), two identical plates."""
    rtm, rte = r_fn(_XI, _K, **kw)
    x = np.exp(-2.0 * _KAP * d)
    f = (np.log1p(-rtm ** 2 * x) + np.log1p(-rte ** 2 * x)) * _K * _K * _XI
    inner = np.trapezoid(f, LK, axis=1)
    return HBAR / (4 * np.pi ** 2) * np.trapezoid(inner, LX)


GAPS_NM = (5.0, 0.7)
_BASE = {}


def baseline():
    if not _BASE:
        for g in GAPS_NM:
            _BASE[g] = abs(E_flat_r(g * 1e-9, r_bare))
    return _BASE


def price(r_fn, **kw):
    """Delta orders vs bulk Ir at each gap, plus the Q-81 generous column."""
    b = baseline()
    out = {}
    for g in GAPS_NM:
        e = abs(E_flat_r(g * 1e-9, r_fn, **kw))
        out[str(g)] = {"E": e, "ratio": e / b[g],
                       "d_orders": float(np.log10(e / b[g]))}
    out["0.7"]["d_orders_vs_corr"] = float(
        np.log10(out["0.7"]["E"] / E_IR_FLOOR_CORR))
    return out


# =========================================================================
# candidate parameter derivations (Phase 2)
# =========================================================================
HB2_OVER_ME_EVA2 = 7.61996           # hbar^2/m_e in eV*Angstrom^2


def rashba_m_star(alpha_ev_a, dk_tot_inv_a):
    """Rashba parabola E = hbar^2 k^2/(2 m*) +- alpha k has its two band
    minima at k0 = m* alpha / hbar^2, i.e. a TOTAL momentum splitting
    2 k0 = dk_tot between the two branches at the band bottom.  Hence
        m*/m_e = (hbar^2/m_e) (dk_tot/2) / alpha .
    """
    return (HB2_OVER_ME_EVA2 * (dk_tot_inv_a / 2.0) / alpha_ev_a)


def rashba_n_s(m_star_over_me, e_b_ev):
    """Sheet density of a Rashba-split 2D parabolic band filled to depth E_B.

    DOS per spin branch = m*/(2 pi hbar^2); the Rashba pair has TWO branches
    (one spin each), so the total DOS is m*/(pi hbar^2) -- the same as an
    unsplit spin-degenerate parabola.  n_s = m* E_B / (pi hbar^2).
    Returned in m^-2.  (The Rashba correction near the band bottom adds
    <~ m* alpha^2/(2 hbar^2) = 24 meV of extra filling here; ignored, and
    covered by the x2 generous variant.)
    """
    n_inv_a2 = m_star_over_me * e_b_ev / (np.pi * HB2_OVER_ME_EVA2)
    return n_inv_a2 * 1e20


# Varykhalov et al., PRL 108, 066804 (2012) / arXiv:1104.3308
ALPHA_R_EV_A = (1.3, 1.5)
DK_TOT_INV_A = 0.075
E_B_BARE_EV = 0.340        # bare Ir(111) surface state band bottom
E_B_GRAPH_EV = 0.190       # same state under 1 ML graphene
# arXiv:1205.1999, Ir(111) surface resonance gated by a graphene island
E0_ISLAND_EV = 0.160
M_ISLAND = 0.18            # |m*|/m_e (hole-like)


def candidates():
    """Phase-2 rows: (label, n_s [m^-2], m*/m_e, note)."""
    m_lo = rashba_m_star(ALPHA_R_EV_A[1], DK_TOT_INV_A)   # alpha=1.5 -> small
    m_hi = rashba_m_star(ALPHA_R_EV_A[0], DK_TOT_INV_A)   # alpha=1.3 -> large
    rows = []
    for tag, e_b in (("R1 bare Ir(111) Rashba SS", E_B_BARE_EV),
                     ("R2 Ir SS under 1 ML graphene", E_B_GRAPH_EV)):
        for m, al in ((m_hi, ALPHA_R_EV_A[0]), (m_lo, ALPHA_R_EV_A[1])):
            rows.append(dict(tag=f"{tag} (alpha={al} eV.A)",
                             n_s=rashba_n_s(m, e_b), m_star=m,
                             e_b=e_b, alpha=al))
    rows.append(dict(tag="R3 graphene-island-gated Ir resonance",
                     n_s=rashba_n_s(M_ISLAND, E0_ISLAND_EV),
                     m_star=M_ISLAND, e_b=E0_ISLAND_EV, alpha=None))
    return rows


# =========================================================================
# gate battery
# =========================================================================
class Gates:
    def __init__(self):
        self.n = self.bad = 0

    def __call__(self, name, val, lo, hi):
        self.n += 1
        ok = lo <= val <= hi
        self.bad += (not ok)
        print(f"  [{'ok  ' if ok else 'FAIL'}] {name}: {val:.6g} "
              f"in [{lo:g}, {hi:g}]")
        return ok

    def finish(self):
        print(f"\ngates: {self.n - self.bad}/{self.n} PASS")
        return 1 if self.bad else 0


def check() -> int:
    g = Gates()
    print("G0  Ir anchor: E_flat_r(r_bare) reproduces lifshitz_ref BIT-WISE")
    for gap in GAPS_NM:
        a = E_flat_r(gap * 1e-9, r_bare)
        b = lifshitz_E_per_A(gap * 1e-9, eps_ir)
        g(f"|E(r_bare)/E(lifshitz_ref)| - 1 @ {gap} nm",
          abs(a / b - 1.0), 0.0, 1e-14)
    g("|E_flat,Ir(5nm)|/4.129e-4", baseline()[5.0] / E_IR_5NM, 0.995, 1.005)
    g("|E_flat,Ir(0.7nm)|/2.778e-2 (local)",
      baseline()[0.7] / E_IR_FLOOR_LOCAL, 0.99, 1.01)
    g("|E_flat,Ir(5nm)|/|E_PEC|", baseline()[5.0] / abs(pec(5e-9)), 0.0, 1.0)

    print("G1  transparent sheet (chi_A = 0) == bare Ir, both formulas")
    g("r_sheet(chi=0) vs bare @0.7nm",
      abs(E_flat_r(0.7e-9, r_sheet, chi_fn=chi_zero) / baseline()[0.7] + 1),
      0.0, 1e-14)
    g("r_sheet_standoff(chi=0,h=0) vs bare @0.7nm",
      abs(E_flat_r(0.7e-9, r_sheet_standoff, chi_fn=chi_zero, h=0.0)
          / baseline()[0.7] + 1), 0.0, 1e-12)

    print("G2  non-retarded sheet identity: eps_s -> eps_s + k chi_A")
    xi, k = float(rad(XI_MEDIAN_EV)), 1.0 / 0.7e-9
    chi = chi_dirac_interband(4.0)
    cv = float(chi(np.array([xi]))[0])
    es = float(eps_ir(np.array([xi]))[0])
    want = (es - 1 + k * cv) / (es + 1 + k * cv)
    got = float(r_sheet(np.array([xi]), np.array([k]), chi)[0][0])
    g("r_TM sheet identity rel.dev", abs(got / want - 1), 0.0, 3e-3)

    print("G3  Q-51 cross-check: g = 4 Dirac sheet == t1_graphene_ir Model A")
    try:
        from t1_graphene_ir import SIGMA0, chi_A_A
        g("SIGMA0(Q-51) / (e^2/4hbar)", SIGMA0 / SIGMA0_GR, 1 - 1e-12,
          1 + 1e-12)
        xs = np.geomspace(1e13, 1e18, 40)
        g("max |chi_dirac(g=4)/chi_A_A - 1|",
          float(np.max(np.abs(chi(xs) / chi_A_A(xs) - 1.0))), 0.0, 1e-12)
    except Exception as exc:                                  # pragma: no cover
        print(f"  [FAIL] Q-51 import: {exc}")
        g.bad += 1
        g.n += 1
    g("1/sigma0_graphene [kOhm]", 1e-3 / SIGMA0_GR, 16.40, 16.48)
    g("sigma_1cone / sigma_graphene", SIGMA0_1CONE / SIGMA0_GR,
      0.25 - 1e-12, 0.25 + 1e-12)

    print("G4  standoff geometry: chi_A = 0, h = d111 == bare Ir @ d + 2h")
    a = E_flat_r(0.7e-9, r_sheet_standoff, chi_fn=chi_zero, h=D_111)
    b = E_flat_r(0.7e-9 + 2 * D_111, r_bare)
    g("recessed-vacuum identity rel.dev", abs(a / b - 1.0), 0.0, 1e-13)

    print("G5  sheet == thin slab limit (chi_A spread over t -> 0)")
    for t_nm in (0.01, 0.005):
        t = t_nm * 1e-9
        eps_lay = (lambda xi, t=t: 1.0
                   + np.asarray(chi(xi), float) / t)
        a = E_flat_r(0.7e-9, r_layer, eps_lay_fn=eps_lay, t=t)
        b = E_flat_r(0.7e-9, r_sheet, chi_fn=chi)
        g(f"slab(t={t_nm} nm)/sheet - 1", abs(a / b - 1.0), 0.0, 0.02)

    print("G6  f-sum bookkeeping")
    g("Ir(111) areal density / 1.57e19 m^-2", N_ATOM_111 / 1.57e19,
      0.99, 1.01)
    g("n_atom_111 / d111 / n_bulk(4/a^3)",
      (N_ATOM_111 / D_111) / (4.0 / A_IR ** 3), 1 - 1e-12, 1 + 1e-12)
    xs = np.geomspace(1e13, 1e18, 60)
    ceil = chi_delta_at_zero(N_E_LAYER)
    g("gamma->0 Drude == delta-at-zero (max rel.dev)",
      float(np.max(np.abs(chi_drude(N_E_LAYER, M_E, 1.0)(xs) / ceil(xs)
                          - 1.0))), 0.0, 1e-9)
    print("    (a) every arm that CLAIMS to be an Ir surface state must lie")
    print("        under the one-Ir-layer ceiling at every xi")
    arms = {"delta @ 7.58 eV": chi_delta_at(XI_MEDIAN_EV, N_E_LAYER)}
    for c in candidates():
        arms[c["tag"]] = chi_drude(c["n_s"], c["m_star"] * M_E, IR_G)
        arms[c["tag"] + " [g->0]"] = chi_delta_at_zero(c["n_s"],
                                                       c["m_star"] * M_E)
    for nm, c in arms.items():
        g(f"max chi[{nm}]/chi_ceiling", float(np.max(c(xs) / ceil(xs))),
          0.0, 1.0)
    print("    (b) the IDEALISED constant-sigma Dirac arms (Q-51 Model A")
    print("        class) have chi_A ~ 1/xi vs the ceiling's 1/xi^2, so they")
    print("        MUST cross it somewhere.  Q-51 precedent (pin P4): report")
    print("        the crossing and require it above the 1-35 eV floor band")
    print("        -- i.e. the arms are f-sum-honest where the energy lives.")
    W = f_sum_weight(N_E_LAYER, M_E)
    for gd in (1.0, 4.0):
        s_uni = gd * QE ** 2 / (16.0 * HBAR)
        xi_x = 2.0 * W / (np.pi * s_uni)
        print(f"        g = {gd:g}: chi_dirac exceeds the one-Ir-layer "
              f"ceiling above {xi_x * HBAR_EVS:.1f} eV")
        g(f"xi_cross(g={gd:g}) [eV] > band top {XI_BAND_EV[1]:g}",
          float(xi_x * HBAR_EVS), XI_BAND_EV[1], 1e4)

    print("G7  F3 direction gate: honest redistribution <= double-count "
          "ceiling")
    for lab, cfn in (("all-at-0", chi_delta_at_zero(N_E_LAYER)),
                     ("at 7.58 eV", chi_delta_at(XI_MEDIAN_EV, N_E_LAYER))):
        dc = E_flat_r(0.7e-9, r_sheet, chi_fn=cfn)
        hon = E_flat_r(0.7e-9, r_sheet_standoff, chi_fn=cfn, h=D_111)
        g(f"|E_honest|/|E_doublecount| [{lab}]", abs(hon / dc), 0.0, 1.0)
    print("G8  redistribution bound is monotone: all-at-zero >= any other")
    print("    placement of the SAME one-layer weight")
    top = abs(E_flat_r(0.7e-9, r_sheet_standoff,
                       chi_fn=chi_delta_at_zero(N_E_LAYER), h=D_111))
    for w0 in (0.5, 1.0, 3.0, XI_MEDIAN_EV, 20.0):
        v = abs(E_flat_r(0.7e-9, r_sheet_standoff,
                         chi_fn=chi_delta_at(w0, N_E_LAYER), h=D_111))
        g(f"|E(delta @ {w0:g} eV)| / |E(all at 0)|", v / top, 0.0, 1.0)
    return g.finish()


# =========================================================================
# reports
# =========================================================================
def _row(rows, tag, klass, res, extra=None):
    d = dict(arm=tag, klass=klass,
             d5=res["5.0"]["d_orders"], d07=res["0.7"]["d_orders"],
             d07_corr=res["0.7"]["d_orders_vs_corr"],
             E5=res["5.0"]["E"], E07=res["0.7"]["E"])
    if extra:
        d.update(extra)
    rows.append(d)
    print(f"{tag:<48} {klass:<10} {d['d5']:+9.4f} {d['d07']:+9.4f} "
          f"{d['d07_corr']:+9.4f}")
    return d


HDR = (f"{'arm':<48} {'class':<10} {'d5nm':>9} {'d0.7nm':>9} "
       f"{'d0.7/corr':>9}")


def run_ceilings(payload):
    print("\n=== Phase 1: model-free spectral-weight ceilings ===")
    print(f"Ir(111) areal density {N_ATOM_111:.4e} /m^2 x {Z_VAL:g} valence "
          f"e = {N_E_LAYER:.4e} e/m^2; d111 = {D_111 * 1e10:.4f} A")
    b = baseline()
    print(f"bulk-Ir baseline: |E(5nm)| = {b[5.0]:.5e} (anchor {E_IR_5NM:.3e}),"
          f" |E(0.7nm)| = {b[0.7]:.5e} (local anchor {E_IR_FLOOR_LOCAL:.3e})")
    print("\n" + HDR)
    rows = []
    c0 = chi_delta_at_zero(N_E_LAYER)
    cm = chi_delta_at(XI_MEDIAN_EV, N_E_LAYER)
    _row(rows, "C-A  1 layer f-sum, ALL at w->0, ON bulk Ir",
         "ceiling*", price(r_sheet, chi_fn=c0))
    _row(rows, f"C-B  1 layer f-sum, delta @ {XI_MEDIAN_EV} eV, ON bulk Ir",
         "ceiling*", price(r_sheet, chi_fn=cm))
    _row(rows, "H-0  layer REMOVED, no sheet (cost of removal)",
         "model", price(r_sheet_standoff, chi_fn=chi_zero, h=D_111))
    _row(rows, "H-A  layer removed, weight re-emitted ALL at w->0",
         "redist-ceil", price(r_sheet_standoff, chi_fn=c0, h=D_111))
    _row(rows, f"H-B  layer removed, weight re-emitted @ {XI_MEDIAN_EV} eV",
         "redist", price(r_sheet_standoff, chi_fn=cm, h=D_111))
    print("  H-A is THE model-free bound for a genuine surface state: the")
    print("  strict supremum over every causal-passive spectral placement of")
    print("  the top layer's own valence weight (|E| is monotone in chi_A,")
    print("  and chi_A is maximised pointwise by all-weight-at-zero).")
    print("  * ceiling arms DOUBLE-COUNT the top layer's electrons (sheet "
          "added on top of\n    the full bulk Ir eps) -- strict upper "
          "bounds, physically unreachable.")
    payload["ceilings"] = dict(
        rows=rows, n_atom_111=N_ATOM_111, d111_m=D_111,
        n_e_layer=N_E_LAYER, z_val=Z_VAL, a_ir_m=A_IR,
        baseline={str(k): v for k, v in b.items()})
    return rows


def run_dirac(payload):
    print("\n=== Phase 1b: idealised Dirac / topological surface cones ===")
    print("interband sigma = g e^2/(16 hbar): g = 1 (single non-degenerate")
    print("topological cone) is exactly 1/4 of graphene's g = 4.")
    print("\n" + HDR)
    rows = []
    for g_deg, wc, lab in ((1.0, None, "D1  single Dirac cone g=1, no cutoff"),
                           (1.0, 3.0, "D1c single cone g=1, band cutoff 3 eV"),
                           (1.0, 10.0, "D1d single cone g=1, cutoff 10 eV"),
                           (4.0, None, "D4  g=4 (graphene Model A) on Ir")):
        _row(rows, lab, "ceiling", price(r_sheet,
                                         chi_fn=chi_dirac_interband(g_deg, wc)),
             {"g": g_deg, "w_cut_eV": wc})
    try:
        from t1_graphene_ir import chi_A_B
        _row(rows, "D4b graphene Model B (Q-51 f-sum anchored) on Ir",
             "ceiling", price(r_sheet, chi_fn=chi_A_B))
    except Exception as exc:                                  # pragma: no cover
        print(f"  (Q-51 chi_A_B unavailable: {exc})")
    print("  All D-rows are zero-standoff, zero-volume sheets ON TOP of the")
    print("  full bulk Ir -- the Q-34/Q-51 'impossible by construction' class.")
    payload["dirac"] = rows
    return rows


def run_candidates(payload):
    print("\n=== Phase 2: measured Ir surface states (Varykhalov 2012; "
          "arXiv:1205.1999) ===")
    print(f"{'row':<44} {'n_s [m^-2]':>11} {'m*/m_e':>7} {'n_s/n_layer':>11}")
    rows = []
    for c in candidates():
        print(f"{c['tag']:<44} {c['n_s']:11.3e} {c['m_star']:7.4f} "
              f"{c['n_s'] / N_E_LAYER:11.3e}")
    print("\n" + HDR)
    for c in candidates():
        m = c["m_star"] * M_E
        for lab, cfn, kl in (
                ("Drude g=Ir gamma", chi_drude(c["n_s"], m, IR_G), "model"),
                ("Drude gamma->0 (= its own f-sum ceiling)",
                 chi_delta_at_zero(c["n_s"], m), "ceiling"),
                (f"band-limited (cutoff {c['e_b']:.3f} eV)",
                 chi_drude_cut(c["n_s"], m, IR_G, c["e_b"]), "model"),
                ("x2 generous n_s, gamma->0",
                 chi_delta_at_zero(2 * c["n_s"], m), "ceiling")):
            short = c["tag"].split("(")[0].strip()[:3] + (
                f" a={c['alpha']:g}" if c["alpha"] else "")
            r = _row(rows, f"{short} {lab}", kl,
                     price(r_sheet, chi_fn=cfn),
                     {"n_s": c["n_s"], "m_star": c["m_star"],
                      "e_b": c["e_b"], "alpha": c["alpha"], "variant": lab,
                      "tag": c["tag"]})
            del r
    payload["candidates"] = dict(rows=rows, params=candidates(),
                                 gamma_ir_rad_s=IR_G,
                                 gamma_ir_eV=IR_G * HBAR_EVS)
    return rows


K_LIST = (1.5, 2.0, 3.0)
T_LIST_NM = (1.0, 0.3)


def _eps_scaled(k):
    def eps(xi):
        return 1.0 + k * (np.asarray(eps_ir(xi), float) - 1.0)
    return eps


def run_layer(payload):
    print("\n=== Phase 1c (bonus): modified-eps surface layer on Ir ===")
    print("eps_layer(i xi) = 1 + k [eps_Ir(i xi) - 1]  (chi scaling: keeps")
    print("eps -> 1 as xi -> inf, i.e. respects the f-sum; the literal")
    print("'k x eps_Ir' saturates at k > 1 and is not causal-passive).")
    print("\n" + HDR)
    rows = []
    for t_nm in T_LIST_NM:
        for k in K_LIST:
            _row(rows, f"L  eps=1+{k:g}(eps_Ir-1), t = {t_nm:g} nm",
                 "unbuildable", price(r_layer, eps_lay_fn=_eps_scaled(k),
                                      t=t_nm * 1e-9),
                 {"k": k, "t_nm": t_nm})
    # solve for k* that buys +0.05 orders at 0.7 nm
    ks = {}
    for t_nm in T_LIST_NM:
        lo, hi = 1.0, 400.0
        f = lambda kk: np.log10(  # noqa: E731
            abs(E_flat_r(0.7e-9, r_layer, eps_lay_fn=_eps_scaled(kk),
                         t=t_nm * 1e-9)) / baseline()[0.7]) - GATE_ORDERS
        if f(hi) < 0:
            ks[t_nm] = None
            print(f"  k* for +{GATE_ORDERS} orders at t = {t_nm:g} nm: "
                  f"NOT REACHABLE even at k = {hi:g} "
                  f"(best {f(hi) + GATE_ORDERS:+.4f} orders)")
            continue
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if f(mid) < 0:
                lo = mid
            else:
                hi = mid
        ks[t_nm] = 0.5 * (lo + hi)
        print(f"  k* for +{GATE_ORDERS} orders at t = {t_nm:g} nm: "
              f"k = {ks[t_nm]:.3f}")
    print("  f-sum verdict: k x chi at fixed volume == k x oscillator")
    print("  strength == k x valence electron density.  Ir already carries")
    print("  9 valence e at 7.07e28 /m^3 -- the densest element in the")
    print("  palette.  Roadmap P8: +1.85 orders would need x24 electron")
    print("  density with no identified mechanism; k > 1 here is the same")
    print("  currency and has none either.")
    payload["layer"] = dict(rows=rows,
                            k_star={str(t): v for t, v in ks.items()},
                            gate_orders=GATE_ORDERS)
    return rows


def run_robust(payload):
    """(a) how the model-free redistribution bound moves if the engineering
    reaches N atomic layers deep; (b) bulk chi-scaling vs roadmap P8."""
    print("\n=== Phase 1d: robustness ===")
    print("(a) N-layer redistribution: remove the top N Ir(111) layers and")
    print("    re-emit ALL their valence f-sum weight as a sheet at the")
    print("    ORIGINAL surface plane, all at omega -> 0 (the pointwise")
    print("    maximum of chi_A over every causal placement of that weight).")
    print("\n" + HDR)
    rows = []
    for n in (1, 2, 3, 4):
        kl = "redist-ceil" if n == 1 else "not-a-surface-state"
        _row(rows, f"H-A(N={n})  top {n} layer(s) redistributed", kl,
             price(r_sheet_standoff,
                   chi_fn=chi_delta_at_zero(n * N_E_LAYER), h=n * D_111),
             {"n_layers": n})
    print("\n(b) BULK chi scaling eps = 1 + k(eps_Ir - 1), half-space --")
    print("    k == multiple of Ir's valence electron density; cross-check")
    print("    against roadmap P8 (+1.85 orders <-> x24 electron density).")
    print("\n" + HDR)
    brows = []
    for k in (1.226, 1.5, 2.0, 3.0, 24.0):
        _row(brows, f"B  bulk eps = 1 + {k:g}(eps_Ir - 1)", "unbuildable",
             price(r_bare, eps_fn=_eps_scaled(k)), {"k": k})
    print("  N >= 2 is NOT a surface state: it collapses 0.44-0.89 nm of")
    print("  BULK Ir valence charge into a zero-thickness undamped sheet")
    print("  (a perfect 2D screen) -- the Q-34 zero-volume class, and the")
    print("  same no-mechanism currency as the bulk-k rows below.  Only")
    print("  N = 1 bounds an actual surface state.")
    payload["robust"] = dict(n_layer=rows, bulk_k=brows)
    return rows


def verdict(payload):
    allrows = (payload.get("ceilings", {}).get("rows", [])
               + payload.get("dirac", [])
               + payload.get("candidates", {}).get("rows", [])
               + payload.get("layer", {}).get("rows", [])
               + payload.get("robust", {}).get("n_layer", []))
    real = [r for r in allrows if r["klass"] == "model"]
    redist = [r for r in allrows if r["klass"] == "redist-ceil"]
    best_real = max(real, key=lambda r: r["d07"]) if real else None
    best_any = max(allrows, key=lambda r: r["d07"])
    print("\n=== Q-99 falsifier grading (gate +%.2f orders at 0.7 nm) ==="
          % GATE_ORDERS)
    if best_real:
        print(f"  best PHYSICAL arm: {best_real['arm']}  "
              f"{best_real['d07']:+.4f} orders @0.7nm, "
              f"{best_real['d5']:+.4f} @5nm")
    if redist:
        br = max(redist, key=lambda r: r["d07"])
        print(f"  MODEL-FREE redistribution bound (1 Ir layer, best possible"
              f" spectral placement): {br['d07']:+.4f} orders @0.7nm, "
              f"{br['d5']:+.4f} @5nm")
    print(f"  best ANY arm (incl. unreachable ceilings): {best_any['arm']}  "
          f"{best_any['d07']:+.4f} orders")
    fires = bool(best_real and best_real["d07"] >= GATE_ORDERS)
    tag = "FIRES -> OPEN" if fires else "does NOT fire -> CLOSED (negative)"
    print(f"  falsifier {tag}")
    payload["verdict"] = dict(gate_orders=GATE_ORDERS,
                              best_physical=best_real, best_any=best_any,
                              redistribution_bound=(max(
                                  redist, key=lambda r: r["d07"])
                                  if redist else None),
                              falsifier_fires=fires)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if a.check and not a.all:
        return check()
    payload = {"spec": "TASK_QUEUE Q-99 -- topological/Dirac surface state "
                       "on Ir: does a surface eps_eff(i xi) beat bulk Ir?",
               "work_date": "2026-09-01",
               "anchors": {"E_ir_5nm": E_IR_5NM,
                           "E_ir_floor_local": E_IR_FLOOR_LOCAL,
                           "E_ir_floor_corr": E_IR_FLOOR_CORR,
                           "xi_median_eV": XI_MEDIAN_EV,
                           "xi_band_eV": XI_BAND_EV}}
    print("=== Q-99 gate battery ===")
    rc = check()
    payload["check_pass"] = (rc == 0)
    if rc:
        print("gates FAILED -- refusing to report numbers")
        return 1
    run_ceilings(payload)
    run_dirac(payload)
    run_candidates(payload)
    run_layer(payload)
    run_robust(payload)
    verdict(payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
