#!/usr/bin/env python
"""Ir ultrathin-film eps audit: corrected Schmitt-2023 density anchors.

Companion to `t1_film_eps_floor_sensitivity.py` (Q-36).  That script's
ALD-density rungs were entered from a secondary transcription of Schmitt
et al. 2023 (Coatings 13, 787; arXiv:2210.05369) which recorded
"62 +- 9 % of bulk at 2.0 nm".  Primary-source Table 1 of that paper reads

    30 cyc  t = 1.6 +- 1.0 nm   rho = 8.5  +- 2.0 g/cm3
    45 cyc  t = 2.0 +- 1.0 nm   rho = 4.1  +- 2.0 g/cm3   <-- NOT 62 %
    60 cyc  t = 3.0 +- 1.0 nm   rho = 11.8 +- 1.0 g/cm3
    75 cyc  t = 4.0 +- 1.0 nm   rho = 18.0 +- 1.0 g/cm3
   100 cyc  t = 5.7 +- 1.0 nm   rho = 20.1 +- 0.5 g/cm3
   150 cyc  t = 8.7 +- 1.0 nm   rho = 22.5 +- 0.5 g/cm3

with bulk Ir rho0 = 22.562 g/cm3 (Arblaster 2010, the paper's own ref).
So the 2.0 nm anchor is 18 +- 9 % of bulk, not 62 +- 9 %.

This script re-prices the linear-EMA density proxy (chi = eps - 1 scaled by
the density fraction) on the SAME record path Q-31/Q-36 used —
`u_of(0.7, t, tun="worst", srm=True)` — with the corrected anchors, plus the
Paul et al. 2023 (ACS AMI 15, 9999; arXiv:2212.08435) XPS metallicity anchor
(68 % metallic Ir at 0.9 nm in an oxide-neighboured ALD stack).

DIRECTION IS ONE-SIDED DOWN throughout: every weakened-film u is SMALLER
than the record, so this ladder can only make the floor shallower.  F3-clean.

Usage:  --check  (pins)   --all  (ladder + JSON artifact)
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t1_film_eps_floor_sensitivity import (                    # noqa: E402
    S_REC, T_REC, U_REC, eps_film, row, u_rec_path)
from t1_floor_volumetric import t_star                          # noqa: E402

RHO_BULK_IR = 22.562          # g/cm3, Arblaster 2010 (X-ray, 20 C)
ART_DIR = Path(__file__).resolve().parents[1] / "data/artifacts/ir_film_eps_audit"

# Schmitt 2023 Table 1: (label, t_nm, dt_nm, rho, drho)
SCHMITT23 = [
    ("30cyc_1.6nm", 1.6, 1.0, 8.5, 2.0),
    ("45cyc_2.0nm", 2.0, 1.0, 4.1, 2.0),
    ("60cyc_3.0nm", 3.0, 1.0, 11.8, 1.0),
    ("75cyc_4.0nm", 4.0, 1.0, 18.0, 1.0),
    ("100cyc_5.7nm", 5.7, 1.0, 20.1, 0.5),
    ("150cyc_8.7nm", 8.7, 1.0, 22.5, 0.5),
]


def frac(rho):
    return rho / RHO_BULK_IR


def check(verbose=True) -> bool:
    ok = True

    def gate(name, cond):
        nonlocal ok
        ok = ok and cond
        if verbose:
            print(f"  {'PASS' if cond else 'FAIL'}  {name}")

    u0 = u_rec_path(T_REC)
    gate(f"A1 record reproduction u={u0:.4e} (dev {u0/U_REC-1:.1e})",
         abs(u0 / U_REC - 1) < 1e-4)
    f20 = frac(4.1)
    gate(f"A2 Schmitt 2.0 nm density fraction = {f20:.3f} (18 %, NOT 0.62)",
         0.17 < f20 < 0.19)
    f16 = frac(8.5)
    gate(f"A3 Schmitt 1.6 nm density fraction = {f16:.3f} "
         "(reproduces the 38 % already on the record)",
         0.36 < f16 < 0.39)
    gate("A4 Schmitt density series is NON-MONOTONIC in t "
         "(1.6->2.0 nm falls 8.5->4.1): slab-model degeneracy flag",
         SCHMITT23[1][3] < SCHMITT23[0][3])
    u20 = u_rec_path(T_REC, eps_film(f_chi=f20))
    gate(f"A5 corrected 2.0 nm anchor weakens u: {u20:.3e} < {u0:.3e} "
         "(F3 direction, one-sided down)", u20 < u0)
    u62 = u_rec_path(T_REC, eps_film(f_chi=0.62))
    gate("A6 corrected anchor is STRICTLY deeper than the Q-36 rung it "
         f"replaces (u {u20:.3e} < {u62:.3e})", u20 < u62)
    print("--check:", "PASS" if ok else "FAIL")
    return ok


def run_all():
    t0 = time.time()
    rows = [row("record", None)]
    anchors = []
    for label, t_nm, dt, rho, drho in SCHMITT23:
        for tag, r in (("central", rho), ("minus1s", max(rho - drho, 0.0)),
                       ("plus1s", rho + drho)):
            f = min(frac(r), 1.0)
            anchors.append((f"schmitt23_{label}_{tag}_chi_x{f:.3f}", f,
                            tag == "central" and t_nm <= 3.0))
    # Paul 2023 XPS metallicity anchor: 68 % metallic Ir at 0.9 nm
    anchors.append(("paul23_xps_metallic_0.9nm_chi_x0.680", 0.68, True))
    # Q-36 rung being corrected, for side-by-side
    anchors.append(("q36_superseded_chi_x0.620", 0.62, False))
    for name, f, reopt in anchors:
        if f <= 0:
            continue
        rows.append(row(name, eps_film(f_chi=f), reopt=reopt))
    art = {"s_nm": S_REC, "t_nm": T_REC, "u_record": U_REC,
           "rho_bulk_ir_g_cm3": RHO_BULK_IR,
           "source": "Schmitt 2023 Coatings 13,787 Table 1 (arXiv:2210.05369); "
                     "Paul 2023 ACS AMI (arXiv:2212.08435) XPS",
           "path": "u_of(0.7, t, tun='worst', srm=True), eps_plate override only",
           "rows": rows, "wall_s": round(time.time() - t0, 1)}
    ART_DIR.mkdir(parents=True, exist_ok=True)
    (ART_DIR / "audit.json").write_text(json.dumps(art, indent=1))
    w = max(len(r["name"]) for r in rows)
    for r in rows:
        line = (f"  {r['name']:<{w}}  u={r['u_fixed_t']:.4e}  "
                f"d_orders={r['d_orders_fixed_t']:+.3f}  "
                f"floor={12.64 - r['d_orders_fixed_t']:.2f}")
        if "u_reopt" in r:
            line += (f"  | t*={r['t_star_nm']:.3f} nm "
                     f"reopt d={r['d_orders_reopt']:+.3f}")
        print(line)
    print(f"artifact: {ART_DIR/'audit.json'}  ({art['wall_s']} s)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--all", action="store_true")
    a = p.parse_args()
    if a.check:
        sys.exit(0 if check() else 1)
    if a.all:
        run_all()
