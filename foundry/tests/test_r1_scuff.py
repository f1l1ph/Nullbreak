"""R1 numerical test: SCUFF-EM PEC parallel plates vs analytic Casimir.

Runs ``scuff-cas3D`` on two perfectly-conducting parallel plates (a 2D
Bloch-periodic unit cell) inside the ``nullbreak/scuffem`` Docker image and
checks the numerically computed Casimir energy *density* against the analytic
perfect-conductor result

    u = -pi^2 hbar c / (720 d^4)

from :mod:`foundry.casimir`, to within 5%.

Physics / numerics notes
------------------------
* **SCUFF-EM units.** Length = 1 micron, energy = hbar*c / micron. For a 2D
  Bloch-periodic geometry ``scuff-cas3D`` reports the Casimir energy *per unit
  cell* (i.e. energy-per-area times the unit-cell area), in units of
  hbar*c/micron. We divide by the cell area (``PERIOD_UM**2``) to recover the
  energy per unit area. This normalization was pinned empirically: the exact PEC
  result reproduces -pi^2/720 per unit area only after dividing by the cell area.
* **PEC, not dielectric.** The analytic formula is the *perfect-conductor*
  limit, so each plate is a PEC surface (an ``OBJECT`` carrying only a
  ``MESHFILE`` -> perfect electric conductor). SCUFF-EM's bundled
  ``SiliconSlabs`` example uses finite-dielectric silicon, which gives a
  smaller magnitude and would not match the PEC formula.
* **Scale invariance.** The PEC plate result is exactly scale invariant
  (u * d^4 = const). A literal 10 nm gap between micron-scale meshed plates is
  neither resolvable on modest hardware nor necessary: only the dimensionless
  gap/panel ratio affects the numerics. We therefore run at a well-resolved
  separation ``D_SIM_UM`` and rescale the resulting energy density to 10 nm
  with the exact 1/d^4 law before comparing to :mod:`foundry.casimir`.

Method
------
The Casimir energy is ``E = int_0^inf F(xi) dxi`` over imaginary frequency. We
evaluate the integrand ``F(xi)`` (each a full Brillouin-zone integral) at a
fixed set of Gauss-Legendre nodes and perform the outer 1D quadrature here, so
the run has a bounded, deterministic cost instead of scuff-cas3D's slow adaptive
frequency integrator. The chosen settings (order-9 BZ cubature, N=4 mesh, GL-10
frequency quadrature) were pinned by a convergence study: BZ order 11 vs 21
agree to <0.1%, the N=4 vs N=8 mesh to ~1%, and this configuration reproduces
the analytic PEC density to ~2.7%.

This is a slow test (~7 minutes on 2 cores: 10 Brillouin-zone integrations in
Docker). It is marked ``slow`` and skips cleanly when Docker or the
``nullbreak/scuffem`` image is unavailable.
"""

import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import pytest

from foundry.casimir import HBAR, C, parallel_plates_energy_density

# --- SCUFF-EM run configuration ------------------------------------------------
SCUFF_IMAGE = "nullbreak/scuffem:latest"
PERIOD_UM = 2.0        # lattice period (unit-cell side), microns
D_SIM_UM = 1.0         # plate separation used in the simulation, microns
MESH_N = 4             # transfinite divisions per side -> 2*N^2 triangular panels
BZI_ORDER = 9          # Clenshaw-Curtis Brillouin-zone cubature order

# The Casimir energy is E = int_0^inf F(xi) dxi over imaginary frequency. Rather
# than let scuff-cas3D run its (slow, adaptive) built-in frequency integrator, we
# evaluate F(xi) at a fixed set of Gauss-Legendre nodes on [0, XI_MAX] and do the
# 1D quadrature ourselves. The integrand is smooth and decays by xi ~ 5, so a
# 10-point rule is accurate to <1% and the run cost is bounded (exactly N_XI
# Brillouin-zone solves). xi is in scuff units of c/micron.
N_XI = 10
XI_MAX = 6.0

# --- comparison target ---------------------------------------------------------
TARGET_D = 10e-9       # 10 nm: the separation we report/compare the density at
TOLERANCE = 0.05       # 5%

UM = 1e-6              # meters per micron
# SCUFF energy unit is hbar*c/micron; a dimensionless energy-per-area (see the
# per-cell note in the module docstring) is therefore (hbar*c/micron)/micron^2.
ENERGY_PER_AREA_UNIT = HBAR * C / UM**3  # J/m^2 per dimensionless SCUFF value

# gmsh source for one flat square PEC plate (a single periodic unit cell).
PLATE_GEO = f"""// Flat square PEC plate: one 2D-periodic unit cell (side L microns).
// Structured transfinite mesh -> 2*N^2 triangular panels.
Mesh.MshFileVersion = 2.2;
L = {PERIOD_UM};
N = {MESH_N};
Point(1) = {{0, 0, 0, 1.0}};
Point(2) = {{L, 0, 0, 1.0}};
Line(1)  = {{1, 2}};
Transfinite Line{{1}} = N + 1;
Extrude {{0, L, 0}} {{ Line{{1}}; Layers{{N}}; }}
"""

# SCUFF-EM geometry: two PEC plates, lower at z=0, upper displaced by the gap.
# An OBJECT with only a MESHFILE (no MATERIAL / REGIONS) is a perfect conductor.
PLATES_SCUFFGEO = f"""# Two PEC parallel plates, {PERIOD_UM}x{PERIOD_UM} um periodic unit cell.
LATTICE
\tVECTOR {PERIOD_UM} 0.0
\tVECTOR 0.0 {PERIOD_UM}
ENDLATTICE
OBJECT LowerPlate
\tMESHFILE plate.msh
ENDOBJECT
OBJECT UpperPlate
\tMESHFILE plate.msh
\tDISPLACED 0 0 {D_SIM_UM}
ENDOBJECT
"""


def _docker_available() -> bool:
    """True if the docker CLI and the SCUFF-EM image are both present."""
    if shutil.which("docker") is None:
        return False
    try:
        r = subprocess.run(
            ["docker", "image", "inspect", SCUFF_IMAGE],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return r.returncode == 0


def _run_scuff_energy(workdir: Path) -> float:
    """Mesh the plates, evaluate F(xi) at the GL nodes, return the energy/cell.

    Returns the dimensionless SCUFF Casimir energy per unit cell (hbar*c/micron),
    obtained as the Gauss-Legendre quadrature sum ``sum_i w_i F(xi_i)``.
    """
    nodes, weights = np.polynomial.legendre.leggauss(N_XI)
    xi = 0.5 * XI_MAX * (nodes + 1.0)          # map [-1,1] -> [0, XI_MAX]
    weights = 0.5 * XI_MAX * weights

    (workdir / "plate.geo").write_text(PLATE_GEO)
    (workdir / "plates.scuffgeo").write_text(PLATES_SCUFFGEO)
    (workdir / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")

    inner = (
        "set -e; "
        "gmsh -2 plate.geo -format msh2 -o plate.msh >/dev/null 2>&1; "
        "scuff-cas3D --geometry plates.scuffgeo --Energy --XiFile xi.dat "
        f"--BZIMethod CC --BZIOrder {BZI_ORDER} --FileBase pec >scuff.stdout 2>&1"
    )
    subprocess.run(
        [
            "docker", "run", "--rm",
            "-v", f"{workdir}:/work", "-w", "/work",
            SCUFF_IMAGE, "bash", "-lc", inner,
        ],
        check=True,
        timeout=1800,
    )

    # .byXi columns: transform_tag  xi  energy_integrand  bz_error
    byxi = workdir / "pec.byXi"
    assert byxi.exists(), "scuff-cas3D produced no .byXi file (see scuff.stdout)"
    integrand = {}
    for ln in byxi.read_text().splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        parts = ln.split()
        integrand[float(parts[1])] = float(parts[2])
    assert len(integrand) == N_XI, (
        f"expected {N_XI} xi points, got {len(integrand)}: {integrand}"
    )

    # Match each GL node to its computed F(xi) and sum with the GL weights.
    energy_cell = 0.0
    for x, w in zip(xi, weights):
        key = min(integrand, key=lambda g: abs(g - x))
        assert abs(key - x) / x < 1e-4, f"no scuff F(xi) for node {x}"
        energy_cell += w * integrand[key]
    return energy_cell


@pytest.mark.slow
def test_scuff_vs_analytic_parallel_plates():
    """R1: SCUFF-EM PEC parallel-plate Casimir energy density matches analytic <=5%."""
    if not _docker_available():
        pytest.skip(f"docker or {SCUFF_IMAGE} not available")

    with tempfile.TemporaryDirectory() as td:
        energy_cell_scuff = _run_scuff_energy(Path(td))

    # scuff reports energy per unit CELL (hbar*c/um); divide by cell area to get
    # the dimensionless energy-per-area (hbar*c/um^3), then convert to SI.
    energy_per_area = energy_cell_scuff / PERIOD_UM**2           # hbar*c/um^3
    energy_per_area_si = energy_per_area * ENERGY_PER_AREA_UNIT  # J/m^2
    u_sim = energy_per_area_si / (D_SIM_UM * UM)                 # J/m^3 at D_SIM
    # Exact 1/d^4 scale invariance -> energy density at the 10 nm target.
    u_scuff_10nm = u_sim * (D_SIM_UM * UM / TARGET_D) ** 4

    u_analytic = parallel_plates_energy_density(TARGET_D)
    rel_err = abs(u_scuff_10nm - u_analytic) / abs(u_analytic)

    assert u_scuff_10nm < 0, "Casimir energy density must be negative"
    assert rel_err <= TOLERANCE, (
        f"SCUFF-EM vs analytic mismatch: {rel_err:.2%} > {TOLERANCE:.0%}\n"
        f"  SCUFF energy/cell (SCUFF units) = {energy_cell_scuff:.6e}\n"
        f"  u_scuff(10nm) = {u_scuff_10nm:.4e} J/m^3\n"
        f"  u_analytic(10nm) = {u_analytic:.4e} J/m^3"
    )
