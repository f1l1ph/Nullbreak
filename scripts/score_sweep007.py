#!/usr/bin/env python3
"""T1-10a: sweep-007 QC audit + pre-registered prediction scoring + v3 gate.

Reads sweep-007.jsonl, sweep-007-predictions.json and the FROZEN gate
logic in sweep-007-hybrid-prereg.json (committed 2026-07-15, before any
measurement). Runs gates A1-A5 + G8 + the cost gate, scores the 5
thresholded predictions and the 2 no-trust discriminators, and evaluates
the hybrid-v3 confirmation gate exactly as pre-registered:

  pass  = every T1 row within its per-row threshold AND median(trusted)
          <= 6% AND every trusted row <= 15%
  on_T1_fail = gap-ratio universality (or separability) broken: demote
          the failing rule to T2, v3 stays provisional, re-derive prereg

Output: data/t1_surrogate/sweep-007-scoring.json (+ console summary).
Exit 0 = all QC gates clean (the v3 gate verdict is reported, not an
exit condition: a model failing its own confirmation is a finding).
"""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import EPS, lifshitz_E_per_A, pec      # noqa: E402
from run_t1_sweep2 import eta_pfa                        # noqa: E402

DATA = REPO / "data" / "t1_surrogate"
A2_TOL = 1e-3
COST_GATE_MIN = 25.0          # mean over the ny8 corrugated rows
S2_REF = lifshitz_E_per_A(50e-9, EPS["Au"])
CHAMPION = {"run_id": "Au-25nm-lod0.5-hod1.6-w2-ny16",
            "E_per_A_J_m2": -6.440425017496426e-05,
            "u_mean_J_m3": -2576.17000699857}    # sweep-006 audit


def load():
    rows = [json.loads(ln) for ln in
            (DATA / "sweep-007.jsonl").read_text().splitlines() if ln.strip()]
    preds = json.loads((DATA / "sweep-007-predictions.json").read_text())
    gate = json.loads((DATA / "sweep-007-hybrid-prereg.json").read_text())
    return rows, preds, gate


def main() -> int:
    rows, preds, prereg = load()
    report = {"n_rows": len(rows), "date": "2026-07-18",
              "data_file": "sweep-007.jsonl", "gates": {}, "scoring": {},
              "no_trust_rows": {}, "v3_gate": {}, "best": {}}

    # A1 status (G8-pair flags on the finer row are benign per standing rule)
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

    # A3 G1 band replay (incl. the pre-registered PFA-anchored hi for hod1.8)
    a3 = []
    for r in rows:
        if r.get("h_over_d", 0) > 0 and r.get("eta") is not None:
            hi = max(25.0, 1.3 * eta_pfa(r["h_over_d"] / 2.0))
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
            "wall_s": r.get("wall_s"), "status": r.get("status")})
    report["gates"]["A4_eta_band_fail"] = a4
    report["gates"]["A5_pec_bound_fail"] = a5
    report["gates"]["QI_F3"] = (
        "static configurations: no Ford-Roman sampling-time bound applies; "
        "A5 PEC-at-min-gap + negative binding energy checked per row"
        + ("" if not a5 else " — A5 FAILURES: treat as BUG"))

    # G8 ladder report + cost gate replay
    report["gates"]["G8_pairs"] = [
        {"run_id": s["run_id"], "dev": s["g8_mesh_dev"]}
        for s in scored if s.get("g8_mesh_dev") is not None]
    ny8_corr = [r["wall_s"] for r in rows
                if r.get("h_over_d", 0) > 0
                and r.get("protocol", {}).get("ny_per_lam", 8) == 8]
    report["gates"]["cost_gate"] = {
        "ny8_corr_walls_s": ny8_corr,
        "mean_min": float(np.mean(ny8_corr)) / 60.0 if ny8_corr else None,
        "limit_min": COST_GATE_MIN,
        "pass": bool(ny8_corr and np.mean(ny8_corr) / 60.0 < COST_GATE_MIN)}

    # ---- pre-registered prediction scoring --------------------------------
    truth = {(s["material"], s["gap_nm"], s["lam_over_d"], s["h_over_d"],
              s["ny_per_lam"]): s for s in scored}
    thresholded, no_trust = [], []
    for p in preds["rows"]:
        key = (p["material"], p["gap_nm"], p["lam_over_d"], p["h_over_d"],
               p["ny_per_lam"])
        s = truth.get(key)
        if s is None:
            thresholded.append({"missing_truth_for": key})
            continue
        if p.get("eta_pred") is None:          # no-trust discriminator
            alts = {name: {"pred": v,
                           "rel_err": abs(v - s["eta_true"]) / s["eta_true"]}
                    for name, v in p["alternatives"].items()}
            winner = min(alts, key=lambda k: alts[k]["rel_err"])
            no_trust.append({
                "run_id": s["run_id"], "eta_true": s["eta_true"],
                "alternatives": alts, "winner": winner,
                "winner_rel_err": alts[winner]["rel_err"],
                "pre_reg_interval": p.get("pre_reg_interval"),
                "in_interval": (None if "pre_reg_interval" not in p else
                                bool(p["pre_reg_interval"][0]
                                     <= s["eta_true"]
                                     <= p["pre_reg_interval"][1])),
                "eta_over_pfa": s["eta_over_pfa"], "role": p["role"]})
            continue
        err = abs(p["eta_pred"] - s["eta_true"]) / s["eta_true"]
        thresholded.append({
            "run_id": s["run_id"], "rule": p["rule"], "tier": p["tier"],
            "eta_pred": p["eta_pred"], "eta_true": s["eta_true"],
            "rel_err": err, "pass_threshold": p["pass_threshold"],
            "within_threshold": bool(err <= p["pass_threshold"]),
            "is_gate_row": "confirmation gate" in p.get("role", ""),
            "role": p["role"]})
    ok = [e for e in thresholded if "rel_err" in e]
    report["scoring"] = {
        "per_row": thresholded, "n_scored": len(ok),
        "median_rel_err": float(np.median([e["rel_err"] for e in ok])),
        "max_rel_err": float(np.max([e["rel_err"] for e in ok]))}
    report["no_trust_rows"] = no_trust

    # ---- hybrid-v3 confirmation gate (frozen logic, replayed verbatim) ----
    gate_rows = [e for e in ok if e["is_gate_row"]]
    t1_rows = [e for e in gate_rows if e["tier"] == "T1"]
    t1_fail = [e for e in t1_rows if not e["within_threshold"]]
    med = float(np.median([e["rel_err"] for e in gate_rows]))
    mx = float(np.max([e["rel_err"] for e in gate_rows]))
    gate_pass = (not t1_fail) and med <= 0.06 and mx <= 0.15
    report["v3_gate"] = {
        "frozen_logic": prereg["gate"],
        "n_gate_rows_measured": len(gate_rows),
        "t1_rows": [{k: e[k] for k in ("run_id", "rel_err", "pass_threshold",
                                       "within_threshold")} for e in t1_rows],
        "median_trusted": med, "max_trusted": mx,
        "pass": bool(gate_pass),
        "verdict": ("CONFIRMED" if gate_pass else
                    "T1 FAIL — " + prereg["gate"]["on_T1_fail"] if t1_fail
                    else "T2 FAIL — " + prereg["gate"]["on_T2_fail_only"]),
        "failing_rows": [e["run_id"] for e in gate_rows
                         if not e["within_threshold"]]}
    # diagnosis of the T1 failure: which measured ratio broke
    if t1_fail:
        report["v3_gate"]["diagnosis"] = {
            "failing_rule": "R3-gap-ratio (cross-material mean x0.72956, "
                            "sourced from Au 25/50 corner ratio)",
            "note": "Si 25/50 corner ratio implied by truth = "
                    "13.1316/15.556 = 0.844 vs the Au-derived 0.730 used "
                    "(+15.7%): the 50->25 nm gap ratio at the corner is "
                    "MATERIAL-DEPENDENT; SiO2 (weakest coupler) passed at "
                    "6.6%, so the break is specific to the strong-coupling "
                    "corner, not universal"}

    # ---- records ----------------------------------------------------------
    best_ea = min(scored, key=lambda s: s["E_per_A_J_m2"])
    best_u = min(scored, key=lambda s: s["u_mean_J_m3"])
    report["best"] = {
        "by_E_per_A": {**best_ea, "s2_margin": best_ea["E_per_A_J_m2"] / S2_REF,
                       "vs_champion": best_ea["E_per_A_J_m2"]
                       / CHAMPION["E_per_A_J_m2"]},
        "by_u": {"run_id": best_u["run_id"], "u_mean_J_m3": best_u["u_mean_J_m3"],
                 "vs_champion": best_u["u_mean_J_m3"] / CHAMPION["u_mean_J_m3"]},
        "prior_champion": CHAMPION}

    (DATA / "sweep-007-scoring.json").write_text(
        json.dumps(report, indent=1) + "\n")

    # ---- console ----------------------------------------------------------
    print(f"Sweep-007 audit ({len(rows)} rows)")
    print(f"  A1: {len(bad)} bad, {len(qc)} QC_FLAG   A2: {len(a2)} fails   "
          f"A3: {len(a3)} fails   A4: {len(a4)} fails   A5: {len(a5)} fails")
    cg = report["gates"]["cost_gate"]
    print(f"  cost gate: mean ny8 corr {cg['mean_min']:.1f} min < "
          f"{COST_GATE_MIN} → {'PASS' if cg['pass'] else 'FAIL'}")
    for g in report["gates"]["G8_pairs"]:
        print(f"  G8 {g['run_id']}: dev {g['dev']:.1%}")
    print(f"\nScoring (n={len(ok)}): median={report['scoring']['median_rel_err']:.2%} "
          f"max={report['scoring']['max_rel_err']:.2%}")
    for e in ok:
        print(f"  {e['run_id']:36s} {e['tier']} pred={e['eta_pred']:8.4f} "
              f"true={e['eta_true']:8.4f} err={e['rel_err']:6.2%} "
              f"thr={e['pass_threshold']:.0%} "
              f"{'PASS' if e['within_threshold'] else 'FAIL'}")
    for n in no_trust:
        print(f"  {n['run_id']:36s} T4 true={n['eta_true']:8.4f} "
              f"winner={n['winner'].split(' ')[0]} "
              f"(err {n['winner_rel_err']:.1%})"
              + (f" in_interval={n['in_interval']}"
                 if n["in_interval"] is not None else ""))
    v = report["v3_gate"]
    print(f"\nv3 gate: median {v['median_trusted']:.2%} max {v['max_trusted']:.2%} "
          f"→ {v['verdict']}")
    b = report["best"]["by_E_per_A"]
    print(f"\nBest E/A: {b['run_id']}  {b['E_per_A_J_m2']:.4e} J/m² "
          f"({abs(b['s2_margin']):.1f}× S2, {b['vs_champion']:.3f}× champion)")
    bu = report["best"]["by_u"]
    print(f"Best u:   {bu['run_id']}  {bu['u_mean_J_m3']:.1f} J/m³ "
          f"({bu['vs_champion']:.2f}× champion)")
    print(f"Saved {DATA / 'sweep-007-scoring.json'}")
    return 0 if not (bad or a2 or a3 or a4 or a5
                     or not cg["pass"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
