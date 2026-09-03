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
  --pfa-selftest  no container: Lifshitz quadrature vs PEC closed forms
  --row-budget MAT  gmsh only: dielectric panel counts + RAM (2 currents
                  per edge -> unknowns = 3/panel, LU RAM 4x PEC at equal
                  mesh; row knobs LC_*_ROW / PLATE_HALF_ROW keep it small)
  --row MAT       one dielectric row, MAT in {Au, Si, SiO2} (only after
                  PEC anchor passes; UNITS TRAP: MATERIAL Eps(w) takes
                  rad/s, --Xi takes scuff units 3e14 rad/s — the sweep's
                  MATERIAL_BLOCKS already encode this). Gate: dev vs the
                  material Lifshitz-PFA must sit in ROW_BAND — same sign
                  as the PEC control (scuff below PFA magnitude), width
                  widened for the coarser row mesh + PFA + model error.
                  PEC anchor 2026-07-14 measured dev = +12.4%.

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

# dielectric-row knobs: 2 surface currents/edge -> unknowns = 3/panel
# (vs 1.5 PEC), LU RAM 4x at equal mesh. Coarsen to fit the 3.7 GB box;
# the ROW_BAND gate is widened accordingly. Slab must be CLOSED (finite
# thickness); ~d is plenty for Au (delta = c/wp ~ 22 nm << 1 um).
LC_FINE_ROW = 0.55
LC_COARSE_ROW = 10.0
PLATE_HALF_ROW = 2.5    # in units of sqrt(2 R d)
SLAB_T_UM = 1.0
ROW_BAND = (0.0, 0.25)  # dev vs material PFA: PEC control sat at +0.124
ROW_RAM_GATE_GB = 2.0

# eps(i*xi), xi in rad/s — MATERIAL_BLOCKS with w -> i*xi (all real > 1)
EPS_IXI = {
    "Au":   lambda x: 1.0 + 1.37e16 ** 2 / (x * (x + 5.32e13)),
    "Si":   lambda x: 1.035 + (11.87 - 1.035) / (1.0 + (x / 6.6e15) ** 2),
    "SiO2": lambda x: 1.0 + 1.703 / (1.0 + (x / 1.88e14) ** 2)
                          + 1.098 / (1.0 + (x / 2.033e16) ** 2),
    "Ir":   lambda x: 1.0 + 1.36301e16 ** 2 / (x * (x + 3.39944e14))
                          + 55.6627 / (1.0 + (x / 1.03892e15) ** 2)
                          + 17.067 / (1.0 + (x / 4.14677e15) ** 2)
                          + 2.05994 / (1.0 + (x / 2.12911e16) ** 2)
                          + 0.218806 / (1.0 + (x / 1.10776e17) ** 2),
}


def pfa_energy_pec_si(d_m, r_m):
    return -np.pi ** 3 * HBAR * C * r_m / (720.0 * d_m ** 2)


def lifshitz_pp_energy_si(d_m, eps_ixi, n_xi=64, n_k=64):
    """T=0 Lifshitz energy/area (J/m^2), identical half-spaces, vacuum gap.

    E/A = hbar/(4 pi^2) int_0^inf dxi int_{xi/c}^inf kappa dkappa
          sum_p ln(1 - r_p^2 e^{-2 kappa d}).
    eps_ixi=None -> PEC limit (r_p^2 = 1), used by --pfa-selftest.
    """
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xi = (C / (2 * d_m)) * u / (1 - u)
    dxi = (C / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    total = 0.0
    for x, dx in zip(xi, dxi):
        kap = x / C + kap_extra
        ex = np.exp(-2 * kap * d_m)
        if eps_ixi is None:
            integ = 2.0 * np.log1p(-ex)
        else:
            e = eps_ixi(x)
            km = np.sqrt(kap ** 2 + (e - 1.0) * (x / C) ** 2)
            r_tm = (e * kap - km) / (e * kap + km)
            r_te = (kap - km) / (kap + km)
            integ = np.log1p(-r_tm ** 2 * ex) + np.log1p(-r_te ** 2 * ex)
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def pfa_energy_mat_si(d_m, r_m, eps_ixi):
    """PFA sphere-plate energy: 2 pi R int_d^inf (E/A)_pp(z) dz, z = d/t."""
    t, wt = np.polynomial.legendre.leggauss(32)
    t, wt = 0.5 * (t + 1.0), 0.5 * wt
    vals = np.array([lifshitz_pp_energy_si(d_m / s, eps_ixi) for s in t])
    return 2 * np.pi * r_m * d_m * float(np.dot(wt, vals / t ** 2))


def geo_sphere(r_um, gap_um, lc_fine=LC_FINE, lc_coarse=LC_COARSE):
    cz = gap_um + r_um  # centre height above plate plane z=0
    return f"""SetFactory("OpenCASCADE");
Mesh.MshFileVersion = 2.2;
Mesh.MeshSizeExtendFromBoundary = 0;
Mesh.MeshSizeFromPoints = 0;
R={r_um!r}; CZ={cz!r};
Sphere(1) = {{0, 0, CZ, R}};
Field[1] = MathEval;
Field[1].F = "{lc_fine!r} + ({lc_coarse!r}-{lc_fine!r})*((z-({cz!r}-{r_um!r}))/(2*{r_um!r}))";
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


def geo_slab(half_um, t_um, lc_fine, lc_coarse):
    # closed box, top face at z=0 graded fine under the sphere; the -8z
    # term coarsens the bottom face and side walls (no interaction there)
    return f"""SetFactory("OpenCASCADE");
Mesh.MshFileVersion = 2.2;
Mesh.MeshSizeExtendFromBoundary = 0;
Mesh.MeshSizeFromPoints = 0;
Box(1) = {{{-half_um!r}, {-half_um!r}, {-t_um!r}, {2 * half_um!r}, {2 * half_um!r}, {t_um!r}}};
Field[1] = MathEval;
Field[1].F = "{lc_fine!r} + ({lc_coarse!r}-{lc_fine!r})*(Sqrt(x*x+y*y) - 8*z)/{half_um!r}";
Background Field = 1;
"""


def scuffgeo_pec():
    return ("OBJECT Sphere\n\tMESHFILE sphere.msh\nENDOBJECT\n"
            "OBJECT Plate\n\tMESHFILE plate.msh\nENDOBJECT\n")


def scuffgeo_mat(mat):
    name = MATERIAL_NAMES[mat]
    return (MATERIAL_BLOCKS[mat] + "\n"
            f"OBJECT Sphere\n\tMESHFILE sphere.msh\n\tMATERIAL {name}\nENDOBJECT\n"
            f"OBJECT Slab\n\tMESHFILE slab.msh\n\tMATERIAL {name}\nENDOBJECT\n")


def container(wd, inner, timeout=14400):
    return subprocess.run(
        ["docker", "run", "--rm", "-v", f"{wd}:/work", "-w", "/work",
         SCUFF_IMAGE, "bash", "-lc", inner],
        check=True, timeout=timeout, capture_output=True, text=True)


def count_triangles(wd, names):
    counts = {}
    for name in names:
        txt = (wd / f"{name}.msh").read_text()
        elems = txt.split("$Elements")[1].splitlines()
        counts[name] = sum(1 for ln in elems if len(ln.split()) >= 8
                           and ln.split()[1] == "2")  # type-2 = triangles
    return counts


def write_meshes(wd):
    r = float(RATIO * D_SIM_UM)
    half = float(PLATE_HALF * np.sqrt(2 * r * D_SIM_UM))  # plain float: !r must not leak np.float64() into .geo
    (wd / "sphere.geo").write_text(geo_sphere(r, D_SIM_UM))
    (wd / "plate.geo").write_text(geo_plate(half))
    container(wd, "set -e; "
              "gmsh -2 sphere.geo -format msh2 -o sphere.msh >gmsh.log 2>&1; "
              "gmsh -2 plate.geo -format msh2 -o plate.msh >>gmsh.log 2>&1",
              timeout=600)
    return count_triangles(wd, ("sphere", "plate")), half


def write_meshes_row(wd):
    r = float(RATIO * D_SIM_UM)
    half = float(PLATE_HALF_ROW * np.sqrt(2 * r * D_SIM_UM))
    (wd / "sphere.geo").write_text(
        geo_sphere(r, D_SIM_UM, LC_FINE_ROW, LC_COARSE_ROW))
    (wd / "slab.geo").write_text(
        geo_slab(half, float(SLAB_T_UM), LC_FINE_ROW, LC_COARSE_ROW))
    container(wd, "set -e; "
              "gmsh -2 sphere.geo -format msh2 -o sphere.msh >gmsh.log 2>&1; "
              "gmsh -2 slab.geo -format msh2 -o slab.msh >>gmsh.log 2>&1",
              timeout=600)
    return count_triangles(wd, ("sphere", "slab")), half


def row_ram_gb(counts):
    # dielectric: electric + magnetic currents -> ~3 unknowns per panel
    unk = int(3.0 * sum(counts.values()))
    return unk, (unk ** 2) * 16 / 1e9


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


def run_row(xi_list, mat):
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        counts, _ = write_meshes_row(wd)
        unk, ram = row_ram_gb(counts)
        if ram > ROW_RAM_GATE_GB:
            raise SystemExit(f"row LU RAM {ram:.2f} GB > {ROW_RAM_GATE_GB} "
                             f"GB gate at {counts} panels — coarsen "
                             "LC_FINE_ROW / shrink PLATE_HALF_ROW first")
        (wd / "sp.scuffgeo").write_text(scuffgeo_mat(mat))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi_list) + "\n")
        t0 = time.monotonic()
        # dielectric assembly is 2-4x PEC per Xi (4 kernel blocks); 10 h cap
        container(wd, "set -e; scuff-cas3D --geometry sp.scuffgeo --Energy "
                      "--XiFile xi.dat --FileBase run >log 2>&1",
                  timeout=36000)
        wall = time.monotonic() - t0
        vals = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                vals[float(p[1])] = float(p[2])
    return vals, wall, counts


def last_pec_energy():
    if not OUT.exists():
        return None
    e = None
    for ln in OUT.read_text().splitlines():
        if ln.strip():
            row = json.loads(ln)
            if str(row.get("run_id", "")).startswith("PEC-"):
                e = row["E_scuff_J"]
    return e


def main() -> int:
    if "--budget" in sys.argv:
        return budget()

    if "--pfa-selftest" in sys.argv:
        d_m, r_m = D_SIM_UM * 1e-6, RATIO * D_SIM_UM * 1e-6
        pp = lifshitz_pp_energy_si(d_m, None)
        pp_ana = -np.pi ** 2 * HBAR * C / (720 * d_m ** 3)
        sp = pfa_energy_mat_si(d_m, r_m, None)
        sp_ana = pfa_energy_pec_si(d_m, r_m)
        dev_pp = abs(pp / pp_ana - 1)
        dev_sp = abs(sp / sp_ana - 1)
        au = pfa_energy_mat_si(d_m, r_m, EPS_IXI["Au"])
        out = {"pp_quad_vs_analytic": dev_pp, "sp_quad_vs_analytic": dev_sp,
               "E_pfa_pec_J": sp_ana, "E_pfa_au_J": au,
               "au_over_pec": au / sp_ana,
               "pass": bool(dev_pp < 5e-3 and dev_sp < 5e-3
                            and 0.5 < au / sp_ana < 1.0)}
        print(json.dumps(out, indent=1))
        return 0 if out["pass"] else 1

    if "--row-budget" in sys.argv:
        with tempfile.TemporaryDirectory() as td:
            counts, half = write_meshes_row(Path(td))
        unk, ram = row_ram_gb(counts)
        print(json.dumps({"panels": counts, "total_panels": sum(counts.values()),
                          "est_unknowns_diel": unk,
                          "est_lu_ram_gb": round(ram, 2),
                          "plate_half_um": round(half, 2),
                          "verdict": "OK" if ram < ROW_RAM_GATE_GB else
                                     "TOO BIG — raise LC_FINE_ROW/shrink "
                                     "PLATE_HALF_ROW"}, indent=1))
        return 0 if ram < ROW_RAM_GATE_GB else 1

    if "--row" in sys.argv:
        mat = sys.argv[sys.argv.index("--row") + 1]
        if mat not in MATERIAL_BLOCKS:
            raise SystemExit(f"unknown material {mat!r}; "
                             f"choose from {sorted(MATERIAL_BLOCKS)}")
        xi_max = 6.0 / D_SIM_UM
        nodes, w = np.polynomial.legendre.leggauss(N_XI)
        xi = 0.5 * xi_max * (nodes + 1.0)
        w = 0.5 * xi_max * w
        vals, wall, counts = run_row(list(xi), mat)
        got = [vals[min(vals, key=lambda g: abs(g - x))] for x in xi]
        e_si = float(np.dot(w, got)) * HBAR * C / 1e-6
        d_m, r_m = D_SIM_UM * 1e-6, RATIO * D_SIM_UM * 1e-6
        e_pfa = pfa_energy_mat_si(d_m, r_m, EPS_IXI[mat])
        dev = (e_si - e_pfa) / abs(e_pfa)
        e_pec = last_pec_energy()
        eta = (e_si / e_pec) if e_pec else None
        # PFA-anchored eta gate (2026-07-14 fix). The old fixed band
        # (0.2, 1.0) was conductor-calibrated and mis-fired on SiO2:
        # eps(0)=3.80 gives Lifshitz eta_pfa=0.103, so the measured
        # eta=0.0922 was CORRECT physics outside a wrong band. Gate the
        # double ratio q = eta/eta_pfa = (1-dev_mat)/(1-dev_pec) instead —
        # measured material-independent (Au/Si/SiO2 all 0.894-0.896).
        eta_pfa = e_pfa / pfa_energy_pec_si(d_m, r_m)
        q = (eta / eta_pfa) if eta is not None else None
        row = {"run_id": f"{mat}-sphereplate-R{RATIO}d",
               "d_sim_um": D_SIM_UM, "ratio_R_over_d": RATIO,
               "panels": counts, "E_scuff_J": e_si, "E_pfa_mat_J": e_pfa,
               "rel_dev_vs_pfa": dev, "eta_vs_pec_anchor": eta,
               "eta_pfa_lifshitz": eta_pfa, "eta_over_eta_pfa": q,
               "wall_s": round(wall, 1), "band": list(ROW_BAND),
               "eta_gate": "0.75 < eta/eta_pfa < 1.0 (PFA-anchored)",
               "mesh_knobs": {"lc_fine": LC_FINE_ROW, "lc_coarse": LC_COARSE_ROW,
                              "plate_half": PLATE_HALF_ROW,
                              "slab_t_um": SLAB_T_UM},
               "pass": bool(ROW_BAND[0] < dev < ROW_BAND[1]
                            and e_si < 0
                            and (q is None or 0.75 < q < 1.0)),
               "expected_sign": "scuff BELOW mat-PFA magnitude, like PEC +12.4%",
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        print(json.dumps(row, indent=1))
        return 0 if row["pass"] else 1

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
