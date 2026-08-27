#!/usr/bin/env python
"""Film-eps sensitivity ladder for the 0.7 nm floor (2026-08-27 film-eps gap).

N8 SS7.5 names bulk-eps-for-a-2.35-ML-film the biggest un-modelled floor
systematic (one-sided: real film eps is weaker -> |E| smaller -> floor
shallower).  No measured eps(i xi) exists for a 0.5-2.5 nm Ir film (see
coordinator/2026-08-27-film-eps-gap.md), so this script prices the
systematic as a TRANSFER FUNCTION: delta-orders on u*(0.7 nm) per unit of
film-eps weakening, along three physical channels:

  chi   : chi = eps-1 scaled by f  (film-density deficit proxy; ALD Ir is
          measured at 58-67 % bulk density, Schmitt 2021 -> f ~ 0.58-0.67
          is the worst deposition-limited case, NOT a floor-cell claim)
  wp2   : Drude wp^2 scaled by f, bound oscillators untouched (reduced
          free-carrier density / confinement gap channel)
  gamma : Drude gamma -> gamma + A*v_F/t (Fuchs-Sondheimer surface
          scattering at t = t* = 0.5201 nm; A = 1 classical, 0.5 partial
          specularity) -- the one channel computable with no free data

Record path throughout: u_of(0.7, t, tun="worst", srm=True) exactly as
Q-31 (t1_ir_percolation_floor.py).  Scope notes: eps_plate is overridden
in the Lifshitz stack only; the SRM reflection-plane shift and the
tunneling-junction wp stay at record bulk-Ir values (both are <3 % class
corrections -- charging them with the weakened film would move the ladder
by less than its own rounding, and keeping them frozen isolates the eps
channel).  F3 note: every weakened-film u is SMALLER than the record --
this ladder can only tighten the floor downward, never deepen it.

Usage:  --check  (pins, ~1 min)   --all  (full ladder + JSON artifact)
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t1_floor_volumetric import (                              # noqa: E402
    IR_C, IR_G, IR_W, IR_WP, V_F_IR, NM, t_star, u_of)

S_REC, T_REC, U_REC = 0.7, 0.5201, 1.4559e7      # N8/Q-31 record point
ART_DIR = Path(__file__).resolve().parents[1] / "data/artifacts/film_eps_gap"


def eps_film(f_chi=1.0, f_wp2=1.0, gamma_add=0.0):
    """Ir eps(i xi) with the three weakening knobs; all =default -> record."""
    def eps(xi):
        xi = np.asarray(xi, dtype=float)
        chi = f_wp2 * IR_WP ** 2 / (xi * (xi + IR_G + gamma_add))
        for c, w in zip(IR_C, IR_W):
            chi = chi + c / (1 + (xi / w) ** 2)
        return 1 + f_chi * chi
    return eps


def u_rec_path(t_nm, eps_plate=None):
    return u_of(S_REC, t_nm, eps_plate=eps_plate, tun="worst", srm=True)[0]


def row(name, eps_plate, reopt=False):
    u_fix = u_rec_path(T_REC, eps_plate)
    out = {"name": name, "u_fixed_t": u_fix,
           "d_orders_fixed_t": float(np.log10(u_fix / U_REC))}
    if reopt:
        t_opt, u_opt = t_star(S_REC, t_lo=0.15, t_hi=5.0, eps_plate=eps_plate,
                              tun="worst", srm=True)
        out.update(t_star_nm=t_opt, u_reopt=u_opt,
                   d_orders_reopt=float(np.log10(u_opt / U_REC)))
    return out


def check(verbose=True) -> bool:
    ok = True

    def gate(name, cond):
        nonlocal ok
        ok = ok and cond
        if verbose:
            print(f"  {'PASS' if cond else 'FAIL'}  {name}")

    u0 = u_rec_path(T_REC)
    gate(f"P1 record reproduction u={u0:.4e} (dev {u0/U_REC-1:.1e})",
         abs(u0 / U_REC - 1) < 1e-4)
    u1 = u_rec_path(T_REC, eps_film())
    gate(f"P2 identity knobs reproduce record path bit-close ({u1/u0-1:.1e})",
         abs(u1 / u0 - 1) < 1e-12)
    xi = np.geomspace(1e14, 1e18, 40)
    e_w = eps_film(f_chi=0.8)(xi)
    e_b = eps_film()(xi)
    gate("P3 f_chi=0.8 weakens eps at every xi",
         bool(np.all(e_w < e_b)))
    u_w = u_rec_path(T_REC, eps_film(f_chi=0.8))
    gate(f"P4 weaker film -> smaller u (F3 direction): {u_w:.3e} < {u0:.3e}",
         u_w < u0)
    ga = V_F_IR / (T_REC * NM)
    gate(f"P5 surface-scattering scale gamma_s/gamma_bulk = {ga/IR_G:.2f} "
         "in [5, 12] (v_F/t sanity)", 5 < ga / IR_G < 12)
    print("--check:", "PASS" if ok else "FAIL")
    return ok


def run_all():
    t0 = time.time()
    rows = [row("record", None)]
    # 0.62 / 0.38 rungs bracket the measured Schmitt-2023 ALD-Ir density
    # anchor (62 +- 9 % of bulk at 2.0 nm, 38 +- 9 % at 1.6 nm, XRR)
    for f in (0.95, 0.9, 0.8, 0.7, 0.62, 0.58, 0.5, 0.38, 1.1):
        rows.append(row(f"chi_x{f}", eps_film(f_chi=f),
                        reopt=f in (0.8, 0.58, 0.38)))
    for f in (0.8, 0.58):
        rows.append(row(f"wp2_x{f}", eps_film(f_wp2=f)))
    ga = V_F_IR / (T_REC * NM)
    for a in (1.0, 0.5):
        rows.append(row(f"gamma_fs_A{a}", eps_film(gamma_add=a * ga),
                        reopt=(a == 1.0)))
    art = {"s_nm": S_REC, "t_nm": T_REC, "u_record": U_REC,
           "path": "u_of(tun='worst', srm=True), eps_plate override only",
           "gamma_surf_rad_s": ga, "rows": rows,
           "wall_s": round(time.time() - t0, 1)}
    ART_DIR.mkdir(parents=True, exist_ok=True)
    (ART_DIR / "sensitivity.json").write_text(json.dumps(art, indent=1))
    w = max(len(r["name"]) for r in rows)
    for r in rows:
        line = (f"  {r['name']:<{w}}  u={r['u_fixed_t']:.4e}  "
                f"d_orders={r['d_orders_fixed_t']:+.3f}")
        if "u_reopt" in r:
            line += (f"  | t*={r['t_star_nm']:.3f} nm "
                     f"reopt d_orders={r['d_orders_reopt']:+.3f}")
        print(line)
    print(f"artifact: {ART_DIR/'sensitivity.json'}  ({art['wall_s']} s)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--all", action="store_true")
    a = p.parse_args()
    if a.check:
        sys.exit(0 if check() else 1)
    if a.all:
        run_all()
