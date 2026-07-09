---
tags: [state]
type: state-mirror
status: active
date: 2026-07-09
---

# STATE — NULLBREAK

**Last updated:** 2026-07-09 (Phase 1 complete)

## Current Phase

- **Phase 1: Scaffold the repo** — ✅ COMPLETE
  - Directory structure: ✅
  - Blueprints (5): ✅
  - AGENTS.md: ✅
  - Python packages (foundry, surrogate, harness): ✅
  - Ignition skeleton: ✅
  - Dockerfiles (3): ✅
  - Scripts: ✅
  - Initial commits (7): ✅
  - Environment recon: ✅
  - Diary: ✅

## Next Phase

- **Phase 2: Sprint 0 — Reproductions as unit tests** — NOT STARTED
  - R1 (SCUFF-EM parallel plates) — BLOCKED: needs uv + Docker build
  - R2 (QuTiP squeezed vacuum) — BLOCKED: needs uv + qutip install
  - R3 (Warp Factory) — BLOCKED: needs Octave container
  - ADR-001 (pick T1 or T2) — PENDING (after R1–R3)

## Environment

| Component | Status |
|-----------|--------|
| Python 3.11 | ✅ |
| Docker 29.6.1 | ✅ |
| git 2.43.0 | ✅ |
| uv | ❌ NOT INSTALLED |
| redis | ❌ NOT INSTALLED |
| octave | ❌ NOT INSTALLED |
| Disk | 27 GB available ✅ |
| RAM | 3.7 GB (2.8 GB available) |
| CPU | 2 cores |

## Blockers

- uv not installed — needed for Python package management (ask Filip)
- redis not installed — needed for harness queue (ask Filip)
- Octave not installed — needed for R3 (will containerize)
- 2 CPUs / 3.7 GB RAM — tight for SCUFF-EM builds + JAX training
