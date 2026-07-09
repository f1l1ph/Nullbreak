---
tags: [blueprint, harness]
aliases: [harness-spec]
type: blueprint
status: planned
date: 2026-07-09
---

# Blueprint 10 — Harness

## Purpose

Shared runner for all compute jobs across T1 (foundry) and T2 (ignition). Queues, executes, logs, and stores every run. If it's not logged here, it didn't happen.

## Architecture

```
harness/
├── pyproject.toml
└── src/harness/
    ├── __init__.py
    ├── runner.py          ← main entry point: enqueue + execute + log
    ├── queue.py           ← redis/rq queue interface
    ├── logging.py         ← structured run logger
    ├── artifacts.py       ← artifact store + SQLite index
    ├── ci_gates.py        ← QI check, energy-condition sanity, R1–R3 regressions
    └── config.py          ← harness configuration
```

## Queue

- **Backend:** redis + rq
- **Deployment:** Dockerized, on Hetzner box
- **Worker:** `rq worker nullbreak` inside harness container
- **Enqueue interface:**
  ```python
  from harness.runner import enqueue_run
  enqueue_run(
      module="foundry",
      config={"geometry": "parallel_plates", "d": 10e-9, "material": "Au"},
      git_sha="abc123",
      seed=42,
  )
  ```

## Run Logging

Every run MUST log:

| Field | Source |
|-------|--------|
| config_hash | SHA256 of config dict |
| git_sha | `git rev-parse HEAD` at enqueue time |
| seed | random seed for reproducibility |
| mesh/metric_artifact | path to mesh file or metric definition |
| result_json | path to result JSON in `data/artifacts/` |
| wall_time | seconds from start to finish |
| status | `success` / `failed` / `timeout` |

Stored in SQLite at `data/index.db`. Table: `runs`.

```sql
CREATE TABLE runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    config_hash TEXT NOT NULL,
    git_sha TEXT NOT NULL,
    seed INTEGER,
    artifact_path TEXT,
    result_path TEXT,
    wall_time REAL,
    status TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    module TEXT NOT NULL,
    config_json TEXT NOT NULL
);
```

## Artifact Store

- Location: `data/artifacts/`
- Naming: `{run_id}_{module}_{config_hash}.json`
- SQLite index tracks all artifacts
- Artifacts include: mesh files, metric definitions, result JSONs, intermediate data

## CI Gates

Run on every PR/commit:

1. **QI-violation check:** any run where `|E| × duration > ħ` threshold is flagged as a BUG. The run is marked `status: failed` with `failure_reason: qi_violation`.
2. **Energy-condition sanity:** validate NEC/WEC/SEC/DEC on all outputs. Violations flagged but don't auto-fail (some metrics intentionally violate NEC).
3. **R1–R3 regressions:** once Sprint 0 passes, these become permanent regression tests. Run via `pytest foundry/tests/ ignition/tests/ surrogate/tests/`.

## Docker

```dockerfile
# docker/harness.Dockerfile
FROM python:3.11-slim
RUN apt-get update && apt-get install -y redis-tools
RUN pip install rq redis sqlite3
COPY . /app
WORKDIR /app
CMD ["rq", "worker", "nullbreak"]
```

## API Sketch

```python
# runner.py
def enqueue_run(module: str, config: dict, git_sha: str, seed: int = None) -> int:
    """Enqueue a compute run. Returns run_id."""

def get_run(run_id: int) -> dict:
    """Retrieve a run's metadata and result."""

def list_runs(module: str = None, status: str = None, limit: int = 50) -> list:
    """List runs with optional filters."""

def re_verify(run_id: int) -> dict:
    """Re-run a solver verification on a candidate optimum."""
```

## Dependencies

- redis-py
- rq
- Docker Python SDK (for launching containerized solver runs)
- Standard library: sqlite3, hashlib, json, subprocess
