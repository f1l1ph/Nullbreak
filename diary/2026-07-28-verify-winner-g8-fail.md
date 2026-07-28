---
tags: [diary, t1, cmaes]
type: diary
date: 2026-07-28
---

# 2026-07-28 — verify-winner G8 FAILS; sweep-008 OK; multilayer batch 8/8 FAILS [T1-14/T1-14b/T1-09/T1-ML]

Relayed instruction: after run-001 finishes and `check-champion-stable.py`
exits 0, run `--verify-winner`. On starting this session, both the
verify-winner ladder and sweep-008 had **already run** — found as
uncommitted result files with today's timestamps, produced either by
an earlier turn of this same session (verify-winner) or by the
`t1_autopilot.sh` cron (sweep-008). This entry documents and closes out
both rather than re-dispatching anything.

**Run-001 (T1-14): finished its budget.** 118 raw rows / 79 unique
configs after config_hash dedup, 14 failed (timeouts + geometry
rejects). Champion unchanged through the last few evals: n=60,
η=76.564 (hod=1.7942/f=0.4073/alpha=88.73°/r=5.372nm), config_hash
db34a8f080b2850f. No CMA-ES or Docker process alive at write-up time.

**T1-14b (--verify-winner, ny16+epr4 combined tier): FAIL.**
eta_ny16=84.541 vs eta_ny8=76.564, dev=10.42% against the 10%
tolerance — fails by 0.42 points. Same direction as the sweep-004 G8
precedent (ny8 undermeshing underestimates η, never overestimates), so
the physically "true" value is probably ≥84.5 — but by this project's
own standing convention ("no optimum exists until SCUFF re-verifies it
at the next mesh tier"), **η=76.564 is not yet a citable, verified
result.** Left as an open question for Filip: does a FAIL here block
downstream use of the champion outright, or just mark it
provisional pending a dedicated finer-mesh follow-up (the path T1-06
took after sweep-004's own G8 fail)? Didn't presume an answer.

Checked the dispatch mechanics while investigating: `verify_winner()`
ran ahead of `t1_autopilot.sh`'s own stage-4 trigger for the identical
check (summary.json exists + no winner_g8.json → dispatch verify).
Also noticed the T1-22 stability gate (`check-champion-stable.py`,
N=15 unique evals since the last champion) — designed specifically to
avoid burning an expensive verify ladder on a still-improving champion
— is documented in `.claude/TASK_QUEUE.md` as a pre-check but was
**never actually wired into `t1_autopilot.sh`**. Harmless this time
since run-001 had already exhausted its own eval budget (there's no
"still improving" state once a run is genuinely done), but a future
run that gets force-stopped early could have its premature champion
auto-verified by the cron with no stability check at all. Flagged in
`STATE.md`/`SHARED_MEMORY.md`, not fixed — didn't want to touch the
autopilot's control flow as an unplanned side quest during a
write-up-only session.

**T1-09 (sweep-008): completed autonomously**, no human dispatch.
`t1_autopilot.sh`'s cron (30-min tick) detected run-001's process had
exited and the `SWEEP-008 COMPLETE` marker was still absent, and
launched it itself (2026-07-28 03:00Z, complete by 05:22Z). 7/7 rows
ok. One row flagged for a follow-up audit: SiO2-25nm-lod0.5-hod1.6-w2-
**ny16**, η=10.1245 — notably high given the sweep-005/T1-06 finding
that h/d≥1.6 was a "no-trust zone" (mesh AND model). That finding was
measured at ny8 though; this row is already the finer ny16 tier, so it
may be legitimately trustworthy rather than repeating the old problem
— genuinely unresolved, no QC-gate pass has been run on these 7 rows
yet. Per the autopilot's stage order it will likely auto-advance to
the multilayer batch (T1-ML) next; that's expected/authorized behavior
under the 2026-07-18 sprint mandate, not something this session needed
to trigger or block.

Also swept up one unrelated pre-existing uncommitted edit while
reviewing the diff: `foundry/src/foundry/profile_mesh.py`
`PANEL_CAP_TOTAL` 640→720 (a one-line comment-documented change dated
2026-07-27, already correct and just sitting uncommitted).

**T1-ML (multilayer batch): autopilot advanced here too, and it's
broken.** Right after sweep-008's marker appeared, the same cron tick
moved to stage 5 (first-ever run of the new multi-region SCUFF-EM
multilayer feature) with no human dispatch. **All 8 rows failed**,
identical-shaped Docker exit-1 errors; `multilayer-batch.jsonl` doesn't
exist (zero rows landed). Tried to root-cause it before writing this
up: `run_one_layered()` (`scripts/run_multilayer_batch.py:139-182`)
re-raises the subprocess exception (needed to trigger its cidfile-kill
handler) *before* the line that reads the container's log file back —
and the `tempfile.TemporaryDirectory()` deletes that directory on the
way out regardless of success or failure. So the actual scuff-cas3D/
gmsh error that would explain the failure was never captured anywhere;
all that survives is a generic "exit status 1" for all 8 rows. Given a
brand-new feature failing 100% on its first run, a systematic bug
(rather than 8 independent flukes) is the likely explanation, but I
can't say which without that diagnostic. Flagged this as the
top-priority next item in the queue: fix the log-swallowing bug first,
then retry — otherwise a retry just fails silently again. Autopilot
considers the stage done (its check is only "did the runner process
exit," not "did any row succeed") and moved to idle; it will not retry
this on its own.

Updated `.claude/TASK_QUEUE.md` (T1-14/T1-14b/T1-09/T1-ML all closed
out with verdicts) and `STATE.md`. Confirmed zero Docker containers
running throughout; did not dispatch anything new myself — every
event described here (verify-winner, sweep-008, the multilayer
failure) had already happened via manual dispatch or the autopilot
cron before or during this session.
