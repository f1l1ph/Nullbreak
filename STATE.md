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
  - R1 (SCUFF-EM parallel plates) — ✅ GREEN. `foundry/tests/test_r1_scuff.py`
    runs scuff-cas3D on PEC parallel plates (2D-periodic) in Docker; Casimir
    energy density matches analytic within **2.7%** (< 5% tol). Marked `slow`
    (~6.5 min, 10 Brillouin-zone integrations). Analytic tests still 3/3.
  - R2 (QuTiP squeezed vacuum) — ✅ ALL 11 TESTS PASSED
  - R3 (Warp Factory) — ✅ GREEN. `ignition/tests/test_r3_warp_factory.py`
    (2 tests, ~67 s). Alcubierre: WF Eulerian energy density matches the
    closed-form `rho = -(c⁴/8πG)(v²(y²+z²)/4r²)(f')²` to **1.35%** (L2, < 5%),
    converging (9.2% → 1.35% with resolution); negative energy localized in the
    wall (r ≈ R). Lentz: WF finds NEC/WEC **violated** (contra Lentz's contested
    positive-energy claim; reproduces Helmerich et al. 2024). Driver
    `ignition/driver.py` implemented.
  - ADR-001 (pick T1 or T2) — ✍️ DRAFTED, awaiting Filip's call:
    `decisions/2026-07-10-adr-001-track-emphasis.md`. Recommends **T2 primary**
    (metric search: ~15 s/eval, Lentz baseline broken by R3) / **T1 background**
    (surrogate training data + Casimir bounding note; 386 s/eval floor,
    RAM-blocked for realistic geometries on 2-core/3.7 GB box).

## Environment

| Component | Status |
|-----------|--------|
| Python 3.11 | ✅ (venv at .venv) |
| Docker 29.6.1 | ✅ (works via `docker` wrapper / `sg docker`) |
| uv 0.11.28 | ✅ |
| redis 7.0.15 | ✅ |
| QuTiP 5.3.0 | ✅ installed |
| JAX 0.10.2 | ✅ installed |
| octave | ✅ containerized (nullbreak/octave-warpfactory, 8.4.0) |
| scuff-cas3D | ✅ containerized (nullbreak/scuffem) |
| Disk | 27 GB available ✅ |
| RAM | 3.7 GB (2.8 GB available) |
| CPU | 2 cores |

## Blockers

- ~~**Warp Factory repo URL**~~ — RESOLVED: github.com/NerdsWithAttitudes/WarpFactory
  (pinned commit 03b10cb), baked into `nullbreak/octave-warpfactory:latest`. R3 GREEN.
- 2 CPUs / 3.7 GB RAM — tight for SCUFF-EM BZ integration (single frequency takes minutes)
- Claude Code running on Opus 4.8 via Claude Max — no Hermes token cost for coding work
