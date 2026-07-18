---
tags: [diary, foundry, t1, synthesis, dataset]
type: diary
date: 2026-07-18
---

# T1 synthesis: 65 rows, one canonical dataset

Filip's directive today was simple: keep the machine running at full
tilt. The container is doing exactly that (L1a CMA-ES, ~2 d, healthy —
meta record written, first eval still in the oven at ~1 h/eval), so the
CPU lane took the queued synthesis task.

Split it agent-parallel per the standing policy: a worker assembled the
canonical dataset (scripts/build_canonical_rows.py →
data/t1_surrogate/canonical-rows.json), I reviewed the aggregates
against the audit record and wrote the narrative
(docs/t1-synthesis.md).

Corrections the assembly surfaced:

- The "52-row" queue label was wrong — **65** measured corrugated rows
  exist (sweep-002 alone has 25; the running "46 sinusoids" figure from
  the T1-11 design had gone stale). 55 canonical after mesh-ladder
  dedup; 10 non-canonical all carry reasons.
- Feasibility F1 is the same physical config as sweep-002's anchor row
  (that was its job — G-sin regression); the builder correctly treats
  it as a cross-generator duplicate, not a 66th measurement.
- One genuine width-convergence replicate in sweep-002 (nwave 2 vs 3)
  resolved by finer supercell, dev <0.1%.

The synthesis itself (see the doc for the full table): two strategies
tie at the top of the champion ladder — small gap (Au-10nm, η only
1.55 but 59.6× S2 on the 1/d³ reference) and deep corrugation (Si/Au
25 nm corners, η 10–13). Depth is super-cubic in log η, gap-dependence
is depth-coupled AND material-dependent at the corner (the v3-gate
killer), Si>Au in every deep corner, PFA fraction spans 0.46–1.16, and
the shape axis (+76.7% from one batch) is orthogonal to all 60 sinusoid
rows. The no-trust map and the open questions are now keyed one-to-one
to what's already queued: sweep-008 gate rows, the L1a winner, the
multilayer batch.

No Docker touched; one-container rule intact. Next CPU work: L1b
Fourier design once L1a evals accumulate.
