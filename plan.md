---
tags: [operational, sprint0]
type: operational
status: active
date: 2026-07-09
---

# Plan — NULLBREAK

## Phase 0: Learn AgenticOS conventions ✅

- [x] Read bootstrap brief
- [x] Create skill `agenticos-conventions`
- [x] Create skill `nullbreak-session-flow`
- [x] Store Filip profile in memory
- [x] Send conventions summary to Filip

## Phase 1: Scaffold the repo

- [x] Create directory structure
- [x] Git init, .gitignore
- [ ] Write 5 blueprints (00, 10, 20, 30, 40)
- [ ] Generate AGENTS.md from §6 template
- [ ] Create Python package skeletons (foundry, surrogate, harness)
- [ ] Create ignition skeleton
- [ ] Write Dockerfiles (scuffem, octave-warpfactory, harness)
- [ ] Write README.md
- [ ] Environment recon (uv, redis, disk, SCUFF-EM/Octave build feasibility)
- [ ] Initial commits (one per top-level concern)
- [ ] Write diary entry, update STATE.md
- [ ] Final Telegram report

## Phase 2: Sprint 0 — Reproductions as unit tests

- [ ] R1: SCUFF-EM parallel plates vs analytic Casimir (tol ≤ 5%)
- [ ] R2: QuTiP squeezed vacuum, ⟨T₀₀⟩ < 0 windows vs r
- [ ] R3: Warp Factory: Alcubierre + Lentz energy-condition maps
- [ ] ADR-001: Pick T1 or T2 (Filip decides)

## Phase 3: Execution

- [ ] Dataset generation (batched SCUFF-EM runs)
- [ ] Surrogate model training (JAX)
- [ ] Search loop (CMA-ES / BayesOpt)
- [ ] T2 mirror: Warp Factory metric evaluation

## Sequencing Notes

- R1 is the long pole (SCUFF-EM builds are finicky). Start R1's Docker environment build first.
- Do R2 (QuTiP) while R1 compiles.
- R3 after the Octave/container question is answered.
