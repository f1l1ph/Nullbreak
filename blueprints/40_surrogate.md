---
tags: [blueprint, surrogate, ml]
aliases: [surrogate-spec, ml-model-spec]
type: blueprint
status: active
date: 2026-07-09
updated: 2026-07-11
---

# Blueprint 40 — Surrogate (ML Deliverable)

## Purpose

The core ML artifact of T1 and the deliverable with standalone commercial value (MEMS/photonics applications). A differentiable JAX model that maps geometry parameterizations → Casimir energy density / stress tensor, enabling fast optimization loops with periodic ground-truth re-evaluation in SCUFF-EM.

## Architecture

```
surrogate/
├── pyproject.toml
├── src/surrogate/
│   ├── __init__.py
│   ├── model.py           ← JAX model definitions (MLP → neural operator)
│   ├── data.py            ← dataset loading and preprocessing
│   ├── train.py           ← training loop
│   ├── optimize.py        ← CMA-ES / BayesOpt search loop
│   └── verify.py          ← SCUFF-EM re-verification of optima
└── tests/
    ├── test_r2_squeezed_vacuum.py   ← R2 regression test
    └── test_model_accuracy.py       ← surrogate MAE vs solver-truth
```

## Status (2026-07-12) — what exists vs what's planned

**Production model = η-ridge v2** (`data/surrogate/eta_ridge.json`):
log₁₀η ridge, 12 features (poly(h/d, log λ/d) + p-coupled terms,
p = static reflectivity deficit), × exact Lifshitz flat reference at
inference. LOO CV median 2.2% / max 15.6% over λ/d∈[0.5,4] ×
h/d∈[0.2,1.0] (LOO, not an untouched holdout). True-holdout evidence:
pre-registered sweep-004 predictions — h/d=1.3 excellent (0.25%/2.4%),
h/d=1.6 corner broken (18–60% under, ranking inverted). The MLP path
is retired for production (material transfer init-noise; see Task 5a).

**v3 retrain attempt (2026-07-12, T1-03): gate FAILED — v2 kept.**
Pooled 35-row refit (mesh-soft h/d=1.6 rows excluded per G8) best form
= v2 itself at LOO 2.70%/13.68% vs gate ≤2.22%/≤16%; cubic h/d features
lose on the trustworthy domain. No-trust zones recorded in the model
JSON: h/d ≥ 1.6 (mesh + model), λ/d=0.25 at h/d ≥ 1.0 (~14–17%).
Next lever is DATA: ny=32 mesh ladder at the 1.6 corner (sweep-005).
Details: `docs/t1-eta-transfer.md`.

**Retrain on sweep-001 + sweep-002 (2026-07-11, Task Z) — first honest
generalization number:**
- Dataset: 45 rows (20 sweep-001 flat incl. 2 PEC controls + 25 sweep-002
  corrugated; h/d=0 baseline rows excluded by design, 0 QC-skipped).
- Split (material-transfer holdout per this blueprint): train = 37 rows
  (all flat + 17 Au corrugated); **holdout = 8 rows (Si + SiO2 corrugated)**.
- Model: functional-JAX MLP (32, 32), 8 features (log10 gap, 4-way material
  one-hot, geometry_id, h/d, log10 λ/d), target log10|E/A|; Adam + cosine
  decay, 4000 steps, seed 0.
- **TRAIN (interpolation): 0.89% median rel. err** (final loss 3.9e-5,
  MAE_log10 0.0047).
- **HOLDOUT (Si+SiO2 corrugated, the headline): 42.79% median rel. err.**
  The surrogate does NOT yet transfer the corrugation response across
  materials — it interpolates beautifully and generalizes poorly. Recorded
  as-is; this is the number that matters, and it is bad.
- No hard numeric threshold existed in this blueprint (criterion 1 is
  "optima beat random/grid on solver truth" — untested at this error level;
  42.79% is plainly not optimization-grade for material transfer).
- Log: `data/surrogate/retrain-2026-07-11.log`; history appended to
  `data/surrogate/training-log.jsonl` (phase `sweep002-retrain`);
  params saved to `data/surrogate/params.json`.
- Likely causes / next levers: only 8 non-Au corrugated points and no
  material-dependent corrugation feature — the eta(h/d, λ/d) response is
  material-coupled but the model must infer that from 25 rows; candidate
  fixes: eta-ratio target (predict eta, multiply by exact Lifshitz flat
  reference), per-material eta features, or more Si/SiO2 corrugated rows.

**Built and validated:**
- Sweep runner `scripts/run_t1_sweep.py`: R1-protocol scale-mapped per gap
  (period = 2×gap, N=4 mesh, BZ order 9, GL-10 on ξ∈[0, 6/d]); resumable
  JSONL with config hash + git SHA. PEC controls hit the analytic to 2.7%
  at both scale extremes.
- **Independent exact anchor**: `scripts/lifshitz_ref.py` (zero-T Lifshitz
  for dispersive half-spaces; self-check ε→∞ = 0.998 of PEC). SCUFF
  dielectric rows agree 0.2–8% — every surrogate training point is
  cross-checked against an exact method, not just protocol-consistent.
- Scaffold model (`src/surrogate/model.py`): functional-JAX MLP, log10|E/A|
  target (6-decade span), features = log-gap + material one-hot +
  geometry-id; trained on the seed rows to <1% interpolation error;
  differentiable end-to-end (the Phase-4 adjoint requirement).
- Measured costs: PEC eval 6.4 min, dielectric eval ~10 min (2× BEM
  unknowns → 8× LU) on the 2-core box. sweep-001 (18 rows + 2 controls)
  ≈ 3.5 h wall.

**Hard-won constraints (do not relearn):**
- scuff MATERIAL `Eps(w)` takes w in **rad/s**; `--Xi/--XiFile` take scuff
  units (3e14 rad/s). Mixing them makes metals transparent (~10³–10⁴× energy
  error). Gate every new material/geometry against the Lifshitz/PFA anchor
  band **before** batch-running.
- Dielectric runs are RAM-safe at this mesh but BEM cost grows O(N²)/O(N³)
  in panels — corrugation sweeps must budget panels, not just runs.

## Dataset Generation

Batched SCUFF-EM runs over parameterized geometries:

1. **Phase 1 — Canonical geometries:**
   - ✅ sweep-001: parallel plates, gaps {10,20,50,100,200,500} nm ×
     {Au, Si, SiO₂} + 2 PEC controls — anchor: exact Lifshitz.
   - sweep-002: corrugated plates (amplitude `h`, wavelength `λ`, gap `d`;
     sinusoidal gmsh mesh; min feature ≥ 5 nm) — anchor: proximity-force
     approximation (PFA) in the small-h limit + flat-plate reduction at h→0.
     This is the first GEOMETRY variation → the first honest holdout axis.
   - sweep-003: sphere–plate (radius `R`, gap `d`) — anchor: PFA
     E = 2πR·E_pp(d) regime for R ≫ d; the classic experimental geometry.

2. **Phase 2 — Free-form:**
   - Level-set parameterization on 2D boundary
   - Spline control points with regularization

Constraints:
- Min feature ≥ 5 nm
- Materials: {Au, Si, SiO₂}
- Always record energy DENSITY (J/m³) AND total energy per unit area (J/m²)

Dataset stored as:
```json
{
  "geometry_type": "parallel_plates",
  "params": {"d": 1e-8, "material": "Au"},
  "energy_density": -4.3e4,
  "total_energy_per_area": -2.1e-4,
  "stress_tensor": [[...]],
  "scuff_run_id": 42
}
```

## Model Architecture

### Stage 1: MLP on Geometry Descriptors
- Input: parameterized geometry vector (gap, material properties, shape parameters)
- Output: Casimir energy density, total energy per unit area
- Architecture: 4–6 layer MLP, GELU activations, dropout
- Loss: MSE on energy density + L2 regularization

### Stage 2: Neural Operator (if data supports it)
- Input: geometry mesh or level-set field
- Output: energy density field, stress tensor field
- Architecture: Fourier Neural Operator (FNO) or DeepONet
- Requires significantly more data (1000+ runs)

### Training
- Framework: JAX + Optax
- Train/val split BY GEOMETRY FAMILY to test generalization honestly
  - Train on parallel plates + corrugated plates
  - Validate on sphere–plate (held-out family)
  - Until sweep-002 exists, report interpolation error ONLY, labeled as such
    (the scaffold's 0.86% on sweep-001 is interpolation, not generalization)
- Optimizer: Adam → cosine decay
- Early stopping on validation loss

## Search Loop

```
# optimize.py
def search_loop(surrogate, solver, max_iters=1000):
    optimizer = CMAES(sigma=0.5)
    for i in range(max_iters):
        # 1. Surrogate proposes candidates
        candidates = optimizer.ask(n=batch_size)
        pred_energies = surrogate.predict(candidates)

        # 2. Select top-k candidates
        top_k = select_top_k(candidates, pred_energies, k=5)

        # 3. Ground-truth re-evaluation in SCUFF-EM
        true_energies = [solver.evaluate(c) for c in top_k]

        # 4. QI check
        for c, e in zip(top_k, true_energies):
            if qi_violation(e):
                mark_as_bug(c)

        # 5. Update surrogate with new data
        surrogate.update(top_k, true_energies)

        # 6. Update optimizer
        optimizer.tell(top_k, true_energies)

        # 7. Log everything via harness
        harness.log_run(...)
```

Bayesian optimization alternative:
- Use BoTorch + Ax for Gaussian Process-based optimization
- Better sample efficiency in low-data regime
- Switch to CMA-ES once surrogate is trained

## Success Criteria for the Model

1. **Surrogate MAE** small enough that solver-verified optima found via surrogate beat random + grid baselines on solver-truth.
2. Every claimed optimum re-verified by SCUFF-EM before it's called a result.
3. No surrogate-predicted optimum should violate QIs when verified (if it does, either the surrogate or the solver has a bug).

## R2 — QuTiP Squeezed Vacuum

Independent of SCUFF-EM. Tests negative energy in quantum optics:
- Build squeezed state using QuTiP squeeze operator with parameter `r`
- Show measurement windows with ⟨T₀₀⟩ < 0
- Match textbook curve of ⟨T₀₀⟩ vs `r`
- Lives in `surrogate/tests/test_r2_squeezed_vacuum.py`

## Dependencies

- JAX
- Optax
- numpy
- scipy
- cma (CMA-ES implementation)
- botorch (optional, for BayesOpt)
- qutip (for R2 reproduction)
- matplotlib (for visualization)

## Status update 2026-07-15 — v3 = hybrid cascade (SHIPPED, provisional)

Three global-ridge refits failed their gate with a FORM diagnosis; the
production model is now the formalized hybrid
(`surrogate/src/surrogate/hybrid_v3.py`, shipped under `"v3"` in
`data/surrogate/eta_ridge.json`): measured overrides + mechanistic
transfer rules (mesh-lift, gap-ratio, gap-form ensemble, support-
restricted separability) over the v2 ridge as in-domain fallback.
Frozen benchmark: pre-registered sweep-006 predictions, median 3.03% /
max 9.76% (fit 2–5; `--dry` + CI test reproduce it). Confirmation gate
pre-registered in `data/t1_surrogate/sweep-007-hybrid-prereg.json`.
Predictions carry provenance tiers T0–T4; T4 = declared no-trust, never
optimized against. Retrain path: `scripts/retrain_eta_v3.py` (global
scan = diagnostic only; hybrid form-components refit + frozen-benchmark
hard gate + leak-free hybrid LOO).
