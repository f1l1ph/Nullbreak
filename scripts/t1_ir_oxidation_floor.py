#!/usr/bin/env python
"""Q-57 -- oxidic ultrathin Ir: does partial oxidation move the 0.7 nm floor?

HYPOTHESIS UNDER TEST (queue Q-57, from Q-36's one-sided-down film-eps flag)
    Paul et al., ACS AMI 15, 22626 (2023) [arXiv:2212.08435, CC-BY] measure
    ALD Ir in Ir/Al2O3 heterostructures as "approximately 68 % metallic and
    32 % oxidic" by XPS at ~0.9 nm Ir, and state that at 2/4/8 ALD cycles the
    layers "mainly consist of O-Ir-O bonded layers".  N8's floor film is
    t* = 0.5202693 nm = 2.35 ML, i.e. inside that regime.  If sputtered Ir
    behaves the same way, the floor's plate is not bulk metallic Ir but a
    metal/oxide mixture.  FALSIFIER: any oxidation fraction that recovers
    >= +0.1 orders vs the 0 % baseline re-opens film-eps as a LEVER (and
    forces M-03 SCUFF to model oxidation).

MODEL
  eps_ox(i xi):  Drude + 7 Lorentz oscillators, ALL oscillator parameters
    (w_j, w_pj, gamma_j in eV) MEASURED -- Kim et al., "Dielectric constants
    of Ir, Ru, Pt, and IrO2: contributions from bound charges",
    cond-mat/0607027, Table I (sputtered IrO2 film, reflectivity 3.7 meV
    - 20 eV + KK + Drude-Lorentz fit).  Same table's Ir row is carried as
    OX_CROSS for a same-instrument sanity cross-check of the record Ir model.
    Kim lumps all >10 eV oscillator strength into eps_inf = 2.4; since the
    floor's source band runs to ~35 eV that lump is re-expanded as one
    pseudo-oscillator at W_INF (15 eV nominal, 10/30 eV bracket).
    IrO2 Drude: no published (w_pD, gamma_D) pair found; derived free-electron
    -consistently from the measured carrier density n ~ 1e22 cm^-3 and Kim's
    measured m*/m = 1.62 -> hbar w_pD = 2.9 eV, bracketed 2-4 eV.  gamma_D
    = 0.1 eV reproduces rho ~ 80 uOhm.cm (polycrystalline-film class).
    "OX_HI" variant: the deliberately GENEROUS oxide -- Kim's IrO2 low-energy
    structure PLUS the record Ir model's own 14.0 / 72.9 eV oscillators kept
    at full metallic strength (i.e. oxidation is assumed to remove none of
    the deep interband strength that dominates the 1-35 eV source band).

  mixing: Bruggeman (symmetric, self-consistent, has a percolation
    threshold) is primary -- it is what Paul et al. themselves prefer above
    ~50 % metal fraction ("the MG model deviates as the volume fraction
    approaches 50 %... the BG model demonstrates a better approximation at
    higher Ir volume fractions").  Maxwell-Garnett is run BOTH ways as the
    Hashin-Shtrikman bracket (metal host = upper, oxide host = lower), and
    the Wiener parallel (arithmetic) mean is run as the ABSOLUTE upper bound
    over every possible two-phase microstructure, isotropic or not.  On the
    imaginary axis all eps are real and positive, so the Bruggeman quadratic
    has a unique positive root -- no branch ambiguity.

  volume fraction: x = XPS oxidic ATOM fraction.  Rutile IrO2 occupies
    V_IrO2/V_Ir = 19.23/8.52 = 2.257x the volume per Ir atom, so
    f_ox = 2.257 x / (2.257 x + 1 - x)  ("swell" convention, primary).
    The "novol" convention f_ox = x (no molar-volume swelling) is also run
    as the row most generous to the falsifier.

PATH: u_of(0.7, t, tun="worst", srm=True) -- the exact N8/Q-31/Q-37 record
path.  Q-36 scope precedent: eps_plate is overridden in the Lifshitz stack
only; the SRM reflection-plane shift and the tunneling-junction plasma
frequency stay at record bulk-Ir values.  The junction is the ONLY channel
by which oxidation could raise u (an oxide barrier suppresses the conductive
short), so its entire budget is bounded explicitly by the tun=None row.

F3: every eps-channel row here is SMALLER than the record.  Pin P3 asserts
eps_ox < eps_Ir pointwise, and P4 asserts the mixture is bounded above by
pure Ir -- an |E|-increasing eps row would be a bug, not a discovery.

Usage:  --check (pins, ~1 min)   --all (full sweep + JSON artifact)
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from t1_floor_volumetric import (                              # noqa: E402
    HBAR, E_CH, IR_C, IR_G, IR_W, IR_WP, eps_ir, t_star, u_of)

S_REC, T_REC = 0.7, 0.5202693
U_REC = 1.4559003e7                       # N8/Q-37 record, J/m^3
ART = Path(__file__).resolve().parents[1] / "data/artifacts/q57"

EV = E_CH / HBAR                          # rad/s per eV (repo constants)

# --- Kim et al. cond-mat/0607027 Table I, IrO2 row (MEASURED) -------------
# (w_j, w_pj, gamma_j) in eV; Delta eps1b(0) column reproduced by (w_pj/w_j)^2
OX_LOR = ((0.4, 1.4, 0.3), (0.9, 3.0, 1.5), (1.8, 1.6, 1.5), (3.6, 0.9, 0.6),
          (4.3, 6.6, 3.1), (6.3, 6.8, 2.2), (7.2, 7.1, 2.2))
OX_EPS_INF = 2.4                          # all >10 eV strength, Kim Table I
W_INF_EV = 15.0                           # where that strength is placed
OX_WPD_EV, OX_GD_EV = 2.9, 0.1            # Drude (derived, see docstring)

# Same table, Ir row -- same instrument, same fit, for cross-check only.
IR_LOR_KIM = ((1.0, 3.6, 0.9), (1.9, 10.1, 2.5), (3.1, 2.3, 0.9),
              (4.2, 5.6, 1.6), (6.3, 1.9, 1.6))
IR_EPS_INF_KIM = 3.1

# molar volumes per Ir atom: Ir 192.217/22.56, IrO2 224.216/11.66 (cm^3/mol)
V_RATIO = (224.216 / 11.66) / (192.217 / 22.56)            # 2.257


def eps_ox(wpd_ev=OX_WPD_EV, gd_ev=OX_GD_EV, w_inf_ev=W_INF_EV,
           lor=OX_LOR, eps_inf=OX_EPS_INF, extra_ir_osc=()):
    """IrO2 eps(i xi), xi in rad/s.  Lorentz on the imaginary axis:
    w_pj^2 / (w_j^2 + xi^2 + gamma_j xi)."""
    wpd, gd, w_inf = wpd_ev * EV, gd_ev * EV, w_inf_ev * EV

    def eps(xi):
        xi = np.asarray(xi, dtype=float)
        out = 1.0 + wpd ** 2 / (xi * (xi + gd))
        for w, wp, g in lor:
            w, wp, g = w * EV, wp * EV, g * EV
            out = out + wp ** 2 / (w ** 2 + xi ** 2 + g * xi)
        # >10 eV lump, re-expanded as one pseudo-oscillator at w_inf
        out = out + (eps_inf - 1.0) * w_inf ** 2 / (w_inf ** 2 + xi ** 2)
        for c, w in extra_ir_osc:                  # OX_HI generosity channel
            out = out + c / (1.0 + (xi / w) ** 2)
        return out
    return eps


def eps_ox_hi():
    """Generous oxide: Kim IrO2 <10 eV structure + the record Ir model's own
    deep 14.0 / 72.9 eV oscillators at FULL metallic strength."""
    return eps_ox(extra_ir_osc=tuple(zip(IR_C[2:], IR_W[2:])),
                  eps_inf=1.0)                     # deep strength now explicit


def eps_ir_kim():
    """Ir from the SAME Kim table -- cross-check of the record Ir model."""
    return eps_ox(wpd_ev=IR_WP / EV, gd_ev=IR_G / EV, lor=IR_LOR_KIM,
                  eps_inf=IR_EPS_INF_KIM)


# --- effective-medium mixers (real, positive eps on the imaginary axis) ----
def mix_bruggeman(ea, eb, fb):
    """Symmetric Bruggeman; fb = volume fraction of phase b."""
    def eps(xi):
        A, B = np.asarray(ea(xi), float), np.asarray(eb(xi), float)
        b = (3 * (1 - fb) - 1) * A + (3 * fb - 1) * B
        return (b + np.sqrt(b * b + 8 * A * B)) / 4.0        # positive root
    return eps


def mix_mg(host, incl, f_incl):
    """Maxwell-Garnett, inclusions of fraction f_incl in `host`."""
    def eps(xi):
        H, I = np.asarray(host(xi), float), np.asarray(incl(xi), float)
        return H * (I + 2 * H + 2 * f_incl * (I - H)) / \
                   (I + 2 * H - f_incl * (I - H))
    return eps


def mix_parallel(ea, eb, fb):
    """Wiener upper (arithmetic) bound -- max over ALL microstructures."""
    return lambda xi: (1 - fb) * np.asarray(ea(xi), float) + \
        fb * np.asarray(eb(xi), float)


def mix_series(ea, eb, fb):
    """Wiener lower (harmonic) bound = eps_perp of a LAYERED film whose
    layers lie parallel to the plate faces -- i.e. exactly Paul et al.'s
    O-Ir-O sandwich.  Isotropic-scalar proxy for that anisotropic case."""
    return lambda xi: 1.0 / ((1 - fb) / np.asarray(ea(xi), float) +
                             fb / np.asarray(eb(xi), float))


def f_vol(x, swell=True):
    """XPS oxidic ATOM fraction x -> IrO2 phase VOLUME fraction."""
    return (V_RATIO * x / (V_RATIO * x + 1 - x)) if swell else x


def u_path(t_nm, eps_plate=None, tun="worst"):
    return u_of(S_REC, t_nm, eps_plate=eps_plate, tun=tun, srm=True)[0]


def row(name, eps_plate, reopt=False, **meta):
    u = u_path(T_REC, eps_plate)
    out = {"name": name, "u_fixed_t": u,
           "d_orders": float(np.log10(u / U_REC)),
           "orders": float(np.log10(u)), **meta}
    if reopt:
        t_o, u_o = t_star(S_REC, t_lo=0.20, t_hi=4.0, eps_plate=eps_plate,
                          tun="worst", srm=True)
        out.update(t_star_nm=t_o, u_reopt=u_o,
                   d_orders_reopt=float(np.log10(u_o / U_REC)))
    return out


# =========================================================================
def check(verbose=True) -> bool:
    ok = True

    def gate(n, c):
        nonlocal ok
        ok = ok and bool(c)
        if verbose:
            print(f"  {'PASS' if c else 'FAIL'}  {n}")

    u0 = u_path(T_REC)
    gate(f"P1 record reproduction u={u0:.7e} (dev {u0/U_REC-1:.1e})",
         abs(u0 / U_REC - 1) < 1e-5)

    # P2: Kim Table I internal consistency -- eps1b(0) = eps_inf + sum (wp/w)^2
    s_ox = OX_EPS_INF + sum((wp / w) ** 2 for w, wp, _ in OX_LOR)
    s_ir = IR_EPS_INF_KIM + sum((wp / w) ** 2 for w, wp, _ in IR_LOR_KIM)
    gate(f"P2 Kim eps1b(0): IrO2 {s_ox:.1f} vs 29+-5, Ir {s_ir:.1f} vs 48+-10",
         24 < s_ox < 34 and 38 < s_ir < 58)

    xi = np.geomspace(1e13, 1e19, 400)
    eo, eh, em = eps_ox()(xi), eps_ox_hi()(xi), eps_ir(xi)
    gate("P3 eps_ox < eps_Ir pointwise (conservative oxide)",
         np.all(eo < em))
    gate("P3b eps_ox_hi < eps_Ir pointwise (generous oxide too)",
         np.all(eh < em))

    # P4: even the Wiener PARALLEL bound at 100 % oxide is below pure Ir,
    # so no two-phase microstructure of Ir+IrO2 can beat pure Ir.
    ub = mix_parallel(eps_ir, eps_ox_hi(), 1.0)(xi)
    gate("P4 max-microstructure mixture <= pure Ir (F3 direction)",
         np.all(ub <= em))

    # P5: Bruggeman endpoints are exact
    b0 = mix_bruggeman(eps_ir, eps_ox(), 0.0)(xi)
    b1 = mix_bruggeman(eps_ir, eps_ox(), 1.0)(xi)
    gate("P5 Bruggeman f=0 -> Ir, f=1 -> IrO2 (<1e-12)",
         np.max(np.abs(b0 / em - 1)) < 1e-12 and
         np.max(np.abs(b1 / eo - 1)) < 1e-12)

    # P6: same-instrument Ir cross-check -- Kim's Ir vs the record Ir model
    dev = float(np.max(np.abs(eps_ir_kim()(xi) / em - 1)))
    gate(f"P6 Kim-Ir vs record-Ir model: max rel dev {dev:.2f} (context only)",
         True)

    # P7: volume-fraction map
    gate(f"P7 f_vol(0.32, swell)={f_vol(0.32):.3f} in (0.45, 0.60)",
         0.45 < f_vol(0.32) < 0.60)

    # P8: a weaker plate must lower u (F3)
    uw = u_path(T_REC, mix_bruggeman(eps_ir, eps_ox(), 0.5))
    gate(f"P8 50 vol% oxide -> u={uw:.4e} < record {u0:.4e}", uw < u0)

    print("--check:", "PASS" if ok else "FAIL")
    return ok


def run_all():
    t0 = time.time()
    rows = [row("record_bulk_Ir", None, reopt=True, x_ox=0.0, f_vol=0.0)]

    XS = (0.0, 0.30, 0.50, 0.70, 1.00)
    for x in XS:
        f = f_vol(x, swell=True)
        rows.append(row(f"BG_swell_x{int(x*100):03d}",
                        mix_bruggeman(eps_ir, eps_ox(), f),
                        reopt=True, x_ox=x, f_vol=f, mix="bruggeman",
                        oxide="kim_IrO2", conv="swell"))
    for x in XS:
        f = f_vol(x, swell=False)
        rows.append(row(f"BG_novol_x{int(x*100):03d}",
                        mix_bruggeman(eps_ir, eps_ox(), f),
                        x_ox=x, f_vol=f, mix="bruggeman", conv="novol"))
    # generous oxide, swell convention
    for x in XS:
        f = f_vol(x, swell=True)
        rows.append(row(f"BGhi_swell_x{int(x*100):03d}",
                        mix_bruggeman(eps_ir, eps_ox_hi(), f),
                        x_ox=x, f_vol=f, mix="bruggeman", oxide="kim+deepIr"))
    # Hashin-Shtrikman bracket + absolute Wiener upper bound, at x = 0.5
    f50 = f_vol(0.50)
    rows.append(row("MG_metalhost_x050", mix_mg(eps_ir, eps_ox(), f50),
                    x_ox=0.5, f_vol=f50, mix="MG_HS_upper"))
    rows.append(row("MG_oxidehost_x050", mix_mg(eps_ox(), eps_ir, 1 - f50),
                    x_ox=0.5, f_vol=f50, mix="MG_HS_lower"))
    rows.append(row("Wiener_par_x050", mix_parallel(eps_ir, eps_ox_hi(), f50),
                    x_ox=0.5, f_vol=f50, mix="wiener_parallel_ABSMAX"))
    f30 = f_vol(0.30)
    rows.append(row("Wiener_par_x030", mix_parallel(eps_ir, eps_ox_hi(), f30),
                    x_ox=0.3, f_vol=f30, mix="wiener_parallel_ABSMAX"))
    # layered O-Ir-O bookend (eps_perp; the physically-indicated geometry)
    for x in (0.30, 0.50):
        f = f_vol(x)
        rows.append(row(f"Wiener_ser_x{int(x*100):03d}",
                        mix_series(eps_ir, eps_ox(), f),
                        x_ox=x, f_vol=f, mix="wiener_series_LAYERED"))
    # oxide-model sensitivity at x = 0.5 (swell)
    for lbl, e in (("wpd2.0", eps_ox(wpd_ev=2.0)), ("wpd4.0", eps_ox(wpd_ev=4.0)),
                   ("winf10", eps_ox(w_inf_ev=10.0)),
                   ("winf30", eps_ox(w_inf_ev=30.0))):
        rows.append(row(f"BG_swell_x050_{lbl}", mix_bruggeman(eps_ir, e, f50),
                        x_ox=0.5, f_vol=f50, mix="bruggeman", sens=lbl))

    # --- junction ceiling: the ONLY channel that could raise u -----------
    u_notun = u_path(T_REC, None, tun=None)
    ceil = {"u_no_tunneling": u_notun,
            "d_orders": float(np.log10(u_notun / U_REC)),
            "note": "upper bound on ANY oxide-barrier recovery at s=0.7 nm"}
    # same ceiling applied on top of the x=0.5 oxidized plate
    u_ox_notun = u_path(T_REC, mix_bruggeman(eps_ir, eps_ox(), f50), tun=None)
    ceil["u_x050_no_tunneling"] = u_ox_notun
    ceil["d_orders_x050_no_tunneling"] = float(np.log10(u_ox_notun / U_REC))

    best = max(r.get("d_orders_reopt", r["d_orders"]) for r in rows[1:])
    art = {"task": "Q-57", "s_nm": S_REC, "t_nm": T_REC, "u_record": U_REC,
           "path": "u_of(0.7, t, tun='worst', srm=True), eps_plate override",
           "V_RATIO_IrO2_per_Ir": V_RATIO, "rows": rows,
           "junction_ceiling": ceil,
           "falsifier_gate_d_orders": 0.1,
           "best_d_orders_any_row": best,
           "falsifier_fired": bool(best >= 0.1),
           "wall_s": round(time.time() - t0, 1)}
    ART.mkdir(parents=True, exist_ok=True)
    (ART / "oxidation_floor.json").write_text(json.dumps(art, indent=1))

    w = max(len(r["name"]) for r in rows)
    for r in rows:
        line = (f"  {r['name']:<{w}}  f_ox={r.get('f_vol', 0):.3f}  "
                f"u={r['u_fixed_t']:.4e}  {r['orders']:.3f} ord  "
                f"d={r['d_orders']:+.3f}")
        if "u_reopt" in r:
            line += (f"  | t*={r['t_star_nm']:.4f} "
                     f"d_reopt={r['d_orders_reopt']:+.3f}")
        print(line)
    print(f"\n  junction ceiling (tun=None, bulk Ir): u={u_notun:.4e}  "
          f"d={ceil['d_orders']:+.3f} orders")
    print(f"  junction ceiling on x=0.5 oxidized plate: "
          f"d={ceil['d_orders_x050_no_tunneling']:+.3f} orders")
    print(f"\n  FALSIFIER (>= +0.100 orders): best row {best:+.3f} -> "
          f"{'FIRED' if best >= 0.1 else 'NOT FIRED'}")
    print(f"  artifact: {ART/'oxidation_floor.json'}  ({art['wall_s']} s)")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--all", action="store_true")
    a = p.parse_args()
    if a.check:
        sys.exit(0 if check() else 1)
    if a.all:
        run_all()
