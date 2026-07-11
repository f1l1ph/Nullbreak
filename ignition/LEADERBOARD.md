# T2 Metric-Family Leaderboard

Generated 2026-07-11 by `python -m ignition.leaderboard` (seed 1; do not hand-edit the table).

Objective (lower = better): `log10(1+|NEC_min|) + log10(1+|WEC_min|) + log10(1+|neg_energy|)` at fixed transport spec v=0.1c, Ns=25, box 30 m. S3 verdict: strictly below Lentz at BOTH Ns=25 and Ns=33 on one common grid (`ignition/s3.py`).

| # | Family | Best params | Score | NEC min (J/m³) | WEC min (J/m³) | S3: below Lentz? | Margin (min) |
|---|--------|-------------|-------|----------------|----------------|------------------|--------------|
| 1 | `lentz_smoothed` | scaleL_c=2.66, smoothS_c=2.34, ar_c=0.652 | 121.42 | -7.430e+39 | -7.430e+39 | **YES** | +4.91 |
| 2 | `gen_alcubierre` | R_a=9.95, sig_a=0.301, w_a=2.47, asym_a=0.291 | 121.60 | -6.799e+39 | -6.799e+39 | **YES** | +4.81 |
| 3 | `warp_shell` | R1_b=6.09, Rthick_b=5.22, Mshell_b=1.98e+24, sigS_b=0.649 | 123.48 | -4.521e+40 | -4.521e+40 | **YES** | +2.40 |
| — | `lentz` (stock, baseline) | scale=5 | 126.69 | -6.346e+41 | -6.346e+41 | — | — |

Missing artifacts for: modified_time, natario, warp_shell_aniso, warp_shell_poly, warp_shell_tov.

## Utility objective — aggregated across seeds

Objective: violation score / transported volume (m³ of co-moving interior, signed `g01 ≤ -0.95v`); lower = better. Per-seed BEST scores aggregated; CV = sample stdev / mean.

| Family | Evals/seed | Seeds | Best | Median | CV | Best params (seed) |
|--------|-----------:|-------|------|--------|----|--------------------|
| `lentz_smoothed` | 150 | 5 | 0.02607 | 0.02607 | 0.0% | scaleL_c=5, smoothS_c=0.424, ar_c=1.77 (s1) |
| `lentz_smoothed` | 40 | 3 | 0.02609 | 0.03278 | 37.1% | scaleL_c=5, smoothS_c=0.381, ar_c=1.8 (s1) |
| `warp_shell_tov` | 30 | 5 | 0.04730 | 0.04870 | 4.0% | Mshell_t=1.04e+27, R1_t=6.95, Rthick_t=5.39, smoothF_t=701 (s4) |
| `modified_time` | 40 | 1 | 0.05141 | 0.05141 | — | R_mt=9.97, sig_mt=0.893, A_mt=1.02 (s1) |
| `warp_shell_tov` | 40 | 1 | 0.05205 | 0.05205 | — | Mshell_t=9.25e+26, R1_t=6.97, Rthick_t=4.62, smoothF_t=94.6 (s1) |
| `gen_alcubierre` | 40 | 3 | 0.05338 | 0.05339 | 2.9% | R_a=9.46, sig_a=0.953, w_a=0.216, asym_a=-2.97 (s3) |
| `natario` | 40 | 1 | 0.07265 | 0.07265 | — | R_n=9.98, sig_n=0.91 (s1) |
| `lentz` (stock, baseline) | — | — | 0.04118 | — | — | scale=5 |

## Intensity objective — aggregated across seeds

Objective: `log10(1+|NEC_min|) + log10(1+|WEC_min|) - 2*log10(transported volume)`; lower = better. Rebalances the violation term to ~7:1 over volume jitter so violation-magnitude mechanisms (TOV mass, EOS) are searchable.

| Family | Evals/seed | Seeds | Best | NEC min (J/m³) | Median | CV | Best params (seed) |
|--------|-----------:|-------|------|----------------|--------|----|--------------------|
| `warp_shell_aniso` | 80 | 1 | 73.62447 | -2.664e+40 | 73.62447 | — | Mshell_an=3.56e+27, R1_an=7.91, Rthick_an=7, Gamma_an=1.84, lambda_an=0.109, smoothF_an=326 (s1) |
| `warp_shell_poly` | 40 | 1 | 73.71560 | -2.959e+40 | 73.71560 | — | Mshell_p=3.52e+27, R1_p=8, Rthick_p=6.57, Gamma_p=1.84 (s1) |
| `warp_shell_tov` | 40 | 1 | 74.72558 | -6.106e+40 | 74.72558 | — | Mshell_t=1.96e+27, R1_t=6.91, Rthick_t=5.93, smoothF_t=52.2 (s1) |
| `lentz` (stock, baseline) | — | — | 76.62902 | -6.346e+41 | — | — | scale=5 |

## Reading guard-rails (F3)

- Every entry above **violates NEC/WEC** (all minima are negative). Nothing here evades the energy conditions.
- Scores and verdicts are statements about *discretized metrics on this grid at this v* — not continuum claims. Lentz's discretized violation is template-edge-dominated (see R3 diary).
- Margins are log10 units of the combined objective.

Per-family physics notes and anchors: `ignition/metrics/families.py`. Run artifacts: `data/t2_search/family-<name>-seed1/`.
