#!/usr/bin/env python3
"""T1 search loop, propose step — iteration 3 (sweep-006 pre-registration).

Iterations 1-2 are archived in git history + their untouched outputs
(data/t1_surrogate/sweep-00{4,5}-predictions.json). Iteration-3 inputs:
  - v2 eta-ridge (data/surrogate/eta_ridge.json) — the SECOND v3 retrain
    gate also FAILED (2026-07-13: best pooled form 4.05%/32.9% vs gate
    2.22%/16%), so v2 stays production. The failure is a DATA problem,
    not a form problem: with only 3 mesh-converged h/d=1.6 rows and ONE
    trusted 25 nm row, LOO at those rows is a leave-out-the-only-example
    extrapolation test. Sweep-006 exists to fix exactly that.
  - Measured SCUFF truth from sweeps 002..005 (etas override the model
    wherever measured; finest ny wins; G8-flagged rows accepted — the
    flag indicts their ny8 partner).

Sweep-005 learnings ENCODED here:
  L1 gap-dependence is REAL and depth-coupled: eta(25nm)/eta(50nm) =
     0.899 at h/d=1.0 but 0.720 at h/d=1.6 (both ny8, Au lod0.5) — v2's
     gap-invariance (an in-domain {50,100} nm observation) breaks below
     50 nm. Two candidate forms pre-registered: dlog10(eta) = g*a*h
     (a=0.154) vs g*(a*h + b*h^2) (a=-0.084, b=0.238), g=log10(gap/50).
  L2 the lod=0.25 gradient is real but ~half of v2's claim: measured
     +17.8% (ny8) / +13.4% (ny16) at hod=1.6 vs v2's +30%; +6.2% at
     hod=1.0. v2 underpredicted the corner by 9.7% (sweep-005 median).
  L3 25 nm gap rows own the ABSOLUTE objective: measured
     E/A = -5.13e-5 J/m2, u = -2054 J/m3 at (Au, 25nm, 0.5, 1.6, ny8)
     = 41.7x the S2 target row — and that value is mesh-SOFT (biased
     low ~24% at slope 10), so the truth is deeper still.
  L4 mesh ladder CONVERGED: ny8 -> ny16 -> ny32 = 11.502 -> 14.231 ->
     15.310 at the (Au,50,0.5,1.6) corner (+23.7%, then +7.6% < 10%
     gate; Richardson prereg 15.14 landed 1.1% off). ny16 is the
     workhorse tier at slope > ~8 (residual ~6-9% low); ny8 stays fine
     below slope ~8 and for flats (0.5% converged).

Constraints unchanged (CLAUDE.md, >= 5 nm):
  C1  min local gap      d - h/2 = d*(1 - hod/2) >= 5 nm
  C2  min lateral feature lam/2  = d*lod/2       >= 5 nm
  hod_max(gap) = 2*(1 - 5nm/gap): 1.6 @25nm, 1.8 @50nm, 1.9 @100nm.
  lod_min(gap) = 10nm/gap: lam/d = 0.25 infeasible below gap 40 nm.

QI/F3: static Casimir configurations — no Ford-Roman sampling-time bound
applies; the structural cap is PEC at the min local gap (A5). PFA is a
strict reference only at lam/d >= 4 (G5); measured eta exceeds eta_pfa
by 7-14% at lam/d <= 0.5 — physics, not a bug.

Output: data/t1_surrogate/sweep-006-predictions.json (pre-registered,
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
MEASURED_GAPS_NM = (50, 100)     # eta gap-dependence DENSELY measured here
SINGLE_POINT_GAPS_NM = (25,)     # n=2 rows (1 trusted): flagged, not blind
SWEEPS = ("sweep-002.jsonl", "sweep-003.jsonl", "sweep-004.jsonl",
          "sweep-005.jsonl")

# mesh ladder facts (G8, sweeps 004+005) at (Au, 50nm, lod0.5, hod1.6):
LADDER = {8: 11.50169291622483, 16: 14.230742368783023, 32: 15.310040540042488}
MESH_SHIFT_16_8_AU = LADDER[16] / LADDER[8]                  # 1.2373
MESH_SHIFT_16_8_SI = 15.556210822788994 / 12.445246382058604  # 1.2500
MESH_SHIFT_32_16 = LADDER[32] / LADDER[16]                   # 1.0758 (< 1.10)

# L1 gap-coupling forms fit to the two measured 25-vs-50 nm ratios
# (Au lod0.5: 0.8989 @hod1.0, 0.7197 @hod1.6, both ny8):
GAP_G25 = np.log10(25.0 / 50.0)                              # -0.3010
GAP_LIN_A = 0.1538            # dlog10 = g * A*h        (1-pt fit @hod1.0)
GAP_QUAD_A, GAP_QUAD_B = -0.0840, 0.2378   # dlog10 = g*(A*h + B*h^2) (2-pt)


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


def gap_corrected_eta(eta50, hod, gap_nm, form="quad"):
    """L1 candidate gap corrections applied to a 50 nm eta value."""
    g = np.log10(gap_nm / 50.0)
    if form == "lin":
        dlog = g * GAP_LIN_A * hod
    else:
        dlog = g * (GAP_QUAD_A * hod + GAP_QUAD_B * hod * hod)
    return float(eta50 * 10.0 ** dlog)


def eta_pfa(a):  # a = h/(2d); exact lam/d >> 1 limit (sweep-002 design §5)
    return (2 + a**2) / (2 * (1 - a**2) ** 2.5)


def load_measured():
    """Measured corrugated etas keyed (mat, gap, lod, hod) -> {ny: eta}.

    G8-flagged QC_FLAG rows are accepted: the flag indicts the mesh-soft
    ny8 partner, not the finer row that carries it (sweep-005 audit).
    """
    out = {}
    for name in SWEEPS:
        for ln in (REPO / "data" / "t1_surrogate" / name).read_text().splitlines():
            row = json.loads(ln)
            g8_flag = (row["status"] == "QC_FLAG"
                       and str(row.get("bug", "")).startswith("G8:"))
            if row["status"] != "ok" and not g8_flag:
                continue
            if "eta" not in row or row["nwave"] != 2:
                continue
            ny = row.get("protocol", {}).get("ny_per_lam", 8)
            key = (row["material"], row["gap_nm"],
                   row["lam_over_d"], row["h_over_d"])
            out.setdefault(key, {})[ny] = row["eta"]
    return out


MEASURED = load_measured()


def slope(lod, hod):
    """Groove aspect pi*h/lam — the mesh-difficulty parameter (G8)."""
    return np.pi * hod / lod


def no_trust_flags(gap_nm, lod, hod, ny=8):
    """Machine-readable form of eta_ridge.json's no_trust zones (2026-07-13)."""
    flags = []
    if hod >= 1.6 and ny < 16:
        flags.append("no_trust:h/d>=1.6 at ny8 (mesh-soft, biased 19-25% "
                     "low; ny16/ny32 ladder-converged)")
    if lod <= 0.25 and hod >= 1.0:
        flags.append("no_trust:lam/d=0.25 at h/d>=1.0 (v2 underpredicts "
                     "~10-14%; measured gradient ~half of v2's claim)")
    if gap_nm in SINGLE_POINT_GAPS_NM:
        flags.append("gap_single_point:eta(25nm) measured at ONE trusted "
                     "row (0.899x of 50nm at hod1.0); depth-coupling from "
                     "one ny8-soft pair — L1 forms are hypotheses")
    elif gap_nm not in MEASURED_GAPS_NM:
        flags.append("gap_extrapolation:eta unmeasured at this gap "
                     "(v2 has no gap feature)")
    if ny < 16 and slope(lod, hod) > 8.0 and hod < 1.6:
        flags.append(f"mesh_watch:slope {slope(lod, hod):.1f} > 8 at ny8 — "
                     "shift unmeasured below hod 1.6")
    return flags


def evaluate(material, gap_nm, lod, hod, ny=8):
    """One candidate record: eta (measured override > v2), E/A, u, flags."""
    meas = MEASURED.get((material, gap_nm, lod, hod), {})
    if meas:
        ny_best = max(meas)
        eta, src = meas[ny_best], f"measured(ny{ny_best})"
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
           "flags": no_trust_flags(gap_nm, lod, hod, ny)}
    if lod >= 4.0 and rec["eta_over_pfa"] > 1.0:
        rec["flags"].append("QC:eta above PFA in the PFA-valid regime "
                            "(lam/d>=4) — treat as suspect")
    if abs(rec["min_local_gap_nm"] - 5.0) < 1e-9:
        rec["flags"].append("min_feature_boundary:min local gap exactly 5 nm")
    return rec


def is_trusted(rec):
    """Trusted = mesh-adequate measured truth, or v2 inside the LOO box at a
    densely-measured gap, outside every no-trust zone."""
    if any(f.startswith(("no_trust", "gap_extrapolation", "gap_single_point"))
           for f in rec["flags"]):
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
    # measured absolute champion: (Au, 25nm, 0.5, 1.6) is ny8-SOFT — a floor
    champ = dict(evaluate("Au", 25, 0.5, 1.6))
    champ.update({
        "eta_source": "measured(ny8) FLOOR",
        "measured_by_ny": MEASURED[("Au", 25, 0.5, 1.6)],
        "note": "mesh-soft, biased LOW (~24% at slope 10.1 per the 50 nm "
                "ladder); quote as eta >= 8.28, E/A <= -5.13e-5 J/m2, "
                "u <= -2054 J/m3 (41.7x S2 target row). Sweep-006 row 6 "
                "converges it at ny16."})
    return {"n_candidates": len(cands),
            "best_eta_any": by_eta[0], "best_eta_trusted":
                max(trusted, key=lambda r: r["eta"]),
            "best_eta_measured": max(
                (c for c in cands if c["eta_source"].startswith("measured")),
                key=lambda r: r["eta"]),
            "absolute_champion_measured_floor": champ,
            "best_E_per_A_any": by_ea[0], "best_E_per_A_trusted":
                min(trusted, key=lambda r: r["E_per_A_J_m2"]),
            "top5_E_per_A": by_ea[:5]}


# ------------------------------------------------------- axis decision (EIG)
AXIS_DECISION = {
    "candidates": {
        "a_25nm_gap_coverage": {
            "verdict": "PRIMARY (5 rows: Au hod {0.5, 1.3} ny8 + Au hod1.6 "
                       "ny16 pair-completion + Si hod1.0 ny8 + Si flat)",
            "reason": "Highest EIG per row on BOTH open questions. (i) The "
                      "gap feature is unfittable at n=1 trusted 25 nm row — "
                      "the v3 gate cannot pass without these rows; hod 0.5 "
                      "and 1.3 discriminate the L1 lin-vs-quad forms "
                      "(predictions differ 4-7%); Si hod1.0 tests material "
                      "universality of the gap ratio. (ii) The ABSOLUTE "
                      "objective lives at 25 nm (L3): the champion row is "
                      "ny8-soft — its ny16 upgrade (est +24%) puts the "
                      "record near -6.4e-5 J/m2, u ~ -2540 J/m3, AND makes "
                      "the champion trainable."},
        "b_lod025_gradient": {
            "verdict": "SECONDARY (1 row: Au 50nm lod0.25 hod1.0 ny16)",
            "reason": "L2: v2 underpredicts the lod0.25 column ~10-14%; the "
                      "hod1.0 point (measured 2.634 @ny8) is mesh-unmeasured "
                      "at slope 12.6 > the 10.1 that failed G8. One ny16 row "
                      "both mesh-converges the gradient's low end and gives "
                      "the v3 pool a lod0.25 row OUTSIDE the corner. Flat "
                      "ny16 baseline reused from sweep-005 (zero cost).",
        },
        "c_hod16_zone_completion": {
            "verdict": "PRIMARY-EQUAL (4 rows: SiO2 + Si-lod0.25 corners "
                       "at ny16 with their flats)",
            "reason": "The v3 retrain's worst LOO errors (30.8-32.9% Si, "
                      "14.6-23.8% Au-corner) are leave-out-the-only-example "
                      "artifacts: 3 converged h/d=1.6 rows across 3 "
                      "materials cannot cross-validate. SiO2 ny16 completes "
                      "the material triplet (tests p-scaling of the mesh "
                      "shift: Au +23.7%, Si +25.0%, SiO2 pre-reg +24.4%); "
                      "Si lod0.25 ny16 is a SEPARABILITY test — material "
                      "ratio x lod ratio predict 17.63 two independent "
                      "ways; agreement within ~5% would validate "
                      "multiplicative structure the ridge can exploit."},
        "d_ny32_insurance": {
            "verdict": "EXCLUDED — EIG per hour too low this iteration",
            "reason": "A second ny32 row (e.g. the lod0.25 corner) costs "
                      "3.7-7.5 h alone for one residual-softness datum; the "
                      "ladder already converged at slope 10.1 and every new "
                      "ny16 row inherits that calibration (~6-9% residual, "
                      "biased low — conservative for floors). Revisit if "
                      "sweep-006 G8 pairs show slope-dependent surprises."},
        "e_sphere_plate": {
            "verdict": "EXCLUDED from sweep-006 — queued as T1-07",
            "reason": "Separate task/vehicle; one-container rule."},
    },
    "decision": "sweep-006 = 25 nm gap coverage (5 rows) + h/d=1.6 zone "
                "completion (4 rows) + lod0.25 mesh row (1 row) + 1 shared "
                "Au-25 ny16 flat = 11 rows, est ~5.5 h wall (all rows "
                "<= 3800 s; no ny32).",
}

# ------------------------------------------------- sweep-006 grid + predreg
# (material, gap_nm, lod, hod, ny) — flats before their corrugated rows,
# cheap tiers first. Flats reused from sweep-005 where (mat,gap,lod,ny)
# matches: Au-25nm-lod0.5 ny8, Au-50nm-lod0.25 ny16 (runner must preload).
SWEEP6_GRID = [
    ("Si", 25, 0.5, 0.0, 8),
    ("Si", 25, 0.5, 1.0, 8),
    ("Au", 25, 0.5, 0.5, 8),      # flat: reuse sweep-005 ny8
    ("Au", 25, 0.5, 1.3, 8),      # flat: reuse sweep-005 ny8
    ("Au", 25, 0.5, 0.0, 16),
    ("Au", 25, 0.5, 1.6, 16),
    ("Au", 50, 0.25, 1.0, 16),    # flat: reuse sweep-005 ny16
    ("SiO2", 50, 0.5, 0.0, 16),
    ("SiO2", 50, 0.5, 1.6, 16),
    ("Si", 50, 0.25, 0.0, 16),
    ("Si", 50, 0.25, 1.6, 16),
]

# measured anchors used in the hypotheses below (all sweep-002/004/005)
ETA_AU50 = {0.5: 1.3064, 1.0: 2.4795, 1.3: 4.6807}       # lod0.5 ny8
ETA_SI50_H10 = 2.3540                                     # lod0.5 ny8
ETA_AU25_H16_NY8 = 8.2775
ETA_SIO2_H16_NY8 = 8.2934
ETA_AU_CORNER_NY16 = 16.1315                              # lod0.25 hod1.6
ETA_SI_H16_NY16 = 15.5562                                 # lod0.5 hod1.6
ETA_AU25_H10 = 2.2289

ROW_NOTES = {
    ("Si", 25, 0.5, 1.0, 8):
        "material-universality of the gap ratio: hypothesis eta = "
        f"{ETA_SI50_H10} * 0.8989 = 2.116 (Au-measured ratio transfers "
        "to Si). v2 (gap-blind) would say 2.354-ish; >10% deviation "
        "from 2.116 means the gap coupling is material-dependent "
        "(p-coupled g-feature needed).",
    ("Au", 25, 0.5, 0.5, 8):
        "L1 form discrimination, low-depth end: lin form predicts "
        f"{ETA_AU50[0.5]}*0.948 = 1.238; quad form {ETA_AU50[0.5]}*0.988 "
        "= 1.291 (4.3% apart; both below the 50 nm value 1.306). "
        "ny8 trusted here (slope 3.1).",
    ("Au", 25, 0.5, 1.3, 8):
        "L1 form discrimination, mid-depth: lin predicts "
        f"{ETA_AU50[1.3]}*0.871 = 4.077; quad {ETA_AU50[1.3]}*0.816 = "
        "3.821 (6.7% apart). slope 8.2 — mesh_watch flag; the 50 nm "
        "anchor is the sweep-004 h/d=1.3 row that validated v2 at "
        "0.25%/2.4%, so a shift here is attributable to gap physics "
        "modulo the (unmeasured) ny shift at slope 8.",
    ("Au", 25, 0.5, 1.6, 16):
        "CHAMPION CONVERGENCE row: mesh-shift transfer hypothesis "
        f"eta(ny16) = {ETA_AU25_H16_NY8} * {MESH_SHIFT_16_8_AU:.4f} = "
        "10.241, pre-reg interval (8.28, 12.0]. If it lands: E/A = "
        "-6.35e-5 J/m2, u = -2540 J/m3 = 51x S2 target row (new "
        "absolute record, still internal-only). Own G8 pair vs the "
        "sweep-005 ny8 row; gate dev < 25% expected (soft->converged).",
    ("Au", 50, 0.25, 1.0, 16):
        "L2 mesh row: ny8 measured 2.634 at slope 12.6 (> the 10.1 that "
        "failed G8) — shift unmeasured below hod1.6. Pre-reg interval "
        "[2.634, 3.26] (0 to +23.7%), point estimate +12% -> 2.95. "
        "Also: first lod0.25 row outside the corner for the v3 pool.",
    ("SiO2", 50, 0.5, 1.6, 16):
        "material triplet completion at the corner: material-independent "
        f"mesh-shift hypothesis eta = {ETA_SIO2_H16_NY8} * 1.244 = "
        "10.32 (Au +23.7%, Si +25.0% -> mean +24.4%). Tests p-scaling "
        "of the mesh shift; makes SiO2's only h/d=1.6 row trainable. "
        "Ranking pre-reg: SiO2 stays LAST (8.29 ny8 << Au/Si).",
    ("Si", 50, 0.25, 1.6, 16):
        "SEPARABILITY test: material ratio (Si/Au @lod0.5 ny16 = "
        f"{ETA_SI_H16_NY16}/14.2307 = 1.0931) x Au corner "
        f"({ETA_AU_CORNER_NY16}) = 17.63; identically, lod ratio "
        "(16.1315/14.2307 = 1.1336) x Si (15.5562) = 17.63. Both "
        "hypotheses collapse to the same number by construction — "
        "measured deviation from 17.63 IS the non-separability "
        "measure. Within ~5% => multiplicative structure holds and "
        "the ridge's h*l / p*h cross-terms are the right basis.",
}


def build_predictions():
    rows = []
    for mat, gap, lod, hod, ny in SWEEP6_GRID:
        assert feasible(gap, lod, hod), f"infeasible: {mat} {gap} {lod} {hod}"
        if hod == 0.0:
            rows.append({"material": mat, "gap_nm": gap, "lam_over_d": lod,
                         "h_over_d": 0.0, "ny_per_lam": ny, "role":
                         "flat baseline (G2 sign/Lifshitz anchor)",
                         "flags": []})
            continue
        rec = evaluate(mat, gap, lod, hod, ny=ny)
        rec["ny_per_lam"] = ny
        if ny >= 16:
            rec["flags"].append(f"mesh_ladder:ny{ny} convergence row")
        note = ROW_NOTES.get((mat, gap, lod, hod, ny))
        if note:
            rec["pre_registered_hypothesis"] = note
        # explicit scoreable point predictions AT this row's mesh level
        pt = {
            ("Si", 25, 0.5, 1.0, 8): 2.116,
            ("Au", 25, 0.5, 0.5, 8): 1.265,   # midpoint of lin/quad forms
            ("Au", 25, 0.5, 1.3, 8): 3.949,   # midpoint of lin/quad forms
            ("Au", 25, 0.5, 1.6, 16): 10.241,
            ("Au", 50, 0.25, 1.0, 16): 2.95,
            ("SiO2", 50, 0.5, 1.6, 16): 10.32,
            ("Si", 50, 0.25, 1.6, 16): 17.63,
        }.get((mat, gap, lod, hod, ny))
        if pt is not None:
            rec["eta_pred_at_this_ny"] = pt
            ref = lifshitz_E_per_A(gap * 1e-9, EPS[mat])
            rec["E_per_A_pred_J_m2"] = pt * ref
            rec["u_pred_J_m3"] = pt * ref / (gap * 1e-9)
        rows.append(rec)
    return rows


def main() -> int:
    scan = scan_domain()
    preds = build_predictions()
    out = {
        "purpose": "T1 loop iteration 3: pre-registered sweep-006 rows. "
                   "Model = v2 ridge (2nd v3 gate FAIL 2026-07-13: "
                   "4.05%/32.9% vs 2.22%/16% — a DATA gap, not a form "
                   "gap) + measured sweep-002..005 truth overrides.",
        "v3_unblock_criteria": [
            "gap feature: >= 4 trusted 25 nm corrugated rows spanning "
            "hod 0.5-1.6 (this sweep delivers 5 incl. 1 Si)",
            "h/d=1.6 zone: >= 2 mesh-converged rows per material so LOO "
            "is interpolation (this sweep: Au 3, Si 2, SiO2 1 -> SiO2 "
            "still single; accepted, its ny8 anchor bounds the shift)",
            "lod=0.25 column: >= 1 mesh-converged row outside the corner "
            "(this sweep delivers hod1.0 ny16)"],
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
        "gap_policy": "eta densely measured at {50,100} nm; 25 nm has ONE "
                      "trusted row + one ny8-soft row (L1 forms are "
                      "2-point hypotheses); all other gaps blind "
                      "extrapolation and flagged",
        "domain_scan": scan,
        "axis_decision_expected_information": AXIS_DECISION,
        "sweep_006_rows": preds,
        "flat_reuse": {
            "policy": "runner preloads flat baselines from sweep-005 "
                      "where (material, gap, lod, ny) matches — config "
                      "hash must match (same protocol constants)",
            "reused": ["Au-25nm-lod0.5-hod0.0-w2 (ny8, sweep-005)",
                       "Au-50nm-lod0.25-hod0.0-w2-ny16 (sweep-005)"]},
        "qi_f3": "static Casimir configurations: no Ford-Roman sampling-time "
                 "bound applies; structural cap = PEC at min local gap "
                 "(pec_bound_ratio_min_gap per candidate, all << 1). Any "
                 "QI-violating solver output is a BUG (F3).",
        "cost_plan_s": {
            "per_row_est": {"ny8_flat": 360, "ny8_corr": "600-1000",
                            "ny16_flat": "720-850", "ny16_corr": "3400-3800"},
            "row_count": {"total": 11, "corrugated": 7, "flats_new": 4,
                          "flats_reused": 2},
            "total_est_s": "~19000-21000", "total_est_h": "~5.3-5.8",
            "timeouts_s": {"ny8": 7200, "ny16": 10800}},
    }
    dest = REPO / "data" / "t1_surrogate" / "sweep-006-predictions.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")

    for tag in ("best_eta_any", "best_eta_trusted", "best_eta_measured",
                "absolute_champion_measured_floor",
                "best_E_per_A_any", "best_E_per_A_trusted"):
        r = scan[tag]
        print(f"{tag}: {r['material']} gap={r['gap_nm']}nm "
              f"lod={r['lam_over_d']:g} hod={r['h_over_d']:g} "
              f"eta={r['eta']:.3f} [{r['eta_source']}] "
              f"E/A={r['E_per_A_J_m2']:.3e} u={r['u_mean_J_m3']:.1f} "
              f"flags={len(r['flags'])}")
    print(f"\nsweep-006 rows: {len(preds)} "
          f"({sum(1 for r in preds if r['h_over_d'] > 0)} corrugated)")
    for r in preds:
        if r["h_over_d"] > 0:
            pt = r.get("eta_pred_at_this_ny")
            print(f"  {r['material']:4s} {r['gap_nm']:>3}nm "
                  f"lod={r['lam_over_d']:<5g}hod={r['h_over_d']:<4g}"
                  f"ny{r['ny_per_lam']:<3}"
                  + (f" pred={pt:7.3f}" if pt else " " * 13)
                  + f" [{r['eta_source']}]")
    print(f"wrote {dest.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
