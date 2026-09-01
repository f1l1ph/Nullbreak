---
tags: [t1, casimir, iridium, feibelman, p2, verify-briefs, refused]
type: diary
status: active
date: 2026-09-01
---

# 2026-09-01 — Q-105 dispatch refused (verify-briefs): Feibelman-for-Ir, third time

Q-105 arrived as an @nullbreak-physicist dispatch: source Feibelman
d-parameters "(d_10, d_12, d_11)" for Ir(111), recompute the 0.7 nm Ir/vacuum
E_flat "instead of the ±0.1 nm bracket", re-quote the floor against "the old
±0.4-order spread". Cross-checked against the frozen record before spending
Opus. Same item as Q-24 (done 08-25) and Q-80 (refused 08-30); it fails the
same way plus one new one:

- No Feibelman d-parameters exist for Ir or any 5d metal (P2 08-25, Q-56,
  Q-80). Two fresh web searches today: still NULL.
- "d_10, d_12, d_11" is LEED interlayer-spacing notation. A LEED relaxation
  fixes the geometric plane — which is already what s means — not the
  dynamical reflection-plane centroid d⊥(iξ). The brief conflates the two.
- "Currently rigid ±0.1 nm, ±0.4 orders" has been false since 08-29: the
  d-param envelope is the default in `t1_floor_volumetric.py`, band ±0.1411
  vs ±0.3064 legacy, ×2.17 tighter. The brief's ≥50 % target is already met.
- The 0.7 nm E_flat with d-parameters is pinned (δ_eq(M4) = +0.003385 nm).

Wrote the ruling to the requested path
`data/research/agent_reports/theorist/2026-09-03-p2-feibelman.md`, closed
Q-105 in the queue, STATE block added. Open remainder unchanged: RIG-P2
(TD-DFT). Recommended retiring the item — three sweeps in five weeks, three
NULLs; the next useful dispatch on this axis is funding a computation, not
another lookup.

Pattern note for the queue writer: this is the second already-spent item
re-dispatched this week (P1 Test 1 ×4, Feibelman-for-Ir ×3). STATE.md and
`theorist/_index.md` are greppable.

Headline invariants untouched: 12.6356 / ±0.1411 / 15.24. No computation
run. F1–F4 clean.
