---
tags: [hub, harness]
type: hub
status: active
date: 2026-07-09
---

# Harness Index

Shared runner: queue, logging, artifact store, CI gates.

## Structure

- `src/harness/` — Python package
- `docker/` — harness Dockerfile

## Blueprint

- [[../blueprints/10_harness]] — runner, queue, logging, storage

## Key

- Python + Docker on Hetzner
- Queue: redis + rq
- Every run logs: config hash, git SHA, seed, artifact, result JSON, wall-time
- SQLite index
- CI gates: QI check, energy-condition sanity, R1–R3 regressions
