#!/usr/bin/env python3
"""S1-D: the supply-vs-demand crossing chart (docs/s1-vdb-design.md; ADR-004
Task S1-D). Pure-CPU, no Docker/Octave. Combines numbers of record:

  SUPPLY (J/m^3, N8 floor-volumetric + Q-18 stress tensor):
    - certified static-Casimir floor (0.7 nm Ir stack)  1.456e7  (component)
    - buildable today (5 nm Ir stack)                   3.615e4
    - target: 700 kg/m^3 = 6.291e19
  DEMAND (J/m^3, T2 families at their own wall-crossing time, Q-18):
    - lentz_smoothed champion   2.2105e40
    - gen_alcubierre best       2.2010e39
    - warp_shell_tov best       1.4628e39
    - warp_shell_poly eos-floor 6.03e38
  QI CEILING (Ford-Roman at transport durations): rho >= -A/tau^4, A=3.718e-62
  S1-A floors (J/m^3, this wave): 1.43e40 - 7.95e40 (positive-energy branch).

Outputs (under --out):
  crossing_chart.json  — the chart rows + orders-of-magnitude deltas
  crossing_chart.png   — log10 bar chart (if matplotlib available)

Orders are log10(target/x) style: "orders short of ship" = log10(6.291e19 / |x|)
for supplies; "orders above supply" = log10(|demand| / supply_floor).
"""
import argparse
import json
import math
from pathlib import Path

C = 2.99792458e8
A_QI = 3.718e-62          # J s^4 / m^3 (Ford-Roman, qi-analysis value)
SHIP = 6.291e19           # J/m^3 == 700 kg/m^3
SUPPLY_CERT = 1.456e7     # N8 certified floor, 0.7 nm Ir stack (component)
SUPPLY_BUILD = 3.615e4    # N8 buildable, 5 nm Ir stack
SUPPLY_DARK = 1.8e-9      # ~10^-26 kg/m^3 cosmic (order-of-magnitude)

DEMANDS = [
    ("lentz_smoothed champion", 2.2105e40),
    ("gen_alcubierre best", 2.2010e39),
    ("warp_shell_tov best", 1.4628e39),
    ("warp_shell_poly eos-floor", 6.03e38),
]
S1A_FLOORS = [
    ("S1-A TOV best floor", 4.19e40),
    ("S1-A POLY best floor", 1.43e40),
]


def qi_ceiling_at(tau_s: float) -> float:
    """Ford-Roman ceiling density (J/m^3) sustainable for duration tau."""
    return -A_QI / tau_s ** 4


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("data/t2_search/s1d"))
    ap.add_argument("--tau-walls", default="1e-8,1e-6,1e-4",
                    help="wall-crossing durations (s) for the QI line")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    rows = []
    def add(label, val, kind):
        rows.append({"label": label, "value": val, "kind": kind})

    for lab, v in [("certified Casimir floor (0.7 nm)", SUPPLY_CERT),
                   ("buildable today (5 nm)", SUPPLY_BUILD),
                   ("dark energy (cosmological)", SUPPLY_DARK),
                   ("SHIP target (700 kg/m3)", SHIP)]:
        add(lab, v, "supply" if v < SHIP else "target")

    for lab, v in DEMANDS:
        add(lab, v, "demand")
    for lab, v in S1A_FLOORS:
        add(lab, v, "s1a")

    for ts in (float(x) for x in args.tau_walls.split(",")):
        add(f"QI ceiling @ tau={ts:.0e}s", qi_ceiling_at(ts), "qi")

    # orders bookkeeping
    orders = {
        "ship_above_cert_floor": math.log10(SHIP / SUPPLY_CERT),      # ~12.64
        "ship_above_buildable": math.log10(SHIP / SUPPLY_BUILD),      # ~15.24
        "dark_energy_below_ship": math.log10(SHIP / SUPPLY_DARK),     # ~28
        "worst_demand_above_cert": math.log10(max(v for _, v in DEMANDS) / SUPPLY_CERT),
        "best_demand_above_cert": math.log10(min(v for _, v in DEMANDS) / SUPPLY_CERT),
        "s1a_best_floor_orders_above_zero": math.log10(min(v for _, v in S1A_FLOORS)),
        "qi_ceiling_at_1us_orders_below_ship":
            math.log10(SHIP / abs(qi_ceiling_at(1e-6))),
    }

    chart = {"rows": rows, "orders": orders, "unit": "J/m^3",
             "note": "log10 magnitudes; demand/floor values are the most-violating "
                     "NEC density the metric requires at its own wall-crossing time"}
    (args.out / "crossing_chart.json").write_text(
        json.dumps(chart, indent=2) + "\n")

    print("=== S1-D supply-vs-demand crossing chart (J/m^3, log10) ===")
    for r in rows:
        if r["value"] >= 0:
            print(f"  {r['label']:38s} {math.log10(max(r['value'],1e-300)):8.2f}  "
                  f"[{r['kind']}]")
        else:
            print(f"  {r['label']:38s}      -   [{r['kind']}]")
    print("\norders:")
    for k, v in orders.items():
        print(f"  {k:34s} {v:8.2f}")

    # plot if available
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        labels = [r["label"] for r in rows]
        vals = [math.log10(max(abs(r["value"]), 1e-300)) for r in rows]
        kinds = [r["kind"] for r in rows]
        colors = {"supply": "tab:blue", "target": "tab:red", "demand": "tab:orange",
                  "s1a": "tab:purple", "qi": "tab:green"}
        fig, ax = plt.subplots(figsize=(11, 6))
        bars = ax.barh(range(len(rows)), vals, color=[colors.get(k, "gray") for k in kinds])
        ax.set_yticks(range(len(rows)), labels)
        ax.set_xlabel("log10 |density| (J/m^3)")
        ax.invert_yaxis()
        ax.axvline(math.log10(SHIP), color="tab:red", ls="--", lw=1.2)
        ax.text(math.log10(SHIP), len(rows) - 0.5, " ship 700 kg/m3", color="tab:red")
        for i, v in enumerate(vals):
            ax.text(v + 0.1, i, f"{v:.1f}", va="center", fontsize=8)
        ax.set_title("S1-D supply-vs-demand crossing chart (log10 J/m^3)")
        fig.tight_layout()
        fig.savefig(args.out / "crossing_chart.png", dpi=130)
        print(f"\nwrote {args.out}/crossing_chart.png")
    except Exception as e:  # noqa: BLE001 — plot is optional
        print(f"\nplot unavailable: {e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
