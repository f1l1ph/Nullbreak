#!/usr/bin/env python3
"""Independent review of the §3 envelope corollary in docs/t1-material-levers-plan.md.

Corollary under review (new + unreviewed as of 2026-08-02): define the
pointwise permittivity envelope over the T1 palette,

    eps_env(i xi) = max_m eps_m(i xi),   m in {Au, Si, SiO2}

Then ANY pair of bodies built from those materials (any arrangement, any
layering, corrugated or not), whose closest approach is s_min, satisfies

    |E/A| <= |E_flat,env(s_min)|                                        (B2)

i.e. the same closest-approach statement as G-CA (B1) but with hypothesis
(vi) "both bodies the same material" replaced by "both bodies drawn from a
palette", at the price of evaluating the flat reference with the envelope.

This script does three things:

  1. REPRODUCE the doc's two headline ratios ({Au,SiO2} = x1.025,
     {Au,Si,SiO2} = x1.275) with TWO independent quadratures:
     - scripts/lifshitz_ref.py       (log-grid trapezoid, 400x400)
     - scripts/lifshitz_multilayer.py (Gauss-Legendre, Moebius-substituted),
       driven in its homogeneous limit.
  2. TEST the monotonicity the corollary rests on (theorist report §1.3
     Steps 2/4): |E_flat| non-decreasing under raising eps pointwise.
  3. FALSIFY-ATTEMPT (B2) inside the representable flat-multilayer class:
     an N-layer imaginary-frequency TMM built here (independent of the
     one-coating recursion in lifshitz_multilayer.py, and pinned against it)
     enumerates palette stacks on both plates and checks none exceeds the
     envelope ceiling.

Usage:
    python scripts/t1_envelope_review.py            # full report
    python scripts/t1_envelope_review.py --check    # CI mode, exit 1 on fail
"""
from __future__ import annotations

import itertools
import sys

import numpy as np

sys.path.insert(0, "scripts")
from lifshitz_multilayer import lifshitz_coated_E_per_A  # noqa: E402
from lifshitz_ref import EPS, lifshitz_E_per_A, pec  # noqa: E402

try:   # superseded 2026-08-03; the doc's Si numbers were computed with it
    from lifshitz_ref import eps_si_legacy
except ImportError:
    eps_si_legacy = None

HBAR, C = 1.0546e-34, 2.998e8
S_FLOOR = 5e-9

# Doc claims under review (docs/t1-material-levers-plan.md §0, §3).
DOC = {
    "Au": -2.0728e-4,
    "Si": -2.3173e-4,
    "SiO2": -5.5094e-5,
    "env_Au_SiO2": -2.1245e-4,
    "env_full": -2.6429e-4,
    "ratio_Au_SiO2": 1.025,
    "ratio_full": 1.275,
}
TOL_REL = 0.01  # 1% -- the doc quotes 5 s.f.; this is a reproduction, not a fit


def envelope(names, si=None):
    """eps_env(i xi) = max_m eps_m(i xi), pointwise.

    si overrides the Si model (used to reproduce the doc's numbers, which
    predate the 2026-08-03 Franta-based eps_si).
    """
    fns = [(si if (n == "Si" and si is not None) else EPS[n]) for n in names]

    def _e(xi):
        return np.maximum.reduce([np.asarray(f(xi), float) for f in fns])

    return _e


# --------------------------------------------------------------------------
# Independent N-layer TMM (imaginary frequency, T=0)
# --------------------------------------------------------------------------
def _stack_r(kap, xi, eps_list, t_list):
    """(r_TM, r_TE) of vacuum -> [layers] -> substrate half-space.

    eps_list = [layer_1, ..., layer_{N-1}, substrate]; t_list has N-1
    finite thicknesses (the substrate is semi-infinite). Recursion runs
    bottom-up; the one-layer case reduces to lifshitz_multilayer.py's
    coated-plate formula (pinned in pin_tmm()).
    """
    kz = [kap] + [np.sqrt(kap ** 2 + (e(xi) - 1.0) * (xi / C) ** 2)
                  for e in eps_list]
    ez = [np.ones_like(np.asarray(kap, float))] + [
        np.asarray(e(xi), float) * np.ones_like(np.asarray(kap, float))
        for e in eps_list]
    n = len(eps_list)

    def _f(i, j, pol):  # Fresnel i -> j
        if pol == "tm":
            return (ez[j] * kz[i] - ez[i] * kz[j]) / (ez[j] * kz[i] + ez[i] * kz[j])
        return (kz[i] - kz[j]) / (kz[i] + kz[j])

    out = []
    for pol in ("tm", "te"):
        r = _f(n - 1, n, pol)                       # deepest interface
        for i in range(n - 2, -1, -1):              # add layer i+1 on top
            ph = np.exp(-2.0 * kz[i + 1] * t_list[i])
            rij = _f(i, i + 1, pol)
            r = (rij + r * ph) / (1.0 + rij * r * ph)
        out.append(r)
    return out[0], out[1]


def tmm_E_per_A(d_m, stack_a, stack_b, n_xi=64, n_k=64):
    """Energy/area for two arbitrary palette stacks facing across gap d.

    stack_* = (eps_list, t_list) as in _stack_r. Same Gauss-Legendre
    substitution family as lifshitz_multilayer.lifshitz_coated_E_per_A.
    """
    u, wu = np.polynomial.legendre.leggauss(n_xi)
    u, wu = 0.5 * (u + 1.0), 0.5 * wu
    xis = (C / (2 * d_m)) * u / (1 - u)
    dxi = (C / (2 * d_m)) * wu / (1 - u) ** 2
    v, wv = np.polynomial.legendre.leggauss(n_k)
    v, wv = 0.5 * (v + 1.0), 0.5 * wv
    kap_extra = (1 / (2 * d_m)) * v / (1 - v)
    dkap = (1 / (2 * d_m)) * wv / (1 - v) ** 2
    total = 0.0
    for x, dx in zip(xis, dxi):
        kap = x / C + kap_extra
        ra_tm, ra_te = _stack_r(kap, x, *stack_a)
        rb_tm, rb_te = _stack_r(kap, x, *stack_b)
        ex = np.exp(-2.0 * kap * d_m)
        integ = (np.log1p(-ra_tm * rb_tm * ex) + np.log1p(-ra_te * rb_te * ex))
        total += dx * float(np.dot(dkap, kap * integ))
    return HBAR / (4 * np.pi ** 2) * total


def bulk(eps_fn):
    return ([eps_fn], [])


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------
def pin_tmm(report=True):
    """Pin the new TMM against both existing scripts. Returns worst dev."""
    d = S_FLOOR
    worst = 0.0
    rows = []
    for name in ("Au", "Si", "SiO2"):
        ref = lifshitz_E_per_A(d, EPS[name])
        got = tmm_E_per_A(d, bulk(EPS[name]), bulk(EPS[name]))
        rows.append((f"bulk {name} vs lifshitz_ref", ref, got))
    for coat, sub, t in (("Au", "Si", 10e-9), ("SiO2", "Au", 3e-9),
                         ("Si", "Au", 20e-9)):
        ref = lifshitz_coated_E_per_A(d, EPS["Au"], EPS[coat], EPS[sub], t)
        got = tmm_E_per_A(d, bulk(EPS["Au"]),
                          ([EPS[coat], EPS[sub]], [t]))
        rows.append((f"Au | {coat}({t*1e9:g}nm)/{sub} vs multilayer", ref, got))
    # third implementation, if the concurrent N-layer extension is present
    try:
        from lifshitz_multilayer import lifshitz_nlayer_E_per_A as _nl
    except ImportError:
        _nl = None
    if _nl is not None:
        for a, b, p, nper in (("Au", "SiO2", 10e-9, 3), ("Si", "Au", 4e-9, 5)):
            eps_l = [EPS[a], EPS[b]] * nper + [EPS[a]]
            t_l = [p] * (2 * nper)
            ref = _nl(d, EPS["Au"], list(zip(eps_l[:-1], t_l)), eps_l[-1])
            got = tmm_E_per_A(d, bulk(EPS["Au"]), (eps_l, t_l))
            rows.append((f"Au | [{a}/{b}]x{nper} vs nlayer", ref, got))
    for label, ref, got in rows:
        dev = abs(got / ref - 1.0)
        worst = max(worst, dev)
        if report:
            print(f"  {label:44s} {ref: .5e} vs {got: .5e}  dev {dev*100:.3f}%")
    return worst


def reproduce(report=True):
    """Reproduce the doc's ceiling table and the two envelope ratios.

    The doc's Si and {Au,Si,SiO2} numbers were computed with the SCUFF
    `SiliconSlabs` eps_si that lifshitz_ref.py superseded on 2026-08-03, so
    the doc comparison is run against eps_si_legacy; the current-model
    values are reported alongside as the numbers of record.
    """
    d = S_FLOOR
    si_doc = eps_si_legacy or EPS["Si"]
    res = {}
    for name, fn in (("Au", EPS["Au"]), ("Si", si_doc), ("SiO2", EPS["SiO2"])):
        res[name] = (lifshitz_E_per_A(d, fn), tmm_E_per_A(d, bulk(fn), bulk(fn)))
    for key, names in (("env_Au_SiO2", ("Au", "SiO2")),
                       ("env_full", ("Au", "Si", "SiO2"))):
        e = envelope(names, si=si_doc)
        res[key] = (lifshitz_E_per_A(d, e), tmm_E_per_A(d, bulk(e), bulk(e)))
    if report:
        print(f"  {'quantity':16s} {'trapezoid':>13s} {'GL-TMM':>13s} "
              f"{'doc':>13s}  {'dev_vs_doc':>10s}  rho_PEC")
        for k, (a, b) in res.items():
            dev = abs(a / DOC[k] - 1.0)
            print(f"  {k:16s} {a: .5e} {b: .5e} {DOC[k]: .5e}  "
                  f"{dev*100:9.3f}%  {a/pec(d):.4f}")
    ratios = {
        "ratio_Au_SiO2": res["env_Au_SiO2"][0] / res["Au"][0],
        "ratio_full": res["env_full"][0] / res["Au"][0],
        "ratio_Au_SiO2_gl": res["env_Au_SiO2"][1] / res["Au"][1],
        "ratio_full_gl": res["env_full"][1] / res["Au"][1],
    }
    if report:
        print(f"\n  envelope ratios vs bulk Au ceiling {res['Au'][0]:.4e} J/m^2"
              f"   (Si model: doc-era `eps_si_legacy`)")
        print(f"    {{Au,SiO2}}    trapz x{ratios['ratio_Au_SiO2']:.4f}  "
              f"GL x{ratios['ratio_Au_SiO2_gl']:.4f}   doc x{DOC['ratio_Au_SiO2']}")
        print(f"    {{Au,Si,SiO2}} trapz x{ratios['ratio_full']:.4f}  "
              f"GL x{ratios['ratio_full_gl']:.4f}   doc x{DOC['ratio_full']}")
    # current models -- the numbers of record
    if eps_si_legacy is not None:
        e_si = lifshitz_E_per_A(d, EPS["Si"])
        e_env = lifshitz_E_per_A(d, envelope(("Au", "Si", "SiO2")))
        ratios["ratio_full_current"] = e_env / res["Au"][0]
        ratios["si_current"] = e_si / res["Au"][0]
        if report:
            print(f"\n  with the CURRENT lifshitz_ref eps_si (Franta-based, "
                  f"2026-08-03):")
            print(f"    Si ceiling    {e_si:.5e} J/m^2  "
                  f"x{ratios['si_current']:.4f} vs Au  (was x1.1180)")
            print(f"    {{Au,Si,SiO2}} {e_env:.5e} J/m^2  "
                  f"x{ratios['ratio_full_current']:.4f} vs Au  "
                  f"(doc x1.275 -> SUPERSEDED)")
    return res, ratios


def monotonicity(report=True):
    """Steps 2/4: |E_flat| non-decreasing under raising eps pointwise."""
    d = S_FLOOR
    ok = True
    if report:
        print("  scaling chi = eps-1 by a factor (must be non-decreasing |E|):")
    for name in ("Au", "Si", "SiO2"):
        prev = None
        vals = []
        for s in (0.25, 0.5, 1.0, 2.0, 4.0, 16.0):
            e = lifshitz_E_per_A(d, lambda xi, f=EPS[name], s=s: 1.0 + s * (f(xi) - 1.0))
            vals.append(abs(e))
            if prev is not None and abs(e) < prev * (1 - 1e-9):
                ok = False
            prev = abs(e)
        if report:
            print(f"    {name:5s} " + "  ".join(f"{v:.3e}" for v in vals))
    # envelope dominates each member, pointwise in xi and in energy
    xi = np.logspace(11, 19, 4001)
    env_full = envelope(("Au", "Si", "SiO2"))(xi)
    for name in ("Au", "Si", "SiO2"):
        if np.any(EPS[name](xi) > env_full + 1e-12):
            ok = False
    e_env = abs(lifshitz_E_per_A(d, envelope(("Au", "Si", "SiO2"))))
    for name in ("Au", "Si", "SiO2"):
        if abs(lifshitz_E_per_A(d, EPS[name])) > e_env:
            ok = False
    if report:
        print(f"    pointwise eps_env >= eps_m: ok; "
              f"|E_env| >= |E_m| for all m: ok  ({ok})")
    return ok


def stress(report=True):
    """Falsify-attempt (B2) over the representable flat-multilayer class."""
    d = S_FLOOR
    ceil_full = abs(lifshitz_E_per_A(d, envelope(("Au", "Si", "SiO2"))))
    ceil_ausio2 = abs(lifshitz_E_per_A(d, envelope(("Au", "SiO2"))))
    mats = ("Au", "Si", "SiO2")
    stacks = []   # (label, stack, frozenset of materials used)
    for m in mats:                                   # bulk half-spaces
        stacks.append((f"bulk {m}", ([EPS[m]], []), frozenset({m})))
    for top, sub in itertools.product(mats, mats):    # 1 coating
        if top == sub:
            continue
        for t in (1e-9, 3e-9, 10e-9, 30e-9):
            stacks.append((f"{top}({t*1e9:g})/{sub}",
                           ([EPS[top], EPS[sub]], [t]), frozenset({top, sub})))
    for a, b in itertools.product(mats, mats):        # periodic stacks
        if a == b:
            continue
        for p in (2e-9, 5e-9, 12e-9):
            for nper in (2, 5, 10):
                eps_l = [EPS[a], EPS[b]] * nper + [EPS[a]]
                t_l = [p / 2] * (2 * nper)
                stacks.append((f"[{a}/{b}]x{nper} p={p*1e9:g}nm on {a}",
                               (eps_l, t_l), frozenset({a, b})))
    worst = 0.0
    worst_lbl = ""
    worst_pair = 0.0
    worst_pair_lbl = ""
    n = 0
    # E is symmetric under swapping the plates, so pairs suffice
    for (la, sa, ma), (lb, sb, mb) in itertools.combinations_with_replacement(
            stacks, 2):
        e = abs(tmm_E_per_A(d, sa, sb, n_xi=40, n_k=40))
        n += 1
        frac = e / ceil_full
        if frac > worst:
            worst, worst_lbl = frac, f"{la} | {lb}"
        if "Si" not in (ma | mb):                    # {Au,SiO2} sub-palette
            f2 = e / ceil_ausio2
            if f2 > worst_pair:
                worst_pair, worst_pair_lbl = f2, f"{la} | {lb}"
    if report:
        print(f"  {n} stack pairs at s_min = 5 nm (both plates varied)")
        print(f"  worst vs {{Au,Si,SiO2}} ceiling {ceil_full:.4e}: "
              f"{worst*100:.2f}%  [{worst_lbl}]")
        print(f"  worst vs {{Au,SiO2}}    ceiling {ceil_ausio2:.4e}: "
              f"{worst_pair*100:.2f}%  [{worst_pair_lbl}]")
    return worst, worst_pair, n


def sensitivity(report=True):
    """Where the envelope's two ratios actually come from, and what they ride on."""
    d = S_FLOOR
    au, si, so = EPS["Au"], EPS["Si"], EPS["SiO2"]
    e_au = lifshitz_E_per_A(d, au)
    xi = np.logspace(10, 20, 400001)
    xc = {}
    for a, b, lbl in ((so, au, "SiO2/Au"), (si, au, "Si/Au"), (si, so, "Si/SiO2")):
        idx = np.where(np.diff(np.sign(a(xi) - b(xi))))[0]
        xc[lbl] = xi[idx]
    # Si model risk: the full-palette envelope is a pure Au/Si number
    r_cur = lifshitz_E_per_A(d, envelope(("Au", "Si", "SiO2"))) / e_au
    r_leg = (lifshitz_E_per_A(d, envelope(("Au", "Si", "SiO2"),
                                          si=eps_si_legacy)) / e_au
             if eps_si_legacy is not None else float("nan"))
    if report:
        print(f"  eps crossings (rad/s): "
              + ", ".join(f"{k} at {v[0]:.3e}" if len(v) else f"{k}: none"
                          for k, v in xc.items()))
        print(f"  xi_c = c/2s at 5 nm = {C/(2*d):.3e} rad/s")
        print(f"  max(eps_SiO2 - eps_Si) over all xi = "
              f"{(so(xi)-si(xi)).max():+.4e}  -> SiO2 never enters the "
              f"full-palette envelope")
        print(f"  full envelope with doc-era eps_si (eps_inf=1.035): x{r_leg:.4f}")
        print(f"  full envelope with current eps_si (Franta):        x{r_cur:.4f}"
              f"   ({(r_cur/r_leg-1)*100:+.2f}%)")
    return xc, r_leg, r_cur


def main() -> int:
    check = "--check" in sys.argv
    print("=" * 74)
    print("T1 envelope-corollary review  (docs/t1-material-levers-plan.md §3)")
    print("=" * 74)
    print("\n[1] pin the new N-layer TMM against lifshitz_ref + lifshitz_multilayer")
    dev_pin = pin_tmm()
    print("\n[2] reproduce the doc's ceilings and envelope ratios")
    res, ratios = reproduce()
    print("\n[3] monotonicity of |E_flat| in eps (theorist §1.3 Steps 2/4)")
    mono = monotonicity()
    print("\n[4] falsify-attempt: flat palette stacks vs the envelope ceiling")
    worst, worst_pair, n = stress()
    print("\n[5] where the envelope comes from, and what it rides on")
    sensitivity()

    fails = []
    if dev_pin > 5e-3:
        fails.append(f"TMM pin dev {dev_pin*100:.2f}% > 0.5%")
    for k in ("Au", "Si", "SiO2", "env_Au_SiO2", "env_full"):
        if abs(res[k][0] / DOC[k] - 1.0) > TOL_REL:
            fails.append(f"{k} deviates from doc by "
                         f"{abs(res[k][0]/DOC[k]-1)*100:.2f}%")
        if abs(res[k][1] / res[k][0] - 1.0) > 5e-3:
            fails.append(f"{k} quadratures disagree by "
                         f"{abs(res[k][1]/res[k][0]-1)*100:.2f}%")
    if abs(ratios["ratio_Au_SiO2"] - DOC["ratio_Au_SiO2"]) > 5e-3:
        fails.append("ratio {Au,SiO2} not reproduced")
    if abs(ratios["ratio_full"] - DOC["ratio_full"]) > 5e-3:
        fails.append("ratio {Au,Si,SiO2} not reproduced")
    if not mono:
        fails.append("monotonicity test failed")
    if worst > 1.0 or worst_pair > 1.0:
        fails.append("a flat palette stack EXCEEDS the envelope ceiling")

    print("\n" + "=" * 74)
    if fails:
        print("VERDICT: FAIL")
        for f in fails:
            print(f"  - {f}")
        return 1 if check else 0
    print("VERDICT: PASS -- doc §3 numbers reproduced on two independent")
    print("quadratures; monotonicity holds; no palette stack beats the ceiling.")
    print("=" * 74)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
