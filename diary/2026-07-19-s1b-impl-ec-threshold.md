---
tags: [diary, s1, vdb, einstein-cartan]
date: 2026-07-19
---

# 2026-07-19 — S1-B implemented + S1-C1 EC threshold (CPU-only day)

Filip's directive this morning: forget papers/outreach, just work. L1a CMA-ES
owns the container (~4 d at measured 1.8 h/eval, 6/60 evals, 0 failed, best
raw η=36.7 — unaudited optimizer number), so the day was the CPU-only queue,
three streams in parallel per the standing parallelism policy.

## S1-B implementation (me; commit 49cacfa)

docs/s1-vdb-design.md → code. The doc's two [DECISION] markers were resolved
by adopting its own recommendations under the just-work mandate (v1
infeasible handling = Octave error() → CMA PENALTY; Ns=33 reference at
~2.3×/eval cost) — recorded here and in the queue rather than gating on
Filip.

- `_S1_TEMPLATE` + `evaluate_custom_metric_s1` in driver.py: proper-volume
  energy integrals (√γ cofactor closed form — coordinate measure would
  undercount the neck by B³, the doc's anti-exploit), contravariant payload
  test (covariant g01 would let B²-inflated neck cells masquerade as
  payload), in-run face gates (box-45 lesson promoted to a per-eval
  PENALTY), neck/wall support counts for the dual-scale F3 ladder, and an
  `extra_out` Octave hook so container tests can compute map-level
  diagnostics (B-sector L2) without a second template. Legacy template
  untouched (deliberate-duplication convention; asserted by test).
- `vdb_pocket` family: 5 params per the doc, WF's own
  shapeFunction_Alcubierre for the exact amp=0 anchor, the covariant
  −B²vf shift (THE trap), both feasibility guards as Octave error().
- `demand` objective: log10(1+|E⁻_proper|) + graded 50/decade volume
  barrier; F6 27-cell floor and F2 face gates as PENALTY paths; V_min
  travels in the reference dict (recorded in run meta) + `--v-min` CLI.
- Tests: 14 fast (registration, template dispatch, both templates'
  separation, PENALTY paths, barrier shape, V_min threading, stubbed
  run_search) — full fast suite 186 green. 4 slow container anchors
  written and queued for the first Octave window: amp=0 bit-identity,
  v=0 B-sector closed form (Ns=41, L2 ≤ 5%), λ-scaling of proper totals,
  proper-volume payload plumbing. Those are falsifier F1; P1 pilot
  (V_min=100 CMA + paired amp=0 baseline) only after they pass.

Feasible-point calibration for the anchors was done by hand against the
guards (mid-bounds is infeasible at Ns=17 by design — the generic family
smoke test now skips vdb_pocket and points here).

## S1-C1 Einstein-Cartan spin threshold (physicist agent; commit 4d48045)

Well-supported NEGATIVE, as the parent sweep pre-registered: our measured
configs need s ~1e33–6e33 kg/(m·s) of aligned spin (2e67–1e68 ħ/2 per m³);
best lab coherent spin (saturated Fe) is ~1e-5 ⇒ **38 orders short in s,
76 in energy density** (torsion term quadratic). Fully polarized nuclear
matter is still 23/46 orders short, and the carriers themselves would weigh
3.5e40 kg/m³ positive — 23 orders above neutron-star density: the cure
out-gravitates the disease by ~17 orders. Agent also reproduced DI 2018's
own SI anchor to 0.2% and footnoted an internal ×8π inconsistency in the
paper's illustrative conversions. No solver time; container untouched.

## Running

- S1-C2 (EiBI NCC-relief at the NS κ bound) — physicist agent, analytic,
  still out at time of writing.
- L1a CMA-ES — monitor armed; autopilot chains sweep-008 + ML + NEQ after.

## Lessons

- The S1 template's payload test at v=0 is degenerate (every quiet cell
  passes co-moving) — harmless for the anchors that use v=0, documented in
  the template comment; do not use payload outputs from v=0 runs.
- TASK_QUEUE.md is being edited concurrently by agents — write-through
  edits only, no read-modify-write of whole sections.
