---
tags: [diary, surrogate, t1, ml, phase7]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11 (Task Z): surrogate retrain — the holdout number

## What happened

Sweep-002 QC audit (Task Y, aa172f4) passed all 7 gates, unblocking the
retrain. Ran `scripts/retrain_surrogate.py` (gate satisfied: 25 clean
corrugated rows ≥ 20; 0 QC-skipped).

- Dataset: 45 rows = 20 sweep-001 flat (incl. 2 PEC controls) + 25
  sweep-002 corrugated (h/d=0 baselines excluded by design).
- Split per blueprint 40: train = 37 (flat + Au corrugated),
  holdout = 8 (Si + SiO2 corrugated) — material-transfer holdout.
- Model: JAX MLP (32,32), 8 features, log10|E/A| target, 4000 Adam steps.

## Numbers

- **TRAIN (interpolation): 0.89% median rel err.**
- **HOLDOUT (Si+SiO2 corrugated, n=8): 42.79% median rel err.**

The holdout is the headline and it is bad: the model interpolates to
sub-percent but does not transfer the corrugation response across
materials. With only Au corrugated rows in training, the model has no
evidence that eta(h/d, λ/d) is material-coupled — 42.79% is the honest
price of that. This is exactly why the split exists; the scaffold's
earlier "1.8% across 6 decades" was interpolation and was labeled as
such.

## Sanity / firewall

- Not suspiciously good (F3 check: holdout nowhere near <1e-6).
- No QI or negative-energy anomalies — all energies sit in the
  Lifshitz-anchored band from the sweep QC.
- Log: `data/surrogate/retrain-2026-07-11.log`; history in
  `data/surrogate/training-log.jsonl` (phase sweep002-retrain);
  params `data/surrogate/params.json`.

## Next levers (recorded in blueprint 40)

1. Predict eta directly and multiply by the exact Lifshitz flat
   reference (removes the 6-decade span from the generalization task).
2. Material-coupled corrugation features.
3. More non-Au corrugated rows (only 8 exist).
