#!/usr/bin/env python3
"""Q-108 / P1 Test 2 (consolidation) -- demand vs the Ford-Roman ceiling for
ALL T2 families: the six on-disk repo families (Q-77) AND the six published
literature soliton rows (Q-104), on one axis, with one tau convention.

THIS IS CONSOLIDATION, NOT DISCOVERY.  Every density here already exists in a
committed artifact:

  * repo families      data/artifacts/p1/demand_ceiling_test2.json   (Q-77)
  * literature rows    data/artifacts/p1/soliton_demand_audit.json   (Q-104)
  * robustness floor   scanned live from data/t2_search/**.json via the Q-77
                       scanner (imported, not re-implemented)

What is new is only the JOIN: both sets re-expressed in the SAME two sampling
conventions so the margins are directly comparable.

  primary    tau_v = Delta / (v c),  v = 0.1  -- the Q-77 convention (wall
             transit time at the repo's uniform search speed)
  secondary  tau_c = Delta / c                -- the Q-104 convention
             (light-crossing of the wall); reproduces Q-104 exactly

  ceiling    |rho_QI(tau)| = A / tau^4,  A = 3 hbar / (32 pi^2 c^3)
                                           = 3.717796e-62 J s^4 m^-3
             docs/qi-analysis.md section 1.2 -- FROZEN, not re-derived here
  margin_ceiling = log10( rho_req / (A/tau^4) )   "orders above ceiling"
  margin_supply  = Gamma_rho = log10( rho_req / u* ),  u* = 1.4559003e7 J/m^3

Two conventions that MUST NOT be conflated (Q-77 section 0):
  12.6356 orders = log10(700 c^2 / u*) is a SUPPLY-vs-ship-target distance.
  Gamma_rho      = log10(rho_req / u*)  is the demand/supply ratio.

S1-B `vdb_pocket` has never run (data/t2_search/demand/ does not exist); its
row is emitted as NOT AVAILABLE with no number.  That is a graceful halt for
one row only -- the script still exits 0.

F1-F4: no energy source is claimed; the QI ceiling is a BOUND.  Per the frozen
record a ~70-order EXCESS over the ceiling is the EXPECTED result and is
reported as such.  A QI-*compliance* finding at metre scale, or Gamma_rho <
15.00, would be an F3 bug / freeze condition -- gates G8a/G8b assert the
direction explicitly.  Positive-energy literature rows carry qi_bounded=false:
the Ford-Roman bound constrains NEGATIVE energy only, so for those rows
|rho_QI(tau)| is a reference scale, never a violation (Q-104).

Usage:
    python scripts/t2_demand_ceiling_all_families.py            # gates+table
    python scripts/t2_demand_ceiling_all_families.py --no-plot  # skip PNG
CPU-only, numpy + matplotlib(Agg), no Docker, < 1 min.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "data" / "artifacts" / "p1"
Q77_JSON = ART / "demand_ceiling_test2.json"
Q104_JSON = ART / "soliton_demand_audit.json"
OUT_JSON = ART / "demand_ceiling_all_families.json"
OUT_PNG = ART / "demand_ceiling_all_families.png"

# ------------------------------------------------------------------ frozen
HBAR = 1.054571817e-34          # CODATA 2018
C = 299792458.0                 # exact
A_QI = 3.0 * HBAR / (32.0 * math.pi**2 * C**3)   # docs/qi-analysis.md 1.2
A_QI_DOC = 3.717796e-62         # as printed in qi-analysis.md 1.2 / brief
V_BETA = 0.1                    # Q-77: every on-disk T2 run is v = 0.1 c
VC = V_BETA * C
U_STAR = 1.4559003e7            # N8 certified supply floor, J/m^3
SHIP_TARGET = 700.0 * C**2      # J/m^3
GAMMA_SHIP = 12.6356            # log10(700 c^2 / u*)  -- FROZEN, not a ratio
GAMMA_FREEZE = 15.00            # Gamma_rho below this => F3 freeze condition

# Frozen Q-77 table as quoted in the Q-108 brief / STATE (gate reference).
# name -> (rho_req, tau0, orders_above_ceiling_at_tau0, gamma_rho)
Q77_FROZEN = {
    "lentz_smoothed champion":    (2.2105e40, 1.414e-8, 70.4, 33.18),
    "gen_alcubierre best":        (2.2010e39, 1.400e-7, 73.4, 32.18),
    "gen_alcubierre util-opt":    (2.4451e39, 1.400e-7, 73.4, 32.23),
    "warp_shell_tov best":        (1.4628e39, 1.797e-7, 73.6, 32.00),
    "warp_shell_poly eos-floor":  (3.0619e41, 1.668e-7, 75.8, 34.32),
    "warp_shell const-density D3": (1.5580e41, 1.668e-7, 75.5, 34.03),
}
Q77_RHO_QI_LENTZ = 9.291909e-31     # |rho_QI(tau0)| for the lentz champion
Q77_FLOOR_GAMMA = 31.40             # least-demanding of 119 logged t00_min
Q104_ALC_LO, Q104_ALC_HI = 73.1, 73.3   # Alcubierre control, tau_R convention


def rho_qi(tau):
    """|rho_QI(tau)| = A / tau^4  (J/m^3).  A BOUND, never a source."""
    return A_QI / np.asarray(tau, dtype=float) ** 4


# ------------------------------------------------------------------- loads
def load_q77():
    d = json.loads(Q77_JSON.read_text())
    rows = []
    for f in d["families"]:
        rows.append(dict(
            name=f["name"], group="repo (on-disk T2 search)",
            rho_req=f["rho_req"], delta_m=f["delta_m"],
            v_published=V_BETA,
            qi_bounded=True,          # every repo row has a measured T00 < 0
            positive_energy_claim=False,
            source=f"{Q77_JSON.relative_to(ROOT)} :: families[{f['name']}]",
            rho_src=f["rho_src"], delta_src=f["delta_src"],
            grid=f.get("grid"),
            ref_orders_ceiling_tau0=f["orders_above_ceiling"]["nom"],
            ref_gamma_rho=f["gamma_rho_floor"],
            ref_ceiling_nom=f["ceilings"]["nom"],
            ref_tau0=f["tau0_s"],
            ref_gap_tau_c=None,
        ))
    return d, rows


def load_q104():
    d = json.loads(Q104_JSON.read_text())
    rows = []
    for r in d["rows"]:
        rho = r.get("rho_pos_max")
        if rho is None:
            continue
        rows.append(dict(
            name=r["family"] + (f"  [{r['note']}]" if r.get("note") else ""),
            key=r["key"], group="literature (published solitons)",
            rho_req=float(rho), delta_m=float(r["delta"]),
            v_published=r.get("v_over_c"),
            # Ford-Roman bounds NEGATIVE energy only: a row whose published
            # stress-energy is positive is NOT QI-bounded (Q-104).
            qi_bounded=not bool(r["positive_energy_claim"]),
            positive_energy_claim=bool(r["positive_energy_claim"]),
            source=f"{Q104_JSON.relative_to(ROOT)} :: rows[{r['key']}]",
            rho_src=r.get("rho_pos_src"), delta_src=r.get("delta_src"),
            cite=r.get("cite"), R_char=r.get("R_char"),
            ref_orders_ceiling_tau0=None,
            ref_gamma_rho=r.get("log10_gap_N8"),
            ref_ceiling_nom=None, ref_tau0=None,
            ref_gap_tau_c=r.get("log10_gap_QI_tau_delta"),
            ref_gap_tau_R=r.get("log10_gap_QI_tau_R"),
        ))
    return d, rows


def s1b_row():
    """S1-B vdb_pocket: campaign not run.  No number is invented."""
    demand_dir = ROOT / "data" / "t2_search" / "demand"
    return dict(
        name="S1-B vdb_pocket (split-shell pocket family)",
        group="repo (planned campaign)",
        status="NOT AVAILABLE -- campaign not run as of 2026-09-02",
        rho_req=None, delta_m=None, tau_v=None, tau_c=None,
        margin_ceiling_tau_v=None, margin_ceiling_tau_c=None,
        margin_supply=None, qi_bounded=None,
        positive_energy_claim=False,
        source="data/t2_search/demand/ does not exist "
               f"(checked {demand_dir.exists()!r} at runtime); "
               "no vdb_pocket family- directory under data/t2_search/",
        note="S1-B is the one unrun T2 candidate; it lands on the S1-D chart "
             "2026-09-12 and is reported 'not run' if the container is "
             "incomplete.  prob(Gamma_rho < 12.6) ~ 0 by its own "
             "pre-registration (coordinator/2026-08-29-s1b-success-"
             "thresholds.md).  NO NUMBER IS ENTERED HERE.",
        demand_dir_exists=demand_dir.exists(),
    )


def compute(rows):
    for r in rows:
        d = r["delta_m"]
        r["tau_v"] = d / VC          # primary, Q-77 convention (v = 0.1 c)
        r["tau_c"] = d / C           # secondary, Q-104 convention
        r["ceiling_tau_v"] = float(rho_qi(r["tau_v"]))
        r["ceiling_tau_c"] = float(rho_qi(r["tau_c"]))
        r["margin_ceiling_tau_v"] = math.log10(r["rho_req"] / r["ceiling_tau_v"])
        r["margin_ceiling_tau_c"] = math.log10(r["rho_req"] / r["ceiling_tau_c"])
        r["margin_supply"] = math.log10(r["rho_req"] / U_STAR)   # Gamma_rho
        if r["group"].startswith("literature") and r.get("R_char"):
            r["tau_R"] = r["R_char"] / C
            r["margin_ceiling_tau_R"] = math.log10(
                r["rho_req"] / float(rho_qi(r["tau_R"])))
        r["ceiling_is_a_bound_on_this_row"] = bool(r["qi_bounded"])
    return rows


# ------------------------------------------------------------------- gates
_RESULTS = []


def _ok(name, cond, detail):
    cond = bool(cond)
    _RESULTS.append((name, cond, detail))
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}: {detail}")
    return cond


def gates(q77_doc, q104_doc, rows, floor_hits):
    ok = True
    print("Q-108 gate battery (consolidation of Q-77 + Q-104)")

    # --- G1  the QI constant -------------------------------------------
    ok &= _ok("G1a A_QI == Q-77 artifact constant (exact)",
              A_QI == q77_doc["constants"]["A_qi"],
              f"{A_QI!r} vs {q77_doc['constants']['A_qi']!r}")
    ok &= _ok("G1b A_QI == Q-104 artifact constant (exact)",
              A_QI == q104_doc["constants"]["A_QI"],
              f"{A_QI!r} vs {q104_doc['constants']['A_QI']!r}")
    dev = abs(A_QI - A_QI_DOC) / A_QI_DOC
    ok &= _ok("G1c A_QI == qi-analysis 1.2 printed 3.717796e-62",
              dev < 1e-6, f"rel dev {dev:.2e}")
    ok &= _ok("G1d coefficient 3/(32 pi^2) exact",
              abs(A_QI * C**3 / HBAR - 3.0 / (32 * math.pi**2))
              / (3.0 / (32 * math.pi**2)) < 1e-12, "ok")

    # --- G2  the supply floor ------------------------------------------
    ok &= _ok("G2a u* == 1.4559003e7 J/m^3 to 1e-4",
              abs(U_STAR - 1.4559003e7) / 1.4559003e7 < 1e-4,
              f"{U_STAR:.7e}")
    ok &= _ok("G2b u* consistent with Q-104 u_star_N8 to 1e-4",
              abs(U_STAR - q104_doc["constants"]["u_star_N8"])
              / U_STAR < 1e-4,
              f"{U_STAR:.7e} vs {q104_doc['constants']['u_star_N8']:.7e}")
    g = math.log10(SHIP_TARGET / U_STAR)
    ok &= _ok("G2c log10(700 c^2/u*) = 12.6356 UNTOUCHED",
              abs(g - GAMMA_SHIP) < 5e-4, f"{g:.4f} orders")

    # --- G3  reproduce every frozen Q-77 row ---------------------------
    repo = {r["name"]: r for r in rows if r["group"].startswith("repo (on-disk")}
    worst_o = worst_g = worst_t = worst_r = 0.0
    for nm, (rho, tau, oc, gam) in Q77_FROZEN.items():
        r = repo[nm]
        worst_r = max(worst_r, abs(r["rho_req"] - rho) / rho)
        worst_t = max(worst_t, abs(r["tau_v"] - tau) / tau)
        worst_o = max(worst_o, abs(r["margin_ceiling_tau_v"] - oc))
        worst_g = max(worst_g, abs(r["margin_supply"] - gam))
    ok &= _ok("G3a Q-77 rho_req reproduced (6 rows)",
              worst_r < 1e-4, f"max rel dev {worst_r:.2e}")
    ok &= _ok("G3b Q-77 tau0 reproduced (6 rows)",
              worst_t < 1e-3, f"max rel dev {worst_t:.2e}")
    ok &= _ok("G3c Q-77 orders-above-ceiling <= 0.05 orders (6 rows)",
              worst_o <= 0.05, f"max |dev| {worst_o:.4f} orders")
    ok &= _ok("G3d Q-77 Gamma_rho <= 0.05 orders (6 rows)",
              worst_g <= 0.05, f"max |dev| {worst_g:.4f} orders")
    # and against the artifact's own stored margins (tighter)
    w1 = max(abs(r["margin_ceiling_tau_v"] - r["ref_orders_ceiling_tau0"])
             for r in repo.values())
    w2 = max(abs(r["margin_supply"] - r["ref_gamma_rho"]) for r in repo.values())
    ok &= _ok("G3e Q-77 artifact margins reproduced bit-close",
              max(w1, w2) < 1e-9, f"max |dev| {max(w1, w2):.2e} orders")

    # --- G4  the frozen lentz ceiling ----------------------------------
    lz = repo["lentz_smoothed champion"]
    dev = abs(lz["ceiling_tau_v"] - Q77_RHO_QI_LENTZ) / Q77_RHO_QI_LENTZ
    ok &= _ok("G4 |rho_QI| lentz champion == 9.291909e-31 to 1e-5",
              dev < 1e-5, f"{lz['ceiling_tau_v']:.7e}, rel dev {dev:.2e}")

    # --- G5  reproduce Q-104 in its own (tau = Delta/c) convention -----
    lit = [r for r in rows if r["group"].startswith("literature")]
    w_c = max(abs(r["margin_ceiling_tau_c"] - r["ref_gap_tau_c"]) for r in lit)
    w_n = max(abs(r["margin_supply"] - r["ref_gamma_rho"]) for r in lit)
    ok &= _ok("G5a Q-104 log10_gap_QI_tau_delta reproduced (6 rows)",
              w_c <= 0.05, f"max |dev| {w_c:.2e} orders")
    ok &= _ok("G5b Q-104 log10_gap_N8 (= Gamma_rho) reproduced (6 rows)",
              w_n <= 0.05, f"max |dev| {w_n:.2e} orders")

    # --- G6  Q-104 Alcubierre control ----------------------------------
    alc = [r for r in lit if r.get("key") == "helmerich2024_alcubierre"][0]
    ok &= _ok("G6 Alcubierre control ratio in 73.1-73.3 (tau_R = R/c)",
              Q104_ALC_LO <= alc["margin_ceiling_tau_R"] <= Q104_ALC_HI,
              f"{alc['margin_ceiling_tau_R']:.4f} orders "
              f"(tau_Delta convention gives {alc['margin_ceiling_tau_c']:.4f})")

    # --- G7  positive-energy rows are NOT QI-bounded --------------------
    pos = [r for r in rows if r.get("positive_energy_claim")]
    ok &= _ok("G7a positive-energy rows flagged qi_bounded=false",
              len(pos) == 4 and all(r["qi_bounded"] is False for r in pos),
              f"n={len(pos)}: " + ", ".join(r["key"] for r in pos))
    ok &= _ok("G7b every repo row IS qi_bounded (measured T00 < 0)",
              all(r["qi_bounded"] for r in repo.values()), "6/6")

    # --- G8  F3 direction gates -----------------------------------------
    qb = [r for r in rows if r["qi_bounded"]]
    mn = min(r["margin_ceiling_tau_v"] for r in qb)
    ok &= _ok("G8a every QI-bounded row ABOVE its ceiling (excess, expected)",
              mn > 0, f"min margin {mn:.2f} orders -- "
                      "a metre-scale COMPLIANCE would be an F3 bug")
    mng = min(r["margin_supply"] for r in rows if r["rho_req"])
    ok &= _ok(f"G8b every row Gamma_rho >= {GAMMA_FREEZE:.2f} (freeze bar)",
              mng >= GAMMA_FREEZE, f"min Gamma_rho {mng:.2f} orders")
    ok &= _ok("G8c ceiling scales exactly as tau^-4",
              abs(float(rho_qi(1e-8)) / float(rho_qi(3e-8)) - 81.0) < 1e-9,
              "ratio 81.000000000")

    # --- G9  robustness floor -------------------------------------------
    lo = floor_hits[0]
    gam_lo = math.log10(lo[0] / U_STAR)
    ok &= _ok("G9a least-demanding of 119 logged t00_min = 31.40 orders",
              len(floor_hits) == 119 and abs(gam_lo - Q77_FLOOR_GAMMA) < 0.01,
              f"n={len(floor_hits)}, |T00|={lo[0]:.4e} J/m^3, "
              f"Gamma_rho={gam_lo:.2f}, from {lo[1]}")
    ok &= _ok("G9b that floor still >= 15 orders above u*",
              gam_lo >= GAMMA_FREEZE, f"{gam_lo:.2f} orders")

    # --- G10  S1-B not available, no number ------------------------------
    s = s1b_row()
    ok &= _ok("G10 S1-B vdb_pocket NOT AVAILABLE, no number invented",
              (not s["demand_dir_exists"]) and s["rho_req"] is None
              and s["status"].startswith("NOT AVAILABLE"),
              "data/t2_search/demand/ absent; row emitted with nulls; exit 0")

    print("ALL GATES PASS" if ok else "GATE FAILURE")
    return ok


# -------------------------------------------------------------------- plot
def plot(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (ax, ax2) = plt.subplots(
        1, 2, figsize=(16.5, 7.6), gridspec_kw={"width_ratios": [1.3, 1]})

    tau = np.logspace(-10, -4, 400)
    ax.loglog(tau, rho_qi(tau), "k-", lw=2,
              label=r"Ford-Roman ceiling $|\rho_{QI}|=A/\tau^4$")
    ax.axhline(U_STAR, color="tab:green", ls="--", lw=1.8,
               label=r"N8 certified supply floor $u^*=1.456\times10^{7}$ J/m$^3$")
    ax.axhline(SHIP_TARGET, color="tab:olive", ls=":", lw=1.6,
               label=r"700 kg/m$^3$ ship target ($6.29\times10^{22}$ J/m$^3$)")

    # points are numbered; the key is printed beside the axes so nothing
    # overlaps (all twelve sit inside two decades of tau and six of rho).
    order = sorted(range(len(rows)), key=lambda i: -rows[i]["margin_supply"])
    key_lines = []
    for n, i in enumerate(order, start=1):
        r = rows[i]
        lit = r["group"].startswith("literature")
        mk = "o" if lit else "s"
        edge = "tab:orange" if lit else "tab:blue"
        face = "none" if r["positive_energy_claim"] else edge
        ax.plot(r["tau_v"], r["rho_req"], mk, ms=13, mfc=face,
                mec=edge, mew=2.0, zorder=5)
        ax.annotate(str(n), (r["tau_v"], r["rho_req"]), ha="center",
                    va="center", fontsize=7.0, zorder=6,
                    color="k" if r["positive_energy_claim"] else "w",
                    fontweight="bold")
        key_lines.append("%2d  %-34s  %5.1f | %5.2f"
                         % (n, r["short"], r["margin_ceiling_tau_v"],
                            r["margin_supply"]))
    key_lines.append("--  S1-B vdb_pocket  NOT AVAILABLE (not run)")

    ax.text(0.015, 0.44,
            "  #  family                          above ceil | \u0393_\u03c1\n"
            + "\n".join(key_lines),
            transform=ax.transAxes, fontsize=6.6, family="monospace",
            va="top", ha="left",
            bbox=dict(fc="white", ec="0.6", alpha=0.93, pad=4))

    ax.set_xlabel(r"sampling time $\tau=\Delta/(0.1\,c)$  [s]")
    ax.set_ylabel(r"$\rho_{\rm req}$  [J/m$^3$]")
    ax.set_xlim(1e-10, 1e-4)
    ax.set_ylim(1e-44, 1e48)
    ax.set_title("Q-108: T2 demand vs the Ford-Roman ceiling, all families\n"
                 "filled = QI-bounded (negative energy); "
                 "hollow = published positive-energy claim (NOT QI-bounded)",
                 fontsize=9.5)
    ax.grid(True, which="major", alpha=0.25)
    ax.legend(loc="upper right", fontsize=7.4)

    names = [rows[i]["short"] for i in order][::-1]
    mc = [rows[i]["margin_ceiling_tau_v"] for i in order][::-1]
    ms = [rows[i]["margin_supply"] for i in order][::-1]
    y = np.arange(len(names))
    ax2.barh(y + 0.19, mc, height=0.36, color="tab:red", alpha=0.85,
             label=r"orders above own ceiling ($\tau=\Delta/0.1c$)")
    ax2.barh(y - 0.19, ms, height=0.36, color="tab:blue", alpha=0.85,
             label=r"$\Gamma_\rho=\log_{10}(\rho_{\rm req}/u^*)$")
    ax2.axvline(GAMMA_FREEZE, color="k", ls="--", lw=1.3)
    ax2.text(GAMMA_FREEZE - 0.9, len(names) - 0.35,
             "$\\Gamma_\\rho=15$ freeze bar (F3)", fontsize=7.5,
             rotation=90, va="top", ha="right")
    ax2.set_yticks(y)
    ax2.set_yticklabels(names, fontsize=7.6)
    ax2.set_xlim(0, 84)
    ax2.set_xlabel("orders of magnitude")
    ax2.set_title("margins (S1-B vdb_pocket: NOT AVAILABLE - not run)",
                  fontsize=9.5)
    ax2.grid(True, axis="x", alpha=0.25)
    ax2.legend(fontsize=7.4, loc="lower right")

    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ------------------------------------------------------------------- main
SHORT = {
    "lentz_smoothed champion": "lentz_smoothed champ (repo)",
    "gen_alcubierre best": "gen_alcubierre best (repo)",
    "gen_alcubierre util-opt": "gen_alcubierre util-opt (repo)",
    "warp_shell_tov best": "warp_shell_tov (repo)",
    "warp_shell_poly eos-floor": "warp_shell_poly (repo)",
    "warp_shell const-density D3": "const-density D3 (repo)",
    "lentz2021_vs1": "Lentz 2021 @ v=c [lit,+E]",
    "lentz2021_vs0.1": "Lentz 2021 @ v=0.1c [lit,+E]",
    "fuchs2024_warpshell": "Fuchs 2024 warp shell [lit,+E]",
    "fell_heisenberg2021": "Fell–Heisenberg 2021 [lit,+E]",
    "helmerich2024_lentz_inspired": "Helmerich 2024 Lentz-insp. [lit]",
    "helmerich2024_alcubierre": "Helmerich 2024 Alcubierre ctrl [lit]",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--json", default=str(OUT_JSON))
    a = ap.parse_args()

    q77_doc, repo_rows = load_q77()
    q104_doc, lit_rows = load_q104()
    rows = compute(repo_rows + lit_rows)
    for r in rows:
        r["short"] = SHORT.get(r.get("key") or r["name"], r["name"][:34])

    # robustness floor: reuse the Q-77 scanner verbatim (no re-implementation)
    spec = importlib.util.spec_from_file_location(
        "q77mod", ROOT / "scripts" / "t2_p1_test2_demand_ceiling.py")
    q77mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(q77mod)
    floor_hits = q77mod.scan_all_t00()

    s1b = s1b_row()

    print(f"\nA = {A_QI:.6e} J s^4 m^-3   v = {V_BETA} c   "
          f"u* = {U_STAR:.7e} J/m^3")
    print(f"log10(700 c^2/u*) = {math.log10(SHIP_TARGET/U_STAR):.4f} orders "
          "(supply-vs-ship-target; NOT a demand ratio)\n")
    hdr = ("| family | group | rho_req (J/m^3) | Delta (m) | "
           "tau=D/(0.1c) [s] | |rho_QI(tau)| | orders above ceiling | "
           "Gamma_rho | QI-bounded |")
    print(hdr)
    print("|---" * 9 + "|")
    for r in sorted(rows, key=lambda x: -x["margin_supply"]):
        print("| %s | %s | %.4e | %.3f | %.3e | %.3e | %.2f | %.2f | %s |"
              % (r["short"], "repo" if r["group"].startswith("repo") else "lit",
                 r["rho_req"], r["delta_m"], r["tau_v"], r["ceiling_tau_v"],
                 r["margin_ceiling_tau_v"], r["margin_supply"],
                 "yes" if r["qi_bounded"] else "NO (+E claim)"))
    print("| %s | repo | %s | -- | -- | -- | -- | -- | -- |"
          % (s1b["name"], "NOT AVAILABLE"))

    print("\nSecondary convention tau = Delta/c (Q-104):")
    print("| family | tau_c [s] | orders above ceiling |")
    print("|---|---|---|")
    for r in sorted(rows, key=lambda x: -x["margin_ceiling_tau_c"]):
        print("| %s | %.3e | %.2f |"
              % (r["short"], r["tau_c"], r["margin_ceiling_tau_c"]))

    lo = floor_hits[0]
    print("\nRobustness floor: least-demanding of %d logged |t00_min| = "
          "%.4e J/m^3, Gamma_rho = %.2f  (%s%s)"
          % (len(floor_hits), lo[0], math.log10(lo[0] / U_STAR), lo[1], lo[2]))
    print("\nS1-B vdb_pocket: %s" % s1b["status"])

    print()
    all_pass = gates(q77_doc, q104_doc, rows, floor_hits)

    mc = [r["margin_ceiling_tau_v"] for r in rows]
    ms = [r["margin_supply"] for r in rows]
    art = {
        "task": "Q-108 / P1 Test 2 consolidation -- demand vs Ford-Roman "
                "ceiling, all T2 families (repo + literature)",
        "date": "2026-09-02",
        "generated_by": "scripts/t2_demand_ceiling_all_families.py",
        "is_consolidation_not_discovery": True,
        "inputs": {
            "q77_artifact": str(Q77_JSON.relative_to(ROOT)),
            "q104_artifact": str(Q104_JSON.relative_to(ROOT)),
            "qi_constant_doc": "docs/qi-analysis.md section 1.2 (FROZEN)",
            "robustness_scan": "scripts/t2_p1_test2_demand_ceiling.py"
                               ":scan_all_t00() over data/t2_search/**.json",
        },
        "constants": {
            "hbar": HBAR, "c": C, "A_qi": A_QI, "A_qi_doc_printed": A_QI_DOC,
            "v_over_c": V_BETA, "u_star_Jm3": U_STAR,
            "ship_target_density_Jm3": SHIP_TARGET,
            "log10_ship_target_over_u_star": math.log10(SHIP_TARGET / U_STAR),
            "gamma_rho_freeze_bar": GAMMA_FREEZE,
        },
        "conventions": {
            "primary_tau": "Delta / (0.1 c)  [Q-77]",
            "secondary_tau": "Delta / c  [Q-104]",
            "margin_ceiling": "log10(rho_req / (A/tau^4))",
            "margin_supply": "Gamma_rho = log10(rho_req / u*)",
            "note": "For qi_bounded=false rows the ceiling is a REFERENCE "
                    "SCALE, not a violation: Ford-Roman constrains negative "
                    "energy only (Q-104).",
        },
        "families": rows,
        "s1b": s1b,
        "robustness_floor": {
            "n_logged_t00_min": len(floor_hits),
            "min_abs_t00_min_Jm3": lo[0],
            "gamma_rho": math.log10(lo[0] / U_STAR),
            "file": lo[1], "json_path": lo[2],
        },
        "summary": {
            "n_families": len(rows),
            "n_qi_bounded": sum(1 for r in rows if r["qi_bounded"]),
            "n_positive_energy_claims":
                sum(1 for r in rows if r["positive_energy_claim"]),
            "margin_ceiling_tau_v_range": [min(mc), max(mc)],
            "margin_supply_range": [min(ms), max(ms)],
            "min_margin_supply_family":
                min(rows, key=lambda r: r["margin_supply"])["short"],
            "any_row_below_ceiling": any(m <= 0 for m in mc),
            "any_row_below_freeze_bar": any(m < GAMMA_FREEZE for m in ms),
            "s1b_status": s1b["status"],
        },
        "gates": [{"name": n, "pass": p, "detail": d} for n, p, d in _RESULTS],
        "all_gates_pass": all_pass,
        "firewall": "F1 no source claimed; F2 n/a; F3 the ~70-order EXCESS is "
                    "expected and reported as such -- a metre-scale QI "
                    "COMPLIANCE or Gamma_rho < 15.00 would be a bug/freeze, "
                    "not a discovery; F4 no dates promised.",
    }
    Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    Path(a.json).write_text(json.dumps(art, indent=1))
    print(f"\nwrote {a.json}")

    if not a.no_plot:
        plot(rows, OUT_PNG)
        print(f"wrote {OUT_PNG}")

    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
