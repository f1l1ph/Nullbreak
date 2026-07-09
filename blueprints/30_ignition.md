---
tags: [blueprint, ignition, warp]
aliases: [ignition-spec, t2-spec]
type: blueprint
status: planned
date: 2026-07-09
---

# Blueprint 30 — Ignition (T2: Warp Factory Metric Search)

## Purpose

T2 module. Uses Warp Factory (Helmerich et al. 2024, CQG) to evaluate spacetime metric families against energy conditions and total energy requirements. Searches for metrics that avoid or minimize negative energy density, comparing against Lentz (2021) and Bobrick–Martire (2021) baselines.

## Architecture

```
ignition/
├── metrics/
│   ├── alcubierre.m          ← Alcubierre metric definition
│   ├── lentz.m               ← Lentz soliton metric
│   └── bobrick_martire.m     ← Bobrick–Martire metric
├── tests/
│   ├── test_r3_warp_factory.py   ← R3 regression test
│   └── test_energy_conditions.py ← Energy-condition CI gate
└── driver.py                 ← Python driver: calls Octave/MATLAB
```

## Toolkit: Warp Factory

- **Source:** Helmerich et al. 2024 (Classical and Quantum Gravity)
- **Runtime:** MATLAB (primary) or GNU Octave (compatibility to be tested)
- **Input:** metric tensor definition (g_μν as function of coordinates)
- **Output:** energy-condition maps, stress-energy tensor components, total energy

## Task 0: Octave Compatibility

Before any physics work, determine whether Warp Factory runs under GNU Octave:

1. Clone Warp Factory repository
2. Run test scripts under `octave --no-gui`
3. If compatible → use Octave (free, Dockerized)
4. If not → containerize MATLAB (requires license) OR flag MATLAB license cost to Filip

**Do NOT purchase anything.** Report findings, let Filip decide.

## Metric Families

### Alcubierre (1994)
- Bubble geometry: `ds² = -(v²f² - 1)dt² + 2vf dx dt + dx² + dy² + dz²`
- `f(r) = tanh^k((r - R)/Δ)` — shape function
- Parameters: bubble radius `R`, wall thickness `Δ`, velocity `v`
- Known result: requires negative energy density in bubble wall

### Lentz (2021)
- Positive-energy soliton: solitonic shell with positive energy density
- Subluminal only
- Key baseline for T2: can we find metrics with LOWER total energy?

### Bobrick–Martire (2021)
- Generalized warp metric family
- Subluminal constraints
- Second baseline for comparison

## Evaluation Pipeline

```python
# driver.py
def evaluate_metric(metric_family: str, params: dict) -> dict:
    """Run Warp Factory on a metric, return energy-condition results."""
    # 1. Generate metric .m file from parameterized family
    # 2. Call Octave/MATLAB via subprocess
    # 3. Parse energy-condition maps from output
    # 4. Log via harness
    return {
        "family": metric_family,
        "params": params,
        "energy_density": {...},
        "nec": bool,        # null energy condition
        "wec": bool,        # weak energy condition
        "sec": bool,        # strong energy condition
        "dec": bool,        # dominant energy condition
        "total_energy": float,
    }
```

## R3 — Warp Factory Reproduction

- Run Alcubierre metric → reproduce published energy-condition maps
- Run Lentz metric → reproduce positive-energy soliton result
- Compare against published figures (Helmerich et al. 2024)

Test lives in `ignition/tests/test_r3_warp_factory.py`. Becomes permanent regression test after passing.

## Search Objective

Find metric families that:
1. Are strictly below the Lentz energy baseline (S3 success metric)
2. Minimize energy-condition violations
3. Are physically realizable (subluminal, no CTC self-contradictions)

## Docker

```dockerfile
# docker/octave-warpfactory.Dockerfile
FROM octave/octave:latest
# Clone Warp Factory repo
# Install dependencies
# Set up entrypoint for metric evaluation
```

## Dependencies

- GNU Octave (or MATLAB if Octave incompatible)
- Python (driver)
- numpy (result parsing)
- matplotlib (optional, for energy-condition map visualization)
