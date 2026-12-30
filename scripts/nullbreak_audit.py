"""Numerical spot checks for f1l1ph/Nullbreak (027b70c) and nullbreak-docs (c735d47).

Install numpy and scipy. With both repositories cloned locally, run
    python scripts/nullbreak_audit.py . ../nullbreak-docs
Uses only archived JSON, plus git for optional history counts. No network access,
solver binaries or repo imports. All calculations assume the published SI models.
Flat plates are independently integrated. The corrugated energy, periodic stack
and spacetime solutions are archived solver outputs, not rerun here.
"""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.constants import c, e, hbar
from scipy.special import roots_legendre
from scipy.stats import t as student


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def lines(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]


def nodes(n, hi):
    x, w = roots_legendre(n)
    return (x + 1) * hi / 2, w * hi / 2


def plates(gap_nm, material, legacy=None):
    """T=0 identical half-spaces. Use y=2*kappa*d, a=2*xi*d/c.
    Reference integrates y and a/y. Legacy integrates a then y-a, using
    the runner's finite frequency rule but independent transverse integration.
    The dielectric coefficients match scripts/lifshitz_ref.py at the cited SHA.
    """
    d = gap_nm * 1e-9
    if legacy is None:
        y, wy = nodes(360, 46)
        z, wz = nodes(360, 1)
        y = y[:, None]
        a = y * z
        weights = wy[:, None] * wz * y**2
    else:
        a, wa = nodes(legacy, 12)
        q, wq = nodes(260, 46)
        a = a[:, None]
        y = a + q
        weights = wa[:, None] * wq * y
    xi = a * c / (2 * d)
    if material == "Au":
        eps = 1 + 1.37e16**2 / (xi * (xi + 5.32e13))
    elif material == "Ir":
        eps = 1 + 1.36301e16**2 / (xi * (xi + 3.39944e14))
        for strength, pole in zip(
            (55.6627, 17.067, 2.05994, 0.218806),
            (1.03892e15, 4.14677e15, 2.12911e16, 1.10776e17),
        ):
            eps += strength / (1 + (xi / pole) ** 2)
    else:
        raise ValueError(material)
    r = np.sqrt(1 + (eps - 1) * (a / y) ** 2)
    polarizations = sum(
        np.log1p(-np.exp(-y) * ((b - r) / (b + r)) ** 2) for b in (1, eps)
    )
    return hbar * c * np.sum(weights * polarizations) / (32 * np.pi**2 * d**3)


def casimir(data):
    print("\nT1   Gold trapezoid compared at the same closest separation")
    win = read(data / "t1_cmaes/run-001/winner_g8.json")
    p = win["params"]
    s = 50 * (1 - p["hod"] / 2)
    # Opposite fillets at the top and bottom have cancelling signed areas.
    mean = 50 * (1 - p["hod"] * (p["f"] - 0.5))
    ratio = plates(s, "Au") / plates(50, "Au")
    eta = win["eta_ny16"]
    print(f"Ideal profile min {s:.5f} nm, mid-height 50 nm, mean {mean:.5f} nm")
    print(
        f"Flat ratio {ratio:.4f}, archived corrugation ratio {eta:.4f}, "
        f"approximate fraction of same-minimum flat energy {eta / ratio:.2%}"
    )
    print(f"Mesh change {eta / win['eta_ny8'] - 1:.3%}, allowed {win['g8_tol']:.1%}")
    print("\nT1   Iridium half-spaces, local zero-temperature model")
    ref = plates(0.7, "Ir")
    print(f"0.7 nm reference {ref:.9g} J/m²")
    for n in (10, 16, 24, 32, 48, 96):
        first = nodes(n, 12)[0][0] * hbar * c / (2 * 0.7e-9 * e)
        print(
            f"GL {n:2d} first node {first:7.3f} eV, ratio {plates(0.7, 'Ir', n) / ref:.7f}"
        )
    print("\nT1   Periodic model, mass accounting with bulk iridium density")
    rec = read(data / "artifacts/n8/t1_floor_volumetric.json")["record"]
    for case in ("a_buildable", "c_physics_floor"):
        r = rec[case]
        u = r["E_add"] / (r["period_nm"] * 1e-9)
        matter = 22560 * r["t_nm"] / r["period_nm"]
        print(
            f"{case} interaction {u:.6g} J/m³, equivalent {u / c**2:.5g} kg/m³, "
            f"Ir {matter:.5g} kg/m³, matter/abs(binding) {matter * c**2 / abs(u):.4g}"
        )
    print("\nT1   Sweep 008 predeclared predictions")
    errors = []
    for r in lines(data / "t1_surrogate/sweep-008.jsonl"):
        p = r.get("v31_prereg")
        if p:
            err = abs(p["eta_pred"] / r["eta"] - 1)
            errors.append(err)
            print(f"{r['run_id']} error {err:.2%}, threshold {p['pass_threshold']:.1%}")
    print(f"Median {np.median(errors):.2%}, threshold 7%")


def warp(archive):
    print("\nT2   Box 45, weighted fit to mean margins versus 1/N²")
    box = archive / "box45"
    print(
        "Boundary max |shift|/v",
        read(box / "boundary_audit.json")["max_boundary_shift_over_v"],
        "(clean requires <0.001)",
    )
    rows = lines(box / "offset_rows.jsonl")
    ns = sorted({r["Ns"] for r in rows})
    groups = [
        [r["stock_utility"] - r["champ_utility"] for r in rows if r["Ns"] == n]
        for n in ns
    ]
    y = np.array([np.mean(g) for g in groups])
    se = np.array([np.std(g, ddof=1) / np.sqrt(len(g)) for g in groups])
    x = 1 / np.square(ns)
    print("Resolution means", dict(zip(ns, y.tolist())))
    # Same error-inflation convention as scripts/fit_continuum.py.
    X = np.column_stack((x, np.ones_like(x))) / se[:, None]
    slope, intercept = np.linalg.lstsq(X, y / se, rcond=None)[0]
    dof = len(ns) - 2
    chi = np.sum(((y - slope * x - intercept) / se) ** 2) / dof
    half = student.ppf(0.975, dof) * np.sqrt(max(1, chi) * np.linalg.inv(X.T @ X)[1, 1])
    print(
        f"Intercept {intercept:+.7f}, nominal 95% [{intercept - half:+.7f}, "
        f"{intercept + half:+.7f}], reduced chi² {chi:.2f}"
    )
    for n in ns:
        keep = np.array(ns) != n
        b = np.polyfit(x[keep], y[keep], 1, w=1 / se[keep])[1]
        print(f"Without N={n}, intercept {b:+.7f}")
    print("\nT2   Paired gamma=1.7 vs constant-density shell")
    pairs = read(archive / "eos_ns41_check.json")
    for n in sorted({r["Ns"] for r in pairs}):
        rows = {r["label"]: r for r in pairs if r["Ns"] == n}
        a, b = rows["poly_g1.7"], rows["const"]
        print(
            f"N={n} peak NEC magnitude reduction {1 - a['nec_min'] / b['nec_min']:.2%}, "
            f"remaining minimum {a['nec_min']:.4g} J/m³"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code", type=Path)
    parser.add_argument("docs", type=Path)
    args = parser.parse_args()
    casimir(args.code / "data")
    warp(args.docs / "backup/data/t2_search")
    try:
        log = (
            subprocess.check_output(
                ["git", "-C", str(args.code), "log", "--format=%s"],
                text=True,
                encoding="utf-8",
            )
            .lower()
            .splitlines()
        )
        count = sum("q-120" in s and "redispatch" in s for s in log)
        print(
            f"\nQ-120 redispatch subjects {count} of {len(log)} local commits. "
            "Use a full clone for the history count."
        )
    except (OSError, subprocess.CalledProcessError):
        print("Git history unavailable.")
