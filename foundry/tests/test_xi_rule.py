"""Q-67 protocol fix: xi-rule placement, pre-flight guard, two-gap pairing.

Fast, CPU-only (no Docker). The load-bearing test is the BIT-EXACTNESS one:
the corrected protocol must reproduce the recorded GL-10 PEC row byte for
byte, so the fix cannot silently move a number of record.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "foundry" / "src"))

import t1_xi_rule as xr                                          # noqa: E402
import t1_m03_scuff as m03                                       # noqa: E402

GAP_UM = 0.0007          # the M-03 floor cell: s = 0.7 nm
T_UM = m03.T_STAR_NM / 1000.0


# ---------------------------------------------------------------- bit-exact
def test_legacy_grid_is_the_inherited_arithmetic():
    for xi_max, n in ((6.0 / GAP_UM, 10), (6.0 / 0.05, 10), (6.0 / GAP_UM, 32)):
        nodes, w0 = np.polynomial.legendre.leggauss(n)
        xi, w = xr.legacy_grid(xi_max, n)
        assert np.array_equal(xi, 0.5 * xi_max * (nodes + 1.0))
        assert np.array_equal(w, 0.5 * xi_max * w0)


def test_auto_rule_keeps_pec_on_the_legacy_grid_bit_for_bit():
    b = xr.build("PEC", GAP_UM, 10, rule="auto")
    ref_xi, ref_w = xr.legacy_grid(6.0 / GAP_UM, 10)
    assert b["rule_used"] == "legacy"
    assert np.array_equal(b["xi"], ref_xi)
    assert np.array_equal(b["w"], ref_w)


def test_pec_row_container_input_is_unchanged():
    """The exact bytes handed to the container for the PEC control row."""
    legacy = m03.build_grid("flat_pec_0p7", "PEC", 0.7, False, xi_rule="legacy")
    auto = m03.build_grid("flat_pec_0p7_v4", "PEC", 0.7, False, xi_rule="auto")
    txt = lambda g: "\n".join(f"{x:.10e}" for x in g["xi"]) + "\n"   # noqa: E731
    assert txt(auto) == txt(legacy)
    assert np.array_equal(auto["w"], legacy["w"])


# ------------------------------------------------------------------- guard
def test_guard_refuses_the_m03_flat_ir_row_as_it_was_run():
    xi, w = xr.legacy_grid(6.0 / GAP_UM, 10)
    g = xr.guard(xi * xr.XI_SCUFF, w * xr.XI_SCUFF, "Ir", 0.7e-9)
    assert not g["ok"]
    # Q-67 section 4b: 82.9 % of the Ir xi-weight below the lowest node,
    # GL-10 integrates the reference to 0.6292
    assert g["weight_below_lowest_node"] == pytest.approx(0.829, abs=0.01)
    assert g["quad_factor_vs_dense_planar"] == pytest.approx(0.6292, abs=2e-3)


def test_guard_passes_the_pec_row_at_the_same_gap_and_rule():
    xi, w = xr.legacy_grid(6.0 / GAP_UM, 10)
    g = xr.guard(xi * xr.XI_SCUFF, w * xr.XI_SCUFF, "PEC", 0.7e-9)
    assert g["ok"]
    assert g["weight_below_lowest_node"] == pytest.approx(0.086, abs=5e-3)
    assert g["quad_factor_vs_dense_planar"] == pytest.approx(1.0, abs=2e-3)


def test_guard_also_refuses_the_frozen_v3_gl32_rule():
    # the point of Q-67: raising n on the SAME interval is not the fix
    xi, w = xr.legacy_grid(6.0 / GAP_UM, 32)
    g = xr.guard(xi * xr.XI_SCUFF, w * xr.XI_SCUFF, "Ir", 0.7e-9)
    assert not g["ok"]
    assert g["weight_below_lowest_node"] > 0.15


def test_material_rule_passes_its_own_guard_on_the_floor_cell():
    b = xr.build("Ir", GAP_UM, 10, rule="auto")
    assert b["rule_used"] == "material"
    assert b["guard"]["ok"]
    assert b["guard"]["quad_factor_vs_dense_planar"] == pytest.approx(1.0,
                                                                     abs=5e-3)
    # low-frequency sanity: no node below the refusal floor
    assert b["guard"]["xi_lowest_scuff"] > xr.NODE_MIN_SCUFF_REFUSE


# --------------------------------------------------------------- two gaps
def test_two_gap_pair_shares_the_grid_exactly():
    near = xr.shared(("Ir", GAP_UM, T_UM), 10)
    far = xr.build("Ir", 0.007, 10, xi_max_scuff=near["xi_max_scuff"],
                   rule=near["rule_used"], film_t_um=T_UM,
                   weight_gap_um=GAP_UM, with_guard=False)
    assert np.array_equal(near["xi"], far["xi"])
    assert np.array_equal(near["w"], far["w"])


def test_runner_v4_pair_shares_the_grid():
    spec = {n: o for n, _m, _g, _f, _mn, _t, _a, o in m03.ROW_SETS["v4"]}
    near = m03.build_grid("film_ir_0p7_n4_v4", "Ir", 0.7, True,
                          **{k: v for k, v in spec["film_ir_0p7_n4_v4"].items()
                             if k in ("xi_rule", "weight_gap_nm", "xi_max")})
    far = m03.build_grid("film_ir_far7_n4_v4", "Ir", 7.0, True,
                         **{k: v for k, v in
                            spec["film_ir_far7_n4_v4"].items()
                            if k in ("xi_rule", "weight_gap_nm", "xi_max")})
    assert np.array_equal(near["xi"], far["xi"])
    assert np.array_equal(near["w"], far["w"])


def test_differenced_energy_is_integrated_to_one_permille():
    near = xr.shared(("Ir", GAP_UM, T_UM), 10)
    xi_si = np.asarray(near["xi"]) * xr.XI_SCUFF
    w_si = np.asarray(near["w"]) * xr.XI_SCUFF
    gn = xr._dens_fn("Ir", 0.7e-9, T_UM * xr.UM, True)
    gf = xr._dens_fn("Ir", 7.0e-9, T_UM * xr.UM, True)
    rule = float(np.dot(w_si, [gn(x) - gf(x) for x in xi_si]))
    xs, _ = xr.planar_xi_density("Ir", 0.7e-9, T_UM * xr.UM, True)
    from scipy import integrate
    dense = float(integrate.trapezoid([gn(x) - gf(x) for x in xs], xs))
    assert rule / dense == pytest.approx(1.0, abs=1e-3)


# ------------------------------------------------------- runner integration
def test_v4_prereg_matches_the_frozen_calc_artifact():
    p = REPO / "data" / "artifacts" / "m03_scuff_v4" / "prereg_calc.json"
    if not p.exists():
        pytest.skip("run scripts/t1_m03_v4_calc.py --all first")
    d = json.loads(p.read_text())["predictions"]
    assert m03.PREREG["flat_pec_0p7_v4"]["pred"] == d["P0_pec_over_ref"]["center"]
    assert m03.PREREG["flat_ir_0p7_v4"]["pred"] == d["P1_flat_over_ref"]["center"]
    assert (m03.PREREG["film_ir_0p7_n4_v4"]["pred"]
            == d["P2_film_over_corrected_ref"]["center"])
    assert m03.PREREG["delta_v4"]["pred"] == d["P3_delta_over_dE_ref"]["center"]
    assert m03.PREREG["phi_v4"]["pred"] == d["P4_phi_delta_over_flat"]["center"]


def test_grade_uses_a_rule_aware_g3_threshold():
    """The legacy 1e-3 G3 gate must not fire on the material rule, whose top
    node is the 98.7 % weight quantile by construction (~5e-3)."""
    rows = {
        "flat_ir_0p7": {"energy_per_area_J_m2": -2.7e-2, "xi_top_frac": 7.7e-6,
                        "scuff_warnings": 0,
                        "protocol": {"xi_rule": "legacy", "guard": None}},
        "flat_ir_0p7_v4": {
            "energy_per_area_J_m2": -2.88e-2, "xi_top_frac": 4.8e-3,
            "scuff_warnings": 0,
            "protocol": {"xi_rule": "material",
                         "guard": {"ok": True,
                                   "weight_above_highest_node": 0.013}}},
    }
    g = m03.grade(rows)
    assert g["flat_ir_0p7"]["g3_ok"] and g["flat_ir_0p7"]["g3_threshold"] == 1e-3
    assert g["flat_ir_0p7_v4"]["g3_ok"]
    assert g["flat_ir_0p7_v4"]["g3_threshold"] == 2e-2
