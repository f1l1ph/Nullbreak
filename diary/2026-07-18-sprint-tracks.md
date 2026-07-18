---
tags: [diary, foundry, t1, sprint, multilayer, neq, weyl, autopilot]
type: diary
date: 2026-07-18
---

# Sprint mandate: multilayer + non-equilibrium + Weyl + 24/7 pipeline

Filip's scope change (relayed): full engineering sprint on Casimir
amplification — all four tracks at once. Built the extended pipeline
CPU-side while the feasibility batch runs; honest constraints stated
up front rather than discovered later:

- SCUFF-EM supports multi-region layered bodies (track 1: real rows)
  and thermal non-equilibrium via scuff-neq (track 2: stage-gated),
  but NOT time-modulated boundaries ("driven" dynamic Casimir) and NOT
  the gyrotropic/axionic response that makes Weyl semimetals exotic —
  so track 3 opens as a literature + representability assessment, not
  solver rows.

## Track 1 — multilayer (T1-ML): built, frozen, queued

`lifshitz_multilayer.py` (coated-stack Lifshitz, limits pinned to the
half-space anchor at 1e-3) + `run_multilayer_batch.py` (4-region
scuffgeo, mean-plane convention, differential η per stack, hardened
runner). The analytic scan already teaches the key bound: **a FLAT
coating can never beat bulk coating material** (10 nm Au on Si = 0.948×
bulk Au at 50 nm; skin depth ~22 nm). So the batch's pre-registered
question is the interesting one: etching the corrugation THROUGH the
coating puts substrate at groove floors and metal at ridge tops — a
lateral material contrast flat-stack theory cannot express. Frozen
hypothesis per row: η escaping the tight no-contrast interval
[η(sub), η(coat)] (for Au/Si: [2.218, 2.241] — narrow, sharply
falsifiable). 8 rows ≈ 4.7 h, G2-ML plumbing gate first.

## Track 2 — non-equilibrium (T1-NEQ): scaffold, deliberately gated

`run_neq_probe.py` stages: binary check (is scuff-neq even in our
image? 2 s container, needs a container-free window) → R-NEQ-1
equilibrium-limit validation (T={300,300} and {0,0} must reproduce
scuff-cas3D before any dT row) → first probe. The physics framing is
written into the module: neq changes forces/flux; calling that a
negative-energy gain without stress-tensor accounting would be
F1-adjacent nonsense. --validate/--probe refuse until the binary check
passes — the protocol depends on the installed version's CLI, and
implementing against an imagined binary is how bugs are born.

## Track 3 — Weyl/topological (T1-WEYL): researcher dispatched

Report to land in docs/t1-weyl-casimir-literature.md with the hard
question: does ANY of it survive projection to scalar reciprocal
ε(iξ)? A well-supported "no" saves container time.

## Track 4 — 24/7 (T1-AUTO): live

`t1_autopilot.sh` + cron */30. Idempotent, advances one stage per tick
(batch → sweep-008 → CMA → G8 verify → ML batch), never kills a live
runner, refuses to touch untracked containers, crash-loop guard with a
human-ack file. The CMA auto-launch is explicitly covered by the
mandate. First live tick correctly no-oped against the running batch.

Meanwhile the feasibility batch resumed on the fixed mesh after the F4
sliver bug (see 2026-07-18 SHARED_MEMORY post-mortems); F2/F1 = 1.415
interim — LAUNCH_L1a is the likely branch the autopilot will walk
tonight.

## Addendum (evening): batch DONE → LAUNCH_L1a; audit shipped

The batch completed 20:17Z: **+76.7% shape lever** (F4 ridge-heavy
η=3.919 vs sinusoid 2.218), decision LAUNCH_L1a, Mike launched the
CMA-ES (run-001, ~2 d) — container locked, CPU-only until it reports.
Audit: docs/t1-feasibility-batch.md (F2-epr4 ladder deferred after a
predicted OOM — covered by winner-verify; PFA fraction c shape-
dependent 0.76–1.11, constant-c surrogate rule dead; F3 first row
above PFA; sawtooth inert; G9 still unmeasured). Fixed a watcher
pgrep self-match bug that would have deadlocked the autopilot after
the CMA. Next CPU task: the 52-row synthesis (option C).
