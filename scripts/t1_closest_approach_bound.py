#!/usr/bin/env python3
"""T1 closest-approach (Lifshitz) bound on the corrugation enhancement eta.

RIGOROUS CEILING
----------------
For two disjoint bodies of ordinary passive NONMAGNETIC media (eps(i xi) >= 1,
mu = 1) at T = 0, the zero-point interaction energy obeys

    |E| is monotonically non-decreasing under (a) enlarging either body and
    (b) increasing either body's permittivity.

Proof chain (see the 2026-08-02 theorist note):
  * Kenneth & Klich, PRB 78, 014103 (2008) [arXiv:0707.4017], Lemma B.1:
    T = sqrt(chi) xi^2 [1 + xi^2 sqrt(chi) G0 sqrt(chi)]^-1 sqrt(chi) > 0.
  * hence T^-1 = chi^-1/xi^2 + G0  =>  T is operator-monotone in chi;
    Omega subset Omega' => chi <= chi' => T <= T'.
  * N = T_A G_AB T_B G_BA is isospectral to M = B^dagger B >= 0, and
    T_B <= T_B' => M <= M' => (Weyl monotonicity) lambda_k(M) <= lambda_k(M')
    => -tr ln(1 - M) <= -tr ln(1 - M') pointwise in xi.
  * E = (hbar c / 2 pi) int dkappa log det(1 - N)   [Rahi, Emig, Graham,
    Jaffe & Kardar, PRD 80, 085021 (2009), Eq. (V.16)].

A corrugated plate whose closest approach to the flat counter-plate is s_min
is contained in the half-space at distance s_min, so

    eta <= eta_max(d, s_min, material) = |E_flat,m(s_min)| / |E_flat,m(d)|
                                       = (d/s_min)^3 * rho_m(s_min)/rho_m(d)

with rho_m(s) = |E_flat,m(s)| / |E_PEC(s)| the Lifshitz material factor.

Asymptotically SATURATED (PEC/Dirichlet) in the short-period limit:
T. Emig, A. Hanke, R. Golestanian & M. Kardar, PRA 67, 022114 (2003), Eq. (41),
citing T. Emig, EPL 62, 466 (2003) [cond-mat/0206585].

SCOPE / where the bound is VOID: magnetic (mu != 1) or gain media, nonzero
temperature is fine but must be applied consistently to both sides, and the
statement is about the two-body INTERACTION energy (self-energies cancel).

Usage:
    python scripts/t1_closest_approach_bound.py            # design table + gate
    python scripts/t1_closest_approach_bound.py --check    # gate all canonical rows
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "foundry" / "src"))

from lifshitz_ref import EPS, lifshitz_E_per_A, pec  # noqa: E402

_GRID = np.geomspace(2.0, 300.0, 60)
_TAB: dict[str, np.ndarray] = {}


def E_flat(material: str, s_nm):
    """|E/A| (J/m^2) of flat half-spaces of `material` at gap s_nm, Lifshitz.

    Log-log interpolated on a 60-point grid over [2, 300] nm; interpolation
    error vs. a direct quadrature is <= 0.025% across the grid. Accepts a
    scalar or an array (vectorised -- eta_pfa_material evaluates it at
    every point of a dense profile polyline).
    """
    if material not in _TAB:
        _TAB[material] = np.log(np.array(
            [abs(lifshitz_E_per_A(s * 1e-9, EPS[material])) for s in _GRID]))
    out = np.exp(np.interp(np.log(s_nm), np.log(_GRID), _TAB[material]))
    return float(out) if np.isscalar(s_nm) or np.ndim(s_nm) == 0 else out


def s_min_nm(gap_nm: float, hod: float) -> float:
    """True minimum surface separation for a profile of depth h/d = hod."""
    return gap_nm * (1.0 - hod / 2.0)


def eta_max(gap_nm: float, hod: float, material: str) -> float:
    """Rigorous closest-approach ceiling on eta = |E_corr(d)|/|E_flat,m(d)|."""
    s = s_min_nm(gap_nm, hod)
    if s <= 0.0:
        raise ValueError(f"hod={hod} at d={gap_nm} nm implies contact (s_min<=0)")
    return E_flat(material, s) / E_flat(material, gap_nm)


def rho(material: str, s_nm: float) -> float:
    """Lifshitz material factor |E_flat,m(s)| / |E_PEC(s)|."""
    return E_flat(material, s_nm) / abs(pec(s_nm * 1e-9))


def eta_pfa_material(profile, gap_nm: float, material: str) -> float:
    """Derjaguin/PWS reference computed with the REAL-MATERIAL flat energy.

    This is Emig et al. PRA 67, 022114 (2003) Eq. (24) evaluated with the
    same material's flat-plate energy as the pair potential, i.e. the honest
    PFA for a dispersive mirror. `Profile.eta_pfa()` instead uses PEC d^-3
    local-gap scaling, which bundles material dispersion into the ratio.
    """
    y, z = profile.dense()
    dy = np.diff(y)
    zmid = 0.5 * (z[1:] + z[:-1])
    local = gap_nm * (1.0 - zmid)
    vals = E_flat(material, local)
    return float(np.sum(dy * vals) / profile.lod / E_flat(material, gap_nm))


def abs_ceiling(material: str, s_floor_nm: float = 5.0) -> float:
    """|E/A| ceiling in ABSOLUTE terms -- INDEPENDENT of the mean gap d.

    s_min >= s_floor and |E_flat,m| decreases with gap, so every family
    ceiling collapses to |E_flat,m(s_floor)| no matter which mean gap is
    chosen. Raising d inflates eta only by weakening its denominator, it
    does not buy more negative energy.
    """
    return E_flat(material, s_floor_nm)


def _iter_measured():
    """(label, material, gap_nm, hod, eta) over EVERY measured row we hold:
    the canonical sweep rows plus every successful CMA-ES eval."""
    canon = json.loads(
        (ROOT / "data/t1_surrogate/canonical-rows.json").read_text())
    for r in canon["corrugated_rows"]:
        if not r.get("eta") or not r.get("hod"):
            continue
        if r.get("qc_status") not in ("ok", "QC_FLAG"):
            continue
        yield (r["run_id"], r["material"], float(r["gap_nm"]),
               float(r["hod"]), float(r["eta"]))
    for run in ("run-001", "run-002"):
        path = ROOT / "data/t1_cmaes" / run / "evals.jsonl"
        if not path.exists():
            continue
        for ln in path.read_text().splitlines():
            if not ln.strip():
                continue
            rec = json.loads(ln)
            if "meta" in rec or rec.get("status") not in ("ok", "QC_FLAG"):
                continue
            params = rec.get("params") or {}
            if "hod" not in params or "eta" not in rec:
                continue
            # CMA-ES coordinate is fixed: Au, 50 nm mean gap, lam/d = 1
            yield (f"{run}:{rec.get('config_hash')}", "Au", 50.0,
                   float(params["hod"]), float(rec["eta"]))


def check_rows() -> int:
    """G-CA gate over every measured row (sweeps + CMA-ES evals)."""
    bad, n, worst = [], 0, (0.0, "")
    for label, mat, d, hod, eta in _iter_measured():
        try:
            emax = eta_max(d, hod, mat)
        except ValueError:
            continue
        frac = eta / emax
        n += 1
        if frac > worst[0]:
            worst = (frac, label)
        if frac > 1.0:
            bad.append((label, eta, emax))
    print(f"G-CA gate: {n} rows checked, {len(bad)} above the ceiling")
    print(f"  worst    : {worst[1]} at {worst[0]:.1%} of eta_max")
    for rid, e, m in bad:
        print(f"  VIOLATION: {rid} eta={e:.3f} > eta_max={m:.3f}  (BUG, not a result)")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="gate data/t1_surrogate/canonical-rows.json")
    args = ap.parse_args()
    if args.check:
        return check_rows()

    print("rho_m(s) = |E_flat,m(s)| / |E_PEC(s)|")
    print(f"{'s nm':>8} {'Au':>8} {'Si':>8} {'SiO2':>8}")
    for s in (5.0, 5.146143, 6.0, 10.0, 25.0, 50.0, 100.0):
        print(f"{s:8.3f} {rho('Au', s):8.4f} {rho('Si', s):8.4f} {rho('SiO2', s):8.4f}")

    print("\neta_max at the 5 nm fab floor (s_min = 5 nm):")
    print(f"{'d nm':>6} {'PEC (d/s)^3':>12} {'Au':>9} {'Si':>9} {'SiO2':>9}")
    for d in (10, 15, 20, 25, 50, 75, 100):
        print(f"{d:6g} {(d / 5.0) ** 3:12.1f} "
              f"{eta_max(d, 2 * (1 - 5.0 / d), 'Au'):9.1f} "
              f"{eta_max(d, 2 * (1 - 5.0 / d), 'Si'):9.1f} "
              f"{eta_max(d, 2 * (1 - 5.0 / d), 'SiO2'):9.1f}")

    print("\nABSOLUTE ceiling |E_flat,m(5 nm)| -- independent of the mean gap d:")
    for m in ("Au", "Si", "SiO2"):
        print(f"  {m:>5}: {abs_ceiling(m):.4e} J/m2  "
              f"({abs_ceiling(m) / abs(pec(5e-9)):.4f} of PEC)")
    print(f"  {'PEC':>5}: {abs(pec(5e-9)):.4e} J/m2  "
          "(any passive nonmagnetic material)")

    hod = 1.79415427644803
    print(f"\nCMA-ES run-001 champion: d=50 nm, hod={hod}, Au")
    print(f"  s_min   = {s_min_nm(50.0, hod):.6f} nm")
    print(f"  eta_max = {eta_max(50.0, hod, 'Au'):.3f}")
    for eta in (84.541, 76.564):
        print(f"  eta={eta:7.3f} -> {eta / eta_max(50.0, hod, 'Au'):.1%} of ceiling")
    print()
    return check_rows()


if __name__ == "__main__":
    raise SystemExit(main())
