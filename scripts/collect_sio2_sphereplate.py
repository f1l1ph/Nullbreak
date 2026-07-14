#!/usr/bin/env python3
"""Collect SiO2 sphere-plate result from finished scuff temp dir.

Run AFTER scuff-cas3D finishes. Reads run.byXi, computes E via GL-8
quadrature, compares with Lifshitz PFA, appends to sphereplate.jsonl.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "foundry" / "src"))
sys.path.insert(0, str(REPO / "scripts"))
from foundry.casimir import C, HBAR
from run_t1_sphereplate import (
    D_SIM_UM, RATIO, N_XI, ROW_BAND,
    EPS_IXI, pfa_energy_mat_si, last_pec_energy,
)

OUT = REPO / "data" / "t1_surrogate" / "sphereplate.jsonl"

def main():
    wd = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/tmpu238x2rp")
    byxi = wd / "run.byXi"
    if not byxi.exists():
        raise SystemExit(f"{byxi} not found — scuff hasn't finished yet")

    # Parse byXi
    vals = {}
    for ln in byxi.read_text().splitlines():
        if ln.strip() and not ln.startswith("#"):
            p = ln.split()
            vals[float(p[1])] = float(p[2])
    if len(vals) < N_XI:
        raise SystemExit(f"Expected {N_XI} Xi points, got {len(vals)}")

    # GL-8 quadrature
    xi_max = 6.0 / D_SIM_UM
    nodes, w = np.polynomial.legendre.leggauss(N_XI)
    xi = 0.5 * xi_max * (nodes + 1.0)
    w = 0.5 * xi_max * w
    got = [vals[min(vals, key=lambda g: abs(g - x))] for x in xi]
    e_si = float(np.dot(w, got)) * HBAR * C / 1e-6

    # Lifshitz PFA
    d_m, r_m = D_SIM_UM * 1e-6, RATIO * D_SIM_UM * 1e-6
    e_pfa = pfa_energy_mat_si(d_m, r_m, EPS_IXI["SiO2"])
    dev = (e_si - e_pfa) / abs(e_pfa)

    e_pec = last_pec_energy()
    eta = (e_si / e_pec) if e_pec else None

    # wall time from scuff-cas3D.log first/last timestamp
    log = wd / "scuff-cas3D.log"
    wall_s = None
    if log.exists():
        lines = log.read_text().splitlines()
        t_first = None
        t_last = None
        for ln in lines:
            if "scuff-cas3D running on" in ln[:80]:
                t_first = ln.split("::")[1]
            elif "Total Casimir energy" in ln or "Computed total" in ln:
                t_last = ln.split("::")[1]
        if t_first and t_last:
            def to_sec(t):
                h, m, s = t.split(":")
                return int(h) * 3600 + int(m) * 60 + float(s)
            wall_s = round(to_sec(t_last) - to_sec(t_first), 1)

    row = {
        "run_id": f"SiO2-sphereplate-R{RATIO}d",
        "d_sim_um": D_SIM_UM, "ratio_R_over_d": RATIO,
        "panels": {},  # filled from .msh files below
        "E_scuff_J": e_si, "E_pfa_mat_J": e_pfa,
        "rel_dev_vs_pfa": dev, "eta_vs_pec_anchor": eta,
        "wall_s": wall_s,
        "band": list(ROW_BAND),
        "mesh_knobs": {"lc_fine": 0.55, "lc_coarse": 10.0,
                       "plate_half": 2.5, "slab_t_um": 1.0},
        "pass": bool(ROW_BAND[0] < dev < ROW_BAND[1]
                     and e_si < 0
                     and (eta is None or 0.2 < eta < 1.0)),
        "expected_sign": "scuff BELOW mat-PFA magnitude, like PEC +12.4%",
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }

    # Estimate panels from mesh files
    for name in ("sphere", "slab"):
        msh = wd / f"{name}.msh"
        if msh.exists():
            txt = msh.read_text()
            elems = txt.split("$Elements")[1].splitlines()
            row["panels"][name] = sum(1 for ln in elems if len(ln.split()) >= 8 and ln.split()[1] == "2")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("a") as fh:
        fh.write(json.dumps(row) + "\n")
    print(json.dumps(row, indent=1))
    return 0 if row["pass"] else 1

if __name__ == "__main__":
    raise SystemExit(main())