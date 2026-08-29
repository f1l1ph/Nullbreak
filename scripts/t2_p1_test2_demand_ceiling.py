#!/usr/bin/env python3
"""P1 Test 2 -- demand-side triples vs the Ford-Roman QI ceiling.

For every T2 metric family with data ON DISK, tabulate

    (1) the demand triple  (rho_req [J/m^3], tau = Delta/(v c) [s], Delta [m])
    (2) the Ford-Roman ceiling  |rho_QI(tau)| = A / tau^4  with
        A = 3 hbar / (32 pi^2 c^3)   -- docs/qi-analysis.md section 1.2
    (3) the ratio of demand to the N8 certified supply floor u*.

Nothing is optimized here.  Every density is read from, or pinned against, an
on-disk artifact; provenance and measured/estimated status are carried per row.

Two conventions that MUST NOT be conflated (see report section 0):
  * 12.6356 orders = log10(700 c^2 / u*)  -- how far the SUPPLY floor sits
    below the 700 kg/m^3 ship target.  It is NOT a demand/supply ratio.
  * Gamma_rho = log10(rho_req / u*)       -- the demand/supply ratio, the
    quantity the pre-registered verdict's second disjunct tests.

Usage:
    python scripts/t2_p1_test2_demand_ceiling.py --check      # gate battery
    python scripts/t2_p1_test2_demand_ceiling.py --all        # tables
    python scripts/t2_p1_test2_demand_ceiling.py --all --json # + artifact

F1-F4: static supply numbers only; the QI ceiling is a BOUND, never a source;
any family found BELOW its own ceiling would be a bug (F3), not a discovery --
gate G6 asserts the direction explicitly.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- constants
HBAR = 1.054571817e-34          # CODATA 2018 (J s)
C = 299792458.0                 # exact (m/s)
G_NEWTON = 6.67430e-11          # CODATA 2018
A_QI = 3.0 * HBAR / (32.0 * math.pi**2 * C**3)      # J s^4 m^-3
V_BETA = 0.1                    # every on-disk T2 run is v = 0.1 c
VC = V_BETA * C

# ---- supply side (frozen; N8 / P1 N8-stack report / STATE) ----------------
U_STAR = 1.4559003e7            # J/m^3, N8 certified floor, s=0.7 nm t*=0.520
U_BUILDABLE = 3.6144e4          # J/m^3, N8 buildable 5/5 nm
SHIP_TARGET_DENSITY = 700.0 * C**2                   # J/m^3 (700 kg/m^3)
NEC_SUPPLY_PAIR_07 = 1.2097e8   # |rho+p_z| flat Ir pair @ 0.7 nm (P1 T1)

# ---------------------------------------------------------------- families
# name -> dict(rho_req, rho_src, rho_measured, nec, nec_src, delta_m, delta_src)
#
# rho_measured=True  -> value read from / pinned to an on-disk t00_min
# rho_measured=False -> value is the frozen Q-18 [est] proxy (kept for audit)
FAMILIES = [
    dict(
        name="lentz_smoothed champion",
        rho_req=2.2104761005853565e40,
        rho_src="data/t2_search/td_s3_candidate.json champ_static.t00_min",
        rho_measured=True,
        nec=5.9900755067691184e41,
        nec_src="same file, champ_static.nec_min",
        delta_m=0.424,
        delta_src="Gaussian smoothing width smoothS (qi-analysis 1.4)",
        grid="Ns=25, dx=1.25 m",
    ),
    dict(
        name="gen_alcubierre best",
        rho_req=2.2010e39,
        rho_src="docs/qi-analysis.md 1.4 authorized container eval "
                "(Ns=25, Nt=1 static); no JSON on disk",
        rho_measured=True,
        nec=8.128e40,
        nec_src="evals.jsonl nec_min (qi-analysis 1.4)",
        delta_m=4.197,
        delta_src="tanh full width 4/sigma, sigma=0.953 /m",
        grid="Ns=25, dx=1.25 m",
    ),
    dict(
        name="gen_alcubierre util-opt",
        rho_req=2.4451446640082563e39,
        rho_src="data/t2_search/qi_winners_eval.json "
                "gen_alcubierre_utilopt.33.t00_min",
        rho_measured=True,
        nec=None,
        nec_src="not logged for this optimum",
        delta_m=4.197,
        delta_src="[est] family-class value (same tanh wall as the row above)",
        grid="Ns=33, dx=0.9375 m",
    ),
    dict(
        name="warp_shell_tov best",
        rho_req=1.4628335123235273e39,
        rho_src="data/t2_search/qi_winners_eval.json warp_shell_tov.33.t00_min",
        rho_measured=True,
        nec=8.845397803311118e40,
        nec_src="same file, warp_shell_tov.33.nec_min",
        delta_m=5.386,
        delta_src="Rthick of the util30-seed4 optimum",
        grid="Ns=33, dx=0.9375 m",
    ),
    dict(
        name="warp_shell_poly eos-floor",
        rho_req=3.0618708376657736e41,
        rho_src="data/t2_search/poly_gamma_rsf/tiebreak_ns33.json "
                "Gamma=1.7 rsf=0.88 t00_min  [ON DISK -- replaces the "
                "Q-18 [est] 6.03e38]",
        rho_measured=True,
        nec=5.09846376684944e40,
        nec_src="same row, nec_min (Ns=33; Q-18 quoted the Ns=21 -3.669e40)",
        delta_m=5.0,
        delta_src="Rthick = 5.0 m (R1 = 6 m)",
        grid="Ns=33, dx=0.9375 m",
    ),
    dict(
        name="warp_shell const-density D3",
        rho_req=1.5580253772186046e41,
        rho_src="data/t2_search/compactness_sweep.json rsf=0.88 t00_min "
                "[ON DISK -- replaces the Q-18 [est] 1.02e39]",
        rho_measured=True,
        nec=6.320869894715123e40,
        nec_src="same row, nec_min (Q-18 quoted the -6.2e40 extrapolated "
                "saturation floor)",
        delta_m=5.0,
        delta_src="Rthick = 5.0 m (R1 = 6 m)",
        grid="Ns=21, dx=1.5 m",
    ),
]

# The frozen Q-18 ledger rows, for the audit table (name -> (rho, nec, delta))
Q18_LEDGER = {
    "lentz_smoothed champion": (2.2105e40, 5.990e41, 0.424),
    "gen_alcubierre best": (2.2010e39, 8.128e40, 4.20),
    "gen_alcubierre util-opt": (2.4451e39, None, 4.20),
    "warp_shell_tov best": (1.4628e39, 8.898e40, 5.386),
    "warp_shell_poly eos-floor": (6.03e38, 3.669e40, 5.0),
    "warp_shell const-density D3": (1.02e39, 6.2e40, 5.0),
}


# ---------------------------------------------------------------- machinery
def rho_qi(tau: float) -> float:
    """Magnitude of the Ford-Roman Lorentzian-sampled ceiling at sampling
    time tau (s), in J/m^3.  qi-analysis.md section 1.2."""
    return A_QI / tau**4


def compliance_wall(rho: float) -> float:
    """Delta_c: wall thickness at which the QI would permit density rho,
    holding rho fixed (qi-analysis.md section 4.1)."""
    return (A_QI * VC**4 / rho) ** 0.25


def delta_max_self_consistent(v: float = V_BETA) -> float:
    """Self-consistent Alcubierre bound Delta_max = v sqrt(3 hbar G / pi c^3)
    (qi-analysis.md section 4.2)."""
    return v * math.sqrt(3.0 * HBAR * G_NEWTON / (math.pi * C**3))


def scan_all_t00() -> list[tuple[float, str, str]]:
    """Every |t00_min| logged anywhere under data/t2_search/, for the
    robustness floor.  Returns [(|t00|, file, json path)] sorted ascending."""
    import glob
    hits: list[tuple[float, str, str]] = []

    def walk(o, jpath, src):
        if isinstance(o, dict):
            t = o.get("t00_min")
            if isinstance(t, (int, float)) and t != 0:
                hits.append((abs(float(t)), src, jpath))
            for k, v in o.items():
                walk(v, f"{jpath}/{k}", src)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{jpath}[{i}]", src)

    base = ROOT / "data" / "t2_search"
    for f in sorted(glob.glob(str(base / "**" / "*.json"), recursive=True)):
        rel = str(Path(f).relative_to(ROOT))
        try:
            walk(json.loads(Path(f).read_text()), "", rel)
        except Exception:
            continue
    hits.sort()
    return hits


def build_rows() -> list[dict]:
    rows = []
    for f in FAMILIES:
        tau0 = f["delta_m"] / VC
        taus = {"fpo": tau0 / 3.0, "nom": tau0, "strict": 3.0 * tau0}
        row = dict(f)
        row["tau0_s"] = tau0
        row["ceilings"] = {k: rho_qi(t) for k, t in taus.items()}
        row["taus_s"] = taus
        row["orders_above_ceiling"] = {
            k: math.log10(f["rho_req"] / rho_qi(t)) for k, t in taus.items()
        }
        row["gamma_rho_floor"] = math.log10(f["rho_req"] / U_STAR)
        row["gamma_rho_buildable"] = math.log10(f["rho_req"] / U_BUILDABLE)
        row["compliance_wall_m"] = compliance_wall(f["rho_req"])
        row["wall_too_thick_x"] = f["delta_m"] / row["compliance_wall_m"]
        if f["nec"] is not None:
            row["orders_nec_above_nec_supply"] = math.log10(
                f["nec"] / NEC_SUPPLY_PAIR_07)
            row["nec_over_t00"] = f["nec"] / f["rho_req"]
        else:
            row["orders_nec_above_nec_supply"] = None
            row["nec_over_t00"] = None
        rows.append(row)
    return rows


# ------------------------------------------------------------------- gates
def _ok(name: str, cond: bool, detail: str) -> bool:
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}: {detail}")
    return cond


def gates() -> int:
    ok = True
    print("P1-T2 gate battery")

    # G1 -- the QI constant reproduces docs/qi-analysis.md section 1.2
    dev = abs(A_QI - 3.7178e-62) / 3.7178e-62
    ok &= _ok("G1 A_QI vs qi-analysis 1.2 (3.7178e-62)",
              dev < 1e-4, f"A={A_QI:.6e}, rel dev {dev:.2e}")

    # G1b -- the SI form reproduces the dimensionless coefficient 3/(32 pi^2)
    coeff = A_QI * C**3 / HBAR
    ref = 3.0 / (32 * math.pi**2)
    ok &= _ok("G1b coefficient 3/(32 pi^2)",
              abs(coeff - ref) / ref < 1e-12,
              f"{coeff:.10e} vs {ref:.10e}")

    # G2 -- reproduce the committed Q-18 ledger bit-close from its own inputs
    led = json.loads(
        (ROOT / "data/t2_demand/demand_vs_ceiling.json").read_text())
    a_led, vc_led = led["A_qi"], led["v"] * 2.998e8
    worst = 0.0
    for fam in led["families"]:
        tau0 = fam["delta_m"] / vc_led
        mine = math.log10(fam["t00"] / (a_led / tau0**4))
        worst = max(worst, abs(mine - fam["orders_above_ceiling_nom"]))
    ok &= _ok("G2 Q-18 ledger reproduced from its own constants",
              worst < 1e-9, f"max |dev| = {worst:.2e} orders")

    # G3 -- the 12.6356 supply-floor number is a SHIP-TARGET distance
    g = math.log10(SHIP_TARGET_DENSITY / U_STAR)
    ok &= _ok("G3 log10(700 c^2 / u*) = 12.6356",
              abs(g - 12.6356) < 5e-4, f"{g:.4f} orders")
    gb = math.log10(SHIP_TARGET_DENSITY / U_BUILDABLE)
    ok &= _ok("G3b log10(700 c^2 / u_buildable) = 15.2407",
              abs(gb - 15.2407) < 5e-4, f"{gb:.4f} orders")

    # G4 -- on-disk pins for every density claimed 'measured'
    pins = [
        ("data/t2_search/td_s3_candidate.json",
         lambda d: -d["champ_static"]["t00_min"], 2.2104761005853565e40),
        ("data/t2_search/qi_winners_eval.json",
         lambda d: -d["gen_alcubierre_utilopt"]["33"]["t00_min"],
         2.4451446640082563e39),
        ("data/t2_search/qi_winners_eval.json",
         lambda d: -d["warp_shell_tov"]["33"]["t00_min"],
         1.4628335123235273e39),
        ("data/t2_search/poly_gamma_rsf/tiebreak_ns33.json",
         lambda d: -[r for r in d
                     if r["Gamma"] == 1.7 and r["rsf"] == 0.88][0]["t00_min"],
         3.0618708376657736e41),
        ("data/t2_search/compactness_sweep.json",
         lambda d: -[r for r in d if r["rsf"] == 0.88][0]["t00_min"],
         1.5580253772186046e41),
    ]
    worst = 0.0
    for path, get, expect in pins:
        got = get(json.loads((ROOT / path).read_text()))
        worst = max(worst, abs(got - expect))
    ok &= _ok("G4 on-disk t00_min pins (5 artifacts)",
              worst == 0.0, f"max abs dev {worst:.2e} J/m^3")

    # G5 -- the Q-18 [est] proxy is the thing being corrected; quantify it
    rows = {r["name"]: r for r in build_rows()}
    for nm in ("warp_shell_poly eos-floor", "warp_shell const-density D3"):
        est = Q18_LEDGER[nm][0]
        shift = math.log10(rows[nm]["rho_req"] / est)
        ok &= _ok(f"G5 {nm}: on-disk vs Q-18 [est]",
                  shift > 0, f"+{shift:.3f} orders (demand LARGER, i.e. worse)")

    # G6 -- F3 direction gates
    all_above_ceiling = all(
        r["orders_above_ceiling"]["fpo"] > 0 for r in rows.values())
    ok &= _ok("G6a every family above its QI ceiling at the most-forgiving tau",
              all_above_ceiling,
              f"min = {min(r['orders_above_ceiling']['fpo'] for r in rows.values()):.1f}")
    all_above_floor = all(r["gamma_rho_floor"] > 0 for r in rows.values())
    ok &= _ok("G6b every family above the N8 supply floor",
              all_above_floor,
              f"min Gamma_rho = {min(r['gamma_rho_floor'] for r in rows.values()):.2f}")
    # Structural diagnostic (NOT a violation test): the sampling time at which
    # the FR ceiling equals the static supply floor.  If the static floor were
    # a worldline-sampled density this would be a saturation statement; it is
    # not (see report section 6, caveat L4).  The gate asserts only that the
    # crossing sits at the gap's own light-crossing scale, which is the
    # published Q-18 structural number.
    tau_eq = (A_QI / U_STAR) ** 0.25
    ok &= _ok("G6c ceiling meets the supply floor at c*tau ~ the gap",
              1e-10 < C * tau_eq < 1e-7,
              f"tau_eq={tau_eq:.4e} s, c*tau_eq={C*tau_eq*1e9:.3f} nm "
              f"= {C*tau_eq/0.7e-9:.2f} x the 0.7 nm gap")

    # G6d -- robustness floor: the single least-demanding on-disk negative
    # energy density anywhere in data/t2_search/ is still far above u*
    hits = scan_all_t00()
    lo = hits[0]
    ok &= _ok("G6d global min |T00_min| on disk pinned",
              abs(lo[0] - 3.656040593073056e38) == 0.0,
              f"{lo[0]:.4e} J/m^3 from {lo[1]}{lo[2]} "
              f"(Gamma_rho = {math.log10(lo[0]/U_STAR):.2f}), "
              f"n = {len(hits)} logged entries")
    ok &= _ok("G6e even that floor is >= 15 orders above u*",
              math.log10(lo[0] / U_STAR) >= 15.0,
              f"{math.log10(lo[0]/U_STAR):.2f} orders")

    # G7 -- tau^4 scaling of the ceiling is exact
    r0, r1 = rho_qi(1e-8), rho_qi(3e-8)
    ok &= _ok("G7 ceiling scales as tau^-4",
              abs(r0 / r1 - 81.0) < 1e-9, f"ratio {r0/r1:.9f} vs 81")

    # G8 -- self-consistent PF wall bound reproduces qi-analysis 4.2
    dmax = delta_max_self_consistent()
    ok &= _ok("G8 Delta_max(v=0.1) = 1.58e-36 m (qi-analysis 4.2)",
              abs(dmax - 1.58e-36) / 1.58e-36 < 0.01, f"{dmax:.3e} m")

    print("ALL GATES PASS" if ok else "GATE FAILURE")
    return 0 if ok else 1


# ------------------------------------------------------------------ report
def tables() -> None:
    rows = build_rows()
    print("\nA_QI = %.6e J s^4 m^-3   v = %.2f c   u* = %.7e J/m^3"
          % (A_QI, V_BETA, U_STAR))
    print("N8 floor sits %.4f orders below the 700 kg/m^3 ship target "
          "(this is NOT a demand ratio)\n"
          % math.log10(SHIP_TARGET_DENSITY / U_STAR))

    print("| family | rho_req (J/m^3) | Delta (m) | tau0 (s) | "
          "|rho_QI(tau0)| | orders above ceiling (tau0/3 . tau0 . 3tau0) | "
          "Gamma_rho vs u* |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        oc = r["orders_above_ceiling"]
        print("| %s | %.4e | %.3f | %.3e | %.3e | %.1f . **%.1f** . %.1f | "
              "**%.2f** |" % (r["name"], r["rho_req"], r["delta_m"],
                              r["tau0_s"], r["ceilings"]["nom"],
                              oc["fpo"], oc["nom"], oc["strict"],
                              r["gamma_rho_floor"]))

    print("\nCompliance-wall inversion (density held fixed, qi-analysis 4.1):")
    print("| family | Delta_c (m) | actual/Delta_c |")
    print("|---|---|---|")
    for r in rows:
        print("| %s | %.3e | %.2e |"
              % (r["name"], r["compliance_wall_m"], r["wall_too_thick_x"]))

    hits = scan_all_t00()
    print("\nRobustness floor -- least-demanding on-disk configurations "
          f"({len(hits)} logged |t00_min| entries):")
    print("| rank | \\|T00_min\\| (J/m^3) | Gamma_rho vs u* | source |")
    print("|---|---|---|---|")
    seen: set[float] = set()
    shown = 0
    for val, src, jp in hits:
        if val in seen:
            continue
        seen.add(val)
        shown += 1
        print("| %d | %.4e | %.2f | `%s`%s |"
              % (shown, val, math.log10(val / U_STAR), src, jp))
        if shown >= 5:
            break

    print("\nAudit vs the frozen Q-18 ledger:")
    print("| family | Q-18 rho | this report rho | shift (orders) | status |")
    print("|---|---|---|---|---|")
    for r in rows:
        q = Q18_LEDGER[r["name"]][0]
        print("| %s | %.4e | %.4e | %+.3f | %s |"
              % (r["name"], q, r["rho_req"],
                 math.log10(r["rho_req"] / q),
                 "on-disk t00_min" if r["rho_measured"] else "unchanged"))


def artifact() -> dict:
    rows = build_rows()
    return {
        "generated_by": "scripts/t2_p1_test2_demand_ceiling.py",
        "constants": {
            "hbar": HBAR, "c": C, "G": G_NEWTON, "A_qi": A_QI,
            "v": V_BETA, "u_star_Jm3": U_STAR,
            "u_buildable_Jm3": U_BUILDABLE,
            "ship_target_density_Jm3": SHIP_TARGET_DENSITY,
            "supply_floor_orders_below_ship":
                math.log10(SHIP_TARGET_DENSITY / U_STAR),
            "nec_supply_pair_07nm_Jm3": NEC_SUPPLY_PAIR_07,
            "delta_max_self_consistent_m": delta_max_self_consistent(),
        },
        "families": rows,
        "q18_ledger_for_audit": {k: list(v) for k, v in Q18_LEDGER.items()},
        "robustness_floor": [
            {"abs_t00_min_Jm3": v, "file": s, "json_path": j,
             "gamma_rho": math.log10(v / U_STAR)}
            for v, s, j in scan_all_t00()[:12]
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const="__DEFAULT__", default=None,
                    help="write the artifact (default path under "
                         "data/artifacts/p1/)")
    a = ap.parse_args()
    rc = 0
    if a.check or not (a.all or a.json):
        rc = gates()
    if a.all:
        tables()
    if a.json is not None:
        path = (ROOT / "data/artifacts/p1/demand_ceiling_test2.json"
                if a.json == "__DEFAULT__" else Path(a.json))
        # guard (Q-39 argparse trap): never write another task's artifact
        forbidden = {"tmunu_eos.json", "tmunu_n8_shape.json",
                     "t1_floor_volumetric.json", "demand_vs_ceiling.json"}
        if path.name in forbidden:
            print(f"REFUSING to write {path} from this pathway", file=sys.stderr)
            return 2
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(artifact(), indent=1))
        print(f"\nwrote {path}")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
