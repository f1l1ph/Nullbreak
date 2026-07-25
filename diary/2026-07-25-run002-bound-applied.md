---
tags: [diary, t1, cmaes]
type: diary
date: 2026-07-25
---

# 2026-07-25 — T1 run-002 `f` bound edit applied (still not launched)

Mike relayed the run-002 design task again, verbatim. Checked first:
`docs/t1-run-002-design.md` already existed, committed `d4b693d`
(2026-07-24), and `evals.jsonl` was unchanged at 89 rows — re-running
the analysis would have produced an identical doc. Flagged the
duplicate to Filip via AskUserQuestion rather than silently redoing
work or silently skipping it; he chose to apply the one genuinely
outstanding item instead: the `PARAM_BOUNDS["f"]` code edit the design
doc explicitly deferred.

Edited `scripts/t1_cmaes.py`: `PARAM_BOUNDS["f"]` `(0.2, 0.8)` →
`(0.28, 0.8)`, with the header comment updated to explain why. Found
one test (`test_t1_freeform_runners.py::test_to_physical_bounds_and_
conditioning`) hardcoded the old `f=0.2` floor — updated it to `0.28`
to match.

Ran the full suite (`foundry/tests/`, `surrogate/tests/`,
`ignition/tests/`, 18.5 min incl. slow Docker tests): 212 passed, 1
skipped, 2 failed. The 2 failures (`test_vdb_bsector_closed_form`,
`test_vdb_proper_volume_plumbing`, both in `ignition/tests/
test_s1_vdb.py`) reproduce identically on unmodified `main` via
`git stash` — pre-existing, unrelated to this change (T2 warp-shell
vdb-pocket physics, not T1 CMA-ES). Did not investigate further, out
of scope.

Committed (`0602b45`): the code + test edit only, not the other
pre-existing uncommitted files in the tree (`TASK_QUEUE.md`,
`docs/p1-c-law-grade.md`, `docs/t1-l2-design.md`,
`scripts/t1_compute_l2_prereg.py`) — those belong to other in-progress
work, left untouched.

Still **not launched**: run-001's container (now `hardcore_davinci`,
3h+ into its current eval as of this check) is still up, and
`t1_cmaes.py` gates on `container_busy`. Design doc's launch command
(`--seed 2 --out data/t1_cmaes/run-002`) is ready to go once run-001
finishes.
