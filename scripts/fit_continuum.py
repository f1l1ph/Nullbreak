#!/usr/bin/env python3
"""Continuum-limit (Ns -> inf) extrapolation of an S3 utility margin.

Reads a multi-resolution s3_compare report and fits convergence models to the
utility margin m(Ns):

    power :  m = a * Ns**b + c      (b free, bounded to [-4, -0.25])
    inv1  :  m = a / Ns + c         (first-order in dx)
    inv2  :  m = a / Ns**2 + c      (second-order in dx)

``c`` is the extrapolated Ns->inf margin. The 95% CI on ``c`` is t-based from
the fit covariance (small-sample: dof = n_points - n_params — honest but
optimistic if the model is wrong, so residuals and all three models are
reported; model selection by AICc). The S3-verdict-survives call requires the
best model's CI on ``c`` to exclude zero from above.

Usage:
    python scripts/fit_continuum.py data/t2_search/continuum/s3_champion_multiNs.json
"""

import json
import sys
from pathlib import Path

import numpy as np
from scipy import optimize, stats


def _fit(model, ns, y, p0, bounds, sigma=None):
    popt, pcov = optimize.curve_fit(model, ns, y, p0=p0, bounds=bounds,
                                    sigma=sigma, absolute_sigma=sigma is not None,
                                    maxfev=20000)
    resid = y - model(ns, *popt)
    n, k = len(y), len(popt)
    dof = max(n - k, 1)
    rss = float(np.sum(resid**2))
    # AICc for least squares (+ small-sample correction)
    aicc = (n * np.log(rss / n) + 2 * k
            + (2 * k * (k + 1)) / max(n - k - 1, 1))
    c, c_var = popt[-1], pcov[-1, -1]
    half = stats.t.ppf(0.975, dof) * np.sqrt(max(c_var, 0.0))
    chi2_dof = None
    if sigma is not None:
        # With absolute_sigma, the CI is only valid if the model fits within
        # the stated errors. If chi2/dof > 1 the Ns-to-Ns scatter exceeds the
        # per-point uncertainty (model misfit / residual grid structure) and
        # the honest interval scales by sqrt(chi2/dof) — report THAT.
        chi2_dof = float(np.sum((resid / sigma) ** 2) / dof)
        half *= np.sqrt(max(chi2_dof, 1.0))
    return {
        "chi2_dof": chi2_dof,
        "params": [float(v) for v in popt],
        "c": float(c),
        "c_ci95": [float(c - half), float(c + half)],
        "rss": rss,
        "max_resid": float(np.max(np.abs(resid))),
        "aicc": float(aicc),
        "dof": int(dof),
    }


MODELS = {
    "power": (lambda ns, a, b, c: a * ns**b + c,
              (1.0, -1.0, 0.0), ([-1e3, -4.0, -1.0], [1e3, -0.25, 1.0])),
    "inv1":  (lambda ns, a, c: a / ns + c,
              (1.0, 0.0), ([-1e3, -1.0], [1e3, 1.0])),
    "inv2":  (lambda ns, a, c: a / ns**2 + c,
              (1.0, 0.0), ([-1e3, -1.0], [1e3, 1.0])),
}


def analyze(report_path: Path) -> dict:
    report = json.loads(report_path.read_text())
    rows = report["resolutions"]
    ns = np.array([r["Ns"] for r in rows], dtype=float)
    margin = np.array([r["margin_utility"] for r in rows], dtype=float)
    # spread-weighted fit when per-point uncertainties exist (offset studies):
    # weights are the standard error of the offset MEAN (std / sqrt(n)).
    stds = [r.get("margin_std") for r in rows]
    sigma = None
    if all(v is not None for v in stds):
        noff = np.array([r.get("n_offsets", 1) for r in rows], dtype=float)
        sigma = np.array(stds, dtype=float) / np.sqrt(noff)

    fits = {}
    for name, (model, p0, bounds) in MODELS.items():
        try:
            fits[name] = _fit(model, ns, margin, p0, bounds, sigma=sigma)
        except Exception as exc:  # noqa: BLE001 — report failed fits honestly
            fits[name] = {"error": f"{type(exc).__name__}: {exc}"}

    ok = {k: v for k, v in fits.items() if "error" not in v}
    best_name = min(ok, key=lambda k: ok[k]["aicc"]) if ok else None
    best = ok.get(best_name)
    survives = bool(best and best["c_ci95"][0] > 0.0) if best else None

    out = {
        "source": str(report_path),
        "weighted": sigma is not None,
        "candidate": report["candidate"],
        "reference": report.get("reference_family", "lentz (stock)"),
        "Ns": ns.tolist(),
        "margin_utility": margin.tolist(),
        "fits": fits,
        "best_model": best_name,
        "extrapolated_margin": best["c"] if best else None,
        "ci95": best["c_ci95"] if best else None,
        "verdict_survives_continuum": survives,
        "per_ns_all_positive": bool(np.all(margin > 0)),
    }
    return out


def main() -> int:
    report_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "data/t2_search/continuum/s3_champion_multiNs.json")
    out = analyze(report_path)
    dest = report_path.parent / "continuum_fit.json"
    dest.write_text(json.dumps(out, indent=2) + "\n")

    print(f"data: Ns={out['Ns']} margin={['%.5f' % m for m in out['margin_utility']]}")
    for name, f in out["fits"].items():
        if "error" in f:
            print(f"{name}: FAILED ({f['error']})")
        else:
            print(f"{name}: c={f['c']:+.5f} ci95=[{f['c_ci95'][0]:+.5f},"
                  f"{f['c_ci95'][1]:+.5f}] aicc={f['aicc']:.1f} "
                  f"max_resid={f['max_resid']:.2e}")
    print(f"best model: {out['best_model']}")
    print(f"extrapolated margin (Ns->inf): {out['extrapolated_margin']}")
    print(f"95% CI: {out['ci95']}")
    print(f"S3 verdict survives continuum limit: {out['verdict_survives_continuum']}")
    print(f"wrote {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
