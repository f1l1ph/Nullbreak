---
tags: [diary, ignition, t2, warpshell, tov, time-dependent]
type: diary
status: active
date: 2026-07-10
---

# Diary — 2026-07-10: TOV multi-seed + S3 vs champion + time-dependent candidate

## 1 · warp_shell_tov multi-seed (seeds 1–5 × 30 evals, utility, 0 failures)

| seed | utility | payload m³ | NEC min | Mshell (kg) |
|---|---|---|---|---|
| 1 | 0.05214 | 2414 | −8.6e40 | 2.0e27 |
| 2 | 0.04880 | 2555 | −9.3e40 | 1.8e26 |
| 3 | 0.04736 | 2648 | −7.5e40 | 1.25e27 |
| 4 | **0.04730** | 2648 | −8.0e40 | 1.04e27 |
| 5 | 0.04870 | 2555 | −9.6e40 | 1.4e25 |

Best 0.04730, median 0.04870, **CV 4.0%** — well-behaved. R1 pinned at its
bound every seed (~6.95 m; bigger shell = more payload). **The mass direction
is nearly FLAT in utility**: winning Mshell scatters over two decades
(1.4e25 → 2.0e27) at nearly identical scores. Why: the TOV mass benefit
(−47% NEC, linear) is only ~0.28 log₁₀ units inside a ~125-point
log-compressed score, so volume dominates. Honest implication: the utility
objective as defined cannot "see" the BM mechanism — a violation-weighted
follow-up objective (or asserting on raw NEC at fixed volume) is needed to
exploit it.

## 2 · Common-grid S3: TOV best (seed 4) vs the lentz_smoothed CHAMPION

(New harness capability: `s3_compare(..., ref_family=, ref_params=)` — any
family as the reference, not just stock Lentz.)

| Ns | viol: TOV / champ | margin | util: TOV / champ | margin |
|---|---|---|---|---|
| 25 | 125.28 / 126.62 | +1.35 | 0.04730 / 0.02619 | −0.02111 |
| 33 | 125.24 / 126.39 | +1.14 | 0.04951 / 0.03460 | −0.01491 |

**Another verdict crossing** (third one found): the TOV shell carries LESS
raw violation than the champion at both resolutions, but per m³ of payload
the champion wins decisively at both. Utility ranking unchanged:
lentz_smoothed 0.02607 < stock 0.04118 < warp_shell_tov 0.04730 <
gen_alcubierre 0.05338. Report:
`data/t2_search/family-warp_shell_tov-util30-seed4/s3_vs_champion.json`.

## 3 · Time-dependent run of the S3-candidate (the pivot-gate question)

lentz_smoothed champion (scale 5, s 0.424, ar 1.77) and stock Lentz, Ns=25,
static (Nt=1) vs live (Nt=5, central slice):

| | NEC static | NEC live | Δ | utility static | utility live |
|---|---|---|---|---|---|
| champion | −5.990e41 | −5.959e41 | +0.52% | 0.02619 | 0.02619 |
| stock Lentz | −6.346e41 | −6.311e41 | +0.56% | 0.04118 | 0.04118 |

- **T00 static↔live identical to 8.75e-16** — constraint invariance holds on
  the candidate itself (time-convention check passes end-to-end).
- NEC deltas (~0.5%) are inside the Lentz-family FD-artifact band (per the
  time-dependent validation study) — no physical change.
- **Utility margin champion-vs-stock: +0.01499 static, +0.01499 live —
  UNCHANGED.** The status report's pivot gate said reconsider "if the
  time-dependent solve erases the utility margin": **it does not.**
  Data: `data/t2_search/td_s3_candidate.json`.

## Honest reads (F3)

- Everything still violates NEC/WEC — all four families, all seeds, static
  and live. Third verdict crossing confirms the standing rule: which family
  "wins" is a property of the measure, so every claim must name its metric.
- The S3-candidate's margin now survives: two resolutions (S3), five seeds
  (converged optimum), and live time derivatives. Remaining before any
  S3-achieved claim: continuum-limit extrapolation + Filip's ruling on the
  measure.
- warp_shell_tov numbers are 30-eval sightings (CV 4%, but mass-flat).

## Next

1. Violation-weighted or multi-objective variant to surface the TOV mass
   mechanism the utility score can't see.
2. Continuum-limit (Ns → ∞) extrapolation of champion-vs-stock margins.
3. T1 surrogate data (still pending, Task D in Mike's queue).
