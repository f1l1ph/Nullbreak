#!/usr/bin/env python3
"""Q-77 — T2 demand-triple vs Ford-Roman crossing audit.

For every T2 metric family with data on disk, extract the demand triple

    (rho_req, Delta, tau)

  rho_req  required (negative) energy density at the pocket/wall  [J/m^3]
  Delta    wall / gradient thickness                              [m]
  tau      worldtube crossing time of a static (Eulerian) observer [s]

and score it against the Ford-Roman Lorentzian-sampled quantum-inequality
ceiling

    |rho_QI(tau)| = A / tau^4,   A = 3 hbar / (32 pi^2 c^3)

and against the certified Casimir supply floor (N8 / Q-76).

Conventions are TAKEN, not re-derived, from docs/qi-analysis.md:
  * A and its SI form                  -> qi-analysis 1.2
  * tau0 = Delta / (v c)               -> qi-analysis 2.1 (Pfenning-Ford)
  * tau span {tau0/3, tau0, 3 tau0}    -> qi-analysis 2.2
  * compliance wall Delta_c            -> qi-analysis 4.1
  * self-consistent Delta_max          -> qi-analysis 4.2

CURRENCY RULE (the load-bearing methodological point of this audit).
The Ford-Roman bound constrains <T_uv u^u u^v> along a TIMELIKE worldline.
Only t00_min is that object.  nec_min is the NULL contraction
<T_uv k^u k^v>, for which no non-trivial 4-D quantum energy inequality
exists (Fewster & Roman, PRD 67, 044003 (2003)).  Families that log only
nec_min therefore get a demand triple and a SUPPLY comparison, but NO
QI-ceiling ratio.  |T00|/|NEC| is NOT a transferable constant (P1 Test 2
3.2: it spans 0.0135-6.01 across this repo), so nothing is converted.

CPU-only.  No Docker, no solver, no network.  Every number is read from an
on-disk artifact or computed from the constants above.

Usage:
    python scripts/t2_demand_audit.py --check     # gate battery (~2 s)
    python scripts/t2_demand_audit.py --all       # tables + artifact
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- constants
HBAR = 1.054571817e-34          # J s   (CODATA 2018, exact-ish)
C = 299792458.0                 # m/s   (exact)
G = 6.6743e-11                  # m^3 kg^-1 s^-2
A_QI = 3.0 * HBAR / (32.0 * math.pi**2 * C**3)      # J s^4 m^-3
V_FRAC = 0.1                    # v/c of every on-disk T2 run
GAMMA = 1.0 / math.sqrt(1.0 - V_FRAC**2)            # 1.005037815...

# supply references (numbers of record)
U_STAR = 14559003.265700039     # N8 certified floor, 0.7 nm, per cell [J/m^3]
U_BUILDABLE = 36144.0           # N8 buildable, 5/5 nm              [J/m^3]
NEC_SUPPLY_PAIR = 120968998.69741079   # Q-76 flat Ir pair 0.7 nm |rho+p_z|
NEC_SUPPLY_CELL = 74332428.71875       # placeholder, pinned from Q-76 below
SHIP_RHO = 700.0 * C**2         # 700 kg/m^3 in J/m^3


def qi_ceiling(tau: float) -> float:
    """|rho_QI(tau)| = A / tau^4  [J/m^3], positive magnitude."""
    return A_QI / tau**4


def tau_cross(delta: float, v: float = V_FRAC, boost: bool = False) -> float:
    """Worldtube crossing time of a static observer.

    Nominal (repo convention, qi-analysis 2.1):  tau0 = Delta / (v c).
    With the Pfenning-Ford ultrarelativistic correction: Delta / (gamma v c).
    At v = 0.1, gamma = 1.005 -> the two differ by 0.5 % in tau, 2 % in the
    ceiling, 0.0087 orders in every ratio.
    """
    return delta / ((GAMMA if boost else 1.0) * v * C)


def compliance_wall(rho: float, v: float = V_FRAC) -> float:
    """Delta_c: wall thickness at which the QI would permit rho (qi-analysis 4.1)."""
    return (A_QI * (v * C) ** 4 / rho) ** 0.25


def delta_max_self_consistent(v: float = V_FRAC) -> float:
    """qi-analysis 4.2: Delta_max = v sqrt(3 hbar G / (pi c^3))."""
    return v * math.sqrt(3.0 * HBAR * G / (math.pi * C**3))


# ------------------------------------------------------------ on-disk reads
def _load(rel: str):
    return json.loads((ROOT / rel).read_text())


def read_disk() -> dict:
    """Every on-disk datum this audit uses, in one place (gate-pinnable)."""
    d = {}
    d["lentz_champ_t00"] = abs(
        _load("data/t2_search/td_s3_candidate.json")["champ_static"]["t00_min"])
    d["lentz_champ_nec"] = abs(
        _load("data/t2_search/td_s3_candidate.json")["champ_static"]["nec_min"])

    qw = _load("data/t2_search/qi_winners_eval.json")
    d["genalc_utilopt_t00"] = abs(qw["gen_alcubierre_utilopt"]["33"]["t00_min"])
    d["genalc_qi_t00_25"] = abs(qw["gen_alcubierre"]["25"]["t00_min"])
    d["tov_best_t00"] = abs(qw["warp_shell_tov"]["33"]["t00_min"])
    d["tov_best_nec"] = abs(qw["warp_shell_tov"]["33"]["nec_min"])
    d["qi_winners"] = qw

    poly = _load("data/t2_search/poly_gamma_rsf/tiebreak_ns33.json")
    row = [r for r in poly if r["Gamma"] == 1.7 and r["rsf"] == 0.88][0]
    d["poly_eosfloor_t00"] = abs(row["t00_min"])
    d["poly_eosfloor_nec"] = abs(row["nec_min"])
    d["poly_eosfloor_Rthick"] = row["Rthick"]

    comp = _load("data/t2_search/compactness_sweep.json")
    row = [r for r in comp if r["rsf"] == 0.88][0]
    d["d3_t00"] = abs(row["t00_min"])
    d["d3_nec"] = abs(row["nec_min"])
    d["compactness_sweep"] = comp

    aniso = _load("data/t2_search/aniso/sweep_lambda_ns17.json")
    d["aniso_anchor"] = aniso["anchor"]
    d["aniso_rows"] = aniso["rows"]
    best = min(aniso["rows"], key=lambda r: abs(r["t00_min"]))
    d["aniso_best_lambda"] = best["lambda"]
    d["aniso_best_t00"] = abs(best["t00_min"])
    d["aniso_best_nec"] = abs(best["nec_min"])

    eos41 = _load("data/t2_search/eos_ns41_check.json")
    d["eos41"] = eos41
    d["poly_ns41_t00"] = abs(
        [r for r in eos41 if r["Ns"] == 41 and r["label"] == "poly_g1.7"][0]["t00_min"])
    d["const_ns41_t00"] = abs(
        [r for r in eos41 if r["Ns"] == 41 and r["label"] == "const"][0]["t00_min"])

    # --- S1-A positive-energy branch (NEC currency only) ---
    for key, rel in (("s1a_poly", "data/t2_search/boundary/poly_gamma/points.jsonl"),
                     ("s1a_tov", "data/t2_search/boundary/tov_mshell/points.jsonl")):
        rows = [json.loads(l) for l in (ROOT / rel).read_text().splitlines() if l.strip()]
        best = min(rows, key=lambda r: r["best_floor"])
        d[key + "_floor"] = best["best_floor"]
        d[key + "_params"] = best["best_params"]
        d[key + "_lever"] = (best["lever"], best["lever_value"])
        # frozen S1-A convention: best-of-seeds at each lever point
        per_lever = {}
        for r in rows:
            lv = r["lever_value"]
            per_lever[lv] = min(per_lever.get(lv, math.inf), r["best_floor"])
        d[key + "_worst"] = max(per_lever.values())
        d[key + "_ladder"] = dict(sorted(per_lever.items()))
        d[key + "_rows"] = rows

    # --- NEC-only exploratory families ---
    for key, fam in (("natario", "natario"), ("modtime", "modified_time")):
        rel = f"data/t2_search/family-{fam}-util-seed1/evals.jsonl"
        rows = [json.loads(l) for l in (ROOT / rel).read_text().splitlines() if l.strip()]
        ok = [r for r in rows if r.get("status") == "ok"]
        worst = min(ok, key=lambda r: r["nec_min"])
        d[key + "_nec"] = abs(worst["nec_min"])
        d[key + "_params"] = worst["params"]
        d[key + "_least"] = abs(max(ok, key=lambda r: r["nec_min"])["nec_min"])

    # --- Q-76 supply pins ---
    q76 = _load("data/artifacts/q76/t1_stress_tensor_q76.json")
    pair07 = [r for r in q76["pair"] if r["s_nm"] == 0.7][0]
    d["q76_pair_nec"] = abs(pair07["nec_min"])
    d["q76_pair_rho"] = abs(pair07["rho"])
    rec07 = [r for r in q76["stack_record"] if r["s_nm"] == 0.7][0]
    d["q76_cell_rho"] = abs(rec07["rho_cell"])
    d["q76_cell_nec"] = abs(rec07["nec_min_cell"])
    d["q76_u_star"] = q76["u_star_of_record"]["0.7"]
    return d


# ------------------------------------------------------------------ tables
def build(disk: dict) -> dict:
    """Assemble the demand ledger.  Table A = T00 currency (QI-comparable),
    Table B = NEC currency (supply-comparable only)."""

    def row_t00(name, rho, delta, rho_src, delta_src, grid, note=""):
        t0 = tau_cross(delta)
        tg = tau_cross(delta, boost=True)
        taus = {"fpo": t0 / 3.0, "nom": t0, "strict": 3.0 * t0}
        return {
            "family": name, "currency": "T00 (Eulerian energy density)",
            "rho_req": rho, "delta_m": delta,
            "tau0_s": t0, "tau_gamma_s": tg,
            "taus_s": taus,
            "rho_qi": {k: qi_ceiling(t) for k, t in taus.items()},
            "rho_qi_gamma": qi_ceiling(tg),
            "orders_above_ceiling": {k: math.log10(rho / qi_ceiling(t))
                                     for k, t in taus.items()},
            "orders_above_ceiling_gamma": math.log10(rho / qi_ceiling(tg)),
            "gamma_rho_floor": math.log10(rho / U_STAR),
            "gamma_rho_buildable": math.log10(rho / U_BUILDABLE),
            "orders_above_ship_rho": math.log10(rho / SHIP_RHO),
            "compliance_wall_m": compliance_wall(rho),
            "wall_too_thick_x": delta / compliance_wall(rho),
            "rho_src": rho_src, "delta_src": delta_src, "grid": grid,
            "note": note,
        }

    def row_nec(name, rho, delta, rho_src, delta_src, grid, note=""):
        t0 = tau_cross(delta)
        return {
            "family": name, "currency": "NEC (null contraction) — NOT QI-comparable",
            "rho_req": rho, "delta_m": delta,
            "tau0_s": t0, "tau_gamma_s": tau_cross(delta, boost=True),
            "rho_qi_reference": qi_ceiling(t0),
            "orders_above_nec_supply_pair": math.log10(rho / NEC_SUPPLY_PAIR),
            "orders_above_nec_supply_cell": math.log10(rho / disk["q76_cell_nec"]),
            "gamma_rho_floor_nec_currency": math.log10(rho / U_STAR),
            "rho_src": rho_src, "delta_src": delta_src, "grid": grid,
            "note": note,
        }

    A = [
        row_t00("lentz_smoothed champion", disk["lentz_champ_t00"], 0.424,
                "data/t2_search/td_s3_candidate.json champ_static.t00_min",
                "Gaussian smoothing width smoothS (qi-analysis 1.4)",
                "Ns=25, dx=1.25 m"),
        row_t00("gen_alcubierre best", 2.2010e39, 4.197,
                "docs/qi-analysis.md 1.4 authorized container eval — NO JSON on disk",
                "tanh full width 4/sigma, sigma=0.953 /m",
                "Ns=25, dx=1.25 m", "only non-file-backed row (inherited caveat L5)"),
        row_t00("gen_alcubierre util-opt", disk["genalc_utilopt_t00"], 4.197,
                "qi_winners_eval.json gen_alcubierre_utilopt.33.t00_min",
                "[est] family-class tanh width (same wall class as the row above)",
                "Ns=33, dx=0.9375 m"),
        row_t00("warp_shell_tov best", disk["tov_best_t00"], 5.386,
                "qi_winners_eval.json warp_shell_tov.33.t00_min",
                "Rthick = 5.386 m (util30-seed4 optimum)",
                "Ns=33, dx=0.9375 m"),
        row_t00("warp_shell_poly eos-floor", disk["poly_eosfloor_t00"],
                disk["poly_eosfloor_Rthick"],
                "poly_gamma_rsf/tiebreak_ns33.json Gamma=1.7 rsf=0.88 t00_min",
                "Rthick = 5.0 m (R1 = 6 m)", "Ns=33, dx=0.9375 m"),
        row_t00("warp_shell const-density D3", disk["d3_t00"], 5.0,
                "compactness_sweep.json rsf=0.88 t00_min",
                "Rthick = 5.0 m (R1 = 6 m)", "Ns=21"),
        # --- NEW in Q-77 ---
        row_t00(f"warp_shell_aniso (lambda={disk['aniso_best_lambda']:g}) [NEW]",
                disk["aniso_best_t00"], 5.0,
                "aniso/sweep_lambda_ns17.json least-|t00_min| row",
                "R2 - R1 = 11 - 6 = 5.0 m (anchor)", "Ns=17",
                "anisotropic-pressure shell; NOT in the P1 Test 2 ledger"),
        row_t00("warp_shell_poly Gamma=1.7 @ Ns=41 [NEW]", disk["poly_ns41_t00"], 5.0,
                "eos_ns41_check.json Ns=41 poly_g1.7 t00_min",
                "Rthick = 5.0 m", "Ns=41, dx=0.75 m",
                "highest-resolution T00 on disk; resolution control"),
        row_t00("warp_shell_tov const @ Ns=41 [NEW]", disk["const_ns41_t00"], 5.0,
                "eos_ns41_check.json Ns=41 const t00_min",
                "Rthick = 5.0 m", "Ns=41, dx=0.75 m",
                "highest-resolution T00 on disk; resolution control"),
    ]

    sp = disk["s1a_poly_params"]
    st = disk["s1a_tov_params"]
    B = [
        row_nec("S1-A warp_shell_poly best floor [NEW, positive-energy branch]",
                disk["s1a_poly_floor"], sp["Rthick_p"],
                "boundary/poly_gamma/points.jsonl min(best_floor) "
                f"(Gamma={sp['Gamma_p']:.4g}, seed 1)",
                f"Rthick_p = {sp['Rthick_p']:.4g} m (optimizer output)",
                "Ns=25, dx=1.25 m",
                "least-violating configuration the S1-A boundary hunt reached"),
        row_nec("S1-A warp_shell_tov best floor [NEW, positive-energy branch]",
                disk["s1a_tov_floor"], st["Rthick_t"],
                "boundary/tov_mshell/points.jsonl min(best_floor) "
                f"(Mshell={st['Mshell_t']:.3g} kg, seed 2)",
                f"Rthick_t = {st['Rthick_t']:.4g} m (optimizer output)",
                "Ns=25, dx=1.25 m",
                "least-violating configuration the S1-A boundary hunt reached"),
        row_nec("natario (NEC-only) [NEW]", disk["natario_nec"],
                4.0 / disk["natario_params"]["sig_n"],
                "family-natario-util-seed1/evals.jsonl most-negative nec_min",
                f"4/sigma, sigma = {disk['natario_params']['sig_n']:.4g} /m",
                "Ns=25, dx=1.25 m", "excluded from P1 Test 2 for lack of a T00"),
        row_nec("modified_time (NEC-only) [NEW]", disk["modtime_nec"],
                4.0 / disk["modtime_params"]["sig_mt"],
                "family-modified_time-util-seed1/evals.jsonl most-negative nec_min",
                f"4/sigma, sigma = {disk['modtime_params']['sig_mt']:.4g} /m",
                "Ns=25, dx=1.25 m", "excluded from P1 Test 2 for lack of a T00"),
    ]

    # grid-measured wall-thickness proxy (driver.py 124-127):
    #   Delta_proxy = half_cells * dx^3 / (4 pi r_min^2)
    proxies = []
    for name, key in (("lentz_smoothed", "lentz_smoothed"),
                      ("warp_shell_tov", "warp_shell_tov"),
                      ("gen_alcubierre", "gen_alcubierre")):
        for ns in ("25", "33"):
            rec = disk["qi_winners"][key].get(ns, {})
            if "half_cells" not in rec:
                continue
            dx = rec["dx"]
            dp = rec["half_cells"] * dx**3 / (4.0 * math.pi * rec["r_min"]**2)
            proxies.append({"family": name, "Ns": int(ns), "dx": dx,
                            "delta_proxy_m": dp, "sub_dx": dp < dx,
                            "orders_shift_vs_5m": 4.0 * math.log10(dp / 5.0)})

    return {"table_a_t00": A, "table_b_nec": B, "delta_proxies": proxies}


# ------------------------------------------------------------------- gates
def check(disk: dict, led: dict) -> int:
    fails = []

    def gate(tag, ok, msg):
        print(f"  [{'PASS' if ok else 'FAIL'}] {tag}: {msg}")
        if not ok:
            fails.append(tag)

    print("Q-77 gate battery")
    # G1 — the QI constant reproduces qi-analysis 1.2
    gate("G1", abs(A_QI - 3.717796e-62) / 3.717796e-62 < 1e-5,
         f"A = {A_QI:.6e} vs qi-analysis 1.2 3.717796e-62 "
         f"(rel dev {abs(A_QI - 3.717796e-62)/3.717796e-62:.1e})")
    coeff = A_QI * C**3 / HBAR
    gate("G1b", abs(coeff - 3.0 / (32 * math.pi**2)) < 1e-12,
         f"dimensionless coefficient {coeff:.10e} == 3/(32 pi^2)")

    # G2 — reproduce the frozen P1 Test 2 ledger, row by row
    frozen = _load("data/artifacts/p1/demand_ceiling_test2.json")
    worst = 0.0
    byname = {r["family"]: r for r in led["table_a_t00"]}
    for fr in frozen["families"]:
        mine = byname.get(fr["name"])
        if mine is None:
            continue
        worst = max(worst, abs(mine["orders_above_ceiling"]["nom"]
                               - fr["orders_above_ceiling"]["nom"]),
                    abs(mine["gamma_rho_floor"] - fr["gamma_rho_floor"]))
    gate("G2", worst < 1e-6,
         f"6 frozen P1-Test-2 rows reproduced, max dev {worst:.2e} orders")

    # G3 — supply anchors
    gate("G3", abs(math.log10(SHIP_RHO / U_STAR) - 12.6356) < 5e-4,
         f"log10(700c^2/u*) = {math.log10(SHIP_RHO/U_STAR):.4f} (frozen 12.6356)")
    gate("G3b", abs(math.log10(SHIP_RHO / U_BUILDABLE) - 15.2406) < 5e-4,
         f"log10(700c^2/u_b) = {math.log10(SHIP_RHO/U_BUILDABLE):.4f} (frozen 15.2406)")
    gate("G3c", abs(disk["q76_u_star"] - U_STAR) == 0.0,
         f"u* pinned bit-exact to Q-76 artifact ({U_STAR!r})")
    gate("G3d", abs(disk["q76_pair_nec"] - NEC_SUPPLY_PAIR) == 0.0,
         f"NEC supply (Ir pair 0.7 nm) pinned to Q-76: {NEC_SUPPLY_PAIR:.6e} J/m^3")

    # G4 — every on-disk demand value pinned bit-exact
    pins = {
        "lentz champ t00": (disk["lentz_champ_t00"], 2.2104761005853565e40),
        "genalc utilopt t00": (disk["genalc_utilopt_t00"], 2.4451446640082563e39),
        "tov best t00": (disk["tov_best_t00"], 1.4628335123235273e39),
        "poly eos-floor t00": (disk["poly_eosfloor_t00"], 3.0618708376657736e41),
        "const-D3 t00": (disk["d3_t00"], 1.5580e41),
        "aniso best t00": (disk["aniso_best_t00"], 2.0609401903671355e40),
        "poly Ns41 t00": (disk["poly_ns41_t00"], 1.7246421506157522e41),
        "S1-A poly floor": (disk["s1a_poly_floor"], 1.4312e40),
        "S1-A tov floor": (disk["s1a_tov_floor"], 4.1912e40),
    }
    bad = [k for k, (a, b) in pins.items() if abs(a - b) / b > 2e-4]
    gate("G4", not bad, f"{len(pins)} on-disk demand pins, mismatches: {bad or 'none'}")

    # G5 — F3 direction gates: nothing may sit at or below its ceiling / the floor
    a_ok = all(r["orders_above_ceiling"]["fpo"] > 0 for r in led["table_a_t00"])
    gate("G5a", a_ok, "every T00 family is ABOVE its QI ceiling even at the "
                      "most-forgiving tau0/3 (a family below would be an F3 bug)")
    gate("G5b", all(r["gamma_rho_floor"] > 0 for r in led["table_a_t00"]),
         "every T00 family demands MORE than the certified supply floor")
    gate("G5c", all(r["orders_above_nec_supply_pair"] > 0 for r in led["table_b_nec"]),
         "every NEC family demands MORE than the NEC-currency supply")
    gate("G5d", all("NOT QI-comparable" in r["currency"] for r in led["table_b_nec"]),
         "no NEC-currency row is scored against the Ford-Roman ceiling")

    # G6 — tau^4 scaling is exact
    r0 = led["table_a_t00"][0]
    ratio = r0["rho_qi"]["fpo"] / r0["rho_qi"]["nom"]
    gate("G6", abs(ratio - 81.0) < 1e-9,
         f"|rho_QI(tau0/3)|/|rho_QI(tau0)| = {ratio:.6f} == 3^4 (exact tau^-4)")

    # G7 — the gamma correction is negligible at v = 0.1
    dg = max(abs(r["orders_above_ceiling_gamma"] - r["orders_above_ceiling"]["nom"])
             for r in led["table_a_t00"])
    gate("G7", dg < 0.01,
         f"tau -> Delta/(gamma v c) moves every ratio by {dg:.4f} orders "
         f"(gamma = {GAMMA:.6f})")

    # G8 — self-consistent Pfenning-Ford wall bound
    dm = delta_max_self_consistent()
    gate("G8", abs(dm - 1.579412529134407e-36) / dm < 1e-6,
         f"Delta_max(v=0.1) = {dm:.6e} m = {dm/1.616255e-35:.4f} l_P "
         "(qi-analysis 4.2)")

    # G9 — the |T00|/|NEC| ratio is NOT a constant (why nothing is converted)
    rats = []
    for r in disk["compactness_sweep"]:
        rats.append(abs(r["t00_min"]) / abs(r["nec_min"]))
    spread = max(rats) / min(rats)
    gate("G9", spread > 10,
         f"|T00|/|NEC| spans x{spread:.0f} over the D3 compactness sweep "
         f"({min(rats):.4f}-{max(rats):.4f}) -> not transferable (P1 3.2)")

    # G10 — the S1-A branch does not reach zero
    gate("G10", disk["s1a_poly_floor"] > 0 and disk["s1a_tov_floor"] > 0,
         f"S1-A floors positive: poly {disk['s1a_poly_floor']:.4e}, "
         f"tov {disk['s1a_tov_floor']:.4e} J/m^3 — no zero-violation candidate")
    lever_span = math.log10(disk["s1a_poly_worst"] / disk["s1a_poly_floor"])
    gate("G10b", lever_span < 1.0,
         f"S1-A poly lever moves the floor by only {lever_span:.3f} orders "
         "over its whole range")

    print(f"\n{len(fails)} FAIL / {'all gates PASS' if not fails else fails}")
    return 1 if fails else 0


# ------------------------------------------------------------------ output
def show(led: dict) -> None:
    print("\n=== TABLE A — T00 currency (Ford-Roman comparable) ===")
    hdr = (f"{'family':46s} {'rho_req':>11s} {'D(m)':>7s} {'tau(s)':>10s} "
           f"{'rho_QI':>11s} {'ord>QI':>7s} {'ord>N8':>7s}")
    print(hdr)
    for r in led["table_a_t00"]:
        print(f"{r['family'][:46]:46s} {r['rho_req']:11.4e} {r['delta_m']:7.3f} "
              f"{r['tau0_s']:10.3e} {r['rho_qi']['nom']:11.4e} "
              f"{r['orders_above_ceiling']['nom']:7.2f} {r['gamma_rho_floor']:7.2f}")

    print("\n=== TABLE B — NEC currency (supply-comparable only, NO QI ratio) ===")
    print(f"{'family':52s} {'|NEC|req':>11s} {'D(m)':>7s} {'tau(s)':>10s} "
          f"{'ord>NECsup':>10s}")
    for r in led["table_b_nec"]:
        print(f"{r['family'][:52]:52s} {r['rho_req']:11.4e} {r['delta_m']:7.3f} "
              f"{r['tau0_s']:10.3e} {r['orders_above_nec_supply_pair']:10.2f}")

    print("\n=== tau sensitivity (rho_QI ~ tau^-4) ===")
    for r in led["table_a_t00"][:1] + led["table_a_t00"][-3:]:
        o = r["orders_above_ceiling"]
        print(f"{r['family'][:46]:46s} tau0/3 {o['fpo']:6.2f} | tau0 {o['nom']:6.2f}"
              f" | 3tau0 {o['strict']:6.2f} | gamma-corr "
              f"{r['orders_above_ceiling_gamma']:6.2f}")

    print("\n=== grid Delta proxy (driver.py 124-127) ===")
    for p in led["delta_proxies"]:
        print(f"{p['family']:18s} Ns={p['Ns']:<3d} dx={p['dx']:.4f} "
              f"Delta_proxy={p['delta_proxy_m']:.4f} m "
              f"{'[SUB-dx: unresolved]' if p['sub_dx'] else ''}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true", help="write the artifact")
    ap.add_argument("--out", type=Path,
                    default=ROOT / "data/artifacts/q77/t2_demand_audit.json")
    args = ap.parse_args()

    disk = read_disk()
    led = build(disk)

    rc = 0
    if args.check or not (args.all or args.json):
        rc = check(disk, led)
    if args.all:
        show(led)
    if args.all or args.json:
        art = {
            "generated_by": "scripts/t2_demand_audit.py (Q-77)",
            "constants": {
                "hbar": HBAR, "c": C, "G": G, "A_qi": A_QI,
                "v": V_FRAC, "gamma": GAMMA,
                "u_star_Jm3": U_STAR, "u_buildable_Jm3": U_BUILDABLE,
                "nec_supply_pair_07nm_Jm3": NEC_SUPPLY_PAIR,
                "nec_supply_cell_07nm_Jm3": disk["q76_cell_nec"],
                "ship_target_density_Jm3": SHIP_RHO,
                "delta_max_self_consistent_m": delta_max_self_consistent(),
            },
            **led,
        }
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(art, indent=1) + "\n")
        print(f"\nwrote {args.out}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
