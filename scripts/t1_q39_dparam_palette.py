#!/usr/bin/env python3
"""Q-39 — Feibelman d-parameter reflection-plane palette: Au, Si, SiO2 (+ Ir).

CPU-only. No Docker, no SCUFF-EM. Built ENTIRELY on the validated P2 machinery
(`scripts/t1_feibelman_ir.py`, 11 pins) — every energy here goes through the
same `E_flat_dpar` / `E_flat_rigid` / `equiv_rigid_shift` code paths that were
pinned against `lifshitz_ref` and against the committed P2 artifact. This
script only widens the MATERIAL axis.

WHY THIS EXISTS
---------------
The repo's rigid +-0.1 nm reflection-plane proxy was re-derived for Ir by P2
(2026-08-25-feibelman-ir.md): with the actual d-parameter boundary condition
the same +-1 Angstrom of surface uncertainty is worth an equivalent rigid
shift of only ~0.03 nm (dispersive) / <=0.083 nm (strict, no dispersion),
because (i) a charge-neutral surface has d_par = 0 so TE stops responding and
TM is weighted by eps k^2/[k^2(eps+1) + eps(xi/c)^2] < 1, and (ii) d_perp(i
xi) must decay above the plasma scale by Kramers-Kronig. Q-39 drops the
assumption that this Ir-only result transfers to the fab palette {Au, Si,
SiO2}: Au has different Wigner-Seitz radius and interband background, Si is a
semiconductor, SiO2 is a wide-gap insulator.

THE CLOSED-FORM LOCAL PLANE SHIFT (P2, restated -- MATERIAL-INDEPENDENT)
------------------------------------------------------------------------
Expanding the retarded d-parameter Fresnel coefficients (Goncalves et al.,
Nat. Commun. 11, 366 (2020), Eq. (1)) to first order in d, each reflection
coefficient changes by a pure plane displacement r/r0 = exp(2 kappa_d delta):

    delta_TM(xi,k) = [ eps k^2 d_perp + kappa_m^2 d_par ]
                     / [ k^2 (eps + 1) + eps (xi/c)^2 ]
    delta_TE(xi,k) = d_par                     (exactly, at every xi and k)

The derivation never uses a Drude form -- eps(i xi) enters only as the local
bulk response, so the SAME closed form holds for a semiconductor or an
insulator. What changes per material is the WEIGHT: nonretarded limit
delta_TM/d_perp -> eps/(eps+1), i.e. ~0.82 for Ir/Au, ~0.9 falling fast for
Si, and only 0.5-0.79 for SiO2 (eps(0) = 3.8). Two mathematical consequences
this script pins for ALL palette materials:

  * 0 < delta_TM/d_perp < 1 pointwise (pin Q2)  =>  for |d_perp| <= 0.1 nm
    and d_par = 0 the equivalent rigid shift is STRICTLY below 0.1 nm at any
    gap, for ANY local eps -- the rigid +-0.1 nm proxy is a rigorous upper
    bound on the d-parameter band, material-independently (pin Q7).
  * d_perp = d_par = delta reproduces the rigid shift exactly (pin Q1), so
    the proxy and the formalism share one convention: repo shift = -d_perp.

DISPERSION MODELS  [est]
------------------------
No d-parameters are published for Si or SiO2 (and for Au only class-level
numbers, see the report). Amplitudes are therefore swept as free parameters;
dispersion shapes, used only to show how much they FURTHER narrow the band:
  * LRA (Mortensen 2021 Eq. 13, KK-normalised, as P2):
        d_perp(i xi) = z0 * [1 - Xi arctan(1/Xi)],  Xi = xi/w_d
  * HDM (hydrodynamic, the "hydrodynamic Si" of the Q-39 brief): the
    hydrodynamic-model d_perp = -beta/sqrt(wp^2 - w(w+ig)) continued to
    imaginary frequency,
        d_perp(i xi) = z0 / sqrt(1 + Xi^2),   z0 = -beta/wp  (always < 0)
    with beta = sqrt(3/5) v_F from the VALENCE electron gas.
Dispersion scales are the free-electron plasma frequencies computed from the
valence electron densities [calc]; for Si (16.6 eV) and SiO2 (22.1 eV) these
land on the measured EELS valence-plasmon energies, which is the physical
scale at which the surface response must die. The frequency-INDEPENDENT
(const-d) rows are strict upper bounds on the effect and carry NO dispersion
assumption -- the falsifier verdict rests on those alone.

FIREWALL. Static T = 0 equilibrium Casimir energy throughout. No sampling
time, no Ford-Roman quantity. Classical Fresnel algebra only (per the Q-39
dispatch note). Any |E|-increasing branch is a systematic band edge, never a
lever.

Usage
-----
    python scripts/t1_q39_dparam_palette.py --check      # pins, ~30 s
    python scripts/t1_q39_dparam_palette.py --all --json # tables + artifact
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import (  # noqa: E402
    C, HBAR, IR_WP, EPS, lifshitz_E_per_A, pec,
)
from t1_feibelman_ir import (  # noqa: E402
    E_flat_dpar, E_flat_rigid, const, zero, dperp_lra, equiv_rigid_shift,
    local_shift, GAPS_NM,
)

NM = 1e-9
E_CH = 1.602176634e-19                 # C (SI exact)
M_E = 9.1093837015e-31                 # kg
EPS0 = 8.8541878128e-12                # F/m
EV = E_CH / 1.0546e-34                 # rad/s per eV (repo hbar convention)

# ---- valence-electron plasma scales [calc] --------------------------------
# Au: the Drude wp of the repo's own eps_au (lifshitz_ref) -- 9.0 eV.
AU_WP = 1.37e16
# Si: diamond cubic a = 5.431 A, 8 atoms/cell, 4 valence e-/atom.
N_SI = 8 * 4 / (5.431e-10) ** 3                       # 2.00e29 m^-3
SI_WP = float(np.sqrt(N_SI * E_CH ** 2 / (EPS0 * M_E)))   # 2.52e16 = 16.6 eV
SI_VF = float(1.0546e-34 * (3 * np.pi ** 2 * N_SI) ** (1 / 3) / M_E)
SI_BETA = float(np.sqrt(3.0 / 5.0)) * SI_VF
SI_Z0_HDM_NM = -SI_BETA / SI_WP / NM                  # -0.064 nm [calc]
# SiO2: rho = 2.20 g/cm^3, M = 60.08 g/mol, 16 valence e-/formula unit.
N_SIO2 = 2.20e3 / 60.08e-3 * 6.02214076e23 * 16       # 3.53e29 m^-3
SIO2_WP = float(np.sqrt(N_SIO2 * E_CH ** 2 / (EPS0 * M_E)))  # 22.1 eV

MATERIALS = {
    # name: (eps_fn, dispersion scale w_d rad/s, native dispersion model)
    "Au":   (EPS["Au"],   AU_WP,   "lra"),
    "Ir":   (EPS["Ir"],   IR_WP,   "lra"),
    "Si":   (EPS["Si"],   SI_WP,   "hdm"),
    "SiO2": (EPS["SiO2"], SIO2_WP, "hdm"),
}

RIGID_NM = [-0.15, -0.1, -0.05, 0.0, 0.05, 0.1, 0.15]
DPERP_NM = [-0.3, -0.15, -0.1, -0.05, 0.05, 0.1, 0.15, 0.3]

P2_ARTIFACT = ROOT / "data" / "artifacts" / "t1_feibelman_ir.json"
OUT_DEFAULT = ROOT / "data" / "artifacts" / "q39" / "d_parameter_palette.json"

FALSIFIER = ("<= +-0.1 nm equivalent rigid shift for |d_perp| <= 1 A on every "
             "palette material -> uniform, P2's rigid +-0.1 nm conservative; "
             "any material > +-0.15 nm -> material-specific bounds")


def dperp_hdm(z0_nm, wd):
    """Hydrodynamic-model d_perp continued to i*xi: z0 / sqrt(1 + Xi^2)."""
    def f(xi):
        Xi = np.asarray(xi, float) / wd
        return z0_nm * NM / np.sqrt(1.0 + Xi ** 2)
    return f


def dperp_model(kind, z0_nm, wd):
    return dperp_lra(z0_nm, wp=wd) if kind == "lra" else dperp_hdm(z0_nm, wd)


# ---------------------------------------------------------------- self-check
def check(verbose: bool = True) -> bool:
    ok, t0 = True, time.time()

    def rep(name, passed, msg):
        nonlocal ok
        ok = ok and bool(passed)
        if verbose:
            print(f"  {'PASS' if passed else 'FAIL'}  {name}: {msg}")

    # Q0 -- d = 0 reproduces lifshitz_ref for every palette material
    worst = 0.0
    for name, (fn, _, _) in MATERIALS.items():
        for s in GAPS_NM:
            a = E_flat_dpar(s, fn, zero, zero)
            b = abs(lifshitz_E_per_A(s * NM, fn))
            worst = max(worst, abs(a - b) / b)
    rep("Q0 d=0 == lifshitz_ref (4 materials x 4 gaps)", worst < 1e-14,
        f"worst rel dev {worst:.2e}")

    # Q1 -- rigid identity d_perp = d_par = delta == rigid(-delta), all mats
    worst = 0.0
    for name, (fn, _, _) in MATERIALS.items():
        for dd in (-0.1, 0.1):
            a = E_flat_dpar(0.7, fn, const(dd), const(dd))
            b = E_flat_rigid(0.7, -dd, fn)
            worst = max(worst, abs(a - b) / b)
    rep("Q1 d_perp=d_par=delta == rigid(-delta), all materials",
        worst < 1e-12, f"worst rel dev {worst:.2e}")

    # Q2 -- 0 < delta_TM/d_perp < 1 POINTWISE for every material (the
    #       material-independent upper-bound theorem the verdict rests on)
    wmin, wmax = 1.0, 0.0
    for name, (fn, _, _) in MATERIALS.items():
        for xi in (1e12, 1e14, 3e15, 1e16, 1e17, 1e18):
            for k in (1e5, 1e7, 5e8, 1e10, 1e11):
                e = float(fn(xi))
                w = float(local_shift(xi, k, e, 1.0, 0.0)[0])
                wmin, wmax = min(wmin, w), max(wmax, w)
    rep("Q2 pointwise 0 < delta_TM/d_perp < 1, all materials",
        0.0 < wmin and wmax < 1.0,
        f"range [{wmin:.3e}, 1 - {1.0 - wmax:.3e}]")

    # Q3 -- |E| monotone increasing in d_perp at the floor gap, all materials
    good = True
    for name, (fn, _, _) in MATERIALS.items():
        Es = [E_flat_dpar(0.7, fn, const(v), zero)
              for v in (-0.15, -0.1, 0.0, 0.1, 0.15)]
        good = good and all(Es[i] < Es[i + 1] for i in range(4))
    rep("Q3 |E| monotone in d_perp, all materials", good, "4/4" if good else "")

    # Q4 -- Ir cross-pin against the committed P2 artifact (same code path)
    if P2_ARTIFACT.exists():
        p2 = json.loads(P2_ARTIFACT.read_text())
        r = p2["flat"]["rows"]["0.7"]
        a = E_flat_dpar(0.7, EPS["Ir"], const(-0.1), zero)
        b = E_flat_dpar(0.7, EPS["Ir"], dperp_lra(-0.1), zero)
        d1 = abs(a - r["dpar_const"]["-0.1"]["E"]) / r["dpar_const"]["-0.1"]["E"]
        d2 = abs(b - r["dpar_lra"]["-0.1"]["E"]) / r["dpar_lra"]["-0.1"]["E"]
        rep("Q4 Ir cross-pin vs committed P2 artifact", max(d1, d2) < 1e-9,
            f"const {d1:.2e}, LRA {d2:.2e}")
    else:
        rep("Q4 Ir cross-pin vs committed P2 artifact", False,
            "artifact missing -- run t1_feibelman_ir.py --all --json first")

    # Q5 -- |E|/|E_PEC| in (0, 1) for every material and gap
    good, rng = True, [1.0, 0.0]
    for name, (fn, _, _) in MATERIALS.items():
        for s in GAPS_NM:
            r = E_flat_dpar(s, fn, zero, zero) / abs(pec(s * NM))
            rng = [min(rng[0], r), max(rng[1], r)]
            good = good and 0.0 < r < 1.0
    rep("Q5 |E|/|E_PEC| in (0,1) everywhere", good,
        f"range [{rng[0]:.4f}, {rng[1]:.4f}]")

    # Q6 -- dispersion-model limits: d(i0) = z0, d(i inf) -> 0 (both shapes)
    good = True
    for kind, wd in (("lra", AU_WP), ("hdm", SI_WP)):
        f = dperp_model(kind, -0.1, wd)
        good = good and abs(f(wd * 1e-6) / NM + 0.1) < 1e-4 \
            and abs(f(wd * 1e4) / NM) < 1e-4
    rep("Q6 dispersion models: d(i0)=z0, d(i inf)=0", good, "lra+hdm")

    # Q7 -- THE FALSIFIER'S MATHEMATICAL HALF: for |d_perp| = 0.1 nm (no
    #       dispersion = strict upper bound) the equivalent rigid shift is
    #       < 0.1 nm for every material at every gap
    worst, at = 0.0, None
    for name, (fn, _, _) in MATERIALS.items():
        for s in GAPS_NM:
            for dp in (-0.1, 0.1):
                e = E_flat_dpar(s, fn, const(dp), zero)
                d_eq = abs(equiv_rigid_shift(s, e, fn))
                if d_eq > worst:
                    worst, at = d_eq, (name, s, dp)
    rep("Q7 |d_perp|=0.1 nm -> equiv rigid shift < 0.1 nm, all materials",
        worst < 0.1, f"worst {worst:.4f} nm at {at}")

    # Q8 -- dielectric weight suppression: SiO2's TM weight at the floor is
    #       BELOW every metal's (the local limit is approached from below)
    ws = {}
    for name, (fn, _, _) in MATERIALS.items():
        diag = {}
        E_flat_dpar(0.7, fn, const(-0.1), zero, diag=diag)
        ws[name] = diag["mean_weight_TM"]
    rep("Q8 SiO2 TM weight below all metals at 0.7 nm",
        ws["SiO2"] < min(ws["Au"], ws["Ir"]),
        ", ".join(f"{k} {v:.3f}" for k, v in ws.items()))

    # Q9 -- Si HDM scale sanity: z0 = -beta/wp lands sub-Angstrom [calc]
    rep("Q9 Si hydrodynamic z0 = -beta/wp sub-Angstrom",
        -0.1 < SI_Z0_HDM_NM < 0.0,
        f"z0 = {SI_Z0_HDM_NM:.4f} nm (beta = {SI_BETA:.3e} m/s, "
        f"wp = {SI_WP / EV:.2f} eV)")

    if verbose:
        print(f"  --- {'PASS' if ok else 'FAIL'} in {time.time() - t0:.1f} s")
    return ok


# ------------------------------------------------------------------- tables
def material_tables() -> dict:
    out = {}
    for name, (fn, wd, kind) in MATERIALS.items():
        rows = {}
        for s in GAPS_NM:
            E0 = E_flat_dpar(s, fn, zero, zero)
            Ep = abs(pec(s * NM))
            row = {"E0_J_per_m2": E0, "E_pec_J_per_m2": Ep,
                   "ratio_to_pec": E0 / Ep,
                   "rigid": {}, "dpar_const": {}, "dpar_disp": {}}
            for sh in RIGID_NM:
                e = E_flat_rigid(s, sh, fn)
                row["rigid"][f"{sh:+g}"] = {
                    "shift_nm": sh, "E": e, "ratio": e / E0,
                    "ratio_to_pec": e / Ep}
            for dp in DPERP_NM:
                diag = {}
                e = E_flat_dpar(s, fn, const(dp), zero, diag=diag)
                row["dpar_const"][f"{dp:+g}"] = {
                    "d_perp_nm": dp, "E": e, "ratio": e / E0,
                    "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, fn),
                    "mean_weight_TM": diag.get("mean_weight_TM")}
                e = E_flat_dpar(s, fn, dperp_model(kind, dp, wd), zero)
                row["dpar_disp"][f"{dp:+g}"] = {
                    "z0_nm": dp, "model": kind, "wd_rad_s": wd,
                    "E": e, "ratio": e / E0,
                    "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, fn)}
            rows[f"{s:g}"] = row
        out[name] = {"wd_rad_s": wd, "wd_eV": wd / EV,
                     "dispersion_model": kind, "rows": rows}
        # Si extra: the hydrodynamic model's OWN amplitude [calc]
        if name == "Si":
            s_rows = {}
            for s in GAPS_NM:
                E0 = out[name]["rows"][f"{s:g}"]["E0_J_per_m2"]
                e = E_flat_dpar(s, fn, dperp_hdm(SI_Z0_HDM_NM, SI_WP), zero)
                s_rows[f"{s:g}"] = {
                    "E": e, "ratio": e / E0,
                    "equiv_rigid_shift_nm": equiv_rigid_shift(s, e, fn)}
            out[name]["hdm_native_z0_nm"] = SI_Z0_HDM_NM
            out[name]["hdm_native"] = s_rows
    return out


def falsifier_table(tabs: dict) -> dict:
    """Max |equivalent rigid shift| per material for |d_perp| = 1.0 / 1.5 A,
    const-d (strict upper bound, no dispersion assumption) and dispersive."""
    out = {}
    for name in MATERIALS:
        row = {}
        for amp in (0.1, 0.15):
            for kindkey in ("dpar_const", "dpar_disp"):
                mx = 0.0
                for s in GAPS_NM:
                    r = tabs[name]["rows"][f"{s:g}"][kindkey]
                    for sign in ("+", "-"):
                        mx = max(mx, abs(
                            r[f"{sign}{amp:g}"]["equiv_rigid_shift_nm"]))
                row[f"{kindkey}_{amp:g}"] = mx
        row["conservative_at_1A"] = row["dpar_const_0.1"] < 0.1
        row["exceeds_0p15_at_1p5A"] = row["dpar_const_0.15"] > 0.15
        out[name] = row
    verdict = all(v["conservative_at_1A"] for v in out.values())
    return {"statement": FALSIFIER, "per_material": out,
            "uniform_and_conservative_at_1A": verdict}


def print_tables(tabs: dict, fals: dict) -> None:
    print("\n=== |E_flat(s)| / |E_PEC(s)| at delta = 0 ===")
    print(f"{'s (nm)':>7} " + " ".join(f"{m:>9}" for m in MATERIALS))
    for s in GAPS_NM:
        print(f"{s:7.2f} " + " ".join(
            f"{tabs[m]['rows'][f'{s:g}']['ratio_to_pec']:9.4f}"
            for m in MATERIALS))

    print("\n=== rigid-shift band: |E(delta)|/|E(0)| - 1 at delta = -+0.15 nm "
          "(free parameter) ===")
    print(f"{'s (nm)':>7} " + " ".join(f"{m:>19}" for m in MATERIALS))
    for s in GAPS_NM:
        cells = []
        for m in MATERIALS:
            r = tabs[m]["rows"][f"{s:g}"]["rigid"]
            cells.append(f"{100 * (r['+0.15']['ratio'] - 1):+8.1f}%/"
                         f"{100 * (r['-0.15']['ratio'] - 1):+8.1f}%")
        print(f"{s:7.2f} " + " ".join(f"{c:>19}" for c in cells))

    print("\n=== d-parameter band, |d_perp| = 0.1 nm, d_par = 0 ===")
    print("   (const = strict upper bound; disp = with KK-decay model)")
    for m in MATERIALS:
        print(f"  {m} (w_d = {tabs[m]['wd_eV']:.1f} eV, "
              f"{tabs[m]['dispersion_model']}):")
        print(f"{'s (nm)':>9} {'const band':>20} {'disp band':>20} "
              f"{'d_eq const':>11} {'d_eq disp':>10} {'<w_TM>':>7}")
        for s in GAPS_NM:
            r = tabs[m]["rows"][f"{s:g}"]
            c, d = r["dpar_const"], r["dpar_disp"]
            print(f"{s:9.2f} "
                  f"{100 * (c['-0.1']['ratio'] - 1):+8.1f}%/"
                  f"{100 * (c['+0.1']['ratio'] - 1):+8.1f}%  "
                  f"{100 * (d['-0.1']['ratio'] - 1):+8.1f}%/"
                  f"{100 * (d['+0.1']['ratio'] - 1):+8.1f}%  "
                  f"{abs(c['-0.1']['equiv_rigid_shift_nm']):11.4f} "
                  f"{abs(d['-0.1']['equiv_rigid_shift_nm']):10.4f} "
                  f"{c['-0.1']['mean_weight_TM']:7.3f}")

    print("\n=== Si hydrodynamic native amplitude "
          f"z0 = -beta/wp = {SI_Z0_HDM_NM:.4f} nm [calc] ===")
    for s in GAPS_NM:
        r = tabs["Si"]["hdm_native"][f"{s:g}"]
        print(f"{s:7.2f}  ratio {r['ratio']:.4f}  "
              f"d_eq {r['equiv_rigid_shift_nm']:+.4f} nm")

    print("\n=== FALSIFIER: max |equivalent rigid shift| over gaps and signs "
          "===")
    print(f"{'material':>9} {'const@1A':>9} {'disp@1A':>8} {'const@1.5A':>11} "
          f"{'disp@1.5A':>10}  verdict")
    for m, r in fals["per_material"].items():
        v = ("<= 0.1 conservative" if r["conservative_at_1A"]
             else "EXCEEDS 0.1")
        print(f"{m:>9} {r['dpar_const_0.1']:9.4f} {r['dpar_disp_0.1']:8.4f} "
              f"{r['dpar_const_0.15']:11.4f} {r['dpar_disp_0.15']:10.4f}  {v}")
    print(f"  uniform & conservative at |d_perp| <= 1 A: "
          f"{fals['uniform_and_conservative_at_1A']}")


# ------------------------------------------------------------------- driver
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", nargs="?", const=str(OUT_DEFAULT), default=None)
    args = ap.parse_args()
    if not (args.check or args.all):
        args.all = True

    print("=== Q-39 self-check ===")
    ok = check()
    if args.check:
        return 0 if ok else 1
    if not ok:
        raise SystemExit("self-check FAILED — refusing to report numbers")

    result = {
        "task": "Q-39 — Feibelman d-parameter reflection-plane palette",
        "date": "2026-08-27",
        "cpu_only": True,
        "self_check_pass": ok,
        "conventions": {
            "rigid_shift_nm": "positive = plane INTO the bulk, "
                              "s_eff = s + 2*shift",
            "d_perp_nm": "positive = spill-OUT = plane into the gap = "
                         "stronger binding; repo shift = -d_perp",
            "d_par": "0 throughout (charge neutrality); delta_TE = d_par "
                     "exactly, so TE does not respond",
        },
        "sources": {
            "formalism": "Goncalves et al., Nat. Commun. 11, 366 (2020) "
                         "Eq. (1); local-shift reduction: P2, "
                         "2026-08-25-feibelman-ir.md §1.2",
            "machinery": "scripts/t1_feibelman_ir.py (11 pins) on "
                         "scripts/lifshitz_ref.py grids",
            "dispersion": "LRA: Mortensen et al., Nanophotonics 10, 3647 "
                          "(2021) Eq. (13); HDM: hydrodynamic d_perp = "
                          "-beta/sqrt(wp^2 - w^2) at i*xi",
            "valence_plasma_scales": {
                "Au_eV": AU_WP / EV, "Ir_eV": IR_WP / EV,
                "Si_eV": SI_WP / EV, "SiO2_eV": SIO2_WP / EV,
                "note": "Si/SiO2 computed from valence electron density "
                        "[calc]; land on measured EELS valence plasmons",
            },
        },
        "si_hdm": {"n_valence_m3": N_SI, "v_F_m_s": SI_VF,
                   "beta_m_s": SI_BETA, "z0_nm": SI_Z0_HDM_NM},
    }
    tabs = material_tables()
    fals = falsifier_table(tabs)
    result["materials"] = tabs
    result["falsifier"] = fals
    print_tables(tabs, fals)

    if args.json:
        p = Path(args.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(result, indent=2) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
