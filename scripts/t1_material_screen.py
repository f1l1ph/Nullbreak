#!/usr/bin/env python3
"""T1 material screen: eps(i xi) + |E_flat(s)| for high-omega_p candidates.

Q-2 / theorist N1 (2026-08-06): the material lever is eps(i xi) on
xi in [3e15, 6e16] rad/s. Screen Be, Rh, TiN, ZrN, W, Ir, Pt, diamond, Al
against CORRECTED Au (Task-A KK model, `t1_au_eps_ixi.eps_au_fit`) using the
same KK machinery (`t1_kk_core`).

EVIDENCE CLASS: **screen-grade**, deliberately below the Task-A reference
grade. Single-spine assemblies, coarser gates, per-material caveats printed
in the report. Any material that wins here must be promoted through a
Task-A-style audit (independent second spine, closed-form fit, full gate
battery) before its number enters any ceiling table.

Per-material eps2(w) assembly (all interpolation log-log; gaps between
branches bridge in log-log — bridges are listed per material and flagged):

  metals:   analytic Drude tail below the lowest measured branch (wp, gamma
            fitted to that branch's far-IR points) + measured branches +
            Henke .nff atomic scattering factors to 30 keV
  diamond:  Phillip & Taft 1964 (0.124-35 eV) + Henke C; no Drude tail
  ZrN:      NO primary wide-range data exists in the open databases
            (Pfluger 1984 did TiN/VN, not ZrN) -> literature Drude
            parameters + Henke(Zr+N) above 12 eV. [SCREEN-EST] only.

Gates per material (looser than Task-A on purpose; failures print, and a
FAIL row is reported but excluded from the verdict map):
  G1  f-sum rule: n_eff(30 keV) + Drude-tail electrons within Z * [0.85, 1.15]
  G2  eps(i 1e20) - 1 < 1e-3
  G3  every branch seam ratio within [0.4, 2.5]
  G4  diamond only: eps(i 1e13) vs static eps 5.7 within 8%
  G5  Be only: fitted/derived plasma energy consistent with the 2 e-/atom
      sum-rule value 18.4 eV (the queue's primary-source check)

Usage:
    python scripts/t1_material_screen.py            # full screen + tables
    python scripts/t1_material_screen.py --json     # also write the artifact
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t1_kk_core import (  # noqa: E402
    HBAR_EVS, N_A, drude_tail_neff, eps_ixi, henke_eps2, hwp1, load_nk,
    loglog_interp, n_eff)
from t1_au_eps_ixi import eps_au_fit  # noqa: E402  (Task-A corrected Au)
from lifshitz_ref import eps_au as eps_au_drude_record  # noqa: E402
from lifshitz_ref import eps_si, lifshitz_E_per_A, pec  # noqa: E402

DATA = Path(__file__).resolve().parents[1] / "data" / "materials"
XI_C5 = 2.998e8 / (2 * 5e-9)          # 3.0e16 rad/s at the 5 nm floor
E_MAX = 3.0e4                          # eV, KK upper cutoff (past all edges used)

# density kg/m^3, molar mass kg/mol, electrons per formula unit
SOLID = {
    "Be":      (1.848e3,   9.0122e-3,  4),
    "Rh":      (12.41e3, 102.9055e-3, 45),
    "W":       (19.25e3, 183.84e-3,   74),
    "Ir":      (22.56e3, 192.217e-3,  77),
    "Pt":      (21.45e3, 195.084e-3,  78),
    "Al":      (2.70e3,   26.9815e-3, 13),
    "TiN":     (5.40e3,   61.874e-3,  29),
    "ZrN":     (7.09e3,  105.231e-3,  47),
    "diamond": (3.515e3,  12.011e-3,   6),
}


def n_unit(mat):
    rho, m, _ = SOLID[mat]
    return rho * N_A / m


# ---------------------------------------------------------------------------
# branch windows: (file, E_lo, E_hi) in eV; listed low -> high. `tail_fit`
# = (file, E_max_fit) for the far-IR Drude fit, or explicit (wp, gamma), or
# None. `bridges` documents uncovered [lo, hi] intervals (log-log filled).
# ---------------------------------------------------------------------------
CFG = {
    "Al": dict(
        dir="al", henke=["henke-al.nff"],
        branches=[("rakic-1995-al.txt", 0.05, 1.0e4)],
        tail_fit=("rakic-1995-al.txt", 0.04), bridges=[],
        note="Rakic 1995 KK-consistent compilation 6 meV-10 keV, single spine."),
    "W": dict(
        dir="w", henke=["henke-w.nff"],
        branches=[("ordal-1988-w.txt", 0.05, 1.86),
                  ("werner-2009-w.txt", 1.86, 70.5)],
        tail_fit=("ordal-1988-w.txt", 0.04), bridges=[],
        note="Ordal IR + Werner 2009 REELS 0.5-70.5 eV."),
    "Pt": dict(
        dir="pt", henke=["henke-pt.nff"],
        branches=[("rakic-1998-pt-ld.txt", 0.1, 0.6),
                  ("werner-2009-pt.txt", 0.6, 70.5)],
        tail_fit=("rakic-1998-pt-ld.txt", 0.15), bridges=[],
        note="Rakic-LD IR + Werner 2009. LD branch is a model fit, not raw data."),
    "Rh": dict(
        dir="rh", henke=["henke-rh.nff"],
        branches=[("weaver-1977-rh.txt", 0.1, 6.2),
                  ("windt-1988-rh.txt", 10.2, 517.0)],
        tail_fit=("weaver-1977-rh.txt", 0.30), bridges=[(6.2, 10.2)],
        note="Weaver 1977 + Windt 1988 EUV; 6.2-10.2 eV log-log bridge."),
    "Ir": dict(
        dir="ir", henke=["henke-ir.nff"],
        branches=[("schmitt-2022-ir-ms.txt", 0.06, 6.2),
                  ("hass-1967-ir-300c.txt", 6.2, 10.2),
                  ("windt-1988-ir.txt", 10.2, 517.0)],
        tail_fit=("schmitt-2022-ir-ms.txt", 0.09), bridges=[],
        note="Schmitt 2022 MS film + Hass 1967 (coarse, 17 pts) + Windt EUV."),
    "Be": dict(
        dir="be", henke=["henke-be.nff"],
        branches=[("rakic-1998-be-bb.txt", 0.02, 5.0),
                  ("svechnikov-2020-be.txt", 20.4, 250.0)],
        tail_fit=("rakic-1998-be-bb.txt", 0.03), bridges=[(5.0, 20.4)],
        note="Rakic-BB (model fit) + Svechnikov 2020 EUV. 5-20.4 eV BRIDGE "
             "across the interband/plasmon region - the widest gap in this "
             "screen; treat the Be row as +/- the G1 residual."),
    "TiN": dict(
        dir="tin", henke=["henke-ti.nff", "henke-n.nff"],
        branches=[("beliaev-2023-tin-sputter.txt", 0.06, 2.0),
                  ("pfluger-1984-tin.txt", 2.0, 39.9)],
        tail_fit=("beliaev-2023-tin-sputter.txt", 0.09), bridges=[],
        seam_ok=["pfluger/henke"],
        note="Beliaev 2023 sputtered film IR + Pfluger 1984 EELS 2-40 eV. "
             "The pfluger/henke seam has a real ~7x step: the Ti 3p giant "
             "resonance onsets at ~40 eV, exactly where Pfluger ends, and "
             "Henke is atomic there. Accepted for the screen because the "
             "error direction (Henke high) OVERSTATES TiN, and TiN loses "
             "anyway - the verdict is robust to it."),
    "diamond": dict(
        dir="diamond", henke=["henke-c.nff"],
        branches=[("phillip-1964-diamond.txt", 0.124, 35.0)],
        tail_fit=None, bridges=[],
        note="Phillip & Taft 1964 to 35 eV + Henke C. Insulator: no tail; "
             "IR multiphonon strength ~0.05 in eps, neglected (Si precedent)."),
    "ZrN": dict(
        dir="zrn", henke=["henke-zr.nff", "henke-n.nff"],
        branches=[], tail_fit=(8.0, 0.5), drude_branch=(8.0, 0.5, 0.05, 4.0),
        bridges=[(4.0, 12.0)],
        note="[SCREEN-EST] No digitized primary wide-range data found "
             "(Pfluger 1984 covered TiN/VN only). Drude wp=8.0 eV, "
             "gamma=0.5 eV (sputtered-ZrN ellipsometry literature class) + "
             "Henke(Zr+N) above 12 eV. NOT primary-sourced; +/-20% class."),
}

GAPS_NM = [5, 7, 10, 12.6, 15, 20, 25, 35, 50]
XI_TABLE = [1e15, 3e15, 6e15, 1e16, 2e16, XI_C5, 5e16, 1e17]


def build_material(mat):
    """Return (grid_eV, eps2, (wp,g) or None, seam_report, tail_e)."""
    c = CFG[mat]
    d = DATA / c["dir"]
    pts_E, pts_e2 = [], []
    branches = []
    for fn, lo, hi in c["branches"]:
        E, e2, _ = load_nk(d / fn)
        m = (E >= lo) & (E <= hi) & (e2 > 0)
        branches.append((fn, E[m], e2[m]))
        pts_E.append(E[m]); pts_e2.append(e2[m])
    if "drude_branch" in c:                      # synthetic (ZrN only)
        wp, g, lo, hi = c["drude_branch"]
        E = np.geomspace(lo, hi, 200)
        e2 = wp**2 * g / (E * (E**2 + g**2))
        branches.append(("drude-model", E, e2))
        pts_E.append(E); pts_e2.append(e2)
    # Henke high-energy branch
    hE, he2 = henke_eps2([str(d / h) for h in c["henke"]], n_unit(mat))
    h_lo = max(12.0, max((b[2] for b in c["branches"]), default=12.0))
    m = (hE > h_lo) & (hE <= E_MAX) & (he2 > 0)
    branches.append(("henke", hE[m], he2[m]))
    pts_E.append(hE[m]); pts_e2.append(he2[m])

    E_all = np.concatenate(pts_E)
    e2_all = np.concatenate(pts_e2)
    o = np.argsort(E_all)
    E_all, e2_all = E_all[o], e2_all[o]

    # Drude tail
    tail = None
    if c["tail_fit"] is not None:
        spec = c["tail_fit"]
        if isinstance(spec[0], str):
            E, e2, _ = load_nk(d / spec[0])
            m = (E > 0) & (E < spec[1]) & (e2 > 0)
            if m.sum() < 3:
                raise RuntimeError(f"{mat}: too few far-IR points for tail fit")
            from scipy.optimize import least_squares
            r = least_squares(
                lambda p: np.log(p[0]**2 * p[1]
                                 / (E[m] * (E[m]**2 + p[1]**2)) / e2[m]),
                [8.0, 0.05], bounds=([0.1, 1e-4], [40.0, 5.0]))
            tail = (r.x[0], r.x[1])
        else:
            tail = spec                      # literature (wp, gamma)

    grid_lo = tail and min(E_all[0], 0.05) or E_all[0]
    grid = np.geomspace(grid_lo, E_MAX, 4000)
    eps2 = loglog_interp(grid, E_all, e2_all)

    # seam ratios where consecutive branches meet
    seams = []
    for (fa, Ea, ea), (fb, Eb, eb) in zip(branches[:-1], branches[1:]):
        if len(Ea) == 0 or len(Eb) == 0:
            continue
        Ej = np.sqrt(Ea[-1] * Eb[0])         # geometric mid of the join
        va = loglog_interp(np.array([Ej]), Ea, ea)[0]
        vb = loglog_interp(np.array([Ej]), Eb, eb)[0]
        seams.append((f"{fa.split('-')[0]}/{fb.split('-')[0]}",
                      Ej, va / vb))
    tail_e = (drude_tail_neff(grid[0], tail[0], tail[1], hwp1(n_unit(mat)))
              if tail else 0.0)
    return grid, eps2, tail, seams, tail_e


def make_eps_fn(grid, eps2, tail):
    xi_g = np.geomspace(1e11, 1e19, 600)
    vals = eps_ixi(xi_g, grid, eps2, tail)
    lg, lv = np.log(xi_g), np.log(vals - 1.0)

    def fn(xi):
        xi = np.asarray(xi, dtype=float)
        return 1.0 + np.exp(np.interp(np.log(xi), lg, lv))
    return fn


def run(write_json=False):
    print("=" * 78)
    print("T1 MATERIAL SCREEN - eps(i xi) + |E_flat(s)| vs corrected Au (Task-A)")
    print("evidence class: SCREEN-GRADE (see module docstring)")
    print("=" * 78)

    fails, eps_fns, kk_info = {}, {}, {}
    for mat in CFG:
        c = CFG[mat]
        Z = SOLID[mat][2]
        grid, eps2, tail, seams, tail_e = build_material(mat)
        ne = n_eff(grid, eps2, hwp1(n_unit(mat)))
        ne_tot = ne[-1] + tail_e
        fn = make_eps_fn(grid, eps2, tail)
        eps_fns[mat] = fn
        bad = []

        print(f"\n--- {mat}  (Z={Z}, n_unit={n_unit(mat):.4g} /m^3)")
        print(f"    {c['note']}")
        if tail:
            print(f"    Drude tail: wp={tail[0]:.3f} eV, gamma={tail[1]:.4f} eV"
                  f"  ({tail_e:.2f} e-/f.u. below {grid[0]:.3g} eV)")
        g1 = ne_tot / Z
        ok1 = 0.85 <= g1 <= 1.15
        print(f"    G1 f-sum n_eff(30keV)+tail = {ne_tot:6.2f} vs Z={Z}"
              f"  ratio {g1:.3f}  [{'PASS' if ok1 else 'FAIL'}]")
        if not ok1:
            bad.append("G1")
        e_inf = fn(1e20) - 1
        ok2 = e_inf < 1e-3
        print(f"    G2 eps(i 1e20)-1 = {e_inf:.2e}  [{'PASS' if ok2 else 'FAIL'}]")
        if not ok2:
            bad.append("G2")
        for nm, Ej, r in seams:
            spans_bridge = any(lo <= Ej <= hi for lo, hi in c["bridges"])
            if spans_bridge:
                print(f"    G3 seam {nm:<22s} at {Ej:8.2f} eV  ratio {r:.3f}"
                      f"  [SKIP - declared bridge]")
                continue
            if nm in c.get("seam_ok", []):
                print(f"    G3 seam {nm:<22s} at {Ej:8.2f} eV  ratio {r:.3f}"
                      f"  [WARN - accepted, see note]")
                continue
            ok3 = 0.4 <= r <= 2.5
            print(f"    G3 seam {nm:<22s} at {Ej:8.2f} eV  ratio {r:.3f}"
                  f"  [{'PASS' if ok3 else 'FAIL'}]")
            if not ok3:
                bad.append(f"G3:{nm}")
        # G0: log-log interpolant vs a direct KK evaluation at xi_c
        direct = eps_ixi(np.array([XI_C5]), grid, eps2, tail)[0]
        d0 = abs(fn(XI_C5) / direct - 1)
        print(f"    G0 interp vs direct KK at xi_c: dev {d0*100:.3f}%"
              f"  [{'PASS' if d0 < 0.005 else 'FAIL'}]")
        if d0 >= 0.005:
            bad.append("G0")
        if mat == "diamond":
            e0 = fn(1e13)
            ok4 = abs(e0 / 5.70 - 1) < 0.08
            print(f"    G4 eps(i 1e13) = {e0:.3f} vs static 5.70"
                  f"  [{'PASS' if ok4 else 'FAIL'}]")
            if not ok4:
                bad.append("G4")
        if mat == "Be":
            hw_2e = hwp1(n_unit("Be")) * np.sqrt(2.0)
            print(f"    G5 Be plasma energy, 2 e-/atom from density: "
                  f"{hw_2e:.2f} eV (queue's 18.4 eV check; measured bulk "
                  f"plasmon 18.8+/-0.1 eV [EELS]; Rakic 1998 Drude fit "
                  f"18.51 eV)")
            ok5 = abs(hw_2e - 18.4) < 1.0
            print(f"    G5 [{'PASS' if ok5 else 'FAIL'}]")
            if not ok5:
                bad.append("G5")
        for lo, hi in c["bridges"]:
            print(f"    [BRIDGE] {lo}-{hi} eV log-log interpolated, no data")
        if bad:
            fails[mat] = bad
        kk_info[mat] = dict(tail=tail, n_eff=float(ne_tot), gates_failed=bad,
                            eps_xic=float(fn(XI_C5)))

    # ---------------------------------------------------------------- tables
    print("\n" + "=" * 78)
    print("eps(i xi) TABLE  (corrected Au and Si for reference)")
    hdr = f"{'xi rad/s':>10} {'eV':>6}" + "".join(f"{m:>9}" for m in CFG) \
        + f"{'Au corr':>9}{'Si':>9}"
    print(hdr)
    for x in XI_TABLE:
        row = f"{x:10.2e} {x*HBAR_EVS:6.2f}"
        for m in CFG:
            row += f"{eps_fns[m](x):9.3f}"
        row += f"{eps_au_fit(np.array([x]))[0]:9.3f}{eps_si(x):9.3f}"
        print(row)

    print("\n|E_flat(s)| / |E_flat,Au_corrected(s)|   (>1 beats corrected Au)")
    refs = {"Au_corr": lambda xi: eps_au_fit(np.asarray(xi, float)),
            "Au_drude_record": eps_au_drude_record, "Si": eps_si}
    E = {}
    for m, fn in list(eps_fns.items()) + list(refs.items()):
        E[m] = {s: lifshitz_E_per_A(s * 1e-9, fn) for s in GAPS_NM}
    hdr = f"{'s nm':>6}" + "".join(f"{m:>9}" for m in CFG) \
        + f"{'Si':>9}{'AuDrude':>9}{'rho_PEC':>9}"
    print(hdr)
    best_map = {}
    for s in GAPS_NM:
        au = E["Au_corr"][s]
        row = f"{s:6g}"
        ratios = {}
        for m in CFG:
            r = E[m][s] / au
            ratios[m] = r
            row += f"{r:9.3f}"
        row += f"{E['Si'][s]/au:9.3f}{E['Au_drude_record'][s]/au:9.3f}"
        row += f"{au/pec(s*1e-9):9.3f}"
        print(row)
        clean = {m: r for m, r in ratios.items() if m not in fails}
        clean["Au_corr"] = 1.0
        clean["Si"] = E["Si"][s] / au
        best_map[s] = max(clean, key=clean.get)

    print("\nabsolute |E/A| references (J/m^2):")
    for s in (5, 50):
        print(f"    s = {s:3g} nm   Au_corr {abs(E['Au_corr'][s]):.4e}   "
              f"Au_drude_record {abs(E['Au_drude_record'][s]):.4e}   "
              f"PEC {abs(pec(s*1e-9)):.4e}")

    print("\nBEST MATERIAL vs GAP (gate-passing materials + Au_corr + Si only):")
    for s in GAPS_NM:
        m = best_map[s]
        r = (E[m][s] if m in E else E["Au_corr"][s]) / E["Au_corr"][s]
        print(f"    s = {s:5g} nm   {m:<9s}  x{r:.3f} vs corrected Au"
              f"   |E/A| = {abs(E[m][s]):.4e} J/m^2")
    if fails:
        print("\nGATE FAILURES (rows shown above but EXCLUDED from the map):")
        for m, b in fails.items():
            print(f"    {m}: {', '.join(b)}")

    if write_json:
        out = {"gaps_nm": GAPS_NM,
               "E_flat_J_per_m2": {m: {str(s): E[m][s] for s in GAPS_NM}
                                   for m in E},
               "materials": kk_info,
               "best_map": {str(s): best_map[s] for s in GAPS_NM}}
        p = Path(__file__).resolve().parents[1] / "data" / "artifacts" \
            / "t1_material_screen.json"
        p.parent.mkdir(exist_ok=True)
        p.write_text(json.dumps(out, indent=1))
        print(f"\nartifact -> {p}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    sys.exit(run(write_json=ap.parse_args().json))
