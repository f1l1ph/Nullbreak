#!/usr/bin/env python3
"""Q-103 (P1 Test 1, third extension) -- full Casimir stress tensor for the
flat Ir/vacuum pair at s in {0.7, 1, 5, 50} nm, PLUS a frequency-resolved
decomposition of every component.

WHAT IS NEW vs Q-18 / P1 (2026-08-29) / Q-76 (2026-08-30)
---------------------------------------------------------
P1 Test 1 has already been run three times; this run is an EXTENSION, not a
rediscovery.  New here:
  (1) s = 50 nm -- the first row of this table outside the van-der-Waals
      crossover, testing whether eta = p_z/rho climbs toward the retarded
      (Brown-Maclay) value 3 from below;
  (2) FREQUENCY-RESOLVED rho(xi), p_z(xi) and eta(xi) as densities per unit
      ln xi, with the cumulative weight W(<xi), so the anisotropy can be read
      at the frequencies the brief and the frozen record disagree about
      (141 eV vs the frozen band medians 7.58 eV / 5.43 eV).
Everything else is REPRODUCED from the frozen record as a gate.

CONVENTIONS (identical to Q-18/Q-76, restated in three lines)
-------------------------------------------------------------
* Signature (-,+,+,+), plate normal z, T^mu_nu = diag(-rho, p_par, p_par, p_z)
  in the gap.  rho < 0 = negative energy density; p < 0 = TENSION, p > 0 =
  COMPRESSION.  Planar geometry has no radial direction: the brief's "p_r"
  IS p_par (in-plane / transverse), stated once here.
* p_z = T_zz in the gap = -dE/ds (constant across the gap in static
  equilibrium), computed two independent ways; rho = E/(A s) is the
  GAP-ATTRIBUTED mean density (exact only for PEC); p_par = (rho - p_z)/2
  from tracelessness of the source-free EM field.
* PEC (Brown & Maclay 1969) in this convention: rho = -pi^2 hbar c/(720 s^4),
  p_z = +3 rho, p_par = -rho, eta = 3.

F1-F4: static T = 0 equilibrium numbers, no QI claim, no capability claim.
Frozen invariants 12.6356 / +-0.1411 / 15.24 are UNTOUCHED (not recomputed).

Usage
-----
    source .venv/bin/activate
    python scripts/t1_q103_stress_tensor.py \
        --json data/artifacts/q103/t1_q103_stress_tensor.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np
from scipy import integrate

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from lifshitz_ref import HBAR, C, eps_ir, pec                    # noqa: E402
from t1_q76_stress_tensor import (N_REC, XR_REC, KR_REC, _grids,  # noqa: E402
                                  big_eps, pair_E, pair_P,
                                  pec_pressure, pec_rho, tensor)

NM = 1e-9
EV = 1.0 / 6.582119569e-16          # rad/s per eV  (xi[rad/s] = eV * EV)
S_ROWS_NM = [0.7, 1.0, 5.0, 50.0]

# frozen record (Q-76 report, flat Ir pair table; repo sign convention)
Q76_FROZEN = {
    5.0: dict(E_per_A=-4.12925e-4, rho=-8.2585e4, p_z=-1.87311e5, eta=2.2681),
    1.0: dict(E_per_A=-1.332282e-2, rho=-1.33228e7, p_z=-2.76041e7,
              eta=2.0719),
    0.7: dict(E_per_A=-2.777502e-2, rho=-3.96786e7, p_z=-8.12904e7,
              eta=2.0487),
}
# frozen band weighting (Q-36/Q-80/Q-82, STATE.md), energy-integrand weighted
BAND_FROZEN = {0.7: dict(median_eV=7.58, q90_eV=31.22, frac_1_35=0.830,
                         frac_above_141=0.0024),
               5.0: dict(median_eV=5.43, q90_eV=19.09)}
XI_PROBES_EV = [5.43, 7.58, 141.0]


# =========================================================================
# A.  frequency-resolved densities
# =========================================================================
def spectra(d, eps_fn=eps_ir, n=N_REC, xr=XR_REC, kr=KR_REC):
    """rho(xi), p_z(xi) as densities per unit ln xi on the record log grid.

    Both are the SAME quadrature as pair_E / pair_P with the outer trapezoid
    left undone, so int dln xi of each returns the total exactly (gate G5).
    eta(xi) = p_z(xi)/rho(xi) = -dln|E(xi)|/dln s at fixed xi: the local
    power law of the frequency-resolved energy, hence 2 in the non-retarded
    limit (E(xi) ~ s^-2) and 3 in the retarded/PEC limit (E(xi) ~ s^-3).
    """
    lx, lk = _grids(n, xr, kr)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    xi, k = np.exp(XX), np.exp(KK)
    e = eps_fn(xi)
    k0 = xi / C
    kap = np.sqrt(k ** 2 + k0 ** 2)
    kap1 = np.sqrt(k ** 2 + e * k0 ** 2)
    rTM = (e * kap - kap1) / (e * kap + kap1)
    rTE = (kap - kap1) / (kap + kap1)
    x = np.exp(-2 * kap * d)
    fE = (np.log1p(-rTM ** 2 * x) + np.log1p(-rTE ** 2 * x)) * k * k * xi
    sP = (rTM ** 2 * x / (1 - rTM ** 2 * x)
          + rTE ** 2 * x / (1 - rTE ** 2 * x))
    fP = kap * sP * k * k * xi
    e_dens = HBAR / (4 * np.pi ** 2) * integrate.trapezoid(fE, lk, axis=1)
    p_dens = -HBAR / (2 * np.pi ** 2) * integrate.trapezoid(fP, lk, axis=1)
    rho_dens = e_dens / d
    with np.errstate(divide="ignore", invalid="ignore"):
        eta_xi = np.where(rho_dens != 0.0, p_dens / rho_dens, np.nan)
    # cumulative weight of the ENERGY integrand (the frozen band-weight
    # definition of record: t1_hyperbolic_screen.py band_weighting)
    cum = np.concatenate([[0.0], np.cumsum(
        0.5 * (e_dens[1:] + e_dens[:-1]) * np.diff(lx))])
    W = cum / cum[-1]
    cump = np.concatenate([[0.0], np.cumsum(
        0.5 * (p_dens[1:] + p_dens[:-1]) * np.diff(lx))])
    Wp = cump / cump[-1]
    return dict(lx=lx, xi=np.exp(lx), ev=np.exp(lx) / EV, rho_dens=rho_dens,
                p_dens=p_dens, e_dens=e_dens, eta_xi=eta_xi, W=W, Wp=Wp,
                rho_total=integrate.trapezoid(rho_dens, lx),
                p_total=integrate.trapezoid(p_dens, lx))


def spectral_summary(sp, d):
    ev, W, eta_xi = sp["ev"], sp["W"], sp["eta_xi"]
    med = float(np.interp(0.5, W, ev))
    lo = float(np.interp(0.05, W, ev))
    hi = float(np.interp(0.95, W, ev))
    band = (ev >= lo) & (ev <= hi)
    probes = {}
    for e_ev in XI_PROBES_EV + [med]:
        probes[f"{e_ev:.6g}"] = dict(
            xi_eV=e_ev,
            eta=float(np.interp(np.log(e_ev), np.log(ev), eta_xi)),
            W_below=float(np.interp(e_ev, ev, W)),
            Wp_below=float(np.interp(e_ev, ev, sp["Wp"])))
    return dict(
        median_eV=med, q90_eV=float(np.interp(0.90, W, ev)),
        band_5_95_eV=[lo, hi],
        eta_band_min=float(np.nanmin(eta_xi[band])),
        eta_band_max=float(np.nanmax(eta_xi[band])),
        eta_at_median=float(np.interp(np.log(med), np.log(ev), eta_xi)),
        frac_1_35eV=float(np.interp(35.0, ev, W) - np.interp(1.0, ev, W)),
        frac_above_141eV=1.0 - float(np.interp(141.0, ev, W)),
        eta_lowxi=float(np.interp(np.log(1e-2), np.log(ev), eta_xi)),
        xi_c_c_over_2s_eV=float(C / (2 * d) / EV),
        probes=probes)


# =========================================================================
# B.  rows
# =========================================================================
def row(s_nm, eps_fn=eps_ir, n=N_REC, xr=XR_REC, kr=KR_REC, spec=True):
    d = s_nm * NM
    E = pair_E(d, eps_fn, n, xr, kr)
    p_z = pair_P(d, eps_fn, n, xr, kr)
    out = dict(s_nm=s_nm, E_per_A=E, E_pec=pec(d), ratio_to_pec_E=E / pec(d),
               rho_pec=pec_rho(d), p_z_pec=pec_pressure(d))
    out.update(tensor(E / d, p_z))
    h = 0.005 * d
    fd = -(pair_E(d + h, eps_fn, n, xr, kr)
           - pair_E(d - h, eps_fn, n, xr, kr)) / (2 * h)
    out["p_z_fd"] = fd
    out["p_z_fd_dev"] = abs(fd / p_z - 1)
    if spec:
        sp = spectra(d, eps_fn, n, xr, kr)
        out["spectral"] = spectral_summary(sp, d)
        out["spectral"]["rho_total_dev"] = abs(sp["rho_total"] / (E / d) - 1)
        out["spectral"]["p_total_dev"] = abs(sp["p_total"] / p_z - 1)
    return out


VARIANTS = {"n200": dict(n=200), "n800": dict(n=800),
            "wide": dict(xr=(1e10, 1e20), kr=(1e3, 1e13)),
            "n800+wide": dict(n=800, xr=(1e10, 1e20), kr=(1e3, 1e13))}
BAND_KEYS = ("rho", "p_z", "p_par", "w_z", "w_par", "nec_z", "nec_par")


def bands(s_nm, ref):
    out, vals = {}, {}
    for label, kw in VARIANTS.items():
        vals[label] = row(s_nm, spec=False, **kw)
    for key in BAND_KEYS:
        worst, who = 0.0, None
        for label, v in vals.items():
            dev = abs(v[key] - ref[key]) / abs(ref[key])
            if dev > worst:
                worst, who = dev, label
        out[key] = dict(rel=worst, driver=who)
    return out, {k: {kk: v[kk] for kk in BAND_KEYS} for k, v in vals.items()}


# =========================================================================
# C.  gates
# =========================================================================
def gates(rows):
    res, ok = [], True

    def g(name, val, ref, rtol, absolute=False):
        nonlocal ok
        dev = abs(val - ref) if absolute else abs(val / ref - 1)
        good = bool(dev < rtol)
        ok &= good
        res.append(dict(name=name, value=val, ref=ref, dev=dev, tol=rtol,
                        pass_=good))
        print(f"  {'PASS' if good else 'FAIL'} {name}: {val:.6e} vs "
              f"{ref:.6e} (dev {dev:.2e}, tol {rtol:g})")
        return good

    # G1/G2 PEC analytic limit (eps = 1e8) at 50 and 5 nm
    for s in (50.0, 5.0):
        d = s * NM
        g(f"G1 PEC rho @{s:g}nm", pair_E(d, big_eps) / d, pec_rho(d), 5e-3)
        g(f"G2 PEC p_z @{s:g}nm", pair_P(d, big_eps), pec_pressure(d), 5e-3)
    # G3 Q-76 frozen flat rows
    for s, fr in Q76_FROZEN.items():
        r = rows[s]
        g(f"G3a Q-76 E/A @{s:g}nm", r["E_per_A"], fr["E_per_A"], 1e-5)
        g(f"G3b Q-76 rho @{s:g}nm", r["rho"], fr["rho"], 1e-5)
        g(f"G3c Q-76 p_z @{s:g}nm", r["p_z"], fr["p_z"], 5e-5)
        g(f"G3d Q-76 eta @{s:g}nm", r["w_z"], fr["eta"], 5e-5)
    # G4 direct pressure integral vs -dE/ds
    for s, r in rows.items():
        g(f"G4 p_z direct vs -dE/ds @{s:g}nm", r["p_z_fd"], r["p_z"], 5e-4)
    # G5 spectral totals vs direct totals
    for s, r in rows.items():
        g(f"G5a spectral rho total @{s:g}nm", r["spectral"]["rho_total_dev"],
          0.0, 1e-4, absolute=True)
        g(f"G5b spectral p_z total @{s:g}nm", r["spectral"]["p_total_dev"],
          0.0, 1e-4, absolute=True)
    # G6 frozen band weighting
    g("G6a band median @0.7nm", rows[0.7]["spectral"]["median_eV"],
      BAND_FROZEN[0.7]["median_eV"], 1e-2)
    g("G6b band median @5nm", rows[5.0]["spectral"]["median_eV"],
      BAND_FROZEN[5.0]["median_eV"], 1e-2)
    g("G6c q90 @0.7nm", rows[0.7]["spectral"]["q90_eV"],
      BAND_FROZEN[0.7]["q90_eV"], 1e-2)
    g("G6d frac >141 eV @0.7nm", rows[0.7]["spectral"]["frac_above_141eV"],
      BAND_FROZEN[0.7]["frac_above_141"], 2e-4, absolute=True)
    g("G6e frac 1-35 eV @0.7nm", rows[0.7]["spectral"]["frac_1_35eV"],
      BAND_FROZEN[0.7]["frac_1_35"], 2e-3, absolute=True)
    # G7 tracelessness identity
    for s, r in rows.items():
        g(f"G7 tracelessness @{s:g}nm", abs(r["trace"] / r["rho"]), 0.0,
          1e-12, absolute=True)
    return ok, res


# =========================================================================
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=os.path.join(
        ROOT, "data", "artifacts", "q103", "t1_q103_stress_tensor.json"))
    args = ap.parse_args()
    t0 = time.time()

    rows = {s: row(s) for s in S_ROWS_NM}
    band_out = {}
    for s in S_ROWS_NM:
        b, v = bands(s, rows[s])
        rows[s]["band"] = b
        band_out[s] = v

    print("gate battery:")
    ok, gate_res = gates(rows)
    n_pass = sum(1 for r in gate_res if r["pass_"])
    print(f"  -> {n_pass}/{len(gate_res)} PASS")
    if not ok:
        print("GATE FAILURE -- tables withheld")
        return 1

    print("\nflat Ir/vacuum pair (local eps of record; J/m^3 = Pa):")
    print(f"{'s(nm)':>6} {'E/A (J/m2)':>12} {'rho':>12} {'p_z':>12} "
          f"{'p_par':>12} {'eta':>7} {'w_par':>7} {'rho+p_z':>12} "
          f"{'rho+p_par':>12} {'E/E_PEC':>8}")
    for s in S_ROWS_NM:
        r = rows[s]
        print(f"{s:>6g} {r['E_per_A']:>12.5e} {r['rho']:>12.5e} "
              f"{r['p_z']:>12.5e} {r['p_par']:>12.5e} {r['w_z']:>7.4f} "
              f"{r['w_par']:>7.4f} {r['nec_z']:>12.5e} "
              f"{r['nec_par']:>12.5e} {r['ratio_to_pec_E']:>8.4f}")
    print("  (PEC: eta = 3, w_par = -1, rho+p_par = 0, rho+p_z = 4 rho)")

    print("\nfrequency-resolved eta(xi) = p_z(xi)/rho(xi) [per unit ln xi]:")
    print(f"{'s(nm)':>6} {'med(eV)':>8} {'5-95% band (eV)':>22} "
          f"{'eta(med)':>9} {'eta(5.43)':>10} {'eta(7.58)':>10} "
          f"{'eta(141)':>9} {'W<141':>9} {'eta band':>16} {'c/2s(eV)':>9}")
    for s in S_ROWS_NM:
        sp = rows[s]["spectral"]
        p = sp["probes"]
        lo, hi = sp["band_5_95_eV"]
        print(f"{s:>6g} {sp['median_eV']:>8.3f} "
              f"{lo:>10.4g} - {hi:<9.4g} {sp['eta_at_median']:>9.4f} "
              f"{p['5.43']['eta']:>10.4f} {p['7.58']['eta']:>10.4f} "
              f"{p['141']['eta']:>9.4f} {p['141']['W_below']:>9.5f} "
              f"{sp['eta_band_min']:>7.4f}-{sp['eta_band_max']:<8.4f} "
              f"{sp['xi_c_c_over_2s_eV']:>9.2f}")

    out = dict(
        task="Q-103 (P1 Test 1 extension): flat Ir/vacuum stress tensor "
             "at 4 gaps + frequency-resolved anisotropy",
        date="2026-09-01",
        conventions={
            "signature": "(-,+,+,+); p<0 tension, p>0 compression, rho<0",
            "p_r": "planar geometry has no radial direction: p_r == p_par",
            "rho": "E/(A s), gap-attributed (exact only for PEC)",
            "p_z": "T_zz = -dE/ds, direct Lifshitz pressure integral",
            "p_par": "(rho - p_z)/2 from EM tracelessness",
            "eta": "p_z/rho (PEC: 3)",
            "spectral": "densities per unit ln xi; int dln xi = totals",
            "W": "cumulative weight of the ENERGY integrand (frozen "
                 "band-weight definition of record)"},
        rows={str(s): rows[s] for s in S_ROWS_NM},
        variants={str(s): band_out[s] for s in S_ROWS_NM},
        gates=gate_res, gates_pass=f"{n_pass}/{len(gate_res)}",
        runtime_s=time.time() - t0)
    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    with open(args.json, "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"\nwrote {args.json}  ({time.time() - t0:.1f} s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
