---
tags: [diary, ignition, continuum, s3]
type: diary
status: active
date: 2026-07-10
---

# Diary — 2026-07-10: offset-averaged continuum (Task I) — S3 chain fully rigorous

64 paired solves (K=4 offsets × Ns∈{25..81} × champion/stock, same offset
both sides). **All 32 paired margins positive.** Weighted 8-point fit:
c = +0.00772; naive weighted CI was overconfident (chi²/dof = 28 — Ns-to-Ns
scatter is residual grid structure, ~5× the offset noise), caught by a
validity check and fixed in the tool (residual-scaled CI now automatic).

**Final rigorous interval: [+0.0048, +0.0106] — excludes zero with 3× the
parametric fit's headroom.** All three models agree on c. Pre-registered
stopping rule honored: this is the final fit; no further extensions.

Bonus finding: the original single-alignment Ns=25 margin (+0.0150) was
slightly UNLUCKY (offset mean +0.0172 ± 0.0027) — alignment noise cuts both
ways, which is the whole point of the averaging.

**The S3-candidate's verification chain is now complete and rigorous at
every link**: 5/5-seed convergence → common-grid 2-res → time-dependent
invariance → v-robustness (transfer + re-derived optimum) → offset-averaged
continuum CI > 0. Every computational gate is green. The remaining question
is Filip's ruling on the measure — and that is a decision, not a computation.
