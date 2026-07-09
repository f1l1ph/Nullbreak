---
tags: [blueprint, foundry, casimir]
aliases: [foundry-spec, t1-spec]
type: blueprint
status: planned
date: 2026-07-09
---

# Blueprint 20 — Foundry (T1: Casimir Inverse Design)

## Purpose

T1 module. Uses SCUFF-EM (scuff-cas3d) to compute Casimir energy density for parameterized geometries, feeds results to the surrogate model, and runs optimization loops to find geometries that maximize (least negative) or concentrate negative energy density within quantum inequality bounds.

## Architecture

```
foundry/
├── pyproject.toml
├── src/foundry/
│   ├── __init__.py
│   ├── solver.py         ← SCUFF-EM wrapper: geometry → Casimir energy
│   ├── geometries.py     ← parameterized geometry definitions
│   ├── casimir.py        ← analytic reference (parallel plates etc.)
│   └── runner.py         ← harness integration: enqueue SCUFF-EM runs
└── tests/
    ├── test_r1_parallel_plates.py   ← R1 regression test
    └── test_qi_check.py             ← QI violation CI gate
```

## Solver: SCUFF-EM

- Binary: `scuff-cas3d` (from SCUFF-EM package, built in Docker)
- Input: geometry mesh (`.msh` format), material properties, frequency range
- Output: Casimir energy, stress tensor, force
- Dockerized: `docker/scuffem.Dockerfile`

## Geometry Parameterization

Start with canonical geometries, graduate to free-form:

1. **Parallel plates** (R1 reproduction): gap `d`, area `A`, material from {Au, Si, SiO₂}
2. **Corrugated plates:** sinusoidal corrugation amplitude `h`, wavelength `λ`, gap `d`
3. **Sphere–plate:** sphere radius `R`, gap `d`
4. **Free-form:** level-set or spline control points on boundary

Constraints:
- Minimum feature size ≥ 5 nm (manufacturability)
- Materials: {Au, Si, SiO₂}
- Always record energy DENSITY (J/m³) AND total energy per unit area (J/m²)

## Optimization Loop

```
for iteration in range(max_iters):
    # 1. Surrogate proposes candidate geometries
    candidates = surrogate.optimize(n_candidates=batch_size)

    # 2. SCUFF-EM evaluates ground truth
    for candidate in candidates:
        result = foundry.solver.evaluate(candidate)

    # 3. Results logged via harness
    harness.log_run(result)

    # 4. QI check on every result
    if qi_violation(result):
        mark_as_bug(result)

    # 5. Feed back to surrogate for next iteration
    surrogate.update(candidates, results)
```

## R1 — Parallel Plates Reproduction

Analytic reference:
- Pressure: `P = -π²ħc / (240 d⁴)`
- At d = 10 nm: `P ≈ -1.3e5 Pa`
- Energy density: `u = -π²ħc / (720 d⁴)`
- At d = 10 nm: `u ≈ -4.3e4 J/m³`
- Tolerance: ≤ 5% deviation from analytic

Test lives in `foundry/tests/test_r1_parallel_plates.py`. Becomes permanent regression test after passing.

## QI Check

Ford–Roman quantum inequalities: `|E| × duration ≲ ħ`

Any run producing `|E| × duration > ħ` is flagged as a BUG, not a breakthrough. Implemented in `foundry/tests/test_qi_check.py` as a CI gate.

## Materials Properties

| Material | ε (permittivity model) |
|----------|------------------------|
| Au | Drude model: `ε(ω) = 1 - ωp²/ω²` |
| Si | Constant ε ≈ 11.7 (lossless) |
| SiO₂ | Constant ε ≈ 3.9 |

## Dependencies

- SCUFF-EM (system, Dockerized)
- numpy
- scipy
- meshio (for mesh I/O)
- pymesh (optional, for geometry generation)
