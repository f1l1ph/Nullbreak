#!/usr/bin/env python3
"""Volumetric NEC/WEC/DEC grid audit of a T1 floor-cell volumetric artifact.

WHAT THIS IS
------------
Given a `t1_floor_volumetric.py`-style artifact (default: the N8 floor cell,
`data/artifacts/n8/t1_floor_volumetric.json`), reconstruct the full static
Casimir stress tensor T_mu_nu at EVERY grid point of the artifact and evaluate
every pointwise energy condition that the stored fields can support.

F3 FRAMING (read this before reading the output)
------------------------------------------------
Local negative energy density is the PHYSICS of this project, not a bug.  A
Casimir gap is REQUIRED to have rho < 0 and rho + p_z < 0; if this audit found
zero violations that would falsify the N8 floor, not confirm it.  What this
script hunts is *anomaly*: NaNs, sign inconsistencies, magnitudes that beat the
perfect-mirror (PEC) envelope, broken tracelessness, corrections that INCREASE
|E|, or a NET (matter + field) energy density that goes negative.  Those would
be bugs.  The audit therefore reports:

  * a map of where each EC combination goes negative (expected: everywhere),
    with magnitudes -- this is the deliverable;
  * an anomaly battery A1..A12 whose failure is a bug (exit code 1).

SIGN CONVENTIONS (metric -+++ , T_00 = rho)
-------------------------------------------
* The artifact stores ENERGY DENSITIES AS POSITIVE MAGNITUDES (`u_local`,
  `u_srm`, `u_tun`, `rho_kg_m3`).  The physical energy density is
  rho = -u  (< 0).  Interaction energies per area (`E_local`, `E_add`) ARE
  stored signed and are negative (attractive).
* p_z = T_zz in the gap = -dE/dd with the deep stack frozen (Q-18 machinery,
  `scripts/t1_stress_tensor.py`).  NEGATIVE p_z = tension = attraction.
* p_par = T_xx = T_yy = (rho - p_z)/2, from tracelessness of the free-field EM
  stress in the VACUUM gap (T^mu_mu = 0  =>  rho - 2 p_par - p_z = 0, in this
  signature with rho = T_00 and p_i = T_ii).  For the attractive Casimir gap
  p_par > 0.
* Two attribution conventions for rho, both reported (Q-18 precedent):
    rho_gap  = E/(s)      -- gap-attributed (exact only for PEC; part of the
                             interaction energy really sits in the mirrors)
    rho_cell = E/(s + t)  -- period-cell-averaged; this is the artifact's u
                             convention and the one the 12.64-order record
                             is quoted in.
  p_par is a gap quantity; its cell attribution is p_par * s/(s+t) (Q-18).

Usage
-----
  python scripts/t1_qi_volumetric_audit.py                       # N8 default
  python scripts/t1_qi_volumetric_audit.py <artifact.json>
  python scripts/t1_qi_volumetric_audit.py --json OUT.json       # dump results
  python scripts/t1_qi_volumetric_audit.py --quick               # skip u pins
Exit code: 0 = grid consistent / F3-clean, 1 = anomaly found, 2 = load error.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import HBAR, C, eps_ir, pec  # noqa: E402
import t1_floor_volumetric as n8  # noqa: E402
from t1_stress_tensor import (  # noqa: E402
    lifshitz_P_per_A,
    pec_pressure,
    stack_gap_pressure,
)

NM = 1e-9
DEFAULT_ARTIFACT = ROOT / "data" / "artifacts" / "n8" / "t1_floor_volumetric.json"

RHO_IR = 22560.0          # kg/m^3, bulk iridium
MASS_TARGET = 700.0       # kg/m^3, negative-mass ship target (CLAUDE.md)

# ---- anomaly thresholds (documented, not tuned) --------------------------
TOL_PIN = 1e-6            # stored vs recomputed u
TOL_TRACE = 1e-12         # relative tracelessness residual
TOL_SELF = 1e-9           # artifact internal ratio consistency
ETA_BAND = (1.5, 3.05)    # p_z/rho: 2 = non-retarded vdW, 3 = PEC retarded


# =========================================================================
# stress tensor at one grid point
# =========================================================================
def stress_at(s_nm: float, t_nm: float, u_pos: float,
              e_local: float | None = None) -> dict:
    """T_mu_nu of the periodic Ir/vacuum stack at (s, t).

    u_pos is the artifact's POSITIVE energy-density magnitude for this point
    (per period cell).  rho is reconstructed with the artifact's own sign
    convention (rho = -u_pos) so the audit grades the ARTIFACT's numbers, not
    a re-derivation; p_z is computed fresh because the artifact stores no
    pressure at all.

    MIXED-CONVENTION WARNING (documented, deliberate).  The artifact's u_pos is
    the FULLY CORRECTED magnitude (local eps -> +SRM -> +tunneling), whereas
    p_z from `stack_gap_pressure` is a LOCAL-eps quantity (Q-18 made the same
    choice: the corrections rescale |E| by <=8% at 0.7 nm and largely cancel in
    ratios).  Therefore `eta` = p_z/rho_gap mixes the two and is inflated by
    exactly the correction factor.  `eta_local`, computed from the local-eps
    energy `e_local`, is the self-consistent anisotropy and is the quantity the
    A5 band gates on.  Both are reported.
    """
    s_m = s_nm * NM
    cell_m = (s_nm + t_nm) * NM

    rho_cell = -u_pos                                  # J/m^3, negative
    E_signed = rho_cell * cell_m                       # J/m^2, negative
    rho_gap = E_signed / s_m                           # gap attribution

    p_z = stack_gap_pressure(s_nm, t_nm)               # J/m^3, negative
    p_par_gap = 0.5 * (rho_gap - p_z)                  # tracelessness
    p_par_cell = p_par_gap * s_nm / (s_nm + t_nm)

    eta = p_z / rho_gap                                # mixed convention

    # self-consistent (all-local-eps) anisotropy + the convention spread
    if e_local is None:
        e_local = n8.e_add(s_nm, t_nm)
    rho_gap_local = e_local / s_m
    eta_local = p_z / rho_gap_local
    corr_factor = rho_gap / rho_gap_local              # <= 1, the SRM+tun cut
    nec_z_gap_local = rho_gap_local + p_z

    # PEC envelope for this gap: a perfect-mirror cavity is the maximum-|E|
    # planar configuration at fixed s (opaque => periods decouple exactly).
    u_pec_gap = abs(pec(s_m)) / s_m
    u_pec_cell = abs(pec(s_m)) / cell_m
    p_z_pec = pec_pressure(s_m)

    # Ford-Roman diagnostic at the light-crossing sampling time tau = 2 s / c.
    # 4-D inertial Lorentzian-sampled Minkowski bound rho_hat >= -3 hbar /
    # (32 pi^2 c^3 tau^4).  NOTE this bound is a statement about the MINKOWSKI
    # vacuum; a static boundary-modified (Casimir) vacuum is not constrained by
    # it at tau -> inf (see report).  The ratio at tau = 2s/c is the standard
    # order-of-magnitude consistency statement, reported as a DIAGNOSTIC.
    # The PEC cavity itself exceeds this bound by the gap-INDEPENDENT factor
    # 512 pi^4 / 2160 = 23.09, which is the calibration: a ratio above 1 is
    # NOT an F3 hit, it is the known fact that a static boundary-modified
    # vacuum is not constrained by the Minkowski inertial QI.  Nothing gates
    # on this quantity.
    tau_fr = 2 * s_m / C
    rho_fr = -3 * HBAR / (32 * math.pi**2 * C**3 * tau_fr**4)
    fr_pec = u_pec_gap / abs(rho_fr)

    out = dict(
        s_nm=s_nm, t_nm=t_nm, cell_nm=s_nm + t_nm,
        u_pos=u_pos, E_signed=E_signed,
        rho_cell=rho_cell, rho_gap=rho_gap,
        p_z=p_z, p_par_gap=p_par_gap, p_par_cell=p_par_cell,
        eta=eta, eta_local=eta_local, e_local=e_local,
        rho_gap_local=rho_gap_local, corr_factor=corr_factor,
        nec_z_gap_local=nec_z_gap_local,
        u_pec_gap=u_pec_gap, u_pec_cell=u_pec_cell,
        frac_of_pec_gap=abs(rho_gap) / u_pec_gap,
        frac_of_pec_cell=abs(rho_cell) / u_pec_cell,
        p_z_over_p_z_pec=p_z / p_z_pec,
        tau_fr_s=tau_fr, rho_fr=rho_fr,
        frac_of_ford_roman=abs(rho_gap) / abs(rho_fr),
        frac_of_ford_roman_pec=fr_pec,
    )
    out["combos"] = combos(out)
    return out


def combos(r: dict) -> dict:
    """Every EC combination computable from the reconstructed T_mu_nu.

    Each entry: value (J/m^3) and satisfied = (value >= 0).
    """
    rg, rc = r["rho_gap"], r["rho_cell"]
    pz, ppg, ppc = r["p_z"], r["p_par_gap"], r["p_par_cell"]

    # net (matter + field) density of the physical cell: the Ir film's rest
    # energy occupies fraction t/(s+t) of the period.
    f_ir = r["t_nm"] / r["cell_nm"]
    rho_matter = f_ir * RHO_IR * C**2
    rho_net = rc + rho_matter

    c = {
        # --- WEC / NEC on the gap attribution -------------------------------
        "WEC_rho_gap":        rg,
        "NEC_z_gap":          rg + pz,
        "NEC_par_gap":        rg + ppg,
        "STRONG_gap":         rg + ppg + pz,          # brief's combination (a)
        "SECtr_gap":          rg + 2 * ppg + pz,      # identity: == 2 rho_gap
        "DEC_z_gap":          rg - abs(pz),
        "DEC_par_gap":        rg - abs(ppg),
        # --- same on the cell (record) attribution --------------------------
        "WEC_rho_cell":       rc,
        "NEC_z_cell":         rc + pz,
        "NEC_par_cell":       rc + ppc,
        "STRONG_cell":        rc + ppc + pz,
        "SECtr_cell":         rc + 2 * ppc + pz,
        # --- integrated / net: matter included ------------------------------
        "NET_WEC_cell":       rho_net,
        "NET_NEC_z_cell":     rho_net + pz,
    }
    return {k: dict(value=v, satisfied=bool(v >= 0.0)) for k, v in c.items()}


# =========================================================================
# artifact loading + schema report
# =========================================================================
def load(path: Path) -> dict:
    d = json.loads(path.read_text())
    return d


def schema_report(d: dict) -> list[str]:
    L = []
    L.append(f"spec              : {d.get('spec', '<none>')}")
    L.append(f"run_date          : {d.get('run_date', '<none>')}")
    L.append(f"check_pass        : {d.get('check_pass', '<none>')}")
    L.append(f"top-level keys    : {sorted(d.keys())}")
    rows = d["table"]["rows"]
    L.append(f"table.rows        : {len(rows)} points, fields {sorted(rows[0])}")
    svals = sorted({r["s_nm"] for r in rows})
    L.append(f"grid axis s_nm    : {svals}")
    for s in svals:
        ts = sorted(r["t_nm"] for r in rows if r["s_nm"] == s)
        L.append(f"  t_nm @ s={s:<5g}: {len(ts)} pts  {ts[0]} .. {ts[-1]}")
    L.append(f"table.t_star keys : {sorted(d['table']['t_star'])}")
    L.append(f"record keys       : {sorted(d['record'])}")
    L.append(f"knee.rows         : {len(d['knee']['rows'])} pts, fields "
             f"{sorted(d['knee']['rows'][0])}")
    L.append(f"proximity         : {len(d['proximity'])} pts, fields "
             f"{sorted(d['proximity'][0])}")
    L.append("NO pressure / p_par / p_z / T_munu component is stored anywhere "
             "in this artifact; the grid is (s, t) design space, NOT a radial "
             "grid. p_z is recomputed here (Q-18 machinery).")
    return L


def grid_points(d: dict) -> list[dict]:
    """Every audit point: (s, t, u_pos, label). u_pos = fully corrected u."""
    pts = []
    for r in d["table"]["rows"]:
        # u_tun is the fully corrected magnitude (local -> +SRM -> +tunneling)
        pts.append(dict(s_nm=r["s_nm"], t_nm=r["t_nm"], u_pos=r["u_tun"],
                        label="table", src=r))
    for key, ts in d["table"]["t_star"].items():
        pts.append(dict(s_nm=float(key), t_nm=ts["t_star_corrected_nm"],
                        u_pos=ts["u_corrected"], label="t_star", src=ts))
    for key in ("a_buildable", "b_litho", "c_physics_floor"):
        rec = d["record"][key]
        pts.append(dict(s_nm=rec["s_nm"], t_nm=rec["t_nm"],
                        u_pos=rec["u_J_m3"], label=f"record/{key}", src=rec))
    for r in d["proximity"]:
        pts.append(dict(s_nm=r["s_nm"], t_nm=r["t_nm"],
                        u_pos=abs(r["E_periodic"]) / ((r["s_nm"] + r["t_nm"]) * NM),
                        label="proximity", src=r))
    return pts


# =========================================================================
# anomaly battery
# =========================================================================
def audit(d: dict, quick: bool = False
          ) -> tuple[list[dict], list[str], dict, list[str]]:
    anomalies: list[str] = []
    notes: list[str] = []
    pts = grid_points(d)
    results = []

    for p in pts:
        r = stress_at(p["s_nm"], p["t_nm"], p["u_pos"])
        r["label"] = p["label"]
        results.append(r)

    # ---- A1 non-finite anywhere ----------------------------------------
    for r in results:
        vals = [r[k] for k in ("rho_cell", "rho_gap", "p_z", "p_par_gap",
                               "p_par_cell", "eta")]
        vals += [c["value"] for c in r["combos"].values()]
        if not all(np.isfinite(v) for v in vals):
            anomalies.append(f"A1 non-finite at s={r['s_nm']} t={r['t_nm']} "
                             f"({r['label']})")

    # ---- A3 p_z sign: must be tension (negative) -----------------------
    bad = [r for r in results if r["p_z"] >= 0]
    if bad:
        anomalies.append(f"A3 repulsive p_z (>=0) at {len(bad)} points, first "
                         f"s={bad[0]['s_nm']} t={bad[0]['t_nm']} "
                         f"p_z={bad[0]['p_z']:.4e}")

    # ---- A4 p_par sign: must be positive (Q-18/Q-37 record) ------------
    bad = [r for r in results if r["p_par_gap"] <= 0]
    if bad:
        anomalies.append(f"A4 p_par <= 0 at {len(bad)} points, first "
                         f"s={bad[0]['s_nm']} t={bad[0]['t_nm']} "
                         f"p_par={bad[0]['p_par_gap']:.4e}")

    # ---- A5 eta band (gated on the SELF-CONSISTENT local-eps eta) -------
    bad = [r for r in results
           if not (ETA_BAND[0] <= r["eta_local"] <= ETA_BAND[1])]
    if bad:
        anomalies.append(
            f"A5 eta_local outside {ETA_BAND} at {len(bad)} points, worst "
            f"eta_local="
            f"{max(bad, key=lambda r: abs(r['eta_local'] - 2.5))['eta_local']:.4f}")

    # ---- A6 PEC envelope: no real stack may beat perfect mirrors --------
    bad = [r for r in results if r["frac_of_pec_gap"] > 1.0]
    if bad:
        anomalies.append(f"A6 |rho_gap| exceeds PEC envelope at {len(bad)} "
                         f"points (F3): first s={bad[0]['s_nm']} "
                         f"ratio={bad[0]['frac_of_pec_gap']:.4f}")

    # ---- A7 tracelessness identity -------------------------------------
    worst = 0.0
    for r in results:
        resid = abs(r["rho_gap"] - 2 * r["p_par_gap"] - r["p_z"])
        rel = resid / abs(r["rho_gap"])
        worst = max(worst, rel)
    if worst > TOL_TRACE:
        anomalies.append(f"A7 tracelessness residual {worst:.2e} > {TOL_TRACE:g}")
    notes.append(f"A7 worst relative tracelessness residual: {worst:.2e}")

    # ---- A8 NET (matter + field) WEC must hold -------------------------
    bad = [r for r in results if r["combos"]["NET_WEC_cell"]["value"] < 0]
    if bad:
        anomalies.append(f"A8 NET_WEC_cell < 0 at {len(bad)} points -- the "
                         f"cell would carry net negative mass (F3)")

    # ---- A9 artifact internal ratio consistency ------------------------
    worst_self = 0.0
    for r in d["table"]["rows"]:
        checks = [
            (r["u_srm"] / r["u_local"], r["srm_ratio"]),
            (r["u_tun"] / r["u_srm"], r["supp_tun"]),
            (r["u_tun"] / C**2, r["rho_kg_m3"]),
        ]
        for a, b in checks:
            worst_self = max(worst_self, abs(a / b - 1))
    if worst_self > TOL_SELF:
        anomalies.append(f"A9 artifact self-consistency {worst_self:.2e} > "
                         f"{TOL_SELF:g}")
    notes.append(f"A9 worst artifact internal ratio deviation: {worst_self:.2e}")

    # ---- A10 corrections must SUPPRESS |E| (F3 direction gate) ---------
    bad = [r for r in d["table"]["rows"]
           if not (r["u_local"] >= r["u_srm"] >= r["u_tun"])]
    if bad:
        anomalies.append(f"A10 correction chain does not suppress |E| at "
                         f"{len(bad)} rows (F3): first s={bad[0]['s_nm']} "
                         f"t={bad[0]['t_nm']}")
    bad = [r for r in d["table"]["rows"] if r["supp_tun"] > 1.0]
    if bad:
        anomalies.append(f"A10b supp_tun > 1 at {len(bad)} rows (F3)")

    # ---- A11 film translucency phi must be < 1 -------------------------
    bad = [r for r in d["table"]["rows"] if r["phi"] > 1.0]
    if bad:
        anomalies.append(f"A11 phi > 1 at {len(bad)} rows -- a finite film "
                         f"out-performing bulk (F3)")

    # ---- A2 stored vs recomputed u (record pins) -----------------------
    pins = []
    if not quick:
        rec = d["record"]["c_physics_floor"]
        u, _, _ = n8.u_of(rec["s_nm"], rec["t_nm"], tun="worst", srm=True)
        pins.append(("record/c_physics_floor u_J_m3", u, rec["u_J_m3"]))
        rb = d["record"]["b_litho"]
        u, _, _ = n8.u_of(rb["s_nm"], rb["t_nm"], tun=None, srm=True)
        pins.append(("record/b_litho u_J_m3", u, rb["u_J_m3"]))
        # grid-wide local-eps pin: every table row's stored E_local must equal
        # a fresh n8.e_add call (free -- e_local is already computed above).
        worst_row, worst_dev = d["table"]["rows"][0], 0.0
        tbl = [r for r in results if r["label"] == "table"]
        assert len(tbl) == len(d["table"]["rows"])
        for r, res in zip(d["table"]["rows"], tbl):
            dev = abs(res["e_local"] / r["E_local"] - 1)
            if dev > worst_dev:
                worst_dev, worst_row = dev, r
        pins.append(("E_local, worst of all 72 table rows "
                     f"(s={worst_row['s_nm']},t={worst_row['t_nm']})",
                     1.0 + worst_dev, 1.0))
        notes.append(f"A2 grid-wide E_local pin: worst deviation over all "
                     f"{len(d['table']['rows'])} table rows = {worst_dev:.2e}")
        # u_local = |E_local| / cell, sampled
        for r in d["table"]["rows"][::17]:
            pins.append((f"u_local({r['s_nm']},{r['t_nm']})",
                         abs(r["E_local"]) / ((r["s_nm"] + r["t_nm"]) * NM),
                         r["u_local"]))
        # orders-to-700 pin
        rho = rec["rho_kg_m3"]
        pins.append(("record/c orders_to_700", math.log10(MASS_TARGET / rho),
                     rec["orders_to_700"]))
        # A2b cross-pin: p_z against the COMMITTED Q-18 stress-tensor artifact.
        # This is the only independent check that our pressure reconstruction
        # matches the frozen repo record.
        q18 = ROOT / "data" / "t2_demand" / "t1_stress_tensor.json"
        if q18.exists():
            ref = json.loads(q18.read_text())
            for row in ref["stack"]:
                got = stack_gap_pressure(row["s_nm"], row["t_nm"])
                pins.append((f"Q-18 p_z_gap({row['s_nm']},{row['t_nm']})",
                             got, row["p_z_gap"]))
            for row in ref["pair"]:
                got = lifshitz_P_per_A(row["s_nm"] * NM, eps_ir)
                pins.append((f"Q-18 pair p_z({row['s_nm']})", got, row["p_z"]))
        else:
            notes.append("A2b SKIPPED: no committed Q-18 stress-tensor "
                         f"artifact at {q18}")
        for name, got, ref in pins:
            dev = abs(got / ref - 1)
            if dev > TOL_PIN:
                anomalies.append(f"A2 pin {name}: {got:.9e} vs {ref:.9e} "
                                 f"(dev {dev:.2e} > {TOL_PIN:g})")

    # ---- derived summary ------------------------------------------------
    summary = summarize(results)
    summary["pins"] = [dict(name=n, got=g, ref=r, dev=abs(g / r - 1))
                       for n, g, r in pins]
    return results, anomalies, summary, notes


def summarize(results: list[dict]) -> dict:
    keys = list(results[0]["combos"].keys())
    out = {"n_points": len(results), "combinations": {}}
    for k in keys:
        vals = np.array([r["combos"][k]["value"] for r in results])
        neg = vals < 0
        i_worst = int(np.argmin(vals))
        out["combinations"][k] = dict(
            n_violating=int(neg.sum()), n_points=len(vals),
            min_value=float(vals.min()), max_value=float(vals.max()),
            worst_at=dict(s_nm=results[i_worst]["s_nm"],
                          t_nm=results[i_worst]["t_nm"],
                          label=results[i_worst]["label"]),
        )
    etas = np.array([r["eta"] for r in results])
    out["eta"] = dict(min=float(etas.min()), max=float(etas.max()),
                      mean=float(etas.mean()))
    el = np.array([r["eta_local"] for r in results])
    out["eta_local"] = dict(min=float(el.min()), max=float(el.max()),
                            mean=float(el.mean()))
    cf = np.array([r["corr_factor"] for r in results])
    out["corr_factor"] = dict(min=float(cf.min()), max=float(cf.max()))
    # convention spread on the headline combination
    sp = np.array([abs(r["nec_z_gap_local"]
                       / r["combos"]["NEC_z_gap"]["value"] - 1)
                   for r in results])
    out["nec_z_convention_spread"] = dict(min=float(sp.min()),
                                          max=float(sp.max()))
    fp = np.array([r["frac_of_pec_gap"] for r in results])
    out["frac_of_pec_gap"] = dict(min=float(fp.min()), max=float(fp.max()))
    ff = np.array([r["frac_of_ford_roman"] for r in results])
    out["frac_of_ford_roman"] = dict(min=float(ff.min()), max=float(ff.max()))
    fp2 = np.array([r["frac_of_ford_roman_pec"] for r in results])
    out["frac_of_ford_roman_pec"] = dict(min=float(fp2.min()),
                                         max=float(fp2.max()))
    # per-gap deepest violation, for the location map
    out["per_gap"] = {}
    for s in sorted({r["s_nm"] for r in results}):
        sub = [r for r in results if r["s_nm"] == s]
        blk = {}
        for k in ("WEC_rho_cell", "NEC_z_cell", "NEC_par_cell",
                  "STRONG_cell"):
            i = int(np.argmin([r["combos"][k]["value"] for r in sub]))
            blk[k] = dict(min_value=sub[i]["combos"][k]["value"],
                          t_nm=sub[i]["t_nm"], label=sub[i]["label"])
        etas = [r["eta_local"] for r in sub]
        blk["eta_range"] = [float(min(etas)), float(max(etas))]
        blk["n_points"] = len(sub)
        out["per_gap"][str(s)] = blk
    return out


# =========================================================================
# printing
# =========================================================================
def print_report(d: dict, results: list[dict], anomalies: list[str],
                 summary: dict, notes: list[str], path: Path) -> None:
    print("=" * 78)
    print("T1 VOLUMETRIC NEC/WEC/DEC GRID AUDIT")
    print(f"artifact: {path}")
    print("=" * 78)
    print("\n-- ARTIFACT SCHEMA " + "-" * 58)
    for line in schema_report(d):
        print("  " + line)

    print("\n-- SIGN CONVENTIONS " + "-" * 57)
    print("  metric -+++, T_00 = rho.  Artifact stores POSITIVE magnitudes u;")
    print("  rho = -u < 0.  p_z = -dE/dd (negative = tension/attraction).")
    print("  p_par = (rho - p_z)/2 from EM tracelessness in the vacuum gap.")
    print("  gap attribution rho_gap = E/s ; cell attribution rho_cell=E/(s+t)")
    print("  (the record's 12.64-order convention).  p_par_cell = "
          "p_par_gap*s/(s+t).")

    print("\n-- POINTWISE ENERGY-CONDITION SUMMARY " + "-" * 39)
    print(f"  {len(results)} grid points audited "
          f"(table + t_star + record + proximity)")
    print(f"  {'combination':<18} {'violating':>12} {'min (J/m^3)':>14} "
          f"{'max (J/m^3)':>14}  worst point")
    for k, v in summary["combinations"].items():
        w = v["worst_at"]
        print(f"  {k:<18} {v['n_violating']:>5}/{v['n_points']:<6} "
              f"{v['min_value']:>14.4e} {v['max_value']:>14.4e}  "
              f"s={w['s_nm']:g} t={w['t_nm']:.4g} [{w['label']}]")

    print("\n-- ANISOTROPY / ENVELOPE DIAGNOSTICS " + "-" * 40)
    e, el = summary["eta"], summary["eta_local"]
    cf, sp = summary["corr_factor"], summary["nec_z_convention_spread"]
    print(f"  eta_local (self-consistent, all local eps)  : "
          f"[{el['min']:.4f}, {el['max']:.4f}] mean {el['mean']:.4f}  "
          f"<-- A5 gates on this")
    print(f"  eta (artifact corrected rho / local p_z)    : "
          f"[{e['min']:.4f}, {e['max']:.4f}] mean {e['mean']:.4f}  "
          f"(mixed convention, inflated)")
    print(f"      2 = non-retarded vdW limit, 3 = PEC retarded limit")
    print(f"  correction factor rho_corrected/rho_local   : "
          f"[{cf['min']:.4f}, {cf['max']:.4f}]  (SRM + tunneling, <= 1)")
    print(f"  NEC_z convention spread (local vs corrected): "
          f"[{sp['min']:.2%}, {sp['max']:.2%}]")
    p = summary["frac_of_pec_gap"]
    print(f"  |rho_gap| / u_PEC(s)              : "
          f"[{p['min']:.4e}, {p['max']:.4e}]  (must be < 1)")
    f = summary["frac_of_ford_roman"]
    fpec = summary["frac_of_ford_roman_pec"]
    print(f"  |rho_gap| / |rho_FordRoman(2s/c)| : "
          f"[{f['min']:.4f}, {f['max']:.4f}]  (DIAGNOSTIC, NOT a gate)")
    print(f"    same ratio for a PEC cavity     : "
          f"[{fpec['min']:.4f}, {fpec['max']:.4f}]  "
          f"= 512 pi^4/2160, gap-independent")
    print("    => a ratio > 1 is NOT an F3 hit: the ideal Casimir cavity "
          "exceeds the")
    print("       Minkowski inertial QI at tau=2s/c by 23.1x at every gap. "
          "The valid")
    print("       magnitude bound is the PEC envelope above, and every point "
          "obeys it.")

    print("\n-- VIOLATION MAP BY GAP (cell attribution, J/m^3) " + "-" * 27)
    print(f"  {'s(nm)':>6} {'n':>4} {'min WEC rho':>13} {'min NEC_z':>13} "
          f"{'min NEC_par':>13} {'min STRONG':>13} {'eta_local rng':>16}")
    for s, blk in summary["per_gap"].items():
        er = blk["eta_range"]
        print(f"  {float(s):>6g} {blk['n_points']:>4} "
              f"{blk['WEC_rho_cell']['min_value']:>13.4e} "
              f"{blk['NEC_z_cell']['min_value']:>13.4e} "
              f"{blk['NEC_par_cell']['min_value']:>13.4e} "
              f"{blk['STRONG_cell']['min_value']:>13.4e} "
              f"  [{er[0]:.3f}, {er[1]:.3f}]")
    print("  (DEC_z == NEC_z identically: rho<0 and p_z<0 => rho-|p_z| "
          "= rho+p_z)")

    print("\n-- RECORD-POINT DETAIL " + "-" * 54)
    hdr = (f"  {'label':<24} {'s':>5} {'t':>7} {'rho_cell':>12} {'p_z':>12} "
           f"{'p_par_cell':>12} {'eta':>6} {'rho+p_z':>12}")
    print(hdr)
    for r in results:
        if not r["label"].startswith("record"):
            continue
        print(f"  {r['label']:<24} {r['s_nm']:>5g} {r['t_nm']:>7.4f} "
              f"{r['rho_cell']:>12.4e} {r['p_z']:>12.4e} "
              f"{r['p_par_cell']:>12.4e} {r['eta']:>6.3f} "
              f"{r['combos']['NEC_z_cell']['value']:>12.4e}")

    # net vs component
    rec = [r for r in results if r["label"] == "record/c_physics_floor"][0]
    net = rec["combos"]["NET_WEC_cell"]["value"]
    print(f"\n  component-not-net check at the floor cell:")
    print(f"    field-only  rho_cell        = {rec['rho_cell']:.6e} J/m^3")
    print(f"    + Ir film rest energy       = "
          f"{net - rec['rho_cell']:.6e} J/m^3")
    print(f"    NET rho_cell                = {net:.6e} J/m^3  (POSITIVE)")
    print(f"    matter/|field| ratio        = "
          f"{(net - rec['rho_cell']) / abs(rec['rho_cell']):.4e} = "
          f"{math.log10((net - rec['rho_cell']) / abs(rec['rho_cell'])):.2f} "
          f"orders")

    print("\n-- PIN BATTERY (stored vs recomputed) " + "-" * 39)
    if summary["pins"]:
        for p in summary["pins"]:
            flag = "PASS" if p["dev"] <= TOL_PIN else "FAIL"
            print(f"  {flag} {p['name']:<34} {p['got']:.9e} vs "
                  f"{p['ref']:.9e}  dev {p['dev']:.2e}")
    else:
        print("  (skipped: --quick)")

    print("\n-- NOTES " + "-" * 68)
    for n in notes:
        print("  " + n)

    print("\n-- VERDICT " + "-" * 66)
    if anomalies:
        print(f"  ANOMALIES: {len(anomalies)}")
        for a in anomalies:
            print("   ! " + a)
    else:
        print("  F3-CLEAN. Every EC violation found is the EXPECTED Casimir")
        print("  local negative energy: correct sign, sub-PEC magnitude,")
        print("  traceless stress, corrections suppressing |E|, and a NET")
        print("  (matter + field) energy density that stays positive.")
        print("  No anomaly. Nothing here is a QI violation.")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("artifact", nargs="?", default=str(DEFAULT_ARTIFACT))
    ap.add_argument("--json", default=None, help="dump full results to JSON")
    ap.add_argument("--quick", action="store_true",
                    help="skip the recompute pin battery (A2)")
    args = ap.parse_args()

    path = Path(args.artifact)
    try:
        d = load(path)
    except Exception as exc:                                # noqa: BLE001
        print(f"could not load {path}: {exc}", file=sys.stderr)
        return 2
    for k in ("table", "record"):
        if k not in d:
            print(f"artifact lacks required key '{k}' -- not a "
                  f"t1_floor_volumetric artifact", file=sys.stderr)
            return 2

    results, anomalies, summary, notes = audit(d, quick=args.quick)
    print_report(d, results, anomalies, summary, notes, path)

    if args.json:
        out = Path(args.json)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(dict(
            artifact=str(path), summary=summary, anomalies=anomalies,
            conventions={
                "rho": "rho = -u (artifact stores positive magnitudes)",
                "p_z": "T_zz in gap = -dE/dd, frozen deep stack; negative=tension",
                "p_par": "(rho_gap - p_z)/2 from EM tracelessness in the gap",
                "attributions": "rho_gap = E/s ; rho_cell = E/(s+t) (record)",
            },
            points=results), indent=1, default=float))
        print(f"\nwrote {out}")
    return 1 if anomalies else 0


if __name__ == "__main__":
    raise SystemExit(main())
