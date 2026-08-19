"""N8 pins — Ir/vacuum volumetric stack at the tunneling floor.

Fast subset of `scripts/t1_floor_volumetric.py --check` (the full battery,
including the SRM x tunneling cross-term bound, is the slow test at the
bottom, ~10 s). Guards the three things that would silently corrupt the
volumetric number of record:
  * the Ir eps model of record still reproduces the promotion audit,
  * the two-sided TMM still reproduces N2's Au stack number,
  * the tunneling gap medium reduces to vacuum (tau=0) and to the plate
    material (contact) exactly.
"""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import EPS, lifshitz_E_per_A_srm  # noqa: E402
from t1_floor_volumetric import (  # noqa: E402
    IR_G, IR_WP, VAC, E_local_ir, e_add, eps_ir, eps_ir_bound, eps_junction,
    srm_shift_nm, t_star, u_of)
from t1_volumetric_stack import e_add as e_add_au_n2  # noqa: E402

NM = 1e-9


def test_ir_audit_pin_5nm():
    """|E_flat,Ir(5 nm)| = 4.129e-4 J/m^2 (Ir promotion audit, 4 s.f.)."""
    assert E_local_ir(5.0) == pytest.approx(4.129e-4, rel=3e-4)


@pytest.mark.skipif("Ir" not in EPS,
                    reason="Q-9 registry entry for Ir not landed yet")
def test_local_ir_eps_matches_registry():
    """The local Ir constants are bit-identical to lifshitz_ref.EPS['Ir']."""
    import numpy as np
    xi = np.logspace(11, 19, 200)
    assert np.array_equal(eps_ir(xi), EPS["Ir"](xi))


def test_two_sided_tmm_matches_n2():
    """The generalized (gap-medium) TMM reduces to N2's vacuum-gap TMM."""
    assert e_add(5, 2.7, EPS["Au"], VAC) == pytest.approx(
        e_add_au_n2(5, 2.7), rel=1e-10)


def test_n2_au_u_value_reproduced():
    """N2's number of record: u(Au, s=5, t=2.7) = 1.912e4 J/m^3."""
    u = abs(e_add(5, 2.7, EPS["Au"], VAC)) / (7.7 * NM)
    assert u == pytest.approx(1.912e4, rel=2e-3)


def test_junction_medium_tau0_is_vacuum():
    """tau = 0 collapses the junction medium to vacuum bit-exactly."""
    a = e_add(1.0, 0.5, None, eps_junction(0.0))
    b = e_add(1.0, 0.5, None, VAC)
    assert a == b


def test_contact_limit_kills_gap_energy():
    """Gap filled with the plate material (tau=1 + bound background) -> 0."""
    contact = abs(e_add(0.7, 0.5, None,
                        eps_junction(1.0, "conductance", IR_WP, IR_G,
                                     bound=True)))
    vac = abs(e_add(0.7, 0.5, None, VAC))
    assert contact / vac < 1e-3


def test_srm_beta0_is_local_ir():
    """beta = 0 SRM == the committed local Ir eps (algebraic identity)."""
    a = lifshitz_E_per_A_srm(5 * NM, wp=IR_WP, g=IR_G, beta=0.0,
                             eps_b_fn=eps_ir_bound)
    assert a == pytest.approx(-E_local_ir(5.0), rel=1e-12)


def test_srm_shift_is_small_and_positive_for_ir():
    """Ir's interband background nearly screens away the nonlocal shift:
    the reflection plane recedes < 0.01 nm/surface (Drude Au: 0.064 nm)."""
    for s in (5.0, 1.0, 0.7):
        d = srm_shift_nm(s)
        assert 0.0 < d < 0.01


def test_tunneling_only_suppresses():
    """F3-direction pin: charging tunneling can never RAISE |E| (or u)."""
    u_plain = u_of(0.7, 0.5, tun=None, srm=True)[0]
    u_tun = u_of(0.7, 0.5, tun="worst", srm=True)[0]
    assert u_tun <= u_plain * (1 + 1e-12)


def test_envelope_gate_static_f3():
    """|E_add| can never beat the bulk-Ir pair at the same gap (N4 grouping
    argument). A violation is a bug, not a discovery."""
    from t1_floor_volumetric import e_flat_bulk
    for s in (0.7, 5.0):
        cap = abs(e_flat_bulk(s)) * 1.02
        for t in (0.25, 2.0, 50.0):
            assert abs(e_add(s, t)) <= cap


@pytest.mark.slow
def test_t_star_interior_optimum_ir():
    """u has an interior optimum in t; for Ir at 5 nm t* ~ 0.6 s (N2's Drude
    Au rule was ~0.5 s -- the ratio is material-dependent)."""
    t, u = t_star(5.0, srm=False)
    assert 2.5 < t < 3.5
    assert u == pytest.approx(3.8974e4, rel=1e-3)


@pytest.mark.slow
def test_full_check_gate_exits_zero():
    """The whole N8 pin battery (10 pins, ~10 s) via the real CLI."""
    r = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "t1_floor_volumetric.py"),
         "--check"], capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stdout[-3000:] + r.stderr[-2000:]
    assert "pins: PASS" in r.stdout
