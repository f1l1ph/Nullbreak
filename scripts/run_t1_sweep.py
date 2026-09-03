#!/usr/bin/env python3
"""T1 surrogate seed sweep: SCUFF-EM Casimir energy, parallel plates (Task D).

Sweeps gap x material for two parallel plates and logs one JSONL record per
run to data/t1_surrogate/sweep-001.jsonl. This seeds the JAX surrogate.

Protocol (scale-mapped from the R1-validated setup, 2.7% vs analytic)
---------------------------------------------------------------------
Geometry scales with the gap: 2D-periodic unit cell with period L = 2*gap,
N=4 transfinite mesh (32 panels), plate separation = gap; Brillouin-zone
Clenshaw-Curtis order 9; 10-node Gauss-Legendre frequency quadrature on
xi in [0, 6/gap_um] (the R1 range, scale-mapped). For PEC this reproduces the
R1-validated configuration EXACTLY at every gap (Casimir scale invariance),
which is what the two PEC control rows verify against -pi^2 hbar c/(720 d^3)
per unit area. For dispersive materials the same numerics apply but eps(i xi)
breaks scale invariance — that gap dependence is the data.

Materials (SCUFF MATERIAL blocks; w in Eps(w) is in rad/s — libmatprop
docs: material functions use SI rad/s, UNLIKE the --Xi/--XiFile arguments
which use scuff units of 3e14 rad/s. Mixing these up makes metals
transparent and was caught by the in-flight sanity gate on 2026-07-10.)
-----------------------------------------------------------------------
- Au   : Drude, hbar*wp = 9.02 eV (1.37e16 rad/s), hbar*gamma = 0.035 eV
         (5.32e13 rad/s). Standard Casimir-literature gold model.
- Si   : SCUFF's own SiliconSlabs model (epsf 1.035, eps0 11.87,
         wp 6.6e15 rad/s).
- SiO2 : two-oscillator model (IR 1.88e14, UV 2.033e16 rad/s); eps(0) = 3.80.
- Ir   : Drude + 4 oscillators, KK from primary optical data (Schmitt 2022 +
         Hass 1967 + Windt 1988 + Henke 1993); audit-grade per the 2026-08-06
         Ir promotion audit. Block is the verbatim output of
         `t1_ir_eps_ixi.py --fit` (scuff_material_block), pinned by
         foundry/tests/test_ir_dielectric.py. Registered 2026-08-19 per
         Filip's palette ruling.

Half-space slabs (infinite thickness) via the SiliconSlabs REGIONS pattern.

Known systematics: the protocol carries the R1-class ~3% discretization bias
(BZ order 9, N=4 mesh, GL-10); it is CONSISTENT across the sweep, which is
what a surrogate needs. Records carry a config hash + git SHA for provenance.
"""

import hashlib
import json
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "foundry" / "src"))
from foundry.casimir import C, HBAR  # noqa: E402

SCUFF_IMAGE = "nullbreak/scuffem:latest"
OUT = REPO / "data" / "t1_surrogate" / "sweep-001.jsonl"

GAPS_NM = [10, 20, 50, 100, 200, 500]
MATERIALS = ["Au", "Si", "SiO2"]

MESH_N = 4
BZI_ORDER = 9
N_XI = 10
XI_MAX_AT_1UM = 6.0   # R1-validated xi range at gap 1 um; scale-mapped as 6/d
UM = 1e-6

MATERIAL_BLOCKS = {
    "Au": """MATERIAL GOLD
    wp = 1.37e16;      # 9.02 eV Drude plasma frequency, rad/s (scuff material
    gamma = 5.32e13;   # functions take w in rad/s, NOT scuff units — docs
    Eps(w) = 1 - wp^2/(w*(w+i*gamma));
ENDMATERIAL""",
    "Si": """MATERIAL SILICON
    # 4-oscillator Ninham-Parsegian fit to the KK transform of primary optical
    # data (Franta 2017 + Henke 1993); eps -> 1 as w -> inf, unlike the
    # superseded SCUFF SiliconSlabs example model (which saturated at 1.035).
    # See scripts/t1_si_eps_ixi.py, docs/t1-si-dielectric-reference.md.
    c1 = 7.24669;      w1 = 5.58631e15;   # rad/s (raw SI)
    c2 = 3.25951;      w2 = 9.11400e15;
    c3 = 0.159546;     w3 = 2.73281e16;
    c4 = 0.0179006;    w4 = 2.35820e17;
    Eps(w) = 1 + c1/(1-(w/w1)^2) + c2/(1-(w/w2)^2) + c3/(1-(w/w3)^2) + c4/(1-(w/w4)^2);
ENDMATERIAL""",
    "Ir": """MATERIAL IRIDIUM
    # Drude + 4 oscillators; KK(Schmitt 2022 + Hass 1967 +
    # Windt 1988 + Henke 1993). t1_ir_eps_ixi.py --fit.
    wp = 1.36301e+16;  gamma = 3.39944e+14;
    c1 = 55.6627;  w1 = 1.03892e+15;
    c2 = 17.067;  w2 = 4.14677e+15;
    c3 = 2.05994;  w3 = 2.12911e+16;
    c4 = 0.218806;  w4 = 1.10776e+17;
    Eps(w) = 1 - wp^2/(w*(w+i*gamma)) + c1/(1-(w/w1)^2) + c2/(1-(w/w2)^2) + c3/(1-(w/w3)^2) + c4/(1-(w/w4)^2);
ENDMATERIAL""",
    "SiO2": """MATERIAL SILICA
    cIR = 1.703;       # two-oscillator SiO2: eps(0)=3.80
    wIR = 1.88e14;     # rad/s
    cUV = 1.098;
    wUV = 2.033e16;    # rad/s
    Eps(w) = 1 + cIR/(1-(w/wIR)^2) + cUV/(1-(w/wUV)^2);
ENDMATERIAL""",
}
MATERIAL_NAMES = {"Au": "Gold", "Si": "Silicon", "SiO2": "Silica",
                  "Ir": "Iridium"}


def plate_geo(period_um: float) -> str:
    return f"""Mesh.MshFileVersion = 2.2;
L = {period_um!r};
N = {MESH_N};
Point(1) = {{0, 0, 0, 1.0}};
Point(2) = {{L, 0, 0, 1.0}};
Line(1)  = {{1, 2}};
Transfinite Line{{1}} = N + 1;
Extrude {{0, L, 0}} {{ Line{{1}}; Layers{{N}}; }}
"""


def scuffgeo(material: str, period_um: float, gap_um: float) -> str:
    lattice = f"""LATTICE
\tVECTOR {period_um!r} 0.0
\tVECTOR 0.0 {period_um!r}
ENDLATTICE
"""
    if material == "PEC":
        return lattice + f"""OBJECT LowerPlate
\tMESHFILE plate.msh
ENDOBJECT
OBJECT UpperPlate
\tMESHFILE plate.msh
\tDISPLACED 0 0 {gap_um!r}
ENDOBJECT
"""
    name = MATERIAL_NAMES[material]
    return lattice + MATERIAL_BLOCKS[material] + f"""
REGION UpperSlab MATERIAL {name}
REGION Gap       MATERIAL Vacuum
REGION LowerSlab MATERIAL {name}
SURFACE LowerSurface
\tMESHFILE plate.msh
\tREGIONS LowerSlab Gap
ENDOBJECT
SURFACE UpperSurface
\tMESHFILE plate.msh
\tREGIONS UpperSlab Gap
\tDISPLACED 0 0 {gap_um!r}
ENDOBJECT
"""


def run_one(material: str, gap_nm: float) -> dict:
    gap_um = gap_nm / 1000.0
    period_um = 2.0 * gap_um
    xi_max = XI_MAX_AT_1UM / gap_um
    nodes, weights = np.polynomial.legendre.leggauss(N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    weights = 0.5 * xi_max * weights

    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        (wd / "plate.geo").write_text(plate_geo(period_um))
        (wd / "plates.scuffgeo").write_text(scuffgeo(material, period_um, gap_um))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        inner = (
            "set -e; "
            "gmsh -2 plate.geo -format msh2 -o plate.msh >/dev/null 2>&1; "
            "scuff-cas3D --geometry plates.scuffgeo --Energy --XiFile xi.dat "
            f"--BZIMethod CC --BZIOrder {BZI_ORDER} --FileBase run >scuff.stdout 2>&1"
        )
        subprocess.run(
            ["docker", "run", "--rm", "-v", f"{wd}:/work", "-w", "/work",
             SCUFF_IMAGE, "bash", "-lc", inner],
            check=True, timeout=3600,
        )
        integrand = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                integrand[float(p[1])] = float(p[2])
    if len(integrand) != N_XI:
        raise RuntimeError(f"expected {N_XI} xi points, got {len(integrand)}")
    energy_cell = 0.0
    for x, w in zip(xi, weights):
        key = min(integrand, key=lambda g: abs(g - x))
        if abs(key - x) / x > 1e-4:
            raise RuntimeError(f"no integrand for node {x}")
        energy_cell += w * integrand[key]

    # per-cell (hbar*c/um) -> per-area SI (J/m^2): / L^2 [um^2] * hbar c / um^3
    e_per_area = energy_cell / period_um**2 * (HBAR * C / UM**3)
    return {
        "energy_cell_scuff": energy_cell,
        "energy_per_area_J_m2": e_per_area,
        "wall_s": round(time.monotonic() - t0, 1),
        "protocol": {
            "period_um": period_um, "mesh_N": MESH_N, "bzi_order": BZI_ORDER,
            "n_xi": N_XI, "xi_max": xi_max, "image": SCUFF_IMAGE,
        },
    }


def analytic_pec_per_area(gap_m: float) -> float:
    return -np.pi**2 * HBAR * C / (720.0 * gap_m**3)


def main() -> int:
    git_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO,
                             capture_output=True, text=True).stdout.strip()
    OUT.parent.mkdir(parents=True, exist_ok=True)

    done = set()
    if OUT.exists():  # resumable: skip already-logged (material, gap) pairs
        for ln in OUT.read_text().splitlines():
            r = json.loads(ln)
            done.add((r["material"], r["gap_nm"]))

    # PEC controls first (validate the protocol at the scale extremes),
    # then the 18 production runs.
    plan = [("PEC", 10), ("PEC", 500)] + [
        (m, g) for g in GAPS_NM for m in MATERIALS
    ]
    for material, gap_nm in plan:
        if (material, gap_nm) in done:
            print(f"skip {material}@{gap_nm}nm (already logged)", flush=True)
            continue
        result = run_one(material, gap_nm)
        config = {"material": material, "gap_nm": gap_nm,
                  "protocol": result["protocol"]}
        record = {
            "run_id": f"{material}-{gap_nm}nm",
            "config_hash": hashlib.sha256(
                json.dumps(config, sort_keys=True).encode()).hexdigest()[:16],
            "git_sha": git_sha,
            "gap_nm": gap_nm,
            "material": material,
            "energy_per_area_J_m2": result["energy_per_area_J_m2"],
            "energy_cell_scuff": result["energy_cell_scuff"],
            "wall_s": result["wall_s"],
            "control": material == "PEC",
            "protocol": result["protocol"],
            "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        if material == "PEC":
            an = analytic_pec_per_area(gap_nm * 1e-9)
            record["analytic_per_area_J_m2"] = an
            record["rel_err_vs_analytic"] = abs(
                record["energy_per_area_J_m2"] - an) / abs(an)
        with OUT.open("a") as fh:
            fh.write(json.dumps(record) + "\n")
        extra = (f" relerr={record['rel_err_vs_analytic']:.2%}"
                 if material == "PEC" else "")
        print(f"{material}@{gap_nm}nm: E/A={record['energy_per_area_J_m2']:.4e} "
              f"J/m^2 ({record['wall_s']}s){extra}", flush=True)
    print("SWEEP COMPLETE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
