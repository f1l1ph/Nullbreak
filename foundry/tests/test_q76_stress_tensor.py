"""Q-76 pins for the full Casimir stress tensor (fast, CPU-only, no Docker).

Guards the four things the Q-76 verdict rests on:
  1. the parameterised quadrature is the RECORD machinery, bit-for-bit
     (any drift here silently rewrites every frozen Lifshitz number);
  2. the PEC / Brown-Maclay limit, in the repo's pressure sign convention
     (p_z = 3 rho, p_par = -rho, rho + p_par = 0, rho + p_z = 4 rho) --
     this is also the pin that catches the dispatch's inverted convention;
  3. the two closed-form identities the whole report compresses to,
     rho + p_z = (1 + eta) rho and rho + p_par = (3 - eta) rho / 2;
  4. the Ford-Roman yardstick calibration 67.5/pi^4, which is what
     discharges the F3 flag on a negative NEC minimum.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "scripts"))

from lifshitz_ref import eps_ir, lifshitz_E_per_A, pec        # noqa: E402
import t1_stress_tensor as Q18                                # noqa: E402
import t1_q76_stress_tensor as Q                              # noqa: E402

NM = 1e-9
GAPS = [5.0, 2.5, 1.0, 0.7]


@pytest.mark.parametrize("s_nm", GAPS)
def test_pair_energy_is_the_record_machinery_bit_for_bit(s_nm):
    d = s_nm * NM
    assert Q.pair_E(d) == lifshitz_E_per_A(d, eps_ir)


@pytest.mark.parametrize("s_nm", GAPS)
def test_pair_pressure_is_the_record_machinery_bit_for_bit(s_nm):
    d = s_nm * NM
    assert Q.pair_P(d) == Q18.lifshitz_P_per_A(d, eps_ir)


def test_pec_limit_is_brown_maclay_in_the_repo_sign_convention():
    """eps -> 1e8 must give p_z = 3 rho, p_par = -rho, rho + p_par = 0.

    The Q-76 dispatch text says 'p_z = -3 rho, p_par = rho'; that is the
    opposite pressure sign convention and, read literally with rho < 0, it
    would claim an in-plane NEC violation the PEC vacuum does not have.
    """
    d = 100 * NM
    t = Q.tensor(Q.pair_E(d, Q.big_eps) / d, Q.pair_P(d, Q.big_eps))
    assert t["rho"] < 0.0
    assert t["p_z"] < 0.0 and t["p_par"] > 0.0        # tension / compression
    assert t["w_z"] == pytest.approx(3.0, rel=1e-3)
    assert t["w_par"] == pytest.approx(-1.0, rel=1e-3)
    assert abs(t["nec_par"] / t["rho"]) < 1e-3        # NEC saturated in-plane
    assert t["nec_z"] / t["rho"] == pytest.approx(4.0, rel=1e-3)
    assert t["trace"] == 0.0


@pytest.mark.parametrize("s_nm", GAPS)
def test_nec_combinations_are_fixed_by_the_anisotropy_alone(s_nm):
    """rho + p_z = (1 + eta) rho and rho + p_par = (3 - eta) rho / 2."""
    r = Q.row_pair(s_nm)
    eta = r["w_z"]
    assert r["nec_z"] == pytest.approx((1.0 + eta) * r["rho"], rel=1e-12)
    assert r["nec_par"] == pytest.approx(0.5 * (3.0 - eta) * r["rho"],
                                         rel=1e-12)
    # real dispersive mirrors: eta < 3, so BOTH combinations are negative
    assert eta < 3.0
    assert r["nec_z"] < 0.0 and r["nec_par"] < 0.0
    assert r["nec_min"] == r["nec_z"] and r["nec_min_axis"] == "z"


@pytest.mark.parametrize("s_nm", GAPS)
def test_pressure_direct_integral_matches_minus_dE_ds(s_nm):
    d = s_nm * NM
    h = 0.005 * d
    fd = -(Q.pair_E(d + h) - Q.pair_E(d - h)) / (2 * h)
    assert Q.pair_P(d) == pytest.approx(fd, rel=1e-3)


def test_anisotropy_rises_monotonically_toward_the_pec_value():
    """vdW -> retarded crossover: eta grows with gap, always below PEC's 3."""
    etas = [Q.row_pair(s)["w_z"] for s in (0.7, 1.0, 2.5, 5.0)]
    assert all(b > a for a, b in zip(etas, etas[1:]))
    assert max(etas) < 3.0


def test_shape_ceiling_closed_form_and_its_two_fixed_points():
    """cos(eta) peaks at eta* = 5/3 with sqrt(3)/2; PEC (eta = 3) gives 5/6.

    Consequence pinned here because it is counter-intuitive: an IDEAL PEC
    mirror is the WORST-shaped Casimir source, and the real dispersive rows
    beat it because their eta is closer to 5/3.
    """
    assert Q.cos_thin_wall(5.0 / 3.0) == pytest.approx(np.sqrt(3) / 2,
                                                       rel=1e-12)
    assert Q.cos_thin_wall(3.0) == pytest.approx(5.0 / 6.0, rel=1e-12)
    grid = np.linspace(0.5, 4.0, 4001)
    assert grid[int(np.argmax(Q.cos_thin_wall(grid)))] == pytest.approx(
        5.0 / 3.0, abs=1e-3)
    for s_nm in GAPS:
        assert Q.row_pair(s_nm)["cos_thin_wall"] > Q.cos_thin_wall(3.0)


def test_qi_yardstick_calibration_is_a_scale_free_pure_number():
    """(c tau_sat / s)^4 for an ideal PEC gap = 67.5/pi^4, at every gap."""
    vals = [(Q.c_tau_sat_nm(Q.pec_rho(s * NM)) / s) ** 4
            for s in (100.0, 5.0, 0.7)]
    assert max(vals) == pytest.approx(min(vals), rel=1e-12)
    assert vals[0] == pytest.approx(67.5 / np.pi ** 4, rel=1e-4)
    assert vals[0] < 1.0            # the ideal case does NOT clear the naive
    #                                 crossing-time ceiling -- yardstick, not
    #                                 physics (Fewster-Eveson is the real one)


@pytest.mark.parametrize("s_nm", GAPS)
def test_every_row_of_record_is_qi_compliant_on_its_crossing_time(s_nm):
    r = Q.row_pair(s_nm)
    assert r["c_tau_sat_nm"] > s_nm
    assert r["qi_margin_density"] > 1.0


def test_ir_audit_pin_and_pec_ratio():
    assert abs(Q.pair_E(5 * NM)) == pytest.approx(4.12925e-4, rel=3e-3)
    assert Q.pair_E(0.7 * NM) / pec(0.7 * NM) == pytest.approx(0.02198,
                                                               rel=1e-3)


def test_stack_record_reproduces_the_frozen_n8_floor():
    """rho_cell on the record path IS -u*, bit-close (12.6356 orders)."""
    r = Q.row_stack_record(0.7, Q.T_STAR_REC_NM[0.7])
    assert r["u_record"] == pytest.approx(Q.U_STAR_REC[0.7], rel=1e-12)
    assert -r["rho_cell"] == pytest.approx(Q.U_STAR_REC[0.7], rel=1e-12)
    assert r["orders_to_700kg"] == pytest.approx(12.635629653588119,
                                                 rel=1e-10)


def test_t_star_of_record_matches_the_committed_n8_artifact():
    art = json.loads((REPO / "data" / "artifacts" / "n8"
                      / "t1_floor_volumetric.json").read_text())
    ts = art["table"]["t_star"]
    for s_nm, t_nm in Q.T_STAR_REC_NM.items():
        key = f"{s_nm:g}"
        assert ts[key]["t_star_corrected_nm"] == t_nm
        assert ts[key]["u_corrected"] == Q.U_STAR_REC[s_nm]
