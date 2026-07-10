"""Render ignition/LEADERBOARD.md from Phase-3 family search + S3 artifacts.

Reads, for each registered family, ``data/t2_search/family-<name>-seed<S>/``
(``summary.json`` from ignition.search, ``s3_common_grid.json`` from
ignition.s3) plus the cached Lentz baseline, and renders a ranked markdown
leaderboard. Regenerate with:

    python -m ignition.leaderboard [--seed 1] [--out ignition/LEADERBOARD.md]

The generator only formats what the artifacts contain — physics commentary in
the output is limited to mechanical, defensible statements (violation minima,
verdicts, margins). Anything interpretive belongs in the diary, not here.
"""

import argparse
import json
from datetime import date
from pathlib import Path

from ignition.metrics.families import FAMILIES

DATA_ROOT = Path("data/t2_search")


def _load(path: Path):
    return json.loads(path.read_text()) if path.exists() else None


def collect(seed: int = 1, data_root: Path = DATA_ROOT) -> list:
    """Gather (family, summary, s3_report) rows; missing artifacts -> None."""
    rows = []
    for name, family in sorted(FAMILIES.items()):
        run_dir = data_root / f"family-{name}-seed{seed}"
        rows.append({
            "family": family,
            "summary": _load(run_dir / "summary.json"),
            "s3": _load(run_dir / "s3_common_grid.json"),
        })
    return rows


def _fmt_params(params: dict) -> str:
    return ", ".join(f"{k}={v:.3g}" for k, v in params.items())


def render(rows: list, baseline: dict, run_date: str, seed: int) -> str:
    ranked = sorted(
        (r for r in rows if r["summary"] and r["summary"].get("best")),
        key=lambda r: r["summary"]["best"]["score"],
    )
    missing = [r["family"].name for r in rows
               if not (r["summary"] and r["summary"].get("best"))]

    lines = [
        "# T2 Metric-Family Leaderboard",
        "",
        f"Generated {run_date} by `python -m ignition.leaderboard` "
        f"(seed {seed}; do not hand-edit the table).",
        "",
        "Objective (lower = better): `log10(1+|NEC_min|) + log10(1+|WEC_min|)"
        " + log10(1+|neg_energy|)` at fixed transport spec v=0.1c, Ns=25,"
        " box 30 m. S3 verdict: strictly below Lentz at BOTH Ns=25 and Ns=33"
        " on one common grid (`ignition/s3.py`).",
        "",
        "| # | Family | Best params | Score | NEC min (J/m³) | WEC min (J/m³) |"
        " S3: below Lentz? | Margin (min) |",
        "|---|--------|-------------|-------|----------------|----------------|"
        "------------------|--------------|",
    ]
    for i, row in enumerate(ranked, 1):
        best = row["summary"]["best"]
        s3 = row["s3"]
        if s3:
            verdict = "**YES**" if s3["verdict_below_lentz"] else "no"
            margin = f"{min(r['margin'] for r in s3['resolutions']):+.2f}"
        else:
            verdict, margin = "(not run)", "—"
        lines.append(
            f"| {i} | `{row['family'].name}` | {_fmt_params(best['params'])} "
            f"| {best['score']:.2f} | {best['nec_min']:.3e} "
            f"| {best['wec_min']:.3e} | {verdict} | {margin} |"
        )
    lines += [
        f"| — | `lentz` (stock, baseline) | scale=5 | {baseline['score']:.2f} "
        f"| {baseline['nec_min']:.3e} | {baseline['wec_min']:.3e} | — | — |",
        "",
    ]
    if missing:
        lines += [f"Missing artifacts for: {', '.join(missing)}.", ""]

    lines += [
        "## Reading guard-rails (F3)",
        "",
        "- Every entry above **violates NEC/WEC** (all minima are negative)."
        " Nothing here evades the energy conditions.",
        "- Scores and verdicts are statements about *discretized metrics on"
        " this grid at this v* — not continuum claims. Lentz's discretized"
        " violation is template-edge-dominated (see R3 diary).",
        "- Margins are log10 units of the combined objective.",
        "",
        "Per-family physics notes and anchors: `ignition/metrics/families.py`."
        " Run artifacts: `data/t2_search/family-<name>-seed{seed}/`."
        .format(seed=seed),
        "",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Render the T2 family leaderboard")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--out", type=Path, default=Path("ignition/LEADERBOARD.md"))
    parser.add_argument("--data-root", type=Path, default=DATA_ROOT)
    args = parser.parse_args(argv)

    baseline = _load(args.data_root / "lentz_baseline.json")
    if baseline is None:
        parser.error("missing Lentz baseline (run ignition.search first)")
    rows = collect(args.seed, args.data_root)
    args.out.write_text(render(rows, baseline, date.today().isoformat(), args.seed))
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
