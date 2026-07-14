#!/usr/bin/env python3
"""T1-09a: sweep-006 QC audit + pre-registered prediction scoring + QI gate.

Reads sweep-006.jsonl and sweep-006-predictions.json, runs gates A1-A5,
scores the 7 pre-registered point predictions (eta_pred_at_this_ny),
and evaluates the sweep's named hypotheses (L1 gap-form discrimination,
material universality of the gap ratio, champion convergence,
mesh-shift transfer, separability).
"""
import json, sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import EPS, lifshitz_E_per_A, pec
from run_t1_sweep2 import eta_pfa

DATA = REPO / "data" / "t1_surrogate"
A2_TOL = 1e-3

def load():
    raw = [json.loads(ln) for ln in
           (DATA / "sweep-006.jsonl").read_text().splitlines()
           if ln.strip() and not ln.strip().startswith("SWEEP-006")]
    preds = json.loads((DATA / "sweep-006-predictions.json").read_text())
    return raw, preds

def main():
    rows, preds = load()
    report = {"n_rows": len(rows), "date": "2026-07-14",
              "data_file": "sweep-006.jsonl", "gates": {}, "scoring": {},
              "hypotheses": {}, "best": {}}

    # A1: status. G8-pair QC_FLAGs are BENIGN on the finer row (standing
    # rule from the sweep-005 audit): the flag indicts the mesh-soft ny8
    # partner; the runner pre-annotated these g8_expected_transition.
    def g8_flag(r):
        return (r.get("status") == "QC_FLAG"
                and str(r.get("bug", "")).startswith("G8:"))
    bad = [r["run_id"] for r in rows
           if r.get("status", "ok") != "ok" and not g8_flag(r)]
    qc_flag = [r["run_id"] for r in rows if r.get("status") == "QC_FLAG"]
    unexpected_flags = [r["run_id"] for r in rows
                        if g8_flag(r) and not r.get("g8_expected_transition")]
    report["gates"]["A1_non_ok_rows"] = bad
    report["gates"]["A1_qc_flag_rows"] = qc_flag
    report["gates"]["A1_unannotated_g8_flags"] = unexpected_flags
    report["gates"]["A1_g8_flags_benign"] = (
        "both flags are pre-annotated g8_expected_transition rows "
        "(ny8->ny16 soft->converged); the ny16 values are best-available "
        "truth, the deviation indicts the ny8 partner")

    # A2: xi decay
    a2 = [r["run_id"] for r in rows if r.get("xi_top_frac", 0) >= A2_TOL]
    report["gates"]["A2_xi_decay_fail"] = a2

    # A4/A5 per corrugated row + assemble scored table
    a4_fail, a5_fail, scored = [], [], []
    for r in rows:
        h = r.get("h_over_d", 0)
        if h == 0.0 or (r.get("status") != "ok" and not g8_flag(r)):
            continue
        eta = r.get("eta")
        if eta is None:
            continue
        ceil = eta_pfa(h / 2.0)
        if eta <= 1.0 or (r.get("lam_over_d", 0) >= 2 and eta >= ceil):
            a4_fail.append({"run_id": r["run_id"], "eta": eta, "pfa": ceil})
        d = r["gap_nm"] * 1e-9
        ea = eta * lifshitz_E_per_A(d, EPS.get(r.get("material", "Au"), EPS["Au"]))
        min_gap = d * (1.0 - h / 2.0)
        if abs(ea) >= abs(pec(min_gap)):
            a5_fail.append(r["run_id"])
        scored.append({
            "run_id": r["run_id"], "material": r["material"],
            "gap_nm": r["gap_nm"], "lam_over_d": r["lam_over_d"],
            "h_over_d": h, "nwave": r.get("nwave", 2),
            "ny_per_lam": r.get("protocol", {}).get("ny_per_lam", 8),
            "eta_true": eta, "eta_over_pfa": eta / ceil,
            "E_per_A_J_m2": ea, "u_mean_J_m3": ea / d,
            "min_local_gap_nm": r["gap_nm"] * (1 - h / 2),
            "pec_bound_ratio_min_gap": ea / pec(min_gap),
            "status": r.get("status"),
            **({"g8_note": r["bug"]} if g8_flag(r) else {}),
        })
    report["gates"]["A4_eta_band_fail"] = a4_fail
    report["gates"]["A5_pec_bound_fail"] = a5_fail
    report["gates"]["QI_F3"] = (
        "static configuration: no Ford-Roman sampling-time bound applies; "
        "A5 PEC-at-min-gap bound + negative binding energy checked per row"
        + ("" if not a5_fail else " — A5 FAILURES PRESENT: treat as BUG"))

    # Pre-registered point-prediction scoring: 7 rows carry
    # eta_pred_at_this_ny; match by (material, gap, lod, hod, ny) so a
    # ny16 prediction scores only against ny16 truth.
    errs = []
    for p in preds.get("sweep_006_rows", []):
        if "eta_pred_at_this_ny" not in p:
            continue          # flat baseline rows carry no prediction
        m = [s for s in scored if
             (s["material"], s["gap_nm"], s["lam_over_d"],
              s["h_over_d"], s["ny_per_lam"])
             == (p["material"], p["gap_nm"], p["lam_over_d"],
                 p["h_over_d"], p.get("ny_per_lam", 8))]
        if not m:
            errs.append({"missing_truth_for": (p["material"], p["gap_nm"],
                                               p["lam_over_d"], p["h_over_d"],
                                               p.get("ny_per_lam", 8))})
            continue
        s = m[0]
        eta_pred = p["eta_pred_at_this_ny"]
        errs.append({
            "run_id": s["run_id"],
            "material": p["material"], "gap_nm": p["gap_nm"],
            "lam_over_d": p["lam_over_d"], "h_over_d": p["h_over_d"],
            "ny_per_lam": s["ny_per_lam"],
            "eta_pred": eta_pred, "eta_true": s["eta_true"],
            "rel_err": abs(eta_pred - s["eta_true"]) / s["eta_true"],
            "pre_reg_hypothesis": p.get("pre_registered_hypothesis", ""),
        })
    ok = [e for e in errs if "rel_err" in e]
    report["scoring"] = {
        "per_row": errs,
        "n_scored": len(ok),
        "median_rel_err": float(np.median([e["rel_err"] for e in ok])) if ok else None,
        "max_rel_err": float(np.max([e["rel_err"] for e in ok])) if ok else None,
    }

    # Named hypothesis verdicts -----------------------------------------
    ev = {e["run_id"]: e for e in ok}
    def eta_t(rid):
        return ev[rid]["eta_true"] if rid in ev else None

    # H1 champion convergence: pre-reg interval (8.28, 12.0], point 10.241
    ch = eta_t("Au-25nm-lod0.5-hod1.6-w2-ny16")
    report["hypotheses"]["H1_champion_convergence"] = {
        "eta_ny8_sweep005": 8.2775, "eta_ny16": ch,
        "pre_reg_interval": [8.28, 12.0], "point_est": 10.241,
        "in_interval": ch is not None and 8.28 < ch <= 12.0,
        "point_rel_err": ev["Au-25nm-lod0.5-hod1.6-w2-ny16"]["rel_err"] if ch else None,
        "mesh_shift_measured": ch / 8.277529920121676 - 1 if ch else None,
    }
    # H2 material universality of the 25nm gap ratio (Si hod1.0):
    # hypothesis 2.116 = 2.354 * 0.8989 (Au ratio transfers); >10% dev
    # would mean material-dependent gap coupling.
    si = eta_t("Si-25nm-lod0.5-hod1.0-w2")
    report["hypotheses"]["H2_gap_ratio_material_universal"] = {
        "eta_pred": 2.116, "eta_true": si,
        "rel_err": ev["Si-25nm-lod0.5-hod1.0-w2"]["rel_err"] if si else None,
        "verdict": (None if si is None else
                    "UNIVERSAL (within 10%)" if abs(2.116 - si) / si < 0.10
                    else "MATERIAL-DEPENDENT (>10%)"),
    }
    # H3 L1 gap-form discrimination (lin vs quad) at hod 0.5 / 1.3
    h3 = {}
    for rid, lin, quad in (("Au-25nm-lod0.5-hod0.5-w2", 1.238, 1.291),
                           ("Au-25nm-lod0.5-hod1.3-w2", 4.077, 3.821)):
        t = eta_t(rid)
        if t is None:
            continue
        h3[rid] = {"eta_true": t, "lin_pred": lin, "quad_pred": quad,
                   "lin_dev": abs(lin - t) / t, "quad_dev": abs(quad - t) / t,
                   "favors": "lin" if abs(lin - t) < abs(quad - t) else "quad"}
    report["hypotheses"]["H3_L1_form_discrimination"] = h3
    # H4 mesh-shift transfer to SiO2 corner (material-independent +24.4%)
    so = eta_t("SiO2-50nm-lod0.5-hod1.6-w2-ny16")
    report["hypotheses"]["H4_mesh_shift_transfer_SiO2"] = {
        "eta_pred": 10.32, "eta_true": so,
        "rel_err": ev["SiO2-50nm-lod0.5-hod1.6-w2-ny16"]["rel_err"] if so else None,
        "shift_measured": so / 8.2934 - 1 if so else None,
        "shift_hypothesis": 0.244,
    }
    # H5 separability at the Si lod0.25 corner: 17.63 two independent ways
    se = eta_t("Si-50nm-lod0.25-hod1.6-w2-ny16")
    report["hypotheses"]["H5_separability"] = {
        "eta_pred": 17.63, "eta_true": se,
        "rel_err": ev["Si-50nm-lod0.25-hod1.6-w2-ny16"]["rel_err"] if se else None,
        "verdict": (None if se is None else
                    "MULTIPLICATIVE (within 5%)" if abs(17.63 - se) / se < 0.05
                    else "NON-SEPARABLE (>5%)"),
    }
    # H6 L2 mesh row Au lod0.25 hod1.0 ny16: interval [2.634, 3.26]
    l2 = eta_t("Au-50nm-lod0.25-hod1.0-w2-ny16")
    report["hypotheses"]["H6_lod025_mesh_shift"] = {
        "eta_ny8_sweep004": 2.634, "eta_ny16": l2,
        "pre_reg_interval": [2.634, 3.26], "point_est": 2.95,
        "in_interval": l2 is not None and 2.634 <= l2 <= 3.26,
        "shift_measured": l2 / 2.634 - 1 if l2 else None,
    }

    # Best measured row by E/A (most negative)
    if scored:
        best = min(scored, key=lambda s: s["E_per_A_J_m2"])
        s2_ref = lifshitz_E_per_A(50e-9, EPS["Au"])   # S2 target row
        report["best"] = {**best, "s2_target_E_per_A": s2_ref,
                          "s2_margin_factor": best["E_per_A_J_m2"] / s2_ref}
        best_eta = max(scored, key=lambda s: s["eta_true"])
        report["best_eta"] = {k: best_eta[k] for k in
                              ("run_id", "eta_true", "ny_per_lam")}

    (DATA / "sweep-006-scoring.json").write_text(json.dumps(report, indent=1) + "\n")

    g = report["gates"]
    print(f"Sweep-006 audit ({len(rows)} rows)")
    print(f"  A1: {len(bad)} bad, {len(qc_flag)} QC_FLAG "
          f"({len(unexpected_flags)} unannotated)")
    print(f"  A2: {len(a2)} xi decay fails")
    print(f"  A4: {len(a4_fail)} band fails   A5: {len(a5_fail)} PEC bound fails")
    print(f"  QI: OK (static config)" if not a5_fail else "  QI: A5 FAIL — BUG")
    print(f"\nScoring (n={report['scoring']['n_scored']}): "
          f"median={report['scoring']['median_rel_err']:.2%} "
          f"max={report['scoring']['max_rel_err']:.2%}")
    for e in ok:
        print(f"  {e['run_id']:38s} pred={e['eta_pred']:7.3f} "
              f"true={e['eta_true']:7.3f} err={e['rel_err']:6.2%}")
    print("\nHypotheses:")
    H = report["hypotheses"]
    print(f"  H1 champion: eta(ny16)={H['H1_champion_convergence']['eta_ny16']:.3f} "
          f"in (8.28,12.0]: {H['H1_champion_convergence']['in_interval']}")
    print(f"  H2 gap-ratio universality: {H['H2_gap_ratio_material_universal']['verdict']}")
    for rid, d in H["H3_L1_form_discrimination"].items():
        print(f"  H3 {rid}: lin {d['lin_dev']:.2%} quad {d['quad_dev']:.2%} "
              f"→ favors {d['favors']}")
    print(f"  H4 SiO2 shift: {H['H4_mesh_shift_transfer_SiO2']['shift_measured']:+.1%} "
          f"(hyp +24.4%)")
    print(f"  H5 separability: {H['H5_separability']['verdict']} "
          f"(dev {H['H5_separability']['rel_err']:.2%})")
    print(f"  H6 lod0.25 shift: {H['H6_lod025_mesh_shift']['shift_measured']:+.1%} "
          f"in [0,23.7%]: {H['H6_lod025_mesh_shift']['in_interval']}")
    b = report["best"]
    print(f"\nBest row: {b['run_id']}")
    print(f"  η={b['eta_true']:.3f}  E/A={b['E_per_A_J_m2']:.4e} J/m²  "
          f"u={b['u_mean_J_m3']:.2f} J/m³")
    print(f"  ×{abs(b['s2_margin_factor']):.1f} of S2 target row")
    print(f"Best η: {report['best_eta']['run_id']} "
          f"η={report['best_eta']['eta_true']:.3f}")
    print(f"Saved {DATA / 'sweep-006-scoring.json'}")
    return 0 if not (bad or a2 or a4_fail or a5_fail or unexpected_flags) else 1

if __name__ == "__main__":
    raise SystemExit(main())
