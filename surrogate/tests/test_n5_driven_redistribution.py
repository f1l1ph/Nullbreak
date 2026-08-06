"""
N5 driven-cavity redistribution engine — fast regression tests (Q-3).

Covers the physics gates of scripts/t1_driven_redistribution.py:
  - symplectic propagator / vacuum fixed point
  - free-evolution theorem: time-averaged local rho = sum_n N_n w_n >= 0
  - DCE parametric growth-rate anchor
  - energy invariant Int rho dx = <:H0:> >= 0 (redistribution, not creation)
  - damped no-drive steady state = vacuum
  - QuTiP Fock-space cross-check of the covariance engine (small dims)

All CPU, no Docker.  Full-size experiments live in the script's CLI.
"""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import t1_driven_redistribution as n5  # noqa: E402

PI = np.pi


def small_cavity(N=8):
    return n5.Cavity(N=N)


class TestEngine:
    def test_propagator_symplectic_and_vacuum_invariant(self):
        cav = small_cavity()
        drv = n5.Drive(delta0=0.0, wd=2.35 * PI)
        K = n5.build_K(cav, drv, nx=1001)
        fl = n5.floquet_period(cav, drv, K, M_samples=8)
        O = n5.sympl_form(cav.N)
        assert np.max(np.abs(fl["Phi_T"].T @ O @ fl["Phi_T"] - O)) < 1e-7
        V = n5.floquet_invariant_state(fl, cav.N)
        assert np.max(np.abs(V - 0.5 * np.eye(2 * cav.N))) < 1e-8
        xs = np.linspace(0.05, 0.95, 37)
        assert np.max(np.abs(n5.rho_profile(cav, V, xs))) < 1e-6

    def test_driven_propagator_still_symplectic(self):
        cav = small_cavity()
        drv = n5.Drive(delta0=0.2, wd=2.35 * PI)
        K = n5.build_K(cav, drv, nx=1001)
        fl = n5.floquet_period(cav, drv, K, M_samples=8)
        O = n5.sympl_form(cav.N)
        assert np.max(np.abs(fl["Phi_T"].T @ O @ fl["Phi_T"] - O)) < 1e-7

    def test_damped_nodrive_steady_state_is_vacuum(self):
        cav = small_cavity()
        drv = n5.Drive(delta0=0.0, wd=2.0 * PI, kappa=0.3)
        K = n5.build_K(cav, drv, nx=1001)
        fl = n5.floquet_period(cav, drv, K, M_samples=8)
        V = n5.periodic_steady_state(fl)
        assert np.max(np.abs(V - 0.5 * np.eye(2 * cav.N))) < 1e-7


class TestFreeTheorem:
    def test_time_average_matches_occupation_formula(self):
        cav = small_cavity()
        rng = np.random.default_rng(1)
        V0 = n5.squeezed_V(cav.N, 0.7 * rng.standard_normal(cav.N),
                           2 * PI * rng.random(cav.N))
        x0 = 0.37
        pred = float(np.sum(n5.mode_occupations(cav, V0)
                            * n5.w_weights(cav, np.array([x0]))[:, 0]))
        got = n5.free_window_avg_rho(cav, V0, x0, 41.3, nt=8000)
        assert pred > 0
        assert abs(got - pred) / pred < 2e-2

    def test_weights_strictly_positive(self):
        cav = small_cavity()
        xs = np.linspace(1e-3, 1 - 1e-3, 501)
        assert np.min(n5.w_weights(cav, xs)) > 0

    def test_physicality_of_squeezed_states(self):
        cav = small_cavity()
        rng = np.random.default_rng(2)
        V0 = n5.squeezed_V(cav.N, rng.standard_normal(cav.N),
                           2 * PI * rng.random(cav.N))
        S = n5.two_mode_squeeze(cav.N, 1, 3, 0.5)
        V0 = S @ V0 @ S.T
        assert n5.check_physical(V0, cav.N) > -1e-9


class TestPhysicsGates:
    def test_dce_growth_rate_anchor(self):
        cav = n5.Cavity(N=1)
        drv = n5.Drive(delta0=0.04, wd=2.0 * PI, x_c=0.5, w=0.2,
                       Omega_c=100 * PI)
        K = n5.build_K(cav, drv, nx=2001)
        fl = n5.floquet_period(cav, drv, K, M_samples=8)
        lam_meas = np.log(fl["mu_max"]) / fl["Td"]
        lam_pred = drv.delta0 * K[0, 0] / 4.0
        assert abs(lam_meas - lam_pred) / lam_pred < 0.05

    def test_energy_invariant_nonnegative_when_driven(self):
        cav = n5.Cavity(N=16)
        drv = n5.Drive(delta0=0.15, wd=2.35 * PI)
        K = n5.build_K(cav, drv, nx=1001)
        fl = n5.floquet_period(cav, drv, K, M_samples=12)
        assert fl["stable"]
        V = n5.floquet_invariant_state(fl, cav.N)
        Vbar = n5.period_averaged_V(fl, V)
        assert n5.total_energy(cav, Vbar) >= -1e-10
        assert n5.check_physical(V, cav.N) > -1e-7

    def test_flanagan_bound_normalization(self):
        # <rho>_f >= -1/(24 pi sigma^2) for Gaussian sampling
        assert n5.flanagan_bound(1.0) == pytest.approx(-1.0 / (24 * PI))

    def test_static_slab_ground_state(self):
        cav = n5.Cavity(N=16)
        drv = n5.Drive(delta0=0.2)
        K = n5.build_K(cav, drv, nx=1001)
        V = n5.static_ground_V(cav, K, 0.2)
        assert n5.check_physical(V, cav.N) > -1e-8
        # ground state of the perturbed H, so <:H0:> excess must be >= 0
        assert n5.total_energy(cav, V) >= -1e-10
        # and it must redistribute: somewhere below the bare-vacuum baseline
        xs = np.linspace(0.05, 0.95, 181)
        assert np.min(n5.rho_profile(cav, V, xs)) < 0


class TestQutipCrossCheck:
    def test_second_moments_match_fock_evolution(self):
        rep = n5.qutip_crosscheck()
        assert rep["V5_max_absdiff"] < 5e-3
