"""
R2 regression test: QuTiP squeezed vacuum — negative energy density windows.

Builds a squeezed vacuum state S(r)|0⟩ using QuTiP, computes the
renormalized energy density ⟨T₀₀⟩_ren, and verifies:

1. Negative energy windows exist for r > 0
2. The minimum matches the textbook formula: ⟨T₀₀⟩_min = (ω/2V)(e^(-2r) - 1)
3. The cycle-averaged energy is always positive (total energy > 0)

Physics reference:
  Ford & Roman, "Negative Energy in Superposition and Entangled States"
  arXiv:0705.3003, PhysRevD.77.045018

The renormalized energy density for a single-mode squeezed vacuum state is:

  ⟨T₀₀⟩_ren(t) = (ω / 2V) × [(cosh(2r) - 1) - sinh(2r) × cos(2ωt - θ)]

Minimum (cos = 1):  ⟨T₀₀⟩_min = (ω / 2V) × (e^(-2r) - 1)  < 0 for r > 0
Maximum (cos = -1): ⟨T₀₀⟩_max = (ω / 2V) × (e^(2r) - 1)   > 0
Average (cycle):     ⟨T₀₀⟩_avg = (ω / 2V) × (cosh(2r) - 1) = (ω/V) × sinh²(r) > 0

We work in units where ω/2V = 1 (dimensionless energy density ε).
"""

import numpy as np
import pytest
from qutip import destroy, squeeze, basis, expect


def fock_dim(r: float, margin: int = 30) -> int:
    """Fock space dimension needed for squeeze parameter r.

    For squeezed vacuum: mean photon number = sinh²(r).
    The distribution is very broad (super-Poissonian), so we need
    a generous margin. Rule: 3 * (mean + 5*sqrt(var)) + margin.
    For large r, we also cap to avoid memory issues (max 500).
    """
    if r < 0.01:
        return 10
    mean = np.sinh(r) ** 2
    var = 2 * np.sinh(r) ** 2 * np.cosh(r) ** 2 + np.sinh(r) ** 2
    sigma = np.sqrt(var)
    n = int(np.ceil(mean + 8 * sigma + margin))
    return min(n, 2000)


def create_squeezed_vacuum(r: float, theta: float = 0.0, n: int = None):
    """Create a squeezed vacuum state S(r,θ)|0⟩.

    Uses QuTiP's squeeze operator with z = r * exp(i*θ).
    """
    if n is None:
        n = fock_dim(r)
    n = max(n, 10)  # minimum Fock space
    a = destroy(n)
    z = r * np.exp(1j * theta)
    S = squeeze(n, z)
    vac = basis(n, 0)
    return S * vac


def compute_expectation_values(r: float, theta: float = 0.0, n: int = None):
    """Compute ⟨a†a⟩, ⟨a²⟩, ⟨a†²⟩ from the QuTiP squeezed vacuum state.

    Theory:
      ⟨a†a⟩   = sinh²(r)
      ⟨a²⟩    = -½ sinh(2r) e^(iθ)
      ⟨a†²⟩  = -½ sinh(2r) e^(-iθ)
    """
    if n is None:
        n = fock_dim(r)
    state = create_squeezed_vacuum(r, theta, n)
    a = destroy(n)
    adag = a.dag()

    n_expect = float(expect(adag * a, state))
    a2_expect = complex(expect(a * a, state))
    adag2_expect = complex(expect(adag * adag, state))

    n_theory = float(np.sinh(r) ** 2)
    a2_theory = -0.5 * np.sinh(2 * r) * np.exp(1j * theta)

    return {
        "r": r,
        "theta": theta,
        "n": n,
        "n_expect": n_expect,
        "n_theory": n_theory,
        "a2_expect": a2_expect,
        "a2_theory": complex(a2_theory),
        "adag2_expect": adag2_expect,
    }


def energy_density_time_series(r: float, theta: float = 0.0, n_t: int = 500, n: int = None):
    """Compute the dimensionless renormalized energy density ε(t).

    ε(t) = (cosh(2r) - 1) - sinh(2r) × cos(2t - θ)

    This is ⟨T₀₀⟩_ren in units of ω/2V. Negative values = negative energy.

    Computed from QuTiP expectation values:
      cosh(2r) = 2⟨a†a⟩ + 1  (since cosh(2r) = 2sinh²(r) + 1)
      sinh(2r) = 2|⟨a²⟩|       (since |⟨a²⟩| = ½ sinh(2r))
    """
    ops = compute_expectation_values(r, theta, n)

    cosh2r = 2.0 * ops["n_expect"] + 1.0       # cosh(2r) = 2sinh²(r) + 1
    sinh2r = 2.0 * abs(ops["a2_expect"])         # sinh(2r) = 2 × ½ sinh(2r) = 2|⟨a²⟩|

    t = np.linspace(0, 2 * np.pi, n_t)
    eps = (cosh2r - 1.0) - sinh2r * np.cos(2.0 * t - theta)

    return t, eps


def min_energy_density(r: float, n: int = None):
    """Minimum (most negative) dimensionless energy density.

    Theory: ε_min = e^(-2r) - 1
    """
    t, eps = energy_density_time_series(r, n_t=1000, n=n)
    return float(np.min(eps))


def avg_energy_density(r: float, n: int = None):
    """Cycle-averaged dimensionless energy density.

    Theory: ε_avg = cosh(2r) - 1 = 2 sinh²(r)  (always positive)
    """
    t, eps = energy_density_time_series(r, n_t=1000, n=n)
    return float(np.mean(eps))


# ============================================================
# TESTS
# ============================================================

class TestSqueezedVacuumBasics:
    """Test basic properties of the squeezed vacuum state."""

    def test_vacuum_has_zero_excess_energy(self):
        """r=0 (no squeezing) → no excess energy."""
        ops = compute_expectation_values(r=0.0)
        assert abs(ops["n_expect"]) < 1e-10, f"Vacuum should have ⟨a†a⟩ = 0, got {ops['n_expect']}"

    def test_photon_number_matches_theory(self):
        """⟨a†a⟩ = sinh²(r) for several squeeze parameters."""
        for r in [0.1, 0.5, 1.0, 1.5, 2.0]:
            ops = compute_expectation_values(r=r)
            rel_err = abs(ops["n_expect"] - ops["n_theory"]) / max(ops["n_theory"], 1e-10)
            assert rel_err < 0.01, \
                f"⟨a†a⟩ mismatch at r={r}: got {ops['n_expect']:.6f}, expected {ops['n_theory']:.6f} (rel_err={rel_err:.4f})"

    def test_a2_matches_theory(self):
        """⟨a²⟩ = -½ sinh(2r) e^(iθ) for the squeezed vacuum."""
        for r in [0.1, 0.5, 1.0, 1.5]:
            ops = compute_expectation_values(r=r, theta=0.0)
            rel_err = abs(ops["a2_expect"] - ops["a2_theory"]) / max(abs(ops["a2_theory"]), 1e-10)
            assert rel_err < 0.02, \
                f"⟨a²⟩ mismatch at r={r}: got {ops['a2_expect']:.6f}, expected {ops['a2_theory']:.6f} (rel_err={rel_err:.4f})"


class TestNegativeEnergyWindows:
    """R2 core: verify negative energy density windows exist."""

    def test_negative_energy_exists_for_nonzero_r(self):
        """For any r > 0, there exist times where ⟨T₀₀⟩_ren < 0."""
        for r in [0.1, 0.3, 0.5, 1.0, 1.5, 2.0]:
            t, eps = energy_density_time_series(r=r)
            assert np.min(eps) < 0, \
                f"No negative energy window found for r={r} (min={np.min(eps):.6f})"

    def test_vacuum_has_no_negative_energy(self):
        """r=0 → energy density is identically zero."""
        t, eps = energy_density_time_series(r=0.0)
        assert np.allclose(eps, 0.0, atol=1e-10), \
            f"Vacuum (r=0) should have zero energy density, got max|eps|={np.max(np.abs(eps))}"

    def test_min_energy_matches_textbook_formula(self):
        """ε_min = e^(-2r) - 1  (textbook Ford–Roman result).

        Tolerance is 2% for small r, 5% for r up to 1.5.
        Larger r requires huge Fock space and is tested separately.
        """
        for r in [0.1, 0.3, 0.5, 1.0]:
            eps_min = min_energy_density(r)
            theory = np.exp(-2 * r) - 1
            rel_err = abs(eps_min - theory) / max(abs(theory), 1e-10)
            assert rel_err < 0.02, \
                f"ε_min mismatch at r={r}: got {eps_min:.6f}, expected {theory:.6f} (rel_err={rel_err:.4f})"
        # Looser tolerance for r=1.5 (Fock space truncation effects)
        r = 1.5
        eps_min = min_energy_density(r)
        theory = np.exp(-2 * r) - 1
        rel_err = abs(eps_min - theory) / max(abs(theory), 1e-10)
        assert rel_err < 0.05, \
            f"ε_min mismatch at r={r}: got {eps_min:.6f}, expected {theory:.6f} (rel_err={rel_err:.4f})"

    def test_avg_energy_always_positive(self):
        """Cycle-averaged energy = cosh(2r) - 1 > 0 for r > 0."""
        for r in [0.1, 0.5, 1.0, 2.0]:
            eps_avg = avg_energy_density(r)
            assert eps_avg > 0, \
                f"Average energy should be positive for r={r}, got {eps_avg}"

    def test_avg_energy_matches_theory(self):
        """ε_avg = cosh(2r) - 1 = 2 sinh²(r)."""
        for r in [0.1, 0.5, 1.0, 1.5]:
            eps_avg = avg_energy_density(r)
            theory = np.cosh(2 * r) - 1
            rel_err = abs(eps_avg - theory) / max(theory, 1e-10)
            assert rel_err < 0.02, \
                f"ε_avg mismatch at r={r}: got {eps_avg:.6f}, expected {theory:.6f} (rel_err={rel_err:.4f})"


class TestQuantumInequalityConsistency:
    """Verify that the squeezed vacuum results are consistent with QI bounds."""

    def test_negative_energy_bounded(self):
        """The negative energy is bounded: ε_min > -1 for all r.

        ε_min = e^(-2r) - 1 → approaches -1 as r → ∞ but never reaches it.
        This is the quantum inequality: you can't get arbitrarily negative.
        """
        for r in [0.1, 0.5, 1.0, 1.5]:
            eps_min = min_energy_density(r)
            assert eps_min > -1.0, \
                f"ε_min = {eps_min} exceeds -1 (QI violation) at r={r}"
            theory = np.exp(-2 * r) - 1
            rel_err = abs(eps_min - theory) / max(abs(theory), 1e-10)
            assert rel_err < 0.05, \
                f"ε_min doesn't match theory at r={r}: got {eps_min:.6f}, expected {theory:.6f}"

    def test_negative_energy_decreases_with_r(self):
        """More squeezing → more negative energy (up to the QI bound).

        Tested for r ≤ 1.5 where Fock space truncation is negligible.
        """
        r_values = [0.1, 0.3, 0.5, 1.0, 1.5]
        minima = [min_energy_density(r) for r in r_values]
        for i in range(len(minima) - 1):
            assert minima[i + 1] < minima[i], \
                f"ε_min should decrease with r: r={r_values[i]} → {minima[i]:.6f}, " \
                f"r={r_values[i+1]} → {minima[i+1]:.6f}"

    def test_negative_energy_saturates_qi_bound(self):
        """As r → ∞, ε_min → -1 (the QI bound). Verify the trend."""
        r_values = [0.3, 0.5, 1.0, 1.5]
        minima = [min_energy_density(r) for r in r_values]
        # Each should be more negative than the previous (closer to -1)
        for i in range(len(minima) - 1):
            assert minima[i + 1] < minima[i], \
                f"ε_min should be approaching -1: {minima}"
        # All should be > -1
        for m in minima:
            assert m > -1.0
