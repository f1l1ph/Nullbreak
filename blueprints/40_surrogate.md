---
tags: [blueprint, surrogate, ml]
aliases: [surrogate-spec, ml-model-spec]
type: blueprint
status: active
date: 2026-07-09
updated: 2026-07-10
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

## Status (2026-07-10) — what exists vs what's planned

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
