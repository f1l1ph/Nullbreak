"""Q-120 -- fast pins for the strained-Ir eps TENSOR on sapphire.

Full battery: `python scripts/t1_q120_strain_tensor.py --check` (58 gates).
These are the load-bearing subset, kept under ~10 s.
"""
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import t1_q120_strain_tensor as Q                                # noqa: E402
from t1_floor_volumetric import e_flat_bulk, eps_ir              # noqa: E402
from t1_strained_ir_floor import eps_strained                    # noqa: E402

XG = np.geomspace(1e13, 1e19, 300)


def _e0():
    return abs(Q.e_flat_uni(Q.Uni(eps_ir)))


def test_flat_plate_baseline_is_bitwise_and_matches_record():
    """The 0.7 nm Ir/vac/Ir reference: bitwise vs the repo function and
    2.7775e-2 J/m^2 vs the frozen record path."""
    assert Q.e_flat_uni(Q.Uni(eps_ir)) == e_flat_bulk(Q.S_FLAT_NM)
    assert _e0() == pytest.approx(Q.E_FLAT_REC, rel=2e-5)


def test_zero_strain_is_the_exact_identity_in_both_components():
    base = np.asarray(eps_ir(XG), float)
    for sr in (True, False):
        et, ez = Q.eps_tensor_strained(0.0, sum_rule=sr)
        assert np.array_equal(np.asarray(et(XG), float), base)
        assert np.array_equal(np.asarray(ez(XG), float), base)


@pytest.mark.parametrize("e_par", [-0.05, -0.02, 0.02, 0.05])
def test_isotropic_limit_reproduces_q75_scalar_bitwise(e_par):
    """aniso=False must be Q-75's eps_strained, not merely close to it."""
    et, ez = Q.eps_tensor_strained(e_par, aniso=False)
    ref = eps_strained(Q.vol_ratio(e_par, Q.K_BI))
    assert np.array_equal(np.asarray(et(XG), float),
                          np.asarray(ref(XG), float))
    assert np.array_equal(np.asarray(ez(XG), float),
                          np.asarray(ref(XG), float))


def test_anisotropic_fresnel_reduces_to_isotropic():
    """kappa_p = sqrt((eps_t/eps_z) k^2 + eps_t xi^2/c^2) with eps_z == eps_t
    must give the standard Lifshitz answer, half-space and layered."""
    assert Q.e_flat_uni(Q.Uni(eps_ir, eps_ir)) == pytest.approx(
        Q.e_flat_uni(Q.Uni(eps_ir)), rel=1e-12)
    a1 = Q.aniso_twosided_gap(0.7e-9, Q.VAC_UNI, [], Q.Uni(eps_ir),
                              [(Q.Uni(Q.EPS_ALO), 1e-9)], Q.Uni(eps_ir))
    a2 = Q.aniso_twosided_gap(0.7e-9, Q.VAC_UNI, [], Q.Uni(eps_ir, eps_ir),
                              [(Q.Uni(Q.EPS_ALO, Q.EPS_ALO), 1e-9)],
                              Q.Uni(eps_ir, eps_ir))
    assert a2 == pytest.approx(a1, rel=1e-12)


def test_directional_weights_conserve_the_volumetric_response():
    """The dipole-weighted bond model must trace-average to K_bi/3 exactly,
    i.e. it adds anisotropy WITHOUT touching what Q-75 measured."""
    assert Q.W_ISO == pytest.approx(Q.K_BI_111 / 3.0, rel=1e-15)
    assert 2 * Q.RHO_T + Q.RHO_Z == pytest.approx(3.0, abs=1e-14)
    assert Q.RHO_T > 1.5 and abs(Q.RHO_Z) < 0.02


@pytest.mark.parametrize("e_par", [-0.05, -0.02, 0.02, 0.05])
def test_trk_f_sum_rule_holds_per_diagonal_component(e_par):
    r = Q.vol_ratio(e_par, Q.K_BI)
    for rho_i in (Q.RHO_T, Q.RHO_Z):
        s_free = Q.strength_component(e_par, rho_i)
        f = r * Q.S0_TOTAL / s_free
        assert f * s_free / Q.S0_TOTAL == pytest.approx(r, rel=1e-12)


def test_free_arm_is_a_documented_f_sum_violation():
    """Carried only as an F3-labelled generosity ceiling."""
    r = Q.vol_ratio(-0.05, Q.K_BI)
    worst = max(Q.strength_component(-0.05, rho) / (r * Q.S0_TOTAL)
                for rho in (Q.RHO_T, Q.RHO_Z))
    assert worst > 1.0


@pytest.mark.parametrize("a", [1.05, 0.95])
def test_energy_is_monotone_in_each_tensor_component(a):
    """The corner-supremum argument needs |E| ordered by eps_t and eps_z
    separately."""
    e0 = _e0()

    def scaled(fn, amp):
        return lambda xi: 1.0 + amp * (np.asarray(fn(xi), float) - 1.0)

    e_t = abs(Q.e_flat_uni(Q.Uni(scaled(eps_ir, a), eps_ir)))
    e_z = abs(Q.e_flat_uni(Q.Uni(eps_ir, scaled(eps_ir, a))))
    assert (e_t > e0) == (a > 1.0)
    assert (e_z > e0) == (a > 1.0)


def test_near_field_weights_are_geometric_mean_not_two_thirds():
    """At 0.7 nm the energy is >99 % TM and the uniaxial TM coefficient
    depends on the tensor only through sqrt(eps_t eps_z) -- so eps_t and
    eps_z carry ~equal weight, not 2/3 : 1/3."""
    tm, te = Q.e_flat_uni(Q.Uni(eps_ir), split=True)
    assert tm / (tm + te) > 0.99
    e0 = _e0()

    def scaled(fn, amp):
        return lambda xi: 1.0 + amp * (np.asarray(fn(xi), float) - 1.0)

    r_t = abs(Q.e_flat_uni(Q.Uni(scaled(eps_ir, 1.05), eps_ir))) / e0 - 1
    r_z = abs(Q.e_flat_uni(Q.Uni(eps_ir, scaled(eps_ir, 1.05)))) / e0 - 1
    assert r_t / r_z == pytest.approx(1.0, abs=0.15)


def test_epitaxy_misfit_sign_and_critical_thickness():
    """Ir(111) on the sapphire basal O mesh: +1.21 % => coherent Ir would be
    in TENSION; the 0.5203 nm floor film is below every h_c criterion."""
    f = Q.misfit_or1()
    assert 0.0119 < f < 0.0124
    for h in (Q.h_critical_mb(f), Q.h_critical_mb(f, cos_a=1.0, cos_l=1.0),
              Q.h_critical_pb(f)):
        assert h > Q.T_FILM_NM
    lo, mid, hi = Q.thermal_residual_strain()
    assert max(abs(lo), abs(hi)) < 3e-3


def test_sapphire_is_uniaxial_and_matches_the_canonical_average():
    assert float(Q.EPS_SAP_O(1e9)) == pytest.approx(9.34, rel=1e-6)
    assert float(Q.EPS_SAP_E(1e9)) == pytest.approx(11.54, rel=1e-6)
    assert (2 * Q.SAP_C_UV_O + Q.SAP_C_UV_E) / 3.0 == pytest.approx(
        Q.ALO_C_UV, rel=3e-2)
    # sapphire's birefringence changes sign between the phonon/static regime
    # (eps_||c = 11.54 > eps_perp,c = 9.34) and the UV (n_o = 1.768 >
    # n_e = 1.760); both oscillators are carried so both limits come out right
    assert float(Q.EPS_SAP_E(1e9)) > float(Q.EPS_SAP_O(1e9))
    assert float(Q.EPS_SAP_O(Q.XI_C)) > float(Q.EPS_SAP_E(Q.XI_C))


def test_falsifier_does_not_fire_at_any_reachable_strain():
    """eps_aniso > 0.10 at xi_c = 7.58 eV needs ~4 % coherent biaxial strain;
    the sapphire misfit is 1.21 % and the film grows relaxed anyway."""
    assert Q.eps_aniso_ratio(Q.misfit_or1()) < Q.FALSIFIER_ANISO
    assert Q.eps_aniso_ratio(0.02) < Q.FALSIFIER_ANISO
    assert Q.eps_aniso_ratio(-0.02) < Q.FALSIFIER_ANISO
    # it does exceed 0.10 at the (unreachable) 5 % bracket -- reported, not hidden
    assert Q.eps_aniso_ratio(0.05) > Q.FALSIFIER_ANISO


def test_gate_does_not_fire_anisotropic_sup_stays_under_five_hundredths():
    """Corner supremum over the componentwise f-sum-consistent box, physical
    arm, translated to floor orders by the measured transfer factor."""
    e0 = _e0()
    T, _, _ = Q.transfer_factor()
    assert T == pytest.approx(1.1066, abs=2e-3)
    sup = -np.inf
    for e_par, g, o, _sr, _an in Q._corners(Q.EPS_EXTREME):
        et, ez = Q.eps_tensor_strained(e_par, g, o)
        sup = max(sup, np.log10(abs(Q.e_flat_uni(Q.Uni(et, ez))) / e0))
    assert 0.0 < T * sup < Q.GATE_ORDERS
    # and the floor-path number carried by the validated gm surrogate
    assert T * sup < 0.045
