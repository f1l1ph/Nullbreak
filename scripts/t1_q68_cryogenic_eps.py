#!/usr/bin/env python3
"""Q-68: does CRYOGENIC eps(i xi) deepen the T1 Lifshitz floor at s = 0.7 nm?

Literature audit companion (report:
data/research/agent_reports/theorist/2026-08-29-q68-cryogenic-ir.md).

The audit found that essentially NO tabulated eps(omega) at T < 50 K exists
for Ir, and that for Au / the elemental superconductors the ONLY low-T
modifications documented anywhere in the 2010-2026 literature are

  (M1) the Drude relaxation rate freezing out,  gamma -> gamma_0 / RRR
       [Bimonte, PRA 99, 052507 (2019), Eq. (5) and Sec. II; Padalka &
        Shklyarevskii 1961 via Olmon et al., PRB 86, 235147 (2012):
        gamma_ep 1.94e13 -> 0.74e13 s^-1 from 295 K to 82 K];
  (M2) the plasma frequency creeping up with lattice contraction,
       wp ∝ sqrt(n) ∝ V^-1/2  (both Bimonte 2019 and Norte-class analyses
       NEGLECT this; it is included here as a generosity term);
  (M3) the BCS gap opening below ~2 Delta(0) (Mattis-Bardeen), which for
       Nb/Ta/V/Al/NbTiN lives at hbar xi < 5 meV.

This script prices all three at the repo's 0.7 nm floor separation, with the
key structural observation that makes the answer material-independent:

  ***  the gamma -> 0 limit of the Drude eps(i xi) IS the T = 0 two-fluid
       (Casimir-Gorter / plasma) superconductor,  eps = eps_core + wp^2/xi^2.
       So E(gamma = 0) / E(gamma = gamma_0) is a strict CEILING on what any
       amount of carrier-scattering freeze-out OR superconducting condensation
       can buy, within Drude/two-fluid physics.  ***

and, above that, a model-free bracket: replace the Fresnel r's below a cutoff
xi_s by their PEC values (|r| = 1, the largest any reflection can be) or by
zero (the smallest).  Since |r| <= 1 always, that BRACKETS every conceivable
modification of eps below xi_s -- Mattis-Bardeen included.

F3: this is static, T-independent-at-T=0 Lifshitz theory throughout.  No
sampling function, no energy extraction, no QI claim.  A negative free energy
per unit area is the ordinary Casimir attraction, not a QI violation.

Usage:
    python scripts/t1_q68_cryogenic_eps.py --check     # gate battery (~2 min)
    python scripts/t1_q68_cryogenic_eps.py --all --json data/artifacts/q68/floor.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
from scipy import integrate

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import lifshitz_ref as LR                                    # noqa: E402

HBAR, C, K_B = LR.HBAR, LR.C, LR.K_B
EV = 1.602176634e-19
S_FLOOR = 0.7e-9                       # the repo floor separation
GATE_ORDERS = 0.05                     # pre-registered Q-68 gate

# --- cryogenic inputs, all sourced -----------------------------------------
# Integrated linear thermal contraction 293 K -> 4 K.  Au: the classic
# cryogenic-materials value ~0.32 % (Corruccini & Gniewek, NBS Monograph 29,
# 1961; same class as Cu 0.324 %).  Ir: scaled by the room-T expansivity ratio
# alpha_Ir/alpha_Au = 6.4e-6 / 14.2e-6 -> ~0.14 %.  n ∝ V^-1 so
# d ln wp = -(3/2) d ln L.
DL_L = {"Au": 3.2e-3, "Ir": 1.4e-3}

# BCS gaps: Delta(0) = 1.76 k_B Tc
TC_K = {"Nb": 9.25, "Ta": 4.47, "V": 5.40, "Al": 1.20, "NbTiN": 14.2}


def delta0_eV(tc):
    return 1.76 * K_B * tc / EV


def xi_of_eV(e):
    return e * EV / HBAR


# ---------------------------------------------------------------------------
# eps models: the repo models of record, with gamma and wp exposed
# ---------------------------------------------------------------------------
def eps_au_g(gamma=5.32e13, wp=1.37e16):
    """Repo `lifshitz_ref.eps_au` with gamma / wp exposed.

    gamma = 0 is the T = 0 two-fluid / plasma superconductor."""
    def f(xi):
        xi = np.asarray(xi, dtype=float)
        return 1.0 + wp**2 / (xi * (xi + gamma))
    return f


def eps_ir_g(gamma=LR.IR_G, wp=LR.IR_WP):
    """Repo `lifshitz_ref.eps_ir` (Drude + 4 oscillators) with gamma / wp
    exposed.  The 4 bound oscillators are UNTOUCHED -- interband transitions
    at 0.7-73 eV do not freeze out at 4 K."""
    def f(xi):
        xi = np.asarray(xi, dtype=float)
        out = 1.0 + wp**2 / (xi * (xi + gamma))
        for c, w in zip(LR.IR_C, LR.IR_W):
            out = out + c / (1.0 + (xi / w)**2)
        return out
    return f


MODELS = {"Au": eps_au_g, "Ir": eps_ir_g}
GAMMA0 = {"Au": 5.32e13, "Ir": LR.IR_G}
WP0 = {"Au": 1.37e16, "Ir": LR.IR_WP}


# ---------------------------------------------------------------------------
# Lifshitz energy, with an optional low-frequency reflection override
# ---------------------------------------------------------------------------
LX = np.linspace(np.log(1e11), np.log(1e19), 400)
LK = np.linspace(np.log(1e4), np.log(1e12), 400)


def E_per_A(d, eps_fn, xi_s=0.0, mode=None):
    """Casimir energy per unit area (J/m^2, negative) at gap d.

    Identical grids and Fresnel algebra to `lifshitz_ref.lifshitz_E_per_A`
    (so every ratio taken here is common-mode cancelled to leading order).
    For xi < xi_s the reflection coefficients are overridden:
        mode="pec"    -> r_TM^2 = r_TE^2 = 1   (largest possible)
        mode="vac"    -> r_TM^2 = r_TE^2 = 0   (smallest possible)
    Since |r| <= 1 for any passive medium, those two BRACKET any modification
    of eps below xi_s (Mattis-Bardeen, two-fluid, anything)."""
    XX, KK = np.meshgrid(LX, LK, indexing="ij")
    xi, k = np.exp(XX), np.exp(KK)
    e = eps_fn(xi)
    k0 = xi / C
    kap = np.sqrt(k**2 + k0**2)
    kap1 = np.sqrt(k**2 + e * k0**2)
    rTM2 = ((e * kap - kap1) / (e * kap + kap1))**2
    rTE2 = ((kap - kap1) / (kap + kap1))**2
    if mode is not None and xi_s > 0.0:
        m = xi < xi_s
        v = 1.0 if mode == "pec" else 0.0
        rTM2 = np.where(m, v, rTM2)
        rTE2 = np.where(m, v, rTE2)
    x = np.exp(-2 * kap * d)
    f = (np.log1p(-rTM2 * x) + np.log1p(-rTE2 * x)) * k * k * xi
    inner = integrate.trapezoid(f, LK, axis=1)
    return HBAR / (4 * np.pi**2) * integrate.trapezoid(inner, LX)


def orders(e_new, e_ref):
    """log10 |E_new| / |E_ref| -- positive = DEEPER floor = enhancement."""
    return float(np.log10(abs(e_new) / abs(e_ref)))


# ---------------------------------------------------------------------------
class Gates:
    def __init__(self):
        self.n = 0
        self.bad = 0

    def __call__(self, name, val, lo, hi):
        self.n += 1
        ok = (lo <= val <= hi)
        self.bad += (not ok)
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {val:.6g} "
              f"in [{lo:.6g}, {hi:.6g}]")
        return ok


# ---------------------------------------------------------------------------
def run(seps=(S_FLOOR,), verbose=True):
    out = {"separations_m": list(seps), "gate_orders": GATE_ORDERS,
           "materials": {}, "bracket": {}, "thermal": {}}
    for mat in ("Au", "Ir"):
        mk, g0, wp0 = MODELS[mat], GAMMA0[mat], WP0[mat]
        rows = []
        for s in seps:
            base = E_per_A(s, mk(gamma=g0, wp=wp0))
            r = {"s_nm": s * 1e9, "E0_Jm2": base, "cases": []}

            def case(label, fn, note="", role="physical"):
                e = E_per_A(s, fn)
                r["cases"].append({"case": label, "E_Jm2": e, "role": role,
                                   "d_orders": orders(e, base), "note": note})

            # M1: relaxation freeze-out (RRR ladder); RRR = inf IS the
            #     T = 0 two-fluid / plasma superconductor.
            for rrr in (2.62, 3.0, 10.0, 100.0, 1000.0):
                case(f"M1 gamma/RRR, RRR={rrr:g}", mk(gamma=g0 / rrr, wp=wp0),
                     "Bimonte 2019 Eq.(5) convention")
            case("M1 gamma=0 (T=0 two-fluid / plasma CEILING)",
                 mk(gamma=0.0, wp=wp0),
                 "strict ceiling on scattering freeze-out AND condensation")
            # M2: lattice contraction 293 K -> 4 K
            dl = DL_L[mat]
            wpc = wp0 * (1.0 + 1.5 * dl)
            case(f"M2 wp x (1+1.5*dL/L), dL/L={dl:.1e}",
                 mk(gamma=g0, wp=wpc), "thermal contraction, n ∝ V^-1")
            case("M2b wp x 1.05 (5x-generous contraction)",
                 mk(gamma=g0, wp=wp0 * 1.05), "generosity stress test",
                 role="generosity")
            # combined maximally generous cryogenic case
            case("MAX generous: gamma=0 AND contracted wp",
                 mk(gamma=0.0, wp=wpc), "M1 ceiling + M2 together")
            rows.append(r)
        out["materials"][mat] = rows

    # model-free bracket: PEC / vacuum below xi_s
    for mat in ("Au", "Ir"):
        base = E_per_A(S_FLOOR, MODELS[mat](gamma=GAMMA0[mat], wp=WP0[mat]))
        b = []
        # role: "physical"   = a real BCS gap edge for a real superconductor
        #       "generosity" = 10x that, granted for free
        #       "control"    = dynamic-range limb, NOT a cryogenic claim
        #                      (1 eV = 11 600 K; no cryogenic physics there).
        #                      Excluded from the gate by construction; present
        #                      only to prove the bracket is not degenerate.
        cuts = [("Al 2Delta", 2 * delta0_eV(TC_K["Al"]), "physical"),
                ("Ta 2Delta", 2 * delta0_eV(TC_K["Ta"]), "physical"),
                ("V 2Delta", 2 * delta0_eV(TC_K["V"]), "physical"),
                ("Nb 2Delta", 2 * delta0_eV(TC_K["Nb"]), "physical"),
                ("NbTiN 2Delta", 2 * delta0_eV(TC_K["NbTiN"]), "physical"),
                ("10x Nb 2Delta", 20 * delta0_eV(TC_K["Nb"]), "generosity"),
                ("1 eV (= 11600 K; NOT cryogenic)", 1.0, "control"),
                ("10 eV (NOT cryogenic)", 10.0, "control")]
        for label, e_ev, role in cuts:
            xs = xi_of_eV(e_ev)
            ep = E_per_A(S_FLOOR, MODELS[mat](gamma=GAMMA0[mat], wp=WP0[mat]),
                         xi_s=xs, mode="pec")
            ev = E_per_A(S_FLOOR, MODELS[mat](gamma=GAMMA0[mat], wp=WP0[mat]),
                         xi_s=xs, mode="vac")
            b.append({"cut": label, "E_cut_eV": e_ev, "xi_s_rad_s": xs,
                      "role": role,
                      "E_pec_Jm2": ep, "E_vac_Jm2": ev,
                      "d_orders_pec": orders(ep, base),
                      "d_orders_vac": orders(ev, base)})
        out["bracket"][mat] = {"E0_Jm2": base, "cuts": b}

    # Matsubara temperature ladder (the OTHER way T enters Lifshitz)
    for mat in ("Au", "Ir"):
        fn = MODELS[mat](gamma=GAMMA0[mat], wp=WP0[mat])
        e0, info = LR.lifshitz_E_per_A_T0_matsubara(S_FLOOR, fn, T_ref=300.0)
        row = {"E_T0_Jm2": e0, "richardson_p": info["p"], "T": []}
        for T in (300.0, 77.0, 20.0, 4.0):
            eT = LR.lifshitz_E_per_A_T(S_FLOOR, fn, T)
            row["T"].append({"T_K": T, "E_Jm2": eT, "ratio_to_T0": eT / e0,
                             "d_orders_vs_300K": None})
        e300 = row["T"][0]["E_Jm2"]
        for t in row["T"]:
            t["d_orders_vs_300K"] = orders(t["E_Jm2"], e300)
        out["thermal"][mat] = row

    # headline.  The gate is pre-registered at s = 0.7 nm and scored over the
    # rows whose underlying physics is DOCUMENTED at T < 50 K ("physical") plus
    # the deliberately over-generous ones ("generosity").  "control" rows are
    # dynamic-range limbs of the bracket, not cryogenic claims, and are
    # excluded by construction -- they are reported separately.
    allo, ctrl = [], []
    for mat, rows in out["materials"].items():
        for r in rows:
            if abs(r["s_nm"] - S_FLOOR * 1e9) > 1e-9:
                continue                      # gate is at the 0.7 nm floor
            for c in r["cases"]:
                (ctrl if c["role"] == "control" else allo).append(
                    (c["d_orders"], f"{mat}: {c['case']}", c["role"]))
    for mat, bb in out["bracket"].items():
        for c in bb["cuts"]:
            (ctrl if c["role"] == "control" else allo).append(
                (c["d_orders_pec"], f"{mat}: PEC below {c['cut']}", c["role"]))
    for mat, tr in out["thermal"].items():
        for t in tr["T"]:
            allo.append((t["d_orders_vs_300K"],
                         f"{mat}: Matsubara T={t['T_K']:g} K", "physical"))
    allo.sort(reverse=True)
    ctrl.sort(reverse=True)
    phys = [a for a in allo if a[2] == "physical"]
    out["max_enhancement_orders"] = allo[0][0]
    out["max_enhancement_case"] = allo[0][1]
    out["max_physical_orders"] = phys[0][0]
    out["max_physical_case"] = phys[0][1]
    out["gate_fires"] = bool(allo[0][0] < GATE_ORDERS)
    out["ranked"] = [{"d_orders": a, "case": b, "role": c} for a, b, c in allo]
    out["controls"] = [{"d_orders": a, "case": b} for a, b, _ in ctrl]
    if verbose:
        report(out)
    return out


def report(o):
    print("=" * 78)
    print("Q-68  CRYOGENIC eps -> LIFSHITZ FLOOR AT s = 0.7 nm")
    print("=" * 78)
    for mat, rows in o["materials"].items():
        for r in rows:
            print(f"\n{mat}  s = {r['s_nm']:.3g} nm   "
                  f"E_300K = {r['E0_Jm2']:.6e} J/m^2")
            for c in r["cases"]:
                print(f"    {c['case']:52s} E = {c['E_Jm2']:.6e}  "
                      f"d = {c['d_orders']:+.3e} orders")
    print("\n--- model-free bracket: r -> PEC (max) / 0 (min) below xi_s ---")
    for mat, bb in o["bracket"].items():
        print(f"\n{mat}  E_300K = {bb['E0_Jm2']:.6e} J/m^2")
        for c in bb["cuts"]:
            print(f"    cut {c['cut']:26s} ({c['E_cut_eV']:.3e} eV) "
                  f"PEC {c['d_orders_pec']:+.3e} / "
                  f"VAC {c['d_orders_vac']:+.3e} orders")
    print("\n--- Matsubara temperature ladder (0.7 nm) ---")
    for mat, tr in o["thermal"].items():
        print(f"\n{mat}  E(T=0, Richardson) = {tr['E_T0_Jm2']:.6e} J/m^2 "
              f"(p = {tr['richardson_p']:.3f})")
        for t in tr["T"]:
            print(f"    T = {t['T_K']:6.1f} K   E = {t['E_Jm2']:.8e}   "
                  f"E/E(0) = {t['ratio_to_T0']:.8f}   "
                  f"vs 300 K: {t['d_orders_vs_300K']:+.3e} orders")
    print("\n--- dynamic-range CONTROLS (not cryogenic physics, not gated) ---")
    for c in o["controls"]:
        print(f"    {c['d_orders']:+.3e}  {c['case']}")
    print("\n" + "=" * 78)
    print(f"MAX PHYSICAL     = {o['max_physical_orders']:+.4e} orders "
          f"({o['max_physical_case']})")
    print(f"MAX incl. generosity = {o['max_enhancement_orders']:+.4e} orders "
          f"({o['max_enhancement_case']})")
    print(f"GATE (+{GATE_ORDERS} orders, s = 0.7 nm): "
          f"{'FIRES -> cryogenic operation is COST-ONLY' if o['gate_fires'] else 'DOES NOT FIRE -> flag for follow-up'}")
    print("=" * 78)


# ---------------------------------------------------------------------------
def check() -> int:
    g = Gates()
    print("P0  baselines reproduce lifshitz_ref exactly (same grids)")
    for mat, fn in (("Au", LR.eps_au), ("Ir", LR.eps_ir)):
        a = E_per_A(S_FLOOR, fn)
        b = LR.lifshitz_E_per_A(S_FLOOR, fn)
        g(f"{mat} E_per_A vs lifshitz_E_per_A rel dev", abs(a / b - 1),
          0.0, 1e-12)

    print("P1  the Q-9 committed Ir pin at 5 nm (4.129e-4 J/m^2, 4 s.f.)")
    e5 = E_per_A(5e-9, LR.eps_ir)
    g("Ir |E| @ 5 nm / 4.129e-4", abs(e5) / 4.129e-4, 0.999, 1.001)

    print("P2  PEC self-check: eps -> huge reproduces the PEC formula")
    huge = E_per_A(S_FLOOR, lambda xi: np.full_like(np.asarray(xi, float),
                                                    1e10))
    g("E(eps=1e10)/PEC(0.7 nm)", huge / LR.pec(S_FLOOR), 0.99, 1.01)

    print("P3  bracket is a bracket: VAC <= physical <= PEC in |E|")
    fn = MODELS["Ir"](gamma=GAMMA0["Ir"], wp=WP0["Ir"])
    base = E_per_A(S_FLOOR, fn)
    xs = xi_of_eV(1.0)
    ep = E_per_A(S_FLOOR, fn, xi_s=xs, mode="pec")
    ev = E_per_A(S_FLOOR, fn, xi_s=xs, mode="vac")
    g("|E_pec| >= |E_base|", abs(ep) / abs(base), 1.0, 1.1)
    g("|E_vac| <= |E_base|", abs(ev) / abs(base), 0.9, 1.0)

    print("P4  gamma = 0 IS the plasma/two-fluid model (analytic identity)")
    x = np.geomspace(1e12, 1e18, 7)
    lhs = MODELS["Au"](gamma=0.0)(x)
    rhs = 1.0 + WP0["Au"]**2 / x**2
    g("max |eps(gamma=0) - plasma| rel", float(np.max(abs(lhs / rhs - 1))),
      0.0, 1e-13)

    print("P5  gamma freeze-out DEEPENS (never shallows) the floor")
    for mat in ("Au", "Ir"):
        b = E_per_A(S_FLOOR, MODELS[mat](gamma=GAMMA0[mat], wp=WP0[mat]))
        z = E_per_A(S_FLOOR, MODELS[mat](gamma=0.0, wp=WP0[mat]))
        g(f"{mat} d_orders(gamma=0) >= 0", orders(z, b), 0.0, 1.0)

    print("P6  sanity: the same gamma=0 lever is LARGE at 1 um "
          "(so the 0.7 nm smallness is physics, not a dead code path)")
    b = E_per_A(1e-6, MODELS["Au"](gamma=GAMMA0["Au"]))
    z = E_per_A(1e-6, MODELS["Au"](gamma=0.0))
    g("Au d_orders(gamma=0) @ 1 um", orders(z, b), 0.005, 0.20)

    print("P7  F3: every energy is finite and negative (no QI claim made)")
    vals = [E_per_A(S_FLOOR, MODELS[m](gamma=gg, wp=WP0[m]))
            for m in ("Au", "Ir") for gg in (0.0, GAMMA0[m])]
    g("all E finite", float(np.sum(~np.isfinite(vals))), 0.0, 0.0)
    g("all E < 0", float(np.sum(np.asarray(vals) >= 0)), 0.0, 0.0)

    print(f"\n{g.n - g.bad}/{g.n} gates PASS")
    return 1 if g.bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    if a.check:
        return check()
    o = run(seps=(S_FLOOR, 5e-9) if a.all else (S_FLOOR,))
    if a.json:
        os.makedirs(os.path.dirname(a.json), exist_ok=True)
        with open(a.json, "w") as f:
            json.dump(o, f, indent=1)
        print(f"\nwrote {a.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
