#!/usr/bin/env python3
"""Q-69 -- graphene-on-Ir HYBRID (substrate-doped) overlayer: the one arm
Q-51 did not price.

Q-51 closed the undoped (mu = 0) graphene overlayer: x1.37 weaker than Ir
per occupied nm across the 1-35 eV source band, every placeable geometry
-0.13..-0.28 orders.  Q-69's literature sweep (report Sec.2) finds NO
measured eps(i xi) or Casimir data for graphene-on-METAL stacks; what IS
measured is the substrate charge transfer: graphene/Ir(111) sits ~0.1 eV
p-doped (Pletikosic PRL 102, 056808 (2009)), Pt/Cu-class contacts ~0.3 eV
(the brief's "Dirac-cone omega ~ 0.3 eV").  The polarization-tensor canon
(Klimchitskaya-Mostepanenko) says doping ENHANCES graphene's Casimir pull.
This script prices that enhancement on the T1 record path.

Doped Dirac-cone model (T = 0, Gamma -> 0, per the brief's F3 rider: static
equilibrium response only):

    sigma_intra(i xi) = e^2 mu / (pi hbar^2 xi)          [Drude, weight
                                                          D = e^2 mu/hbar^2]
    Pauli blocking removes the interband plateau below 2mu:
    sigma_blocked(i xi) = (2 sigma0/pi) arctan(2mu/(hbar xi))

    Delta chi_A(i xi) = [sigma_intra - sigma_blocked] / (eps0 xi)  >= 0

The two terms carry IDENTICAL spectral weight (int Drude = e^2 mu/2hbar^2 =
sigma0 * 2mu/hbar = int blocked plateau), so the doped model conserves the
f-sum by construction and stays under Q-51's rigorous ceiling.  The
enhancement over Model B is x/arctan(x), x = 2mu/(hbar xi): large only for
xi << 2mu.  With mu <= 0.3 eV the lever lives below 0.6 eV -- and the 0.7 nm
floor's energy lives at 1-35 eV (m03-forensics band).  That mismatch is the
whole result.

Arms (record path s = 0.7 nm, t* = 0.5203 nm, same TMM/conventions as Q-51):
    D1  sheet @ 0.338 nm physisorption height, mu = 0.1 eV (measured
        graphene/Ir(111))                                   [physical]
    D2  same, mu = 0.3 eV (brief's number = Pt/Cu-class)    [physical-generous]
    D3  slab 0.335 nm on each face, mu = 0.3 eV             [physical-generous]
    D4  sheet @ standoff, mu = 1.0 eV (electrolyte-gating record; a sealed
        0.7 nm vacuum stack cannot be gated)                [ceiling]
    D5  zero-volume zero-standoff sheet, mu = 0.3 eV        [ceiling, Q-34 class]
    D6  same, mu = 1.0 eV, blocking OFF (brief-literal "add a Drude term";
        violates the f-sum)                                 [double ceiling]

Gate (queue Q-69): PASS iff a PHYSICAL arm gains > +0.05 orders vs bare Ir.

Usage:
    python scripts/t1_q69_doped_graphene.py --check     # pin battery
    python scripts/t1_q69_doped_graphene.py --all --json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from t1_floor_volumetric import NM, VAC, e_add, eps_ir, u_of          # noqa: E402
from t1_graphene_ir import (                                          # noqa: E402
    BAND_MEDIAN_EV, E_CH, EPS0, H_PHYSISORB_NM, HBAR, ORDERS_REC, S_REC_NM,
    SIGMA0, T_G_NM, T_REC_NM, U_REC, chi_A_B, chi_A_ceiling, e_add_coated,
    period_coated, rad)

MU_IR_EV = 0.1      # measured graphene/Ir(111) Dirac-point shift (ARPES)
MU_BRIEF_EV = 0.3   # brief's Dirac-cone scale = Pt/Cu-class charge transfer
MU_GATE_EV = 1.0    # electrolyte-gating record class (unbuildable here)

# Q-51 artifact cross-pins (data/artifacts/q51/graphene_ir.json, committed)
Q51_P2_RATIO = 0.524267       # undoped sheet @ standoff, u/u0
Q51_C1_RATIO = 1.441368       # undoped zero-volume zero-standoff sheet

OUT_JSON = ROOT / "data" / "artifacts" / "q69" / "doped_graphene.json"


def chi_A_doped(mu_ev, blocked=True):
    """Areal susceptibility of the doped sheet: Model B + Dirac Drude term.

    blocked=False drops the Pauli-blocking subtraction (the brief-literal
    'add a Drude term' reading) -- it double-counts spectral weight and is
    carried only as a ceiling bracket."""
    mu = mu_ev * E_CH
    wc = 2.0 * mu / HBAR                              # rad/s
    def chi(xi):
        xi = np.asarray(xi, float)
        s_intra = E_CH ** 2 * mu / (np.pi * HBAR ** 2 * xi)
        s_block = (2.0 * SIGMA0 / np.pi) * np.arctan(wc / xi) if blocked else 0.0
        return chi_A_B(xi) + (s_intra - s_block) / (EPS0 * xi)
    return chi


# =========================================================================
# pin battery
# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(name, a, b, rtol, note=""):
        nonlocal ok
        dev = abs(a / b - 1.0) if b != 0 else abs(a - b)
        good = dev <= rtol
        ok = ok and good
        if verbose:
            print(f"  [{'PASS' if good else 'FAIL'}] {name}: {a:.6e} vs "
                  f"{b:.6e} (dev {dev:.2e}, tol {rtol:.0e}) {note}")
        return good

    print("=== Q-69 pin battery ===")
    xg = np.geomspace(rad(0.02), rad(500.0), 400)

    # P1: mu -> 0 recovers Model B exactly
    d0 = chi_A_doped(1e-9)(xg)
    gate("P1 mu->0 limit == Model B (max rel dev)",
         float(np.max(np.abs(d0 / chi_A_B(xg) - 1.0))) + 1.0, 1.0, 1e-9)

    # P2: f-sum closure -- Drude and blocked weights cancel at high xi
    x_hi = rad(100.0)
    mu = MU_BRIEF_EV * E_CH
    intra = E_CH ** 2 * mu / (np.pi * HBAR ** 2 * x_hi) / (EPS0 * x_hi)
    resid = float(chi_A_doped(MU_BRIEF_EV)(x_hi) - chi_A_B(x_hi))
    gate("P2 high-xi residual / raw Drude term at 100 eV (want ~x^2/3)",
         resid / intra, (2 * MU_BRIEF_EV / 100.0) ** 2 / 3.0, 2e-2,
         "sum rule conserved")

    # P3: doped model respects Q-51's f-sum ceiling at every xi
    r3 = float(np.max(chi_A_doped(MU_GATE_EV)(xg) / chi_A_ceiling(xg)))
    good = r3 <= 1.0
    ok = ok and good
    print(f"  [{'PASS' if good else 'FAIL'}] P3 doped(mu=1 eV) <= ceiling "
          f"everywhere (max ratio {r3:.4f})")

    # P4: enhancement is monotone >= 1 (x/arctan x >= 1)
    r4 = float(np.min(chi_A_doped(MU_BRIEF_EV)(xg) / chi_A_B(xg)))
    good = r4 >= 1.0 - 1e-12
    ok = ok and good
    print(f"  [{'PASS' if good else 'FAIL'}] P4 doping never lowers chi_A "
          f"(min ratio {r4:.6f})")

    # P5: record floor reproduces the committed number
    u_rec, _, _ = u_of(S_REC_NM, T_REC_NM, tun="worst", srm=True, m=24, n=64)
    gate("P5 u_record", u_rec, U_REC, 1e-6)

    # P6: undoped sheet arm reproduces the committed Q-51 P2 ratio
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, 24, 64)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    e = e_add_coated(S_REC_NM, T_REC_NM, chi_A_B, 0.005, H_PHYSISORB_NM, 24, 64)
    u = abs(e) / (period_coated(S_REC_NM, T_REC_NM, 0.005, H_PHYSISORB_NM) * NM)
    gate("P6 undoped sheet@standoff u/u0 == Q-51 artifact",
         u / u0, Q51_P2_RATIO, 1e-4)

    print(f"=== pin battery: {'ALL PASS' if ok else 'FAILURES'} ===")
    return ok


# =========================================================================
# eps / chi tables
# =========================================================================
def eps_table(json_out=None):
    print("\n=== doping enhancement of chi_A(i xi) vs the floor band ===")
    rows = []
    print(f"{'xi [eV]':>8} {'x0.1/undoped':>13} {'x0.3/undoped':>13} "
          f"{'x1.0/undoped':>13} {'Ir/(doped0.3)':>14}")
    for ev in (0.1, 0.3, 0.6, 1.0, BAND_MEDIAN_EV, 15.0, 31.2):
        x = rad(ev)
        cb = float(chi_A_B(x))
        f1 = float(chi_A_doped(MU_IR_EV)(x)) / cb
        f3 = float(chi_A_doped(MU_BRIEF_EV)(x)) / cb
        f10 = float(chi_A_doped(MU_GATE_EV)(x)) / cb
        ir_per = (float(eps_ir(x)) - 1.0) * T_G_NM * NM   # Ir chi_A per t_g
        ratio = ir_per / (f3 * cb)
        rows.append(dict(ev=ev, boost_mu01=f1, boost_mu03=f3, boost_mu10=f10,
                         ir_over_doped03=ratio))
        print(f"{ev:8.1f} {f1:13.4f} {f3:13.4f} {f10:13.4f} {ratio:14.3f}")
    print("  Ir/(doped0.3): Ir's chi_A per 0.335 nm of thickness over the")
    print("  mu=0.3 eV sheet's -- >1 means Ir still wins per occupied nm.")
    if json_out is not None:
        json_out["chi_table"] = rows
    return rows


# =========================================================================
# floor arms
# =========================================================================
def floor_arms(m=24, n=64, json_out=None):
    print("\n=== delta-u on the record path (s = 0.7 nm, t* = 0.5203 nm) ===")
    e0 = e_add(S_REC_NM, T_REC_NM, None, VAC, m, n)
    u0 = abs(e0) / ((S_REC_NM + T_REC_NM) * NM)
    print(f"  bare baseline u0 = {u0:.6e} J/m^3")
    arms = [
        ("D1 sheet @ 0.338 nm, mu = 0.1 eV (measured gr/Ir(111))",
         chi_A_doped(MU_IR_EV), 0.005, H_PHYSISORB_NM, "physical"),
        ("D2 sheet @ 0.338 nm, mu = 0.3 eV (brief / Pt-class)",
         chi_A_doped(MU_BRIEF_EV), 0.005, H_PHYSISORB_NM, "physical"),
        ("D3 slab 0.335 nm on each face, mu = 0.3 eV",
         chi_A_doped(MU_BRIEF_EV), T_G_NM, 0.0, "physical"),
        ("D4 sheet @ standoff, mu = 1.0 eV (gating record, unbuildable)",
         chi_A_doped(MU_GATE_EV), 0.005, H_PHYSISORB_NM, "ceiling"),
        ("D5 zero-volume zero-standoff sheet, mu = 0.3 eV",
         chi_A_doped(MU_BRIEF_EV), 0.005, 0.0, "ceiling"),
        ("D6 same, mu = 1.0 eV, blocking OFF (f-sum-violating)",
         chi_A_doped(MU_GATE_EV, blocked=False), 0.005, 0.0, "ceiling"),
    ]
    rows = []
    print(f"\n{'arm':<58} {'u/u0':>8} {'d orders':>9} {'class':>9}")
    for lab, chi, tg, h, cls in arms:
        e = e_add_coated(S_REC_NM, T_REC_NM, chi, tg, h, m, n)
        per = period_coated(S_REC_NM, T_REC_NM, tg, h)
        u = abs(e) / (per * NM)
        d = float(np.log10(u / u0))
        rows.append(dict(arm=lab, u_ratio=u / u0, d_orders=d, klass=cls,
                         orders_on_record_path=ORDERS_REC - d))
        print(f"{lab:<58} {u / u0:8.4f} {d:+9.4f} {cls:>9}")

    print(f"\n  Q-51 undoped cross-pins: sheet@standoff {Q51_P2_RATIO:.4f} "
          f"(-0.2804), zero-volume {Q51_C1_RATIO:.4f} (+0.1588)")
    phys = [r for r in rows if r["klass"] == "physical"]
    best = max(phys, key=lambda r: r["d_orders"])
    gate_pass = best["d_orders"] > 0.05
    print(f"\n  GATE (> +0.05 orders on a physical arm): "
          f"{'PASS' if gate_pass else 'FAIL'} "
          f"(best physical {best['d_orders']:+.4f}, {best['arm'][:40]})")
    if json_out is not None:
        json_out["floor"] = dict(u0=u0, arms=rows, gate_pass=gate_pass,
                                 best_physical_d_orders=best["d_orders"])
    return gate_pass, rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--eps", action="store_true")
    ap.add_argument("--floor", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    out = {"spec": "Q-69 doped graphene-on-Ir overlayer", "work_date":
           "2026-08-29", "mu_ev": dict(measured_ir=MU_IR_EV,
                                       brief=MU_BRIEF_EV, gating=MU_GATE_EV)}
    rc = 0
    if a.check or a.all:
        out["check_pass"] = check()
        rc = 0 if out["check_pass"] else 1
    if a.eps or a.all:
        eps_table(out)
    if a.floor or a.all:
        gate_pass, _ = floor_arms(json_out=out)
        out["gate_pass"] = gate_pass
    if a.json:
        OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
        OUT_JSON.write_text(json.dumps(out, indent=1))
        print(f"\nartifact -> {OUT_JSON.relative_to(ROOT)}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
