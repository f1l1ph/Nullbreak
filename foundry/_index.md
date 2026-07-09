---
tags: [hub, foundry]
type: hub
status: active
date: 2026-07-09
---

# Foundry Index

T1: Casimir inverse design. Solver: SCUFF-EM (scuff-cas3d).

## Structure

- `src/foundry/` — Python package
- `tests/` — regression tests (R1 lives here)

## Blueprint

- [[../blueprints/20_foundry]] — T1 Casimir inverse-design loop

## Key

- Objective: minimize E(geometry) over manufacturable geometries
- Search: CMA-ES / BayesOpt → differentiable JAX surrogate → adjoint if feasible
- Constraints: min feature ≥ 5 nm; materials {Au, Si, SiO₂}
- Report E-density AND total E per unit area
- Every optimum re-verified in SCUFF-EM
