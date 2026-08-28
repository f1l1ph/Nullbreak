#!/usr/bin/env python3
"""P1 follow-up — N8 stack T_{mu nu} extraction and a CONVENTION-MATCHED
shape comparison against the flat Ir pair and the Alcubierre wall EOS.

Why this exists
---------------
`scripts/t1_p1_tmunu_eos.py` (P1 Test 1, 2026-08-29) published a shape-overlap
table in which the **flat Ir pair** is quoted in the *gap-attributed*
convention (rho = E/s) while the **N8 stack** is quoted *per cell*
(rho = E_add/(s+t)).  Those are different conventions, and the per-cell one
dilutes rho by the film volume while leaving p_z alone (that is caveat C2 of
the P1 report: it is why w_z,cell > 3).  This script

  1. extracts the full stress tensor -- rho, p_par, p_z, eta, w_par, rho+p_z,
     rho+p_par, trace -- for the N8 stack on the RECORD path (SRM + worst
     tunneling) in BOTH conventions, next to the flat Ir pair;
  2. redoes the shape overlap CONVENTION-MATCHED (gap-attributed on both
     sides), which is the apples-to-apples reading;
  3. derives and pins an ANALYTIC CEILING: the best shape overlap any
     traceless (vacuum-Casimir-class) stress tensor can have with the
     thin-wall Alcubierre EOS is exactly cos = sqrt(3)/2 (30 deg), at
     eta = 5/3, w_par = -1/3, with a least-squares residual floor of exactly
     50 % of ||T_warp||.

Nothing here edits a frozen number.  All supply/demand machinery is imported
from `t1_p1_tmunu_eos`; this module adds only the matched comparison and the
ceiling.  CPU-only, no Docker, no solver run.

Usage
-----
    source .venv/bin/activate
    python scripts/t1_p1_n8_shape.py --check          # gate battery, ~25 s
    python scripts/t1_p1_n8_shape.py --all [--json]   # tables, ~30 s

F1-F4: static T = 0 equilibrium supply, classical Einstein-tensor demand.  No
QI claim attaches to any number; the ceiling is an upper BOUND on a shape
match, never a source of energy.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t1_p1_tmunu_eos as P  # noqa: E402

ART = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "data", "artifacts", "p1", "tmunu_n8_shape.json")

WALLS = [
    ("gen_alc best (R=9.46, sig=0.953)", dict(R=9.46, sigma=0.953, beta=0.1)),
    ("champion-scale wall (R=5, sig=2.36)", dict(R=5.0, sigma=2.36, beta=0.1)),
    ("thin wall (R=100, sig=10)", dict(R=100.0, sigma=10.0, beta=0.1)),
]


# --------------------------------------------------------------------------
# supply rows
# --------------------------------------------------------------------------
def _row(tag, conv, rho, p_par, p_z):
    return dict(tag=tag, convention=conv, rho=rho, p_par=p_par, p_z=p_z,
                eta=p_z / rho, w_par=p_par / rho,
                nec_z=rho + p_z, nec_par=rho + p_par,
                trace=-rho + 2.0 * p_par + p_z)


def supply_rows(s_nm=P.S_FLOOR_NM, t_nm=P.T_STAR_NM):
    pair = P.flat_pair(s_nm)
    loc = P.stack_local(s_nm, t_nm)
    rec = P.stack_record(s_nm, t_nm)
    rows = [
        _row("flat Ir pair", "gap (= cell; no film)",
             pair["rho"], pair["p_par"], pair["p_z"]),
        _row("N8 local path", "gap-attributed",
             loc["gap"]["rho"], loc["gap"]["p_par"], loc["gap"]["p_z"]),
        _row("N8 local path", "per cell (s+t)",
             loc["rho_cell"], loc["p_par_cell"], loc["p_z_cell"]),
        _row("N8 RECORD path", "gap-attributed",
             rec["gap"]["rho"], rec["gap"]["p_par"], rec["gap"]["p_z"]),
        _row("N8 RECORD path", "per cell (s+t)",
             rec["rho_cell"], rec["p_par_cell"], rec["p_z_cell"]),
        _row("ideal PEC gap", "gap-attributed (reference)",
             -1.0, 1.0, -3.0),
    ]
    return rows, pair, loc, rec


# --------------------------------------------------------------------------
# the traceless ceiling
# --------------------------------------------------------------------------
def cos_traceless_family(eta, w_principal, j_over_rho, keep_momentum=True):
    """cos between the wall and a TRACELESS Casimir-class tensor of anisotropy
    eta.  Tracelessness with rho < 0 forces w_par = (1 - eta)/2, so the family
    is one-parameter.  Plate normal free to sit on any warp principal axis."""
    w_par = (1.0 - eta) / 2.0
    jr = j_over_rho if keep_momentum else 0.0
    vw = np.array([-1.0, np.sqrt(2.0) * jr, 0.0, 0.0, *w_principal])
    best = -2.0
    for k in range(3):
        pc = [w_par, w_par, w_par]
        pc[k] = eta
        vc = np.array([-1.0, 0.0, 0.0, 0.0, *pc])
        best = max(best, float(vc @ vw
                               / (np.linalg.norm(vc) * np.linalg.norm(vw))))
    return best


def ceiling(w_principal, j_over_rho, keep_momentum=True,
            lo=0.05, hi=12.0, n=200001):
    """Numerical max of cos_traceless_family over eta."""
    grid = np.linspace(lo, hi, n)
    c = np.array([cos_traceless_family(e, w_principal, j_over_rho,
                                       keep_momentum) for e in grid])
    i = int(np.argmax(c))
    return dict(eta_star=float(grid[i]), cos_max=float(c[i]),
                residual_floor=float(np.sqrt(max(0.0, 1.0 - c[i] ** 2))))


def cos_of_row(row, warp):
    """Actual overlap of a supply row (its OWN w_par, not forced traceless)."""
    o = P.shape_overlap(row["rho"], row["p_par"], row["p_z"], warp)
    r = P.residual(row["rho"], row["p_par"], row["p_z"], warp)
    return o, r


# --------------------------------------------------------------------------
def check(verbose=True):
    ok = True

    def gate(name, a, b, tol, absolute=False):
        nonlocal ok
        dev = abs(a - b) if absolute else (
            abs(a - b) / max(1e-300, abs(b)) if b else abs(a - b))
        good = bool(dev <= tol)
        ok = ok and good
        if verbose:
            print("  [%s] %s: %.6e vs %.6e (dev %.2e, tol %g)"
                  % ("ok" if good else "FAIL", name, a, b, dev, tol))
        return good

    print("=== P1 N8-shape gate battery ===")
    rows, pair, loc, rec = supply_rows()

    print("N1  upstream P1/Q-18 pins reproduced through this module")
    gate("pair rho_bar", pair["rho"], -3.96786e7, 2e-6)
    gate("pair p_z", pair["p_z"], -8.12904e7, 2e-6)
    gate("pair p_par", pair["p_par"], 2.080590e7, 2e-6)
    gate("N8 record u* (per-cell |rho|)", -rec["rho_cell"], 1.4559003e7, 2e-4)
    gate("N8 record gap eta", rec["gap"]["eta"], 1.9288043544764684, 1e-9)

    print("N2  tracelessness: gap-attributed rows are EXACTLY traceless,")
    print("    per-cell rows are NOT (the C2 convention artefact, quantified)")
    for r in rows:
        if r["convention"].startswith("gap"):
            gate("trace %s/%s" % (r["tag"], r["convention"]),
                 r["trace"], 0.0, 1e-6 * abs(r["rho"]), absolute=True)
    for r in rows:
        if r["convention"].startswith("per cell"):
            frac = r["trace"] / r["rho"]
            print("    [info] %s per-cell trace/rho = %+.4f (would be 0 for a"
                  " vacuum gap)" % (r["tag"], frac))
            if abs(frac) < 0.1:
                ok = False
                print("    [FAIL] expected a LARGE spurious per-cell trace")
    print("N2b the per-cell trace is NOT the plate matter's trace: Ir rest")
    print("    energy diluted over the cell dwarfs it by ~13.8 orders")
    rho_ir = 22560.0 * (299792458.0 ** 2) * (P.T_STAR_NM
                                             / (P.S_FLOOR_NM + P.T_STAR_NM))
    orders = np.log10(rho_ir / abs(rec["rho_cell"]))
    gate("Ir matter / |rho_cell| (orders)", float(orders), 13.8, 0.05,
         absolute=True)

    print("N3  traceless manifold: w_par = (1 - eta)/2 for every gap row")
    for r in rows:
        if r["convention"].startswith("gap"):
            gate("manifold %s" % r["tag"], r["w_par"],
                 (1.0 - r["eta"]) / 2.0, 1e-12, absolute=True)

    print("N4  ANALYTIC CEILING: any traceless tensor vs the ideal thin wall")
    print("    (+3,+1,-1) maxes at cos = sqrt(3)/2 at eta = 5/3")
    c_an = ceiling(np.array([3.0, 1.0, -1.0]), 0.0)
    gate("eta* (ideal thin wall)", c_an["eta_star"], 5.0 / 3.0, 2e-4)
    gate("cos_max (ideal thin wall)", c_an["cos_max"], np.sqrt(3) / 2, 1e-8)
    gate("residual floor", c_an["residual_floor"], 0.5, 1e-7)
    gate("closed form at eta=5/3",
         cos_traceless_family(5.0 / 3.0, np.array([3.0, 1.0, -1.0]), 0.0),
         np.sqrt(3) / 2, 1e-12)

    print("N5  numerical wall (sigma R = 1000) converges onto the ideal one")
    tw = P.warp_eos(**WALLS[2][1])
    c_num = ceiling(np.array(tw["w_principal"]), tw["j_over_rho"])
    gate("cos_max numeric vs analytic", c_num["cos_max"], np.sqrt(3) / 2, 1e-3)

    print("N6  F3 direction gates")
    # every real gap-attributed row must sit BELOW the ceiling
    for r in rows:
        if r["convention"].startswith("gap"):
            o, _ = cos_of_row(r, tw)
            good = bool(o["cos"] <= c_num["cos_max"] + 1e-12)
            ok = ok and good
            print("    [%s] %-16s cos = %.6f <= ceiling %.6f"
                  % ("ok" if good else "FAIL", r["tag"], o["cos"],
                     c_num["cos_max"]))
    # residual = sin(angle): the least-squares identity
    r0 = rows[3]
    o0, res0 = cos_of_row(r0, tw)
    gate("residual == sqrt(1-cos^2)", res0["residual_frac"],
         float(np.sqrt(1.0 - o0["cos"] ** 2)), 1e-9)
    # record path must SUPPRESS |E| vs local (no |E|-increasing claim)
    supp = abs(rec["E_add"]) / abs(loc["E_add"])
    good = bool(supp <= 1.0)
    ok = ok and good
    print("    [%s] record/local |E_add| = %.4f <= 1" %
          ("ok" if good else "FAIL", supp))

    print("\ngates: %s" % ("PASS" if ok else "FAIL"))
    return ok


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true",
                    help="write data/artifacts/p1/tmunu_n8_shape.json")
    a = ap.parse_args()
    if not (a.check or a.all):
        a.check = True

    payload = {"spec": "P1 follow-up -- N8 stack T_munu, convention-matched "
                       "shape vs the flat Ir pair and the Alcubierre wall",
               "upstream": "scripts/t1_p1_tmunu_eos.py (P1 Test 1)",
               "s_nm": P.S_FLOOR_NM, "t_star_nm": P.T_STAR_NM}

    if a.check:
        payload["check_pass"] = check()
        if not a.all:
            return 0 if payload["check_pass"] else 1

    rows, pair, loc, rec = supply_rows()
    print("\n=== A. full Casimir stress tensor, s = %.3f nm, t* = %.4f nm "
          "(period %.3f nm), J/m^3 ===" % (P.S_FLOOR_NM, P.T_STAR_NM,
                                           P.S_FLOOR_NM + P.T_STAR_NM))
    print("%-16s %-26s %12s %12s %12s %8s %8s %12s %12s %10s"
          % ("config", "convention", "rho", "p_par", "p_z", "eta", "w_par",
             "rho+p_z", "rho+p_par", "trace"))
    for r in rows[:-1]:
        print("%-16s %-26s %12.5e %12.5e %12.5e %8.4f %8.4f %12.5e %12.5e "
              "%10.2e" % (r["tag"], r["convention"], r["rho"], r["p_par"],
                          r["p_z"], r["eta"], r["w_par"], r["nec_z"],
                          r["nec_par"], r["trace"]))
    payload["supply"] = rows

    walls = []
    print("\n=== B. Alcubierre demand (Eulerian, equatorial wall point) ===")
    for lab, kw in WALLS:
        w = P.warp_eos(**kw)
        w["label"] = lab
        walls.append(w)
        print("%-36s rho = %11.4e  w = (%+.4f, %+.4f, %+.4f)  "
              "trace/rho = %+.4f  |j|/|rho| = %.4f"
              % (lab, w["rho"], *w["w_principal"],
                 w["T4_trace"] / w["rho"], w["j_over_rho"]))
    payload["demand"] = [{k: v for k, v in w.items() if k != "rows"}
                         for w in walls]

    print("\n=== C. CONVENTION-MATCHED shape overlap (gap-attributed both "
          "sides) ===")
    ov = {}
    for w in walls:
        cmom = ceiling(np.array(w["w_principal"]), w["j_over_rho"])
        cno = ceiling(np.array(w["w_principal"]), w["j_over_rho"], False)
        print("\n  -- %s" % w["label"])
        print("     traceless CEILING: cos_max = %.6f at eta* = %.4f "
              "(residual floor %.1f%%);  without momentum %.6f"
              % (cmom["cos_max"], cmom["eta_star"],
                 100 * cmom["residual_floor"], cno["cos_max"]))
        for r in rows:
            o, res = cos_of_row(r, w)
            key = "%s | %s | %s" % (r["tag"], r["convention"], w["label"])
            ov[key] = dict(cos=o["cos"], angle_deg=o["angle_deg"],
                           cos_no_momentum=o["cos_no_momentum"],
                           residual_frac=res["residual_frac"],
                           residual_nec_min=min(res["residual_nec"]),
                           ceiling_cos=cmom["cos_max"],
                           frac_of_ceiling=o["cos"] / cmom["cos_max"])
            flag = "  <-- EXCEEDS the traceless ceiling (convention artefact)" \
                if o["cos"] > cmom["cos_max"] else ""
            print("     %-16s %-26s cos = %+.6f (%5.2f deg)  "
                  "%.2f%% of ceiling  residual %.1f%%%s"
                  % (r["tag"], r["convention"], o["cos"], o["angle_deg"],
                     100 * o["cos"] / cmom["cos_max"],
                     100 * res["residual_frac"], flag))
        ov[w["label"] + " || CEILING"] = dict(cmom, no_momentum=cno)
    payload["overlap"] = ov

    print("\n=== D. verdict decomposition (thin wall, matched convention) ===")
    tw = walls[2]
    c_pair = cos_of_row(rows[0], tw)[0]["cos"]
    c_loc = cos_of_row(rows[1], tw)[0]["cos"]
    c_rec = cos_of_row(rows[3], tw)[0]["cos"]
    c_cell = cos_of_row(rows[4], tw)[0]["cos"]
    print("  flat Ir pair            cos = %.6f" % c_pair)
    print("  + stacking (local)      cos = %.6f   (%+.6f)" %
          (c_loc, c_loc - c_pair))
    print("  + SRM & tunneling       cos = %.6f   (%+.6f)  <- RECORD path" %
          (c_rec, c_rec - c_loc))
    print("  NET physics             %+.6f" % (c_rec - c_pair))
    print("  + per-cell convention   cos = %.6f   (%+.6f)  <- NOT physics" %
          (c_cell, c_cell - c_rec))
    print("  published P1 headline   %+.6f, of which %.0f%% is convention"
          % (c_cell - c_pair,
             100 * (c_cell - c_rec) / (c_cell - c_pair)))
    payload["verdict"] = dict(cos_pair=c_pair, cos_stack_local_gap=c_loc,
                              cos_stack_record_gap=c_rec,
                              cos_stack_record_cell=c_cell,
                              delta_physics=c_rec - c_pair,
                              delta_convention=c_cell - c_rec)

    if a.json:
        os.makedirs(os.path.dirname(ART), exist_ok=True)
        with open(os.path.abspath(ART), "w") as fh:
            json.dump(payload, fh, indent=1)
        print("\nwrote %s" % os.path.abspath(ART))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
