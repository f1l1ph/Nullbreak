---
tags: [diary, t1, foundry, search-loop]
type: diary
date: 2026-07-12
---

# 2026-07-12 — T1 search loop: iteration 1 dispatched

## What happened

ADR-003 execution day one. Planned the T1 search-loop task chain, rewrote
`.claude/TASK_QUEUE.md` (T1-01…T1-07), and dispatched iteration 1.

The loop shape (Blueprint 20 + 40): surrogate proposes → SCUFF-EM verifies
→ retrain → propose again. Families: corrugated plates now, sphere–plate
next (T1-07), free-form later.

## Iteration 1 design

The propose step was already drafted and pre-registered
(`scripts/t1_propose.py` → `data/t1_surrogate/sweep-004-predictions.json`,
committed today):

- v2 η-ridge (LOO 2.2% median) scanned over the measured box: the
  in-domain optimum is ON the boundary — Au, 50 nm, λ/d=0.5, h/d=1.0,
  η=2.65. The model wants smaller λ/d and larger h/d.
- 8 pre-registered extrapolation predictions on the manufacturable
  expansion grid (λ/d down to 0.25, h/d up to 1.6): headline prediction
  η=9.41 at Au λ/d=0.5 h/d=1.6 (min local gap 10 nm — feasible).
  Si and SiO₂ controls at the same corner test the material coupling
  outside the fit box.
- **The pre-registration is the point:** scoring these 8 predictions
  against SCUFF truth measures v2's extrapolation error, which is
  currently unknown (2.2% LOO is in-domain interpolation).

## Dispatched

- **T1-01 (running):** `scripts/run_t1_sweep4.py` in background —
  11 rows (1 new flat baseline at λ/d=0.25, 8 corrugated, 2 ny=16 mesh
  probes for the steep h/d=1.6 corner, max slope πh/λ ≈ 10). Deltas from
  sweep-002 machinery: G1 η-band widened to (0.5, 25) — the old <5 band
  would flag physically-expected results (PFA ceiling at h/d=1.6 is ~17);
  G8 differential mesh gate (ny 8 vs 16, tol 10%); flat baselines seeded
  from sweep-002/003 (identical protocol constants, verified present for
  all 4 needed keys). Cost gate: abort if first-3 corrugated mean > 25 min.
- **T1-04 (parallel, zero contention):** researcher agent compiling
  `docs/s2-benchmark.md` — the published figures ledger that makes S2
  ("beat any published number by ≥1%") a concrete target. We currently
  do not know the number we are trying to beat; that is a planning hole.

## Honesty notes

- η up to 9.4 is a PREDICTION from a model extrapolating far outside its
  fit box. Expected outcome is that the prediction is wrong by a lot at
  h/d=1.6 and roughly right at h/d≤1.0 edges; either way the loop learns.
- QI: static Casimir configs don't have a Ford–Roman sampling-time issue;
  the T1-02 gate is the standing CI check + explicit F3 statement per row.
- sweep-003.jsonl picked up a determinism re-run of the Si h/d=1.0 row
  (identical energy to full precision, different wall time) — committed
  as-is; it doubles as a reproducibility check.

## Next

Sweep completes (~4–5 h) → T1-02 (QC audit + prediction scoring + QI gate
+ docs/t1-sweep-004.md) → T1-03 (v3 retrain, ship only if LOO ≤ v2).
