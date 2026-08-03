#!/usr/bin/env python3
"""Reflection-plane systematic on the T1 absolute-|E/A| ceiling table.

Specified by `docs/t1-material-levers-plan.md` §5 (nonlocality / spatial
dispersion): "the tractable proxy is CPU-only: recompute E_flat,Au(s) for
s in {3,5,10,25,50} nm with the reflection plane shifted by +-d_perp in
{0,+-0.1,+-0.3} nm and report the induced spread as a systematic band on
the ceiling table. Cheap, honest, no container."

CPU-only. No Docker, no SCUFF-EM. Built on the already-validated
`scripts/lifshitz_ref.py` quadrature (self-check: eps->1e8 reproduces PEC
to 0.2%; SCUFF rows agreed to 0.2-8% on 2026-07-10).

WHAT THIS IS
------------
A *proxy*, not a d-parameter calculation. The true Feibelman correction is
frequency-dependent (d_perp(i*xi) complex, material- and facet-specific);
this collapses it to a single rigid, frequency-independent displacement of
each surface's reflection plane. That is the leading-order picture the
literature uses when it says surface electrons "effectively alter the
distance seen by the Casimir interaction" (Zhang & Ding, PRL 134, 146901
(2025), arXiv:2403.11849), and it is deliberately generous: 0.1-0.3 nm is
1-3 Angstrom, at or above the Thomas-Fermi scale, so the band below is an
upper bracket on a few-Angstrom effect, not a best estimate.

SIGN CONVENTION
---------------
`shift` is the signed displacement of EACH surface's reflection plane
*away from the gap*, i.e. into the bulk. Both surfaces are shifted
symmetrically (identical Au half-spaces), so

    s_eff = s + 2 * shift

    shift > 0  ->  plane recedes into the metal, larger effective gap,
                   WEAKER binding  (spill-IN;  = -Re d_perp > 0)
    shift < 0  ->  plane pushed into the vacuum gap, stronger binding
                   (spill-OUT; = -Re d_perp < 0)

Au is reported to spill in at some frequencies and out at others, so the
plan's §5 verdict stands: the sign is genuinely ambiguous and the band is
two-sided.

EXACT IDENTITY (checked numerically by --self-check)
----------------------------------------------------
Displacing a reflection plane by `shift` multiplies that surface's
reflection coefficient by exp(-2*kappa*shift) at imaginary frequency, for
both TM and TE alike (kappa is the same evanescent decay constant that
carries the round trip). With both surfaces shifted,

    r_A r_B e^{-2 kappa s}  ->  r^2 e^{-4 kappa shift} e^{-2 kappa s}
                             =  r^2 e^{-2 kappa (s + 2 shift)}

so the rigid-shift proxy is *exactly* a gap relabelling, with no residual
frequency dependence -- the material factor rho_m is evaluated at s_eff,
not at s. The script computes both ways (explicit r-factor quadrature and
plain gap relabelling) and asserts they agree, which is the self-check
that the phase factor was applied correctly on both channels.

CONSEQUENCE FOR eta -- THE CANCELLATION DOES NOT HAPPEN
-------------------------------------------------------
eta_max = |E_flat,m(s_min)| / |E_flat,m(d)| shifts BOTH numerator and
denominator, so one expects the systematic to cancel in the ratio. It does
not, and this script's job is partly to show that: the response scales as
2*shift/s, so at the champion (s_min = 5.15 nm, d = 50 nm) the numerator
moves ~10x more than the denominator and the eta_max band comes out ~86%
as wide as the absolute-ceiling band. The G-CA headroom number inherits
essentially the full systematic. Reported explicitly below.

Usage
-----
    python scripts/t1_reflection_plane_systematic.py              # tables
    python scripts/t1_reflection_plane_systematic.py --self-check # identity only
    python scripts/t1_reflection_plane_systematic.py --json PATH  # + write JSON
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from lifshitz_ref import EPS, HBAR, C, lifshitz_E_per_A, pec  # noqa: E402

GAPS_NM = [3.0, 5.0, 10.0, 25.0, 50.0]
SHIFTS_NM = [0.0, 0.1, -0.1, 0.3, -0.3]
S_FLOOR_NM = 5.0            # fab min-feature floor (CLAUDE.md T1 constraint)
CHAMP_D_NM = 50.0           # run-001 champion mean gap
CHAMP_SMIN_NM = 5.146143    # run-001 champion closest approach
ETA_CHAMPION = 84.541       # run-001 champion, measured ny16 (winner_g8.json)
OUT_DEFAULT = ROOT / "data" / "artifacts" / "t1_reflection_plane_systematic.json"


def E_flat_shifted(s_nm: float, shift_nm: float, eps_fn) -> float:
    """|E/A| (J/m^2, positive) for identical half-spaces, gap s_nm, with each
    surface's reflection plane displaced `shift_nm` into the bulk.

    Same quadrature and grids as lifshitz_ref.lifshitz_E_per_A; the only
    change is the explicit exp(-2*kappa*shift) factor on each r.

    The plane factor is carried in the EXPONENT rather than multiplied onto
    r: for shift < 0 it is a growing exponential (exp(+2*kappa*|shift|)
    overflows by kappa ~ 1e12 m^-1, the top of the k grid) and only the sum
    with the propagator -2*kappa*d is bounded. Combining the exponents first
    is what makes the negative-shift rows finite; it does not weaken the
    self-check, which still fails if the per-surface round-trip factor of 2
    is wrong.
    """
    d, delta = s_nm * 1e-9, shift_nm * 1e-9

    def integrand(logxi, logk):
        xi, k = np.exp(logxi), np.exp(logk)
        e = eps_fn(xi)
        k0 = xi / C
        kap = np.sqrt(k**2 + k0**2)
        kap1 = np.sqrt(k**2 + e * k0**2)
        rTM = (e * kap - kap1) / (e * kap + kap1)
        rTE = (kap - kap1) / (kap + kap1)
        log_prop = -2 * kap * d               # round trip across the gap
        log_plane = -4 * kap * delta          # both surfaces, 2*delta each
        with np.errstate(divide="ignore"):
            lTM = 2 * np.log(np.abs(rTM)) + log_prop + log_plane
            lTE = 2 * np.log(np.abs(rTE)) + log_prop + log_plane
        return (np.log1p(-np.exp(lTM)) + np.log1p(-np.exp(lTE))) * k * k * xi

    lx = np.linspace(np.log(1e11), np.log(1e19), 400)
    lk = np.linspace(np.log(1e4), np.log(1e12), 400)
    XX, KK = np.meshgrid(lx, lk, indexing="ij")
    inner = integrate.trapezoid(integrand(XX, KK), lk, axis=1)
    return abs(HBAR / (4 * np.pi**2) * integrate.trapezoid(inner, lx))


def E_flat_relabel(s_nm: float, shift_nm: float, eps_fn) -> float:
    """Same quantity via the gap relabelling s -> s + 2*shift."""
    return abs(lifshitz_E_per_A((s_nm + 2 * shift_nm) * 1e-9, eps_fn))


def self_check(verbose: bool = True) -> bool:
    """Assert the explicit-phase and gap-relabelling routes agree."""
    worst, worst_at = 0.0, None
    for s in GAPS_NM:
        for sh in SHIFTS_NM:
            a = E_flat_shifted(s, sh, EPS["Au"])
            b = E_flat_relabel(s, sh, EPS["Au"])
            rel = abs(a - b) / b
            if rel > worst:
                worst, worst_at = rel, (s, sh)
    # sanity: shift=0 must reproduce the committed reference exactly
    ref = abs(lifshitz_E_per_A(5e-9, EPS["Au"]))
    ref_rel = abs(E_flat_shifted(5.0, 0.0, EPS["Au"]) - ref) / ref
    ok = bool(worst < 1e-9 and ref_rel < 1e-12)
    if verbose:
        print(f"self-check  explicit-phase vs gap-relabel: worst rel dev "
              f"{worst:.2e} at s={worst_at[0]:g} nm, shift={worst_at[1]:+g} nm")
        print(f"self-check  shift=0 vs lifshitz_ref @5 nm: rel dev {ref_rel:.2e}")
        print(f"self-check  {'PASS' if ok else 'FAIL'}")
    return ok


def energy_table() -> dict:
    """|E/A| for Au at every (gap, shift); ratios to the unshifted value."""
    rows = {}
    for s in GAPS_NM:
        base = E_flat_shifted(s, 0.0, EPS["Au"])
        rows[f"{s:g}"] = {
            "s_nm": s,
            "E_unshifted_J_per_m2": base,
            "shifts": {
                f"{sh:+g}": {
                    "shift_nm": sh,
                    "s_eff_nm": s + 2 * sh,
                    "E_J_per_m2": (e := E_flat_shifted(s, sh, EPS["Au"])),
                    "ratio": e / base,
                } for sh in SHIFTS_NM
            },
        }
    return rows


def band(rows: dict, s: float, mags) -> tuple[float, float]:
    """(min, max) ratio over the +-shift pairs in `mags`, incl. shift=0."""
    sh = rows[f"{s:g}"]["shifts"]
    vals = [1.0] + [sh[f"{m:+g}"]["ratio"] for m in mags] \
                 + [sh[f"{-m:+g}"]["ratio"] for m in mags]
    return min(vals), max(vals)


def ceiling_table() -> dict:
    """Absolute |E/A| ceiling at the 5 nm fab floor, per material, with band.

    Reproduces the docs/t1-material-levers-plan.md §0 table and attaches the
    reflection-plane systematic to each entry. PEC is included because the
    shift is a pure geometric relabelling there: (s/s_eff)^3, no material
    factor -- the largest possible response, and a closed-form check.
    """
    out = {}
    for name, fn in list(EPS.items()) + [("PEC", None)]:
        base = (abs(pec(S_FLOOR_NM * 1e-9)) if fn is None
                else E_flat_shifted(S_FLOOR_NM, 0.0, fn))
        ent = {"ceiling_J_per_m2": base, "shifts": {}}
        for sh in SHIFTS_NM:
            s_eff = S_FLOOR_NM + 2 * sh
            e = (abs(pec(s_eff * 1e-9)) if fn is None
                 else E_flat_shifted(S_FLOOR_NM, sh, fn))
            ent["shifts"][f"{sh:+g}"] = {"s_eff_nm": s_eff,
                                         "E_J_per_m2": e, "ratio": e / base}
        r = [v["ratio"] for v in ent["shifts"].values()]
        ent["band_pm0.1"] = [ent["shifts"]["-0.1"]["ratio"],
                             ent["shifts"]["+0.1"]["ratio"]]
        ent["band_pm0.3"] = [ent["shifts"]["-0.3"]["ratio"],
                             ent["shifts"]["+0.3"]["ratio"]]
        ent["band_full"] = [min(r), max(r)]
        out[name] = ent
    return out


def eta_table() -> dict:
    """eta_max = |E(s_min)|/|E(d)| under the SAME shift on both surfaces.

    The champion geometry (d=50 nm, s_min=5.146143 nm). Numerator and
    denominator both move, but the response goes as 2*shift/s, so the 5 nm
    numerator dominates and the cancellation is weak -- the plan's
    50.3%-of-ceiling / "<=1.99x from shape" numbers are NOT protected by
    being ratios. See the module docstring.
    """
    out = {}
    base = (E_flat_shifted(CHAMP_SMIN_NM, 0.0, EPS["Au"])
            / E_flat_shifted(CHAMP_D_NM, 0.0, EPS["Au"]))
    for sh in SHIFTS_NM:
        num = E_flat_shifted(CHAMP_SMIN_NM, sh, EPS["Au"])
        den = E_flat_shifted(CHAMP_D_NM, sh, EPS["Au"])
        em = num / den
        out[f"{sh:+g}"] = {"shift_nm": sh, "eta_max": em, "ratio": em / base}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true",
                    help="run the identity check only")
    ap.add_argument("--json", nargs="?", const=str(OUT_DEFAULT), default=None,
                    metavar="PATH", help=f"write JSON (default {OUT_DEFAULT})")
    args = ap.parse_args()

    ok = self_check()
    if args.self_check:
        return 0 if ok else 1
    if not ok:
        raise SystemExit("self-check FAILED — refusing to report numbers")

    rows = energy_table()
    print("\n=== |E_flat,Au(s)| under a rigid reflection-plane shift "
          "(J/m^2, both surfaces) ===")
    print("shift > 0 = plane recedes into the metal (s_eff = s + 2*shift)\n")
    hdr = "  s_nm " + "".join(f"{f'{sh:+g} nm':>16}" for sh in SHIFTS_NM)
    print(hdr)
    for s in GAPS_NM:
        line = f"{s:6.0f} " + "".join(
            f"{rows[f'{s:g}']['shifts'][f'{sh:+g}']['E_J_per_m2']:16.4e}"
            for sh in SHIFTS_NM)
        print(line)
    print("\n  ratio to unshifted")
    print(hdr)
    for s in GAPS_NM:
        line = f"{s:6.0f} " + "".join(
            f"{rows[f'{s:g}']['shifts'][f'{sh:+g}']['ratio']:16.4f}"
            for sh in SHIFTS_NM)
        lo1, hi1 = band(rows, s, [0.1])
        lo3, hi3 = band(rows, s, [0.3])
        print(f"{line}   |  +-0.1: [{lo1:.3f},{hi1:.3f}]  "
              f"+-0.3: [{lo3:.3f},{hi3:.3f}]")

    ceil = ceiling_table()
    print(f"\n=== SYSTEMATIC ON THE CEILING TABLE (s_floor = {S_FLOOR_NM:g} nm) ===")
    print("material     ceiling J/m^2   +-0.1 nm band      +-0.3 nm band")
    for m, e in ceil.items():
        b1, b3 = e["band_pm0.1"], e["band_pm0.3"]
        print(f"{m:<9} {e['ceiling_J_per_m2']:14.4e}   "
              f"[{min(b1):.3f}, {max(b1):.3f}]     [{min(b3):.3f}, {max(b3):.3f}]")
    au = ceil["Au"]
    lo, hi = au["band_full"]
    print(f"\nAu absolute ceiling with the full +-0.3 nm bracket: "
          f"{au['ceiling_J_per_m2'] * lo:.4e} .. "
          f"{au['ceiling_J_per_m2'] * hi:.4e} J/m^2 "
          f"({(lo - 1) * 100:+.1f}% / {(hi - 1) * 100:+.1f}%)")

    eta = eta_table()
    print(f"\n=== SAME SHIFT ON eta_max (champion: d={CHAMP_D_NM:g} nm, "
          f"s_min={CHAMP_SMIN_NM:g} nm) ===")
    print("  shift_nm      eta_max     ratio   headroom vs eta=84.541")
    for sh in SHIFTS_NM:
        e = eta[f"{sh:+g}"]
        print(f"  {sh:+8.1f} {e['eta_max']:12.3f} {e['ratio']:9.4f}"
              f"{e['eta_max'] / ETA_CHAMPION:14.2f}x")
    er = [eta[f'{sh:+g}']["ratio"] for sh in SHIFTS_NM]
    print(f"  -> eta_max systematic over the full bracket: "
          f"[{min(er):.3f}, {max(er):.3f}] vs "
          f"[{lo:.3f}, {hi:.3f}] on the absolute ceiling — "
          f"{(max(er) - min(er)) / (hi - lo):.0%} as wide. The ratio does "
          f"NOT protect it.")
    print("  NB the measured eta=84.541 would move too (its local gaps span "
          "5.1-95 nm); that correlated shift is NOT quantified here, so the "
          "headroom column is an upper bound on the systematic, not a CI.")

    result = {
        "spec": "docs/t1-material-levers-plan.md §5",
        "method": "rigid frequency-independent reflection-plane shift, both "
                  "surfaces, s_eff = s + 2*shift; exactly equivalent to a gap "
                  "relabelling (self-checked)",
        "caveat": "proxy for Feibelman d-parameters, NOT a d-parameter "
                  "calculation; 0.1-0.3 nm is a generous 1-3 Angstrom bracket",
        "s_floor_nm": S_FLOOR_NM,
        "shifts_nm": SHIFTS_NM,
        "self_check_pass": ok,
        "E_flat_Au": rows,
        "ceiling": ceil,
        "eta_max_champion": {"d_nm": CHAMP_D_NM, "s_min_nm": CHAMP_SMIN_NM,
                             "rows": eta},
    }
    if args.json:
        p = Path(args.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(result, indent=2) + "\n")
        print(f"\nwrote {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
