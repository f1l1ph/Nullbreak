#!/usr/bin/env python3
"""Finite-temperature Casimir floor for iridium: gamma(T) from transport data.

Two temperature channels enter the Lifshitz free energy and this script prices
BOTH, separately:

  (i)  the MATERIAL channel -- the Drude damping gamma(T) of eps_Ir(i xi, T),
       obtained from tabulated Ir transport data via the Wiedemann-Franz law
       (kappa -> sigma -> gamma = eps0 wp^2 / sigma).  Evaluated at T = 0 (the
       committed `lifshitz_ref.lifshitz_E_per_A` integral) so it is a pure
       eps effect;
  (ii) the THERMAL-PHOTON channel -- the Matsubara sum at spacing
       xi_1 = 2 pi k_B T / hbar, via `lifshitz_ref.lifshitz_E_per_A_T`, at the
       SAME gamma(T), so the two channels never mix.

Everything else (Fresnel algebra, log-k trapezoid, eps model of record) is the
committed `scripts/lifshitz_ref.py` core.  Nothing is re-implemented.

Usage:
    python scripts/finite_t_floor.py --check     # pin battery, ~40 s
    python scripts/finite_t_floor.py             # full table + JSON, ~15 min
    python scripts/finite_t_floor.py --quick     # 5 nm only, ~1 min
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time

import numpy as np
from scipy import integrate

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lifshitz_ref as L  # noqa: E402

# ---------------------------------------------------------------------------
# Constants and sourced inputs
# ---------------------------------------------------------------------------
EPS0 = 8.8541878128e-12          # F/m (CODATA 2018)
L0 = 2.44e-8                     # W ohm / K^2 -- Sommerfeld Lorenz number

# Ir Drude parameters of record (lifshitz_ref.eps_ir; audit-grade fit,
# 19/19 gates, Ir promotion audit 2026-08-06).
WP = L.IR_WP                     # 1.36301e16 rad/s
G_AUDIT = L.IR_G                 # 3.39944e14 rad/s

# --- transport inputs -------------------------------------------------------
# kappa_Ir(300 K) = 147 W/(m K):  CRC Handbook of Chemistry and Physics (84th
#   ed., "Thermal Conductivity of Metals", values at 27 C), corroborated by the
#   AIST TPDS metal thermal-conductivity table (147, 1-1500 K record) and
#   WebElements (147).  Quoted uncertainty here +-5 %.
KAPPA_IR_300 = 147.0             # W/(m K)
KAPPA_IR_300_UNC = 0.05          # relative

# rho_Ir(295 K) = 5.2 uohm cm for a SINGLE-CRYSTAL bulk reference:
#   A. Jog and D. Gall, "Resistivity size effect in epitaxial iridium layers",
#   J. Appl. Phys. 130, 115103 (2021), doi:10.1063/5.0060845 -- Fuchs-Sondheimer
#   fit to Ir(001)/MgO(001), lambda_eff = 7.4 +- 1.2 nm at 295 K,
#   rho_o lambda_eff = (3.8 +- 0.6)e-16 ohm m^2, grain-boundary contribution
#   d_rho_gb = 0.86 +- 0.19 (295 K) / 0.84 +- 0.12 (77 K) uohm cm.
# CRC/Johnson-Matthey give rho(273-293 K) = 4.7-5.3 uohm cm; 5.2 sits inside.
RHO_IR_293 = 5.2e-8              # ohm m
RHO_IR_293_BAND = (4.7e-8, 5.3e-8)

# Debye temperature of Ir, 420 K (Kittel, Introduction to Solid State Physics,
# Table 5.1 low-temperature-heat-capacity Theta_D).  Used only for the
# Bloch-Grueneisen shape of rho_ideal(T); the energies are insensitive to it.
THETA_D = 420.0                  # K

T_LIST = (4.0, 77.0, 300.0)
GAPS_NM = (0.7, 5.0)

# Pin: the N8 / Ir-promotion-audit number of record.
PIN_5NM = 4.12925e-4             # J/m^2, |E_flat,Ir(5 nm)| at T = 0, audit gamma
PIN_TOL = 1e-4                   # relative
U_STAR_N8 = 1.456e7              # J/m^3, N8 floor of record (s=0.7, t=0.52 nm)


# ---------------------------------------------------------------------------
# Transport model:  rho(T) -> sigma(T) -> gamma(T)
# ---------------------------------------------------------------------------
def bloch_gruneisen(T: float, theta: float = THETA_D) -> float:
    """Bloch-Grueneisen integral J(T) = 4 (T/theta)^5 int_0^{theta/T} ...

    rho_ideal(T) is proportional to this (Ziman, Electrons and Phonons, ch. 9).
    Returned un-normalised; only ratios are used."""
    if T <= 0:
        return 0.0
    x = theta / T

    def f(t):
        return t**5 / ((np.expm1(t)) * (1.0 - np.exp(-t)))

    v, _ = integrate.quad(f, 1e-12, x, limit=400)
    return 4.0 * (T / theta) ** 5 * v


_BG293 = bloch_gruneisen(293.0)


def rho_ideal(T: float) -> float:
    """Phonon ('ideal') resistivity of Ir, ohm m, anchored at 293 K."""
    return RHO_IR_293 * bloch_gruneisen(T) / _BG293


def sigma_from_kappa(kappa: float, T: float) -> float:
    """Wiedemann-Franz:  sigma = kappa / (L0 T)."""
    return kappa / (L0 * T)


def gamma_from_sigma(sigma: float) -> float:
    """Drude damping from DC conductivity at fixed wp:  gamma = eps0 wp^2/sigma."""
    return EPS0 * WP**2 / sigma


def gamma_from_rho(rho: float) -> float:
    return EPS0 * WP**2 * rho


# Residual resistivity implied by the audit-grade optical fit, i.e. the part of
# the fitted damping that is NOT phonon scattering at 293 K.  Matthiessen.
RHO_AUDIT_EQUIV = G_AUDIT / (EPS0 * WP**2)          # ohm m  (~20.7 uohm cm)
RHO_RES_FILM = RHO_AUDIT_EQUIV - rho_ideal(293.0)   # ohm m  (~15.5 uohm cm)


def gamma_of_T(T: float, variant: str) -> float:
    """gamma(T) in rad/s for the named variant.

    audit        constant 3.39944e14 (the model of record; T-independent)
    film         Matthiessen, residual pinned so that gamma(293 K) = audit
                 -- the physically right choice for a nm-scale sputtered stack
    bulk_rrrN    pure transport gamma for bulk crystal, rho0 = rho_id(293)/N
    zero         gamma = 0, the T=0 two-fluid / plasma ceiling (Q-68 P4)
    """
    if variant == "audit":
        return G_AUDIT
    if variant == "zero":
        return 0.0
    if variant == "film":
        return gamma_from_rho(RHO_RES_FILM + rho_ideal(T))
    if variant.startswith("bulk_rrr"):
        rrr = float(variant[len("bulk_rrr"):])
        return gamma_from_rho(rho_ideal(293.0) / rrr + rho_ideal(T))
    raise ValueError(f"unknown gamma variant {variant!r}")


def kappa_of_T(T: float, variant: str) -> float:
    """WF thermal conductivity implied by the variant's rho(T), W/(m K).

    Reported as the WF OUTPUT.  See the report for why the chain is run in this
    direction below 300 K (no citable Ir kappa table at 4/77 K was obtainable)."""
    g = gamma_of_T(T, variant)
    if g <= 0:
        return float("inf")
    sigma = EPS0 * WP**2 / g
    return L0 * T * sigma


def eps_ir_gamma(gamma: float):
    """eps_Ir(i xi) with the Drude damping replaced by `gamma`.

    Interband oscillators are held T-independent -- see report section 3.4.
    gamma = G_AUDIT reproduces lifshitz_ref.eps_ir bit-for-bit."""
    def _eps(xi):
        xi = np.asarray(xi, dtype=float)
        out = 1.0 + WP**2 / (xi * (xi + gamma))
        for c, w in zip(L.IR_C, L.IR_W):
            out = out + c / (1.0 + (xi / w) ** 2)
        return out
    return _eps


# ---------------------------------------------------------------------------
# Energies
# ---------------------------------------------------------------------------
def run_point(d: float, T: float, variant: str) -> dict:
    gamma = gamma_of_T(T, variant)
    eps = eps_ir_gamma(gamma)
    t0 = time.time()
    e_t0 = L.lifshitz_E_per_A(d, eps)                    # T = 0, gamma(T)
    f_t = L.lifshitz_E_per_A_T(d, eps, T)                # Matsubara at T
    e0m, info = L.lifshitz_E_per_A_T0_matsubara(d, eps)  # common-mode baseline
    return {
        "d_nm": d * 1e9,
        "T_K": T,
        "variant": variant,
        "gamma_rad_s": gamma,
        "rho_equiv_uohmcm": (gamma / (EPS0 * WP**2) * 1e8) if gamma > 0 else 0.0,
        "kappa_WF_W_mK": kappa_of_T(T, variant),
        "E_T0": e_t0,                # T = 0 Lifshitz with gamma(T)
        "F_T": f_t,                  # finite-T Matsubara with gamma(T)
        "E0_matsubara": e0m,         # T -> 0 limit of the SAME pipeline
        "thermal_ratio": f_t / e0m,  # pure Matsubara (thermal-photon) effect
        "richardson_p": info["p"],
        "richardson_resid": info["rel_residual"],
        "wall_s": time.time() - t0,
    }


def orders(x: float, ref: float) -> float:
    """log10 |x/ref| -- 'orders of magnitude' in the repo's floor currency."""
    return math.log10(abs(x) / abs(ref))


# ---------------------------------------------------------------------------
# Pin battery
# ---------------------------------------------------------------------------
def check() -> int:
    ok = True

    def gate(name, cond, msg=""):
        nonlocal ok
        ok = ok and bool(cond)
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}{'  ' + msg if msg else ''}")

    print("finite_t_floor --check")

    # P0 -- the eps closure at the audit gamma is bit-identical to the registry.
    xi = np.logspace(11, 19, 200)
    dev = np.max(np.abs(eps_ir_gamma(G_AUDIT)(xi) / L.eps_ir(xi) - 1.0))
    gate("P0 eps closure == lifshitz_ref.EPS['Ir']", dev == 0.0, f"dev={dev:.1e}")

    # P1 -- THE PIN. 5 nm, audit gamma, T = 0.
    e5 = L.lifshitz_E_per_A(5e-9, eps_ir_gamma(G_AUDIT))
    rel = abs(abs(e5) - PIN_5NM) / PIN_5NM
    gate("P1 |E_flat,Ir(5 nm)| == 4.12925e-4 J/m^2", rel < PIN_TOL,
         f"got {abs(e5):.6e}, rel={rel:.2e}")

    # P2 -- film variant is pinned to the audit gamma at 293 K.
    rel2 = abs(gamma_of_T(293.0, "film") / G_AUDIT - 1.0)
    gate("P2 gamma_film(293 K) == gamma_audit", rel2 < 1e-12, f"rel={rel2:.1e}")

    # P3 -- gamma monotone increasing in T for every transport variant.
    mono = all(gamma_of_T(4.0, v) < gamma_of_T(77.0, v) < gamma_of_T(300.0, v)
               for v in ("film", "bulk_rrr10", "bulk_rrr100", "bulk_rrr1000"))
    gate("P3 gamma(4) < gamma(77) < gamma(300)", mono)

    # P4 -- WF cross-check on the 300 K number: kappa_CRC vs rho_bulk.
    sig = sigma_from_kappa(KAPPA_IR_300, 300.0)
    k_wf = L0 * 300.0 / RHO_IR_293
    lorenz = KAPPA_IR_300 / k_wf
    gate("P4 Lorenz ratio L/L0 at 300 K within 15 % of 1",
         abs(lorenz - 1.0) < 0.15,
         f"kappa_WF={k_wf:.1f} vs CRC {KAPPA_IR_300} -> L/L0={lorenz:.3f}, "
         f"gamma_kappa={gamma_from_sigma(sig):.4e}")

    # P5 -- |E| is monotone in gamma (less damping = deeper), and the gamma = 0
    #       result is the strict ceiling.  Q-68 P5 restated on this pipeline.
    d = 0.7e-9
    es = [abs(L.lifshitz_E_per_A(d, eps_ir_gamma(g)))
          for g in (G_AUDIT, 1e14, 1e13, 0.0)]
    gate("P5 |E| monotone increasing as gamma -> 0",
         all(es[i] < es[i + 1] for i in range(len(es) - 1)),
         " < ".join(f"{v:.6e}" for v in es))

    # P6 -- consistency with the frozen Q-68 ceiling: the gamma = 0 gain at
    #       0.7 nm is +1.649e-3 orders (Ir).
    gain = orders(es[-1], es[0])
    gate("P6 gamma=0 gain at 0.7 nm == Q-68's +1.649e-3 orders",
         abs(gain - 1.649e-3) < 5e-5, f"got {gain:+.4e} orders")

    # P7 -- lambda_T >> s at all three temperatures (the regime claim).
    worst = min(L.thermal_wavelength(T) / (5.0e-9) for T in T_LIST)
    gate("P7 lambda_T / s >> 1 at every T, both gaps", worst > 1e3,
         f"min lambda_T/s = {worst:.3g} (5 nm, 300 K)")

    # P8 -- F3: every energy finite and negative.
    r = run_point(5e-9, 300.0, "film")
    gate("P8 F3 energies finite and negative",
         all(np.isfinite(r[k]) and r[k] < 0 for k in ("E_T0", "F_T", "E0_matsubara")))

    print("CHECK", "PASS" if ok else "FAIL")
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Main table
# ---------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--quick", action="store_true", help="5 nm only")
    ap.add_argument("--json", default="data/artifacts/finite_t/finite_t_floor.json")
    args = ap.parse_args()

    if args.check:
        return check()

    gaps = (5.0,) if args.quick else GAPS_NM
    variants = ("audit", "film", "bulk_rrr10", "bulk_rrr100", "bulk_rrr1000", "zero")

    print("=" * 78)
    print("FINITE-TEMPERATURE Ir CASIMIR FLOOR -- gamma(T) from transport data")
    print("=" * 78)
    print(f"wp = {WP:.6e} rad/s (fixed)   gamma_audit = {G_AUDIT:.6e} rad/s")
    print(f"rho implied by audit gamma  = {RHO_AUDIT_EQUIV*1e8:.2f} uohm cm")
    print(f"rho_ideal(293 K) [bulk]     = {rho_ideal(293.0)*1e8:.2f} uohm cm"
          f"   (Jog & Gall 2021)")
    print(f"film residual (Matthiessen) = {RHO_RES_FILM*1e8:.2f} uohm cm")
    print(f"gamma_DC(bulk, 293 K)       = {gamma_from_rho(RHO_IR_293):.4e} rad/s"
          f"   ({G_AUDIT/gamma_from_rho(RHO_IR_293):.2f}x below the audit gamma)")
    print(f"gamma from kappa_CRC(300 K) = "
          f"{gamma_from_sigma(sigma_from_kappa(KAPPA_IR_300, 300.0)):.4e} rad/s")
    print()

    print("--- gamma(T) and the WF thermal conductivity it implies ---")
    print(f"{'variant':<14}{'T(K)':>6}{'gamma(rad/s)':>15}{'rho(uOhm cm)':>14}"
          f"{'kappa_WF(W/mK)':>16}")
    for v in variants:
        for T in T_LIST:
            g = gamma_of_T(T, v)
            k = kappa_of_T(T, v)
            print(f"{v:<14}{T:>6.0f}{g:>15.4e}{(g/(EPS0*WP**2)*1e8):>14.4f}"
                  f"{k:>16.4g}")
    print()

    print("--- thermal regime ---")
    for T in T_LIST:
        lt = L.thermal_wavelength(T)
        print(f"  T = {T:>5.0f} K : xi_1 = {L.matsubara_spacing(T):.4e} rad/s, "
              f"lambda_T = {lt*1e6:9.3f} um, "
              f"lambda_T/s = {lt/0.7e-9:.3g} (0.7 nm) / {lt/5e-9:.3g} (5 nm)")
    print()

    rows = []
    for d_nm in gaps:
        d = d_nm * 1e-9
        # reference: the number of record (T = 0, audit gamma)
        e_ref = abs(L.lifshitz_E_per_A(d, eps_ir_gamma(G_AUDIT)))
        print(f"=== s = {d_nm} nm   reference |E_flat,Ir| (T=0, audit gamma) "
              f"= {e_ref:.6e} J/m^2 ===")
        print(f"{'variant':<14}{'T(K)':>6}{'|E| T=0 w/ g(T)':>18}"
              f"{'|F| Matsubara':>16}{'thermal ratio':>15}"
              f"{'d_orders(eps)':>15}{'d_orders(tot)':>15}")
        for v in variants:
            for T in T_LIST:
                r = run_point(d, T, v)
                r["ref_E"] = e_ref
                r["d_orders_eps"] = orders(r["E_T0"], e_ref)
                r["d_orders_total"] = orders(r["F_T"], e_ref)
                r["d_orders_thermal"] = orders(r["F_T"], r["E0_matsubara"])
                rows.append(r)
                print(f"{v:<14}{T:>6.0f}{abs(r['E_T0']):>18.6e}"
                      f"{abs(r['F_T']):>16.6e}{r['thermal_ratio']:>15.9f}"
                      f"{r['d_orders_eps']:>+15.4e}{r['d_orders_total']:>+15.4e}")
                if v == "zero":
                    break  # gamma = 0 has no T dependence in the eps channel
        print()

    # --- the headline bracket ---------------------------------------------
    print("=" * 78)
    print("FLOOR BRACKET  (film = the physically right variant for a nm Ir stack)")
    print("=" * 78)
    summary = {}
    for d_nm in gaps:
        sel = {(r["variant"], r["T_K"]): r for r in rows if r["d_nm"] == d_nm}
        e_ref = sel[("audit", 300.0)]["ref_E"]
        f4 = abs(sel[("film", 4.0)]["F_T"])
        f300 = abs(sel[("film", 300.0)]["F_T"])
        b4 = abs(sel[("bulk_rrr1000", 4.0)]["F_T"])
        z = abs(sel[("zero", 4.0)]["F_T"])
        print(f"  s = {d_nm} nm")
        print(f"    |F| film   4 K : {f4:.6e} J/m^2  ({orders(f4, e_ref):+.4e} orders)")
        print(f"    |F| film 300 K : {f300:.6e} J/m^2  ({orders(f300, e_ref):+.4e} orders)")
        print(f"    |F| bulk RRR1000, 4 K : {b4:.6e}  ({orders(b4, e_ref):+.4e} orders)")
        print(f"    |F| gamma = 0 CEILING : {z:.6e}  ({orders(z, e_ref):+.4e} orders)")
        print(f"    ORDERS OF LOSS 4 K -> 300 K, film : {orders(f300, f4):+.4e}")
        print(f"    ORDERS OF LOSS 4 K -> 300 K, bulk : "
              f"{orders(f300, b4):+.4e}  (worst-case, film@300 vs bulk@4)")
        summary[f"{d_nm}nm"] = {
            "E_ref_T0_audit": e_ref,
            "F_film_4K": f4, "F_film_300K": f300,
            "F_bulk_rrr1000_4K": b4, "F_gamma0": z,
            "orders_loss_film_4_to_300": orders(f300, f4),
            "orders_loss_worstcase_4_to_300": orders(f300, b4),
        }

    # --- u* proportional scaling ------------------------------------------
    if 0.7 in gaps:
        s = summary["0.7nm"]
        print()
        print("u* PROPORTIONAL SCALING (NOT a re-run of the N8 periodic stack):")
        print(f"  N8 u*(T=0, audit gamma) = {U_STAR_N8:.4e} J/m^3")
        for key, lab in (("F_film_4K", "film, 4 K"),
                         ("F_film_300K", "film, 300 K"),
                         ("F_bulk_rrr1000_4K", "bulk RRR=1000, 4 K"),
                         ("F_gamma0", "gamma = 0 ceiling")):
            sc = U_STAR_N8 * abs(s[key]) / s["E_ref_T0_audit"]
            print(f"  u* x |E|/|E_ref| ({lab:<20}) = {sc:.6e} J/m^3"
                  f"   ({orders(sc, U_STAR_N8):+.4e} orders)")
        summary["u_star_scaled"] = {
            k: U_STAR_N8 * abs(s[k]) / s["E_ref_T0_audit"]
            for k in ("F_film_4K", "F_film_300K", "F_bulk_rrr1000_4K", "F_gamma0")
        }

    out = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "script": "scripts/finite_t_floor.py",
        "core": "scripts/lifshitz_ref.py",
        "inputs": {
            "wp_rad_s": WP, "gamma_audit_rad_s": G_AUDIT,
            "kappa_Ir_300K_W_mK": KAPPA_IR_300,
            "kappa_source": "CRC Handbook 84th ed. (27 C); AIST TPDS; WebElements",
            "rho_Ir_293K_ohm_m": RHO_IR_293,
            "rho_source": "Jog & Gall, J. Appl. Phys. 130, 115103 (2021)",
            "rho_band_ohm_m": list(RHO_IR_293_BAND),
            "theta_debye_K": THETA_D, "L0_W_ohm_K2": L0,
            "rho_audit_equiv_ohm_m": RHO_AUDIT_EQUIV,
            "rho_res_film_ohm_m": RHO_RES_FILM,
            "pin_5nm_J_m2": PIN_5NM, "u_star_N8_J_m3": U_STAR_N8,
        },
        "rows": rows,
        "summary": summary,
    }
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    with open(args.json, "w") as fh:
        json.dump(out, fh, indent=2)
    print(f"\nartifact -> {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
