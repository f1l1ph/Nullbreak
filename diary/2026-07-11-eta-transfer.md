---
tags: [diary, foundry, t1, surrogate]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11: η-ratio retrain — the fix wasn't the target, it was the model

Filip's go-ahead on task 5a (η-ratio retarget). Full analysis in
`docs/t1-eta-transfer.md`; headline sequence, in the order it happened:

1. Built `scripts/retrain_surrogate_eta.py` (η target = log10|E/A| minus
   exact reference; self-check: corrugated target == log10(row.eta) to
   7e-16 ✓; flat residual band ±0.03 log10 as expected). Seed-0 holdout:
   **18.62%** vs the 42.79% baseline. Looked like a win.
2. **Seed check killed it:** seeds 1–3 gave 96/140/48%. Then the baseline
   itself: seeds 0–3 give 20–82% — the recorded 42.79% was
   initialization luck, not a measurement. Lesson recorded: single-seed
   holdout numbers on 37-row training sets are noise.
3. **Model-free data analysis found the real structure:** η is nearly
   material-universal (copying Au's η → Si: 0.4–8% dev) EXCEPT SiO₂ in
   the diffraction regime λ/d ≤ 1 (15–45%). Universal-η lookup floor:
   median 2.2%, max 45.2%.
4. **Ridge poly(h/d, log λ/d) on Au rows only hits that floor:** holdout
   median 2.2%, max 46.5%, deterministic, 8 coefficients. 20× better
   median than any MLP variant. Saved `data/surrogate/eta_ridge.json` —
   this is the production corrugation-factor model until new data lands.

Deliverables: `scripts/retrain_surrogate_eta.py`,
`scripts/eta_transfer_analysis.py` (deterministic, reproduces every number
above; `--mlp` re-measures the seed variance), `data/surrogate/
{eta-transfer-analysis.json, eta_ridge.json, params_eta.json}`,
`docs/t1-eta-transfer.md`.

Next lever is DATA: 4–6 targeted SiO₂ (+Si control) rows at λ/d ∈ {0.5,1},
h/d ∈ {0.5,1} — the only regime where the surrogate isn't
optimization-grade. Queue when SCUFF slot is free (~10–25 min/row).

Meanwhile: the joint (Γ,λ) intensity search (Task AC, 80 evals, seed 1)
is running in the background — launched first, ~2.5 min/eval under CPU
sharing with this analysis; results in a separate entry when it lands.
