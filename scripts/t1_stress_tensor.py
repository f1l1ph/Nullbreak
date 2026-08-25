#!/usr/bin/env python3
"""P1-T1 (Q-18) — full Casimir stress tensor for the flat Ir pair and the N8 stack.

No repo document has ever written down the champion's or the stack's p_z and
p_par -- only their energy (lever roadmap 2026-08-26, section 8).  This script
computes, at s in {5, 2.5, 1, 0.7} nm:

  * E(s)    interaction energy per area (Lifshitz, local Ir eps of record)
  * p_z     = T_zz in the gap = -dE/ds  (Lifshitz PRESSURE, computed by its
             own direct integral -- better-converged than the energy -- and
             cross-checked against a finite difference of E)
  * rho_bar = E/s  (gap-attributed mean energy density; convention stated in
             the report -- part of the interaction energy resides in the
             mirrors, so this is an attribution, exact only for PEC)
  * p_par   = (rho_bar - p_z)/2  from tracelessness of the EM vacuum stress
             in the gap (T^mu_mu = 0: rho - 2 p_par - p_z = 0), gap-averaged
  * eta     = p_z / rho_bar  (anisotropy ratio; 3 exactly for PEC.  Identity:
             for E ~ -C s^-m, eta = m = -dln|E|/dln s, the local power law)
  * NEC combinations rho + p_z (normal) and rho + p_par (in-plane)

For the N8 stack the same quantities per unit cell (s + t*), with the gap
pressure computed as -dE/dd of [new plate | gap d | frozen semi-infinite
stack] at d = s, reusing scripts/t1_floor_volumetric.py's two-sided TMM.

Static T = 0 equilibrium numbers throughout; no QI claim (F3).

Usage:  python scripts/t1_stress_tensor.py [--json data/t2_demand/t1_stress_tensor.json]
Gates (all must pass before the table is printed):
  G1 PEC energy self-check          G2 PEC pressure vs -pi^2 hbar c/(240 s^4)
  G3 direct pressure vs -dE/ds      G4 Ir audit pin |E(5nm)| = 4.12925e-4
  G5 N8 pins u_local(0.7,0.5)=1.596e7, u_local(5,5)=3.629e4
  G6 stack gap pressure -> pair pressure as t -> 50 nm
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import HBAR, C, eps_ir, lifshitz_E_per_A, pec  # noqa: E402
import t1_floor_volumetric as n8  # noqa: E402

NM = 1e-9
# N8 section 3 corrected t* per gap (nm); 5.0 also carries the buildable t=5.
T_STAR_NM = {0.7: 0.520, 1.0: 0.698, 2.5: 1.635, 5.0: 2.984}
S_ROWS_NM = [5.0, 2.5, 1.0, 0.7]


def lifshitz_P_per_A(d: float, eps_fn) -> float:
    """T_zz in the gap (J/m^3, negative = tension pulling plates together).

    p_z = -dE/dd with E the lifshitz_E_per_A integral; differentiating the
    log1p integrand analytically gives
      p_z = -(hbar/2 pi^2) int dxi int k dk  kappa * sum_p r_p^2 x/(1-r_p^2 x)
    on the same 400x400 log grids as the energy.  PEC: -pi^2 hbar c/(240 d^4).
    """
    def integrand(logxi, logk):
        xi, k = np.exp(logxi), np.exp(logk)
        e = eps_fn(xi)
        k0 = xi / C
        kap = np.sqrt(k**2 + k0**2)
        kap1 = np.sqrt(k**2 + e * k0**2)
        rTM = (e * kap - kap1) / (e * kap + kap1)
        rTE = (kap - kap1) / (kap + kap1)
        x = np.exp(-2 * kap * d)
        s = (rTM**2 * x / (1 - rTM**2 * x) + rTE**2 * x / (1 - rTE**2 * x))
        return kap * s * k * k * xi          # jacobian as in lifshitz_E_per_A

    lx = np.linspace(np.log(1e11), np.log(1e19), 400)
    lk = np.linspace(np.log(1e4), np.log(1e12), 400)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    inner = integrate.trapezoid(integrand(XX, KK), lk, axis=1)
    return -HBAR / (2 * np.pi**2) * integrate.trapezoid(inner, lx)


def pec_pressure(d: float) -> float:
    return -np.pi**2 * HBAR * C / (240 * d**4)


def stack_gap_E(d_nm: float, s_nm: float, t_nm: float) -> float:
    """E/A of [vacuum | Ir(t) | gap d | frozen semi-infinite (Ir t | gap s) stack].

    At d = s this is exactly n8.e_add(s, t); varying d with the deep stack
    frozen isolates the pressure in ONE gap."""
    lower = []
    for _ in range(n8.M_PERIODS):
        lower.append((eps_ir, t_nm * NM))
        lower.append((n8.VAC, s_nm * NM))
    return n8.lifshitz_twosided_gap(d_nm * NM, n8.VAC,
                                    [(eps_ir, t_nm * NM)], n8.VAC,
                                    lower, eps_ir)


def stack_gap_pressure(s_nm: float, t_nm: float, rel_h: float = 0.01) -> float:
    h = rel_h * s_nm
    return -(stack_gap_E(s_nm + h, s_nm, t_nm)
             - stack_gap_E(s_nm - h, s_nm, t_nm)) / (2 * h * NM)


def derived(E: float, p_z: float, s_m: float):
    rho = E / s_m
    eta = p_z / rho
    p_par = 0.5 * (rho - p_z)
    return dict(rho_bar=rho, eta=eta, p_par=p_par,
                nec_z=rho + p_z, nec_par=rho + p_par)


def gates(verbose=True):
    ok = True

    def gate(name, val, ref, rtol):
        nonlocal ok
        dev = abs(val / ref - 1)
        good = dev < rtol
        ok &= good
        if verbose:
            print(f"  {'PASS' if good else 'FAIL'} {name}: {val:.5e} vs "
                  f"{ref:.5e} (dev {dev:.2e}, tol {rtol:g})")
        return good

    big = lambda xi: np.full_like(np.asarray(xi, float), 1e8)  # noqa: E731
    gate("G1 PEC energy eps=1e8 @100nm", lifshitz_E_per_A(100e-9, big),
         pec(100e-9), 5e-3)
    gate("G2a PEC pressure eps=1e8 @100nm", lifshitz_P_per_A(100e-9, big),
         pec_pressure(100e-9), 5e-3)
    gate("G2b PEC pressure eps=1e8 @5nm", lifshitz_P_per_A(5e-9, big),
         pec_pressure(5e-9), 5e-3)
    for s in S_ROWS_NM:
        d = s * NM
        h = 0.005 * d
        fd = -(lifshitz_E_per_A(d + h, eps_ir)
               - lifshitz_E_per_A(d - h, eps_ir)) / (2 * h)
        gate(f"G3 Ir pair p_z direct vs -dE/ds @{s}nm",
             lifshitz_P_per_A(d, eps_ir), fd, 5e-3)
    gate("G4 Ir audit pin |E(5nm)|", abs(lifshitz_E_per_A(5e-9, eps_ir)),
         4.12925e-4, 3e-3)
    e07 = n8.e_add(0.7, 0.50)
    gate("G5a N8 u_local(0.7, 0.50)", abs(e07) / (1.2 * NM), 1.596e7, 1e-2)
    e55 = n8.e_add(5.0, 5.0)
    gate("G5b N8 u_local(5, 5)", abs(e55) / (10.0 * NM), 3.629e4, 1e-2)
    gate("G6 stack p_z -> pair p_z (s=5, t=50)",
         stack_gap_pressure(5.0, 50.0), lifshitz_P_per_A(5e-9, eps_ir), 3e-2)
    return ok


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=str(ROOT / "data" / "t2_demand"
                                          / "t1_stress_tensor.json"))
    args = ap.parse_args()

    print("gate battery:")
    if not gates():
        print("GATE FAILURE -- table withheld")
        return 1

    rows = {"pair": [], "stack": []}
    for s in S_ROWS_NM:
        d = s * NM
        E = lifshitz_E_per_A(d, eps_ir)
        p_z = lifshitz_P_per_A(d, eps_ir)
        row = dict(s_nm=s, E_per_A=E, p_z=p_z,
                   E_pec=pec(d), p_z_pec=pec_pressure(d), **derived(E, p_z, d))
        rows["pair"].append(row)

        t_list = [T_STAR_NM[s]] + ([5.0] if s == 5.0 else [])
        for t in t_list:
            Ea = n8.e_add(s, t)
            pz_s = stack_gap_pressure(s, t)
            cell = (s + t) * NM
            rho_cell = Ea / cell
            rho_gap = Ea / d                       # gap-attributed
            der_gap = derived(Ea, pz_s, d)
            p_par_cell = der_gap["p_par"] * s / (s + t)
            rows["stack"].append(dict(
                s_nm=s, t_nm=t, E_add=Ea, p_z_gap=pz_s,
                rho_cell=rho_cell, rho_gap=rho_gap,
                eta_gap=der_gap["eta"], p_par_gap=der_gap["p_par"],
                p_par_cell=p_par_cell,
                nec_z_cell=rho_cell + pz_s, nec_par_cell=rho_cell + p_par_cell,
                nec_z_gap=der_gap["nec_z"], nec_par_gap=der_gap["nec_par"]))

    hdr = (f"{'s(nm)':>6} {'E (J/m2)':>11} {'rho_bar':>10} {'p_z':>10} "
           f"{'p_par':>10} {'eta':>6} {'rho+p_z':>10} {'rho+p_par':>10}")
    print("\nflat Ir pair (local eps of record; densities J/m^3):")
    print(hdr)
    for r in rows["pair"]:
        print(f"{r['s_nm']:>6g} {r['E_per_A']:>11.4e} {r['rho_bar']:>10.3e} "
              f"{r['p_z']:>10.3e} {r['p_par']:>10.3e} {r['eta']:>6.3f} "
              f"{r['nec_z']:>10.3e} {r['nec_par']:>10.3e}")
    print("  (PEC reference: eta = 3, rho+p_z = 4 rho, rho+p_par = 0)")

    print("\nN8 stack, per-gap stress + per-cell densities (J/m^3):")
    print(f"{'s(nm)':>6} {'t(nm)':>6} {'rho_cell':>10} {'p_z(gap)':>10} "
          f"{'p_par_cell':>10} {'eta_gap':>8} {'rho+p_z':>10} {'rho+p_par':>10}")
    for r in rows["stack"]:
        print(f"{r['s_nm']:>6g} {r['t_nm']:>6g} {r['rho_cell']:>10.3e} "
              f"{r['p_z_gap']:>10.3e} {r['p_par_cell']:>10.3e} "
              f"{r['eta_gap']:>8.3f} {r['nec_z_cell']:>10.3e} "
              f"{r['nec_par_cell']:>10.3e}")

    out = Path(args.json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(
        dict(conventions={
            "rho_bar": "E/s, gap-attributed mean density (exact for PEC only)",
            "p_z": "T_zz in gap = -dE/ds, exact Lifshitz pressure",
            "p_par": "(rho_bar - p_z)/2 from EM tracelessness, gap-averaged",
            "eta": "p_z/rho_bar = -dln|E|/dln s (PEC: 3)",
            "stack": "gap pressure from frozen-deep-stack derivative; "
                     "cell = s + t; local eps (no SRM/tunneling: those "
                     "rescale |E| by <=7% at 0.7 nm and mostly cancel in "
                     "the ratios)"},
            pair=rows["pair"], stack=rows["stack"]), indent=1))
    print(f"\nwrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
