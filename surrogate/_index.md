---
tags: [hub, surrogate]
type: hub
status: active
date: 2026-07-09
---

# Surrogate Index

The ML deliverable: differentiable JAX surrogate + optimizer loop.

## Structure

- `src/surrogate/` — Python package
- `tests/` — tests (R2 may live here)

## Blueprint

- [[../blueprints/40_surrogate]] — the ML model

## Key

- JAX model mapping geometry parameterization → Casimir energy density / stress tensor
- Start simple (MLP), graduate to neural operator if data supports it
- Train/val split by geometry family to test generalization honestly
- Success: surrogate MAE small enough that solver-verified optima beat random + grid baselines
