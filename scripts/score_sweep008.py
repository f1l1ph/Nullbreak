#!/usr/bin/env python3
"""T1-14: sweep-008 QC audit + hybrid-v3.1 confirmation-gate scoring.

Reads sweep-008.jsonl and the FROZEN v3.1 gate logic in
sweep-008-hybrid-prereg.json (committed 2026-07-18, before any
measurement of this sweep). Runs gates A1-A5 + G8 + the cost gate,
scores the 3 pre-registered gate rows (annotated in-row as
"v31_prereg" by scripts/run_t1_sweep8.py) against the frozen per-leg
thresholds, and evaluates the gate exactly as pre-registered:

  applies  = >= 2 gate rows measured
  pass     = every measured gate row within its own per-leg threshold
             AND median(rel_err over measured gate rows) <= 7%
  on_pass  = v3.1 provisional -> confirmed
  on_fail  = the failing leg demotes one tier (T2 -> T4-with-alternatives);
             v3.1 stays provisional

Plus 3 sweep-008-specific questions, all data-driven (no re-litigating
the frozen thresholds):
  1. champion G8 ladder: Au-10nm ny16 vs the sweep-007 ny8 champion eta
  2. Si-10nm championship: does Si beat the Au champion's E/A?
  3. SiO2-25 corner ordering hypothesis (coupling-strength ordering)

The sweep is container-locked behind a running process (feasibility
batch / CMA / this sweep itself) and had NOT run at the time this
script was written; if sweep-008.jsonl does not exist yet, this script
reports that cleanly (exit 0, a "no_data" stub report) instead of
crashing, so it is safe to commit ahead of the data landing.

Output: data/t1_surrogate/sweep-008-scoring.json (+ console summary).
Exit 0 = all QC gates clean OR no data yet (the v3.1 gate verdict
itself is reported, not an exit condition: a model failing its own
confirmation is a finding, not a bug).
"""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import EPS, lifshitz_E_per_A, pec      # noqa: E402
from run_t1_sweep2 import eta_pfa, COST_GATE_MIN         # noqa: E402
from run_t1_sweep8 import SWEEP8_GRID, g1_hi             # noqa: E402
from run_t1_sweep5 import rid_of                         # noqa: E402

DATA = REPO / "data" / "t1_surrogate"
OUT = DATA / "sweep-008.jsonl"
PREREG = DATA / "sweep-008-hybrid-prereg.json"
REPORT = DATA / "sweep-008-scoring.json"

A2_TOL = 1e-3
G8_TOL = 0.10
MEDIAN_GATE_THRESH = 0.07
MIN_GATE_ROWS = 2

# sweep-007 champion (frozen record, docs/t1-sweep-007.md + sweep-007-scoring.json)
CHAMPION = {"run_id": "Au-10nm-lod1.0-hod1.0-w2",
            "eta_true": 1.5479857304724542,
            "E_per_A_J_m2": -7.346329603696579e-05,
            "u_mean_J_m3": -7346.3296036965785}
S2_REF = lifshitz_E_per_A(50e-9, EPS["Au"])

# the 3 frozen gate rows, exactly as encoded in SWEEP8_GRID (T1-13 design)
GATE_A_RID = rid_of("Au", 10, 1.0, 1.0, 16)     # champion G8 ladder + R1b test
GATE_B_RID = rid_of("Si", 10, 1.0, 1.0, 8)      # demoted R3 leg, longest transfer
GATE_C_RID = rid_of("SiO2", 25, 0.5, 1.6, 16)   # ordering-hypothesis corner


def gate_verdict(gate_rows, on_fail_hint="",
                  min_rows=MIN_GATE_ROWS, median_thresh=MEDIAN_GATE_THRESH):
    """Pure re-implementation of the frozen sweep-008-hybrid-prereg.json
    "gate" block, testable on synthetic rows.

    gate_rows: list of dicts with run_id, rel_err, within_threshold,
    threshold_leg (each row already scored against its own pass_threshold).
    """
    n = len(gate_rows)
    if n < min_rows:
        return {"applies": False, "n_gate_rows_measured": n, "pass": None,
                "median_trusted": None, "max_trusted": None,
                "failing_rows": [],
                "verdict": f"PENDING (< {min_rows} gate rows measured)"}
    med = float(np.median([e["rel_err"] for e in gate_rows]))
    mx = float(np.max([e["rel_err"] for e in gate_rows]))
    failing = [e for e in gate_rows if not e["within_threshold"]]
    gate_pass = (not failing) and med <= median_thresh
    if gate_pass:
        verdict = "CONFIRMED"
    elif failing:
        legs = sorted({e.get("threshold_leg", e["run_id"]) for e in failing})
        verdict = ("LEG FAIL — demoted one tier (T2 -> T4-with-alternatives): "
                    + "; ".join(legs) + (f" [{on_fail_hint}]" if on_fail_hint else ""))
    else:
        verdict = (f"MEDIAN FAIL — every leg within its own threshold but "
                   f"median {med:.2%} > {median_thresh:.0%}; no single leg "
                   "to demote, thresholds need re-derivation")
    return {"applies": True, "n_gate_rows_measured": n,
            "median_trusted": med, "max_trusted": mx,
            "pass": bool(gate_pass), "verdict": verdict,
            "failing_rows": [e["run_id"] for e in failing]}


def load():
    rows = [json.loads(ln) for ln in OUT.read_text().splitlines() if ln.strip()]
    prereg = json.loads(PREREG.read_text())
    return rows, prereg


def no_data_report() -> dict:
    return {"status": "no_data", "n_rows": 0,
            "data_file": "sweep-008.jsonl",
            "note": ("sweep-008.jsonl does not exist yet — the sweep is "
                      "container-locked behind a running process (feasibility "
                      "batch / CMA / this sweep). Re-run this script once it "
                      "lands."),
            "gates": {}, "scoring": {}, "v31_gate": {"applies": False},
            "extras": {}, "best": {}}


def main() -> int:
    if not OUT.exists():
        report = no_data_report()
        REPORT.write_text(json.dumps(report, indent=1) + "\n")
        print("sweep-008.jsonl not found — no data yet (clean exit).")
        print(f"Wrote stub {REPORT}")
        return 0

    rows, prereg = load()
    report = {"status": "scored", "n_rows": len(rows), "date": "2026-07-22",
              "data_file": "sweep-008.jsonl", "gates": {}, "scoring": {},
              "v31_gate": {}, "extras": {}, "best": {}}

    # A1 status (G8-pair QC_FLAGs on the finer row are benign per standing rule)
    def g8_flag(r):
        return (r.get("status") == "QC_FLAG"
                and str(r.get("bug", "")).startswith("G8:"))
    bad = [r["run_id"] for r in rows
           if r.get("status", "ok") != "ok" and not g8_flag(r)]
    qc = [r["run_id"] for r in rows if r.get("status") == "QC_FLAG"]
    report["gates"]["A1_non_ok_rows"] = bad
    report["gates"]["A1_qc_flag_rows"] = qc

    # A2 xi decay
    a2 = [r["run_id"] for r in rows if r.get("xi_top_frac", 0) >= A2_TOL]
    report["gates"]["A2_xi_decay_fail"] = a2

    # A3 G1 band replay (frozen g1_hi from the runner, byte-identical)
    a3 = []
    for r in rows:
        if r.get("h_over_d", 0) > 0 and r.get("eta") is not None:
            hi = g1_hi(r["h_over_d"])
            if not (0.5 < r["eta"] < hi):
                a3.append({"run_id": r["run_id"], "eta": r["eta"], "hi": hi})
    report["gates"]["A3_g1_band_fail"] = a3

    # A4 eta-vs-PFA band + A5 PEC-at-min-gap bound; assemble scored table
    a4, a5, scored = [], [], []
    for r in rows:
        h = r.get("h_over_d", 0)
        if h == 0.0 or r.get("eta") is None:
            continue
        eta = r["eta"]
        ceil = eta_pfa(h / 2.0)
        if eta <= 1.0 or (r["lam_over_d"] >= 2 and eta >= ceil):
            a4.append({"run_id": r["run_id"], "eta": eta, "pfa": ceil})
        d = r["gap_nm"] * 1e-9
        ea = eta * lifshitz_E_per_A(d, EPS[r["material"]])
        min_gap = d * (1.0 - h / 2.0)
        pec_ratio = ea / pec(min_gap)
        if abs(ea) >= abs(pec(min_gap)):
            a5.append(r["run_id"])
        scored.append({
            "run_id": r["run_id"], "material": r["material"],
            "gap_nm": r["gap_nm"], "lam_over_d": r["lam_over_d"],
            "h_over_d": h,
            "ny_per_lam": r.get("protocol", {}).get("ny_per_lam", 8),
            "eta_true": eta, "eta_over_pfa": eta / ceil,
            "E_per_A_J_m2": ea, "u_mean_J_m3": ea / d,
            "min_local_gap_nm": r["gap_nm"] * (1 - h / 2),
            "pec_bound_ratio_min_gap": pec_ratio,
            "g8_mesh_dev": r.get("g8_mesh_dev"),
            "wall_s": r.get("wall_s"), "status": r.get("status"),
            "v31_prereg": r.get("v31_prereg")})
    report["gates"]["A4_eta_band_fail"] = a4
    report["gates"]["A5_pec_bound_fail"] = a5
    report["gates"]["QI_F3"] = (
        "static configurations: no Ford-Roman sampling-time bound applies; "
        "A5 PEC-at-min-gap + negative binding energy checked per row"
        + ("" if not a5 else " — A5 FAILURES: treat as BUG"))

    # G8 ladder report + cost gate replay (only 1 ny8 corrugated row this sweep)
    report["gates"]["G8_pairs"] = [
        {"run_id": s["run_id"], "dev": s["g8_mesh_dev"]}
        for s in scored if s.get("g8_mesh_dev") is not None]
    ny8_corr = [r["wall_s"] for r in rows
                if r.get("h_over_d", 0) > 0
                and r.get("protocol", {}).get("ny_per_lam", 8) == 8]
    cg_pass = True if not ny8_corr else bool(np.mean(ny8_corr) / 60.0 < COST_GATE_MIN)
    report["gates"]["cost_gate"] = {
        "ny8_corr_walls_s": ny8_corr,
        "mean_min": float(np.mean(ny8_corr)) / 60.0 if ny8_corr else None,
        "limit_min": COST_GATE_MIN, "pass": cg_pass}

    # ---- v3.1 gate-row scoring (predictions embedded as row["v31_prereg"]) --
    by_rid = {s["run_id"]: s for s in scored}
    gate_scored = []
    for r in rows:
        p = r.get("v31_prereg")
        s = by_rid.get(r["run_id"])
        if p is None or s is None:
            continue
        err = abs(p["eta_pred"] - s["eta_true"]) / s["eta_true"]
        gate_scored.append({
            "run_id": r["run_id"], "rule": p["rule"],
            "threshold_leg": p["threshold_leg"],
            "eta_pred": p["eta_pred"], "eta_true": s["eta_true"],
            "rel_err": err, "pass_threshold": p["pass_threshold"],
            "within_threshold": bool(err <= p["pass_threshold"])})
    report["scoring"] = {
        "per_row": gate_scored, "n_scored": len(gate_scored),
        "median_rel_err": (float(np.median([e["rel_err"] for e in gate_scored]))
                            if gate_scored else None),
        "max_rel_err": (float(np.max([e["rel_err"] for e in gate_scored]))
                         if gate_scored else None)}

    report["v31_gate"] = {"frozen_logic": prereg["gate"],
                           **gate_verdict(gate_scored)}

    # ---- extras -------------------------------------------------------------
    extras = {}

    # 1. champion G8 ladder: Au-10nm ny16 vs sweep-007's ny8 champion eta
    au16 = by_rid.get(GATE_A_RID)
    if au16 is not None:
        dev = abs(au16["eta_true"] - CHAMPION["eta_true"]) / CHAMPION["eta_true"]
        extras["champion_g8_ladder"] = {
            "run_id": GATE_A_RID, "eta_ny16": au16["eta_true"],
            "sweep007_eta_ny8": CHAMPION["eta_true"],
            "dev": dev, "tolerance": G8_TOL,
            "pass": bool(dev < G8_TOL),
            "note": ("mesh-converged; champion record stands as-is"
                      if dev < G8_TOL else
                      "MESH-SOFT: dev >= 10% tolerance — the champion row "
                      "itself is a G8 QC_FLAG; the sweep-007 ny8 champion "
                      "E/A=-7.346e-5 J/m^2 is biased and needs revision to "
                      f"E/A={au16['E_per_A_J_m2']:.4e} J/m^2 (ny16, this row)")}
    else:
        extras["champion_g8_ladder"] = {"status": "not measured yet",
                                        "run_id": GATE_A_RID}

    # 2. Si-10nm championship question
    si10 = by_rid.get(GATE_B_RID)
    if si10 is not None:
        ea_si = si10["eta_true"] * lifshitz_E_per_A(10e-9, EPS["Si"])
        changes_hands = abs(ea_si) > abs(CHAMPION["E_per_A_J_m2"])
        extras["si10_championship"] = {
            "run_id": GATE_B_RID, "eta_true": si10["eta_true"],
            "E_per_A_J_m2": ea_si,
            "champion_E_per_A_J_m2": CHAMPION["E_per_A_J_m2"],
            "ratio_vs_champion": ea_si / CHAMPION["E_per_A_J_m2"],
            "champion_changes_hands": bool(changes_hands),
            "verdict": ("Si-10nm BEATS the Au-10nm champion — new record"
                        if changes_hands else
                        "Si-10nm does NOT beat the Au-10nm champion — "
                        "champion stays Au")}
    else:
        extras["si10_championship"] = {"status": "not measured yet",
                                       "run_id": GATE_B_RID}

    # 3. SiO2-25 corner ordering hypothesis
    sio2 = by_rid.get(GATE_C_RID)
    if sio2 is not None:
        gate_c = next(g for g in prereg["rows_gate"]
                      if g["material"] == "SiO2" and g["gap_nm"] == 25)
        au_like = gate_c["alternatives"]["Au-like ratio x0.72956"]
        si_like = gate_c["alternatives"]["Si-like ratio x0.84414"]
        eta_true = sio2["eta_true"]
        if eta_true >= si_like:
            verdict = "ORDERING HOLDS (eta_true >= Si-like value)"
        elif eta_true <= au_like:
            verdict = "ORDERING FALSIFIED (eta_true at/below Au-like value)"
        else:
            verdict = "AMBIGUOUS (between Au-like and Si-like values)"
        extras["sio2_ordering_hypothesis"] = {
            "run_id": GATE_C_RID, "eta_true": eta_true,
            "au_like_ratio_pred": au_like, "si_like_ratio_pred": si_like,
            "verdict": verdict}
    else:
        extras["sio2_ordering_hypothesis"] = {"status": "not measured yet",
                                              "run_id": GATE_C_RID}

    report["extras"] = extras

    # ---- records --------------------------------------------------------
    if scored:
        best_ea = min(scored, key=lambda s: s["E_per_A_J_m2"])
        best_u = min(scored, key=lambda s: s["u_mean_J_m3"])
        report["best"] = {
            "by_E_per_A": {**best_ea,
                           "s2_margin": best_ea["E_per_A_J_m2"] / S2_REF,
                           "vs_champion": best_ea["E_per_A_J_m2"]
                           / CHAMPION["E_per_A_J_m2"]},
            "by_u": {"run_id": best_u["run_id"],
                     "u_mean_J_m3": best_u["u_mean_J_m3"],
                     "vs_champion": best_u["u_mean_J_m3"]
                     / CHAMPION["u_mean_J_m3"]},
            "prior_champion": CHAMPION}

    REPORT.write_text(json.dumps(report, indent=1) + "\n")

    # ---- console ----------------------------------------------------------
    print(f"Sweep-008 audit ({len(rows)} rows)")
    print(f"  A1: {len(bad)} bad, {len(qc)} QC_FLAG   A2: {len(a2)} fails   "
          f"A3: {len(a3)} fails   A4: {len(a4)} fails   A5: {len(a5)} fails")
    cg = report["gates"]["cost_gate"]
    if cg["mean_min"] is not None:
        print(f"  cost gate: mean ny8 corr {cg['mean_min']:.1f} min < "
              f"{COST_GATE_MIN} -> {'PASS' if cg['pass'] else 'FAIL'}")
    else:
        print("  cost gate: no ny8 corrugated rows yet")
    for g in report["gates"]["G8_pairs"]:
        print(f"  G8 {g['run_id']}: dev {g['dev']:.1%}")
    if gate_scored:
        sc = report["scoring"]
        print(f"\nGate scoring (n={sc['n_scored']}): "
              f"median={sc['median_rel_err']:.2%} max={sc['max_rel_err']:.2%}")
        for e in gate_scored:
            print(f"  {e['run_id']:36s} pred={e['eta_pred']:8.4f} "
                  f"true={e['eta_true']:8.4f} err={e['rel_err']:6.2%} "
                  f"thr={e['pass_threshold']:.0%} "
                  f"{'PASS' if e['within_threshold'] else 'FAIL'}")
    v = report["v31_gate"]
    print(f"\nv3.1 gate ({v['n_gate_rows_measured']} rows): {v['verdict']}")
    for k, ex in extras.items():
        print(f"  {k}: {ex}")
    if report["best"]:
        b = report["best"]["by_E_per_A"]
        print(f"\nBest E/A: {b['run_id']}  {b['E_per_A_J_m2']:.4e} J/m^2 "
              f"({abs(b['s2_margin']):.1f}x S2, {b['vs_champion']:.3f}x champion)")
    print(f"Saved {REPORT}")
    return 0 if not (bad or a2 or a3 or a4 or a5 or not cg["pass"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
