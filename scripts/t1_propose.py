#!/usr/bin/env python3
"""T1 search loop, propose step — iteration 2 (sweep-005 pre-registration).

Iteration 1 (sweep-004) is archived in git history + its untouched output
data/t1_surrogate/sweep-004-predictions.json. Iteration-2 inputs:
  - v2 eta-ridge (data/surrogate/eta_ridge.json) — the v3 retrain gate
    FAILED (LOO 2.70% > 2.22%), so v2 stays production, WITH its recorded
    no-trust zones (h/d >= 1.6 mesh+model; lam/d = 0.25 at h/d >= 1.0).
  - Measured SCUFF ground truth from sweeps 002/003/004 (etas override the
    model wherever a row was actually measured).

Enlarged domain (this iteration): material in {Au, Si, SiO2},
gap in [25, 100] nm, lam/d, h/d — dual objective (max eta AND
most-negative absolute E/A), under the min-feature constraints
(CLAUDE.md, >= 5 nm):

  C1  min local gap      d - h/2 = d*(1 - hod/2) >= 5 nm
  C2  min lateral feature lam/2  = d*lod/2       >= 5 nm

Geometric consequences (encoded in hod_max()/lod_min(), not just prose):
  - hod_max(gap) = 2*(1 - 5nm/gap):  1.6 @25nm, 1.8 @50nm, 1.9 @100nm.
    gap < 25 nm forbids h/d >= 1.6;  h/d >= 2.0 is infeasible at EVERY
    gap (it needs d - h/2 = 0 >= 5 nm) — candidate axis (a) is dead.
  - lod_min(gap) = 10nm/gap: lam/d = 0.25 is infeasible below gap 40 nm.

Gap-dependence of eta is UNMEASURED beyond {50, 100} nm: every proposal at
any other gap carries an explicit "gap_extrapolation" flag (v2 has no gap
feature; its gap-invariance is an in-domain observation, not physics).

QI/F3: static Casimir configurations — no Ford-Roman sampling-time bound
applies; the structural cap is PEC at the min local gap (sweep-004 A5).
PFA sanity: eta_pfa(h/2d) recorded per candidate. PFA is a strict
reference only in its validity regime (lam/d >= 4, the sweep-002 G5
gate): MEASURED data already exceeds eta_pfa by 7-14% at lam/d <= 0.5,
h/d = 1.0 (2.480 @lod=0.5 and 2.634 @lod=0.25 vs eta_pfa 2.309), so
short-wavelength eta > PFA is physics, not a bug — candidates are
QC-flagged only at lam/d >= 4.

Output: data/t1_surrogate/sweep-005-predictions.json (pre-registered,
including the expected-information axis decision with the numbers).
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from lifshitz_ref import EPS, lifshitz_E_per_A, pec  # noqa: E402

MODEL = json.loads((REPO / "data" / "surrogate" / "eta_ridge.json").read_text())
EPS0 = MODEL["eps0"]
COEF = np.array(MODEL["coef"])

MIN_FEATURE_M = 5e-9
MEASURED_GAPS_NM = (50, 100)          # eta gap-dependence measured ONLY here
SWEEPS = ("sweep-002.jsonl", "sweep-003.jsonl", "sweep-004.jsonl")

# mesh facts from sweep-004 (G8): ny8 under-resolves h/d=1.6 (+23.7% at ny16)
G8_NY8, G8_NY16 = 11.50169291622483, 14.230742368783023   # Au 50nm lod0.5 hod1.6
MESH_SHIFT_16_8 = G8_NY16 / G8_NY8                          # 1.2373


# ---------------------------------------------------------------- constraints
def hod_max(gap_nm: float) -> float:
    """C1: d*(1 - hod/2) >= 5 nm  ->  hod <= 2*(1 - 5/gap_nm)."""
    return 2.0 * (1.0 - 5.0 / gap_nm)


def lod_min(gap_nm: float) -> float:
    """C2: d*lod/2 >= 5 nm  ->  lod >= 10/gap_nm."""
    return 10.0 / gap_nm


def feasible(gap_nm, lod, hod) -> bool:
    return hod <= hod_max(gap_nm) + 1e-12 and lod >= lod_min(gap_nm) - 1e-12


# ------------------------------------------------------------------ surrogate
def p_of(material):
    e0 = EPS0[material]
    return 0.0 if e0 is None else 1.0 - (e0 - 1.0) / (e0 + 1.0)


def predict_log10_eta(hod, lod, material):
    h, l, p = hod, np.log10(lod), p_of(material)
    feats = np.array([1, h, h * h, l, l * l, h * l, h * h * l, h * l * l,
                      p * h, p * h * h, p * h * l, p * l])
    return float(feats @ COEF)


def eta_pfa(a):  # a = h/(2d); exact lam/d >> 1 limit (sweep-002 design §5)
    return (2 + a**2) / (2 * (1 - a**2) ** 2.5)


def load_measured():
    """Measured corrugated etas keyed (mat, gap, lod, hod) -> {ny: eta}."""
    out = {}
    for name in SWEEPS:
        for ln in (REPO / "data" / "t1_surrogate" / name).read_text().splitlines():
            row = json.loads(ln)
            if row["status"] != "ok" or "eta" not in row or row["nwave"] != 2:
                continue
            ny = row.get("protocol", {}).get("ny_per_lam", 8)
            key = (row["material"], row["gap_nm"],
                   row["lam_over_d"], row["h_over_d"])
            out.setdefault(key, {})[ny] = row["eta"]
    return out


MEASURED = load_measured()


def no_trust_flags(gap_nm, lod, hod):
    """Machine-readable form of eta_ridge.json's no_trust zones + gap flag."""
    flags = []
    if hod >= 1.6:
        flags.append("no_trust:h/d>=1.6 (mesh-soft ny8 truth +23.7% AND v2 "
                     "underpredicts 18-60%, material ranking inverted)")
    if lod <= 0.25 and hod >= 1.0:
        flags.append("no_trust:lam/d=0.25 at h/d>=1.0 (v2 extrap err ~17%, "
                     "refit LOO ~14%)")
    if gap_nm not in MEASURED_GAPS_NM:
        flags.append("gap_extrapolation:eta unmeasured at gap != {50,100} nm "
                     "(v2 has no gap feature)")
    return flags


def evaluate(material, gap_nm, lod, hod):
    """One candidate record: eta (measured override > v2), E/A, u, flags."""
    meas = MEASURED.get((material, gap_nm, lod, hod), {})
    if meas:
        ny = max(meas)
        eta, src = meas[ny], f"measured(ny{ny})"
    else:
        eta, src = 10.0 ** predict_log10_eta(hod, lod, material), "v2_ridge"
    ref = lifshitz_E_per_A(gap_nm * 1e-9, EPS[material])
    e_per_a = eta * ref
    d = gap_nm * 1e-9
    min_gap_m = d * (1 - hod / 2.0)
    ceiling = eta_pfa(hod / 2.0) if hod > 0 else 1.0
    rec = {"material": material, "gap_nm": gap_nm, "lam_over_d": lod,
           "h_over_d": hod, "eta": round(float(eta), 4), "eta_source": src,
           "E_per_A_J_m2": e_per_a, "u_mean_J_m3": e_per_a / d,
           "min_local_gap_nm": round(gap_nm * (1 - hod / 2.0), 3),
           "min_lateral_feature_nm": round(gap_nm * lod / 2.0, 3),
           "feasible": feasible(gap_nm, lod, hod),
           "eta_pfa_ceiling": round(ceiling, 3),
           "eta_over_pfa": round(float(eta) / ceiling, 4),
           "pec_bound_ratio_min_gap": abs(e_per_a) / abs(pec(min_gap_m)),
           "flags": no_trust_flags(gap_nm, lod, hod)}
    # PFA is a strict bound only in its validity regime (G5: lam/d >= 4);
    # measured eta EXCEEDS eta_pfa by 7-14% at lam/d<=0.5, h/d=1.0 — physics.
    if lod >= 4.0 and rec["eta_over_pfa"] > 1.0:
        rec["flags"].append("QC:eta above PFA in the PFA-valid regime "
                            "(lam/d>=4) — treat as suspect")
    if abs(rec["min_local_gap_nm"] - 5.0) < 1e-9:
        rec["flags"].append("min_feature_boundary:min local gap exactly 5 nm")
    return rec


def is_trusted(rec):
    """Trusted = mesh-converged measured truth, or v2 inside the LOO box /
    the validated h/d<=1.3 extrapolation step, at a measured gap, outside
    every no-trust zone. Measured rows at h/d>=1.6 are NOT trusted values —
    they are mesh-soft FLOORS (G8 +23.7%) and are reported separately."""
    if any(f.startswith(("no_trust", "gap_extrapolation")) for f in rec["flags"]):
        return False
    if rec["eta_source"].startswith("measured"):
        return True
    return (0.5 <= rec["lam_over_d"] <= 4.0 and 0.2 <= rec["h_over_d"] <= 1.3
            and rec["gap_nm"] in MEASURED_GAPS_NM)


# --------------------------------------------------------------- domain scan
def scan_domain():
    gaps = (25, 32, 40, 50, 63, 79, 100)
    cands = []
    for mat, gap in itertools.product(("Au", "Si", "SiO2"), gaps):
        lods = [l for l in (0.25, 0.35, 0.5, 0.71, 1.0, 1.41, 2.0, 2.83, 4.0)
                if l >= lod_min(gap) - 1e-12]
        hods = [h for h in np.arange(0.2, 1.9001, 0.1).round(2)
                if h <= hod_max(gap) + 1e-12]
        for lod, hod in itertools.product(lods, hods):
            cands.append(evaluate(mat, gap, float(lod), float(hod)))
    assert all(c["feasible"] for c in cands), "constraint encoding violated"
    trusted = [c for c in cands if is_trusted(c)]
    by_eta = sorted(cands, key=lambda r: -r["eta"])
    by_ea = sorted(cands, key=lambda r: r["E_per_A_J_m2"])
    # measured mesh-soft floor (h/d>=1.6): quote ny8 as the FLOOR value
    floor = dict(evaluate("Au", 50, 0.5, 1.6))
    ny_map = MEASURED[("Au", 50, 0.5, 1.6)]
    floor.update({"eta": ny_map[8], "eta_source": "measured(ny8) FLOOR",
                  "E_per_A_J_m2": ny_map[8] *
                  lifshitz_E_per_A(50e-9, EPS["Au"]),
                  "measured_by_ny": ny_map,
                  "note": "mesh-soft, biased LOW (G8 +23.7% at ny16); quote "
                          "as eta >= 11.50; ny32 ladder row converges it"})
    floor["u_mean_J_m3"] = floor["E_per_A_J_m2"] / 50e-9
    return {"n_candidates": len(cands),
            "best_eta_any": by_eta[0], "best_eta_trusted":
                max(trusted, key=lambda r: r["eta"]),
            "best_measured_floor": floor,
            "best_E_per_A_any": by_ea[0], "best_E_per_A_trusted":
                min(trusted, key=lambda r: r["E_per_A_J_m2"]),
            "top5_E_per_A": by_ea[:5]}


# ------------------------------------------------------- axis decision (EIG)
AXIS_DECISION = {
    "candidates": {
        "a_deeper_corrugation_hod_ge_2.0": {
            "verdict": "REJECTED — analytically infeasible",
            "reason": "C1 gives hod_max(gap)=2*(1-5nm/gap) < 2 for every "
                      "finite gap (1.8 @50nm, 1.9 @100nm). h/d>=2.0 needs "
                      "min local gap <= 0 nm. Nearest feasible h/d=1.8 @50nm "
                      "sits at the 5 nm boundary INSIDE the h/d>=1.6 "
                      "mesh-soft no-trust zone (slope pi*h/lam=11.3 > the "
                      "10.1 that already failed G8) — measuring it before "
                      "mesh convergence yields >=24%-biased targets. "
                      "EIG ~ 0 until the ny-ladder lands. Deferred."},
        "b_corner_lod0.25_hod1.6": {
            "verdict": "INCLUDED (tertiary, 3 rows: ny8+ny16 pair + flat)",
            "reason": "Intersection of BOTH no-trust zones = maximal v2 "
                      "variance (observed per-axis errors 17% and 18-60%). "
                      "v2 predicts its feasible-grid MAX at 50 nm there "
                      "(12.24, +30% over 9.41 at lod=0.5); measured h/d=1.0 "
                      "data shows a mild +6.2% gradient toward small lam "
                      "(2.634 @0.25 vs 2.480 @0.5, both above eta_pfa) — "
                      "the pair measures whether that gradient AMPLIFIES "
                      "with groove depth as v2 claims, which decides where "
                      "iteration 3 pushes. Slope pi*h/lam=20.1 -> ny8 "
                      "alone would be mesh-soft; own G8 pair."},
        "c_25nm_gap_feasibility": {
            "verdict": "INCLUDED (secondary, 3 rows @ny8)",
            "reason": "Opens the ABSOLUTE E/A objective: ref(Au,25nm)="
                      "-6.203e-6 J/m2 = 5.03x ref(Au,50nm). If eta "
                      "gap-transfers (v2 assumption, measured only at "
                      "{50,100} nm), the TRUSTED-zone row (0.5,1.0) already "
                      "beats the sweep-004 absolute record: -1.54e-5 "
                      "(measured-eta transfer 2.480) to -1.64e-5 (v2 2.651) "
                      "vs -1.418e-5 J/m2, u ~ -615 to -657 J/m3; the boundary row "
                      "(0.5,1.6) projects -7.1e-5 J/m2, u=-2854 J/m3 (10x "
                      "record). 3 rows test gap-invariance at ~2% LOO "
                      "precision. All rows carry gap_extrapolation flags.",
            "constraint_note": "at 25 nm: hod_max=1.6 exactly (min gap "
                               "5 nm boundary), lod_min=0.4 -> lam/d=0.25 "
                               "infeasible at this gap"},
        "d_sphere_plate": {
            "verdict": "EXCLUDED from sweep-005 — already queued as T1-07",
            "reason": "scripts/run_t1_sphereplate.py exists (staged "
                      "bring-up: --budget/--timing-probe/--pec-anchor, "
                      "PFA gate 15%). Running it inside sweep-005 would "
                      "duplicate the queue task and fight the one-container "
                      "rule. High family-transfer EIG, wrong vehicle."},
        "mandated_mesh_ladder": {
            "verdict": "PRIMARY (4 rows: ny32 pair + Si ny16 pair)",
            "reason": "T1-03 unlock path: the h/d>=1.6 zone (which contains "
                      "the measured optimum) is untrainable until the truth "
                      "is mesh-converged — the ladder converts 4 existing "
                      "mesh-soft rows into v3 training data, worth more per "
                      "row than any new geometry. Richardson from "
                      "ny8=11.502/ny16=14.231: p=2 -> 15.14, p=1 -> 16.96; "
                      "eta_pfa(0.8)=16.98 is a reference, not a bound "
                      "(measured eta > PFA by 7-14% at lam/d<=0.5, h/d=1.0). "
                      "Pre-register eta(ny32) in (14.23, 17.0], point "
                      "estimate 15.1, convergence gate |ny32-ny16|/ny16 "
                      "< 10%. Si ny16 tests whether the measured Si>Au "
                      "ranking inversion is physics or mesh artifact."},
    },
    "decision": "sweep-005 = mesh-convergence ladder (primary) + 25 nm gap "
                "feasibility (secondary) + lod0.25/hod1.6 corner pair "
                "(tertiary). 10 rows, est. 7.5-11.5 h wall (ny32 row alone "
                "3.8-7.5 h, timeout 28800 s).",
}

# ------------------------------------------------- sweep-005 grid + predreg
# (material, gap_nm, lod, hod, ny) — flats before corrugated, cheap tiers first
SWEEP5_GRID = [
    ("Au", 25, 0.5, 0.0, 8),
    ("Au", 25, 0.5, 1.0, 8),
    ("Au", 25, 0.5, 1.6, 8),
    ("Au", 50, 0.25, 1.6, 8),
    ("Au", 50, 0.25, 0.0, 16),
    ("Au", 50, 0.25, 1.6, 16),
    ("Si", 50, 0.5, 0.0, 16),
    ("Si", 50, 0.5, 1.6, 16),
    ("Au", 50, 0.5, 0.0, 32),
    ("Au", 50, 0.5, 1.6, 32),
]

# pre-registered per-row hypotheses beyond the bare v2 number
ROW_NOTES = {
    ("Au", 25, 0.5, 1.0, 8):
        "gap-transfer test in the TRUSTED (lod,hod) box: hypothesis "
        "eta(25nm) = eta(50nm) = 2.480 MEASURED (sweep-002), within ~10%. "
        "If it holds, E/A = -1.54e-5 J/m2 beats the sweep-004 absolute "
        "record (-1.418e-5). v2 point prediction 2.651 (its known +6.9% "
        "high bias at this point).",
    ("Au", 25, 0.5, 1.6, 8):
        "feasibility-boundary row (min local gap exactly 5 nm). Floor "
        "hypothesis eta>=11.5 (50 nm ny8 floor) -> E/A ~ -7.1e-5 J/m2, "
        "u ~ -2854 J/m3. Mesh-soft AND gap-extrapolated: exploratory.",
    ("Au", 50, 0.25, 1.6, 8):
        "gradient-amplification test: v2 says 12.24 (+30% over 9.41 at "
        "lod=0.5); measured h/d=1.0 gradient is only +6.2% (2.634 vs "
        "2.480). Test: eta8(0.25,1.6) vs eta8(0.5,1.6)=11.50.",
    ("Au", 50, 0.25, 1.6, 16):
        "own G8 pair (slope 20.1 — expect mesh shift >= the +23.7% seen "
        "at slope 10).",
    ("Si", 50, 0.5, 1.6, 16):
        "material-independent-mesh-shift hypothesis: 12.445*1.2373=15.40. "
        "Ranking pre-registration: Si stays above Au(ny16)=14.23 iff the "
        "sweep-004 inversion is real physics.",
    ("Au", 50, 0.5, 1.6, 32):
        "mesh ladder anchor: pre-register eta(ny32) in (14.23, 17.0], "
        "Richardson p=2 point estimate 15.14 (p=1 would give 16.96). "
        "eta_pfa(0.8)=16.98 is NOT a strict bound here — measured eta "
        "exceeds PFA by 7-14% at lam/d<=0.5, h/d=1.0; only eta > 1.3x PFA "
        "would be suspect. Gate: |ny32-ny16|/ny16 < 10% => h/d=1.6 zone "
        "unlocked for v3 training.",
}


def build_predictions():
    rows = []
    for mat, gap, lod, hod, ny in SWEEP5_GRID:
        assert feasible(gap, lod, hod), f"infeasible: {mat} {gap} {lod} {hod}"
        if hod == 0.0:
            rows.append({"material": mat, "gap_nm": gap, "lam_over_d": lod,
                         "h_over_d": 0.0, "ny_per_lam": ny, "role":
                         "flat baseline (G2 sign/Lifshitz anchor)",
                         "flags": no_trust_flags(gap, lod, 1e-9)[-1:]
                         if gap not in MEASURED_GAPS_NM else []})
            continue
        rec = evaluate(mat, gap, lod, hod)
        rec["ny_per_lam"] = ny
        if ny >= 16:
            rec["flags"].append(f"mesh_ladder:ny{ny} convergence row")
        note = ROW_NOTES.get((mat, gap, lod, hod, ny))
        if note:
            rec["pre_registered_hypothesis"] = note
        # explicit scoreable point predictions AT this row's mesh level
        if (mat, gap, lod, hod, ny) == ("Si", 50, 0.5, 1.6, 16):
            rec["eta_pred_at_this_ny"] = round(12.445246382058604
                                               * MESH_SHIFT_16_8, 3)  # 15.399
        elif (mat, gap, lod, hod, ny) == ("Au", 50, 0.5, 1.6, 32):
            rec["eta_pred_at_this_ny"] = round(G8_NY16
                                               + (G8_NY16 - G8_NY8) / 3, 3)
        elif (mat, gap, lod, hod, ny) == ("Au", 25, 0.5, 1.6, 8):
            rec["eta_floor_hypothesis"] = 11.502  # 50 nm ny8 floor transfers
        # uncertainty band by zone (honest: LOO is not untouched holdout)
        if any(f.startswith("no_trust:h/d>=1.6") for f in rec["flags"]):
            rec["uncertainty"] = ("v2 err 18-60% observed in this zone "
                                  "(sweep-004 scoring); measured priors "
                                  "mesh-soft >= +24%")
        elif any(f.startswith("no_trust:lam") for f in rec["flags"]):
            rec["uncertainty"] = "v2 err ~14-17% in this zone"
        else:
            rec["uncertainty"] = ("LOO CV median 2.2% / max 15.6% in-domain; "
                                  "+ unmeasured gap-transfer error if flagged")
        rows.append(rec)
    return rows


def main() -> int:
    scan = scan_domain()
    preds = build_predictions()
    out = {
        "purpose": "T1 loop iteration 2: pre-registered sweep-005 rows. "
                   "Model = v2 ridge (v3 retrain gate FAILED 2.70%>2.22%, "
                   "v2 kept) + measured sweep-002/003/004 truth overrides.",
        "constraints": {
            "min_feature_m": MIN_FEATURE_M,
            "rules": ["C1: d-h/2 >= 5nm  ->  hod <= 2*(1-5/gap_nm)",
                      "C2: lam/2 >= 5nm  ->  lod >= 10/gap_nm"],
            "hod_max_by_gap": {g: round(hod_max(g), 4) for g in
                               (25, 32, 40, 50, 63, 79, 100)},
            "lod_min_by_gap": {g: round(lod_min(g), 4) for g in
                               (25, 32, 40, 50, 63, 79, 100)},
            "note": "h/d>=2.0 infeasible at every gap; gap<25nm forbids "
                    "h/d>=1.6; lam/d=0.25 infeasible below gap 40 nm"},
        "gap_extrapolation_policy": "eta measured ONLY at gaps {50,100} nm; "
                                    "any other gap carries an explicit "
                                    "gap_extrapolation flag per row",
        "domain_scan": scan,
        "axis_decision_expected_information": AXIS_DECISION,
        "sweep_005_rows": preds,
        "qi_f3": "static Casimir configurations: no Ford-Roman sampling-time "
                 "bound applies; structural cap = PEC at min local gap "
                 "(pec_bound_ratio_min_gap per candidate, all << 1). Any "
                 "QI-violating solver output is a BUG (F3).",
        "cost_plan_s": {"ny8_rows_est": [240, 600, 1000, 1000],
                        "ny16_rows_est": [750, 3400, 750, 3400],
                        "ny32_rows_est": [2500, "13600-27000 (timeout 28800)"],
                        "total_est_h": "7.5-11.5"},
    }
    dest = REPO / "data" / "t1_surrogate" / "sweep-005-predictions.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")

    for tag in ("best_eta_any", "best_eta_trusted", "best_measured_floor",
                "best_E_per_A_any", "best_E_per_A_trusted"):
        r = scan[tag]
        print(f"{tag}: {r['material']} gap={r['gap_nm']}nm "
              f"lod={r['lam_over_d']:g} hod={r['h_over_d']:g} "
              f"eta={r['eta']:.3f} [{r['eta_source']}] "
              f"E/A={r['E_per_A_J_m2']:.3e} u={r['u_mean_J_m3']:.1f} "
              f"flags={len(r['flags'])}")
    print(f"\nsweep-005 rows: {len(preds)} "
          f"({sum(1 for r in preds if r['h_over_d'] > 0)} corrugated)")
    for r in preds:
        if r["h_over_d"] > 0:
            print(f"  {r['material']:4s} {r['gap_nm']:>3}nm "
                  f"lod={r['lam_over_d']:<5g}hod={r['h_over_d']:<4g}"
                  f"ny{r['ny_per_lam']:<3} eta={r['eta']:7.3f} "
                  f"[{r['eta_source']}] E/A={r['E_per_A_J_m2']:.3e}"
                  + (" GAP-EXTRAP" if any("gap_extrapolation" in f
                                          for f in r["flags"]) else ""))
    print(f"wrote {dest.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
