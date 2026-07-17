#!/usr/bin/env python3
"""T1 iteration-4 propose: sweep-007 pre-registration (hybrid-v3 era).

Sweep-007 has two jobs, and the split is deliberate:

1. CONFIRMATION — measure the five hybrid-v3 gate rows that were frozen
   in data/t1_surrogate/sweep-007-hybrid-prereg.json on 2026-07-15,
   BEFORE any of them was measured. Their predictions and thresholds
   are COPIED VERBATIM here (never regenerated: regenerating a prereg
   after the model or pool changes would un-freeze it).

2. PUSH — two new rows the axis analysis (docs/t1-sweep-007-design.md)
   ranks highest on reward x information:
   - (Au, 10 nm, lod 1.0, hod 1.0, ny8): the DOUBLE feasibility
     boundary (min local gap AND min lateral feature both exactly
     5 nm). Hybrid R4/T2 with the lin and quad gap forms agreeing to
     2.3% despite a 2.3x extrapolation in g — and the projected
     E/A = -8.2e-5 J/m2 (u = -8171 J/m3) beats the champion 1.27x
     (3.2x on density), ~66x the S2 target row.
   - (Au, 50 nm, lod 0.5, hod 1.8, ny16): deepest feasible groove at
     50 nm (min local gap exactly 5 nm). Hybrid tier T4 — NO-TRUST,
     pre-registered as a discriminator: constant-log-slope floor
     eta ~ 28 vs PFA-fraction transfer eta ~ 80 (2.9x spread). This
     row needs the G1 eta band raised; the runner uses the PFA-anchored
     band hi = 1.3 * eta_pfa(hod/2) (the sweep-005 "only > 1.3x PFA is
     suspect" rule), which this script records per row.

Deferred axes (recorded with reasons, not measured): lod = 0.125
(needs gap >= 80 nm, groove slope pi*h/lam = 40 — mesh cost explodes
while the measured lod-gradient is shrinking, +13.4% at the corner);
16 nm intermediate gap (redundant if 10 nm + 25 nm both land — the
forms interpolate); free-form level-set (Phase-2 infrastructure item,
blueprint 40 — not a sweep row).

Output: data/t1_surrogate/sweep-007-predictions.json
Run:    python scripts/t1_propose_sweep7.py     (no Docker)
"""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data" / "t1_surrogate"
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "surrogate" / "src"))
from lifshitz_ref import EPS, lifshitz_E_per_A, pec        # noqa: E402
from run_t1_sweep2 import eta_pfa                          # noqa: E402
from surrogate.hybrid_v3 import HybridV3                   # noqa: E402

MIN_FEATURE_M = 5e-9


def hod_max(gap_nm):
    return 2.0 * (1.0 - 5.0 / gap_nm)


def lod_min(gap_nm):
    return 10.0 / gap_nm


def econ(mat, gap_nm, eta):
    ref = lifshitz_E_per_A(gap_nm * 1e-9, EPS[mat])
    return {"E_per_A_J_m2": eta * ref, "u_mean_J_m3": eta * ref / (gap_nm * 1e-9)}


def main() -> int:
    frozen = json.loads((DATA / "sweep-007-hybrid-prereg.json").read_text())
    hyb = HybridV3.from_sweeps((2, 3, 4, 5, 6))

    # ---- confirmation rows: verbatim from the frozen gate ----------------
    gate_rows = []
    for r in frozen["rows_trusted"]:
        row = dict(r)
        row["role"] = "hybrid-v3 confirmation gate (frozen 2026-07-15)"
        row.update(econ(r["material"], r["gap_nm"], r["eta_pred"]))
        gate_rows.append(row)
    nt = dict(frozen["row_no_trust"])
    nt["role"] = "hybrid-v3 no-trust discriminator (frozen 2026-07-15)"
    gate_rows.append(nt)

    # ---- push row 1: 10 nm double-boundary corner ------------------------
    p10 = hyb.predict("Au", 10, 1.0, 1.0, 8)
    g10 = np.log10(10 / 50)
    ref50 = hyb.M[("Au", 50, 1.0, 1.0)][8]
    lin10 = ref50 * 10 ** (g10 * hyb.lin_A * 1.0)
    quad10 = ref50 * 10 ** (g10 * (hyb.quad_a + hyb.quad_b))
    assert p10["rule"] == "R4-gap-form" and p10["tier"] == "T2"
    row10 = {
        "material": "Au", "gap_nm": 10, "lam_over_d": 1.0, "h_over_d": 1.0,
        "ny_per_lam": 8, "role": "push: 10 nm double-feasibility-boundary "
        "reach (absolute-E/A headline row)",
        "eta_pred": round(p10["eta"], 4), "rule": p10["rule"],
        "tier": p10["tier"], "sources": p10["sources"],
        "form_split": {"lin": round(float(lin10), 4),
                       "quad": round(float(quad10), 4),
                       "spread": round(abs(lin10 - quad10)
                                       / min(lin10, quad10), 4)},
        "pass_threshold": 0.15,
        "threshold_note": "T2 wide: g = -0.699 is 2.3x beyond the fitted "
                          "gap-form support [-0.301, 0]; the two forms "
                          "agreeing to 2.3% is encouraging, not evidence",
        "min_local_gap_nm": 5.0, "min_lateral_feature_nm": 5.0,
        "boundary": "DOUBLE: hod_max(10)=1.0 AND lod_min(10)=1.0 — this "
                    "is the deepest-gap feasible corrugated point in the "
                    "whole domain",
        **econ("Au", 10, p10["eta"]),
        "reward_if_lands": "E/A 1.27x champion (-8.17e-5 vs -6.44e-5 "
                           "J/m2), u 3.2x (-8171 vs -2576 J/m3), ~66x "
                           "the S2 target row (internal-only as always)",
        "mesh_note": "slope pi*h/lam = 3.14 -> ny8 trusted",
    }

    # ---- push row 2: h/d = 1.8 discriminator -----------------------------
    lad = hyb.M[("Au", 50, 0.5, 1.6)]
    s8 = (np.log10(lad[8])
          - np.log10(hyb.M[("Au", 50, 0.5, 1.3)][8])) / 0.3
    floor18 = float(lad[32] * 10 ** (0.2 * s8))
    frac16 = float(lad[32] / eta_pfa(0.8))
    pfa18 = float(eta_pfa(0.9))
    p18 = hyb.predict("Au", 50, 0.5, 1.8, 16)
    assert p18["tier"] == "T4"
    row18 = {
        "material": "Au", "gap_nm": 50, "lam_over_d": 0.5, "h_over_d": 1.8,
        "ny_per_lam": 16, "role": "push: deepest feasible groove at 50 nm "
        "— hybrid NO-TRUST discriminator (how does eta approach the PFA "
        "divergence as min-gap -> 5 nm?)",
        "eta_pred": None, "tier": "T4",
        "verdict": "MODEL DOES NOT TRUST — pre-registered discriminator; "
                   "no pass/fail, alternatives scored",
        "alternatives": {
            "const-log-slope floor (ny32 anchor x measured 1.3->1.6 "
            "slope; slope is RISING so this is a floor)":
                round(floor18, 1),
            "PFA-fraction transfer (eta/eta_pfa = 0.902 at 1.6 held "
            "constant; the measured fraction FALLS with hod "
            "1.07->0.98->0.90, so this is a ceiling-flavored estimate)":
                round(frac16 * pfa18, 1),
        },
        "pre_reg_interval": [round(floor18, 1), round(pfa18, 1)],
        "eta_pfa_ceiling": round(pfa18, 1),
        "g1_band_note": "G1_HI raised per-row to 1.3*eta_pfa(hod/2) = "
                        f"{1.3 * pfa18:.0f} (sweep-005 rule: only "
                        "eta > 1.3x PFA is suspect); the legacy flat 25 "
                        "band would false-BUG this row",
        "min_local_gap_nm": 5.0,
        "mesh_note": "slope pi*h/lam = 11.3 -> ny16 required (ladder-"
                     "converged tier; residual ~6-9% low)",
        "scoring": "winner defines the h->hod_max rule for v3.1. "
                   "Stakes: floor eta~28 -> E/A -3.4e-5 (loses to "
                   "champion -6.44e-5); ceiling eta~80 -> E/A -9.9e-5 "
                   "(would TAKE the absolute-E/A record, though not "
                   "the density record: u -1986 vs -2576 J/m3)",
    }

    # ---- grid + cost -----------------------------------------------------
    grid = [
        ("SiO2", 25, 0.5, 0.0, 8),   ("SiO2", 25, 0.5, 1.0, 8),
        ("Au", 10, 1.0, 0.0, 8),     ("Au", 10, 1.0, 1.0, 8),
        ("Si", 25, 0.5, 0.0, 16),    ("Si", 25, 0.5, 1.6, 16),
        ("Au", 25, 0.5, 1.3, 16),    # flat: sweep-006 ny16 reuse
        ("Au", 40, 0.5, 0.0, 16),    ("Au", 40, 0.5, 1.6, 16),
        ("Au", 50, 0.5, 1.8, 16),    # flat: sweep-004 ny16 reuse
        ("Au", 100, 0.5, 0.0, 16),   ("Au", 100, 0.5, 1.6, 16),
    ]
    for mat, gap, lod, hod, ny in grid:
        assert hod <= hod_max(gap) + 1e-12 and lod >= lod_min(gap) - 1e-12, \
            (mat, gap, lod, hod)

    out = {
        "purpose": "T1 loop iteration 4: sweep-007 = hybrid-v3 "
                   "confirmation gate (5 frozen rows) + 2 push rows "
                   "(10 nm double-boundary reach; h/d=1.8 no-trust "
                   "discriminator).",
        "date": "2026-07-17",
        "model": "hybrid v3 (eta_ridge.json 'v3', provisional) — "
                 "surrogate/src/surrogate/hybrid_v3.py",
        "frozen_gate_source": "data/t1_surrogate/sweep-007-hybrid-"
                              "prereg.json (2026-07-15, committed before "
                              "measurement; values copied verbatim, gate "
                              "logic lives there)",
        "rows": gate_rows + [row10, row18],
        "deferred_axes": {
            "lod_0.125": "needs gap >= 80 nm (C2); groove slope 40 at "
                         "hod 1.6 — mesh cost explodes while the measured "
                         "lod-gradient shrinks (+13.4% at the corner, "
                         "ny16); EIG/hour poor. Revisit only if the "
                         "100 nm discriminator lands high.",
            "gap_16nm": "redundant if 10 nm + 25 nm both land: the gap "
                        "forms then interpolate the whole 10-50 nm range.",
            "free_form_level_set": "Phase-2 infrastructure (blueprint 40) "
                                   "— geometry generator + adjoint, not a "
                                   "sweep row. The corrugated family's "
                                   "manufacturable-corner map (this sweep "
                                   "completes it) is its starting prior.",
        },
        "sweep_007_grid": [list(g) for g in grid],
        "flat_reuse": ["Au-25nm-lod0.5 ny16 (sweep-006)",
                       "Au-50nm-lod0.5 ny16 (sweep-004)"],
        "g1_band": "per-row hi = max(25, 1.3 * eta_pfa(hod/2)) — "
                   "PFA-anchored (needed for hod 1.8; identical to the "
                   "legacy 25 for every other row)",
        "qi_f3": "static Casimir configurations: no Ford-Roman "
                 "sampling-time bound applies; A5 PEC-at-min-gap checked "
                 "per row (worst projected ratio: 10 nm row "
                 f"{abs(row10['E_per_A_J_m2']) / abs(pec(5e-9)):.3f}, "
                 "hod1.8 row <= "
                 f"{abs(pfa18 * lifshitz_E_per_A(50e-9, EPS['Au'])) / abs(pec(5e-9)):.3f}"
                 " — both << 1). Any violation = BUG (F3).",
        "cost_plan_s": {
            "ny8": {"flats": [360, 360], "corr": [900, 900]},
            "ny16": {"flats": [850, 850, 1000], "corr": [3800, 3700,
                                                         3800, 3900, 4500]},
            "total_est_s": "~24500", "total_est_h": "~6.8",
            "timeouts_s": {"ny8": 7200, "ny16": 10800,
                           "ny16_100nm": 14400},
            "note": "ny16 at 100 nm is unmeasured cost territory "
                    "(largest cell yet at that tier) — own timeout",
        },
    }
    dest = DATA / "sweep-007-predictions.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")
    for r in out["rows"]:
        tag = (f"pred={r['eta_pred']}" if r.get("eta_pred")
               else f"NO-TRUST {list(r['alternatives'].values())}")
        print(f"  {r['material']:4s} {r['gap_nm']:>3}nm "
              f"lod={r['lam_over_d']:<5g}hod={r['h_over_d']:<4g}"
              f"ny{r['ny_per_lam']:<3} {tag}")
    print(f"wrote {dest.relative_to(REPO)} "
          f"({len(out['rows'])} pre-registered rows, "
          f"{len(grid)} grid rows incl. flats)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
