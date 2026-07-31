---
tags: [diary, t1, cmaes, qc, mesh]
type: diary
date: 2026-07-31
---

# 2026-07-31 — T1-23: G8-FAIL ruling, autopilot gate wiring, sweep-008 audit [T1-23]

Filip's directive, relayed by Mike: rule on the outstanding run-001 G8
FAIL myself, no bounce-back. Three deliverables, all CPU-only/no Docker.

## 1. G8-FAIL ruling

Read `docs/t1-sweep-004.md` and `docs/t1-sweep-005.md` in full to find
the house precedent before ruling — sweep-004's G8 FAIL (+23.7% at the
Au 50nm/lod0.5/hod1.6 corner) did NOT block using η=11.502 as a
provisional "floor" number; sweep-005 later confirmed the direction and
closed the loop with an ny32 ladder. Run-001's deviation (10.42%) is
under half that precedent's magnitude, at a geometry in the same slope
regime (hod≈1.79-1.80, just past the sweep-005 hod=1.6 corner), and
every mesh-refinement measurement on record in this project has ny8
underestimating η, never overestimating. Ruled the same way:
**does not block, η=84.541 (ny16) supersedes η=76.564 (ny8) as the
provisional number of record**, both still short of "verified" pending
an ny32 confirm. Full note: `decisions/2026-07-31-t1-23-g8-fail-ruling.md`.

## 2. Autopilot stability-gate wiring

Wired `check-champion-stable.py` into `t1_autopilot.sh` stage 4 per the
gap flagged 2026-07-28. While testing the wiring against real data
before trusting it, found the gate itself had a latent bug: run-001
(already fully finished, n_evals=64 ≥ max_evals=60) reported STILL
IMPROVING (2/15 unique evals since champion) — the plain N-rule can't
distinguish "still improving, more evals coming" from "still improving
when the budget ran out, no more evals ever coming." Wiring the gate
in unpatched would have made stage 4 hold `--verify-winner` forever on
any future run shaped like this one. Fixed by adding a budget-
exhaustion short-circuit (STABLE whenever summary.json's n_evals ≥
max_evals). Verified: run-001 now reports STABLE; a hand-built
synthetic dir with n_evals < max_evals and a fresh champion still
correctly reports STILL IMPROVING / holds. Did not run the live
`t1_autopilot.sh` script end-to-end — stage 5 (multilayer batch) is
currently owned by a separate in-progress rework task per the queue,
and I didn't want the autopilot to race it while I was only trying to
validate stage 4's logic. `bash -n` + direct gate invocations were
enough to confirm correctness.

## 3. Sweep-008 SiO2 QC audit

Went looking for the ny8 companion the SiO2-25nm-hod1.6-ny16 row
(η=10.1245) would need for a direct G8 check, per the sweep-005/T1-06
no-trust-zone flag from 2026-07-28. Checked all 6 seed sweeps plus
sweep-008 itself — none exists; the nearest prior SiO2-25nm data
(sweep-007) stops at hod=1.0. This means the original no-trust finding
(ny8 measurements at h/d≥1.6 running mesh-soft) doesn't directly apply
here — there's no ny8 measurement to be soft. Ruled provisional trust
on indirect grounds: same corrugation-slope ratio as the already
mesh-ladder-verified Au/Si 50nm corner, sweep-005's own finding that
the mesh-shift bias is material-independent (1.02% error), and a clean
pass on the row's own v3.1 prereg gate. Also swept the QC gates (A1,
A2, A4, A5) over all 7 sweep-008 rows while in there, closing out
T1-09's "not yet audited" flag entirely. `docs/t1-sweep-008.md`.

Updated `.claude/TASK_QUEUE.md` (T1-23/T1-14b/T1-09), `decisions/_index.md`,
`STATE.md`, `.claude/SHARED_MEMORY.md`. No Docker touched this session.
