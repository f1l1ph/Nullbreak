"""Tests for the leaderboard utility-run aggregation (ignition/leaderboard.py)."""

import json
import statistics

import pytest

from ignition.leaderboard import collect_intensity, collect_utility, render


def _write_summary(root, family, tag, seed, score, max_evals, objective="utility"):
    d = root / f"family-{family}-{tag}-seed{seed}"
    d.mkdir(parents=True)
    (d / "summary.json").write_text(json.dumps({
        "meta": {"objective": objective, "max_evals": max_evals},
        "best": {"score": score, "params": {"p": 1.0},
                 "nec_min": -1e40, "wec_min": -1e40},
    }))


def test_collect_utility_groups_by_family_and_budget(tmp_path):
    scores40 = {1: 0.026, 2: 0.053, 3: 0.033}
    for seed, score in scores40.items():
        _write_summary(tmp_path, "lentz_smoothed", "util", seed, score, 40)
    for seed, score in {1: 0.024, 2: 0.026}.items():
        _write_summary(tmp_path, "lentz_smoothed", "util150", seed, score, 150)
    # non-utility run in a util-named dir must be excluded
    _write_summary(tmp_path, "gen_alcubierre", "util", 1, 0.9, 40,
                   objective="violation")

    rows = collect_utility(tmp_path)
    assert [(r["family"], r["max_evals"]) for r in rows] == [
        ("lentz_smoothed", 40), ("lentz_smoothed", 150)]

    r40 = rows[0]
    vals = list(scores40.values())
    assert r40["seeds"] == [1, 2, 3]
    assert r40["best"] == min(vals) and r40["best_seed"] == 1
    assert r40["median"] == statistics.median(vals)
    assert r40["cv"] == pytest.approx(statistics.stdev(vals) / statistics.mean(vals))

    r150 = rows[1]
    assert r150["seeds"] == [1, 2] and r150["best"] == 0.024


def test_collect_utility_single_seed_has_no_cv(tmp_path):
    _write_summary(tmp_path, "x", "util", 7, 0.05, 40)
    rows = collect_utility(tmp_path)
    assert rows[0]["cv"] is None and rows[0]["seeds"] == [7]


def test_collect_and_render_intensity_section(tmp_path):
    _write_summary(tmp_path, "warp_shell_poly", "intens", 1, 71.5, 40,
                   objective="intensity")
    _write_summary(tmp_path, "warp_shell_tov", "intens", 1, 74.7, 40,
                   objective="intensity")
    # a utility run must not leak into the intensity table (and vice versa)
    _write_summary(tmp_path, "lentz_smoothed", "util", 1, 0.026, 40)

    rows = collect_intensity(tmp_path)
    assert [r["family"] for r in rows] == ["warp_shell_poly", "warp_shell_tov"]
    assert rows[0]["best_nec"] == -1e40
    assert all(r["family"] != "lentz_smoothed" for r in rows)

    baseline = {"score": 126.69, "nec_min": -6.346e41, "wec_min": -6.346e41,
                "utility_score": 0.04118, "transport_volume": 3076.0}
    out = render([], baseline, "2026-07-11", 1, intens_rows=rows)
    assert "## Intensity objective — aggregated across seeds" in out
    assert "71.50000" in out and "`warp_shell_poly`" in out
    # stock-Lentz reference row computed from the cached baseline fields
    assert out.count("| `lentz` (stock, baseline) |") >= 1
    # without intens_rows the section is absent
    assert "Intensity objective" not in render([], baseline, "2026-07-11", 1)


def test_render_includes_utility_section(tmp_path):
    _write_summary(tmp_path, "lentz_smoothed", "util150", 1, 0.024, 150)
    _write_summary(tmp_path, "lentz_smoothed", "util150", 2, 0.030, 150)
    util_rows = collect_utility(tmp_path)
    baseline = {"score": 126.69, "nec_min": -6.3e41, "wec_min": -6.3e41,
                "utility_score": 0.04118}
    out = render([], baseline, "2026-07-10", 1, util_rows=util_rows)
    assert "## Utility objective — aggregated across seeds" in out
    assert "0.02400" in out and "0.04118" in out
    # without util_rows the section is absent (violation-only leaderboard)
    assert "aggregated across seeds" not in render([], baseline, "2026-07-10", 1)