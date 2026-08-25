#!/usr/bin/env python3
"""P1-T2 (Q-18) — demand triple vs Ford-Roman ceiling vs N8 supply.

For every T2 family already on disk, tabulate the demand triple
(peak |T00| density, worldtube duration tau = Delta/(v c), wall thickness
Delta) and place it against (i) the Ford-Roman ceiling A/tau^4
(A = 3 hbar / 32 pi^2 c^3 = 3.7178e-62 J s^4 / m^3, docs/qi-analysis.md
section 1.2) and (ii) the N8 supply floor / buildable point.  Nothing new is
optimized; every density is an on-disk number of record (sources in
FAMILIES).  Pfenning-Ford heuristic caveats as in docs/qi-analysis.md.

Outputs: data/t2_demand/demand_vs_ceiling.json + .png
"""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "t2_demand"

HBAR, C = 1.0546e-34, 2.998e8
A_QI = 3 * HBAR / (32 * np.pi**2 * C**3)          # 3.7178e-62 J s^4 / m^3
V = 0.1                                            # all on-disk runs
VC = V * C

# Supply (N8 2026-08-06-floor-volumetric.md; P1-T1 t1_stress_tensor.json)
SUPPLY = {
    "N8 floor (0.7/0.52 nm, corrected)": 1.456e7,
    "N8 buildable (5/5 nm)": 3.615e4,
}
NEC_SUPPLY_PAIR_07 = 1.210e8       # |rho+p_z| flat Ir pair @0.7 nm (P1-T1)
SHIP = 700 * C**2                  # 6.29e19 J/m^3

# family: (|T00| peak J/m^3, |NEC_min| J/m^3, Delta m, source)
FAMILIES = {
    "lentz_smoothed champion": (2.2105e40, 5.990e41, 0.424,
        "td_s3_candidate.json / docs/qi-analysis.md (number of record)"),
    "gen_alcubierre best": (2.2010e39, 8.128e40, 4.20,
        "docs/qi-analysis.md container eval Ns=25"),
    "gen_alcubierre util-opt": (2.4451e39, None, 4.20,
        "qi_winners_eval.json Ns=33; Delta = family class value [est]"),
    "warp_shell_tov best": (1.4628e39, 8.898e40, 5.386,
        "qi_winners_eval.json Ns=33 + util30-seed4 (Rthick as Delta)"),
    "warp_shell_poly eos-floor": (6.03e38, 3.669e40, 5.0,
        "poly-gamma-rsf G=1.7/rsf=0.88 NEC (vetted); T00 [est] via TOV "
        "T00/NEC ratio 0.01644 -- NEC is the on-disk number"),
    "warp_shell const-density D3": (1.02e39, 6.2e40, 5.0,
        "D3 const floor (docs/poly-gamma-rsf-sweep.md); T00 [est] same ratio"),
}


def main() -> int:
    rows = []
    floor = SUPPLY["N8 floor (0.7/0.52 nm, corrected)"]
    for name, (t00, nec, dlt, src) in FAMILIES.items():
        tau0 = dlt / VC
        r = dict(family=name, t00=t00, nec=nec, delta_m=dlt, tau0_s=tau0,
                 src=src)
        for lbl, tau in (("fpo", tau0 / 3), ("nom", tau0), ("strict", 3 * tau0)):
            r[f"ceiling_{lbl}"] = A_QI / tau**4
            r[f"orders_above_ceiling_{lbl}"] = np.log10(t00 * tau**4 / A_QI)
        r["orders_above_supply_floor"] = np.log10(t00 / floor)
        r["orders_above_supply_buildable"] = np.log10(
            t00 / SUPPLY["N8 buildable (5/5 nm)"])
        if nec:
            r["orders_nec_above_nec_supply"] = np.log10(nec / NEC_SUPPLY_PAIR_07)
        rows.append(r)

    # supply-vs-ceiling crossing: tau where A/tau^4 = N8 floor
    tau_x = (A_QI / floor) ** 0.25
    ship_tau = (A_QI / SHIP) ** 0.25

    print(f"A = {A_QI:.4e} J s^4/m^3   (qi-analysis 3.7178e-62)")
    print(f"QI ceiling meets N8 floor at tau = {tau_x:.3e} s "
          f"(c tau = {C*tau_x*1e9:.2f} nm)")
    print(f"ship density {SHIP:.3e} J/m^3 QI-legal only for tau <= "
          f"{ship_tau:.3e} s (c tau = {C*ship_tau*1e12:.2f} pm)")
    for r in rows:
        print(f"{r['family']:<28} |T00|={r['t00']:.3e}  Delta={r['delta_m']:g} m"
              f"  tau0={r['tau0_s']:.2e} s  QI+{r['orders_above_ceiling_nom']:.1f}"
              f" (fpo +{r['orders_above_ceiling_fpo']:.1f})"
              f"  supply+{r['orders_above_supply_floor']:.1f}")

    # ---- plot ----
    fig, ax = plt.subplots(figsize=(8.4, 5.6))
    tau = np.logspace(-21, -5, 400)
    ax.loglog(tau, A_QI / tau**4, "k-", lw=1.5,
              label=r"Ford–Roman ceiling $A/\tau^4$")
    for (lbl, val), st in zip(SUPPLY.items(), ("-", "--")):
        ax.axhline(val, color="tab:green", ls=st, lw=1.2,
                   label=f"supply: {lbl} = {val:.2e}")
    ax.axhline(SHIP, color="tab:red", ls="-", lw=1.2,
               label=r"ship target 700 kg/m$^3$ = 6.3e19")
    mk = dict(zip(FAMILIES, "osD^vP"))
    for r in rows:
        ax.errorbar([r["tau0_s"]], [r["t00"]],
                    xerr=[[r["tau0_s"] * 2 / 3], [r["tau0_s"] * 2]],
                    fmt=mk[r["family"]], ms=7, capsize=3,
                    label=f"{r['family']} (+{r['orders_above_ceiling_nom']:.0f} orders)")
    ax.plot([tau_x], [floor], "g*", ms=12)
    ax.annotate(f"ceiling meets N8 floor\n$\\tau$={tau_x:.1e} s "
                f"(c$\\tau$={C*tau_x*1e9:.1f} nm)", (tau_x, floor),
                textcoords="offset points", xytext=(8, -28), fontsize=8)
    ax.set_xlabel(r"sampling / worldtube duration $\tau$ (s)")
    ax.set_ylabel(r"$|\rho|$ (J/m$^3$)")
    ax.set_title("T2 demand vs Ford–Roman ceiling vs N8 Casimir supply "
                 "(v = 0.1c, on-disk data)")
    ax.set_ylim(1e-40, 1e45)
    ax.grid(alpha=0.3, which="both")
    ax.legend(fontsize=7, loc="lower left", framealpha=0.9)
    fig.tight_layout()
    fig.savefig(OUT / "demand_vs_ceiling.png", dpi=160)

    (OUT / "demand_vs_ceiling.json").write_text(json.dumps(dict(
        A_qi=A_QI, v=V, tau_cross_supply_floor_s=tau_x,
        ship_density=SHIP, ship_tau_legal_s=ship_tau,
        supply=SUPPLY, nec_supply_pair_07nm=NEC_SUPPLY_PAIR_07,
        families=rows), indent=1))
    print(f"wrote {OUT}/demand_vs_ceiling.json + .png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
