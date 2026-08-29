#!/usr/bin/env python3
"""M-03 v4 (Q-67 protocol fix): frozen reference numbers for the corrected set.

v3 (Q-33) applied the two Q-28 forensics fixes -- FIX 1 (grade the raw film
row against the SCUFF reference state E_int + 2 E_self) and FIX 2 (difference
two gaps so the self terms cancel exactly).  It kept the inherited *shape* of
the xi rule and merely raised it to GL-32.

Q-67 showed that is not enough: a fixed fraction-of-6c/s rule mis-samples any
dispersive material, and GL-32 still leaves 19.3 % of iridium's xi-weight
below its lowest node.  v4 keeps FIX 1 and FIX 2 unchanged and replaces the
node PLACEMENT with the material-weighted rule of scripts/t1_xi_rule.py.

Pins (all must pass before an artifact is written):
  V1  the model here reproduces the FROZEN v3 predictions bit-close when fed
      the v3 legacy GL-32 nodes  (so v4 differs from v3 only in the rule);
  V2  the material rule's own guard passes on every v4 row;
  V3  the self-energy terms cancel to machine precision in the v4 difference;
  V4  the PEC control row is the LEGACY grid, bit-for-bit.

Artifact: data/artifacts/m03_scuff_v4/prereg_calc.json
Run:   python scripts/t1_m03_v4_calc.py --all     (~3 min)
Check: python scripts/t1_m03_v4_calc.py --check   (pins only, ~2 min)
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import t1_xi_rule as xr                                            # noqa: E402
from t1_m03_corrected_calc import E_scuff_model_g                  # noqa: E402
from t1_m03_floor_forensics import (                               # noqa: E402
    HBAR, MESH_RESIDUAL, N8_T_STAR, PREREG_E_REF, E_planar_dense,
    E_slab_self_dense)

OUTDIR = REPO / "data" / "artifacts" / "m03_scuff_v4"

GAP_NEAR_UM = 0.0007
GAP_FAR_UM = 0.007               # 10x, as v3: residual interaction ~1 %
T_UM = N8_T_STAR / 1000.0
L_FIXED = 2.0 * GAP_NEAR_UM * xr.UM      # period frozen at the NEAR row's L
N_XI = 10                        # material rule: flat in n, so take the cheap
                                 # end (v3's GL-32 costs 3.2x the container
                                 # time for a WORSE xi factor -- see report)

# frozen v3 numbers (data/artifacts/m03_scuff_corrected/prereg_calc.json)
V3 = {"P1_flat": 1.0163, "P2_film": 0.9771, "P3_delta": 0.9205,
      "P4_phi": 0.6130, "phi_tmm": 0.6768,
      "cc11_over_cc9": 0.9824, "cc13_over_cc9": 0.9774,
      "E_ref_film_corrected": -1.2007471e-1, "dE_ref": -1.8795415e-2}


def E_model(grid, mat, gap_um, t_um=None, self_term=None, L=None, cc_order=9):
    """Runner protocol with an EXPLICIT xi grid (scuff units) x CC BZ sum."""
    gap_m = gap_um * xr.UM
    t_m = None if t_um is None else t_um * xr.UM
    if self_term is None:
        self_term = t_m is not None
    xi_si = np.asarray(grid["xi"]) * xr.XI_SCUFF
    w_si = np.asarray(grid["w"]) * xr.XI_SCUFF
    return HBAR * float(np.dot(w_si, [
        xr.bz_integrand(x, mat, gap_m, t_m, self_term, L, cc_order)
        for x in xi_si]))


def v4_grids():
    """The four distinct grids of the v4 set (far row shares the near grid)."""
    g = {}
    g["flat_pec"] = xr.build("PEC", GAP_NEAR_UM, N_XI, rule="auto",
                             label="flat_pec_0p7_v4")
    g["flat_ir"] = xr.build("Ir", GAP_NEAR_UM, N_XI, rule="auto",
                            label="flat_ir_0p7_v4")
    g["film_near"] = xr.shared(("Ir", GAP_NEAR_UM, T_UM), N_XI,
                               label="film_ir_0p7_n4_v4")
    g["film_far"] = xr.build("Ir", GAP_FAR_UM, N_XI,
                             xi_max_scuff=g["film_near"]["xi_max_scuff"],
                             rule=g["film_near"]["rule_used"], film_t_um=T_UM,
                             weight_gap_um=GAP_NEAR_UM, with_guard=False,
                             label="film_ir_far7_n4_v4")
    return g


M03_ARTIFACT = REPO / "data" / "artifacts" / "m03" / "t1_m03_scuff.json"


def project_m03(grids=None, verbose=True) -> dict:
    """Before -> after on the ROWS ALREADY MEASURED, from on-disk data only.

    For each recorded row: reconstruct the ratio the runner's OLD rule
    predicts (pred_old), take the row's own measured/predicted residual
    R = meas/pred_old (mesh + BEM, a property of the geometry, not of the xi
    rule), and project the corrected rule's prediction forward as
    pred_new * R.  These are PROJECTIONS, not measurements: only the
    2026-09-06 container window can measure them."""
    if not M03_ARTIFACT.exists():
        return {}
    g = grids or v4_grids()
    rec = json.loads(M03_ARTIFACT.read_text())["rows"]
    leg = {k: v for k, v in zip(("xi", "w"),
                                xr.legacy_grid(6.0 / GAP_NEAR_UM, 10))}
    spec = [
        ("flat_pec_0p7", "flat_pec_0p7_v4", "PEC", None, False,
         PREREG_E_REF["flat_pec_0p7"], g["flat_pec"]),
        ("flat_ir_0p7", "flat_ir_0p7_v4", "Ir", None, False,
         PREREG_E_REF["flat_ir_0p7"], g["flat_ir"]),
        ("film_ir_0p7_n4", "film_ir_0p7_n4_v4", "Ir", T_UM, True,
         V3["E_ref_film_corrected"], g["film_near"]),
    ]
    out = {}
    for old, new, mat, t, st, e_ref, grid in spec:
        if old not in rec:
            continue
        pred_old = E_model(leg, mat, GAP_NEAR_UM, t, st) * MESH_RESIDUAL / e_ref
        meas = rec[old]["energy_per_area_J_m2"] / e_ref
        pred_new = E_model(grid, mat, GAP_NEAR_UM, t, st) * MESH_RESIDUAL / e_ref
        r = meas / pred_old
        out[old] = {"row_v4": new, "E_ref_J_m2": e_ref,
                    "pred_old_rule": pred_old, "measured": meas,
                    "residual_meas_over_pred": r,
                    "pred_new_rule": pred_new,
                    "projected_measured": pred_new * r,
                    "grid_identical_to_recorded_row":
                        bool(np.array_equal(grid["xi"], leg["xi"])
                             and np.array_equal(grid["w"], leg["w"]))}
        if verbose:
            print(f"  {old:<16} {meas:7.4f} -> {pred_new * r:7.4f}  "
                  f"(pred {pred_old:.4f} -> {pred_new:.4f}, residual "
                  f"{r:.4f}{', BIT-IDENTICAL grid' if out[old]['grid_identical_to_recorded_row'] else ''})")
    return out


def check(verbose=True) -> bool:
    ok = True

    def gate(name, cond, extra=""):
        nonlocal ok
        ok &= bool(cond)
        if verbose:
            print(f"  [{'PASS' if cond else 'FAIL'}] {name}{extra}")

    g = v4_grids()

    # V1 -- fed the v3 legacy GL-32 nodes, this module reproduces the frozen
    #       v3 predictions.  v4 therefore differs from v3 ONLY in placement.
    leg32 = {"xi": xr.legacy_grid(6.0 / GAP_NEAR_UM, 32)[0],
             "w": xr.legacy_grid(6.0 / GAP_NEAR_UM, 32)[1]}
    p1_v3 = (E_model(leg32, "Ir", GAP_NEAR_UM) * MESH_RESIDUAL
             / PREREG_E_REF["flat_ir_0p7"])
    ref32 = (E_scuff_model_g("Ir", GAP_NEAR_UM * xr.UM, None, False, n_xi=32)
             * MESH_RESIDUAL / PREREG_E_REF["flat_ir_0p7"])
    gate("V1a E_model(legacy GL-32) == E_scuff_model_g", abs(p1_v3 / ref32 - 1)
         < 1e-12, f" ({p1_v3:.6f} vs {ref32:.6f})")
    gate("V1b == frozen v3 P1_flat 1.0163", abs(p1_v3 - V3["P1_flat"]) < 5e-4,
         f" ({p1_v3:.4f})")

    # V2 -- every v4 row passes its own guard
    for k in ("flat_pec", "flat_ir", "film_near"):
        gate(f"V2 guard passes: {k}", g[k]["guard"]["ok"],
             f" (rule {g[k]['rule_used']}, quad "
             f"{g[k]['guard']['quad_factor_vs_dense_planar']:.5f})")

    # V3 -- FIX 2 identity: the self terms cancel node-by-node in the
    #       difference (same nodes, same weights, same period)
    a = E_model(g["film_far"], "Ir", GAP_FAR_UM, T_UM, True, L=L_FIXED)
    b = E_model(g["film_far"], "Ir", GAP_FAR_UM, T_UM, False, L=L_FIXED)
    n_t = E_model(g["film_near"], "Ir", GAP_NEAR_UM, T_UM, True)
    n_i = E_model(g["film_near"], "Ir", GAP_NEAR_UM, T_UM, False)
    gate("V3 self-term cancellation in delta_v4",
         abs((n_t - a) / (n_i - b) - 1) < 1e-9,
         f" ({(n_t - a):.6e} vs {(n_i - b):.6e})")

    # V4 -- the PEC control keeps the legacy grid, bit-for-bit
    ref_xi, ref_w = xr.legacy_grid(6.0 / GAP_NEAR_UM, N_XI)
    gate("V4 PEC control grid is legacy, bit-exact",
         g["flat_pec"]["rule_used"] == "legacy"
         and np.array_equal(g["flat_pec"]["xi"], ref_xi)
         and np.array_equal(g["flat_pec"]["w"], ref_w))

    if verbose:
        print(f"check: {'ALL PASS' if ok else 'FAILURES PRESENT'}")
    return ok


def compute(verbose=True) -> dict:
    g = v4_grids()
    e_self = E_slab_self_dense("Ir", T_UM * xr.UM)
    e_int_near = PREREG_E_REF["film_ir_0p7"]                  # frozen v1 ref
    e_int_far = E_planar_dense("Ir", GAP_FAR_UM * xr.UM, T_UM * xr.UM)
    e_ref_corr = e_int_near + 2.0 * e_self                    # FIX 1
    d_e_ref = e_int_near - e_int_far                          # FIX 2
    e_ref_far_corr = e_int_far + 2.0 * e_self

    m_pec = E_model(g["flat_pec"], "PEC", GAP_NEAR_UM)
    m_flat = E_model(g["flat_ir"], "Ir", GAP_NEAR_UM)
    m_near = E_model(g["film_near"], "Ir", GAP_NEAR_UM, T_UM, True)
    m_far = E_model(g["film_far"], "Ir", GAP_FAR_UM, T_UM, True, L=L_FIXED)
    m11 = E_model(g["flat_ir"], "Ir", GAP_NEAR_UM, cc_order=11)
    m13 = E_model(g["flat_ir"], "Ir", GAP_NEAR_UM, cc_order=13)

    def band(c, half=0.10):
        return [round((1 - half) * c, 4), round((1 + half) * c, 4)]

    p0 = m_pec * MESH_RESIDUAL / PREREG_E_REF["flat_pec_0p7"]
    p1 = m_flat * MESH_RESIDUAL / PREREG_E_REF["flat_ir_0p7"]
    p2 = m_near * MESH_RESIDUAL / e_ref_corr
    p2f = m_far * MESH_RESIDUAL / e_ref_far_corr
    p3 = (m_near - m_far) * MESH_RESIDUAL / d_e_ref
    phi = (m_near - m_far) / m_flat
    phi_tmm = d_e_ref / PREREG_E_REF["flat_ir_0p7"]

    # xi_top_frac the rows WILL report (the legacy G3 gate at 1e-3 is a
    # legacy-rule gate; the material rule sits an order higher by design)
    top = {}
    for key, mat, gap, t, st in (("flat_pec_0p7_v4", "PEC", GAP_NEAR_UM,
                                  None, False),
                                 ("flat_ir_0p7_v4", "Ir", GAP_NEAR_UM,
                                  None, False),
                                 ("film_ir_0p7_n4_v4", "Ir", GAP_NEAR_UM,
                                  T_UM, True)):
        fn = xr._dens_fn(mat, gap * xr.UM,
                         None if t is None else t * xr.UM, st)
        gk = g["flat_pec"] if mat == "PEC" else (
            g["flat_ir"] if t is None else g["film_near"])
        v = np.abs([fn(x) for x in np.asarray(gk["xi"]) * xr.XI_SCUFF])
        top[key] = float(v[-1] / v.max())

    out = {
        "protocol": {
            "gap_near_nm": GAP_NEAR_UM * 1000, "gap_far_nm": GAP_FAR_UM * 1000,
            "t_star_nm": N8_T_STAR, "period_um_fixed": L_FIXED / xr.UM,
            "xi_rule": f"material-weighted GL-{N_XI} (t1_xi_rule.build, "
                       f"rule=auto); PEC control keeps legacy GL-10",
            "bzi": "CC-9 (trend rows CC-11/CC-13)",
            "mesh_residual": MESH_RESIDUAL,
            "fix1": "film rows graded against E_int + 2 E_self",
            "fix2": "delta = E(0.7) - E(7.0) on a SHARED xi grid",
        },
        "grids": {k: {"rule_used": v["rule_used"],
                      "xi_scuff": list(map(float, v["xi"])),
                      "w_scuff": list(map(float, v["w"])),
                      "xi_eV": [float(x * xr.XI_SCUFF * xr.HBAR_EVS)
                                for x in v["xi"]],
                      "guard": v.get("guard")}
                  for k, v in g.items()},
        "references": {
            "E_ref_pec_J_m2": PREREG_E_REF["flat_pec_0p7"],
            "E_ref_flat_J_m2": PREREG_E_REF["flat_ir_0p7"],
            "E_ref_film_interaction_J_m2": e_int_near,
            "E_self_slab_J_m2": e_self,
            "E_ref_film_corrected_J_m2": e_ref_corr,
            "E_ref_film_far_corrected_J_m2": e_ref_far_corr,
            "E_int_far_J_m2": e_int_far,
            "dE_ref_J_m2": d_e_ref,
        },
        "model_totals_J_m2": {
            "pec_cc9": m_pec, "flat_cc9": m_flat, "film_near_cc9": m_near,
            "film_far_cc9": m_far, "flat_cc11": m11, "flat_cc13": m13,
        },
        "predictions": {
            "P0_pec_over_ref": {"center": round(p0, 4), "ci": band(p0),
                                "note": "legacy grid: identical container "
                                        "input to the M-03 row of record "
                                        "(measured 1.0271)"},
            "P1_flat_over_ref": {"center": round(p1, 4), "ci": band(p1)},
            "P2_film_over_corrected_ref": {"center": round(p2, 4),
                                           "ci": band(p2)},
            "P2f_film_far_over_corrected_ref": {"center": round(p2f, 4),
                                                "ci": band(p2f)},
            "P3_delta_over_dE_ref": {"center": round(p3, 4), "ci": band(p3)},
            "P4_phi_delta_over_flat": {"center": round(phi, 4), "ci": band(phi),
                                       "phi_tmm": round(phi_tmm, 4)},
            "P5_mesh_drift_n6_n4": {"center": 1.000, "ci": [0.90, 1.10]},
            "P6_bz_trend": {"cc11_over_cc9": round(m11 / m_flat, 4),
                            "cc13_over_cc9": round(m13 / m_flat, 4),
                            "note": "informational, non-blocking"},
            "P7_xi_top_frac": {**{k: round(v, 6) for k, v in top.items()},
                               "note": "expected values of the runner's G3 "
                                       "diagnostic; the material rule sits "
                                       "~5e-3 BY CONSTRUCTION (last GL node "
                                       "= 98.7 % weight quantile), so the "
                                       "legacy 1e-3 gate does not apply"},
        },
        "v3_comparison": {
            "v3_P1_flat": V3["P1_flat"], "v4_P1_flat": round(p1, 4),
            "v3_P3_delta": V3["P3_delta"], "v4_P3_delta": round(p3, 4),
            "v3_n_xi": 32, "v4_n_xi": N_XI,
            "container_cost_ratio": round(N_XI / 32.0, 3),
            "note": "v3's GL-32 integrates the CC-9 Ir integrand to 0.9785; "
                    "the v4 material GL-10 reaches 0.9988 at 0.31x the xi "
                    "nodes.  v3's P1 = 1.0163 looked closer to 1 only "
                    "because a -2.1 % xi error partly cancelled the +4.6 % "
                    "CC-9 BZ factor (Q-67 section 6, lesson 2).",
        },
    }
    if verbose:
        print(json.dumps(out["references"], indent=2))
        print(json.dumps(out["predictions"], indent=2))
        print(json.dumps(out["v3_comparison"], indent=2))
        print("\nM-03 rows already measured, projected onto the fixed rule:")
    out["m03_projection"] = project_m03(g, verbose=verbose)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    if args.check or not args.all:
        return 0 if check() else 1
    if not check():
        print("pins FAILED -- not writing artifact")
        return 1
    out = compute()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "prereg_calc.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"wrote {OUTDIR / 'prereg_calc.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
