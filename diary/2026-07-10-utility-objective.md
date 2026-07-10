---
tags: [diary, ignition, t2, search, objective]
type: diary
status: active
date: 2026-07-10
---

# Diary — 2026-07-10: utility-normalized objective + multi-seed runs

## Part 1 — utility objective (violation per m³ of payload)

`utility_score = violation_score / transported_volume`, where transported
volume counts **co-moving** cells: signed `g01 <= -0.95·v` (the flat interior
riding the bubble). Signed matters: the unsigned criterion counted Lentz's
counter-moving rear lobe (shift +2v) as "payload" — a 44% overcount caught
against the stock-Lentz baseline (5469 → 3076 m³). Zero transport → PENALTY,
which also kills the "smooth the warp away entirely" exploit before it starts.
Old objective stays the default (`--utility` opt-in); baseline comparisons are
like-for-like (utility runs compare against the baseline's utility score).
Baseline: stock Lentz = viol 126.69, payload 3076 m³, **utility 0.0412**.

## Part 2 — multi-seed runs (2 families × seeds 1,2,3 × 40 evals, 0 failures)

| family | seed | utility | viol | payload m³ | vs stock |
|---|---|---|---|---|---|
| lentz_smoothed | 1 | **0.0261** | 126.10 | 4834 | below |
| lentz_smoothed | 2 | 0.0526 | 125.76 | 2393 | above |
| lentz_smoothed | 3 | 0.0328 | 126.46 | 3857 | below |
| gen_alcubierre | 1 | 0.0561 | 123.78 | 2205 | above |
| gen_alcubierre | 2 | 0.0534 | 123.99 | 2322 | above |
| gen_alcubierre | 3 | **0.0534** | 124.27 | 2328 | above |

**Variance:** gen_alcubierre cv = 2.9% (smooth landscape, converged);
lentz_smoothed cv = 37% (rugged — 40 evals is not enough there; seeds found
qualitatively different optima). **Ranking holds**: lentz_smoothed beats
gen_alcubierre at every seed pairwise (seed 2 razor-thin, 0.0526 vs 0.0534);
vs stock Lentz it's 2/3 seeds for lentz_smoothed, 0/3 for gen_alcubierre.

**The optimizer's behavior flipped exactly as the normalization intended:**
- gen_alcubierre: walls got SHARPER (σ 0.75–0.95 vs 0.30 before) and the
  flat-top vanished (w→0) — both maximize interior volume; R pinned at 10.
- lentz_smoothed: heavy smoothing GONE (s ≤ 0.38 vs 2.34 before — heavy
  smoothing erodes the payload plateau below 0.95v). The winning knobs are
  now max scale + aspect stretch (ar→1.8) + light smoothing.

## Common-grid S3 (Ns=25 & 33), best-across-seeds candidates

| candidate | viol verdict | util verdict | util margins |
|---|---|---|---|
| lentz_smoothed (scale 5, s 0.38, ar 1.8) | **False** (loses at Ns=33, −0.23) | **True** | +0.0151 / +0.0135 |
| gen_alcubierre (R 9.5, σ 0.95, w 0.2) | True (+2.41/+2.06) | **False** | −0.0122 / −0.0149 |

The verdicts CROSS: gen_alcubierre still wins on raw violation but loses
per-m³; the stretched lightly-smoothed Lentz is ~at stock-Lentz raw violation
(and slightly above at Ns=33) but transports ~57% more volume, so it wins
per-m³ robustly at both resolutions.

## Honest reads (F3 intact)

- **Everything still violates NEC/WEC at every seed and resolution.** The
  utility metric changes the ranking, not the physics.
- **Headline: per unit of payload, stock Lentz is hard to beat.** The whole
  Alcubierre family loses to it per-m³ (0/3 seeds, S3-confirmed); only a
  Lentz-family variant (aspect-stretched, lightly smoothed) beats it, with a
  stable margin at both resolutions. Consistent with Lentz having designed a
  violation-efficient template in the first place.
- The previous leaderboard's "everything beats Lentz" was an artifact of the
  size-neutral objective. LEADERBOARD.md still shows the violation-objective
  results; utility results live here + in the s3_common_grid.json artifacts
  (regenerating a dual-objective leaderboard is queued).
- lentz_smoothed's 37% seed variance means its best (0.0261) is a lucky draw
  from a rugged landscape, not a converged optimum — needs a larger budget
  before quoting it as "the" number.

## Next steps

1. Dual-objective leaderboard regeneration (violation + utility columns).
2. Bigger budget (150+ evals) on lentz_smoothed's rugged landscape.
3. smooth.m shim → native TOV WarpShell (still the missing BM test).
4. T1 surrogate data generation (still pending from ADR-001).
