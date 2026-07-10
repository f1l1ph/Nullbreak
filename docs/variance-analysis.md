---
tags: [ignition, t2, search, analysis]
type: analysis
status: active
date: 2026-07-10
---

# Variance analysis — lentz_smoothed utility search (40 vs 150 evals)

## Setup

CMA-ES over `lentz_smoothed` (scaleL ∈ [2.5,5], smoothS ∈ [0,2.5],
ar ∈ [0.6,1.8]) with the utility objective (violation / co-moving payload
volume), fixed transport spec v=0.1, Ns=25, box 30 m. Per-seed BEST scores;
CV = sample stdev / mean. Runs: `data/t2_search/family-lentz_smoothed-util*`.

## Result

| Budget | Seeds | Best | Median | Mean | CV | Below stock (0.04118) |
|-------:|-------|------|--------|------|----|------------------------|
| 40 evals | 1–3 | 0.02609 | 0.03278 | 0.03714 | **37.1%** | 2/3 |
| 150 evals | 1–5 | 0.02607 | 0.02607 | 0.02608 | **0.02%** | **5/5** |

At 150 evals **all five seeds converge to the same optimum**:
scaleL ≈ 5 (upper bound), smoothS ≈ 0.39–0.42 (interior), ar ≈ 1.77–1.8
(upper bound); utility 0.026068–0.026081 (spread 5×10⁻⁵ relative ≈ nothing).

## Interpretation

1. **The 37% CV was a budget artifact, not landscape ruggedness.** The
   40-eval runs were unconverged samples of one basin, not different optima.
   With 3.75× the budget, seed-to-seed variance collapses by three orders of
   magnitude (37.1% → 0.02%).
2. **The 40-eval "best" was already at the true optimum** (0.02609 vs
   0.02607) — seed 1 had essentially converged; the *median* was the
   misleading statistic. Rule of thumb going forward: for this family's 3-d
   space, trust a 40-eval best only as a lower-bound sighting; quote
   converged numbers from ≥150 evals or multi-seed agreement.
3. **The optimum is bound-constrained in 2 of 3 params** (scaleL and ar at
   their upper bounds) — the utility objective still rewards the largest
   allowed template; only the smoothing width (~0.41 m) is a genuine interior
   optimum. Widening those bounds would chase larger templates until the box
   or the wall-resolution limit bites; the current bounds encode "fits the
   box-30 grid with resolvable walls".
4. **Ranking is now settled at this budget**: converged lentz_smoothed
   (0.02607) beats stock Lentz (0.04118) by 1.58× per m³ of payload, 5/5
   seeds. gen_alcubierre (0.0534, converged at 40 evals with CV 2.9%) stays
   worse than stock. Same caveats as ever (F3): grid-level, fixed v,
   everything still violates NEC/WEC.

## Costs

150 evals ≈ 20–25 min/seed on 2 cores (~6–10 s/eval, Ns=25); the full
5-seed matrix ≈ 2 h. 0 failed evaluations in 760.
