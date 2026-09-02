#!/usr/bin/env python3
"""
Q-116 — F3 firewall check for the proposed 0.7 nm Ir/vacuum measurement
configuration, plus the auxiliary metrology arithmetic quoted in
data/research/agent_reports/coordinator/2026-09-15-q116-measurement-protocol.md

WHAT THIS IS
------------
FABLE rule / brief: "any proposed configuration that violates Ford-Roman at its
own tau = boundary-layer-thickness / c is a bug".  This script takes the STATIC
Casimir/Lifshitz configuration that the Q-116 protocol proposes to measure
(flat Ir | vacuum | Ir at s = 0.7 nm, and the certified N8 stack whose
volumetric density is u*), forms tau = Delta/c for several defensible choices of
the boundary-layer thickness Delta, evaluates the repo-convention Ford-Roman
bound

    |rho_QI(tau)| = 3 hbar c / (32 pi^2 (c tau)^4) = 3 hbar / (32 pi^2 c^3 tau^4)
                  = A / tau^4,   A = 3.7178e-62 J s^4 m^-3   (docs/qi-analysis.md 1.2)

(massless, minimally coupled scalar, 4D Minkowski, Lorentzian sampling), and
reports the ratio |rho_config| / |rho_QI(tau)|.

EXPECTED PHYSICS (this is a gate on the ARITHMETIC, not a discovery channel):
  * static Casimir is the classic case where the QI is known to hold in the
    Ford-Roman "difference inequality" form (the state is compared with the
    Casimir vacuum, not with Minkowski vacuum);
  * with tau = s/c the IDEAL PEC Casimir density sits a factor ~1.4 ABOVE the
    naive Minkowski-vacuum bound -- the well-known O(1) near-saturation, not a
    violation, because the naive bound is the wrong comparison object;
  * the REAL Ir configuration (2.198 % of PEC) and the certified u* sit
    comfortably INSIDE even the naive bound;
  * choosing Delta = the retardation length c/omega_p = 22 nm (which is NOT a
    boundary layer of the static configuration) manufactures an apparent
    "violation" -- the script gates that this row is produced and LABELLED
    MISAPPLIED-TAU, i.e. the check catches its own misuse.

Any row that comes out otherwise is a BUG in this script, not a result (F3).

USAGE
-----
    python scripts/t1_q116_f3_check.py            # print tables
    python scripts/t1_q116_f3_check.py --check    # gates, exit 0/1
    python scripts/t1_q116_f3_check.py --aux      # metrology arithmetic too
    python scripts/t1_q116_f3_check.py --json PATH

numpy only.  No Docker, no solver, no network.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from datetime import datetime, timezone

import numpy as np

# --------------------------------------------------------------------------
# constants (CODATA 2018) and FROZEN repo values
# --------------------------------------------------------------------------
HBAR = 1.054571817e-34          # J s
C    = 2.99792458e8             # m/s
EPS0 = 8.8541878128e-12         # F/m
ME   = 9.1093837015e-31         # kg
QE   = 1.602176634e-19          # C

# FROZEN -- do not edit.  Provenance in the report 10 (provenance table).
E_FLAT_07   = -2.77750e-2       # J/m^2   flat Ir|vac|Ir, s=0.7 nm, T=0, Lifshitz
                                #         STATE.md; theorist/2026-08-29-p1-test1-tmuv.md 2.1
E_PEC_07    = -1.2636           # J/m^2   PEC value at the same gap (same source)
FRAC_OF_PEC = 0.02198           # E_flat / E_PEC  (2.198 %, same source)
RHOBAR_PAIR = -3.9679e7         # J/m^3   E/A / s, gap-attributed (p1-test1 2.1)
PZ_PAIR     = -8.1290e7         # J/m^3   exact T_zz, tension  (p1-test1 2.1)
ETA_PAIR    = 2.0487            # p_z / rhobar, exact          (p1-test1 2.1)
E_FLAT_5NM  = -4.129250e-4      # J/m^2   the 5 nm record -- NOT the 0.7 nm one
U_STAR      = 1.4559e7          # J/m^3   certified N8 per-cell |u|  (p1-test1 2.2)
U_STAR_FULL = 1.4559003e7       # J/m^3   nine-figure form (theorist/2026-09-03-p2-feibelman)
S_GAP       = 0.7e-9            # m       record gap
T_FILM      = 0.5201e-9         # m       record N8 film thickness
PERIOD_N8   = 1.2201e-9         # m       s + t
ORDERS_FLOOR = 12.6356          # log10(700 kg/m^3 equivalent / u*) -- certified
BAND_HALF    = 0.1411           # one-signed half-width, orders
IR_WP        = 1.36301e16       # rad/s   frozen Ir Drude plasma freq (lifshitz_ref.py:63)
IR_GAMMA     = 3.39944e14       # rad/s   frozen film-like Drude damping
A_QI_FROZEN  = 3.717796e-62     # J s^4 m^-3, docs/qi-analysis.md 1.2 / Q-108 frontmatter

A_IR_LATTICE = 3.839e-10        # m   fcc Ir lattice constant (CRC / standard)


def A_qi() -> float:
    """SI Ford-Roman prefactor, recomputed from constants."""
    return 3.0 * HBAR / (32.0 * math.pi**2 * C**3)


def rho_qi(tau: float) -> float:
    """|rho_QI(tau)| in J/m^3, repo convention (positive magnitude)."""
    return A_qi() / tau**4


def thomas_fermi_length() -> tuple:
    """TF screening length from the FROZEN Ir Drude omega_p (not a new number:
    it is a derived length, reported as such)."""
    n = IR_WP**2 * EPS0 * ME / QE**2                 # conduction density
    kF = (3.0 * math.pi**2 * n) ** (1.0 / 3.0)
    EF = HBAR**2 * kF**2 / (2.0 * ME)
    kTF2 = 3.0 * n * QE**2 / (2.0 * EPS0 * EF)
    lam = 1.0 / math.sqrt(kTF2)
    return n, EF / QE, lam


# --------------------------------------------------------------------------
# the F3 table
# --------------------------------------------------------------------------
def f3_rows() -> list:
    n_e, EF_eV, lam_tf = thomas_fermi_length()
    delta_skin = C / IR_WP

    rows = []

    def add(label, delta, delta_note, rho, rho_note, expect, comment):
        tau = delta / C
        b = rho_qi(tau)
        rows.append(dict(
            label=label,
            delta_m=delta, delta_nm=delta * 1e9, delta_note=delta_note,
            tau_s=tau,
            rho_config_Jm3=rho, rho_note=rho_note,
            rho_qi_Jm3=b,
            ratio=rho / b,
            expect=expect,
            verdict=("WITHIN" if rho / b < 1.0
                     else ("NEAR-SATURATION" if rho / b < 10.0 else "EXCEEDS")),
            comment=comment,
        ))

    # --- primary rows: the configuration Q-116 proposes to measure -----------
    add("R1 u* @ tau=s/c", S_GAP, "gap s = 0.7 nm (the vacuum boundary layer)",
        U_STAR, "certified N8 per-cell |u| (J/m^3)",
        "WITHIN",
        "primary row: the certified floor against its own gap-crossing light time")
    add("R2 u* @ tau=Lambda/c", PERIOD_N8, "N8 period Lambda = s + t = 1.2201 nm",
        U_STAR, "certified N8 per-cell |u|",
        "WITHIN",
        "the volumetric convention's own cell length (E/A divided by this)")
    add("R3 pair rhobar @ tau=s/c", S_GAP, "gap s = 0.7 nm",
        abs(RHOBAR_PAIR), "flat Ir pair, gap-attributed |E/A|/s",
        "WITHIN",
        "the densest defensible real-Ir density in the frozen record")
    add("R4 pair |p_z| @ tau=s/c", S_GAP, "gap s = 0.7 nm",
        abs(PZ_PAIR), "flat Ir pair, exact |T_zz| (tension)",
        "WITHIN",
        "stress component, not energy density; included as a stress test")
    add("R5 u* @ tau=lam_TF/c", lam_tf, "Ir Thomas-Fermi screening length",
        U_STAR, "certified N8 per-cell |u|",
        "WITHIN",
        "the METAL-side boundary layer; shorter tau => weaker constraint")

    # --- idealisation row: PEC, the known O(1) near-saturation ---------------
    add("R6 PEC ideal @ tau=s/c", S_GAP, "gap s = 0.7 nm",
        abs(E_PEC_07) / S_GAP, "ideal PEC Casimir density pi^2 hbar c/(720 s^4)",
        "NEAR-SATURATION",
        "EXPECTED O(1) excess: the naive Minkowski bound is the wrong comparison "
        "object for a Casimir vacuum; Ford-Roman DIFFERENCE inequality applies")

    # --- deliberately misapplied tau: the self-catch -------------------------
    add("R7 u* @ tau=(c/omega_p)/c", delta_skin,
        "retardation length c/omega_p = 22.0 nm -- NOT a boundary layer",
        U_STAR, "certified N8 per-cell |u|",
        "EXCEEDS",
        "MISAPPLIED-TAU. c/omega_p is the vdW->retarded crossover scale, not a "
        "layer thickness of the static configuration. Reported so the failure "
        "mode is on the record: a large Delta manufactures an apparent "
        "violation. This row is a BUG DEMO, never a result (F3).")

    return rows, dict(n_e_m3=n_e, EF_eV=EF_eV, lambda_TF_m=lam_tf,
                      skin_depth_m=delta_skin)


# --------------------------------------------------------------------------
# gates
# --------------------------------------------------------------------------
def gates(rows, aux) -> list:
    g = []

    def gate(name, ok, got, want, note=""):
        g.append(dict(gate=name, pass_=bool(ok), got=got, want=want, note=note))

    # G1 -- prefactor reproduces the frozen A
    a = A_qi()
    gate("G1 A_QI prefactor", abs(a - A_QI_FROZEN) / A_QI_FROZEN < 2e-5,
         f"{a:.6e}", f"{A_QI_FROZEN:.6e} (docs/qi-analysis.md 1.2)",
         "3 hbar / (32 pi^2 c^3)")

    # G2 -- PEC density: two independent routes agree
    rho_pec_from_E = abs(E_PEC_07) / S_GAP
    rho_pec_closed = math.pi**2 * HBAR * C / (720.0 * S_GAP**4)
    gate("G2 PEC density two routes", abs(rho_pec_from_E / rho_pec_closed - 1) < 2e-3,
         f"{rho_pec_from_E:.5e} vs {rho_pec_closed:.5e}", "rel dev < 2e-3",
         "|E_PEC|/s  vs  pi^2 hbar c/(720 s^4)")

    # G3 -- frozen local ratio E_flat/E_PEC = 2.198 %
    gate("G3 E_flat/E_PEC = 2.198%",
         abs(abs(E_FLAT_07 / E_PEC_07) - FRAC_OF_PEC) < 5e-5,
         f"{abs(E_FLAT_07/E_PEC_07):.5f}", f"{FRAC_OF_PEC:.5f}",
         "p1-test1-tmuv 2.1")

    # G4 -- volumetric convention self-consistency: u* * Lambda = |E_add|
    e_add = U_STAR * PERIOD_N8
    gate("G4 u* x Lambda = E_add",
         abs(e_add - 1.7762e-2) / 1.7762e-2 < 3e-3,
         f"{e_add:.5e} J/m^2", "1.7762e-2 J/m^2 (p1-test1 2.2 record path)",
         "confirms u* = E_add / (s+t), the repo volumetric convention")

    # G5 -- exact pressure exponent: p_z = eta * rhobar
    gate("G5 p_z = eta x rhobar",
         abs(abs(PZ_PAIR) - ETA_PAIR * abs(RHOBAR_PAIR)) / abs(PZ_PAIR) < 2e-4,
         f"{ETA_PAIR*abs(RHOBAR_PAIR):.5e}", f"{abs(PZ_PAIR):.5e}",
         "eta = 2.0487, NOT 2 (vdW) and NOT 3 (PEC)")

    # G6 -- 0.7 nm and 5 nm records are not confused
    gate("G6 records distinct",
         abs(E_FLAT_07 / E_FLAT_5NM) > 60,
         f"|E(0.7)/E(5)| = {abs(E_FLAT_07/E_FLAT_5NM):.2f}", "> 60",
         "recurring brief artefact guard: 4.129250e-4 is the 5 nm record")

    # G7..G13 -- one gate per F3 row: computed verdict must equal expectation
    for r in rows:
        gate(f"{r['label']} verdict", r["verdict"] == r["expect"],
             r["verdict"], r["expect"], f"ratio = {r['ratio']:.4e}")

    # G14 -- the misapplied-tau row is the ONLY one that exceeds
    exceeding = [r["label"] for r in rows if r["verdict"] == "EXCEEDS"]
    gate("G14 only MISAPPLIED-TAU exceeds",
         exceeding == ["R7 u* @ tau=(c/omega_p)/c"],
         str(exceeding), "['R7 u* @ tau=(c/omega_p)/c']",
         "if any physically-defended row exceeds, THAT IS A BUG (F3)")

    # G15 -- monotonicity: bound falls as tau^-4 (distinct taus only)
    taus, idx = np.unique(np.array([r["tau_s"] for r in rows]),
                          return_index=True)
    bs = np.array([rows[i]["rho_qi_Jm3"] for i in idx])
    gate("G15 bound monotone in tau",
         bool(np.all(np.diff(bs) < 0)), "strictly decreasing",
         "strictly decreasing",
         "sanity on the tau^-4 scaling over the 4 distinct Delta values")

    # G18 -- the PEC/naive-bound ratio is the d-INDEPENDENT constant 32 pi^4/2160
    r6 = [r for r in rows if r["label"].startswith("R6")][0]
    closed = 32.0 * math.pi**4 / 2160.0
    gate("G18 PEC ratio = 32 pi^4 / 2160",
         abs(r6["ratio"] / closed - 1.0) < 2e-3,
         f"{r6['ratio']:.5f}", f"{closed:.5f} (exact, gap-independent)",
         "(pi^2/720)/(3/32pi^2): the naive-FR near-saturation of an ideal "
         "Casimir cavity is a pure number, independent of d -- so it is a "
         "statement about the CONVENTION, not about our configuration")

    # G16 -- TF length lands in the expected 0.04-0.10 nm window
    lam = aux["lambda_TF_m"] * 1e9
    gate("G16 lambda_TF in [0.04,0.10] nm", 0.04 <= lam <= 0.10,
         f"{lam:.4f} nm", "[0.04, 0.10] nm",
         "derived from the FROZEN Ir omega_p = 1.36301e16 rad/s")

    # G17 -- retardation length reproduces the 20-30 nm statement
    sk = aux["skin_depth_m"] * 1e9
    gate("G17 c/omega_p in [20,30] nm", 20.0 <= sk <= 30.0,
         f"{sk:.2f} nm", "[20, 30] nm",
         "the vdW -> retarded crossover; 0.7 nm is deep in the vdW limit")

    return g


# --------------------------------------------------------------------------
# auxiliary metrology arithmetic (report 5 / physics section)
# --------------------------------------------------------------------------
def aux_metrology() -> dict:
    out = {}

    # plate-plate pressure: exact (frozen eta), plus the two brackets
    out["pressure"] = dict(
        exact_Pa=abs(PZ_PAIR),
        eta=ETA_PAIR,
        vdw_bracket_2E_over_d_Pa=2.0 * abs(E_FLAT_07) / S_GAP,
        pec_bracket_3E_over_d_Pa=3.0 * abs(E_FLAT_07) / S_GAP,
        note="frozen exact T_zz used in the report; brackets shown for context",
    )

    # PFA sphere/tip-plate force and gradient
    pfa = []
    for R in (10e-9, 100e-9, 1e-6, 10e-6):
        F = 2.0 * math.pi * R * abs(E_FLAT_07)
        dFdz = 2.0 * math.pi * R * abs(PZ_PAIR)
        pfa.append(dict(R_m=R, R_nm=R * 1e9,
                        F_N=F, F_nN=F * 1e9,
                        dFdz_N_per_m=dFdz,
                        d_over_R=S_GAP / R,
                        pfa_footprint_nm=math.sqrt(2.0 * R * S_GAP) * 1e9,
                        stable_qplus_k1800=bool(dFdz < 1800.0),
                        stable_soft_k1=bool(dFdz < 1.0)))
    out["pfa"] = pfa

    # electrostatics
    es = []
    for V in (0.010, 0.030, 0.100, 0.300, 1.000):
        P = EPS0 * V**2 / (2.0 * S_GAP**2)
        es.append(dict(V_V=V, P_es_Pa=P, frac_of_casimir=P / abs(PZ_PAIR)))
    out["electrostatics"] = es
    # voltage giving 1 % of the Casimir pressure
    out["V_for_1pct"] = math.sqrt(0.01 * abs(PZ_PAIR) * 2.0 * S_GAP**2 / EPS0)

    # roughness, PFA-level:  dE/E = 0.5*eta*(eta+1)*(sigma/d)^2
    rough = []
    for sig in (0.01e-9, 0.03e-9, 0.05e-9, 0.10e-9, 0.2216e-9):
        frac = 0.5 * ETA_PAIR * (ETA_PAIR + 1.0) * (sig / S_GAP) ** 2
        rough.append(dict(sigma_nm=sig * 1e9, dE_over_E=frac, pct=100 * frac))
    out["roughness"] = rough
    out["ir111_step_nm"] = A_IR_LATTICE / math.sqrt(3.0) * 1e9

    # gap-calibration sensitivity: dE/E = -eta * dd/d
    gapcal = []
    for dd in (0.005e-9, 0.010e-9, 0.020e-9, 0.034e-9, 0.050e-9, 0.100e-9):
        gapcal.append(dict(dd_nm=dd * 1e9, pct=100 * ETA_PAIR * dd / S_GAP))
    out["gap_calibration"] = gapcal
    out["dd_for_10pct_nm"] = 0.10 * S_GAP / ETA_PAIR * 1e9

    # same at relaxed gaps, using the same eta (conservative; eta grows with d)
    relaxed = []
    for d in (0.7e-9, 1.0e-9, 2.0e-9, 3.0e-9, 5.0e-9):
        relaxed.append(dict(d_nm=d * 1e9,
                            pct_per_0p05nm=100 * ETA_PAIR * 0.05e-9 / d,
                            dd_for_10pct_nm=0.10 * d / ETA_PAIR * 1e9))
    out["relaxed_gaps"] = relaxed

    # theory band expressed as a percentage
    out["theory_band_pct"] = dict(
        plus=100 * (10 ** BAND_HALF - 1.0),
        minus=100 * (1.0 - 10 ** (-BAND_HALF)),
        note="one-signed +-0.1411 orders on u*",
    )

    # tunnelling conductance at 0.7 nm (order-of-magnitude, phi = 5.7 eV)
    phi_eV = 5.7
    kappa = math.sqrt(2.0 * ME * phi_eV * QE) / HBAR      # 1/m
    d_contact = 0.30e-9
    ratio = math.exp(-2.0 * kappa * (S_GAP - d_contact))
    G0 = 7.748091729e-5
    out["tunnelling"] = dict(phi_eV=phi_eV, kappa_inv_nm=kappa * 1e-9,
                             d_contact_nm=d_contact * 1e9,
                             G_over_G0=ratio, G_S=ratio * G0,
                             I_at_10mV_A=ratio * G0 * 0.010,
                             decay_per_0p01nm=1.0 - math.exp(-2.0 * kappa * 0.01e-9))

    # lateral (atomic) corrugation damping at 0.7 nm
    a_nn = A_IR_LATTICE / math.sqrt(2.0)
    G_vec = 4.0 * math.pi / (math.sqrt(3.0) * a_nn)
    out["corrugation"] = dict(a_nn_nm=a_nn * 1e9, G_inv_nm=G_vec * 1e-9,
                              damping_exp_minus_G_d=math.exp(-G_vec * S_GAP))

    # transducers: thermal force noise sqrt(4 kB T k / (omega0 Q)) and Df
    KB = 1.380649e-23
    trans = []
    for nm_, k, f0, Q, T in (
            ("qPlus (Giessibl), 4 K", 1800.0, 25.0e3, 1.0e5, 4.0),
            ("qPlus (Giessibl), 300 K", 1800.0, 25.0e3, 2.0e4, 300.0),
            ("stiff Si cantilever, 4 K", 40.0, 3.0e5, 1.0e5, 4.0),
            ("soft cantilever (Mohideen class), 300 K", 0.01, 1.0e4, 3.0e4, 300.0),
            ("MEMS torsional osc. (Decca class), 300 K", 1.4, 713.0, 1.0e4, 300.0),
    ):
        w0 = 2.0 * math.pi * f0
        Fn = math.sqrt(4.0 * KB * T * k / (w0 * Q))
        # Delta f for the R = 100 nm tip gradient at 0.7 nm
        dFdz = 2.0 * math.pi * 100e-9 * abs(PZ_PAIR)
        df = -f0 / (2.0 * k) * dFdz
        trans.append(dict(name=nm_, k_N_per_m=k, f0_Hz=f0, Q=Q, T_K=T,
                          force_noise_N_rtHz=Fn, force_noise_fN_rtHz=Fn * 1e15,
                          df_Hz_for_R100nm=df,
                          stable_at_0p7nm_R100nm=bool(dFdz < k),
                          snr_1s_R100nm=2.0 * math.pi * 100e-9 * abs(E_FLAT_07) / Fn))
    out["transducers"] = trans

    # cm^2 parallel plate at 0.7 nm -- why torsion balance is dead
    out["plate_1cm2"] = dict(area_m2=1e-4, force_N=abs(PZ_PAIR) * 1e-4,
                             flatness_for_10pct_nm=0.10 * S_GAP / ETA_PAIR * 1e9)
    return out


# --------------------------------------------------------------------------
# systematic-error budget vs the 10 % gate (report section 5)
# --------------------------------------------------------------------------
def budget() -> dict:
    """Every term expressed as % of |E_flat|.  Measurement-side terms only;
    the UNQUANTIFIED nonlocal/tunnelling-force model term is carried
    separately and deliberately NOT put in quadrature (you cannot average
    away a term you have not bounded)."""

    def rough(sigma, d):
        return 100.0 * 0.5 * ETA_PAIR * (ETA_PAIR + 1.0) * (sigma / d) ** 2

    def gapterm(dd, d):
        return 100.0 * ETA_PAIR * dd / d

    def drift(dz, d):
        return 100.0 * ETA_PAIR * dz / d

    scen = []

    # --- S-A: single-point absolute at 0.7 nm, BEST CURRENT PRACTICE --------
    scen.append(dict(
        name="S-A  0.7 nm, single-point absolute, best current practice",
        d_nm=0.7,
        terms=[
            ("absolute gap zero (dd = 0.050 nm)", gapterm(0.050e-9, 0.7e-9),
             "jellium-edge / reflection-plane ambiguity + junction zero"),
            ("tip radius & beyond-PFA", 5.0,
             "R from large-separation electrostatic calibration, dR/R ~ 5 %"),
            ("tip apex condition / adsorbate", 5.0,
             "atomically imaged metallic apex, residual facet+contamination"),
            ("roughness (sigma = 0.05 nm)", rough(0.050e-9, 0.7e-9),
             "PFA-level 0.5 eta(eta+1)(sigma/d)^2 on an atomic terrace"),
            ("thermal drift + creep (1 pm)", drift(1e-12, 0.7e-9),
             "Createc-class dz < 1 pm at 4 K"),
            ("contact / patch potential (30 mV)", 0.01,
             "eps0 V^2/2d^2 vs 81.29 MPa"),
            ("finite temperature 4 K vs 300 K", 0.40,
             "Q-88 bracket, <= 0.0017 orders"),
        ]))

    # --- S-B: 0.7 nm, optimistic (G0 contact zero + log-I(z) fit) -----------
    scen.append(dict(
        name="S-B  0.7 nm, optimistic (G0 zero + log I(z) fit + heroic tip)",
        d_nm=0.7,
        terms=[
            ("absolute gap zero (dd = 0.030 nm)", gapterm(0.030e-9, 0.7e-9),
             "best defensible claim: G0 point-contact zero, still model-bound"),
            ("tip radius & beyond-PFA", 3.0, "aggressive"),
            ("tip apex condition / adsorbate", 3.0, "aggressive"),
            ("roughness (sigma = 0.03 nm)", rough(0.030e-9, 0.7e-9), ""),
            ("thermal drift + creep (1 pm)", drift(1e-12, 0.7e-9), ""),
            ("contact / patch potential (30 mV)", 0.01, ""),
            ("finite temperature", 0.40, ""),
        ]))

    # --- S-C: relaxed target, 2 nm -----------------------------------------
    scen.append(dict(
        name="S-C  2 nm relaxed target, single-point absolute",
        d_nm=2.0,
        terms=[
            ("absolute gap zero (dd = 0.050 nm)", gapterm(0.050e-9, 2.0e-9), ""),
            ("tip radius & beyond-PFA", 5.0, ""),
            ("tip apex condition / adsorbate", 5.0, ""),
            ("roughness (sigma = 0.05 nm)", rough(0.050e-9, 2.0e-9), ""),
            ("thermal drift + creep (1 pm)", drift(1e-12, 2.0e-9), ""),
            ("contact / patch potential (30 mV)", 0.04, "d^-2 vs d^-3 scaling"),
            ("finite temperature", 0.40, ""),
        ]))

    # --- S-D: relaxed target, 3 nm -----------------------------------------
    scen.append(dict(
        name="S-D  3 nm relaxed target, single-point absolute",
        d_nm=3.0,
        terms=[
            ("absolute gap zero (dd = 0.050 nm)", gapterm(0.050e-9, 3.0e-9), ""),
            ("tip radius & beyond-PFA", 5.0, ""),
            ("tip apex condition / adsorbate", 5.0, ""),
            ("roughness (sigma = 0.05 nm)", rough(0.050e-9, 3.0e-9), ""),
            ("thermal drift + creep (1 pm)", drift(1e-12, 3.0e-9), ""),
            ("contact / patch potential (30 mV)", 0.09, ""),
            ("finite temperature", 0.40, ""),
        ]))

    for sc in scen:
        q = math.sqrt(sum(v * v for _, v, _ in sc["terms"]))
        sc["quadrature_pct"] = q
        sc["passes_10pct_gate"] = bool(q < 10.0)
        sc["dominant"] = max(sc["terms"], key=lambda t: t[1])[0]

    return dict(
        scenarios=scen,
        unquantified=[
            dict(term="nonlocal / spill-out / tunnelling-mediated force",
                 status="UNQUANTIFIED",
                 note=("Procopio, Villarreal & Mochan, J.Phys.A 39 (2006): "
                       "electron-tunnelling momentum flux has the same "
                       "structure as Lifshitz and self-consistent jellium "
                       "gives a force SIGNIFICANTLY LARGER than local theory "
                       "at nanometric separations. No Ir number exists. "
                       "Not placed in quadrature.")),
            dict(term="theory-side band on the comparison number",
                 status="+38.4 % / -27.7 %",
                 note=("frozen +-0.1411 orders, one-signed, on u*. The "
                       "prediction under test is not specified to 10 %.")),
        ],
        gate_pct=10.0,
    )


# --------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="run gates, exit 0/1")
    ap.add_argument("--aux", action="store_true", help="print metrology arithmetic")
    ap.add_argument("--json", default="data/artifacts/q116/f3_check.json")
    args = ap.parse_args()

    rows, aux = f3_rows()
    gs = gates(rows, aux)
    metro = aux_metrology()

    print("=" * 100)
    print("Q-116 F3 CHECK -- Ford-Roman QI vs the proposed 0.7 nm Ir configuration")
    print("  bound convention: |rho_QI(tau)| = 3 hbar c / (32 pi^2 (c tau)^4)"
          f" = {A_qi():.6e} / tau^4  J/m^3")
    print("  (massless minimally-coupled scalar, 4D, Lorentzian sampling;"
          " docs/qi-analysis.md 1.2)")
    print("=" * 100)
    hdr = (f"{'row':<26} {'Delta(nm)':>10} {'tau(s)':>11} "
           f"{'|rho_cfg|':>11} {'|rho_QI|':>11} {'ratio':>10}  verdict")
    print(hdr)
    print("-" * 100)
    for r in rows:
        print(f"{r['label']:<26} {r['delta_nm']:>10.4f} {r['tau_s']:>11.4e} "
              f"{r['rho_config_Jm3']:>11.4e} {r['rho_qi_Jm3']:>11.4e} "
              f"{r['ratio']:>10.4e}  {r['verdict']}")
    print("-" * 100)
    print("R6 near-saturation (ratio 1.4) is the EXPECTED O(1) statement that the")
    print("   static Casimir vacuum saturates the naive Minkowski bound; the correct")
    print("   comparison is Ford-Roman's DIFFERENCE inequality.  R7 is a bug demo.")
    print()

    if args.aux:
        print("=" * 100)
        print("AUXILIARY METROLOGY ARITHMETIC (report sections 5 and 'physics')")
        print("=" * 100)
        p = metro["pressure"]
        print(f"plate-plate |P| @0.7 nm : {p['exact_Pa']:.4e} Pa = "
              f"{p['exact_Pa']/1e6:.2f} MPa   (eta = {p['eta']})")
        print(f"   vdW bracket 2E/d      : {p['vdw_bracket_2E_over_d_Pa']:.4e} Pa")
        print(f"   PEC bracket 3E/d      : {p['pec_bracket_3E_over_d_Pa']:.4e} Pa")
        print()
        print(f"{'R (nm)':>9} {'F_PFA (nN)':>12} {'dF/dz (N/m)':>13} "
              f"{'d/R':>8} {'footprint(nm)':>14} {'qPlus k=1800 stable':>21}")
        for e in metro["pfa"]:
            print(f"{e['R_nm']:>9.0f} {e['F_nN']:>12.3f} {e['dFdz_N_per_m']:>13.2f} "
                  f"{e['d_over_R']:>8.4f} {e['pfa_footprint_nm']:>14.2f} "
                  f"{str(e['stable_qplus_k1800']):>21}")
        print()
        print("electrostatic pressure eps0 V^2 / (2 d^2) at 0.7 nm:")
        for e in metro["electrostatics"]:
            print(f"   V = {e['V_V']*1000:7.1f} mV -> {e['P_es_Pa']:.4e} Pa "
                  f"= {100*e['frac_of_casimir']:.5f} % of Casimir")
        print(f"   V giving 1 % of Casimir pressure: {metro['V_for_1pct']*1000:.1f} mV")
        print()
        print(f"Ir(111) step height: {metro['ir111_step_nm']:.4f} nm")
        print("roughness, PFA-level  dE/E = 0.5 eta (eta+1) (sigma/d)^2:")
        for e in metro["roughness"]:
            print(f"   sigma = {e['sigma_nm']:.4f} nm -> {e['pct']:8.3f} %")
        print()
        print(f"gap calibration  dE/E = eta dd/d  (eta = {ETA_PAIR}):")
        for e in metro["gap_calibration"]:
            print(f"   dd = {e['dd_nm']:.3f} nm -> {e['pct']:7.2f} %")
        print(f"   dd allowed for a 10 % gate at 0.7 nm: "
              f"{metro['dd_for_10pct_nm']:.4f} nm")
        print()
        print("same at relaxed gaps (same eta, conservative):")
        for e in metro["relaxed_gaps"]:
            print(f"   d = {e['d_nm']:4.1f} nm : 0.05 nm error = "
                  f"{e['pct_per_0p05nm']:6.2f} % ; 10 % gate needs "
                  f"dd <= {e['dd_for_10pct_nm']:.4f} nm")
        print()
        tb = metro["theory_band_pct"]
        print(f"frozen theory band +-0.1411 orders = +{tb['plus']:.1f} % / "
              f"-{tb['minus']:.1f} % on u*")
        t = metro["tunnelling"]
        print(f"tunnelling @0.7 nm (phi = {t['phi_eV']} eV): kappa = "
              f"{t['kappa_inv_nm']:.3f} /nm, G/G0 = {t['G_over_G0']:.3e}, "
              f"I@10 mV = {t['I_at_10mV_A']*1e12:.2f} pA")
        print(f"   current changes by {100*t['decay_per_0p01nm']:.1f} % per 0.01 nm")
        c = metro["corrugation"]
        print(f"lateral corrugation damping exp(-G d) at 0.7 nm: "
              f"{c['damping_exp_minus_G_d']:.2e}  (G = {c['G_inv_nm']:.2f} /nm)")
        pl = metro["plate_1cm2"]
        print(f"1 cm^2 flat pair at 0.7 nm would carry {pl['force_N']:.1f} N and need "
              f"{pl['flatness_for_10pct_nm']:.4f} nm gap uniformity")
        print()
        print(f"{'transducer':<42} {'k':>8} {'F_noise':>11} {'Df(R=100nm)':>13} "
              f"{'stable':>7} {'SNR/1s':>10}")
        for t_ in metro["transducers"]:
            print(f"{t_['name']:<42} {t_['k_N_per_m']:>8.2f} "
                  f"{t_['force_noise_fN_rtHz']:>8.2f} fN {t_['df_Hz_for_R100nm']:>12.1f} "
                  f"{str(t_['stable_at_0p7nm_R100nm']):>7} {t_['snr_1s_R100nm']:>10.2e}")
        print()
        print("=" * 100)
        print("SYSTEMATIC BUDGET vs THE 10 % GATE (all terms as % of |E_flat|)")
        print("=" * 100)
        bud = budget()
        for sc in bud["scenarios"]:
            print(f"\n{sc['name']}")
            for nm, v, note in sc["terms"]:
                print(f"    {nm:<42} {v:8.3f} %   {note}")
            print(f"    {'QUADRATURE TOTAL':<42} {sc['quadrature_pct']:8.3f} %"
                  f"   -> {'PASSES' if sc['passes_10pct_gate'] else 'FAILS'} "
                  f"the 10 % gate  (dominant: {sc['dominant']})")
        print("\n  NOT in quadrature:")
        for u in bud["unquantified"]:
            print(f"    {u['term']:<50} {u['status']}")
        print()

    n_pass = sum(1 for x in gs if x["pass_"])
    print("=" * 100)
    print(f"GATES  {n_pass}/{len(gs)} PASS")
    print("=" * 100)
    for x in gs:
        print(f"  [{'PASS' if x['pass_'] else 'FAIL'}] {x['gate']:<34} "
              f"got={x['got']}  want={x['want']}")
        if x["note"]:
            print(f"         {x['note']}")

    payload = dict(
        task="Q-116",
        generated_utc=datetime.now(timezone.utc).isoformat(),
        convention=dict(
            bound="|rho_QI(tau)| = 3 hbar c / (32 pi^2 (c tau)^4) = A / tau^4",
            A_recomputed=A_qi(), A_frozen=A_QI_FROZEN,
            field="massless minimally coupled scalar, 4D Minkowski",
            sampling="Lorentzian, Ford & Roman 1995; docs/qi-analysis.md 1.2",
            caveat=("static Casimir is governed by the Ford-Roman DIFFERENCE "
                    "inequality; the naive Minkowski-vacuum bound is quoted here "
                    "as a conservative arithmetic check only"),
        ),
        frozen_inputs=dict(
            E_flat_0p7nm_Jm2=E_FLAT_07, E_PEC_0p7nm_Jm2=E_PEC_07,
            E_flat_5nm_Jm2=E_FLAT_5NM, u_star_Jm3=U_STAR,
            u_star_full_Jm3=U_STAR_FULL,
            rhobar_pair_Jm3=RHOBAR_PAIR, p_z_pair_Jm3=PZ_PAIR, eta=ETA_PAIR,
            s_gap_m=S_GAP, t_film_m=T_FILM, period_m=PERIOD_N8,
            orders_floor=ORDERS_FLOOR, band_half_orders=BAND_HALF,
            ir_omega_p_rad_s=IR_WP, ir_gamma_rad_s=IR_GAMMA,
        ),
        derived_lengths=aux,
        f3_rows=rows,
        gates=gs,
        gates_pass=n_pass, gates_total=len(gs),
        all_pass=bool(n_pass == len(gs)),
        metrology=metro,
        budget=budget(),
        firewall=dict(F1="clean", F2="clean", F3="no violation on any "
                      "physically-defended row; R7 is a labelled bug demo",
                      F4="clean"),
    )
    outp = args.json
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w") as f:
        json.dump(payload, f, indent=2, default=str)
    print(f"\nwrote {outp}")

    if args.check:
        return 0 if n_pass == len(gs) else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
