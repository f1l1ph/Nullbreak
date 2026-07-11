---
tags: [foundry, t1, surrogate, analysis]
type: analysis
status: active
date: 2026-07-11
---

# T1 material transfer: the eta-ratio answer (and what the data actually says)

**Question (blueprint 40, lever 1):** does retargeting the surrogate to the
corrugation factor η = E(h)/E(0) — with the exact Lifshitz/PEC flat
reference multiplied back at inference — fix the 42.79% material-transfer
holdout?

**Answer: no — and the question was miscalibrated.** Reproducible numbers
(`scripts/eta_transfer_analysis.py`, artifacts in `data/surrogate/`):

| predictor | holdout median (Si+SiO₂ corrugated, n=8) | max |
|---|---|---|
| MLP, raw log10\|E/A\| target (recorded baseline) | 42.8% (seed 0) — **20–82% over seeds 0–3** | — |
| MLP, η target | 18.6% (seed 0) — **19–140% over seeds 0–7** | — |
| MLP, η target, 8-seed ensemble mean | 33.3% | 77.6% |
| **η copied from matching Au row (model-free floor)** | **2.2%** | **45.2%** |
| **Ridge poly(h/d, log₁₀ λ/d) on Au rows only** | **2.2%** | **46.5%** |

Three findings:

1. **Single-seed MLP holdout numbers are noise.** With 37 training rows, a
   (32,32) MLP's extrapolation error is initialization-dominated for BOTH
   targets. The recorded 42.79% was one draw from a 20–82% distribution;
   the η-target's seed-0 "improvement" to 18.6% was luck (its spread is
   worse). Any future holdout claim must be multi-seed.
2. **η is nearly material-universal — except SiO₂ in the diffraction
   regime.** Copying Au's η to Si costs 0.4–8%; to SiO₂ at λ/d=4 costs
   ≤2.2%; but SiO₂ at λ/d ≤ 1 deviates 15–45%. The physics reading: at
   long corrugation wavelength (PFA-approaching) η is geometry-dominated;
   at short wavelength the diffractive response is material-coupled, and
   the weak dielectric (SiO₂) departs most from the conductor-like Au/Si.
3. **An 8-coefficient ridge fit of log₁₀η on the 17 Au corrugated rows,
   applied to all materials, reaches the universal-η floor** (median 2.2%)
   — 20× better than any MLP variant, deterministic, no seed variance.
   Saved as `data/surrogate/eta_ridge.json`; usage:
   `E/A = 10**predict_log10_eta(coef, h/d, λ/d) × exact_flat_ref(material, gap)`.

**Production guidance (until more data):** use ridge-η × exact reference.
Error band: ~2% median for Au/Si everywhere and SiO₂ at λ/d ≥ 2; up to
~47% for SiO₂ at λ/d ≤ 1. That regime is the ONLY place the surrogate is
not optimization-grade.

**Binding lever (data, not models):** ~4–6 targeted SCUFF-EM rows — SiO₂
(and 1–2 Si controls) at λ/d ∈ {0.5, 1} × h/d ∈ {0.5, 1.0} — to
characterize the material-coupled diffraction regime. ~10–25 min/row,
background-schedulable. Model/target tweaks cannot beat the universal-η
floor without them.

F3/QC note: nothing anomalous — all energies remain in the
Lifshitz-anchored band; no negative-energy or QI claims are involved here.
