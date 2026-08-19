"""N6 coherence-budget engine — fast regression tests (Q-8).

Covers the additions to scripts/t1_driven_redistribution.py that resolve the
damped Floquet-vacuum transient in time:

  - rho as an affine form (rho_point_form / period_avg_form) vs rho_profile
  - mode-dependent damping shape (uniform vs ohmic)
  - unit-circle regularization of the Floquet multipliers (the fix that makes
    the drive-heated floor kappa-independent instead of divergent)
  - the closed-form damped evolution vs direct iteration of the period map
  - hard physics gates along the damped trajectory: Gaussian physicality,
    the exact invariant Int rho dx = <:H0:> >= 0, loss can only RAISE the
    period-averaged local density (it never deepens the dip)
  - the hold-time law n_hold ~ ln(1+r)/(kappa T_d), r = |rho_F|/rho_ss

All CPU, no Docker.  Full-size scans live in the script's CLI
(`coherence`, `rscan`, `cohqi`).
"""

import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import t1_driven_redistribution as n5  # noqa: E402

PI = np.pi


def tiny(N=10, M=8, kappa=0.0):
    """Small driven cavity in the quasi-static (sustained-dip) regime."""
    cav = n5.Cavity(N=N)
    drv = n5.Drive(delta0=0.2, wd=0.3074 * PI, kappa=kappa)
    K = n5.build_K(cav, drv, nx=1001)
    return cav, drv, K, M


class TestForms:
    def test_rho_point_form_matches_profile(self):
        cav, drv, K, _ = tiny()
        rng = np.random.default_rng(0)
        V = n5.squeezed_V(cav.N, 0.4 * rng.standard_normal(cav.N),
                          2 * PI * rng.random(cav.N))
        x0 = 0.4425
        Q = n5.rho_point_form(cav, x0)
        got = float(np.trace(Q @ V) - 0.5 * np.trace(Q))
        assert got == pytest.approx(
            n5.rho_profile(cav, V, np.array([x0]))[0], rel=1e-10, abs=1e-12)

    def test_period_avg_form_matches_direct_average(self):
        cav, drv, K, M = tiny(kappa=0.02)
        fl = n5.floquet_period(cav, drv, K, M_samples=M)
        x0 = 0.4425
        Q = n5.rho_point_form(cav, x0)
        G, c = n5.period_avg_form(fl, Q)
        V0 = n5.vacuum_V(cav.N)
        direct = n5.rho_profile(cav, n5.period_averaged_V(fl, V0),
                                np.array([x0]))[0]
        assert float(np.trace(G @ V0) + c) == pytest.approx(direct, rel=1e-9,
                                                            abs=1e-12)


class TestDamping:
    def test_shape_uniform_and_ohmic(self):
        cav = n5.Cavity(N=6)
        assert np.allclose(n5.damping_shape(cav, n5.Drive()), 1.0)
        s = n5.damping_shape(cav, n5.Drive(kappa_exp=1.0))
        assert np.allclose(s[:6], np.arange(1, 7))
        assert np.allclose(s[6:], np.arange(1, 7))

    def test_uniform_drift_unchanged(self):
        cav, drv, K, _ = tiny(kappa=0.05)
        M = n5.drift(0.3, cav, drv, K)
        M0 = n5.drift(0.3, cav, replace(drv, kappa=0.0), K)
        assert np.allclose(M, M0 - 0.025 * np.eye(2 * cav.N), atol=1e-14)

    def test_no_drive_damped_steady_state_is_bare_vacuum(self):
        """T=0 bath in the BARE vacuum: with the drive off nothing heats."""
        cav, drv, K, M = tiny(kappa=0.05)
        drv = replace(drv, delta0=0.0)
        fl = n5.floquet_period(cav, drv, K, M_samples=M)
        V = n5.periodic_steady_state(fl)
        assert np.max(np.abs(V - 0.5 * np.eye(2 * cav.N))) < 1e-8


class TestRegularization:
    def test_multipliers_on_unit_circle_and_VF_exactly_invariant(self):
        cav, drv, K, M = tiny()
        fl0 = n5.floquet_period(cav, drv, K, M_samples=M)
        VF = n5.floquet_invariant_state(fl0, cav.N)
        spec = n5.regularized_spectrum(fl0["Phi_T"])
        assert spec["mult_dev"] < 1e-8
        assert spec["cond_U"] < 1e3
        assert spec["reg_shift"] < 1e-8          # regularization is a nudge
        P = spec["Phi_reg"]
        # V_F is invariant under the REGULARIZED map to machine precision
        assert np.max(np.abs(P @ VF @ P.T - VF)) < 1e-9

    def test_unstable_point_is_refused(self):
        """A parametric-instability tongue must raise, not return numbers."""
        cav = n5.Cavity(N=4)
        drv = n5.Drive(delta0=0.5, wd=2.0 * PI, x_c=0.5, w=0.2,
                       Omega_c=100 * PI)
        K = n5.build_K(cav, drv, nx=1001)
        fl = n5.floquet_period(cav, drv, K, M_samples=8)
        assert not fl["stable"]
        with pytest.raises(RuntimeError):
            n5.regularized_spectrum(fl["Phi_T"])


class TestDampedEvolution:
    def test_closed_form_matches_direct_iteration(self):
        cav, drv, K, M = tiny(kappa=0.02)
        ev = n5.DampedFloquetEvolution(cav, drv, K, M_samples=M)
        V = ev.VF.copy()
        devs = []
        for n in range(12):
            devs.append(float(np.max(np.abs(ev.V(n) - V))))
            V = ev.fl["Phi_T"] @ V @ ev.fl["Phi_T"].T + ev.fl["C_T"]
        assert max(devs) < 1e-9
        # and the residual is the NAIVE method's accumulation, so it grows
        assert devs[11] > devs[1] > devs[0] == 0.0

    def test_V0_is_the_floquet_vacuum(self):
        cav, drv, K, M = tiny(kappa=0.02)
        ev = n5.DampedFloquetEvolution(cav, drv, K, M_samples=M)
        assert np.array_equal(ev.V(0), ev.VF)

    def test_steady_state_matches_lyapunov_solve(self):
        """At moderate kappa the discrete-Lyapunov solve is still reliable;
        the closed form must agree with it there."""
        cav, drv, K, M = tiny(kappa=0.02)
        ev = n5.DampedFloquetEvolution(cav, drv, K, M_samples=M)
        Vl = n5.periodic_steady_state(ev.fl)
        assert np.max(np.abs(ev.V_steady() - Vl)) < 1e-9

    def test_drive_heated_floor_is_kappa_independent(self):
        """The N5 non-commuting-limits result, now stable at small kappa:
        rho_ss must NOT drift as kappa -> 0 (it did, to negative values,
        before the multipliers were regularized)."""
        cav, drv, K, M = tiny(kappa=0.0)
        Q = n5.rho_point_form(cav, 0.4425)
        vals = []
        for kappa in (2e-3, 2e-5):
            ev = n5.DampedFloquetEvolution(cav, replace(drv, kappa=kappa), K,
                                           M_samples=M)
            G, c = n5.period_avg_form(ev.fl, Q)
            vals.append(float(np.trace(G @ ev.V_steady()) + c))
        assert vals[0] > 0 and vals[1] > 0
        assert abs(vals[1] - vals[0]) / vals[0] < 0.02


class TestGates:
    def test_physicality_and_energy_invariant_along_the_trajectory(self):
        cav, drv, K, M = tiny(kappa=2e-3)
        ev = n5.DampedFloquetEvolution(cav, drv, K, M_samples=M)
        for n in (0, 1, 3, 10, 30, 100, 1000):
            Vn = ev.V(n)
            assert n5.check_physical(Vn, cav.N) > -1e-6
            assert n5.total_energy(cav, n5.period_averaged_V(ev.fl, Vn)) >= -1e-8

    def test_loss_never_deepens_the_dip(self):
        """Monotone burial: the period-averaged local density rises from the
        lossless Floquet-vacuum value.  A row below rho_F would be a bug."""
        cav, drv, K, M = tiny(kappa=2e-3)
        ev = n5.DampedFloquetEvolution(cav, drv, K, M_samples=M)
        Q = n5.rho_point_form(cav, 0.4425)
        G0, c0 = n5.period_avg_form(ev.fl0, Q)
        G, c = n5.period_avg_form(ev.fl, Q)
        rho_F = float(np.trace(G0 @ ev.VF) + c0)
        assert rho_F < 0
        curve = n5.coherence_curve(ev, G, c, np.arange(0, 400, 20))
        assert curve.min() >= rho_F - 1e-12
        assert np.all(np.diff(curve) > 0)


class TestHoldLaw:
    def test_hold_time_matches_ln1pr_over_kappaT(self):
        cav, drv, K, M = tiny(kappa=2e-4)
        ev = n5.DampedFloquetEvolution(cav, drv, K, M_samples=M)
        Q = n5.rho_point_form(cav, 0.4425)
        G0, c0 = n5.period_avg_form(ev.fl0, Q)
        G, c = n5.period_avg_form(ev.fl, Q)
        rho_F = float(np.trace(G0 @ ev.VF) + c0)
        rho_ss = float(np.trace(G @ ev.V_steady()) + c)
        r = -rho_F / rho_ss
        assert 0.005 < r < 0.02            # the ~1% prefactor of record
        n_hold = n5.crossover_period(ev, G, c)
        n_pred = np.log1p(r) / ev.kTd + 0.5
        assert abs(n_hold - n_pred) <= 1.0

    def test_hold_time_is_linear_in_Q(self):
        cav, drv, K, M = tiny()
        Q = n5.rho_point_form(cav, 0.4425)
        holds = {}
        for kappa in (2e-5, 2e-6):
            ev = n5.DampedFloquetEvolution(cav, replace(drv, kappa=kappa), K,
                                           M_samples=M)
            G, c = n5.period_avg_form(ev.fl, Q)
            holds[kappa] = n5.crossover_period(ev, G, c)
        assert holds[2e-6] / holds[2e-5] == pytest.approx(10.0, rel=0.02)


class TestProbeGuard:
    def test_n6_mask_excludes_the_near_wall_cutoff_zone(self):
        """Narrow-slab rows must not report a dip at x ~ 0.08, where the
        profile is set by the modulation cutoff (sign of the drive-heated
        floor flips under a +-20% Omega_c change)."""
        xs = np.linspace(0.02, 0.98, 385)
        drv = n5.Drive(x_c=0.2, w=0.04)
        m6 = n5.outside_mask_n6(xs, drv)
        m5 = n5.outside_mask(xs, drv)
        assert m6.sum() > 50
        assert xs[m6].min() >= 2 * PI / drv.Omega_c
        assert xs[m5].min() < 0.10          # the N5 mask lets the wall zone in
        assert np.all(m6 <= m5 | ~m5)       # sanity: both are boolean masks

    def test_pick_probe_lands_inside_the_guarded_region(self):
        cav, drv, K, _ = tiny()
        drv = replace(drv, w=0.05)
        K = n5.build_K(cav, drv, nx=1001)
        x0, rho_dip, row = pick_probe_wrapper(cav, drv, K)
        assert 2 * PI / drv.Omega_c <= x0 <= 1 - 2 * PI / drv.Omega_c
        assert abs(x0 - drv.x_c) > 3 * drv.w
        assert rho_dip < 0


def pick_probe_wrapper(cav, drv, K):
    xs = np.linspace(0.02, 0.98, 129)
    return n5.pick_probe(cav, drv, K, xs)


class TestDressedBath:
    def test_floquet_vacuum_is_invariant_under_a_dressed_bath(self):
        """The heating is entirely a statement about WHICH vacuum the bath is
        in: a bath equilibrated with the Floquet vacuum leaves the dip alone."""
        cav, drv, K, M = tiny(kappa=1e-2)
        rep = n5.dressed_bath_check(cav, drv, K, M_samples=M)
        assert rep["invariance_residual"] < 1e-9 * max(1.0, rep["scale"])
