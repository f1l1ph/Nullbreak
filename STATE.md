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

- **Phase 2: Sprint 0 — Reproductions as unit tests** — IN PROGRESS
  - R1 (SCUFF-EM parallel plates) — ANALYTIC TESTS PASS (3/3); SCUFF-EM Docker build BLOCKED (docker socket permissions)
  - R2 (QuTiP squeezed vacuum) — ✅ ALL 11 TESTS PASSED
  - R3 (Warp Factory) — BLOCKED: needs Octave container (docker socket permissions)
  - ADR-001 (pick T1 or T2) — PENDING (after R1–R3)

## Environment

| Component | Status |
|-----------|--------|
| Python 3.11 | ✅ (venv at .venv) |
| Docker 29.6.1 | ✅ (but socket permissions need fix) |
| uv 0.11.28 | ✅ |
| redis 7.0.15 | ✅ |
| QuTiP 5.3.0 | ✅ installed |
| JAX 0.10.2 | ✅ installed |
| octave | ❌ NOT INSTALLED (will containerize) |
| Disk | 27 GB available ✅ |
| RAM | 3.7 GB (2.8 GB available) |
| CPU | 2 cores |

## Blockers

- **Docker socket permissions** — user not in docker group. Run: `sudo usermod -aG docker $USER && newgrp docker`
- Octave not installed — needed for R3 (will containerize once docker is fixed)
- 2 CPUs / 3.7 GB RAM — tight for SCUFF-EM builds + JAX training
