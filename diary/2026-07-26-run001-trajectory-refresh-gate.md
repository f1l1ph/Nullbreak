---
tags: [diary, t1, cmaes]
type: diary
date: 2026-07-26
---

# 2026-07-26 — run-001 trajectory refresh + T1-14b stability gate [T1-22]

Relayed brief (T1-22): refresh T1-21's trajectory analysis with 8 new
evals (n=46→54) and design a concrete, scriptable T1-14b readiness
gate. Checked the brief's headline numbers against `evals.jsonl`
first (habit from repeated stale-brief incidents) — it quoted 107
lines/79 completed; the file had already grown to 109 lines by the
time this ran (CMA-ES is a live background process), but the
79-completed figure and all the specific numbers (η=72.63 champion,
η=55.95 at n=54, η=48.66 at n=50) checked out exactly. One imprecise
claim: "f=0.51 at n=54 is highest explored so far" isn't literally
true (n=5, an early low-hod exploration point, has f=0.706) — wrote it
up more precisely in the doc as "highest-f point in the hot hod>1.6
region that also lands a competitive η," which is the actually
interesting claim.

**Part A — trajectory refresh.** 79 ok / 28 error rows dedupe to 72
unique configs (up from 67). Champion is unchanged (n=46, η=72.628)
but is now **7 unique evals stale**, up from 3 at T1-21 — the first
time in this run's history the "evals since champion" count has grown
past the immediately preceding real gap (4) without landing a new
jump. Not yet a confirmed plateau (historical gaps go up to 37), but a
real change in signal from T1-21's "clearly still climbing." Updated
the c-law fit to 19 deep points: η=1.816·η_pfa^0.661 (R²=0.959, drifted
from T1-21's 1.888/0.650 and T1-17's original 2.103/0.624 — exponent
keeps creeping up as more high-η_pfa points arrive, R² easing down
slightly). Flagged n=54 (f=0.513, η=55.95) as the best-performing point
yet in the higher-f end of the hot hod region — worth watching for
run-002 or a future f-focused sweep.

**Part B — T1-14b stability gate.** Designed N=15 unique completed
evals without a new champion, justified from three angles: (1) run's
own historical champion-jump gaps (37,17,6,4) — 15 sits above the
recent real gaps but below the one outlier that still produced a
genuine improvement, so it shouldn't false-trigger during normal
convergence; (2) eval cost (~6,666s/eval avg → ~15 evals costs
~1.1-1.2 days if genuinely stalled, cheap insurance against burning the
verify-winner ladder twice); (3) `verify_winner()`'s actual Docker cost
(ny16 re-eval + possible ny16 flat baseline, a few-hour one-time spend
worth protecting). Wrote `scripts/check-champion-stable.py`: dedups by
config_hash (§0's resume-relabeling issue), counts unique evals since
the max-η row, exit 0/1/2 for stable/improving/no-data. Tested against
live data: currently 7/15, exits 1 (still improving) — matches Part A's
read. Updated `.claude/TASK_QUEUE.md`'s T1-14b entry to reference the
gate script and current status; added a T1-22 entry marked DONE (not
IN_PROGRESS as the brief's deliverable list suggested — the whole task
completed within this session, so DONE-with-verdict matches the
convention every other queue entry uses rather than leaving a stale
IN_PROGRESS marker).

Committed `docs/t1-run-001-trajectory-analysis.md` (updated),
`docs/figures/t1-run-001-convergence.png` (regenerated),
`scripts/check-champion-stable.py` (new), `.claude/TASK_QUEUE.md`
(T1-14b + T1-22 entries). CPU-only throughout, no Docker touched.
