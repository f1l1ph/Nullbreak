#!/usr/bin/env python3
"""P1 - positive-energy soliton demand audit from the PUBLISHED literature.

Q-18, P1 Test 2 and Q-77 ledgered the demand of the T2 families that exist
*on disk* (repo optimizations).  Q-77 2.1 states explicitly that the
published numbers of Lentz (2021) and Bobrick-Martire (2021) were never
entered as rows.  This script is the missing piece: the *papers' own*
numbers for the positive-energy / "physical" warp-soliton families.

Every input below is a literal from a paper, tagged

    [quoted]      printed in the paper as a number
    [figread]     read off a published figure axis / colorbar
    [derived]     computed here from quoted parameters (formula stated)

Machinery is TAKEN, not re-derived, from docs/qi-analysis.md:
  * rho_QI(tau) = -A/tau^4,  A = 3 hbar/(32 pi^2 c^3)     -> 1.2
  * tau0 = Delta/(v c)  (Pfenning-Ford crossing)          -> 2.1
  * tau span {tau0/3, tau0, 3 tau0}                       -> 2.2
The task brief additionally asks for tau = R_soliton/c; all three are
carried per row.

CURRENCY / F3 RULE.  The Ford-Roman inequality bounds NEGATIVE sampled
energy density.  A family whose T_00 is positive everywhere has *no*
QI-bounded demand.  For such rows the |rho_QI| column is printed as a
REFERENCE SCALE only and the "gap" is labelled a scale ratio, never a
violation ratio.  Testing a positive peak against a negative-energy
ceiling would be F3-adjacent nonsense (same rule as Q-77 1.2 / 3).

CPU-only.  numpy + stdlib.  No solver, no Docker, no network.

Usage:
    python scripts/t2_soliton_demand_audit.py --check   # gate battery
    python scripts/t2_soliton_demand_audit.py --all     # tables + artifact
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "artifacts" / "p1" / "soliton_demand_audit.json"

# ------------------------------------------------------------------ constants
HBAR = 1.054571817e-34           # J s
C = 299792458.0                  # m/s (exact)
G = 6.6743e-11                   # m^3 kg^-1 s^-2
A_QI = 3.0 * HBAR / (32.0 * math.pi**2 * C**3)     # 3.717796e-62 J s^4 m^-3
K_EIN = C**4 / (8.0 * math.pi * G)                 # 4.81545e42 J/m (c^4/8piG)
M_SUN = 1.98892e30               # kg
M_EARTH = 5.9722e24              # kg

U_STAR = 14559003.265700039      # N8 certified Casimir supply floor [J/m^3]
RHO_NUC = 2.3e17 * C**2          # nuclear saturation density  [J/m^3]
FALSIFIER = 1.0e12               # brief's pre-registered threshold [J/m^3]

# Q-77 Table A cross-check pin (5 significant figures as printed)
Q77_DELTA = 0.424                # m
Q77_TAU = 1.414e-8               # s   (printed)
Q77_RHO_QI = 9.2919e-31          # J/m^3 (printed)


def qi_ceiling(tau: float) -> float:
    """|rho_QI(tau)| = A / tau^4  [J/m^3].  Magnitude of a negative bound."""
    return A_QI / tau**4


def shell_density(mass_kg: float, r_m: float, thick_m: float) -> float:
    """rho ~ M c^2 / (4 pi R^2 Delta)  [J/m^3] - thin-shell mean density."""
    return mass_kg * C**2 / (4.0 * math.pi * r_m**2 * thick_m)


def alcubierre_peak(v: float, sigma: float, R: float) -> float:
    """Peak |T^00| of the Alcubierre metric [J/m^3], Alcubierre 1994 Eq. (19)
    / Bobrick-Martire 2021 Eq. (3):

        T^00 = -(1/8pi) (v_s^2 rho_cyl^2 / 4 r_s^2) (df/dr_s)^2   (G=c=1)

    Maximum over the equator (rho_cyl = r_s), with the standard tanh shape
    f = [tanh(sigma(r-R)) + tanh(sigma R)] / (2 tanh(sigma R)),
    df/dr|_{r=R} = sigma / (2 tanh(sigma R)).  SI: multiply by c^4/G.
    """
    dfdr = sigma / (2.0 * math.tanh(sigma * R))
    return K_EIN * (v**2 / 4.0) * dfdr**2


def wall_estimator(v: float, delta: float) -> float:
    """rho ~ (c^4/8piG)(v^2/4)/Delta^2  [J/m^3].  The order-of-magnitude wall
    estimator validated in docs/qi-analysis.md 1.4 (reproduced the
    lentz_smoothed champion's measured T00_min to a factor ~1)."""
    return K_EIN * (v**2 / 4.0) / delta**2


# ------------------------------------------------------------------ the table
# Every row: what the paper says, then what we computed from it.
def build() -> dict:
    rows = []

    # --- 1. Lentz 2021 -----------------------------------------------------
    # CQG 38 075015, arXiv:2006.07125; proceedings version arXiv:2201.00652.
    # [quoted] "The required energy for a positive-energy soliton with central
    # region mean radius R = 100 m and average source thickness along the
    # z-axis w = 1 m approaches a mass equivalent of E_tot ~ (few) x 10^-1
    # M_sun v_s^2"  and  E_tot ~ C v_s^2 R^2 / w   (Eq. 23).
    # [quoted] Fig. 3 caption: "The energy density is everywhere positive and
    # therefore satisfies the weak energy condition."
    R_L, W_L = 100.0, 1.0
    E_L_c = 0.3 * M_SUN * C**2                      # v_s = c
    for vs, tag in ((1.0, "v_s = c (paper regime)"), (0.1, "v_s = 0.1 c (repo regime)")):
        E = E_L_c * vs**2
        rows.append(dict(
            key=f"lentz2021_vs{vs:g}",
            family="Lentz 2021 hyperbolic positive-energy soliton",
            cite="Lentz, CQG 38 075015 (2021), arXiv:2006.07125; arXiv:2201.00652",
            note=tag,
            v_over_c=vs,
            R_char=R_L, delta=W_L,
            R_src="[quoted] R = 100 m central-region mean radius",
            delta_src="[quoted] w = 1 m average source thickness",
            E_tot_J=E,
            E_tot_src="[quoted] E_tot ~ (few)x10^-1 M_sun v_s^2, taken as 0.3 M_sun",
            rho_pos_max=E / (4.0 * math.pi * R_L**2 * W_L),
            rho_pos_src="[derived] E_tot/(4 pi R^2 w), spherical-shell approximation",
            rho_pos_lo=E / ((4.0 / 3.0) * math.pi * R_L**3),
            rho_pos_lo_src="[derived] lower bracket: E_tot spread over full (4/3)pi R^3",
            rho_neg_max=0.0,
            rho_neg_src=("[quoted] zero: WEC-positive as published. CONTESTED - "
                         "Santiago+2022, Helmerich+2024 and repo R3 find WEC/NEC "
                         "violation for non-Eulerian observers; no magnitude published."),
            positive_energy_claim=True,
            in_falsifier=True,
        ))

    # --- 2. Fuchs et al. 2024 (BM Class-I realization) ---------------------
    # CQG 41 095013 (2024), arXiv:2405.02709.
    # [quoted] "For a shell with parameters: R1 = 10 m, R2 = 20 m,
    #           M = 4.49 x 10^27 kg (2.365 Jupiter masses)"
    # [quoted] "the addition of shift inside the shell is possible for
    #           beta_warp = 0.02 without any energy condition violation"
    # [quoted] "No energy condition violations exist beyond the numerical
    #           precision limits that exist at 10^34 in this setup"
    # [figread] Fig. 6 / Fig. 7 energy-density axis: 0 .. 15 x 10^39 J/m^3.
    R1, R2, M_F = 10.0, 20.0, 4.49e27
    V_F = (4.0 / 3.0) * math.pi * (R2**3 - R1**3)
    rows.append(dict(
        key="fuchs2024_warpshell",
        family="Fuchs et al. 2024 constant-velocity physical warp shell (BM Class I)",
        cite="Fuchs, Helmerich, Bobrick, Sellers, Melcher, Martire, CQG 41 095013 (2024), arXiv:2405.02709",
        note="beta_warp = 0.02 interior shift [quoted]",
        v_over_c=0.02,
        R_char=R2, delta=R2 - R1,
        R_src="[quoted] R2 = 20 m outer radius",
        delta_src="[quoted] R2 - R1 = 10 m shell thickness",
        E_tot_J=M_F * C**2,
        E_tot_src="[quoted] M = 4.49e27 kg (2.365 Jupiter masses)",
        rho_pos_max=M_F * C**2 / V_F,
        rho_pos_src="[derived] M c^2 / [(4/3)pi(R2^3-R1^3)] shell mean density",
        rho_pos_figread=1.5e40,
        rho_pos_figread_src="[figread] Figs. 6,7 energy-density axis top = 15 x 10^39 J/m^3",
        rho_neg_max=0.0,
        rho_neg_src=("[quoted] zero: 'No energy condition violations exist beyond the "
                     "numerical precision limits that exist at 10^34'; residual bound "
                     "<= 1e34 J/m^3 is a double-precision floor, not a physics result."),
        rho_neg_numerical_floor=1.0e34,
        compactness=2.0 * G * M_F / (R2 * C**2),
        positive_energy_claim=True,
        in_falsifier=True,
    ))

    # --- 3. Fell & Heisenberg 2021 ----------------------------------------
    # CQG 38 155020 (2021), arXiv:2104.06488, Sec. 3.4 "Numerics".
    # [quoted] "rho_max ~= 3.2 * 10^26 kg/m^3"  (Eulerian, Fig. 2 config)
    # [quoted] "E_total ~= 9.25 * 10^43 J"      "E_sun ~= 1.78 * 10^47 J"
    # [quoted] "More than likely, any attempt to construct this specific
    #           configuration will form a black hole."
    RHO_FH = 3.2e26 * C**2
    E_FH = 9.25e43
    R_FH = (3.0 * (E_FH / RHO_FH) / (4.0 * math.pi))**(1.0 / 3.0)
    rows.append(dict(
        key="fell_heisenberg2021",
        family="Fell & Heisenberg 2021 positive-energy warp drive (hidden geometric structures)",
        cite="Fell & Heisenberg, CQG 38 155020 (2021), arXiv:2104.06488, Sec. 3.4",
        note="Fig. 2 configuration; no R, w or v_s printed in the paper",
        v_over_c=None,
        R_char=R_FH, delta=R_FH,
        R_src="[derived] R_eff = (3 E_tot/(4 pi rho_max c^2))^(1/3); paper prints no radius",
        delta_src="[derived] Delta set to R_eff for want of a published thickness",
        E_tot_J=E_FH,
        E_tot_src="[quoted] E_total ~= 9.25e43 J (~1e-4 M_sun c^2)",
        rho_pos_max=RHO_FH,
        rho_pos_src="[quoted] rho_max = 3.2e26 kg/m^3, converted x c^2",
        rho_neg_max=0.0,
        rho_neg_src=("[quoted] zero: 'generated by purely positive energy densities'. "
                     "CONTESTED - repo S1-C3 falsified this claim on CPU; "
                     "Santiago+2022 general NEC theorem."),
        positive_energy_claim=True,
        in_falsifier=True,
    ))

    # --- 4. Helmerich et al. 2024 - Lentz-inspired, Warp Factory params ----
    # CQG 41 205001 (2024), arXiv:2404.03095.
    # [quoted] "vs = 0.1c, initial coordinates x0 = y0 = 503 m, Gaussian
    #           smoothing factor of 10 m"; energy density "Units are in J/m^3";
    # [quoted] "metrics like the Lentz-inspired solution presented here, which
    #           may exhibit solely positive Eulerian energy density, can still
    #           violate the weak energy condition".
    D_HL = 10.0
    rows.append(dict(
        key="helmerich2024_lentz_inspired",
        family="Helmerich et al. 2024 Lentz-inspired metric (Warp Factory evaluation)",
        cite="Helmerich, Fuchs, Bobrick, Sellers, Melcher, Martire, CQG 41 205001 (2024), arXiv:2404.03095",
        note="published parameter set; the direct analogue of the repo's lentz_smoothed",
        v_over_c=0.1,
        R_char=300.0, delta=D_HL,
        R_src="[quoted] companion metrics use R = 300 m at 1 m grid spacing",
        delta_src="[quoted] Gaussian smoothing factor 10 m",
        E_tot_J=None,
        E_tot_src="not published",
        rho_pos_max=wall_estimator(0.1, D_HL),
        rho_pos_src="[derived] (c^4/8piG)(v^2/4)/Delta^2 wall estimator (qi-analysis 1.4)",
        rho_neg_max=None,
        rho_neg_src=("[quoted, unquantified] WEC violated for general timelike observers; "
                     "the paper prints no magnitude for the negative part."),
        positive_energy_claim=False,
        in_falsifier=True,
    ))

    # --- 5. Alcubierre control at Helmerich et al.'s published parameters --
    # [quoted] "vs = 0.1c, R = 300 m, sigma = 0.015 m^-1, x0=y0=z0=503 m"
    rows.append(dict(
        key="helmerich2024_alcubierre",
        family="Alcubierre 1994 at Helmerich et al. 2024 published parameters (exotic control)",
        cite="Alcubierre, CQG 11 L73 (1994); parameters from arXiv:2404.03095",
        note="NEGATIVE-energy control row - the only row that gets a genuine QI violation ratio",
        v_over_c=0.1,
        R_char=300.0, delta=4.0 / 0.015,
        R_src="[quoted] R = 300 m",
        delta_src="[derived] tanh full width 4/sigma with [quoted] sigma = 0.015 /m",
        E_tot_J=None,
        E_tot_src="not published",
        rho_pos_max=alcubierre_peak(0.1, 0.015, 300.0),
        rho_pos_src="[derived] Alcubierre 1994 Eq.(19) peak, |T^00| at the equator",
        rho_neg_max=alcubierre_peak(0.1, 0.015, 300.0),
        rho_neg_src="[derived] same - the Alcubierre T^00 is negative everywhere it is nonzero",
        positive_energy_claim=False,
        in_falsifier=True,
    ))

    # --- 6. Bobrick & Martire 2021 - EXCLUDED, three readings -------------
    # CQG 38 105017 (2021), arXiv:2102.06824.  The paper gives NO numerical
    # example of its Class-I positive-energy shell.  Its single numeric
    # illustration is [quoted] "For scale, an Earth-mass shell of 10^10 meter
    # radius will slow down the rate of time by a small fraction of 4*10^-4."
    # As rendered this is internally inconsistent: 2GM/(Rc^2) = 4.4e-13 for
    # those values, nine orders short of 8e-4.  Two self-consistent repairs
    # exist; both are computed, neither is adopted as a row.
    bm = []
    for lab, mass, radius in (
        ("literal (M_Earth, R = 1e10 m) - INCONSISTENT with 4e-4", M_EARTH, 1.0e10),
        ("repair A: M_Earth, R solved from 4e-4", M_EARTH, 2 * G * M_EARTH / (8.0e-4 * C**2)),
        ("repair B: R = 1e10 m, M solved from 4e-4", 8.0e-4 * C**2 * 1.0e10 / (2 * G), 1.0e10),
    ):
        thick = radius / 2.0
        bm.append(dict(reading=lab, M_kg=mass, R_m=radius, delta_m=thick,
                       time_rate_frac=G * mass / (radius * C**2),
                       rho_pos_max=shell_density(mass, radius, thick),
                       rho_pos_src="[derived] M c^2/(4 pi R^2 Delta), Delta = R/2 assumed"))

    bm_row = dict(
        key="bobrick_martire2021",
        family="Bobrick & Martire 2021 Class-I subluminal positive-energy shell",
        cite="Bobrick & Martire, CQG 38 105017 (2021), arXiv:2102.06824",
        note=("NO numerical example of the positive-energy shell is published. "
              "Represented numerically by fuchs2024_warpshell, which is its explicit "
              "Class-I realization. Excluded from the falsifier tally; readings below "
              "are for the record only."),
        readings=bm,
        in_falsifier=False,
    )

    # ---------------------------------------------------------- derived cols
    for r in rows:
        rho = r["rho_pos_max"]
        tau_R = r["R_char"] / C
        tau_D = r["delta"] / C
        r["tau_R_over_c"] = tau_R
        r["tau_delta_over_c"] = tau_D
        r["rho_QI_at_tau_R"] = qi_ceiling(tau_R)
        r["rho_QI_at_tau_delta"] = qi_ceiling(tau_D)
        if r["v_over_c"]:
            tau_pf = r["delta"] / (r["v_over_c"] * C)
            r["tau_PF"] = tau_pf
            r["rho_QI_at_tau_PF"] = qi_ceiling(tau_pf)
        else:
            r["tau_PF"] = None
            r["rho_QI_at_tau_PF"] = None
        # scale ratio: a VIOLATION ratio only when rho_neg_max > 0
        r["log10_gap_QI_tau_R"] = math.log10(rho / r["rho_QI_at_tau_R"])
        r["log10_gap_QI_tau_delta"] = math.log10(rho / r["rho_QI_at_tau_delta"])
        r["gap_is_violation"] = bool(r["rho_neg_max"])
        r["log10_gap_N8"] = math.log10(rho / U_STAR)
        r["log10_over_nuclear"] = math.log10(rho / RHO_NUC)
        r["mass_density_kg_m3"] = rho / C**2
        r["falsifier_fires"] = bool(r["in_falsifier"] and rho <= FALSIFIER)

    incl = [r for r in rows if r["in_falsifier"]]
    rho_all = np.array([r["rho_pos_max"] for r in incl])
    pos_only = [r for r in incl if r["positive_energy_claim"]]

    led = dict(
        task="P1 positive-energy soliton demand audit (published literature)",
        date="2026-09-03",
        constants=dict(A_QI=A_QI, c=C, G=G, hbar=HBAR, K_EIN=K_EIN,
                       u_star_N8=U_STAR, rho_nuclear=RHO_NUC,
                       falsifier_threshold=FALSIFIER),
        rows=rows,
        excluded=[bm_row],
        summary=dict(
            n_rows=len(rows),
            rho_max_min=float(rho_all.min()),
            rho_max_max=float(rho_all.max()),
            log10_range=[float(np.log10(rho_all.min())), float(np.log10(rho_all.max()))],
            positive_energy_families=[r["key"] for r in pos_only],
            qi_bounded_families=[r["key"] for r in rows if r["gap_is_violation"]],
            falsifier_fires_any=any(r["falsifier_fires"] for r in incl),
            nearest_miss_key=min(incl, key=lambda r: r["rho_pos_max"])["key"],
            nearest_miss_orders_above_threshold=float(
                math.log10(rho_all.min() / FALSIFIER)),
        ),
    )
    return led


# ------------------------------------------------------------------- gates
def check(led: dict) -> int:
    fails = 0

    def gate(tag, ok, msg):
        nonlocal fails
        print(f"  [{'PASS' if ok else 'FAIL'}] {tag}: {msg}")
        if not ok:
            fails += 1

    print("gate battery")
    gate("G1 QI constant", abs(A_QI / 3.717796e-62 - 1) < 1e-6,
         f"A = {A_QI:.6e} J s^4 m^-3 vs qi-analysis 1.2 3.717796e-62")

    # Q-77 Table A cross-check: lentz_smoothed Delta = 0.424 m at v = 0.1 c.
    tau = Q77_DELTA / (0.1 * C)
    dev_tau = abs(tau / Q77_TAU - 1)
    dev_rho = abs(qi_ceiling(tau) / Q77_RHO_QI - 1)
    gate("G2a Q-77 tau", dev_tau < 5e-4,
         f"tau = {tau:.6e} s vs printed {Q77_TAU:.4e} (dev {dev_tau:.2e})")
    # NOTE: the brief asks for <= 1e-6.  Q-77 prints |rho_QI| to 5 significant
    # figures, so the attainable bound is the half-ulp of that printing,
    # 5e-6.  The underlying agreement is exact (same A, same formula).
    gate("G2b Q-77 rho_QI", dev_rho < 5e-6,
         f"{qi_ceiling(tau):.6e} vs printed {Q77_RHO_QI:.4e} (dev {dev_rho:.2e}; "
         f"5-sf half-ulp = 5e-6)")

    gate("G3 N8 floor", abs(U_STAR / 1.456e7 - 1) < 1e-3,
         f"u* = {U_STAR:.7e} J/m^3 vs brief's 1.456e7 "
         f"(dev {abs(U_STAR/1.456e7-1):.2e}) - brief CONFIRMED")

    # F3 direction gates: nothing may sit below its own QI ceiling or below
    # the Casimir supply floor.
    bad = [r["key"] for r in led["rows"]
           if r["log10_gap_QI_tau_R"] < 0 or r["log10_gap_QI_tau_delta"] < 0]
    gate("G4a direction vs QI", not bad, f"all gaps >= 0 (offenders: {bad})")
    bad = [r["key"] for r in led["rows"] if r["log10_gap_N8"] < 0]
    gate("G4b direction vs N8", not bad, f"all gaps >= 0 (offenders: {bad})")

    f = next(r for r in led["rows"] if r["key"] == "fuchs2024_warpshell")
    d = abs(math.log10(f["rho_pos_figread"] / f["rho_pos_max"]))
    gate("G5 Fuchs derived vs figure-read", d < 0.2,
         f"derived {f['rho_pos_max']:.3e} vs figread {f['rho_pos_figread']:.1e} "
         f"({d:.3f} orders)")

    r3 = qi_ceiling(1e-8) / qi_ceiling(3e-8)
    gate("G6 tau^-4 scaling", abs(r3 - 81.0) < 1e-9, f"factor 3 in tau -> {r3:.6f}")

    gate("G7 Fuchs compactness", 0 < f["compactness"] < 8.0 / 9.0,
         f"2GM/(R2 c^2) = {f['compactness']:.4f} < Buchdahl 8/9")

    # Lentz form factor implied by his own Eq. 23 and his own 0.3 M_sun.
    C_form = 0.3 * M_SUN / ((100.0**2 / 1.0) * C**2 / G)
    gate("G8 Lentz form factor", 1e-3 < C_form < 1.0,
         f"C = E_tot w/(v^2 R^2 c^2/G) = {C_form:.4f} (paper says 'order unity')")

    s = led["summary"]
    gate("G9 falsifier direction", not s["falsifier_fires_any"],
         f"min |T00|max = {s['rho_max_min']:.3e} J/m^3 > {FALSIFIER:.0e} "
         f"(+{s['nearest_miss_orders_above_threshold']:.2f} orders)")

    # every excluded BM reading, under both self-consistent repairs, also
    # clears the threshold; only the internally inconsistent literal does not.
    bm = led["excluded"][0]["readings"]
    ok = all(x["rho_pos_max"] > FALSIFIER for x in bm[1:])
    labs = ("literal", "repair A", "repair B")
    gate("G10 BM repairs clear threshold", ok,
         "; ".join(f"{l} {x['rho_pos_max']:.2e}" for l, x in zip(labs, bm)))

    print(f"\n{'ALL GATES PASS' if not fails else f'{fails} GATE(S) FAILED'}")
    return fails


# -------------------------------------------------------------------- output
def show(led: dict) -> None:
    print("\nP1 - published positive-energy soliton demand audit")
    print(f"A = {A_QI:.6e} J s^4 m^-3 | u*(N8) = {U_STAR:.4e} J/m^3 "
          f"| rho_nuc = {RHO_NUC:.3e} J/m^3\n")
    hdr = (f"{'family':<34}{'|T00|max':>11}{'kg/m^3':>11}{'tau_R':>11}"
           f"{'|rhoQI|':>11}{'gapQI':>8}{'gapN8':>8}{'/nuc':>7}{'neg?':>6}")
    print(hdr)
    print("-" * len(hdr))
    for r in led["rows"]:
        print(f"{r['key']:<34}{r['rho_pos_max']:>11.3e}"
              f"{r['mass_density_kg_m3']:>11.3e}{r['tau_R_over_c']:>11.3e}"
              f"{r['rho_QI_at_tau_R']:>11.3e}{r['log10_gap_QI_tau_R']:>8.2f}"
              f"{r['log10_gap_N8']:>8.2f}{r['log10_over_nuclear']:>7.2f}"
              f"{'YES' if r['gap_is_violation'] else 'no':>6}")
    print("\n  gapQI is a VIOLATION ratio only for rows marked neg?=YES;")
    print("  for positive-energy rows it is a scale ratio only (no QI demand).")
    s = led["summary"]
    print(f"\n|T00|max range: {s['rho_max_min']:.3e} .. {s['rho_max_max']:.3e} J/m^3 "
          f"(10^{s['log10_range'][0]:.2f} .. 10^{s['log10_range'][1]:.2f})")
    print(f"falsifier (<= {FALSIFIER:.0e} J/m^3): "
          f"{'FIRES' if s['falsifier_fires_any'] else 'DOES NOT FIRE'}; "
          f"nearest miss {s['nearest_miss_key']} at "
          f"+{s['nearest_miss_orders_above_threshold']:.2f} orders")
    print("\nexcluded (no published numeric example):")
    for x in led["excluded"][0]["readings"]:
        print(f"  {x['reading']:<48} rho = {x['rho_pos_max']:.3e} J/m^3 "
              f"(GM/Rc^2 = {x['time_rate_frac']:.2e})")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    led = build()
    rc = 0
    if a.check or not a.all:
        rc = check(led)
    if a.all:
        rc = check(led)
        show(led)
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(led, indent=2, default=str))
        print(f"\nwrote {OUT.relative_to(ROOT)}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
