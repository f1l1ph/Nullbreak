#!/usr/bin/env python3
"""T1-07: sphere-plate SCUFF-EM protocol bring-up (Blueprint 20 family 3).

The classic experimental geometry (Lamoreaux/Mohideen/Decca) and the first
honest cross-FAMILY holdout axis for the surrogate. Compact geometry — no
lattice, no BZ integration: E(Xi) integrated by GL-8 like the sweeps.

Anchor (PEC): PFA energy E_sp(d) = 2piR * integral_d^inf (E/A)_pp(z) dz
            = -pi^3 hbar c R / (720 d^2)   [E/A = -pi^2 hbar c/(720 z^3)]
Beyond-PFA: exact PEC results (Emig et al. 2008 class) put the deviation
at O(d/R); at d/R = 0.05 expect E below PFA by roughly 5-10%. Gate the
PEC control at |dev| < 15% vs raw PFA — tighter claims need the exact
curve, which we do NOT trust from memory (document in T1-07).

Staged bring-up on the 2-core / 3.7 GB box (panel budget BEFORE physics):
  --budget        gmsh only (fast container): panel counts + RAM estimate
  --timing-probe  one Xi point at the PEC config: wall-clock per solve
  --pec-anchor    full GL-8 PEC control vs PFA (the T1-07 gate)
  --row MAT       one dielectric row (only after PEC anchor passes;
                  UNITS TRAP: MATERIAL Eps(w) takes rad/s, --Xi takes
                  scuff units 3e14 rad/s — gate vs the PFA band first)

Scale mapping: simulate at d_sim = 1 um (mesh-resolvable), R = RATIO*d.
PEC sphere-plate energy scales as 1/d^2 (one power softer than plates'
1/d^3 per area); dielectric rows re-run at target gap via the eta-style
ratio to PFA, exactly as the corrugated protocol does vs flat.

Mesh: sphere with gmsh size field — lc_fine at the south pole growing to
lc_coarse at the top; plate = square patch, graded fine under the sphere,
half-width >= 3*sqrt(2Rd) (interaction zone). Open plate is PEC-only;
dielectric rows need a closed slab (thickness ~ d) — handled in geo().
"""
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
sys.path.insert(0, str(REPO / "scripts"))
from foundry.casimir import C, HBAR                       # noqa: E402
from run_t1_sweep import MATERIAL_BLOCKS, MATERIAL_NAMES  # noqa: E402

SCUFF_IMAGE = "nullbreak/scuffem:latest"
OUT = REPO / "data" / "t1_surrogate" / "sphereplate.jsonl"

D_SIM_UM = 1.0          # simulated gap (um)
RATIO = 20.0            # R/d; d/R = 0.05 -> PFA correction O(5-10%)
N_XI = 8
PEC_GATE = 0.15

# mesh knobs (um at d_sim scale) — tuned via --budget before any solve
LC_FINE = 0.35          # south-pole / plate-center element size
LC_COARSE = 8.0         # sphere top
PLATE_HALF = 3.0        # in units of sqrt(2 R d)


def pfa_energy_pec_si(d_m, r_m):
    return -np.pi ** 3 * HBAR * C * r_m / (720.0 * d_m ** 2)


def geo_sphere(r_um, gap_um):
    cz = gap_um + r_um  # centre height above plate plane z=0
    return f"""SetFactory("OpenCASCADE");
Mesh.MshFileVersion = 2.2;
Mesh.MeshSizeExtendFromBoundary = 0;
Mesh.MeshSizeFromPoints = 0;
R={r_um!r}; CZ={cz!r};
Sphere(1) = {{0, 0, CZ, R}};
Field[1] = MathEval;
Field[1].F = "{LC_FINE!r} + ({LC_COARSE!r}-{LC_FINE!r})*((z-({cz!r}-{r_um!r}))/(2*{r_um!r}))";
Background Field = 1;
"""


def geo_plate(half_um):
    return f"""Mesh.MshFileVersion = 2.2;
Mesh.MeshSizeExtendFromBoundary = 0;
Mesh.MeshSizeFromPoints = 0;
H={half_um!r};
Point(1)={{-H,-H,0,1}}; Point(2)={{H,-H,0,1}};
Point(3)={{H,H,0,1}};   Point(4)={{-H,H,0,1}};
Line(1)={{1,2}}; Line(2)={{2,3}}; Line(3)={{3,4}}; Line(4)={{4,1}};
Line Loop(1)={{1,2,3,4}}; Plane Surface(1)={{1}};
Field[1] = MathEval;
Field[1].F = "{LC_FINE!r} + ({LC_COARSE!r}-{LC_FINE!r})*Sqrt(x*x+y*y)/{half_um!r}";
Background Field = 1;
"""


def scuffgeo_pec():
    return ("OBJECT Sphere\n\tMESHFILE sphere.msh\nENDOBJECT\n"
            "OBJECT Plate\n\tMESHFILE plate.msh\nENDOBJECT\n")


def container(wd, inner, timeout=14400):
    return subprocess.run(
        ["docker", "run", "--rm", "-v", f"{wd}:/work", "-w", "/work",
         SCUFF_IMAGE, "bash", "-lc", inner],
        check=True, timeout=timeout, capture_output=True, text=True)


def write_meshes(wd):
    r = float(RATIO * D_SIM_UM)
    half = float(PLATE_HALF * np.sqrt(2 * r * D_SIM_UM))  # plain float: !r must not leak np.float64() into .geo
    (wd / "sphere.geo").write_text(geo_sphere(r, D_SIM_UM))
    (wd / "plate.geo").write_text(geo_plate(half))
    container(wd, "set -e; "
              "gmsh -2 sphere.geo -format msh2 -o sphere.msh >gmsh.log 2>&1; "
              "gmsh -2 plate.geo -format msh2 -o plate.msh >>gmsh.log 2>&1",
              timeout=600)
    counts = {}
    for name in ("sphere", "plate"):
        txt = (wd / f"{name}.msh").read_text()
        elems = txt.split("$Elements")[1].splitlines()
        counts[name] = sum(1 for ln in elems if len(ln.split()) >= 8
                           and ln.split()[1] == "2")  # type-2 = triangles
    return counts, half


def budget() -> int:
    with tempfile.TemporaryDirectory() as td:
        counts, half = write_meshes(Path(td))
    n = sum(counts.values())
    # PEC: ~1.5 RWG unknowns per panel; dense complex LU bytes = (1.5N)^2*16
    unk = int(1.5 * n)
    ram_gb = (unk ** 2) * 16 / 1e9
    print(json.dumps({"panels": counts, "total_panels": n,
                      "est_unknowns_pec": unk, "est_lu_ram_gb": round(ram_gb, 2),
                      "plate_half_um": round(half, 2),
                      "sqrt_2Rd_um": round(float(np.sqrt(2 * RATIO)), 2),
                      "verdict": "OK" if ram_gb < 2.0 else
                                 "TOO BIG — raise LC_FINE/shrink PLATE_HALF"},
                     indent=1))
    return 0 if ram_gb < 2.0 else 1


def run_pec(xi_list):
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        counts, _ = write_meshes(wd)
        (wd / "sp.scuffgeo").write_text(scuffgeo_pec())
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi_list) + "\n")
        t0 = time.monotonic()
        # timing probe 2026-07-13: 1673 s per Xi at 4742 panels -> full
        # GL-8 anchor ~13.4 ks; the 14.4 ks default left only 6% margin
        # and a timeout loses all solves (no per-Xi resume)
        container(wd, "set -e; scuff-cas3D --geometry sp.scuffgeo --Energy "
                      "--XiFile xi.dat --FileBase run >log 2>&1",
                  timeout=21600)
        wall = time.monotonic() - t0
        vals = {}
        # same .byXi convention as sweep-002: [transform-tag, Xi, E(Xi), ...]
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                vals[float(p[1])] = float(p[2])
    return vals, wall, counts


def main() -> int:
    if "--budget" in sys.argv:
        return budget()

    xi_max = 6.0 / D_SIM_UM
    if "--timing-probe" in sys.argv:
        vals, wall, counts = run_pec([0.5 * xi_max])
        print(json.dumps({"panels": counts, "wall_s_one_xi": round(wall, 1),
                          "est_full_anchor_min": round(wall * N_XI / 60, 1),
                          "integrand_sample": vals}, indent=1))
        return 0

    if "--pec-anchor" in sys.argv:
        nodes, w = np.polynomial.legendre.leggauss(N_XI)
        xi = 0.5 * xi_max * (nodes + 1.0)
        w = 0.5 * xi_max * w
        vals, wall, counts = run_pec(list(xi))
        got = [vals[min(vals, key=lambda g: abs(g - x))] for x in xi]
        # scuff compact-geometry energies are in hbar*c/1um units at this scale
        e_scuff_units = float(np.dot(w, got))
        e_si = e_scuff_units * HBAR * C / 1e-6
        d_m, r_m = D_SIM_UM * 1e-6, RATIO * D_SIM_UM * 1e-6
        e_pfa = pfa_energy_pec_si(d_m, r_m)
        dev = (e_si - e_pfa) / abs(e_pfa)
        row = {"run_id": f"PEC-sphereplate-R{RATIO}d",
               "d_sim_um": D_SIM_UM, "ratio_R_over_d": RATIO,
               "panels": counts, "E_scuff_J": e_si, "E_pfa_J": e_pfa,
               "rel_dev_vs_pfa": dev, "wall_s": round(wall, 1),
               "gate": PEC_GATE, "pass": bool(abs(dev) < PEC_GATE),
               "expected_sign": "scuff BELOW pfa magnitude by O(d/R)",
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        print(json.dumps(row, indent=1))
        return 0 if row["pass"] else 1

    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
