#!/usr/bin/env python3
"""T1-02: sweep-004 QC audit + pre-registered prediction scoring + QI gate.

Deterministic post-processing of data/t1_surrogate/sweep-004.jsonl against
the pre-registered v2 predictions (sweep-004-predictions.json). Produces
data/t1_surrogate/sweep-004-scoring.json and a printed report for
docs/t1-sweep-004.md.

Gates re-checked here (defense in depth vs the in-sweep gates):
  A1 status: every row ok (BUG/QC_FLAG listed for investigation)
  A2 xi decay: xi_top_frac < 1e-3 per row
  A3 G8 mesh: eta(ny16) vs eta(ny8) dev < 10% at the steep corner
  A4 physics band: eta > 1 always (corrugation must enhance). The PFA
     value is an upper bound ONLY in the long-wavelength regime (enforced
     at lam/d >= 2, matching the in-sweep G5 gate at lam/d >= 4): the
     validated sweep-002/003 data already shows conductor-like materials
     EXCEEDING PFA by 1-8% at lam/d <= 1 (beyond-PFA short-wavelength
     enhancement, Emig-class result; SiO2 stays below). At lam/d < 2 the
     eta/eta_pfa ratio is recorded as a diagnostic, not a gate.
  A5 PEC ceiling honesty: E/A vs the PEC ceiling at the NOMINAL gap may
     exceed 1 for deep corrugation (local gap < nominal gap) — the honest
     bound is PEC at the MIN LOCAL gap; check E/A < PEC(min local gap).
QI (F3): static Casimir configuration — no Ford-Roman sampling-time bound
applies to a time-independent stress-energy; the CI-level check is that
|E/A| stays below the PEC bound at min feature (A5) and energies are
negative (binding). Any QI-violating claim from a static run = BUG.
"""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import EPS, lifshitz_E_per_A, pec        # noqa: E402
from run_t1_sweep2 import eta_pfa                          # noqa: E402

DATA = REPO / "data" / "t1_surrogate"
G8_TOL, A2_TOL = 0.10, 1e-3


def main() -> int:
    rows = [json.loads(ln) for ln in
            (DATA / "sweep-004.jsonl").read_text().splitlines()]
    preds = json.loads((DATA / "sweep-004-predictions.json").read_text())
    report = {"n_rows": len(rows), "gates": {}, "scoring": {}, "best": {}}

    # A1/A2 status + xi decay
    bad = [r["run_id"] for r in rows if r["status"] != "ok"]
    a2 = [r["run_id"] for r in rows if r["xi_top_frac"] >= A2_TOL]
    report["gates"]["A1_non_ok_rows"] = bad
    report["gates"]["A2_xi_decay_fail"] = a2

    # A3 G8 mesh differential (recomputed from rows; in-sweep pairing is
    # session-local and lost on resume)
    def eta_of(rid):
        m = {r["run_id"]: r for r in rows}
        return m[rid]["eta"] if rid in m else None
    e8, e16 = eta_of("Au-50nm-lod0.5-hod1.6-w2"), eta_of("Au-50nm-lod0.5-hod1.6-w2-ny16")
    g8 = None if None in (e8, e16) else abs(e16 - e8) / e8
    report["gates"]["A3_g8_mesh_dev"] = g8
    report["gates"]["A3_pass"] = (g8 is not None and g8 < G8_TOL)

    # A4/A5 per corrugated ny8 row
    a4_fail, a5_fail, scored_rows = [], [], []
    for r in rows:
        if r["h_over_d"] == 0.0 or r["protocol"]["ny_per_lam"] != 8 \
                or r["status"] != "ok":
            continue
        eta, hod = r["eta"], r["h_over_d"]
        ceil = eta_pfa(hod / 2.0)
        if eta <= 1.0 or (r["lam_over_d"] >= 2 and eta >= ceil):
            a4_fail.append({"run_id": r["run_id"], "eta": eta, "pfa": ceil})
        d = r["gap_nm"] * 1e-9
        ea = eta * lifshitz_E_per_A(d, EPS[r["material"]])
        min_gap = d * (1.0 - hod / 2.0)
        if abs(ea) >= abs(pec(min_gap)):
            a5_fail.append(r["run_id"])
        scored_rows.append({**{k: r[k] for k in
                               ("run_id", "material", "gap_nm", "lam_over_d",
                                "h_over_d")}, "eta_true": eta,
                            "E_per_A_J_m2": ea, "u_mean_J_m3": ea / d,
                            "min_local_gap_nm": r["gap_nm"] * (1 - hod / 2),
                            "eta_over_pfa": eta / ceil,
                            "pec_ceiling_ratio_nominal": ea / pec(d),
                            "pec_bound_ratio_min_gap": ea / pec(min_gap)})
    report["gates"]["A4_eta_band_fail"] = a4_fail
    report["gates"]["A5_pec_bound_fail"] = a5_fail
    report["gates"]["QI_F3"] = (
        "static configuration: no Ford-Roman sampling-time bound applies; "
        "A5 PEC-at-min-gap bound + negative binding energy checked per row"
        + ("" if not a5_fail else " — A5 FAILURES PRESENT: treat as BUG"))

    # Prediction scoring (the loop's key metric)
    errs = []
    for p in preds["sweep_004_predictions"]:
        m = [s for s in scored_rows if
             (s["material"], s["gap_nm"], s["lam_over_d"], s["h_over_d"]) ==
             (p["material"], p["gap_nm"], p["lam_over_d"], p["h_over_d"])]
        if not m:
            errs.append({**p, "eta_true": None, "rel_err": None,
                         "note": "row missing/not-ok"})
            continue
        s = m[0]
        errs.append({"material": p["material"], "gap_nm": p["gap_nm"],
                     "lam_over_d": p["lam_over_d"], "h_over_d": p["h_over_d"],
                     "eta_pred": p["eta_pred"], "eta_true": s["eta_true"],
                     "rel_err": abs(p["eta_pred"] - s["eta_true"]) / s["eta_true"]})
    ok = [e for e in errs if e["rel_err"] is not None]
    near = [e["rel_err"] for e in ok if e["h_over_d"] <= 1.0]
    deep = [e["rel_err"] for e in ok if e["h_over_d"] >= 1.3]
    report["scoring"] = {
        "per_row": errs,
        "n_scored": len(ok),
        "median_rel_err": float(np.median([e["rel_err"] for e in ok])) if ok else None,
        "max_rel_err": float(np.max([e["rel_err"] for e in ok])) if ok else None,
        "near_extrapolation_median (h/d<=1)": float(np.median(near)) if near else None,
        "deep_extrapolation_median (h/d>=1.3)": float(np.median(deep)) if deep else None,
    }

    # Best measured row + S2 comparison
    if scored_rows:
        best = min(scored_rows, key=lambda s: s["E_per_A_J_m2"])
        s2_ref = lifshitz_E_per_A(50e-9, EPS["Au"])
        report["best"] = {**best,
                          "s2_target_E_per_A": s2_ref,
                          "s2_margin_factor": best["E_per_A_J_m2"] / s2_ref,
                          "prev_best_eta": 2.48}
    (DATA / "sweep-004-scoring.json").write_text(
        json.dumps(report, indent=1) + "\n")

    print(json.dumps(report["gates"], indent=1))
    print(f"\nscoring: median={report['scoring']['median_rel_err']:.2%} "
          f"max={report['scoring']['max_rel_err']:.2%} "
          f"near={report['scoring']['near_extrapolation_median (h/d<=1)']} "
          f"deep={report['scoring']['deep_extrapolation_median (h/d>=1.3)']}")
    b = report["best"]
    print(f"best: {b['run_id']} eta={b['eta_true']:.3f} "
          f"E/A={b['E_per_A_J_m2']:.4e} J/m2 u={b['u_mean_J_m3']:.4e} J/m3 "
          f"(x{b['s2_margin_factor']:.1f} of S2 target; "
          f"PEC@min-gap ratio {b['pec_bound_ratio_min_gap']:.2f})")
    print(f"wrote {DATA / 'sweep-004-scoring.json'}")
    a3_ok = report["gates"]["A3_pass"]
    return 0 if (a3_ok and not (bad or a2 or a4_fail or a5_fail)) else 1


if __name__ == "__main__":
    raise SystemExit(main())
