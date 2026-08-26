#!/usr/bin/env python3
"""Q-31 — the N8 volumetric floor under a FILM-PERCOLATION constraint on t.

N8 (`scripts/t1_floor_volumetric.py`) maximizes

    u(s, t) = |E_add(s, t)| / (s + t)      [J/m^3]

over the film thickness t at fixed gap s, on the Ir/vacuum periodic stack
with the N3 (SRM reflection-plane) and N3b (worst-variant tunneling)
corrections charged.  Its physics-floor record is

    s = 0.7 nm, t* = 0.5201 nm (2.35 Ir(111) ML) -> u* = 1.4559e7 J/m^3
    = 12.636 orders below the 700 kg/m^3 ship target.

That optimum film is 2.35 monolayers.  Every MEASURED percolation threshold
for a comparable metal film is thicker than that -- Pt sputtered at RT
percolates at ~1.0 nm (Altunin 2025), Ir grown by ALD percolates at
3.1-5.2 nm (Schmitt 2021) / 5.2-12.1 nm (Han 2025).  Below threshold the
film is an island array, not a metal, and the bulk eps(i xi) that N8 feeds
the TMM is not the right optical input.

This driver does NOT add an energy term and does NOT change N8.  It answers
one question: IF the film is required to be at least as thick as a measured
continuity threshold t_perc, where does the floor land?  Three readings per
rung of the t_perc ladder:

  (1) constrained floor at the record gap:      u(0.7, t_perc)
      (u is monotone-decreasing in t above t*, so the constrained optimum
       in t at fixed s is exactly at the constraint, t = t_perc)
  (2) constrained global optimum over the gap:  max_{s >= 0.7} u(s, max(t*(s), t_perc))
      (the 0.7 nm gap floor is granularity + adhesion physics per N8 §5,
       independent of the film constraint; verified monotone in s)
  (3) the "both optimal and percolating" point: s_perc with t*(s_perc) = t_perc,
      i.e. the gap at which the UNCONSTRAINED optimal film first reaches the
      percolation thickness -> u(s_perc, t_perc)

All numbers are static T = 0 equilibrium Casimir energy densities.  No
sampling time, no QI claim (F3); every constrained u here is SMALLER in
magnitude than the record, so the constraint can only move the floor the
safe way.

Usage
-----
    python scripts/t1_ir_percolation_floor.py --check     # pin battery (~3 min)
    python scripts/t1_ir_percolation_floor.py --ladder    # the t_perc ladder (~20 min)
    python scripts/t1_ir_percolation_floor.py --buildable # s = t = 5 nm point
    python scripts/t1_ir_percolation_floor.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import optimize

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from t1_floor_volumetric import (                              # noqa: E402
    C_LIGHT, D_ML_IR_NM, FAB_MIN_FEATURE_NM, M_PERIODS, N_QUAD,
    T_CONTINUITY_NM, t_star, u_of)

# --- the record N8 numbers this driver is measured against -----------------
S_FLOOR_NM = 0.7                  # N8 physics floor (granularity + adhesion)
T_STAR_RECORD_NM = 0.5201         # unconstrained t* at the floor gap
U_STAR_RECORD = 1.4559e7          # J/m^3
ORDERS_RECORD = 12.636
U_BUILDABLE_RECORD = 3.615e4      # J/m^3 at s = t = 5 nm, tun=None
ORDERS_BUILDABLE = 15.24

# --- the percolation-thickness ladder --------------------------------------
# Provenance for each rung is carried with the number; see
# data/research/agent_reports/literature_miner/2026-08-26-ir-percolation-crosscheck.md
T_PERC_LADDER = [
    dict(t_nm=1.0, tag="pt_sputter_percolation",
         label="Pt sputtered RT percolation threshold (transfer to Ir)",
         source="Altunin et al., Molecules 30(24), 4794 (2025), "
                "DOI 10.3390/molecules30244794 (OA). 4-probe R(t); "
                "lit. band 0.83-1.3 nm.",
         status="ANALOGUE (Pt->Ir, method-matched sputtering; speculative "
                "lower edge of an Ir sputter threshold)"),
    dict(t_nm=2.0, tag="pt_sputter_near_continuity",
         label="Pt sputtered near-continuity (95% coverage)",
         source="Altunin et al. 2025, Sec. 2.3.1: 95% coverage, "
                "rho = 142.8 uOhm-cm at ~2.0 nm.",
         status="ANALOGUE (upper edge of the sputter-analogy bracket)"),
    dict(t_nm=3.1, tag="ir_ald_percolation_onset",
         label="Ir ALD percolation onset (lower edge, Schmitt)",
         source="Schmitt et al., Coatings 11(2), 173 (2021), "
                "DOI 10.3390/coatings11020173 (OA): percolation between "
                "75 and 100 cycles = 3.1-5.2 nm, 58-67% bulk density.",
         status="MEASURED, Ir-specific (ALD growth)"),
    dict(t_nm=5.2, tag="ir_ald_closed",
         label="Ir ALD closed layer / best measured MTC",
         source="Schmitt et al. 2021 upper edge (3.1-5.2 nm; ~5 nm closed "
                "on a Ta2O5 seed) and Han et al., Small 21(48), 2504724 "
                "(2025), DOI 10.1002/smll.202504724 (OA), best-of-four MTC "
                "= 5.2 nm (Ir4, O3/500 sccm).",
         status="MEASURED, Ir-specific (ALD growth), two independent papers"),
    dict(t_nm=12.1, tag="ir_ald_worst_process",
         label="Ir ALD worst measured process variant (upper edge of the band)",
         source="Han et al., Small 21(48), 2504724 (2025), Fig. 2e: MTC "
                "= 12.1 nm for Ir1 (O2, 100 sccm, 8 s feed). The 5.2-12.1 nm "
                "spread across four variants is real process dependence, not "
                "error bars.",
         status="MEASURED, Ir-specific (ALD growth); pessimistic edge"),
]

OUT_JSON = ROOT / "data" / "artifacts" / "q31" / "ir_percolation_floor.json"


def orders_to_700(u: float) -> float:
    """Orders of magnitude below the 700 kg/m^3 negative-mass ship target."""
    return float(np.log10(700.0 / (u / C_LIGHT ** 2)))


# --- memoized record-path evaluators ---------------------------------------
_U_CACHE: dict = {}
_T_CACHE: dict = {}


def u_rec(s_nm: float, t_nm: float, n: int = N_QUAD) -> float:
    """u on the N8 record path: worst-variant tunneling + SRM."""
    key = (round(float(s_nm), 6), round(float(t_nm), 6), n)
    if key not in _U_CACHE:
        _U_CACHE[key] = float(u_of(s_nm, t_nm, tun="worst", srm=True, n=n)[0])
    return _U_CACHE[key]


def t_rec(s_nm: float, n: int = N_QUAD) -> float:
    """Unconstrained t*(s) on the N8 record path."""
    key = (round(float(s_nm), 6), n)
    if key not in _T_CACHE:
        _T_CACHE[key] = float(t_star(s_nm, tun="worst", srm=True, n=n)[0])
    return _T_CACHE[key]


def s_percolating(t_perc: float, n: int = N_QUAD, xtol: float = 0.02,
                  verbose: bool = True):
    """Solve t*(s) = t_perc for s: the gap whose OPTIMAL film percolates.

    t*/s falls slowly with s (0.743 at 0.7 nm -> 0.597 at 5 nm; M-03), so
    s_perc ~ t_perc/0.6.  Bracket outward from that until the sign flips."""
    lo, hi = t_perc / 0.80, t_perc / 0.50
    lo = max(lo, S_FLOOR_NM)
    f = lambda s: t_rec(s, n) - t_perc                          # noqa: E731
    f_lo, f_hi = f(lo), f(hi)
    for _ in range(6):
        if f_lo < 0.0 and f_hi > 0.0:
            break
        if f_lo >= 0.0:
            hi, f_hi = lo, f_lo
            lo = max(S_FLOOR_NM, lo * 0.7)
            f_lo = f(lo)
            if lo <= S_FLOOR_NM and f_lo >= 0.0:
                return None, None          # already percolating at the floor
        else:
            lo, f_lo = hi, f_hi
            hi = hi * 1.4
            f_hi = f(hi)
    if not (f_lo < 0.0 < f_hi):
        return None, None
    s = float(optimize.brentq(f, lo, hi, xtol=xtol))
    if verbose:
        print(f"    s_perc bracket [{lo:.3f}, {hi:.3f}] -> s_perc = {s:.4f} nm "
              f"(t*(s_perc) = {t_rec(s, n):.4f} nm)")
    return s, t_rec(s, n)


# =========================================================================
# pin battery
# =========================================================================
def check(n: int = N_QUAD, verbose: bool = True) -> bool:
    ok = True

    def gate(name, a, b, rtol):
        nonlocal ok
        dev = abs(a - b) / abs(b)
        good = bool(dev < rtol)
        ok = ok and good
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e}  (dev {dev:.2e}, tol {rtol:g})")
        return good

    def flag(name, good, msg=""):
        nonlocal ok
        ok = ok and bool(good)
        if verbose:
            print(f"  [{'ok' if good else 'FAIL'}] {name}{(': ' + msg) if msg else ''}")
        return good

    if verbose:
        print("Q0: N8 record reproduction -- u(0.7, 0.5201) on the record path")
    u_rp = u_rec(S_FLOOR_NM, T_STAR_RECORD_NM, n)
    gate("record u*", u_rp, U_STAR_RECORD, 1e-4)             # 4 s.f.
    gate("record orders", orders_to_700(u_rp), ORDERS_RECORD, 1e-4)

    if verbose:
        print("Q1: unconstrained t*(0.7) reproduces the record film thickness")
    gate("t*(0.7)", t_rec(S_FLOOR_NM, n), T_STAR_RECORD_NM, 5e-3)

    if verbose:
        print("Q2: u monotone-DECREASING in t above t* (constrained optimum in")
        print("    t therefore sits exactly at t = t_perc)")
    ts = [T_STAR_RECORD_NM] + [r["t_nm"] for r in T_PERC_LADDER]
    us = [u_rec(S_FLOOR_NM, t, n) for t in ts]
    mono = all(us[i + 1] < us[i] for i in range(len(us) - 1))
    flag("u(0.7, t) decreasing over t = " + ", ".join(f"{t:g}" for t in ts),
         mono, " > ".join(f"{v:.4e}" for v in us))

    if verbose:
        print("Q3: every constrained u <= the unconstrained record u* "
              "(a constraint can only hurt)")
    worst = max(us[1:])
    flag("max constrained u(0.7, t_perc) <= u*", worst <= u_rp,
         f"{worst:.4e} <= {u_rp:.4e}")

    if verbose:
        print("Q4: at FIXED t = t_perc, u is monotone-increasing as s -> 0.7 nm")
        print("    (so the constrained global optimum sits at the gap floor)")
    for t_perc in (1.0, 5.2):
        ss = [0.7, 1.0, 1.6, 2.5]
        vv = [u_rec(s, t_perc, n) for s in ss]
        good = all(vv[i] > vv[i + 1] for i in range(len(vv) - 1))
        flag(f"u(s, t={t_perc:g}) decreasing in s", good,
             " > ".join(f"{v:.4e}" for v in vv))

    if verbose:
        print("Q5: t*/s ratio rule consistent with M-03 forensics "
              "(0.743 @ 0.7 nm, 0.597 @ 5 nm)")
    gate("t*/s at 0.7 nm", t_rec(0.7, n) / 0.7, 0.743, 5e-3)
    gate("t*/s at 5 nm", t_rec(5.0, n) / 5.0, 0.597, 5e-3)

    if verbose:
        print("Q6: the record film is sub-percolation on EVERY ladder rung")
    tmin = min(r["t_nm"] for r in T_PERC_LADDER)
    flag("t* < min(t_perc)", T_STAR_RECORD_NM < tmin,
         f"{T_STAR_RECORD_NM:g} nm ({T_STAR_RECORD_NM / D_ML_IR_NM:.2f} ML) "
         f"< {tmin:g} nm")
    return ok


# =========================================================================
# the ladder
# =========================================================================
def ladder(n: int = N_QUAD, json_out=None, s_scan=True):
    print("=== Q-31: N8 floor under a film-percolation constraint on t ===")
    print(f"# Ir/vacuum periodic stack, u = |E_add|/(s+t); M={M_PERIODS}, "
          f"n={n}; SRM (N3) + worst-variant tunneling (N3b) -- the N8 "
          f"record path")
    u_rp = u_rec(S_FLOOR_NM, T_STAR_RECORD_NM, n)
    print(f"# record (unconstrained): s = {S_FLOOR_NM} nm, t* = "
          f"{T_STAR_RECORD_NM} nm ({T_STAR_RECORD_NM / D_ML_IR_NM:.2f} ML) -> "
          f"u* = {u_rp:.4e} J/m^3 = {orders_to_700(u_rp):.3f} orders")
    print(f"# N8 §7.5 3-ML granularity/continuity floor t = "
          f"{T_CONTINUITY_NM:.3f} nm -> u = "
          f"{u_rec(S_FLOOR_NM, T_CONTINUITY_NM, n):.4e} J/m^3 = "
          f"{orders_to_700(u_rec(S_FLOOR_NM, T_CONTINUITY_NM, n)):.3f} orders "
          f"(N8's own carried film systematic, for scale)")

    rows = []
    for rung in T_PERC_LADDER:
        tp = rung["t_nm"]
        t0 = time.time()
        print(f"\n[t_perc = {tp:g} nm] {rung['label']}")
        print(f"    {rung['status']}")

        # (1) constrained floor at the record gap
        u1 = u_rec(S_FLOOR_NM, tp, n)
        o1 = orders_to_700(u1)

        # (2) constrained global optimum over s >= 0.7 nm
        s_opt, u2, scan = S_FLOOR_NM, u1, []
        if s_scan:
            for s in (0.7, 0.85, 1.0, 1.3, 1.8, 2.5, 3.5, 5.0):
                # the constrained objective is u(s, max(t*(s), t_perc)):
                # below s_perc the film constraint binds, above it the
                # unconstrained optimum is already percolating
                t_use = max(t_rec(s, n), tp)
                val = u_rec(s, t_use, n)
                scan.append(dict(s_nm=s, t_nm=t_use, u_J_m3=val,
                                 constraint_binds=bool(t_use == tp)))
                if val > u2:
                    s_opt, u2 = s, val
            mono = all(scan[i]["u_J_m3"] > scan[i + 1]["u_J_m3"]
                       for i in range(len(scan) - 1))
            print(f"    s-scan monotone-decreasing in s: {mono} -> "
                  f"constrained global optimum at s = {s_opt:g} nm")

        # (3) the gap whose unconstrained optimum film percolates
        s_p, t_chk = s_percolating(tp, n)
        if s_p is None:
            u3 = o3 = None
        else:
            u3 = u_rec(s_p, tp, n)
            o3 = orders_to_700(u3)

        row = dict(t_perc_nm=tp, tag=rung["tag"], label=rung["label"],
                   source=rung["source"], status=rung["status"],
                   t_perc_in_ML=tp / D_ML_IR_NM,
                   u_at_record_gap=u1, orders_at_record_gap=o1,
                   d_orders_at_record_gap=o1 - ORDERS_RECORD,
                   u_ratio_to_record=u1 / u_rp,
                   s_constrained_opt_nm=s_opt,
                   u_constrained_opt=u2,
                   orders_constrained_opt=orders_to_700(u2),
                   s_perc_nm=s_p, t_star_at_s_perc=t_chk,
                   u_at_s_perc=u3, orders_at_s_perc=o3,
                   d_orders_at_s_perc=(None if o3 is None
                                       else o3 - ORDERS_RECORD),
                   s_scan=scan, wall_s=time.time() - t0)
        rows.append(row)
        print(f"    (1) u(0.7, {tp:g})   = {u1:.4e} J/m^3 = {o1:.3f} orders  "
              f"(x{u1 / u_rp:.4f} of record, {o1 - ORDERS_RECORD:+.3f} orders)")
        print(f"    (2) constrained global opt: s = {s_opt:g} nm, "
              f"u = {u2:.4e} J/m^3 = {orders_to_700(u2):.3f} orders")
        if u3 is not None:
            print(f"    (3) s_perc = {s_p:.3f} nm (t*(s_perc) = {t_chk:.3f} nm) "
                  f"-> u = {u3:.4e} J/m^3 = {o3:.3f} orders "
                  f"({o3 - ORDERS_RECORD:+.3f} orders)")

    print("\n--- ladder table "
          "(t_perc | u(0.7,t_perc) | orders | s_perc | u(s_perc,t_perc) | "
          "orders | d_orders) ---")
    hdr = (f"{'t_perc':>7} {'ML':>5} {'u(0.7,tp)':>11} {'ord':>7} "
           f"{'s_perc':>7} {'u(s_p,tp)':>11} {'ord':>7} {'dOrd@0.7':>9}")
    print(hdr)
    for r in rows:
        sp = "  --  " if r["s_perc_nm"] is None else f"{r['s_perc_nm']:6.3f}"
        up = "     --    " if r["u_at_s_perc"] is None else f"{r['u_at_s_perc']:11.4e}"
        op = "   --  " if r["orders_at_s_perc"] is None else f"{r['orders_at_s_perc']:7.3f}"
        print(f"{r['t_perc_nm']:7.2f} {r['t_perc_in_ML']:5.1f} "
              f"{r['u_at_record_gap']:11.4e} {r['orders_at_record_gap']:7.3f} "
              f"{sp} {up} {op} {r['d_orders_at_record_gap']:+9.3f}")

    out = dict(record=dict(s_nm=S_FLOOR_NM, t_star_nm=T_STAR_RECORD_NM,
                           u_J_m3=u_rp, orders=orders_to_700(u_rp),
                           t_star_in_ML=T_STAR_RECORD_NM / D_ML_IR_NM),
               n8_continuity_floor=dict(
                   t_nm=T_CONTINUITY_NM,
                   u_J_m3=u_rec(S_FLOOR_NM, T_CONTINUITY_NM, n),
                   orders=orders_to_700(u_rec(S_FLOOR_NM, T_CONTINUITY_NM, n))),
               rows=rows)
    if json_out is not None:
        json_out.update(ladder=out)
    return out


def buildable(n: int = N_QUAD, json_out=None):
    """The s = t = 5 nm buildable point (record convention: tun=None)."""
    print("\n=== buildable point (s = t = 5 nm, tun=None per N8 record()) ===")
    u0 = float(u_of(5.0, FAB_MIN_FEATURE_NM, tun=None, srm=True, n=n)[0])
    print(f"  u(5, 5)   = {u0:.4e} J/m^3 = {orders_to_700(u0):.3f} orders "
          f"(record {U_BUILDABLE_RECORD:.4e} / {ORDERS_BUILDABLE:.2f})")
    rows = []
    for rung in T_PERC_LADDER:
        tp = rung["t_nm"]
        binds = tp > FAB_MIN_FEATURE_NM
        if binds:
            u = float(u_of(5.0, tp, tun=None, srm=True, n=n)[0])
        else:
            u = u0
        rows.append(dict(t_perc_nm=tp, binds=bool(binds), u_J_m3=u,
                         orders=orders_to_700(u),
                         d_orders=orders_to_700(u) - orders_to_700(u0)))
        print(f"  t_perc = {tp:4.1f} nm: {'BINDS' if binds else 'slack'} -> "
              f"u = {u:.4e} J/m^3 = {orders_to_700(u):.3f} orders "
              f"({orders_to_700(u) - orders_to_700(u0):+.4f} orders)")
    out = dict(u_record_path=u0, orders_record_path=orders_to_700(u0),
               fab_min_feature_nm=FAB_MIN_FEATURE_NM, rungs=rows)
    if json_out is not None:
        json_out.update(buildable=out)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--ladder", action="store_true")
    ap.add_argument("--buildable", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--n", type=int, default=N_QUAD)
    ap.add_argument("--json", nargs="?", const=str(OUT_JSON), default=None)
    a = ap.parse_args()
    if not any((a.check, a.ladder, a.buildable, a.all)):
        a.all = True

    payload = {"spec": "TASK_QUEUE Q-31 — Altunin 2025 film-percolation "
                       "cross-check on the N8 volumetric floor",
               "run_date": "2026-08-26",
               "model": {"path": "N8 record path: u_of(s, t, tun='worst', "
                                 "srm=True) from scripts/t1_floor_volumetric.py",
                         "M_periods": M_PERIODS, "n_quad": a.n,
                         "d_monolayer_ir_nm": D_ML_IR_NM,
                         "u_star_record_J_m3": U_STAR_RECORD,
                         "orders_record": ORDERS_RECORD},
               "ladder_provenance": T_PERC_LADDER}

    if a.check or a.all:
        print("=== Q-31 pin battery ===")
        ok = check(a.n)
        payload["check_pass"] = bool(ok)
        print(f"\npins: {'PASS' if ok else 'FAIL'}")
        if not ok:
            print("refusing to report numbers")
            return 1
        if a.check and not a.all:
            return 0
    if a.ladder or a.all:
        ladder(a.n, payload)
    if a.buildable or a.all:
        buildable(a.n, payload)
    if a.json:
        p = Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(payload, indent=1, default=float) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
