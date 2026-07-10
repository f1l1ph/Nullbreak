"""R3 numerical test: Warp Factory warp-drive energy-condition maps.

Builds the Alcubierre (1994) and Lentz (2021) warp-drive metrics with Warp
Factory (github.com/NerdsWithAttitudes/WarpFactory, pinned commit 03b10cb)
inside the ``nullbreak/octave-warpfactory`` Docker image, solves the Einstein
field equations for the full stress-energy, and checks the pointwise energy
conditions -- mirroring how R1 validated SCUFF-EM against the analytic Casimir
result.

Physics / units notes
---------------------
* **Static single time slice.** Both tests use ``gridSize(1) = 1``. Warp
  Factory's finite-difference stencil returns a zero derivative along any axis
  with < 5 samples, so a single time slice zeroes the *time* derivatives and
  the solver returns the static Hamiltonian-constraint energy density. That is
  precisely the quantity Alcubierre wrote in closed form, and it sidesteps
  reconciling the time-coordinate factor of ``c`` (WF's spatial step is metres,
  the time step is seconds). The orchestrator's confirmed smoke test likewise
  used a t=1 grid.
* **Units.** WF's ``einE`` multiplies the Einstein tensor by ``c**4/(8 pi G)``,
  so the stress-energy is in SI J/m^3. With lapse ``alpha = 1`` (true here) the
  contravariant ``T^{00}`` equals the Eulerian energy density.
* **Sign convention.** ``getEnergyConditions`` returns the most-violating value
  at each point; **negative => the condition is violated** (negative energy
  required).

STRONG validation (Alcubierre) -- R1-style analytic match
--------------------------------------------------------
Alcubierre's Eulerian energy density has the closed form (SI)

    rho = c^4/(8 pi G) * [ -(v^2 (y^2 + z^2)/(4 r^2)) (f'(r))^2 ]  <= 0,

with ``f`` the WF shape function. The driver computes this on the grid and
returns the L2 relative error against WF's ``T^{00}``. We assert the fine grid
matches to <= 5% (comparable to R1's 2.7% Casimir match) and that the error
*decreases* with resolution (convergence). We also check the negative energy is
localized in the bubble wall (``r ~ R``), not the centre or far field.

Lentz (2021) -- contested positive-energy soliton
-------------------------------------------------
Lentz claimed a *positive-energy* soliton; the Warp Factory paper (Helmerich et
al. 2024, arXiv:2404.03095) re-solved the full stress-energy numerically and
found energy-condition violations. We reproduce THAT: WF reports NEC and WEC
violated (strongly negative) with genuine negative energy density present. The
Lentz shift template is piecewise-constant, so its energy density comes from
finite-difference spikes at the region boundaries -- the violation *magnitude*
does not converge with resolution (it grows), but its presence is robust. We
therefore assert the violation persists and does not vanish under refinement,
and we do NOT present the positive-energy claim as settled (firewall F3/F4).

Runtime
-------
Slow test (~2-3 min on 2 cores): four Warp Factory solves (two metrics x two
resolutions) plus four energy-condition evaluations each, in Docker. Marked
``slow``; skips cleanly when Docker or the image is unavailable.
"""

import shutil
import subprocess

import pytest

from ignition.driver import OCTAVE_IMAGE, evaluate_metric

# --- Alcubierre configuration (fixed physical domain, two resolutions) --------
ALC_DOMAIN = 20.0     # full box side, metres (half-width 10 m)
ALC_R = 5.0           # bubble radius, m
ALC_SIGMA = 1.0       # wall thickness parameter, 1/m
ALC_V = 2.0           # speed in units of c (sets magnitude ~ v^2; math test)
ALC_NS_COARSE = 25
ALC_NS_FINE = 45
ALC_L2_TOL = 0.05     # analytic-match tolerance on the fine grid (cf. R1's 2.7%)

# --- Lentz configuration (fixed physical soliton + domain, two resolutions) ---
LENTZ_DOMAIN = 30.0   # full box side, metres
LENTZ_SCALE = 5.0     # soliton template size, metres (fixed across resolutions)
LENTZ_V = 1.0
LENTZ_NS_COARSE = 25
LENTZ_NS_FINE = 41
LENTZ_EC_FLOOR = -1e40  # a "real" violation is far below numerical noise


def _octave_available() -> bool:
    """True if the docker CLI and the Warp Factory Octave image are present."""
    if shutil.which("docker") is None:
        return False
    try:
        r = subprocess.run(
            ["docker", "image", "inspect", OCTAVE_IMAGE],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return r.returncode == 0


def _alc(ns: int) -> dict:
    return evaluate_metric(
        "alcubierre",
        {
            "Ns": ns,
            "gridScale": ALC_DOMAIN / (ns - 1),
            "v": ALC_V,
            "R": ALC_R,
            "sigma": ALC_SIGMA,
        },
    )


def _lentz(ns: int) -> dict:
    return evaluate_metric(
        "lentz",
        {
            "Ns": ns,
            "gridScale": LENTZ_DOMAIN / (ns - 1),
            "v": LENTZ_V,
            "scale": LENTZ_SCALE,
        },
    )


@pytest.mark.slow
def test_alcubierre_energy_conditions():
    """R3: Alcubierre requires negative energy in the wall; WF T^00 matches the
    closed-form Eulerian density to <=5% and converges with resolution."""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    coarse = _alc(ALC_NS_COARSE)
    fine = _alc(ALC_NS_FINE)

    # --- Energy conditions violated at both resolutions (robust) ---
    for res in (coarse, fine):
        ec = res["energy_conditions"]
        assert ec["nec_min"] < 0, f"NEC should be violated: {ec}"
        assert ec["wec_min"] < 0, f"WEC should be violated: {ec}"
        assert res["nec"] is False and res["wec"] is False

    # --- Negative energy density, localized in the bubble wall (r ~ R) ---
    assert fine["energy_density"]["min"] < 0, "energy density must go negative"
    dx = ALC_DOMAIN / (ALC_NS_FINE - 1)
    assert abs(fine["min_cell_radius"] - ALC_R) < 1.5 * dx, (
        f"most-negative cell at r={fine['min_cell_radius']:.3f} "
        f"should sit in the wall r~R={ALC_R} (dx={dx:.3f})"
    )
    # Far field / centre carry no appreciable (positive) energy: the tiny
    # positive max is finite-difference noise, dwarfed by the negative wall.
    assert fine["energy_density"]["max"] < 1e-6 * abs(fine["energy_density"]["min"])

    # --- STRONG validation: analytic closed-form match + convergence ---
    l2_coarse = coarse["analytic"]["l2_relerr"]
    l2_fine = fine["analytic"]["l2_relerr"]
    assert l2_fine <= ALC_L2_TOL, (
        f"Alcubierre WF vs analytic Eulerian density: {l2_fine:.2%} > "
        f"{ALC_L2_TOL:.0%}"
    )
    assert l2_fine < l2_coarse, (
        f"L2 error should shrink with resolution: coarse {l2_coarse:.2%} "
        f"-> fine {l2_fine:.2%}"
    )
    # Peak (most-negative) value matches the closed form.
    an = fine["analytic"]["analytic_min"]
    wf = fine["energy_density"]["min"]
    assert abs(wf - an) / abs(an) <= ALC_L2_TOL, (
        f"WF T00 min {wf:.4e} vs analytic {an:.4e}"
    )


@pytest.mark.slow
def test_lentz_energy_conditions():
    """R3: Warp Factory finds the Lentz soliton VIOLATES the energy conditions
    when the full stress-energy is solved -- reproducing Helmerich et al. 2024,
    contra Lentz's contested positive-energy claim."""
    if not _octave_available():
        pytest.skip(f"docker or {OCTAVE_IMAGE} not available")

    coarse = _lentz(LENTZ_NS_COARSE)
    fine = _lentz(LENTZ_NS_FINE)

    # --- NEC & WEC clearly violated at both resolutions (not noise) ---
    for res in (coarse, fine):
        ec = res["energy_conditions"]
        assert ec["nec_min"] < LENTZ_EC_FLOOR, f"NEC should be violated: {ec}"
        assert ec["wec_min"] < LENTZ_EC_FLOOR, f"WEC should be violated: {ec}"
        assert res["energy_density"]["min"] < 0, "negative energy must be present"
        assert res["nec"] is False and res["wec"] is False

    # --- Violation persists / does not vanish under refinement ---
    # (piecewise-constant shift -> derivative spikes; magnitude non-convergent
    #  by construction, but the violation is robust in sign and order).
    assert abs(fine["energy_conditions"]["nec_min"]) >= 0.5 * abs(
        coarse["energy_conditions"]["nec_min"]
    ), "NEC violation should not shrink toward zero with resolution"
