# CMA-ES run-001 analysis — trapezoid-L1a

Source: `data/t1_cmaes/run-001/evals.jsonl`. Objective: maximize eta
(= -score) at fixed Au, 50 nm gap, lod 1.0. Search vars: `hod`, `f`,
`alpha_deg`, `r_nm`, bounds per meta line:
`hod:[0.2,1.8] f:[0.2,0.8] alpha_deg:[60,89.5] r_nm:[5,15]`.

**Snapshot note:** `scripts/t1_cmaes.py` (PID 1376457) is still
running as of this writing (`--go --seed 1 --max-evals 60`, started
2026-07-21, ~2d6h elapsed). The eval log grew from 82 to 85 lines
while this analysis was being written. All numbers below are a
snapshot at **83 real evals** (log length 85 lines); rerun the queries
in this doc once the run completes for final numbers — the qualitative
findings (failure signature, timeout non-correlation with panel count)
are stable, but exact counts/ranks will shift as more evals land.

## 0. Data-quality note (read first)

The file is not a clean single-run log: line 1 is the run meta, line
54 is a **second, identical meta block** — the run was interrupted and
resumed from a checkpoint with the same seed (`seed=1`). Because
CMA-ES seeding is deterministic, the resumed segment (n=0..28) replays
the *exact* first 29 points of the original trajectory. 7 of those are
literal cache hits (`"cached": true`, `t_wall_s: 0.0`, keyed by
`config_hash`) for n=0-5,7. At **n=6 the outcome flipped** (timeout in
segment 1 → success in segment 2), and because that eval's score (a
hard `1000.0` timeout penalty vs. a real eta) feeds directly into
CMA-ES's covariance update, **the two segments' sampled points diverge
from n=8 onward** even though they share a seed.

Net effect: of the real solver invocations, only **75 unique
geometries** (`config_hash`) have been tested — several are true
repeats (cache hits + one re-attempted timeout). All stats below use
**all real invocations** for rate/breakdown analysis (matches "how
often did an eval fail"), and **deduplicate by config_hash** for the
top-N table (so the same geometry isn't double-counted). This
duplication is itself a finding: **a single transient docker timeout
corrupted a chunk of the run's search trajectory** by injecting a
1000.0 penalty into CMA-ES's step. Recommend checkpointing the CMA-ES
`es` object (not just the eval log) so resumes don't re-walk and fork
the trajectory, and using a large-but-finite penalty scaled to the
local score range instead of a fixed 1000.0 outlier.

## 1. Eta range, success rate, failure breakdown

| metric | value |
|---|---|
| total real evals (snapshot) | 83 |
| successes (`status: ok`) | 61 (73.5%) |
| failures | 22 (26.5%) |
| eta — best | **41.557** (n=9) |
| eta — worst (successful evals only) | 1.039 (n=16, `hod=0.238` — near-flat plates) |
| eta — median | 3.125 |
| eta — mean | 8.18 |

Failure breakdown (22 total, unchanged since the last 2 new evals both
succeeded):

| type | count | % of failures | % of all evals |
|---|---|---|---|
| geometry error ("corner radius does not fit") | 14 | 63.6% | 16.9% |
| docker timeout | 8 | 36.4% | 9.6% |
| other | 0 | — | — |

## 2. Geometry-error signature (14 failures)

Every one of the 14 "corner radius does not fit" errors has `r_nm`
exactly equal to **5.0000** — the hard lower search bound. The error
message's "corner radius 0.1 (gap units)" is exactly
`5.0 nm / 50 nm gap = 0.1`, confirming this.

| param | ok (n=61) | geometry-fail (n=14) |
|---|---|---|
| `r_nm` | 5.00 – 7.87 (mean 5.92) | **5.0000 – 5.0000 (all 14)** |
| `f` | 0.242 – 0.706 (mean 0.44) | 0.201 – 0.646 (mean 0.28); 11/14 (79%) below 0.28 |
| `alpha_deg` | 69.5 – 89.5 (mean 84.5) | 80.8 – 89.1 (mean 86.0) — no failure below 80.8° |
| `hod` | 0.24 – 1.77 (mean 1.11) | 1.17 – 1.80 (mean 1.49) |

**Mechanism (verified against source, not just correlation):** this is
**not** a CMA-ES boundary-clip artifact. Reading
`scripts/t1_cmaes.py::to_physical()` and
`foundry/profile_mesh.py::trapezoid()`/`_fillet_chain()`:

- `to_physical()` conditionally squashes `r_nm`'s *upper* bound per
  sample: `r_hi = min(r_cap, t_max/tan(alpha/2)*GAP_NM)`, then
  `r_hi = max(r_lo, r_hi)` — when the geometry is tight enough that the
  computed safe radius falls below the 5 nm floor, the code
  **collapses the entire r-axis to exactly `r_lo = 5.0`** regardless of
  `x[3]` ("collapses the axis when only the floor fits", per the
  source comment). That's why all 14 failures land at exactly the
  floor: it's the parameterization's own fallback, not an optimizer
  artifact.
- `MIN_FEATURE_NM = 5.0` (`foundry/profile_mesh.py:61`) is a **hard
  fab floor** — `trapezoid()` raises immediately if `r_nm` is asked to
  go below it. 5.0 is already the smallest radius the design allows.
- `_fillet_chain()`'s actual feasibility check is
  `tangent_offset = r * tan(turn/2)` compared against the segment
  length — **monotonically increasing in `r`**. So even at the floor,
  some `(hod, f, alpha)` combinations leave no valid `r_nm` at all
  (the `to_physical()` docstring calls this "a thin sliver where
  r_max < the 5 nm floor").

Implication: **raising `r_nm`'s lower bound cannot fix this and would
be counterproductive** — larger `r` only makes the tangent-offset
requirement stricter at the same `(hod,f,alpha)`, and 5.0 nm is
already the project's hard minimum feature size (`MIN_FEATURE_NM`),
not a tunable search knob. (An earlier draft of this doc recommended
raising the `r_nm` floor to 5.05-5.5 nm based on the correlation alone
— that was wrong and has been removed; see §3.)

The two real levers are `f` (sets `flat_min = min(f,1-f)·L`, the
top/bottom flat width the fillets must fit inside) and, to a lesser
extent, `hod` (drives wall run `w = hod/tan(alpha)`, which eats into
that same flat width). `hod`'s good region sits right at its current
ceiling (§5: top hits at hod=1.71-1.77 of 1.8), so it can't be
tightened without risking the optimum. The failure set isn't cleanly
separable on `f` alone either: 12/14 failures have `min(f,1-f) < 0.30`,
but the remaining 2 (n=10, n=42) fail at `min(f,1-f) ≈ 0.35`, driven
instead by high `hod` / low `alpha_deg` widening `w`.

## 3. Recommended tighter bounds

Target: reduce geometry errors while keeping the known high-eta region
(`alpha≈87°, f≈0.36, hod≈1.77, r≈6.3`, i.e. n=9, eta=41.56) and the
newly-found #2 result (n=29: `alpha=83.1, f=0.443, hod=1.759, r=5.42`,
eta=39.18) comfortably inside.

| param | current | proposed | rationale |
|---|---|---|---|
| `hod` | [0.2, 1.8] | **unchanged** | top-2 points sit at hod=1.759-1.768, 97-98% up the range — tightening risks cutting the optimum |
| `f` | [0.2, 0.8] | **[0.28, 0.8]** | removes 11/14 (79%) of geometry failures; only touches the low-f tail, doesn't touch n=29's f=0.44 or any top-10 point (min top-10 `f`=0.293, n=12) |
| `alpha_deg` | [60, 89.5] | **unchanged** | n=29 (#2, eta=39.18) sits at alpha=83.1 — any floor raise past ~82° starts cutting into it; not worth it for the 2 remaining stragglers |
| `r_nm` | [5.0, 15.0] | **unchanged** | see §2 — 5.0 nm is the project's hard fab floor (`MIN_FEATURE_NM`); raising it cannot reduce this failure mode and would violate the floor's physical meaning |

This is a **partial, not complete** fix: `f≥0.28` alone only removes
11/14 (79%) of the observed geometry errors on this dataset, short of
a 90% target — the remaining 2 (n=10, n=42) are driven by a
high-`hod`/low-`alpha` combination that can't be excluded without
risking known-good territory (§2). I did not find an axis-aligned box
that clears ≥90% without also excluding a top-10 result, because the
true feasibility boundary is a joint nonlinear function of
`(hod, f, alpha_deg)`, not separable into independent per-parameter
cuts.

**Better long-term fix:** add a cheap analytic feasibility pre-check —
evaluate `trapezoid()`'s exact tangent-offset condition (or a
conservative version of it) directly on the CMA-ES-sampled
`(hod, f, alpha_deg)` at the fixed `r_nm=5.0` floor, and reject/resample
before submitting to the mesher/solver, rather than relying on a
static box. Since `to_physical()`'s existing r-collapse logic already
uses an *approximate* margin (`ALPHA_FIT_MARGIN=0.7`, a 0.95 factor on
`t_max`) to steer away from this region, tightening those margins (or
replacing the approximation with the exact `_fillet_chain()` check) is
likely the highest-leverage fix — it targets the actual mechanism
instead of the bound proxy.

## 4. Timeout clustering (8 failures)

**Not** explained by panel count / mesh size: timeout
`panels_total_est` range is 324-384 (mean 347.5), actually *below* the
successful-eval mean of ~360. Large panels is ruled out.

They do cluster in parameter space, on two axes together:

| param | ok (n=61) | timeout (n=8) |
|---|---|---|
| `f` | 0.242 – 0.706 (mean 0.44) | **0.377 – 0.575 (mean 0.50)** — upper half of range |
| `alpha_deg` | 69.5 – 89.5 (mean 84.5) | **82.9 – 86.6 (mean 84.9)** — narrow mid-high band, avoids both extremes |
| `hod` | 0.24 – 1.77 | 1.23 – 1.79 (mean 1.48) — upper half, but not distinctive vs. ok |
| `r_nm` | 5.00 – 7.87 | 5.02 – 9.33 — spread across the whole range, not clustered |

Wall-clock is also informative: 6 of 8 timed out at exactly
**10800.4s** (the 3h hard limit); 2 (n=16, and n=24's second attempt)
ran to **21601s — exactly 2× the limit**, indicating the harness
retried once internally before giving up. Working hypothesis:
mid-range `f`/`alpha` combinations produce near-degenerate or
slow-converging BZI quadrature (plates closer to a near-touching or
resonant configuration) rather than simply "bigger mesh" — worth
confirming by logging BZI iteration counts / `--BZIOrder` convergence
history on a retry, rather than assuming compute-bound scaling.

## 5. Top 10 eta values

Deduplicated by `config_hash` (see §0) — each row is a genuinely
distinct geometry. 54 unique successful geometries as of this
snapshot.

| rank | n | eta | hod | f | alpha_deg | r_nm | t_wall_s | panels |
|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 41.557 | 1.7683 | 0.3573 | 86.774 | 6.2506 | 14765.6 | 384 |
| 2 | 29 | 39.180 | 1.7594 | 0.4430 | 83.120 | 5.4204 | 13713.8 | 324 |
| 3 | 0 | 36.715 | 1.7686 | 0.3899 | 84.053 | 5.0747 | 6337.5 | 312 |
| 4 | 23 | 32.048 | 1.7112 | 0.3490 | 88.805 | 6.7189 | 11228.0 | 396 |
| 5 | 12 | 28.108 | 1.7338 | 0.2932 | 87.822 | 5.0918 | 7594.0 | 396 |
| 6 | 22 | 26.058 | 1.6441 | 0.5280 | 84.332 | 7.5770 | 9019.4 | 300 |
| 7 | 38 | 22.186 | 1.6189 | 0.4539 | 86.633 | 6.1092 | 7119.0 | 384 |
| 8 | 19 | 18.103 | 1.5366 | 0.5747 | 85.347 | 7.0014 | 7570.9 | 312 |
| 9 | 40 | 16.980 | 1.5708 | 0.4095 | 86.311 | 5.0035 | 10914.4 | 396 |
| 10 | 27 | 16.407 | 1.4857 | 0.6178 | 87.488 | 7.7899 | 12577.6 | 372 |

All top-10 sit at `alpha_deg > 83°` and `hod > 1.48` (near the ceiling
of both ranges) — consistent with recommending those bounds stay
untouched (§3). `f` and `r_nm` vary more across the top 10 (`f`:
0.29-0.62, `r_nm`: 5.00-7.79), consistent with `f`'s lower tail being
the only defensible tightening.

## Recommendation summary

1. Fix the resume path so it checkpoints CMA-ES state, not just the
   eval log (§0) — this run's search was corrupted by a re-walked
   trajectory after n=6.
2. Tighten `f:[0.28,0.8]` only; leave `hod`, `alpha_deg`, `r_nm`
   unchanged (§3) — this is a partial mitigation (~79% of geometry
   errors), not a full fix.
3. Longer-term, replace the approximate `to_physical()` r-collapse
   margins with an exact (or tighter) feasibility pre-check based on
   `_fillet_chain()`'s real tangent-offset condition (§3) — this is
   the actual highest-leverage fix, not a bounds change.
4. Investigate timeout root cause via BZI convergence logging rather
   than assuming panel-count scaling (§4) — current 3h limit with a
   6h retry costs ~4 GPU/CPU-hours per timeout pair.
5. run-001 (PID 1376457) is still running — let it finish before
   launching run-002; `t1_cmaes.py` gates on `container_busy` anyway.
