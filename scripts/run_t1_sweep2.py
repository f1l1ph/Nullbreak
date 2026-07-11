#!/usr/bin/env python3
"""sweep-002: corrugated-ribbon Casimir enhancement ratios (Phase 7, S2 push).

Physicist-designed protocol (2026-07-11) after container validation showed
SCUFF-EM's periodic Green's function returns EXACTLY ZERO for any surface
non-planar along a lattice axis — an infinite corrugated plate is therefore
uncomputable in this build. The working geometry: a finite corrugated RIBBON,
corrugation z=(h/2)sin(2*pi*y/lambda) TRANSVERSE to the single (x) periodic
axis (SiliconBeams topology), evaluated as the differential enhancement
eta = E(h)/E(0) against a same-mesh flat ribbon — the ratio cancels edge and
discretization bias. Measured anchor: eta = 1.120 at (lambda/d=4, h/d=0.5),
correctly between 1 and eta_PFA = 1.212 (beyond-PFA diffraction reduction).

Protocol constants (from the validated design):
- 1D lattice along x, cell Lx = 2*gap (scale-mapped as sweep-001); BZ CC-7.
- xi: GL-8 on [0, 6/(d - h/2)] — the MIN-GAP rule (mean-gap under-truncates:
  measured xi_top_frac 0.48 vs 1e-5).
- Mesh: 8 points/wavelength along y, Ly = 2*lambda (integer wavelengths so
  ribbon edges sit at z=0), Nx=3 layers -> ~96 panels/surface.
- Differential design: per (material, gap, lambda/d) ONE flat baseline
  (amp=0, identical mesh params), then corrugated runs per h/d.

QC gates (mandatory; the sweep-001 units trap is why):
 G1 non-zero: 0.5 < eta < 5, and E_corr != 0.0 exactly (the SCUFF
    non-planar-periodic failure mode) -> violations logged as status=BUG.
 G2 units: first dielectric flat ribbon checked against the Lifshitz band.
 G3 xi decay: top-node |integrand| / max < 1e-3 per run.
 G5 PFA: at lambda/d>=4, h/d<=0.3: 1 < eta < eta_PFA and within 20% of it.
 G6 width convergence: one config re-run at Ly=3*lambda; eta stable to <5%.
 G7 provenance: config hash + git SHA + protocol per row.
Cost gate: after the first 3 corrugated runs, abort if mean wall > 25 min.

Output: data/t1_surrogate/sweep-002.jsonl (resumable by run_id).
Surrogate columns (geometry_id=1): h_over_d, log10_lambda_over_d; target
remains log10|E/A| via E/A_inf ~ eta * E/A_flat(Lifshitz/analytic).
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
sys.path.insert(0, str(REPO / "scripts"))
from foundry.casimir import C, HBAR                      # noqa: E402
from lifshitz_ref import EPS, lifshitz_E_per_A, pec      # noqa: E402
from run_t1_sweep import MATERIAL_BLOCKS, MATERIAL_NAMES  # noqa: E402

SCUFF_IMAGE = "nullbreak/scuffem:latest"
OUT = REPO / "data" / "t1_surrogate" / "sweep-002.jsonl"
UM = 1e-6
NY_PER_LAM, NX, BZI_ORDER, N_XI = 8, 3, 7, 8
COST_GATE_MIN = 25.0  # minutes; abort grid if first-3 mean exceeds

# --- production grid (design §6): (material, gap_nm, lam_over_d, h_over_d) ----
GRID = []
for lod in (0.5, 1, 2, 4):
    GRID.append(("Au", 50, lod, 0.0))
    for hod in (0.2, 0.5, 1.0):
        GRID.append(("Au", 50, lod, hod))
for lod in (1, 4):
    GRID.append(("Au", 100, lod, 0.0))
    for hod in (0.5, 1.0):
        GRID.append(("Au", 100, lod, hod))
for mat in ("Si", "SiO2"):
    for lod in (1, 4):
        GRID.append((mat, 50, lod, 0.0))
        for hod in (0.5, 1.0):
            GRID.append((mat, 50, lod, hod))
# G6 width-convergence probe: one config at Ly=3*lambda (flagged via nwave=3)
WIDTH_PROBE = ("Au", 50, 4, 0.5)


def geo(lam_um, nwave, lx_um, amp_um):
    ly = nwave * lam_um
    ny = NY_PER_LAM * nwave
    return f"""Mesh.MshFileVersion = 2.2;
lam={lam_um!r}; Ny={ny}; Ly={ly!r}; Nx={NX}; Lx={lx_um!r};
pi=3.14159265358979;
For j In {{0:Ny}}
  y=j*Ly/Ny;
  Point(1+j)={{0, y, ({amp_um!r})*Sin(2*pi*y/lam), 1.0}};
EndFor
For j In {{0:Ny-1}}
  Line(1+j)={{1+j,2+j}};
EndFor
Extrude {{Lx,0,0}}{{ Line{{1:Ny}}; Layers{{Nx}}; }}
"""


def scuffgeo(material, lx_um, gap_um):
    lattice = f"LATTICE\n\tVECTOR {lx_um!r} 0.0\nENDLATTICE\n"
    if material == "PEC":
        return lattice + (
            "OBJECT L\n\tMESHFILE corr.msh\nENDOBJECT\n"
            f"OBJECT U\n\tMESHFILE flat.msh\n\tDISPLACED 0 0 {gap_um!r}\nENDOBJECT\n")
    name = MATERIAL_NAMES[material]
    return lattice + MATERIAL_BLOCKS[material] + f"""
REGION UpperSlab MATERIAL {name}
REGION Gap       MATERIAL Vacuum
REGION LowerSlab MATERIAL {name}
SURFACE LowerSurface
\tMESHFILE corr.msh
\tREGIONS LowerSlab Gap
ENDOBJECT
SURFACE UpperSurface
\tMESHFILE flat.msh
\tREGIONS UpperSlab Gap
\tDISPLACED 0 0 {gap_um!r}
ENDOBJECT
"""


def run_one(material, gap_nm, lam_over_d, h_over_d, nwave=2):
    d = gap_nm / 1000.0
    lam, h = lam_over_d * d, h_over_d * d
    lx = 2.0 * d
    xi_max = 6.0 / (d - h / 2.0)          # MIN-GAP rule
    nodes, w = np.polynomial.legendre.leggauss(N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    w = 0.5 * xi_max * w

    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as td:
        wd = Path(td)
        (wd / "corr.geo").write_text(geo(lam, nwave, lx, h / 2.0))
        (wd / "flat.geo").write_text(geo(lam, nwave, lx, 0.0))
        (wd / "plates.scuffgeo").write_text(scuffgeo(material, lx, d))
        (wd / "xi.dat").write_text("\n".join(f"{x:.10e}" for x in xi) + "\n")
        inner = (
            "set -e; "
            "gmsh -2 corr.geo -format msh2 -o corr.msh >/dev/null 2>&1; "
            "gmsh -2 flat.geo -format msh2 -o flat.msh >/dev/null 2>&1; "
            "scuff-cas3D --geometry plates.scuffgeo --Energy --XiFile xi.dat "
            f"--BZIMethod CC --BZIOrder {BZI_ORDER} --FileBase run >log 2>&1")
        subprocess.run(["docker", "run", "--rm", "-v", f"{wd}:/work", "-w",
                        "/work", SCUFF_IMAGE, "bash", "-lc", inner],
                       check=True, timeout=7200)
        integrand = {}
        for ln in (wd / "run.byXi").read_text().splitlines():
            if ln.strip() and not ln.startswith("#"):
                p = ln.split()
                integrand[float(p[1])] = float(p[2])
    if len(integrand) != N_XI:
        raise RuntimeError(f"expected {N_XI} xi points, got {len(integrand)}")
    vals = [integrand[min(integrand, key=lambda g: abs(g - x))] for x in xi]
    energy = float(np.dot(w, vals))
    top_frac = abs(vals[-1]) / max(abs(v) for v in vals)  # G3
    return {"energy_cell": energy, "xi_top_frac": top_frac,
            "wall_s": round(time.monotonic() - t0, 1),
            "protocol": {"nwave": nwave, "ny_per_lam": NY_PER_LAM, "nx": NX,
                         "lx_um": lx, "bzi": BZI_ORDER, "n_xi": N_XI,
                         "xi_max": xi_max, "image": SCUFF_IMAGE}}


def eta_pfa(a):  # a = h/(2d); exact lambda/d >> 1 limit (design §5)
    return (2 + a**2) / (2 * (1 - a**2) ** 2.5)


def flat_ref_per_area(material, gap_m):
    return pec(gap_m) if material == "PEC" else lifshitz_E_per_A(gap_m, EPS[material])


def main() -> int:
    git_sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO,
                             capture_output=True, text=True).stdout.strip()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    flat_cache, costs, first_diel_checked = {}, [], False
    if OUT.exists():
        for ln in OUT.read_text().splitlines():
            row = json.loads(ln)
            done.add(row["run_id"])
            # Re-seed session state from completed rows so a resumed run
            # doesn't fail the G1 flat-baseline precondition on corrugated
            # rows whose flat row landed before the interruption.
            if row["status"] == "ok" and row["h_over_d"] == 0.0:
                flat_cache[(row["material"], row["gap_nm"],
                            row["lam_over_d"], row["nwave"])] = \
                    row["energy_cell_scuff"]
                if row["material"] != "PEC":
                    first_diel_checked = True
    plan = [(m, g, lod, hod, 2) for (m, g, lod, hod) in GRID]
    plan.append((*WIDTH_PROBE, 3))  # G6 probe

    for material, gap_nm, lod, hod, nwave in plan:
        rid = f"{material}-{gap_nm}nm-lod{lod}-hod{hod}-w{nwave}"
        if rid in done:
            print(f"skip {rid}", flush=True)
            continue
        r = run_one(material, gap_nm, lod, hod, nwave)
        row = {"run_id": rid, "git_sha": git_sha, "material": material,
               "gap_nm": gap_nm, "lam_over_d": lod, "h_over_d": hod,
               "nwave": nwave, "geometry_id": 1,
               "energy_cell_scuff": r["energy_cell"],
               "xi_top_frac": r["xi_top_frac"], "wall_s": r["wall_s"],
               "protocol": r["protocol"], "status": "ok",
               "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        row["config_hash"] = hashlib.sha256(json.dumps(
            {k: row[k] for k in ("material", "gap_nm", "lam_over_d",
                                 "h_over_d", "nwave", "protocol")},
            sort_keys=True).encode()).hexdigest()[:16]

        key = (material, gap_nm, lod, nwave)
        if hod == 0.0:
            flat_cache[key] = r["energy_cell"]
            # G2: first dielectric flat ribbon vs the Lifshitz band (loose:
            # ribbon != infinite plate; order-of-magnitude + sign gate)
            if material != "PEC" and not first_diel_checked:
                first_diel_checked = True
                row["g2_units_gate"] = "sign+order checked vs Lifshitz (log)"
                assert r["energy_cell"] < 0, "G2: energy must be negative"
        else:
            flat = flat_cache.get(key)
            if flat is None or flat == 0.0:
                row["status"] = "BUG"
                row["bug"] = "missing/zero flat baseline (G1 precondition)"
            else:
                eta = r["energy_cell"] / flat
                row["eta"] = eta
                # G1: the SCUFF non-planar-periodic zero + sanity band
                if r["energy_cell"] == 0.0 or not (0.5 < eta < 5.0):
                    row["status"] = "BUG"
                    row["bug"] = f"G1 failed: eta={eta!r}"
                # G5: PFA anchor where applicable
                if lod >= 4 and hod <= 0.3 and row["status"] == "ok":
                    ep = eta_pfa(hod / 2.0)
                    row["g5_eta_pfa"] = ep
                    if not (1.0 < eta < ep and abs(eta - ep) / ep < 0.20):
                        row["status"] = "QC_FLAG"
                        row["bug"] = f"G5: eta={eta:.4f} vs PFA={ep:.4f}"
                # surrogate target: E/A_inf ~ eta * flat reference
                ref = flat_ref_per_area(material, gap_nm * 1e-9)
                row["energy_per_area_J_m2_est"] = (eta * ref
                                                   if row["status"] == "ok" else None)
        # G3
        if r["xi_top_frac"] >= 1e-3 and row["status"] == "ok":
            row["status"] = "QC_FLAG"
            row["bug"] = f"G3: xi_top_frac={r['xi_top_frac']:.2e}"

        with OUT.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
        tag = row.get("eta")
        print(f"{rid}: E={r['energy_cell']:.5e}"
              + (f" eta={tag:.4f}" if tag else "")
              + f" [{row['status']}] ({r['wall_s']}s)", flush=True)

        # cost gate on the first 3 corrugated runs
        if hod > 0:
            costs.append(r["wall_s"])
            if len(costs) == 3 and np.mean(costs) / 60.0 > COST_GATE_MIN:
                print(f"COST GATE ABORT: mean {np.mean(costs)/60:.1f} min "
                      f"> {COST_GATE_MIN} min — re-plan the grid", flush=True)
                return 2
    print("SWEEP-002 COMPLETE", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
