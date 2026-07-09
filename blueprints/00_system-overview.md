---
tags: [blueprint, harness, foundry, ignition, surrogate]
aliases: [system-overview]
type: blueprint
status: planned
date: 2026-07-09
---

# Blueprint 00 — System Overview

## Purpose

This blueprint maps the NULLBREAK system: repo structure, data flow, and truth hierarchy. It is the implementation contract for Phases 2–3.

## Repo Map

```
nullbreak/
├── AGENTS.md              ← agent boot file (mission, ground truth, tracks)
├── STATE.md               ← current reality mirror (precedence: wins all conflicts)
├── plan.md / plan-done.md ← phased execution plan
├── todo.md                ← open tasks
├── blueprints/            ← this: implementation specs (00–40)
├── decisions/             ← dated ADRs (never deleted, only superseded)
├── diary/                 ← session logs
├── concepts/              ← atomic notes (3+ refs to create)
├── reviews/               ← audit snapshots
├── foundry/               ← T1: SCUFF-EM geometry search (Python pkg)
│   ├── src/foundry/
│   └── tests/             ← R1 regression test lives here
├── ignition/              ← T2: Warp Factory metric evaluation
│   ├── metrics/
│   └── tests/             ← R3 regression test lives here
├── surrogate/             ← ML deliverable: JAX surrogate + optimizer
│   ├── src/surrogate/
│   └── tests/             ← R2 may live here
├── harness/               ← shared runner: queue, logging, CI gates
│   └── src/harness/
├── data/                  ← gitignored: meshes, run artifacts, SQLite index
├── docker/                ← Dockerfiles: scuffem, octave-warpfactory, harness
└── scripts/               ← setup.sh, run_r1.sh etc.
```

## Data Flow

```
Geometry parameters ──→ foundry (SCUFF-EM) ──→ Casimir energy density + stress tensor
         │                                           │
         │                                     artifact JSON
         │                                           │
         ↓                                           ↓
    surrogate (JAX) ←── training data ←── harness (queue + log + store)
         │
    CMA-ES / BayesOpt search loop
         │
    candidate optima ──→ foundry (re-verify in SCUFF-EM) ──→ logged result
```

T2 parallel path:
```
Metric family ──→ ignition (Warp Factory) ──→ energy-condition maps
                                                    │
                                              harness logs
```

## Truth Hierarchy

1. **STATE.md** — highest precedence. If anything contradicts STATE.md, STATE.md wins.
2. **AGENTS.md** — mission, ground truth, firewall. Do not re-litigate.
3. **Blueprints** — implementation contracts. `status: planned` until verified running.
4. **Decisions** — directional rationale. Never deleted, only superseded.
5. **Diary** — session logs. Reconstruct context without re-deriving.
6. **Concepts** — atomic notes. Created once referenced 3+ times.

## Package Dependencies

- **foundry** depends on: SCUFF-EM (system, Dockerized), numpy, scipy
- **surrogate** depends on: JAX, Optax, numpy, foundry (for data interface)
- **harness** depends on: redis, rq, sqlite3, docker (Python SDK)
- **ignition** depends on: Octave/MATLAB, Python driver, numpy

All Python packages managed by `uv`, per-package `pyproject.toml`, Python 3.11+.

## CI Gates (run on every PR/commit)

1. QI-violation check — any run producing |E| × duration > ħ threshold is flagged.
2. Energy-condition sanity check — NEC/WEC/SEC/DEC validation on outputs.
3. R1–R3 regression tests — permanent once they pass (Sprint 0).

## Artifact Storage

- Run artifacts → `data/artifacts/` (gitignored)
- SQLite index at `data/index.db` — every run: config hash, git SHA, seed, mesh/metric artifact path, result JSON, wall-time
- Not reproducible ⇒ it didn't happen
