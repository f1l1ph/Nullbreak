---
tags: [decision, pivot, t1-primary]
type: decision
status: active
date: 2026-07-11
supersedes: 2026-07-10-adr-001-track-emphasis.md
---

# ADR-003: Track Pivot — T2 parked, T1 primary

## Context

Six weeks of intensive T2 (warp metric) exploration — every family,
every EOS lever, every objective variant — has produced a single
consistent result: **all configurations violate NEC/WEC (F3 intact),
and QI forbids human-scale Alcubierre-class metrics by ~70 orders of
magnitude.** The T2 work is world-class science (verified pipeline,
rigorous S3 protocol that caught its own artifacts, clean mechanism
decompositions), but the gap from any known approach to a working
device is fundamental — not engineering.

T1 (Casimir inverse design) operates in a different regime:
- Negative energy exists (Casimir, DCQE) and is QI-compliant by design
- The gap is ~30 orders via geometry, not ~70 orders via theorem
- The SCUFF-EM pipeline is built and validated (R1 green)
- sweep-003 and v2 eta-model deliver an optimization-grade surrogate
- Every improvement is a physical result publishable on its own
- Industry spinoff: MEMS/photonics Casimir engineering

## Decision

1. **T2 is parked.** Warp Factory, Octave, and all metric-search
   infrastructure remain in repo but receive no further active
   development. F3 holds; the T2 result is documented and reproducible.

2. **T1 is primary.** All compute, experiment, and agent effort goes
   to the Casimir inverse-design program per Blueprint 20 + 40.

3. **Outreach (ADR-002) is parked indefinitely.** No emails to
   authors, no arXiv, no WF bug reports. The staged material stays.

## Rationale

- **T2:** QI at ~1e70 is a kill criterion per AGENTS.md F3. The
  EOS/TOV/anisotropy work (38–42% improvements) is interesting
  physics on a dead track. Continuing is rearranging deck chairs.

- **T1:** The gap is large (~30 orders) but it's a *scaling* gap:
  you need to amplify a real physical effect by geometry. That's
  a well-posed inverse-design problem with known solution methods
  (CMA-ES on a differentiable surrogate), and every intermediate
  result (new eta record, new cavity geometry) is publishable.

- **S2 criteria unchanged:** "beat any published negative-energy
  figure for a manufacturable geometry by ≥ 1%." That's the target.

## Next actions

1. Close the T2 loop (write final summary, archive state).
2. Start T1 search loop: surrogate → geometry candidate → SCUFF-EM
   verification → surrogate update.
3. First candidate families: corrugated-plate parameter sweep
   (λ/d, h/d, d, material) → sphere-plate → free-form.