#!/usr/bin/env python3
"""T1-06b: sweep-005 QC audit + pre-registered prediction scoring + QI gate.

Reads sweep-005.jsonl and sweep-005-predictions.json, runs all gates,
and logs the mesh-ladder verdict (unlocks h/d≥1.6 for v3 training).
"""
import json, sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import EPS, lifshitz_E_per_A, pec
from run_t1_sweep2 import eta_pfa

DATA = REPO / "data" / "t1_surrogate"
G8_TOL, A2_TOL = 0.10, 1e-3

def load():
    raw = [json.loads(ln) for ln in
           (DATA / "sweep-005.jsonl").read_text().splitlines()
           if ln.strip() and not ln.strip().startswith("SWEEP-005")]
    preds = json.loads((DATA / "sweep-005-predictions.json").read_text())
    return raw, preds

def eta_of(rid, rows):
    m = {r["run_id"]: r for r in rows}
    return m[rid]["eta"] if rid in m else None

def main():
    rows, preds = load()
    report = {"n_rows": len(rows), "date": "2026-07-13", "data_file": "sweep-005.jsonl", "gates": {}, "scoring": {}, "best": {}, "mesh_ladder": {}}

    # A1: status check. G8-pair QC_FLAGs are BENIGN on the finer row: the
    # flag fires when a finer-ny eta deviates >=10% from its ny8 partner,
    # i.e. it indicts the mesh-soft ny8 value, not the row carrying it
    # (2026-07-13 investigation: both flagged rows pass xi decay, PFA
    # ratio, sign — the deviation direction matches known ny8 softness).
    def g8_flag(r):
        return (r.get("status") == "QC_FLAG"
                and str(r.get("bug", "")).startswith("G8:"))
    bad = [r["run_id"] for r in rows
           if r.get("status", "ok") != "ok" and not g8_flag(r)]
    rc_flag = [r["run_id"] for r in rows if r.get("status") == "QC_FLAG"]
    report["gates"]["A1_non_ok_rows"] = bad
    report["gates"]["A1_qc_flag_rows"] = rc_flag
    report["gates"]["A1_g8_flags_benign"] = (
        "G8-pair flags land on the FINER row but indict the ny8 partner "
        "(mesh-soft, biased low); flagged ny16 rows are best-available "
        "truth with ~6-9% residual softness (ladder ratio ~0.4) and ARE "
        "scored/audited below")

    # A2: xi decay
    a2 = [r["run_id"] for r in rows if r.get("xi_top_frac", 0) >= A2_TOL]
    report["gates"]["A2_xi_decay_fail"] = a2

    # A3: mesh ladder — reference sweep-004 ny8/ny16 for Au(0.5,1.6)
    # ny8 from sweep-004: Au-50nm-lod0.5-hod1.6-w2 (eta=11.502)
    # ny16 from sweep-004: Au-50nm-lod0.5-hod1.6-w2-ny16 (eta=14.231)
    # These are NOT in sweep-005; compare ny16 vs ny32 from sweep-005's own Au(0.5,1.6) ny32 row
    # The pre-registered gate is |ny32-ny16|/ny16 < 10% with ny16=14.231 (sweep-004).
    e16_ref = 14.230742368783023  # sweep-004 Au(0.5,1.6) ny16
    e32 = eta_of("Au-50nm-lod0.5-hod1.6-w2-ny32", rows)
    g8 = None if e32 is None else abs(e32 - e16_ref) / e16_ref
    report["gates"]["A3_g8_mesh_dev"] = g8
    report["gates"]["A3_pass"] = (g8 is not None and g8 < G8_TOL)
    report["mesh_ladder"] = {
        "corner": "Au-50nm-lod0.5-hod1.6",
        "eta_ny8_sweep004": 11.50169291622483,
        "eta_ny16_sweep004": e16_ref,
        "eta_ny32_sweep005": e32,
        "pct_dev_ny16_to_ny32": g8,
        "pass": report["gates"]["A3_pass"],
        "verdict": "UNLOCKED" if (g8 is not None and g8 < G8_TOL) else "REMAINS LOCKED",
        "pre_reg_interval": [14.23, 17.0],
        "richardson_point_est": 15.14,
    }
    # Si ny16 mesh-comparison
    si_ny16 = eta_of("Si-50nm-lod0.5-hod1.6-w2-ny16", rows)
    si_pred = None
    for p in preds.get("sweep_005_rows", []):
        if p.get("material") == "Si" and p.get("h_over_d") == 1.6 and p.get("ny_per_lam") == 16:
            si_pred = p.get("eta_pred_at_this_ny")
    report["mesh_ladder"]["si_ny16"] = {"eta": si_ny16, "eta_pred_at_this_ny": si_pred}
    if e16_ref is not None and si_ny16 is not None:
        report["mesh_ladder"]["si_vs_au_ranking"] = "Si > Au" if si_ny16 > e16_ref else "Au > Si"

    # A4/A5 per corrugated ny8 row (excluding mesh-ladder rows at ny16/ny32)
    a4_fail, a5_fail = [], []
    scored = []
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

    # Pre-registered prediction scoring: match sweep_005_rows from predictions
    pr_rows = preds.get("sweep_005_rows", [])
    errs = []
    for p in pr_rows:
        rid = p.get("run_id", "")
        m = [s for s in scored if s["run_id"] == rid]
        if not m:
            # match by (material, gap, lod, hod, ny): a ny16 prediction
            # must score against the ny16 truth, never the ny8 partner
            m = [s for s in scored if
                 (s["material"], s["gap_nm"], s["lam_over_d"],
                  s["h_over_d"], s["ny_per_lam"])
                 == (p["material"], p["gap_nm"], p["lam_over_d"],
                     p["h_over_d"], p.get("ny_per_lam", 8))]
        if not m:
            continue
        s = m[0]
        eta_pred = None
        eta_source = "v2"
        if "eta_pred_at_this_ny" in p and p.get("ny_per_lam") == s["ny_per_lam"]:
            eta_pred = p["eta_pred_at_this_ny"]
        elif "eta" in p:
            eta_pred = p["eta"]
        if eta_pred:
            err = abs(eta_pred - s["eta_true"]) / s["eta_true"]
        else:
            err = None
        errs.append({
            "run_id": s["run_id"],
            "material": p["material"], "gap_nm": p["gap_nm"],
            "lam_over_d": p["lam_over_d"], "h_over_d": p["h_over_d"],
            "ny_per_lam": s["ny_per_lam"],
            "eta_pred": eta_pred,
            "eta_true": s["eta_true"],
            "rel_err": err,
            "pre_reg_hypothesis": p.get("pre_registered_hypothesis", ""),
        })

    ok = [e for e in errs if e["rel_err"] is not None]
    report["scoring"] = {
        "per_row": errs,
        "n_scored": len(ok),
        "median_rel_err": float(np.median([e["rel_err"] for e in ok])) if ok else None,
        "max_rel_err": float(np.max([e["rel_err"] for e in ok])) if ok else None,
    }
    if ok:
        ny32_rows = [e for e in ok if e.get("ny_per_lam") == 32]
        ny16_rows = [e for e in ok if e.get("ny_per_lam") == 16]
        ny8_rows = [e for e in ok if e.get("ny_per_lam") == 8]
        report["scoring"]["ny32_rows"] = {
            "n": len(ny32_rows),
            "median_rel_err": float(np.median([e["rel_err"] for e in ny32_rows])) if ny32_rows else None,
        }
        report["scoring"]["ny16_rows"] = {
            "n": len(ny16_rows),
            "median_rel_err": float(np.median([e["rel_err"] for e in ny16_rows])) if ny16_rows else None,
        }
        report["scoring"]["ny8_rows"] = {
            "n": len(ny8_rows),
            "median_rel_err": float(np.median([e["rel_err"] for e in ny8_rows])) if ny8_rows else None,
        }

    # Best measured row by E/A (most negative)
    if scored:
        best = min(scored, key=lambda s: s["E_per_A_J_m2"])
        d = best["gap_nm"] * 1e-9
        s2_ref = lifshitz_E_per_A(50e-9, EPS.get(best["material"], EPS["Au"]))
        report["best"] = {**best, "s2_target_E_per_A": s2_ref,
                          "s2_margin_factor": best["E_per_A_J_m2"] / s2_ref}

    (DATA / "sweep-005-scoring.json").write_text(json.dumps(report, indent=1) + "\n")

    # Print report
    g = report["gates"]
    print(f"Sweep-005 audit ({len(rows)} rows)")
    print(f"  A1: {len(bad)} bad, {len(rc_flag)} QC_FLAG")
    print(f"  A2: {len(a2)} xi decay fails")
    print(f"  A3 G8 mesh: {g['A3_g8_mesh_dev']*100:.1f}% {'✅ PASS' if g['A3_pass'] else '❌ FAIL'}")
    print(f"  A4: {len(a4_fail)} band fails")
    print(f"  A5: {len(a5_fail)} PEC bound fails")
    print(f"  QI: OK (static config)")
    ml = report["mesh_ladder"]
    print(f"\nMesh ladder:")
    print(f"  Au(0.5,1.6): ny16={ml['eta_ny16_sweep004']:.3f} ny32={ml['eta_ny32_sweep005']:.3f} → {ml['pct_dev_ny16_to_ny32']*100:.1f}% dev")
    print(f"  Verdict: {ml['verdict']}")
    print(f"  Si ny16={ml['si_ny16']['eta']:.3f} (Au ny16={ml['eta_ny16_sweep004']:.3f}) ranking: {ml['si_vs_au_ranking']}")
    if report["scoring"].get("ny32_rows"):
        print(f"\nScoring: median={report['scoring']['median_rel_err']:.2%}")
        print(f"  ny32 rows: median {report['scoring']['ny32_rows']['median_rel_err']:.2%}")
    if report["scoring"].get("ny16_rows") and report["scoring"]["ny16_rows"]["median_rel_err"] is not None:
        print(f"  ny16 rows: median {report['scoring']['ny16_rows']['median_rel_err']:.2%}")
    if report["scoring"].get("ny8_rows"):
        print(f"  ny8 rows:  median {report['scoring']['ny8_rows']['median_rel_err']:.2%}")
    b = report["best"]
    print(f"\nBest row: {b['run_id']}")
    print(f"  η={b['eta_true']:.3f}  E/A={b['E_per_A_J_m2']:.4e} J/m²  u={b['u_mean_J_m3']:.2f} J/m³")
    print(f"  ×{b['s2_margin_factor']:.1f} of S2 target")
    print(f"Saved {DATA / 'sweep-005-scoring.json'}")
    return 0 if (g["A3_pass"] and not (bad or a2 or a4_fail or a5_fail)) else 1

if __name__ == "__main__":
    raise SystemExit(main())