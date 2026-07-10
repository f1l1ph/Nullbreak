---
tags: [diary, ignition, t2, bobrick-martire, families]
type: diary
status: active
date: 2026-07-10
---

# Diary — 2026-07-10: BM-2021 modified-time family (Task F) — isolated lapse falsified

## Citation correction

Task F cited "Bobrick & Martire 2021, Phys Rev D". Wrong journal: it is
**Class. Quantum Grav. 38, 105009 (2021)**, arXiv:2102.06824. Corrected in
the family docs.

## What was implemented

`modified_time` — BM's modified-interior-time-rate idea isolated as a clean
hypothesis test: standard Alcubierre shift plus a free interior lapse
α = (1−f) + f/A (A>1 = slowed interior clocks, the BM direction). 3 params
(R, σ, A). **Anchor: A=1 is BIT-IDENTICAL to stock metricGet_Alcubierre**
(max tensor diff 0.0 — reuses WF's own shapeFunction_Alcubierre). Fills all
time slices (time_dependent=True, verified via the real driver at Nt=5).

Not wired natively: WF's own `metricGet_ModifiedTime.m` is buggy against the
4-vector convention (gridScaling(1/2/3) used for x/y/z, an undefined
`gridScale` in its time loop, a tensor{2,1} index typo) — physics reproduced
via threePlusOneBuilder instead; bugs documented for a possible upstream
report.

## The result: the isolated lapse knob makes things WORSE

Container-measured (physicist agent, Ns=17, confirmed Ns=21): NEC_min is
**convex in A with its global minimum exactly at A=1** (unmodified):

| A | 0.25 | 0.5 | 0.75 | **1.0** | 1.5 | 2.0 | 4.0 |
|---|---|---|---|---|---|---|---|
| NEC_min | −3.2e41 | −1.9e41 | −1.0e41 | **−2.8e40** | −7.5e40 | −1.1e41 | −1.5e41 |

Both slowing AND speeding interior clocks increase the violation; transport
volume is A-invariant (the lapse doesn't touch g01), so utility strictly
prefers A=1.

**Search confirmed the prediction** (40 evals, seed 1, utility, 0 failures):
best at **A = 1.023 ≈ 1** — CMA-ES switched the BM knob off and collapsed to
stock-Alcubierre behavior (R→9.97 bound, σ=0.89; utility 0.05141, slightly
ahead of gen_alcubierre's 0.05338 — a leaner 3-param space, same physics).

## S3 vs stock Lentz (Ns=25 & 33)

Familiar verdict crossing, fourth instance: below stock on raw violation
(+2.47/+2.11), above it per m³ (−0.010/−0.013). Utility ranking:
lentz_smoothed 0.02607 < stock 0.04118 < warp_shell_tov 0.04730 <
**modified_time 0.05141** < gen_alcubierre 0.05338.

## What this settles (F3-honest)

- **BM's energy-reduction claim does NOT come from the time-rate trick in
  isolation.** Combined with the earlier pair of results — no-TOV shell:
  mass hurts; TOV shell: mass helps (−47%) — the mechanism decomposition is
  now clean: *the BM benefit lives in the self-consistent TOV mass/pressure
  structure, not in interior time dilation per se.* Three families, one
  falsification chain.
- Everything still violates NEC/WEC everywhere (F3). One seed, 40 evals —
  but the collapse-to-anchor outcome is exactly the convexity measurement's
  prediction, so low-budget suffices here.

## Next

- Task D (T1 SCUFF sweep) remains preempted and queued.
- Possible upstream contribution: bug report/patch for WF's
  metricGet_ModifiedTime.
