#!/usr/bin/env python3
"""Q-113 / S1-D — three-panel supply-vs-demand crossing dashboard (CPU-only).

Synthesis of numbers of record; NOTHING new is computed except closed-form
Ford-Roman ceilings A/tau^4 and PEC pi^2 hbar c / (720 s^3) reference lines.

Panels
  (1) T1 supply ladder   — Lifshitz Ir floor at 0.7 nm (u*, certified) and 5 nm
                           (buildable), PEC ceiling at both gaps in the same N8
                           volumetric convention (E/A divided by the stack period),
                           the Ford-Roman ceiling at each gap's own light-crossing
                           time tau = s/c, dark energy, and the SHIP target.
  (2) T2 demand curves   — every Q-108 family: rho_req vs its own tau (Delta/0.1c),
                           against the Ford-Roman ceiling curve A/tau^4, u* and SHIP.
                           Delta_orders = log10(rho_req / (A/tau^4)) annotated.
  (3) S1 search space    — S1-A bounded curves (TOV/Mshell, POLY/Gamma, POLY/Mshell
                           extension) as NEC floor vs normalised lever; S1-B
                           vdb_pocket placeholder (pre-registered forecast band, or
                           the real curve if data/t2_search/demand/ exists); S1-C3
                           Fell-Heisenberg reference row (falsified on CPU).

Falsifier labels embedded: P1 demand test (Gamma_rho < 15.00 or any row below its
own F-R ceiling => FREEZE / F3 bug), S1-B S-1 lever cap (paired lever
L = |E-|_pocket/|E-|_baseline <= 0.25 at >= 1 V_min).

Inputs (all committed):
  data/artifacts/p1/demand_ceiling_all_families.json      Q-108 (12 rows + S1-B null)
  data/artifacts/n8/t1_floor_volumetric.json              N8 record (buildable row)
  data/t2_search/boundary/{tov_mshell,poly_gamma,poly_mshell_ext}/summary.json  S1-A
  data/t2_search/demand/**                                S1-B (auto-detected; absent => placeholder)

Outputs:
  data/artifacts/s1d/s1d_dashboard.json
  data/artifacts/s1d/s1d_dashboard.png   (+ optional --png-copy path)

Usage:
  python scripts/t2_s1d_dashboard.py            # build json + png
  python scripts/t2_s1d_dashboard.py --check    # rebuild + run pin gates, exit 1 on FAIL
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
Q108 = ROOT / "data/artifacts/p1/demand_ceiling_all_families.json"
N8 = ROOT / "data/artifacts/n8/t1_floor_volumetric.json"
S1A_DIRS = {
    "TOV / Mshell_t": ROOT / "data/t2_search/boundary/tov_mshell/summary.json",
    "POLY / Gamma_p": ROOT / "data/t2_search/boundary/poly_gamma/summary.json",
    "POLY / Mshell_p (ext.)": ROOT / "data/t2_search/boundary/poly_mshell_ext/summary.json",
}
S1B_DIR = ROOT / "data/t2_search/demand"
OUT_DIR = ROOT / "data/artifacts/s1d"

HBAR = 1.054571817e-34
C = 299792458.0
SHIP_KG_M3 = 700.0
DARK_ENERGY_J_M3 = 1.8e-9          # order-of-magnitude, as in the 08-25 S1-D chart
T_STAR_07_NM = 0.52                 # N8 proximity row: 0.7 nm floor film thickness
FREEZE_BAR = 15.0                   # P1 demand test: Gamma_rho < 15.00 => FREEZE
S1B_LEVER_CAP = 0.25                # S-1: paired lever L <= 0.25 at >= 1 V_min
S1B_FORECAST_ORDERS = (31.3, 31.7)  # pre-registered Gamma_rho band (coordinator 08-29)
S1B_POCKET_PENALTY = (2.3, 2.6)     # pocket branch WORSE by this many orders


def e_pec_per_area(s_m: float) -> float:
    return math.pi ** 2 * HBAR * C / (720.0 * s_m ** 3)


def fr_ceiling(a_qi: float, tau_s: float) -> float:
    return a_qi / tau_s ** 4


def load_s1a(path: Path) -> dict | None:
    if not path.exists():
        return None
    d = json.loads(path.read_text())
    best: dict[float, float] = {}
    n_failed_pts = 0
    for p in d["points"]:
        lv = float(p["lever_value"])
        if p.get("status") != "ok" or p.get("best_floor") is None:
            n_failed_pts += 1
            continue
        f = float(p["best_floor"])
        best[lv] = min(best.get(lv, math.inf), f)
    xs = sorted(best)
    return {
        "family": d["family"], "lever": d["lever"],
        "lever_values": xs, "best_floor": [best[x] for x in xs],
        "n_points": d["n_points"], "n_failed_points": n_failed_pts,
        "verify_required_points": d.get("verify_required_points", []),
        "source": str(path.relative_to(ROOT)),
    }


def load_s1b() -> dict:
    """S1-B vdb_pocket: real curve if present, else the null placeholder."""
    if not S1B_DIR.exists():
        return {"status": "NOT RUN", "detail": f"{S1B_DIR.relative_to(ROOT)} absent",
                "curve": None, "files": []}
    files = sorted(str(Path(f).relative_to(ROOT)) for f in
                   glob.glob(str(S1B_DIR / "**" / "*"), recursive=True) if os.path.isfile(f))
    curve = None
    for cand in glob.glob(str(S1B_DIR / "**" / "summary.json"), recursive=True):
        try:
            d = json.loads(Path(cand).read_text())
            pts = [(float(p["lever_value"]), float(p["best_floor"])) for p in d.get("points", [])
                   if p.get("status") == "ok" and p.get("best_floor") is not None]
            if pts:
                pts.sort()
                curve = {"lever": d.get("lever", "V_min"), "lever_values": [p[0] for p in pts],
                         "best_floor": [p[1] for p in pts], "source": str(Path(cand).relative_to(ROOT))}
                break
        except Exception:  # noqa: BLE001 — unknown schema is reported, not fatal
            continue
    status = "RUN (curve parsed)" if curve else "PRESENT BUT UNPARSED — inspect files"
    return {"status": status, "detail": f"{len(files)} file(s) under {S1B_DIR.relative_to(ROOT)}",
            "curve": curve, "files": files[:50]}


def build() -> dict:
    q = json.loads(Q108.read_text())
    n8 = json.loads(N8.read_text())
    k = q["constants"]
    a_qi, u_star = k["A_qi"], k["u_star_Jm3"]
    ship = SHIP_KG_M3 * C ** 2
    build_row = n8["record"]["a_buildable"]
    u_build = build_row["u_J_m3"]
    s_build_m = build_row["s_nm"] * 1e-9
    period_build_m = build_row["period_nm"] * 1e-9
    s_cert_m = 0.7e-9
    period_cert_m = (0.7 + T_STAR_07_NM) * 1e-9

    # ---- panel 1: supply ladder -------------------------------------------------
    pec_cert_vol = e_pec_per_area(s_cert_m) / period_cert_m
    pec_build_vol = e_pec_per_area(s_build_m) / period_build_m
    fr_cert = fr_ceiling(a_qi, s_cert_m / C)
    fr_build = fr_ceiling(a_qi, s_build_m / C)
    supply = [
        {"label": "SHIP target 700 kg/m³", "u": ship, "kind": "target",
         "src": "FILIP RULING 2026-08-19 (CLAUDE.md)"},
        {"label": "PEC ceiling @ 0.7 nm (period 1.22 nm)", "u": pec_cert_vol, "kind": "ceiling",
         "src": "π²ħc/(720 s³) / (s + t*), lever-roadmap §PEC"},
        {"label": "Ford–Roman @ τ = 0.7 nm / c", "u": fr_cert, "kind": "qi",
         "src": "A/τ⁴, qi-analysis §1.2"},
        {"label": "Lifshitz Ir floor 0.7 nm (u*, certified)", "u": u_star, "kind": "supply",
         "src": "N8 t1_floor_volumetric.json; Q-108 constants"},
        {"label": "PEC ceiling @ 5 nm (period 10 nm)", "u": pec_build_vol, "kind": "ceiling",
         "src": "π²ħc/(720 s³) / period"},
        {"label": "Ford–Roman @ τ = 5 nm / c", "u": fr_build, "kind": "qi",
         "src": "A/τ⁴"},
        {"label": "Lifshitz Ir 5 nm (buildable)", "u": u_build, "kind": "supply",
         "src": "N8 record a_buildable"},
        {"label": "dark energy (cosmological, o.o.m.)", "u": DARK_ENERGY_J_M3, "kind": "reference",
         "src": "08-25 S1-D chart"},
    ]
    orders = {
        "ship_above_u_star": math.log10(ship / u_star),
        "ship_above_buildable": math.log10(ship / u_build),
        "pec_headroom_07nm_orders": math.log10(pec_cert_vol / u_star),
        "pec_headroom_5nm_orders": math.log10(pec_build_vol / u_build),
        "fr_over_pec_07nm_ratio": pec_cert_vol * period_cert_m / s_cert_m / fr_cert,  # per-gap density
        "dark_energy_below_ship": math.log10(ship / DARK_ENERGY_J_M3),
    }

    # ---- panel 2: demand ------------------------------------------------------------
    fams = []
    for f in q["families"]:
        fams.append({
            "name": f["name"], "short": f.get("short", f["name"][:28]), "group": f["group"],
            "rho_req": f["rho_req"], "tau_v": f["tau_v"], "tau_c": f["tau_c"],
            "delta_m": f["delta_m"], "qi_bounded": f["qi_bounded"],
            "positive_energy_claim": f["positive_energy_claim"],
            "margin_ceiling_tau_v": f["margin_ceiling_tau_v"],
            "margin_ceiling_tau_c": f["margin_ceiling_tau_c"],
            "gamma_rho": math.log10(f["rho_req"] / u_star),
            "orders_above_ship": math.log10(f["rho_req"] / ship),
        })
    gam = [f["gamma_rho"] for f in fams]
    p1 = {
        "name": "P1 demand test (Q-77/Q-104/Q-108)",
        "rule": "any family with Gamma_rho = log10(rho_req/u*) < 15.00, or any QI-bounded row "
                "BELOW its own Ford-Roman ceiling A/tau^4 => FREEZE; treated as F3 bug, not discovery",
        "min_gamma_rho": min(gam), "min_gamma_family": fams[gam.index(min(gam))]["short"],
        "min_margin_ceiling_tau_v": min(f["margin_ceiling_tau_v"] for f in fams if f["qi_bounded"]),
        "fires": bool(min(gam) < FREEZE_BAR or any(
            f["margin_ceiling_tau_v"] < 0 for f in fams if f["qi_bounded"])),
    }

    # ---- panel 3: S1 search space ------------------------------------------------
    s1a = {lbl: load_s1a(p) for lbl, p in S1A_DIRS.items()}
    s1a_all_floors = [v for r in s1a.values() if r for v in r["best_floor"]]
    s1a_best = min(s1a_all_floors)
    s1a_summary = {}
    for lbl, r in s1a.items():
        if not r:
            s1a_summary[lbl] = None
            continue
        lo, hi = min(r["best_floor"]), max(r["best_floor"])
        s1a_summary[lbl] = {
            "best_floor": lo, "worst_floor": hi, "lever_response_orders": math.log10(hi / lo),
            "best_orders_above_u_star": math.log10(lo / u_star),
            "best_orders_above_zero_ref_1Jm3": math.log10(lo),
            "n_points": r["n_points"], "n_failed_points": r["n_failed_points"],
        }
    s1b = load_s1b()
    s1b["q108_row"] = q["s1b"]
    s1b["prereg_forecast_gamma_rho"] = list(S1B_FORECAST_ORDERS)
    s1b["prereg_forecast_rho_Jm3"] = [u_star * 10 ** g for g in S1B_FORECAST_ORDERS]
    s1b["pocket_branch_penalty_orders"] = list(S1B_POCKET_PENALTY)
    s1b["falsifier_S1"] = {
        "name": "S1-B S-1 lever cap",
        "rule": f"paired lever L = |E-|_pocket / |E-|_baseline <= {S1B_LEVER_CAP} at >= 1 V_min "
                "(grid-demonstrable x4 floor, Ns >= 51); N-1b: L > 0.25 at every V_min => no lever",
        "cap": S1B_LEVER_CAP, "status": "UNTESTED — campaign not run" if s1b["curve"] is None else "DATA PRESENT — evaluate",
    }
    fh = next((f for f in fams if "Fell" in f["name"]), None)
    s1c3 = {
        "status": "FALSIFIED on CPU (2026-08-25); container confirmation NOT on disk",
        "mechanism": "integration-by-parts identity: irrotational flat-slice shift => total Eulerian energy == 0, "
                     "so positive-semi-definite rho_E is impossible; m=n=1 transcription has sign-changing rho_E",
        "report": "data/research/agent_reports/simulationist/2026-08-25-s1c3-fell-heisenberg-scrutiny.md",
        "reference_row_rho_req": fh["rho_req"] if fh else None,
        "reference_row_gamma_rho": fh["gamma_rho"] if fh else None,
    }

    # ---- crossing detection -----------------------------------------------------
    # crossing zone := any demand/floor within 12.6356 orders of u* (i.e. at or below SHIP)
    zone_orders = orders["ship_above_u_star"]
    candidates = [(f["short"], f["gamma_rho"]) for f in fams]
    candidates += [(f"S1-A {lbl}", math.log10(s["best_floor"] / u_star)) for lbl, s in s1a_summary.items() if s]
    if s1b["curve"]:
        candidates.append(("S1-B vdb_pocket best", math.log10(min(s1b["curve"]["best_floor"]) / u_star)))
    nearest = min(candidates, key=lambda t: t[1])
    crossing = {
        "zone_definition": "Gamma_rho <= log10(SHIP/u*) = 12.6356 (demand at or below the ship target)",
        "any_row_in_zone": bool(nearest[1] <= zone_orders),
        "nearest_row": nearest[0], "nearest_gamma_rho": nearest[1],
        "nearest_orders_short_of_zone": nearest[1] - zone_orders,
        "n_rows_scanned": len(candidates),
    }

    return {
        "task": "Q-113 / S1-D three-panel crossing dashboard (freeze 2026-09-12 00:00Z)",
        "generated_by": "scripts/t2_s1d_dashboard.py",
        "is_consolidation_not_discovery": True,
        "constants": {"hbar": HBAR, "c": C, "A_qi": a_qi, "u_star_Jm3": u_star,
                      "u_buildable_Jm3": u_build, "ship_Jm3": ship, "t_star_07nm_nm": T_STAR_07_NM,
                      "freeze_bar_orders": FREEZE_BAR},
        "inputs": {"q108": str(Q108.relative_to(ROOT)), "n8": str(N8.relative_to(ROOT)),
                   "s1a": {k: str(v.relative_to(ROOT)) for k, v in S1A_DIRS.items()},
                   "s1b_dir": str(S1B_DIR.relative_to(ROOT)), "s1b_dir_exists": S1B_DIR.exists()},
        "panel1_supply": supply, "orders": orders,
        "panel2_demand": fams, "p1_falsifier": p1,
        "panel3_s1a_curves": s1a, "panel3_s1a_summary": s1a_summary,
        "panel3_s1b": s1b, "panel3_s1c3": s1c3,
        "crossing": crossing,
        "firewall": "F1 no source claimed; F2 n/a; F3 every demand row sits >= 70 orders above its own "
                    "Ford-Roman ceiling and >= 28 orders above u* — a crossing would be a bug; F4 no dates promised.",
    }


def render(d: dict, png: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    k = d["constants"]
    u_star, ship, a_qi = k["u_star_Jm3"], k["ship_Jm3"], k["A_qi"]
    fig = plt.figure(figsize=(23, 10.5))
    gs = fig.add_gridspec(2, 3, width_ratios=[1.0, 1.25, 1.2], height_ratios=[1.15, 1.0],
                          left=0.095, right=0.99, top=0.90, bottom=0.07, wspace=0.30, hspace=0.32)
    ax1 = fig.add_subplot(gs[:, 0]); ax2a = fig.add_subplot(gs[0, 1]); ax2b = fig.add_subplot(gs[1, 1])
    ax3 = fig.add_subplot(gs[:, 2])
    fig.suptitle("S1-D crossing dashboard — supply vs demand on one log₁₀ J/m³ currency\n"
                 "Q-113 · frozen 2026-09-12 00:00Z for VC review · numbers of record only (Q-108, N8, S1-A) · "
                 "S1-B = placeholder, S1-C3 = falsified on CPU", fontsize=13, y=0.985)
    colors = {"target": "#d62728", "ceiling": "#7f7f7f", "qi": "#9467bd", "supply": "#1f77b4",
              "reference": "#8c564b"}
    box = dict(fc="#fff3cd", ec="#c9a227", boxstyle="round,pad=0.4")
    o = d["orders"]

    # ---- panel 1 ---------------------------------------------------------------
    ax = ax1
    rows = d["panel1_supply"]
    ys = list(range(len(rows)))[::-1]
    for y, r in zip(ys, rows):
        ax.barh(y, math.log10(r["u"]), color=colors[r["kind"]], alpha=0.85 if r["kind"] != "qi" else 0.5,
                height=0.6, hatch="//" if r["kind"] == "ceiling" else None)
        ax.text(math.log10(r["u"]) + 0.3, y, f"{r['u']:.2e}", va="center", fontsize=8)
    ax.set_yticks(ys)
    ax.set_yticklabels([r["label"].replace(" (", "\n(") for r in rows], fontsize=8.5)
    ax.set_xlabel("log₁₀ |energy density| (J/m³)")
    ax.set_xlim(-10, 25)
    ax.axvline(math.log10(u_star), color=colors["supply"], ls=":", lw=1)
    ax.axvline(math.log10(ship), color=colors["target"], ls=":", lw=1)
    ax.annotate("", xy=(math.log10(ship), 4.55), xytext=(math.log10(u_star), 4.55),
                arrowprops=dict(arrowstyle="<->", color="k", lw=1.2))
    ax.text((math.log10(ship) + math.log10(u_star)) / 2, 4.7,
            f"ship above u*: {o['ship_above_u_star']:.4f} orders", ha="center", fontsize=8.5, weight="bold")
    ax.annotate("", xy=(math.log10(ship), 1.55), xytext=(math.log10(k["u_buildable_Jm3"]), 1.55),
                arrowprops=dict(arrowstyle="<->", color="k", lw=1.2))
    ax.text((math.log10(ship) + math.log10(k["u_buildable_Jm3"])) / 2, 1.7,
            f"ship above buildable: {o['ship_above_buildable']:.2f} orders", ha="center", fontsize=8.5, weight="bold")
    ax.set_title("(1) T1 supply ladder — Lifshitz Ir floor vs PEC theorem cap\n"
                 f"PEC headroom {o['pec_headroom_07nm_orders']:.2f} orders @ 0.7 nm, "
                 f"{o['pec_headroom_5nm_orders']:.2f} @ 5 nm\n"
                 f"Ford–Roman at τ = s/c ≈ ×{o['fr_over_pec_07nm_ratio']:.2f} of PEC (static Casimir = ground state)",
                 fontsize=9.5)
    ax.text(-9.5, -0.95, "T1 verdict (08-27, VC page): PHYSICS-CAPPED at 12.64 ± 0.4 (certified)\n"
            "/ 15.24 (buildable) orders. Every supply lever P1–P8 priced ≤ 0.11 orders\n"
            "or closed by theorem (lever-roadmap §9); PEC cap needs 24× solid n_e.",
            fontsize=7.6, style="italic", va="top")
    ax.set_ylim(-2.4, len(rows) - 0.3)
    ax.grid(axis="x", alpha=0.3)

    # ---- panel 2a: rho vs tau with the F-R curve --------------------------------
    ax = ax2a
    fams = d["panel2_demand"]
    taus = np.logspace(-9.5, -4.5, 200)
    ax.plot(np.log10(taus), np.log10(a_qi / taus ** 4), color=colors["qi"], lw=2,
            label="Ford–Roman ceiling A/τ⁴  (A = 3.7178e-62 J s⁴/m³)")
    ax.axhline(math.log10(u_star), color=colors["supply"], ls="--", lw=1.3, label="u* certified supply 1.456e7")
    ax.axhline(math.log10(ship), color=colors["target"], ls="--", lw=1.3, label="SHIP target 6.29e19")
    ax.axhline(math.log10(u_star) + FREEZE_BAR, color="k", ls=":", lw=1,
               label=f"P1 FREEZE bar: Γ_ρ = {FREEZE_BAR:.2f} above u*")
    ax.axhspan(math.log10(u_star), math.log10(ship), color=colors["target"], alpha=0.08)
    ax.text(-9.4, (math.log10(u_star) + math.log10(ship)) / 2, "crossing zone (Γ_ρ ≤ 12.64)",
            fontsize=8, color=colors["target"], va="center")
    for i, f in enumerate(fams, 1):
        repo = f["group"].startswith("repo")
        m = "o" if f["qi_bounded"] else "^"
        c = "#2ca02c" if repo else "#ff7f0e"
        x, y = math.log10(f["tau_v"]), math.log10(f["rho_req"])
        ax.scatter(x, y, marker=m, s=70, color=c, edgecolor="k", zorder=5)
        ax.annotate(str(i), (x, y), textcoords="offset points", xytext=(5, 4), fontsize=7)
    # one visible margin arrow (lentz champion)
    f0 = fams[0]
    x0 = math.log10(f0["tau_v"])
    ax.annotate("", xy=(x0, math.log10(f0["rho_req"])), xytext=(x0, math.log10(a_qi / f0["tau_v"] ** 4)),
                arrowprops=dict(arrowstyle="<->", color=colors["qi"], lw=1.2))
    ax.text(x0 + 0.08, (math.log10(f0["rho_req"]) + math.log10(a_qi / f0["tau_v"] ** 4)) / 2,
            f"Δ = {f0['margin_ceiling_tau_v']:.1f} orders\n(row 1)", fontsize=7.5, color=colors["qi"], va="center")
    ax.scatter([], [], marker="o", color="#2ca02c", edgecolor="k", label="repo family (● QI-bounded)")
    ax.scatter([], [], marker="^", color="#ff7f0e", edgecolor="k",
               label="literature row (▲ positive-energy claim: ceiling = reference scale)")
    ax.set_xlabel("log₁₀ τ (s) — family's own wall-crossing time Δ / 0.1c")
    ax.set_ylabel("log₁₀ |ρ| (J/m³)")
    ax.set_xlim(-9.5, -4.5)
    ax.set_ylim(-50, 48)
    p1 = d["p1_falsifier"]
    ax.set_title("(2) T2 demand — ρ_req vs own τ against the Ford–Roman ceiling; numbers = rows in (2b)",
                 fontsize=9.5)
    ax.legend(loc="lower right", fontsize=6.8)
    ax.text(-9.4, -4, "FALSIFIER — P1 demand test: Γ_ρ < 15.00, or any QI-bounded row below A/τ⁴ ⇒ FREEZE (F3 bug, not discovery).\n"
            f"Status: {'FIRES' if p1['fires'] else 'does NOT fire'} — min Γ_ρ = {p1['min_gamma_rho']:.2f} "
            f"({p1['min_gamma_family']}); min Δ above own ceiling = {p1['min_margin_ceiling_tau_v']:.1f} orders",
            fontsize=7.2, weight="bold", bbox=box, va="top")
    ax.grid(alpha=0.3)

    # ---- panel 2b: Delta_orders bar chart ----------------------------------------
    ax = ax2b
    n = len(fams)
    yb = np.arange(n)[::-1]
    dv = [f["margin_ceiling_tau_v"] for f in fams]
    dc = [f["margin_ceiling_tau_c"] for f in fams]
    gr = [f["gamma_rho"] for f in fams]
    ax.barh(yb + 0.2, dv, height=0.38, color=colors["qi"], alpha=0.85, label="Δ above own F–R ceiling, τ = Δ/0.1c (primary)")
    ax.barh(yb - 0.2, dc, height=0.38, color=colors["qi"], alpha=0.4, label="Δ above own F–R ceiling, τ = Δ/c (secondary)")
    ax.scatter(gr, yb, marker="|", s=160, color=colors["supply"], zorder=5, label="Γ_ρ = log₁₀(ρ_req / u*)")
    for y, f, v, g in zip(yb, fams, dv, gr):
        ax.text(v + 0.6, y + 0.2, f"{v:.1f}", va="center", fontsize=6.8)
        ax.text(g, y - 0.55, f"{g:.1f}", ha="center", fontsize=6.3, color=colors["supply"])
    ax.axvline(FREEZE_BAR, color="k", ls=":", lw=1)
    ax.text(FREEZE_BAR + 0.3, -0.6, "FREEZE bar 15.00", fontsize=7, rotation=90, va="bottom")
    ax.axvline(o["ship_above_u_star"], color=colors["target"], ls=":", lw=1)
    ax.text(o["ship_above_u_star"] - 0.4, -0.6, "ship 12.64", fontsize=7, rotation=90, va="bottom", ha="right",
            color=colors["target"])
    ax.set_ylim(-0.7, n - 0.3)
    ax.set_yticks(yb)
    ax.set_yticklabels([f"{i}. {f['short']}{'' if f['qi_bounded'] else ' ▲'}" for i, f in enumerate(fams, 1)], fontsize=7.2)
    ax.set_xlabel("orders of magnitude (log₁₀)")
    ax.set_xlim(0, 84)
    ax.set_title("(2b) Δ_orders per family — every row ≥ 70 orders above its own ceiling, ≥ 28.7 above u*", fontsize=9)
    ax.legend(loc="lower right", fontsize=6.6)
    ax.grid(axis="x", alpha=0.3)

    # ---- panel 3 ---------------------------------------------------------------
    ax = ax3
    styles = {"TOV / Mshell_t": ("#1f77b4", "o"), "POLY / Gamma_p": ("#2ca02c", "s"),
              "POLY / Mshell_p (ext.)": ("#17becf", "D")}
    for lbl, r in d["panel3_s1a_curves"].items():
        if not r:
            continue
        xs = np.array(r["lever_values"], float)
        lo, hi = xs.min(), xs.max()
        xn = (np.log10(xs) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) if hi > lo else xs * 0
        c, m = styles[lbl]
        s = d["panel3_s1a_summary"][lbl]
        ax.plot(xn, np.log10(r["best_floor"]), marker=m, color=c, lw=1.6, ms=5,
                label=f"S1-A {lbl}: floor {s['best_floor']:.2e}–{s['worst_floor']:.2e} J/m³, lever {s['lever_response_orders']:.2f} ord")
        ax.annotate(f"{lo:.3g}", (xn[0], math.log10(r["best_floor"][0])), textcoords="offset points",
                    xytext=(-4, 8), fontsize=6.5, color=c)
        ax.annotate(f"{hi:.3g}", (xn[-1], math.log10(r["best_floor"][-1])), textcoords="offset points",
                    xytext=(-12, 8), fontsize=6.5, color=c)
    best = min(v["best_floor"] for v in d["panel3_s1a_summary"].values() if v)
    ax.annotate(f"S1-A global floor {best:.2e} J/m³ = {math.log10(best / u_star):.1f} orders above u*;\n"
                "levers move it ≤ 0.32 orders (campaign 1) and the mass axis RISES past 3.6e27 kg\n"
                "(compactness wall, solver fails at 8e27 kg) — BOUNDED, existence-proof branch NOT triggered",
                (0.02, math.log10(best)), xytext=(0.02, 34.6), textcoords="data", fontsize=7.2, va="top",
                arrowprops=dict(arrowstyle="-", color="0.4", lw=0.8))
    ax.axhline(math.log10(u_star), color=colors["supply"], ls="--", lw=1.3, label="u* certified supply")
    ax.axhline(math.log10(ship), color=colors["target"], ls="--", lw=1.3, label="SHIP target")
    ax.axhspan(math.log10(u_star), math.log10(ship), color=colors["target"], alpha=0.08)
    ax.text(0.02, (math.log10(u_star) + math.log10(ship)) / 2, "crossing zone (Γ_ρ ≤ 12.64) — EMPTY",
            fontsize=8, color=colors["target"], va="center")
    s1b = d["panel3_s1b"]
    if s1b["curve"]:
        xs = np.array(s1b["curve"]["lever_values"], float)
        xn = (np.log10(xs) - np.log10(xs.min())) / max(1e-12, np.log10(xs.max()) - np.log10(xs.min()))
        ax.plot(xn, np.log10(s1b["curve"]["best_floor"]), marker="*", color="#e377c2", lw=1.8, ms=9,
                label=f"S1-B vdb_pocket ({s1b['curve']['lever']}) — RUN")
    else:
        lo, hi = [math.log10(v) for v in s1b["prereg_forecast_rho_Jm3"]]
        ax.axhspan(lo, hi, color="#e377c2", alpha=0.3, hatch="xx",
                   label=f"S1-B vdb_pocket: {s1b['status']} — prereg forecast Γ_ρ {S1B_FORECAST_ORDERS[0]}–{S1B_FORECAST_ORDERS[1]} (baseline branch)")
        ax.axhspan(lo + S1B_POCKET_PENALTY[0], hi + S1B_POCKET_PENALTY[1], color="#e377c2", alpha=0.12,
                   label=f"S1-B pocket branch: +{S1B_POCKET_PENALTY[0]}–{S1B_POCKET_PENALTY[1]} orders WORSE (prereg λ-scaling)")
        ax.text(0.5, 37.2, "S1-B PLACEHOLDER — no number entered\n(Q-112 check 1, 09-02: not run; re-check 09-11 23:59Z)",
                fontsize=7.4, color="#a0327a", ha="center", va="top", weight="bold")
    s1c3 = d["panel3_s1c3"]
    if s1c3["reference_row_rho_req"]:
        y = math.log10(s1c3["reference_row_rho_req"])
        ax.scatter([0.5], [y], marker="X", s=120, color="#7f7f7f", edgecolor="k", zorder=6,
                   label=f"S1-C3 Fell–Heisenberg 2021 reference row {s1c3['reference_row_rho_req']:.1e} J/m³ — FALSIFIED on CPU")
        ax.annotate("S1-C3: total Eulerian energy ≡ 0 (IBP identity) ⇒ no positive-energy warp;\n"
                    "container confirmation NOT on disk", (0.5, y), textcoords="offset points", xytext=(-12, -2),
                    fontsize=6.9, va="center", ha="right")
    ax.set_xlabel("normalised lever position (log scale; 0 = low bound, 1 = high bound; endpoints annotated)")
    ax.set_ylabel("log₁₀ |ρ| (J/m³) — S1-A: most-violating NEC density; S1-B: |E⁻| demand density")
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(4, 50)
    cr = d["crossing"]
    ax.set_title("(3) S1 search space — S1-A bounded, S1-B placeholder, S1-C3 falsified\n"
                 f"crossing detection: zone {'ENTERED' if cr['any_row_in_zone'] else 'EMPTY'} over {cr['n_rows_scanned']} rows\n"
                 f"nearest = {cr['nearest_row']}, Γ_ρ = {cr['nearest_gamma_rho']:.2f} "
                 f"({cr['nearest_orders_short_of_zone']:.1f} orders short of the zone)", fontsize=9.5)
    ax.text(-0.03, 49.2, f"FALSIFIER — S1-B S-1 lever cap: paired L = |E⁻|_pocket / |E⁻|_baseline ≤ {S1B_LEVER_CAP} at ≥ 1 V_min (×4).\n"
            f"Status: {s1b['falsifier_S1']['status']}. Prereg structural law: 1 order of total-energy\n"
            "reduction costs 2 orders of demand DENSITY (λ-scaling) — the binding currency moves the wrong way.",
            fontsize=7.2, weight="bold", bbox=box, va="top")
    ax.legend(loc="lower left", fontsize=6.6)
    ax.grid(alpha=0.3)

    png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(png, dpi=130)
    plt.close(fig)


def check(d: dict) -> list[tuple[str, bool, str]]:
    k, o, cr = d["constants"], d["orders"], d["crossing"]
    gates = [
        ("G1 u* == 1.4559003e7 J/m³ (1e-4)", abs(k["u_star_Jm3"] / 1.4559003e7 - 1) < 1e-4, f"{k['u_star_Jm3']:.7e}"),
        ("G2 ship above u* == 12.6356 (±5e-4)", abs(o["ship_above_u_star"] - 12.6356) < 5e-4, f"{o['ship_above_u_star']:.4f}"),
        ("G3 ship above buildable == 15.24 (±0.01)", abs(o["ship_above_buildable"] - 15.24) < 0.01, f"{o['ship_above_buildable']:.4f}"),
        ("G4 A_QI == 3.717796e-62 (1e-6)", abs(k["A_qi"] / 3.717796e-62 - 1) < 1e-6, f"{k['A_qi']:.7e}"),
        ("G5 PEC volumetric headroom @0.7 nm == 1.85 ± 0.02 orders (roadmap ×71)", abs(o["pec_headroom_07nm_orders"] - 1.85) < 0.02, f"{o['pec_headroom_07nm_orders']:.3f}"),
        ("G6 F–R at τ=s/c vs PEC per-gap density ≈ ×1.44 ± 0.02 (roadmap coincidence)", abs(o["fr_over_pec_07nm_ratio"] - 1.44) < 0.02, f"{o['fr_over_pec_07nm_ratio']:.3f}"),
        ("G7 12 demand families loaded", len(d["panel2_demand"]) == 12, str(len(d["panel2_demand"]))),
        ("G8 P1 falsifier does NOT fire (min Γ_ρ ≥ 15)", not d["p1_falsifier"]["fires"], f"min Γ_ρ {d['p1_falsifier']['min_gamma_rho']:.2f}"),
        ("G9 Q-108 min Γ_ρ == 28.67 ± 0.02", abs(d["p1_falsifier"]["min_gamma_rho"] - 28.6678) < 0.02, f"{d['p1_falsifier']['min_gamma_rho']:.4f}"),
        ("G10 S1-A best floor 1.36e40 (POLY Mshell ext.) ± 1 %", abs(d["panel3_s1a_summary"]["POLY / Mshell_p (ext.)"]["best_floor"] / 1.3638e40 - 1) < 0.01,
         f"{d['panel3_s1a_summary']['POLY / Mshell_p (ext.)']['best_floor']:.4e}"),
        ("G11 S1-A TOV/POLY campaign-1 bests 4.19e40 / 1.43e40 ± 1 %",
         abs(d["panel3_s1a_summary"]["TOV / Mshell_t"]["best_floor"] / 4.191e40 - 1) < 0.01
         and abs(d["panel3_s1a_summary"]["POLY / Gamma_p"]["best_floor"] / 1.431e40 - 1) < 0.01,
         f"{d['panel3_s1a_summary']['TOV / Mshell_t']['best_floor']:.3e} / {d['panel3_s1a_summary']['POLY / Gamma_p']['best_floor']:.3e}"),
        ("G12 S1-A lever responses ≤ 0.35 orders (campaign-1 axes)",
         d["panel3_s1a_summary"]["TOV / Mshell_t"]["lever_response_orders"] <= 0.35
         and d["panel3_s1a_summary"]["POLY / Gamma_p"]["lever_response_orders"] <= 0.35,
         f"{d['panel3_s1a_summary']['TOV / Mshell_t']['lever_response_orders']:.3f} / {d['panel3_s1a_summary']['POLY / Gamma_p']['lever_response_orders']:.3f}"),
        ("G13 S1-B: null placeholder iff data/t2_search/demand absent",
         (d["panel3_s1b"]["curve"] is None) == (not d["inputs"]["s1b_dir_exists"]), d["panel3_s1b"]["status"]),
        ("G14 S1-B Q-108 row carries no number", d["panel3_s1b"]["q108_row"]["rho_req"] is None or d["panel3_s1b"]["curve"] is not None,
         str(d["panel3_s1b"]["q108_row"]["rho_req"])),
        ("G15 crossing zone EMPTY (no row within 12.6356 orders of u*)", not cr["any_row_in_zone"],
         f"nearest {cr['nearest_row']} Γ_ρ {cr['nearest_gamma_rho']:.2f}"),
    ]
    return gates


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", type=Path, default=OUT_DIR)
    ap.add_argument("--png-copy", type=Path, default=None, help="also copy the PNG here (e.g. next to the report)")
    a = ap.parse_args()
    d = build()
    a.out.mkdir(parents=True, exist_ok=True)
    png = a.out / "s1d_dashboard.png"
    render(d, png)
    (a.out / "s1d_dashboard.json").write_text(json.dumps(d, indent=1))
    if a.png_copy:
        a.png_copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(png, a.png_copy)
    print(f"wrote {a.out / 's1d_dashboard.json'} and {png}")
    cr = d["crossing"]
    print(f"crossing zone: {'ENTERED' if cr['any_row_in_zone'] else 'EMPTY'}; nearest {cr['nearest_row']} "
          f"Γ_ρ={cr['nearest_gamma_rho']:.3f} ({cr['nearest_orders_short_of_zone']:.2f} orders short of zone)")
    print(f"S1-B: {d['panel3_s1b']['status']} ({d['panel3_s1b']['detail']})")
    if a.check:
        gates = check(d)
        ok = True
        for name, p, det in gates:
            ok &= p
            print(f"[{'PASS' if p else 'FAIL'}] {name} — {det}")
        print(f"{sum(p for _, p, _ in gates)}/{len(gates)} PASS")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
