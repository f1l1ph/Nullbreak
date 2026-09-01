#!/usr/bin/env python3
"""Q-101 -- Ir-based Heusler / half-Heusler alloys: can substitutional alloying
of iridium beat bulk Ir's eps(i xi) at the Casimir gap?

Falsifier (queue Q-101, restated on the frozen anchors): does ANY Ir-based
Heusler or half-Heusler beat bulk Ir by >= 0.05 orders in |E_flat| for two
identical half-spaces at T = 0, s = 0.7 nm (also reported at 5 nm)?
"Orders" = log10(|E_cand| / |E_Ir|).

FROZEN ANCHORS (gate G0, reproduced not asserted)
    |E_flat,Ir(5 nm)|   = 4.129250e-4 J/m^2   (Q-9 record, audit-grade)
    |E_flat,Ir(0.7 nm)| = 2.777502e-2 J/m^2   (LOCAL; 2.649e-2 is the
                          worst-variant tunneling-charged comparator, N8 s.6)
    band weight 1-35 eV = 83.00 % of the 0.7 nm energy, median xi = 7.58 eV
All from `lifshitz_ref.lifshitz_E_per_A(d, eps_ir)` -- the same call, same
grids, so the candidate rows are same-machinery differences.

THE ARGUMENT IN ONE PARAGRAPH
-----------------------------
Every candidate here is a substitutional dilution of iridium: it replaces
Ir atoms (9 valence e-, 14.15 A^3/atom) by lighter, lower-valence atoms
(Mn 7, Cr 6, V 5, Ti 4, Al 3, ...) at a volume per atom that is never
smaller than Ir's.  Casimir energy at nm gaps is a monotone functional of
eps(i xi), and eps(i xi) is bounded pointwise by the total valence electron
density through the f-sum rule.  So the whole axis is priced by ONE number
per compound: n_val, the valence electrons per unit volume.  Iridium is
essentially the densest-valence solid available; alloying it can only go
down.  Sections A/B below turn that into numbers.

(A) MODEL-FREE CEILING.  Any causal, passive eps admits a Lorentz-oscillator
representation eps(i xi) - 1 = sum_j f_j wp_all^2 / (w_j^2 + xi^2) with
sum_j f_j = 1 and wp_all^2 = n_val e^2/(eps0 m_e) fixed by the f-sum rule.
Each term is maximised at w_j -> 0, so pointwise

        eps(i xi) - 1  <=  wp_all^2 / xi^2                        (CEIL)

-- the undamped free-electron gas.  This is the same argument as Q-99 G8
(there in areal form for a sheet; here in volume form for a half-space) and
the same "kill-bound envelope" logic as Q-81.  |E_flat| is monotone in eps
pointwise (gate G3), so CEIL priced through Lifshitz is a strict upper bound
on the candidate.  CEIL is calibrated by applying it to IRIDIUM ITSELF: the
gap between Ir's ceiling and Ir's actual |E_flat| is how much a ceiling
overstates a real 5d metal.

(B) CLASS-TYPICAL BRACKET.  Causal Drude+Lorentz models whose TOTAL f-sum is
exactly n_val, scanned over the Drude weight (1-9 eV) and over the placement
of the interband remainder (1-16 eV), with gamma from Heusler-class
resistivities (50-500 uOhm.cm) and the gamma -> 0 corner included.  18-VEC
half-Heuslers (IrNbSn, IrZrSb, IrVSi, IrTiP) are semiconductors: priced with
wp_Drude = 0.

(C) PER-CANDIDATE MEASURED/DFT PRICING -- EMPTY.  The literature phase
(data/research/q101_candidates.json, data/research/agent_reports/researcher/
2026-09-01-q101-heusler-ir-lit.md) returned ZERO verified optical numbers:
no eps(w), sigma(w), n/k, wp or eps_inf exists for any Ir-Heusler compound.
Every optical field in that file is null.  The verdict therefore rests on
(A) + (B), which is stated openly in the report.  Crystallography (the only
input (A) needs) is taken from Materials Project / OQMD OPTIMADE, retrieved
2026-09-01 and pinned in STRUCT below.

No Docker, no SCUFF, no solver.  Static T = 0 equilibrium Casimir energies
only; no sampling time, no QI claim (F3).

Usage:
    python scripts/t1_q101_heusler_ir.py --check
    python scripts/t1_q101_heusler_ir.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import C, eps_ir, lifshitz_E_per_A, pec        # noqa: E402
from lifshitz_ref import IR_G, IR_WP                             # noqa: E402
from t1_kk_core import EPS0, HBAR_EVS, QE, M_E, hwp1             # noqa: E402
from t1_ir_eps_ixi import N_ATOM, WP_EV, G_EV                    # noqa: E402

# ---- frozen anchors -------------------------------------------------------
E_IR_5NM = 4.129250e-4         # J/m^2, |E_flat,Ir(5 nm)|
E_IR_FLOOR_LOCAL = 2.777502e-2  # J/m^2, |E_flat,Ir(0.7 nm)|, LOCAL
E_IR_FLOOR_CORR = 2.649e-2     # J/m^2, worst-variant tunneling charged (N8)
XI_MEDIAN_EV = 7.58            # median of the 0.7 nm floor source band
XI_BAND_EV = (1.0, 35.0)       # 83.00 % of the 0.7 nm floor energy
BAND_FRAC = 0.8300
GATE_ORDERS = 0.05             # Q-101 falsifier threshold
GAPS_NM = (5.0, 0.7)

Z_VAL_IR = 9.0                 # Ir 5d^7 6s^2
N_VAL_IR = Z_VAL_IR * N_ATOM   # valence e-/m^3 in bulk fcc Ir
V_ATOM_IR_A3 = 1e30 / N_ATOM   # A^3 per Ir atom (frozen density spine)

OUT_JSON = ROOT / "data" / "artifacts" / "q101" / "t1_q101_heusler_ir.json"
LIT_JSON = ROOT / "data" / "research" / "q101_candidates.json"

# =========================================================================
# valence-electron counting rules
# =========================================================================
# Rule A (default, the brief's rule): transition metals contribute (n-1)d +
# ns; main-group atoms contribute ns + np.  This is the standard Heusler VEC
# convention (Graf, Felser & Parkin, Prog. Solid State Chem. 39, 1 (2011)).
VAL_A = {"Ir": 9, "Rh": 9, "Mn": 7, "Cr": 6, "V": 5, "Nb": 5, "Ti": 4,
         "Zr": 4, "Sb": 5, "P": 5, "Sn": 4, "Si": 4, "Ge": 4, "Al": 3,
         "Ga": 3, "B": 3}
# Rule B ("s+d only for the transition metals"): the main-group sp electrons
# are dropped entirely -- they sit in deep bonding states, not at E_F.  Lower
# n_val, i.e. adverse to the candidates.
VAL_B = {k: (v if k in ("Ir", "Rh", "Mn", "Cr", "V", "Nb", "Ti", "Zr")
             else 0) for k, v in VAL_A.items()}
# Rule C (semicore-generous): additionally count the filled semicore shells
# that lie within ~40 eV of E_F -- (n-1)d^10 for Ga/Ge/Sn/Sb, and, applied
# CONSISTENTLY, the (n-1)p^6 of every transition metal INCLUDING Ir itself
# (Ir 5p^6 -> 15).  Raises the ceiling of the candidates AND of iridium.
VAL_C = dict(VAL_A)
for _k in ("Ir", "Rh", "Mn", "Cr", "V", "Nb", "Ti", "Zr"):
    VAL_C[_k] += 6
for _k, _d in (("Ga", 10), ("Ge", 10), ("Sn", 10), ("Sb", 10)):
    VAL_C[_k] += _d
RULES = {"A": VAL_A, "B": VAL_B, "C": VAL_C}


def parse_formula(f: str) -> dict:
    """'Ir2MnAl' -> {'Ir': 2, 'Mn': 1, 'Al': 1}."""
    import re
    out: dict = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", f):
        if el:
            out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


def valence(f: str, rule: str = "A") -> float:
    tab = RULES[rule]
    return float(sum(n * tab[el] for el, n in parse_formula(f).items()))


# =========================================================================
# crystallography -- volume per formula unit, A^3
# =========================================================================
# Retrieved 2026-09-01 from the Materials Project OPTIMADE endpoint
# (https://optimade.materialsproject.org/v1/structures) and, where MP has no
# entry, the OQMD OPTIMADE endpoint (https://oqmd.org/optimade/v1/structures).
# v_fu is |det(lattice_vectors)| / (formula units in the returned cell); for
# the cubic C1b / L2_1 rows the returned cell is the fcc primitive cell (one
# f.u.), so a_cubic = (4 v_fu)^(1/3).  Only the VOLUME enters the bound.
#
# "envelope" rows have no bulk entry in either database (they exist only as
# DFT papers with no deposited structure).  They are priced at
# V_ENV_PER_ATOM = 13.0 A^3/atom -- BELOW every Ir-compound volume actually
# measured in this set (min observed 13.70, Ir metal itself 14.15), i.e. a
# deliberately over-dense, generous stand-in.
V_ENV_PER_ATOM = 13.0

STRUCT = {
    # formula:     (v_fu A^3, atoms/f.u., structure, source)
    "IrMnSb":  (57.193, 3, "C1b half-Heusler (cubic F-43m)", "MP mp-10154"),
    "IrMnSn":  (57.843, 3, "C1b half-Heusler (cubic F-43m)", "MP mp-11480"),
    "IrMnAl":  (51.710, 3, "C1b half-Heusler (cubic)", "MP mp-1221621"),
    "IrMnGa":  (49.396, 3, "C1b half-Heusler (cubic)", "MP mp-1206694"),
    "Ir2MnAl": (54.815, 4, "L2_1 full Heusler (cubic)", "MP mp-864950"),
    "Ir2MnGa": (55.452, 4, "L2_1 full Heusler (cubic)", "MP mp-865088"),
    "IrTiSi":  (43.505, 3, "TiNiSi-type orthorhombic Pnma (NOT C1b)",
                "MP mp-1103248"),
    "IrVSi":   (41.590, 3, "TiNiSi-type orthorhombic Pnma (NOT C1b)",
                "OQMD 5626008"),
    # --- no bulk structure in MP or OQMD: envelope volumes ---------------
    "IrTiP":   (None, 3, "C1b half-Heusler (assumed)", "envelope"),
    "IrNbSn":  (None, 3, "C1b half-Heusler (assumed)", "envelope"),
    "IrZrSb":  (None, 3, "C1b half-Heusler (assumed)", "envelope"),
    "Ir2CrAl": (None, 4, "L2_1 full Heusler (assumed)", "envelope"),
    "Ir2VAl":  (None, 4, "L2_1 full Heusler (assumed)", "envelope"),
    "Ir2VSi":  (None, 4, "L2_1 full Heusler (assumed)", "envelope"),
    "Ir2CrB":  (None, 4, "L2_1 full Heusler (assumed)", "envelope"),
    "Ir2CrSi": (None, 4, "L2_1 full Heusler (assumed)", "envelope"),
    "Ir2CrGe": (None, 4, "L2_1 full Heusler (assumed)", "envelope"),
    "Ir2CrGa": (None, 4, "L2_1 full Heusler (assumed)", "envelope"),
    "IrRhCrSi": (None, 4, "Y-type quaternary Heusler (assumed)", "envelope"),
    "IrRhCrGe": (None, 4, "Y-type quaternary Heusler (assumed)", "envelope"),
    "IrCrMnAl": (None, 4, "quaternary Heusler (assumed)", "envelope"),
    "IrCrMnGa": (None, 4, "quaternary Heusler (assumed)", "envelope"),
}
# 18-electron (VEC = 18) rows: semiconductors / semimetals, no Drude weight
SEMICONDUCTORS = {"IrNbSn": 0.72, "IrZrSb": 1.33, "IrVSi": None,
                  "IrTiP": None}


def v_fu(f: str) -> float:
    v, na, _, _ = STRUCT[f]
    return v if v is not None else V_ENV_PER_ATOM * na


def n_val_of(f: str, rule: str = "A") -> float:
    """Valence electrons per m^3."""
    return valence(f, rule) / (v_fu(f) * 1e-30)


def a_cubic(f: str) -> float:
    """Cubic lattice constant in A for the C1b / L2_1 rows (4 f.u./cell)."""
    return (4.0 * v_fu(f)) ** (1.0 / 3.0)


# =========================================================================
# dielectric models
# =========================================================================
def hwp_all_eV(n_val: float) -> float:
    """hbar * total-f-sum plasma energy, eV:  wp^2 = n_val e^2/(eps0 m_e)."""
    return float(hwp1(n_val))


def eps_free_gas(n_val: float):
    """Undamped free-electron gas carrying electron density n_val: the
    POINTWISE MAXIMUM of the contribution those electrons can make to
    eps(i xi) - 1 under the f-sum rule."""
    wp = hwp_all_eV(n_val) / HBAR_EVS                     # rad/s

    def fn(xi):
        return 1.0 + wp ** 2 / np.asarray(xi, float) ** 2
    return fn


def core_surcharge(xi):
    """Deep-shell (non-valence) part of iridium's measured eps(i xi).

    The valence-only free-gas ceiling is a ceiling on the VALENCE
    contribution alone; a real solid also polarizes its core shells, and
    above ~35 eV iridium's own curve exceeds its valence ceiling because the
    5p/4f/4d weight is included in the KK fit.  Define

        D_core,Ir(i xi) = max(0, eps_Ir(i xi) - 1 - wp_val,Ir^2/xi^2)

    and GRANT IT IN FULL to every candidate.  That is generous twice over:
    (i) every candidate has strictly fewer core electrons per volume than Ir
    metal (it substitutes Z = 77 atoms by Z <= 51 ones and never densifies),
    and (ii) lighter atoms' core weight sits at LOWER binding energies only
    for the semicore d shells, which rule C prices separately.  With the
    surcharge included the ceiling provably dominates eps_Ir at every xi
    (gate G2), which the bare valence ceiling does not."""
    xi = np.asarray(xi, float)
    wpv = hwp_all_eV(N_VAL_IR) / HBAR_EVS
    return np.maximum(0.0, np.asarray(eps_ir(xi), float) - 1.0
                      - wpv ** 2 / xi ** 2)


def eps_ceiling(n_val: float):
    """(CEIL) valence free-gas ceiling + iridium's own core surcharge."""
    wp = hwp_all_eV(n_val) / HBAR_EVS                     # rad/s

    def fn(xi):
        xi = np.asarray(xi, float)
        return 1.0 + wp ** 2 / xi ** 2 + core_surcharge(xi)
    return fn


def eps_scaled_ir(kappa: float):
    """'Ir-shaped spectrum, candidate f-sum': eps = 1 + kappa (eps_Ir - 1).
    Herglotz for kappa > 0; f-sum = kappa x Ir's.  kappa = n_val ratio."""
    def fn(xi):
        return 1.0 + kappa * (np.asarray(eps_ir(xi), float) - 1.0)
    return fn


# Semicore shells of the non-Ir species: (electrons, binding energy eV).
# Counts are the outermost closed shell(s) below the valence manifold; the
# energy is the LOWEST subshell binding energy of that group (approximate
# XPS/NIST values), applied to the whole group -- generous by construction.
# Everything deeper (Cr 2p at 584 eV, Sb 3d at 528 eV, ...) is > 500 eV,
# i.e. two decades above the 7.58 eV band median, and is dropped.
SEMICORE = {"Rh": (8, 47.3), "Mn": (8, 47.2), "Cr": (8, 42.5),
            "V": (8, 37.2), "Ti": (8, 32.6), "Nb": (8, 34.3),
            "Zr": (8, 28.5), "Ga": (10, 18.7), "Ge": (10, 29.2),
            "Sn": (10, 23.9), "Sb": (10, 31.5), "Al": (6, 72.7),
            "Si": (6, 99.2), "P": (6, 135.0), "B": (2, 188.0),
            "Ir": (8, 57.3)}


def eps_hybrid(f_ir: float, n_val_non_ir: float, semicore=()):
    """(B2) Ir sublattice capped at its bulk-Ir per-atom contribution,
    every NON-Ir valence electron granted the undamped free-gas ceiling.

    f_ir = n_Ir(candidate) / n_Ir(bulk fcc Ir)   [Ir atoms per volume ratio]
    Additive-polarizability mixing: eps - 1 is linear in the density of each
    species (exact for a Drude term, exact for dilute Lorentz oscillators).
    `semicore` is a list of (electron density m^-3, binding energy eV) for
    the non-Ir semicore shells, each added as a Lorentz oscillator at its own
    binding energy (the Ir cores are already carried by f_ir eps_Ir)."""
    wp = hwp_all_eV(n_val_non_ir) / HBAR_EVS if n_val_non_ir > 0 else 0.0
    sc = [(hwp_all_eV(n), eb) for n, eb in semicore if n > 0]

    def fn(xi):
        xi = np.asarray(xi, float)
        out = 1.0 + f_ir * (np.asarray(eps_ir(xi), float) - 1.0) \
            + wp ** 2 / xi ** 2
        if sc:
            x = xi * HBAR_EVS
            for w, eb in sc:
                out = out + w ** 2 / (eb ** 2 + x ** 2)
        return out
    return fn


def eps_drude_lorentz(n_val: float, hwp_drude: float, gamma_eV: float,
                      placement):
    """(B) Causal Drude + Lorentz model with TOTAL f-sum == n_val exactly.

    placement: list of (energy_eV, fraction) for the interband remainder;
    fractions must sum to 1.  As xi -> inf, (eps-1) xi^2 -> wp_all^2 for any
    placement, so the f-sum rule is satisfied by construction (gate G6)."""
    wa = hwp_all_eV(n_val)
    wd = min(hwp_drude, wa)
    rem2 = max(wa ** 2 - wd ** 2, 0.0)
    fr = np.array([p[1] for p in placement], float)
    if abs(fr.sum() - 1.0) > 1e-12:
        raise ValueError("placement fractions must sum to 1")
    ws = np.array([p[0] for p in placement], float)

    def fn(xi):
        x = np.asarray(xi, float) * HBAR_EVS                # eV
        out = np.ones_like(x)
        if wd > 0:
            out = out + wd ** 2 / (x * (x + gamma_eV))
        for w, f in zip(ws, fr):
            out = out + f * rem2 / (w ** 2 + x ** 2)
        return out
    fn.weights = (wd ** 2, rem2, wa ** 2)                   # eV^2, f-sum
    return fn


def gamma_from_rho(hwp_drude_eV: float, rho_uohm_cm: float) -> float:
    """Drude damping in eV from sigma_DC = eps0 wp^2/gamma.

    rho in uOhm.cm; gamma_eV = eps0 (hwp)^2 rho / hbar_eVs.  Sanity: Ir's
    audit-grade optical pair (8.97152 eV, 0.223755 eV) inverts to
    20.67 uOhm.cm -- the film-like value pinned by the 2026-08-31
    finite-temperature report (gate G6)."""
    rho = rho_uohm_cm * 1e-8                                # Ohm.m
    return EPS0 * hwp_drude_eV ** 2 * rho / HBAR_EVS


def rho_from_gamma(hwp_drude_eV: float, gamma_eV: float) -> float:
    return gamma_eV * HBAR_EVS / (EPS0 * hwp_drude_eV ** 2) * 1e8


# =========================================================================
# pricing
# =========================================================================
_BASE: dict = {}


def baseline() -> dict:
    if not _BASE:
        for g in GAPS_NM:
            _BASE[g] = abs(lifshitz_E_per_A(g * 1e-9, eps_ir))
    return _BASE


def price(eps_fn) -> dict:
    b = baseline()
    out = {}
    for g in GAPS_NM:
        e = abs(lifshitz_E_per_A(g * 1e-9, eps_fn))
        out[str(g)] = {"E": e, "ratio": e / b[g],
                       "d_orders": float(np.log10(e / b[g]))}
    out["0.7"]["d_orders_vs_corr"] = float(
        np.log10(out["0.7"]["E"] / E_IR_FLOOR_CORR))
    return out


# ---- spectral forensics (G0) ---------------------------------------------
_LX = np.linspace(np.log(1e11), np.log(1e19), 400)
_LK = np.linspace(np.log(1e4), np.log(1e12), 400)
_XX, _KK = np.meshgrid(_LX, _LK, indexing="ij")
_XI, _K = np.exp(_XX), np.exp(_KK)
_KAP = np.sqrt(_K ** 2 + (_XI / C) ** 2)
_EV = np.exp(_LX) * HBAR_EVS


def band_forensics(d: float, eps_fn=eps_ir):
    """(fraction of |E| from XI_BAND_EV, median xi in eV) at gap d."""
    e = np.asarray(eps_fn(_XI), float)
    kap1 = np.sqrt(_K ** 2 + e * (_XI / C) ** 2)
    rtm = (e * _KAP - kap1) / (e * _KAP + kap1)
    rte = (_KAP - kap1) / (_KAP + kap1)
    x = np.exp(-2.0 * _KAP * d)
    f = (np.log1p(-rtm ** 2 * x) + np.log1p(-rte ** 2 * x)) * _K * _K * _XI
    inner = np.trapezoid(f, _LK, axis=1)
    cum = cumulative_trapezoid(inner, _LX, initial=0.0)
    cum = cum / cum[-1]
    frac = float(np.interp(XI_BAND_EV[1], _EV, cum)
                 - np.interp(XI_BAND_EV[0], _EV, cum))
    med = float(np.exp(np.interp(0.5, cum, _LX)) * HBAR_EVS)
    return frac, med


# =========================================================================
# gate battery
# =========================================================================
class Gates:
    def __init__(self):
        self.n = self.bad = 0
        self.rows = []

    def __call__(self, name, val, lo, hi):
        self.n += 1
        ok = lo <= val <= hi
        self.bad += (not ok)
        self.rows.append(dict(name=name, value=float(val), lo=lo, hi=hi,
                              pass_=bool(ok)))
        print(f"  [{'ok  ' if ok else 'FAIL'}] G{self.n:02d} {name}: "
              f"{val:.6g} in [{lo:g}, {hi:g}]")
        return ok

    def finish(self):
        print(f"\ngates: {self.n - self.bad}/{self.n} PASS")
        return 1 if self.bad else 0


def check() -> int:
    g = Gates()
    b = baseline()

    print("G0  frozen Ir anchors, reproduced through lifshitz_ref")
    g("|E_Ir(5nm)|/4.129250e-4", b[5.0] / E_IR_5NM, 1 - 1e-5, 1 + 1e-5)
    g("|E_Ir(0.7nm)|/2.777502e-2 (local)",
      b[0.7] / E_IR_FLOOR_LOCAL, 1 - 1e-5, 1 + 1e-5)
    g("|E_Ir(5nm)|/|E_PEC(5nm)|", b[5.0] / abs(pec(5e-9)), 0.0, 1.0)
    fr, md = band_forensics(0.7e-9)
    g("band weight 1-35 eV @0.7nm", fr, 0.82, 0.84)
    g("median xi @0.7nm [eV]", md, 7.50, 7.65)

    print("G1  free-electron ceiling algebra (f-sum normalisation)")
    wp_si = np.sqrt(N_VAL_IR * QE ** 2 / (EPS0 * M_E)) * HBAR_EVS
    g("hwp1(9 n_Ir)/sqrt(n e^2/eps0 m) - 1",
      abs(hwp_all_eV(N_VAL_IR) / wp_si - 1.0), 0.0, 1e-8)
    g("hbar wp,all(Ir) [eV]", hwp_all_eV(N_VAL_IR), 29.5, 29.8)
    g("hbar wp,all(1 e/Ir atom) [eV]", hwp_all_eV(N_ATOM), 9.85, 9.90)

    print("G2  ceiling dominates the measured Ir curve at every xi")
    xs = np.geomspace(1e12, 1e19, 400)
    ce = eps_ceiling(N_VAL_IR)(xs)
    g("min [eps_ceil,Ir - eps_Ir](i xi)", float(np.min(ce - eps_ir(xs))),
      0.0, np.inf)
    g("max (eps_Ir-1)/(eps_ceil,Ir-1)",
      float(np.max((eps_ir(xs) - 1) / (ce - 1))), 0.0, 1.0)
    # the BARE valence ceiling (no core surcharge) is NOT a ceiling above
    # ~35 eV -- documented, not hidden: it is why core_surcharge exists.
    bare = eps_free_gas(N_VAL_IR)(xs)
    ev = xs * HBAR_EVS
    inb = (ev >= XI_BAND_EV[0]) & (ev <= XI_BAND_EV[1])
    g("max (eps_Ir-1)/(bare valence ceiling-1) INSIDE 1-35 eV",
      float(np.max((eps_ir(xs[inb]) - 1) / (bare[inb] - 1))), 0.0, 1.0)
    g("same ratio OUTSIDE the band (documents why the surcharge is needed)",
      float(np.max((eps_ir(xs) - 1) / (bare - 1))), 1.0, 3.0)

    print("G3  |E_flat| is monotone increasing in eps (pointwise)")
    prev = 0.0
    for k in (0.25, 0.5, 1.0, 2.0, 4.0):
        v = abs(lifshitz_E_per_A(0.7e-9, eps_scaled_ir(k)))
        g(f"|E(eps=1+{k:g}(eps_Ir-1))| > previous", float(v > prev), 1, 1)
        prev = v
    prev = 0.0
    for r in (0.25, 0.5, 1.0, 2.0):
        v = abs(lifshitz_E_per_A(0.7e-9, eps_ceiling(r * N_VAL_IR)))
        g(f"|E(ceiling, n={r:g} n_Ir)| > previous", float(v > prev), 1, 1)
        prev = v

    print("G4  crystallography: volumes, densities, envelope")
    g("V_atom(Ir, frozen density) [A^3]", V_ATOM_IR_A3, 14.10, 14.20)
    g("V_atom(Ir, MP mp-101)/V_atom(frozen)", 14.310 / V_ATOM_IR_A3,
      1.0, 1.02)
    g("a_cubic(IrMnSb) [A]", a_cubic("IrMnSb"), 6.05, 6.20)
    g("a_cubic(Ir2MnAl) [A]", a_cubic("Ir2MnAl"), 5.95, 6.10)
    vmin = min(v / na for f, (v, na, _, _) in STRUCT.items()
               if v is not None for na in [na])
    g("min V/atom over sourced candidates [A^3]", vmin,
      V_ENV_PER_ATOM, 25.0)
    g("envelope V/atom below every sourced value",
      float(V_ENV_PER_ATOM < vmin), 1, 1)

    print("G5  valence-rule insensitivity")
    hi = {"A": 1.0, "B": 1.0, "C": 1.05}
    for rule in RULES:
        nir = valence("Ir", rule) * N_ATOM
        mx = max(n_val_of(f, rule) / nir for f in STRUCT)
        g(f"max n_val,cand/n_val,Ir under rule {rule}", mx, 0.0, hi[rule])
    # rule C (semicore-generous) lets ONE hypothetical envelope-volume
    # quaternary nominally exceed Ir; price it -- the ceiling difference is
    # what matters, not the ratio.
    nir_c = valence("Ir", "C") * N_ATOM
    worst = max(STRUCT, key=lambda f: n_val_of(f, "C"))
    dc = (np.log10(abs(lifshitz_E_per_A(0.7e-9,
                                        eps_ceiling(n_val_of(worst, "C"))))
                   / abs(lifshitz_E_per_A(0.7e-9, eps_ceiling(nir_c)))))
    g(f"rule-C ceiling({worst}) - ceiling(Ir) [orders @0.7nm]", float(dc),
      -1.0, 0.01)

    print("G6  Drude+Lorentz builder: exact f-sum, under the ceiling")
    nv = n_val_of("Ir2MnAl")
    pl = [(1.0, 0.2), (2.0, 0.2), (4.0, 0.2), (8.0, 0.2), (16.0, 0.2)]
    fn = eps_drude_lorentz(nv, 3.0, 0.3, pl)
    wd2, rem2, wa2 = fn.weights
    g("f-sum closure, algebraic: (wp_D^2 + remainder)/wp_all^2 - 1",
      abs((wd2 + rem2) / wa2 - 1.0), 0.0, 1e-14)
    xhi = np.array([1e19, 1e20])
    g("f-sum closure, numeric asymptote (eps-1)xi^2/wp_all^2",
      float(np.max(np.abs((fn(xhi) - 1.0) * xhi ** 2
                          / (hwp_all_eV(nv) / HBAR_EVS) ** 2 - 1.0))),
      0.0, 1e-4)
    g("max eps_DL/eps_ceiling over 1e12-1e19",
      float(np.max((fn(xs) - 1.0) / (eps_ceiling(nv)(xs) - 1.0))), 0.0, 1.0)
    g("gamma(Ir optical pair) -> rho [uOhm.cm]",
      rho_from_gamma(WP_EV, G_EV), 20.5, 20.8)
    g("gamma(wp=8.97 eV, rho=4.71 uOhm.cm) [eV]",
      gamma_from_rho(WP_EV, 4.71), 0.050, 0.052)
    g("IR_WP/(WP_EV/hbar) - 1", abs(IR_WP / (WP_EV / HBAR_EVS) - 1.0),
      0.0, 1e-5)
    g("IR_G/(G_EV/hbar) - 1", abs(IR_G / (G_EV / HBAR_EVS) - 1.0),
      0.0, 1e-5)

    print("G7  18-VEC semiconductor arm sits below the metallic arm")
    e_sc = abs(lifshitz_E_per_A(0.7e-9, eps_drude_lorentz(
        nv, 0.0, 0.0, [(2.0, 0.5), (4.0, 0.5)])))
    e_me = abs(lifshitz_E_per_A(0.7e-9, eps_drude_lorentz(
        nv, 5.0, 0.3, [(2.0, 0.5), (4.0, 0.5)])))
    g("|E(wp_D=0)|/|E(wp_D=5 eV)|", e_sc / e_me, 0.0, 1.0)

    print("G8  bound ordering: hybrid B2 <= full ceiling, per candidate")
    for f in ("IrMnSb", "Ir2MnAl", "IrVSi"):
        eb = abs(lifshitz_E_per_A(0.7e-9, hybrid_for(f)))
        ec = abs(lifshitz_E_per_A(0.7e-9, eps_ceiling(n_val_of(f))))
        g(f"|E_B2({f})|/|E_CEIL({f})|", eb / ec, 0.0, 1.0)

    print("G9  class envelope dominates every candidate ceiling")
    n_env = env_n_val()
    e_env = abs(lifshitz_E_per_A(0.7e-9, eps_ceiling(n_env)))
    worst = max(abs(lifshitz_E_per_A(0.7e-9, eps_ceiling(n_val_of(f))))
                for f in STRUCT)
    g("max candidate ceiling / class envelope", worst / e_env, 0.0, 1.0)
    g("n_val,envelope / n_val,Ir", n_env / N_VAL_IR, 0.0, 1.0)

    print("G10 iridium's own f-sum profile (anchors the placement scan)")
    prof = ir_fsum_profile()
    g("Ir valence hbar wp from the fit [eV]", prof["hwp_val_eV"], 24.0, 27.0)
    g("Ir valence weight [e-/atom] (vs 9 nominal)",
      prof["n_val_equiv"], 5.5, 8.0)
    g("Ir fraction of valence weight below 6 eV",
      prof["frac_below"][6.0], 0.25, 0.50)
    g("Ir fraction below 2 eV < fraction below 6 eV",
      float(prof["frac_below"][2.0] < prof["frac_below"][6.0]), 1, 1)
    g("Ir core oscillator weight / valence weight",
      prof["core_wp2"] / prof["valence_wp2"], 1.5, 2.5)
    return g.finish()


# =========================================================================
# derived candidate quantities
# =========================================================================
def hybrid_for(f: str, rule: str = "A", with_core: bool = False,
               cap=("Ir",)):
    """(B2) for candidate f.  `cap` = species held to their bulk-Ir
    per-atom response; everything else gets the undamped free gas."""
    comp = parse_formula(f)
    vol_m3 = v_fu(f) * 1e-30
    f_ir = sum(n for el, n in comp.items() if el in cap) / vol_m3 / N_ATOM
    tab = RULES[rule]
    n_non = sum(n * tab[el] for el, n in comp.items()
                if el not in cap) / vol_m3
    sc = []
    if with_core:
        sc = [(n * SEMICORE[el][0] / vol_m3, SEMICORE[el][1])
              for el, n in comp.items() if el not in cap]
    return eps_hybrid(f_ir, n_non, sc)


def env_n_val(rule: str = "A") -> float:
    """Class envelope: the highest valence electron density any Ir-Heusler
    in this family could have -- the largest valence-per-atom seen in the
    set, at the generous envelope volume per atom."""
    tab = RULES[rule]
    vpa = max(valence(f, rule) / STRUCT[f][1] for f in STRUCT)
    return vpa / (V_ENV_PER_ATOM * 1e-30)


# =========================================================================
# reports
# =========================================================================
HDR = (f"{'arm':<46} {'class':<11} {'n/n_Ir':>7} {'d5nm':>9} "
       f"{'d0.7nm':>9} {'d0.7/corr':>9}")


def _row(rows, tag, klass, res, extra=None):
    d = dict(arm=tag, klass=klass,
             d5=res["5.0"]["d_orders"], d07=res["0.7"]["d_orders"],
             d07_corr=res["0.7"]["d_orders_vs_corr"],
             E5=res["5.0"]["E"], E07=res["0.7"]["E"])
    if extra:
        d.update(extra)
    rows.append(d)
    print(f"{tag:<46} {klass:<11} {d.get('nrat', float('nan')):7.3f} "
          f"{d['d5']:+9.4f} {d['d07']:+9.4f} {d['d07_corr']:+9.4f}")
    return d


def run_bound(payload):
    print("\n=== Phase A1: valence electron density (the only input) ===")
    print(f"Ir metal: {V_ATOM_IR_A3:.4f} A^3/atom, {Z_VAL_IR:g} valence e- "
          f"=> n_val,Ir = {N_VAL_IR:.4e} e-/m^3, "
          f"hbar wp,all = {hwp_all_eV(N_VAL_IR):.3f} eV")
    print(f"{'formula':<10} {'structure':<34} {'V_fu':>7} {'a_cub':>6} "
          f"{'VEC':>4} {'n_val':>10} {'ratio':>6}  source")
    tab = {}
    for f in STRUCT:
        v, na, st, src = STRUCT[f]
        nv = n_val_of(f)
        tab[f] = dict(v_fu=v_fu(f), v_sourced=(v is not None),
                      atoms_per_fu=na, structure=st, source=src,
                      a_cubic=a_cubic(f), vec=valence(f),
                      n_val=nv, n_ratio=nv / N_VAL_IR,
                      hwp_all_eV=hwp_all_eV(nv),
                      vec_ruleB=valence(f, "B"), vec_ruleC=valence(f, "C"),
                      n_ratio_ruleB=n_val_of(f, "B")
                      / (valence("Ir", "B") * N_ATOM),
                      n_ratio_ruleC=n_val_of(f, "C")
                      / (valence("Ir", "C") * N_ATOM))
        print(f"{f:<10} {st:<34} {v_fu(f):7.3f} {a_cubic(f):6.3f} "
              f"{valence(f):4.0f} {nv:10.4e} {nv / N_VAL_IR:6.3f}  {src}")
    payload["candidates"] = tab
    payload["n_val_ir"] = N_VAL_IR
    payload["v_atom_ir_A3"] = V_ATOM_IR_A3

    print("\nvalence-rule sensitivity (max n_val,cand / n_val,Ir):")
    for rule in RULES:
        nir = valence("Ir", rule) * N_ATOM
        mx = max((n_val_of(f, rule) / nir, f) for f in STRUCT)
        print(f"  rule {rule}: {mx[0]:.3f}  (worst: {mx[1]}, Ir counted as "
              f"{valence('Ir', rule):g} e-/atom)")

    print("\n=== Phase A2: model-free ceiling (CEIL), priced ===")
    print("eps_max(i xi) - 1 = wp_all^2/xi^2, wp_all^2 = n_val e^2/(eps0 m_e)")
    print("\n" + HDR)
    rows = []
    _row(rows, "CAL  IRIDIUM's OWN ceiling (calibration)", "ceiling",
         price(eps_ceiling(N_VAL_IR)), {"nrat": 1.0, "formula": "Ir"})
    cal = rows[0]
    for f in sorted(STRUCT, key=lambda x: -n_val_of(x)):
        _row(rows, f"CEIL {f}", "ceiling",
             price(eps_ceiling(n_val_of(f))),
             {"nrat": n_val_of(f) / N_VAL_IR, "formula": f})
    n_env = env_n_val()
    _row(rows, "ENV  class envelope (7 e-/atom @ 13.0 A^3)", "envelope",
         price(eps_ceiling(n_env)), {"nrat": n_env / N_VAL_IR,
                                     "formula": "envelope"})
    best = max((r for r in rows if r["formula"] != "Ir"),
               key=lambda r: r["d07"])
    print(f"\n  Ir's own ceiling overstates real Ir by {cal['d5']:+.4f} "
          f"orders @5nm, {cal['d07']:+.4f} @0.7nm -- that is the price of")
    print("  granting an undamped free-electron gas to a real 5d metal.")
    print(f"  Best candidate ceiling: {best['arm']} {best['d07']:+.4f} "
          f"@0.7nm ({best['d5']:+.4f} @5nm)")
    print(f"  Calibrated (ceiling - Ir's own ceiling excess): "
          f"{best['d07'] - cal['d07']:+.4f} @0.7nm, "
          f"{best['d5'] - cal['d5']:+.4f} @5nm")
    payload["ceilings"] = dict(rows=rows, calibration=cal, best=best,
                               n_val_envelope=n_env)

    print("\n=== Phase A3: how dense would a candidate have to be? ===")

    def orders_at(r, gap):
        return float(np.log10(abs(lifshitz_E_per_A(
            gap * 1e-9, eps_ceiling(r * N_VAL_IR))) / baseline()[gap]))

    thr = {}
    for gap in GAPS_NM:
        for lab, target in (("naive", GATE_ORDERS),
                            ("calibrated", GATE_ORDERS
                             + (cal["d07"] if gap == 0.7 else cal["d5"]))):
            lo, hi = 0.1, 64.0
            if orders_at(hi, gap) < target:
                thr[f"{lab}@{gap}"] = None
                continue
            for _ in range(40):
                mid = 0.5 * (lo + hi)
                if orders_at(mid, gap) < target:
                    lo = mid
                else:
                    hi = mid
            thr[f"{lab}@{gap}"] = 0.5 * (lo + hi)
            print(f"  {lab:<11} threshold @{gap:g} nm: n_val must be "
                  f"x{thr[f'{lab}@{gap}']:.3f} iridium's")
    print("  'naive'      = the raw ceiling clears +0.05 orders;")
    print("  'calibrated' = the ceiling clears +0.05 AFTER subtracting the")
    print("                 same ceiling-vs-reality excess measured on Ir.")
    payload["thresholds"] = thr

    print("\n=== Phase A4: hybrid bound B2 (Ir sublattice capped) ===")
    print("eps_B2 = 1 + f_Ir (eps_Ir - 1) + wp_nonIr^2/xi^2 :  the Ir atoms")
    print("contribute at most their bulk-Ir share, every non-Ir valence")
    print("electron is granted the undamped free-gas ceiling.")
    print("\n" + HDR)
    brows = []
    for f in sorted(STRUCT, key=lambda x: -n_val_of(x)):
        comp = parse_formula(f)
        f_ir = comp.get("Ir", 0) / (v_fu(f) * 1e-30) / N_ATOM
        _row(brows, f"B2   {f}  (f_Ir = {f_ir:.3f})", "bound-B2",
             price(hybrid_for(f)), {"nrat": n_val_of(f) / N_VAL_IR,
                                    "formula": f, "f_ir": f_ir})
    bb = max(brows, key=lambda r: r["d07"])
    print(f"\n  Best B2 bound: {bb['arm']} {bb['d07']:+.4f} @0.7nm, "
          f"{bb['d5']:+.4f} @5nm  (gate +{GATE_ORDERS})")
    srcd = [r for r in brows if STRUCT[r["formula"]][0] is not None]
    bs = max(srcd, key=lambda r: r["d07"])
    print(f"  Best B2 among candidates with a DEPOSITED crystal structure: "
          f"{bs['formula']} {bs['d07']:+.4f} @0.7nm, {bs['d5']:+.4f} @5nm")

    print("\n  B2c = B2 + non-Ir SEMICORE shells, each as a Lorentz")
    print("  oscillator at its own binding energy; and the Rh-capped")
    print("  variant (Rh is Ir's 4d homologue -- giving its 9 valence")
    print("  electrons free-gas status is the loosest corner in the table).")
    print("\n" + HDR)
    crows = []
    for f in sorted(STRUCT, key=lambda x: -n_val_of(x))[:6]:
        _row(crows, f"B2c  {f} + semicore", "bound-B2c",
             price(hybrid_for(f, with_core=True)),
             {"nrat": n_val_of(f) / N_VAL_IR, "formula": f, "cap": "Ir"})
    for f in ("IrRhCrSi", "IrRhCrGe"):
        _row(crows, f"B2c' {f} + semicore, Rh capped like Ir", "bound-B2c",
             price(hybrid_for(f, with_core=True, cap=("Ir", "Rh"))),
             {"nrat": n_val_of(f) / N_VAL_IR, "formula": f, "cap": "Ir+Rh"})
    bc = max(crows, key=lambda r: r["d07"])
    print(f"  worst-case B2c: {bc['d07']:+.4f} @0.7nm ({bc['formula']}) -- "
          f"the semicore surcharge is worth {bc['d07'] - bb['d07']:+.4f} "
          "orders")
    payload["hybrid"] = dict(rows=brows, best=bb, best_sourced=bs,
                             core_rows=crows, best_core=bc,
                             semicore=SEMICORE)

    print("\n=== Phase A5: Ir-shaped spectrum at the candidate f-sum ===")
    print("eps = 1 + kappa (eps_Ir - 1), kappa = n_val,cand/n_val,Ir: the")
    print("candidate is granted iridium's ENTIRE spectral shape and only")
    print("pays for having fewer valence electrons per volume.")
    print("\n" + HDR)
    srows = []
    for f in sorted(STRUCT, key=lambda x: -n_val_of(x))[:6]:
        k = n_val_of(f) / N_VAL_IR
        _row(srows, f"SHP  {f} (kappa = {k:.3f})", "Ir-shaped",
             price(eps_scaled_ir(k)), {"nrat": k, "formula": f})
    payload["ir_shaped"] = srows
    return rows


WP_SCAN = (1.0, 2.0, 3.0, 5.0, 7.0, 9.0)
W_PLACE = (1.0, 2.0, 4.0, 8.0, 16.0)
RHO_SCAN = (50.0, 500.0)
E_CORE_CUT_EV = 40.0     # oscillators above this are core, not valence
W_HIGH_EV = 14.0         # Ir's own third oscillator (5d -> continuum)
EPS0_MAX_SEMICOND = 25.0  # generous cap on a half-Heusler's static eps


def ir_fsum_profile():
    """Iridium's OWN spectral profile, read off the audit-grade fit.

    Each Lorentz term c_j/(1+(xi/w_j)^2) carries oscillator weight
    wp_j^2 = c_j w_j^2; the Drude term carries wp_D^2.  Terms above
    E_CORE_CUT_EV are core (Ir's 73 eV oscillator = 5p/4f), the rest is the
    valence manifold.  Returns the cumulative fraction of the VALENCE weight
    that iridium places below a set of cutoffs -- the empirical answer to
    'how low can a real 5d metal put its valence oscillator strength?'."""
    from lifshitz_ref import IR_C, IR_W
    terms = [(0.0, WP_EV ** 2)]                       # Drude at w = 0
    for c, w in zip(IR_C, IR_W):
        terms.append((w * HBAR_EVS, c * (w * HBAR_EVS) ** 2))
    val = [(w, s) for w, s in terms if w <= E_CORE_CUT_EV]
    core = [(w, s) for w, s in terms if w > E_CORE_CUT_EV]
    tot = sum(s for _, s in val)
    frac = {E: sum(s for w, s in val if w < E) / tot
            for E in (1.0, 2.0, 4.0, 6.0, 10.0)}
    return dict(terms=terms, valence_wp2=tot, core_wp2=sum(s for _, s in core),
                hwp_val_eV=float(np.sqrt(tot)),
                n_val_equiv=tot / hwp_all_eV(N_ATOM) ** 2, frac_below=frac)


def run_bracket(payload):
    print("\n=== Phase B: class-typical Drude+Lorentz bracket ===")
    print("Total f-sum pinned to n_val (causal, passive, exact); Drude weight")
    print(f"scanned over {WP_SCAN} eV; interband remainder placed at "
          f"{W_PLACE} eV")
    print(f"(single-energy and evenly spread); gamma from rho in {RHO_SCAN} "
          "uOhm.cm plus the gamma -> 0 corner.")
    ref = "Ir2MnAl"
    nv = n_val_of(ref)
    print(f"carrier compound: {ref}, n_val = {nv:.4e} e-/m^3 "
          f"({nv / N_VAL_IR:.3f} x Ir), hbar wp,all = {hwp_all_eV(nv):.3f} eV")
    placements = [("all @ %g eV" % w, [(w, 1.0)]) for w in W_PLACE]
    placements.append(("spread 1-16 eV",
                       [(w, 1.0 / len(W_PLACE)) for w in W_PLACE]))
    rows = []
    print("\n" + HDR)
    for wd in WP_SCAN:
        for gl, gam in ([("g->0", 0.0)]
                        + [(f"rho={r:g}", gamma_from_rho(wd, r))
                           for r in RHO_SCAN]):
            for pl_lab, pl in placements:
                tag = f"DL   wp_D={wd:g} {gl:<9} {pl_lab}"
                _row(rows, tag, "bracket",
                     price(eps_drude_lorentz(nv, wd, gam, pl)),
                     {"nrat": nv / N_VAL_IR, "wp_D": wd, "gamma_eV": gam,
                      "placement": pl_lab, "formula": ref})
    mx = max(rows, key=lambda r: r["d07"])
    real = [r for r in rows if r["gamma_eV"] > 0
            and r["placement"] != "all @ 1 eV"]
    mxr = max(real, key=lambda r: r["d07"])
    print(f"\n  bracket MAX (incl. the gamma->0 / all-weight-at-1 eV "
          f"corners): {mx['d07']:+.4f} @0.7nm, {mx['d5']:+.4f} @5nm")
    print(f"    ({mx['arm']})")
    print(f"  bracket max with a REAL resistivity and interband weight not")
    print(f"  dumped at 1 eV: {mxr['d07']:+.4f} @0.7nm, {mxr['d5']:+.4f} @5nm")
    print(f"    ({mxr['arm']})")
    ir_like = [r for r in rows if r["wp_D"] == 9.0 and r["placement"]
               == "spread 1-16 eV" and r["gamma_eV"] > 0]
    if ir_like:
        k = ir_like[0]
        print(f"  Ir-like corner (wp_D = 9 eV, spread interband, "
              f"rho = {rho_from_gamma(9.0, k['gamma_eV']):.0f} uOhm.cm): "
              f"{k['d07']:+.4f} @0.7nm")
    payload["bracket"] = dict(rows=rows, max=mx, max_realistic=mxr,
                              carrier=ref, n_val=nv,
                              wp_scan=list(WP_SCAN), w_place=list(W_PLACE),
                              rho_scan=list(RHO_SCAN))

    # ---- the constraint that actually bites: how much weight can sit low --
    prof = ir_fsum_profile()
    f_ir6 = prof["frac_below"][6.0]
    print("\n--- Phase B2: constrained placement (the binding constraint) ---")
    print("Unconstrained scans above are dominated by 'dump the ENTIRE")
    print("valence f-sum at 1-2 eV', which no metal does.  Iridium's own")
    print(f"audit-grade fit places {f_ir6 * 100:.1f} % of its valence weight")
    print(f"below 6 eV and {prof['frac_below'][2.0] * 100:.1f} % below 2 eV "
          f"(valence hbar wp = {prof['hwp_val_eV']:.2f} eV = "
          f"{prof['n_val_equiv']:.2f} e-/atom).")
    print("Constrained arm: a fraction f_low of the candidate's valence")
    print(f"f-sum at w_low, the remainder at {W_HIGH_EV:g} eV (Ir's own 5d")
    print("oscillator).  f_low is quoted as a multiple of iridium's.")
    print("\n" + HDR)
    crows = []
    for mult in (1.0, 1.5, 2.0):
        fl = min(mult * f_ir6, 1.0)
        for wl in (1.0, 2.0, 4.0):
            pl = [(wl, fl), (W_HIGH_EV, 1.0 - fl)] if fl < 1 else [(wl, 1.0)]
            _row(crows, f"CB   f_low={fl:.3f} (x{mult:g} Ir) @ {wl:g} eV",
                 "constrained", price(eps_drude_lorentz(nv, 0.0, 0.0, pl)),
                 {"nrat": nv / N_VAL_IR, "f_low": fl, "w_low": wl,
                  "mult_of_ir": mult, "formula": ref})
    cmx = max(crows, key=lambda r: r["d07"])
    # f_low threshold that would fire the gate, at the most generous w_low
    lo, hi = 0.0, 1.0

    def dorders(fl):
        pl = [(1.0, fl), (W_HIGH_EV, 1.0 - fl)] if fl < 1 else [(1.0, 1.0)]
        return float(np.log10(abs(lifshitz_E_per_A(
            0.7e-9, eps_drude_lorentz(nv, 0.0, 0.0, pl))) / baseline()[0.7]))

    fstar = None
    if dorders(1.0) >= GATE_ORDERS:
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if dorders(mid) < GATE_ORDERS:
                lo = mid
            else:
                hi = mid
        fstar = 0.5 * (lo + hi)
        print(f"\n  gate fires only if f_low >= {fstar:.3f} with ALL of it at")
        print(f"  1 eV -- i.e. x{fstar / f_ir6:.2f} iridium's sub-6 eV "
              f"fraction and x{fstar / prof['frac_below'][2.0]:.2f} its "
              "sub-2 eV fraction.")
    print(f"  class-typical (f_low = Ir's own, {f_ir6:.3f}): "
          f"max {max(r['d07'] for r in crows if r['mult_of_ir'] == 1.0):+.4f}"
          " @0.7nm")
    payload["constrained"] = dict(rows=crows, max=cmx, ir_profile=prof,
                                  f_low_threshold=fstar, w_high_eV=W_HIGH_EV)

    print("\n--- 18-VEC semiconducting half-Heuslers (wp_D = 0) ---")
    print("\n" + HDR)
    srows = []
    for f, gapev in SEMICONDUCTORS.items():
        nvf = n_val_of(f)
        w0 = gapev if gapev else 1.0
        for lab, pl in (("all @ E_g (most generous)", [(w0, 1.0)]),
                        ("spread E_g,2,4,8 eV",
                         [(w0, .25), (2.0, .25), (4.0, .25), (8.0, .25)])):
            _row(srows, f"SC   {f} {lab}", "semicond",
                 price(eps_drude_lorentz(nvf, 0.0, 0.0, pl)),
                 {"nrat": nvf / N_VAL_IR, "formula": f,
                  "band_gap_eV": gapev, "placement": lab})
    print("\n  eps(0) reality check -- an 18-VEC half-Heusler has a MEASURED")
    print(f"  static dielectric constant of order 15-25; cap it at "
          f"{EPS0_MAX_SEMICOND:g}:")
    print("\n" + HDR)
    for f in SEMICONDUCTORS:
        nvf = n_val_of(f)
        wa = hwp_all_eV(nvf)
        w_min = wa / np.sqrt(EPS0_MAX_SEMICOND - 1.0)
        _row(srows, f"SCe  {f} all @ {w_min:.2f} eV [eps(0) = "
                    f"{EPS0_MAX_SEMICOND:g}]", "semicond-eps0",
             price(eps_drude_lorentz(nvf, 0.0, 0.0, [(w_min, 1.0)])),
             {"nrat": nvf / N_VAL_IR, "formula": f, "w_min_eV": w_min,
              "eps0_cap": EPS0_MAX_SEMICOND})
    bsc = max(srows, key=lambda r: r["d07"])
    bse = max((r for r in srows if r["klass"] == "semicond-eps0"),
              key=lambda r: r["d07"])
    print(f"\n  best 18-VEC row (unconstrained): {bsc['arm']} "
          f"{bsc['d07']:+.4f} @0.7nm")
    print(f"  best 18-VEC row with a physical eps(0): {bse['arm']} "
          f"{bse['d07']:+.4f} @0.7nm")
    print("  the 'all @ E_g' rows imply eps(0) of order 1e3 and are listed")
    print("  only as a corner -- they are not semiconductors.")
    payload["semiconductors"] = dict(rows=srows, best=bsc, best_eps0=bse,
                                     eps0_cap=EPS0_MAX_SEMICOND)
    return rows


def run_literature(payload):
    print("\n=== Phase C: measured / DFT optical pricing ===")
    if not LIT_JSON.exists():
        print(f"  {LIT_JSON} ABSENT -- phase C empty; verdict rests on A+B.")
        payload["literature"] = {"present": False}
        return
    lit = json.loads(LIT_JSON.read_text())
    cands = lit.get("candidates", [])
    keys = ("hw_p_eV", "gamma_eV", "rho_uOhm_cm", "eps_inf", "eps_static",
            "interband_peaks_eV", "a_angstrom")
    priced, nulls = [], []
    for c in cands:
        have = {k: c.get(k) for k in keys if c.get(k) is not None}
        (priced if have else nulls).append((c["formula"], have))
    print(f"  {LIT_JSON.name}: {len(cands)} candidates, "
          f"{len(priced)} with any optical/structural number, "
          f"{len(nulls)} all-null")
    for f, have in priced:
        print(f"    {f}: {have}")
    if not priced:
        print("  ZERO usable optical parameters -> phase C is EMPTY BY")
        print("  CONSTRUCTION.  No eps(w), sigma(w), n/k, wp or eps_inf has")
        print("  ever been published for any Ir-Heusler compound.  The")
        print("  verdict rests on the (A) bound and the (B) class bracket,")
        print("  which is exactly what a bound is for.")
    payload["literature"] = dict(
        present=True, n_candidates=len(cands), n_with_numbers=len(priced),
        n_all_null=len(nulls),
        with_numbers={f: h for f, h in priced},
        verdict=lit.get("verdict"),
        baseline_heuslers=[b["formula"]
                           for b in lit.get("baseline_heuslers", [])])


def run_corrections(payload):
    """The queue text's falsifier reads 'measured or predicted eps(0) >=
    Ir's 2.60 and wp >= 9.03 eV'.  Neither number is iridium's."""
    print("\n=== Corrections to the brief ===")
    xic = C / (2 * 5e-9)
    e_xic = float(eps_ir(np.array([xic]))[0])
    from scipy.optimize import brentq
    ev26 = brentq(lambda ev: float(eps_ir(np.array([ev / HBAR_EVS]))[0])
                  - 2.60, 1.0, 200.0)
    print(f"  1. 'wp >= 9.03 eV': iridium's fitted Drude plasma energy is "
          f"{WP_EV:.5f} eV")
    print(f"     (t1_ir_eps_ixi.WP_EV, = {IR_WP:.6g} rad/s in lifshitz_ref). "
          "9.03 eV is")
    print("     the Rakic 1998 GOLD unscreened plasma energy -- this repo's "
          "own")
    print("     scripts/t1_q97_au_damping.py RAKIC_WP_EV.  An Au number "
          "attached to Ir.")
    print("  2. 'eps(0) = 2.60': Ir is a Drude metal, so eps(i xi) DIVERGES "
          "as xi -> 0;")
    print("     a static dielectric constant does not exist for it.  The "
          "nearest real")
    print(f"     quantity is the closest-approach value at the 5 nm floor, "
          f"eps_Ir(i xi_c) = {e_xic:.4f}")
    print(f"     at xi_c = c/(2 s) = {xic:.4g} rad/s ({xic * HBAR_EVS:.2f} "
          f"eV); 2.60 is reached at {ev26:.2f} eV.")
    print("  3. Anchors: the brief quotes 4.129250e-4 J/m^2 at 5 nm and "
          "2.77750e-2 at")
    print("     0.7 nm (local) -- both CORRECT and correctly attributed "
          "(reproduced by G0).")
    print("  Pricing is therefore done against the frozen Lifshitz anchors, "
          "not 2.60/9.03.")
    payload["corrections"] = dict(
        ir_drude_hwp_eV=WP_EV, ir_drude_gamma_eV=G_EV,
        rakic_au_wp_eV=9.03, xi_c_rad_s=xic, xi_c_eV=xic * HBAR_EVS,
        eps_ir_at_xi_c=e_xic, eV_where_eps_ir_is_2p60=float(ev26),
        note="9.03 eV is Rakic 1998 Au, not Ir (8.97152 eV); eps(0) does "
             "not exist for a Drude metal, 2.60 is a 4.6 %-off restatement "
             "of eps_Ir(i xi_c) = 2.486 at the 5 nm closest-approach "
             "frequency; brief's E_flat anchors are correct.")


def verdict(payload):
    print("\n=== Q-101 falsifier grading (gate +%.2f orders) ===" % GATE_ORDERS)
    cal = payload["ceilings"]["calibration"]
    best_ceil = payload["ceilings"]["best"]
    best_b2 = payload["hybrid"]["best"]
    br = payload["bracket"]["max"]
    brr = payload["bracket"]["max_realistic"]
    print(f"  A2 raw ceiling, best candidate : {best_ceil['d07']:+.4f} @0.7nm"
          f"  {best_ceil['d5']:+.4f} @5nm   ({best_ceil['formula']})")
    print(f"     same ceiling applied to Ir  : {cal['d07']:+.4f} / "
          f"{cal['d5']:+.4f}   <- how much a ceiling overstates reality")
    print(f"     calibrated difference       : "
          f"{best_ceil['d07'] - cal['d07']:+.4f} / "
          f"{best_ceil['d5'] - cal['d5']:+.4f}")
    print(f"  A4 hybrid bound B2, best       : {best_b2['d07']:+.4f} / "
          f"{best_b2['d5']:+.4f}   ({best_b2['formula']})")
    print(f"  B  bracket max (all corners)   : {br['d07']:+.4f} / "
          f"{br['d5']:+.4f}")
    print(f"  B  bracket max (real rho)      : {brr['d07']:+.4f} / "
          f"{brr['d5']:+.4f}")
    b2s = payload["hybrid"]["best_sourced"]
    con = payload["constrained"]
    typ = max((r for r in con["rows"] if r["mult_of_ir"] <= 1.0),
              key=lambda r: r["d07"])
    gen = max((r for r in con["rows"] if r["mult_of_ir"] <= 1.5),
              key=lambda r: r["d07"])
    shp = max(payload["ir_shaped"], key=lambda r: r["d07"])
    sce = payload["semiconductors"]["best_eps0"]
    print(f"  A4 B2, DEPOSITED structures only: {b2s['d07']:+.4f} / "
          f"{b2s['d5']:+.4f}   ({b2s['formula']})")
    print(f"  A5 Ir-shaped at candidate f-sum: {shp['d07']:+.4f} / "
          f"{shp['d5']:+.4f}   (like-for-like spectral quality)")
    print(f"  B2 class-typical placement     : {typ['d07']:+.4f} / "
          f"{typ['d5']:+.4f}   (f_low = Ir's own)")
    print(f"  B2 x1.5-generous placement     : {gen['d07']:+.4f} / "
          f"{gen['d5']:+.4f}")
    print(f"  18-VEC with physical eps(0)    : {sce['d07']:+.4f} / "
          f"{sce['d5']:+.4f}")
    ceil_fires = bool(best_ceil["d07"] >= GATE_ORDERS)
    fires = bool(max(typ["d07"], shp["d07"], sce["d07"], b2s["d07"])
                 >= GATE_ORDERS)
    print(f"\n  bound family's intrinsic slack (measured on Ir): "
          f"{cal['d07']:+.4f} orders @0.7nm > gate {GATE_ORDERS}")
    print("  -> NO f-sum ceiling can resolve a 0.05-order question; the raw")
    print(f"     ceiling is {'above' if ceil_fires else 'below'} the gate "
          "and is therefore INCONCLUSIVE by itself.")
    print(f"  falsifier on physically-grounded arms: "
          f"{'FIRES -> OPEN' if fires else 'does NOT fire -> CLOSED'}")
    print(f"  size check: the class's ABSOLUTE ceiling, "
          f"{best_ceil['d07']:+.4f} orders, is "
          f"{best_ceil['d07'] / 12.6356 * 100:.2f} % of one order against "
          "the 12.6356-order floor gap.")
    payload["verdict"] = dict(
        gate_orders=GATE_ORDERS, falsifier_fires=fires,
        raw_ceiling_above_gate=ceil_fires,
        best_ceiling=best_ceil, ir_ceiling_calibration=cal,
        best_hybrid_B2=best_b2, best_hybrid_B2_sourced=b2s,
        best_ir_shaped=shp, class_typical=typ, class_generous=gen,
        semicond_eps0=sce, bracket_max=br, bracket_max_realistic=brr,
        headroom_vs_12p6356=best_ceil["d07"] / 12.6356)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if a.check and not a.all:
        return check()
    payload = {"spec": "TASK_QUEUE Q-101 -- Ir-based Heusler / half-Heusler "
                       "alloys vs bulk Ir eps(i xi)",
               "work_date": "2026-09-01",
               "anchors": {"E_ir_5nm": E_IR_5NM,
                           "E_ir_floor_local": E_IR_FLOOR_LOCAL,
                           "E_ir_floor_corr": E_IR_FLOOR_CORR,
                           "xi_median_eV": XI_MEDIAN_EV,
                           "xi_band_eV": list(XI_BAND_EV),
                           "band_frac": BAND_FRAC}}
    print("=== Q-101 gate battery ===")
    rc = check()
    payload["check_pass"] = (rc == 0)
    if rc:
        print("gates FAILED -- refusing to report numbers")
        return 1
    run_bound(payload)
    run_bracket(payload)
    run_literature(payload)
    run_corrections(payload)
    verdict(payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
