# Nullbreak

Point-to-point spacetime transport R&D. Open by default — result → hash on-chain → simultaneous release (arXiv + GitHub + IPFS).

**Tracks:**
- **T1 foundry** — Casimir inverse design via SCUFF-EM + JAX surrogate
- **T2 ignition** — Warp Factory metric search for energy-condition-favorable spacetimes

**Layout:**
- `foundry/` — T1 solver package (Python, SCUFF-EM)
- `ignition/` — T2 metric evaluation (Octave/MATLAB + Python driver)
- `surrogate/` — JAX differentiable surrogate + optimizer loop
- `harness/` — shared runner: redis/rq queue, artifact store, CI gates
- `blueprints/` — implementation specs (00–40)
- `decisions/` — dated ADRs (never deleted, only superseded)
- `diary/` — session logs
- `STATE.md` — current reality mirror (read first, every session)

**Harness:**
```bash
# TODO: harness setup script
# python -m harness.runner --queue redis://localhost --artifact-store data/artifacts/
```

## Research checks

[Local stress review](docs/local-stress-review.md) covers the distinction between binding energy and local energy density, the archived numerical comparisons and the [Lean proofs](formal/Nullbreak.lean). Run the independent midpoint calculations with Python, NumPy and SciPy.

```sh
python scripts/nullbreak_local.py
python -m pytest foundry/tests/test_local_stress.py
```

## Proposed flight experiment

[Human spaceflight baseline](blueprints/50_human-spaceflight.md) compares a 100 km peak with 400 km orbit and proposes an uncrewed telemetry experiment. Run `lean formal/Telemetry.lean` to check the timestamp model.

Real physics. No mysticism, no free energy, no reactionless thrust.
