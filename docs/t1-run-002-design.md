---
tags: [t1, cmaes, design]
type: design
date: 2026-07-24
---

# T1 L1a CMA-ES run-002 — design (not launched)

Per Filip's 2026-07-23 7-point brief, point (1): "run-002 after run-001
finishes, `f:[0.28,0.8]` only" — matches `cma_analysis.md`'s §3
recommendation (tighten `f` alone; leave `hod`/`alpha_deg`/`r_nm`
unchanged). CPU-only session; **not launched**, container still owned
by run-001 as of this writing (`charming_wu`, ~4h+ into current eval).

## Current run-001 status (recomputed directly from `evals.jsonl`, not
the committed `cma_analysis.md` snapshot — that doc is stale: it was
written at an 83-eval snapshot and its top-10 table tops out at
η=41.557. The live file now has 89 rows / 65 ok / 22 error, and the
true current champion is **η=60.030** (n=31), not in the committed
doc's table.)

Top 5, deduped by `config_hash`:

| rank | n | eta | hod | f | alpha_deg | r_nm | g_pfa_ratio |
|---|---|---|---|---|---|---|---|
| 1 | 31 | 60.030 | 1.7796 | 0.3673 | 88.810 | 5.3706 | 0.307 |
| 2 | 34 | 46.283 | 1.7827 | 0.4026 | 84.989 | 5.3255 | 0.307 |
| 3 | 9 | 41.557 | 1.7683 | 0.3573 | 86.774 | 6.2506 | 0.354 |
| 4 | 29 | 39.180 | 1.7594 | 0.4430 | 83.120 | 5.4204 | 0.361 |
| 5 | 0 | 36.715 | 1.7686 | 0.3899 | 84.053 | 5.0747 | 0.347 |

All top-5 already sit inside `f:[0.28,0.8]` — the tightened bound does
not risk excluding the known optimum region (min top-12 `f` = 0.293).

## Prerequisite code change (not applied — design only)

`PARAM_BOUNDS` in `scripts/t1_cmaes.py` is a hardcoded module constant,
not a CLI flag:

```python
PARAM_BOUNDS = {
    "hod": (0.2, 1.8),
    "f": (0.2, 0.8),        # -> (0.28, 0.8) for run-002
    "alpha_deg": (60.0, 89.5),
    "r_nm": (5.0, 15.0),
}
```

Launching run-002 requires editing line 74 to `"f": (0.28, 0.8)`
before running. This is the only source change needed; no CLI-level
bounds override exists today.

**Known outstanding risk (from `cma_analysis.md` §0, not fixed):** the
resume path checkpoints only `evals.jsonl`, not the CMA-ES `es` object.
run-001 hit this — a resume after an interruption replayed the first
~29 points of the trajectory (deterministic given `seed`), and one
outcome flip (timeout → success at n=6) forked the replayed segment
from the original, producing 7 duplicate cache-hit rows. If run-002 is
interrupted and resumed before this is fixed, expect the same
corruption pattern. Recommend either fixing the `es`-state checkpoint
first, or — if not fixed — treating any post-interruption dedup the
same way `cma_analysis.md` §0 did (dedupe by `config_hash`, flag which
segment supplied which point).

## Proposed run-002 parameters

| param | value | rationale |
|---|---|---|
| `f` bound | `[0.28, 0.8]` | per brief + `cma_analysis.md` §3; removes 11/14 (79%) of run-001's geometry-error region without touching any top-12 point |
| `hod`, `alpha_deg`, `r_nm` bounds | unchanged | `cma_analysis.md` §3 found no defensible tightening here without risking the top-2/top-5 points |
| `seed` | **2** (new) | run-002 is a fresh search, not a resume; reusing `seed=1` would re-walk a near-identical early trajectory through the same `x0=[0.5]*4` starting point now that only one bound changed — a new seed gives a genuinely independent second sample of the landscape. Open to override if Filip wants seed=1 for direct comparability instead. |
| `popsize` | 8 (unchanged) | matches run-001, no evidence this needs to change |
| `sigma0` | 0.3 (unchanged) | normalized-space step size is bound-agnostic; no stated reason to shrink it for a ~13%-narrower `f` range |
| `max_evals` | 60 (unchanged) | matches run-001 for apples-to-apples comparison |
| mesh tier | `epr=2` search / `epr=4` verify (unchanged, T1-12a) | no reason cited to change |

Launch command (once container is free and the bounds edit is
applied):
```
python scripts/t1_cmaes.py --go --seed 2 --out data/t1_cmaes/run-002 --max-evals 60
```

## Time estimate (calibrated from run-001's actual wall-times)

Run-001 consumed **131.0 h (5.46 days)** total wall time across 87
real attempts (mean 1.51 h/attempt, but that average is inflated by
14 instant (0 s) geometry-error rejects — 16.1% of all attempts).
Excluding instant fails, the mean cost of an actual solver invocation
(success or timeout) is **1.99 h**: successes average 1.74 h (n=58),
timeouts average 3.75 h (n=8, two of which hit the internal 2×-retry
ceiling at ~6 h instead of the 3 h hard limit).

**Counterintuitive but real finding: tightening `f` will NOT make
run-002 faster, and may make it slightly slower in wall-clock terms.**
Geometry errors cost ~0 s each — they're free rejects that don't
consume container time. Removing 11-ish of them per 60 draws doesn't
save time; it means CMA-ES spends more of its fixed 60-eval budget on
*real* (expensive) invocations instead of instant free ones. Of
run-001's 8 timeouts, **0 had `f<0.28`** — the timeout mechanism
(mid-range `f`/`alpha_deg`, near-resonant BZI quadrature per the
Theorist's hand-off, cma_analysis.md §4) is untouched by this bound
change, so the timeout rate should hold roughly steady (~9-10% of
attempts).

Estimate: ~57-60 of 60 draws become real invocations (vs. 73 of 87 in
run-001) at the 1.99 h/invocation combined rate ⇒ **~4.7-5.0 days**
wall time for a full 60-eval run-002, essentially unchanged from (very
slightly worse than) run-001's pace. This is a genuine trade — better
search-budget efficiency (fewer wasted draws), not a wall-clock win.

## Pre-registered predictions (frozen before launch)

1. Geometry-error rate drops from 16.1% (14/87) to roughly **2-5%** of
   attempts — a residual sliver should remain (the 2 run-001 failures
   at `f≥0.28`, n=10/n=42, were driven by high-`hod`/low-`alpha`
   combinations independent of the `f` floor).
2. Timeout rate holds at **~9-10%** (unaffected by the `f` bound; driven
   by a different mid-range `f`/`alpha` mechanism per the Theorist's
   hand-off note).
3. Best η lands in a comparable range to run-001 — **expect 35-70**,
   since the new seed samples the same feasible region (top-12's `hod`
   1.48-1.78, `alpha_deg` 83-89° span is untouched by the bound change)
   through a different path. A best η well below 30 after the full
   budget would be a red flag, not an expected outcome.
4. Wall time: **4.7-5.0 days** for the full 60-eval run (see above) —
   NOT faster than run-001 despite fewer wasted draws.

## Fail criteria (abort early, before burning full container time)

- **Geometry-error rate not reduced** after ~15-20 evals (i.e., still
  seeing instant fails at a rate close to run-001's 16%) — signals the
  `PARAM_BOUNDS` edit didn't take effect or `to_physical()` has a bug;
  stop and debug rather than let it run to completion.
- **Mean real-invocation wall time balloons past ~2.5 h** with no
  corresponding rise in timeout count — signals a mesh/panel-budget
  regression unrelated to the bound change; stop and check
  `panels_total_est` distribution.
- **Best η below ~20 after 30 evals** (half budget) — run-001 found its
  eventual #3-ranked point (η=41.56) by eval 9, ~15% of budget; a
  run-002 that hasn't cleared η=20 by the halfway point is
  underperforming enough to reconsider before spending the remaining
  half.
- **Any interruption/resume event** — per the outstanding checkpoint
  bug above, do not trust raw eval counts after a resume; re-derive
  stats by deduping on `config_hash` exactly as `cma_analysis.md` §0
  did, before reporting any new champion as real.

## Constraints honored

- Container-gated: **not launched**, this session was design-only.
- No changes made to `TASK_QUEUE.md` queue status.
- `scripts/t1_cmaes.py`'s `PARAM_BOUNDS` edit described above but not
  applied — next CPU-or-container session should apply it immediately
  before launch so the design and the running code don't drift.
