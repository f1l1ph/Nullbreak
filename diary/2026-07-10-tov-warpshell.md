---
tags: [diary, ignition, t2, warpshell, tov]
type: diary
status: active
date: 2026-07-10
---

# Diary — 2026-07-10: smooth.m shim → native TOV WarpShell (Task B)

## What was done

1. **`smooth.m` shim** (docker/warpfactory-octave/shims/): faithful MATLAB
   moving-average — column-vector return, shrinking end windows,
   fractional-span rule, floor/odd span handling — vectorized via cumsum
   (WF calls it 10× on 1e5-sample radial profiles per metric build; a naive
   loop would be minutes in interpreted Octave). Unit-checked against
   hand-computed windows; baked into the image.
2. **Native `metricGet_WarpShellComoving` now runs under Octave** — first try
   after the shim: builds in 5.8 s (Ns=17; TOV pressure profile + numeric
   lapse on 1e5 samples), passes verifyTensor, full EC pipeline clean.
3. **New family `warp_shell_tov`** (Mshell, R1, Rthick, smoothFactor; fixed
   Rbuff=0.2, σ=0.5, doWarp=1, vWarp=v). Old no-TOV `warp_shell` kept for
   contrast. 39 fast + 4 smoke tests green.
4. **Search**: CMA-ES 40 evals, seed 1, utility objective, 0 failures.

## The physics headline: TOV flips the mass trend

Fixed geometry (R1=5, R2=8, v=0.1, Ns=17), NEC_min vs shell mass:

| Mshell (kg) | native TOV | no-TOV approx (earlier) |
|---|---|---|
| ~0 / 1e25 | −1.56e41 | −8.04e40 (M=0) |
| 1e26 | −1.51e41 | −2.19e41 (2e26) |
| 4.5e26 | −1.34e41 | −5.79e41 (5e26) |
| 1e27 | −1.11e41 | −8.80e41 |
| 2e27 | −0.83e41 | — |

**Under TOV, adding shell mass monotonically REDUCES the NEC violation**
(−47% across the sweep) — the actual Bobrick–Martire mechanism, and the exact
opposite of our no-TOV approximation (where mass monotonically hurt). At
M=1e27 the TOV shell is ~7.9× less violating than the approximation at the
same mass. Our earlier "warp_shell placed last, mass hurts" leaderboard entry
was an artifact of the missing pressure structure — now corrected by the
native port.

## Search result (utility objective)

Best: utility **0.05205** (viol 125.65, payload 2414 m³) at Mshell=9.25e26,
R1=6.97 (bound), Rthick=4.62, smoothF≈95. Notably the optimizer chose an
**interior mass optimum** (~0.9e27, not the 2e27 bound): mass improves NEC
but adds positive energy (and total-energy magnitude), so the utility trade
balances mid-range — a genuine trade-off surface, the first family whose
winning params aren't mostly bound-pinned.

**Ranking unchanged**: lentz_smoothed 0.02607 < stock Lentz 0.04118 <
warp_shell_tov 0.05205 < gen_alcubierre 0.05338. The TOV shell beats the
no-TOV family's landscape but not stock Lentz per m³ (single seed, 40 evals —
the 150-eval lesson says treat as unconverged).

## Honest reads (F3)

- Everything still violates NEC/WEC, including the TOV shell at all masses
  tested (best NEC_min ~ −1.1e41 at v=0.1). The BM *mechanism* (mass offsets
  exotic requirements) is reproduced; the BM *claim* (fully positive-energy
  subluminal shell) is not reached at these v/grid settings — consistent with
  Helmerich et al. 2024's re-analysis.
- Comoving-frame metric evaluated on our static central slice; no
  time-dependent run yet (family flagged static-only pending a t-loop check).
- Single seed, 40 evals: numbers are sightings, not converged optima.

## Next

1. 150-eval multi-seed on warp_shell_tov (mass optimum stability).
2. v-sweep on the TOV shell: does higher v change where the mass trade sits?
3. Common-grid S3 for warp_shell_tov (auto-included in leaderboard when run).
