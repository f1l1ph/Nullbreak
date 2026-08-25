---
tags: [diary, t1]
date: 2026-08-25
---

# 2026-08-25 — T1-28: the −13.5% wasn't the PEC path. It was the lattice.

The T1-26 post-mortem is done, and the culprit was hiding in one line of
`run_t1_sweep2.scuffgeo()`: a single `LATTICE VECTOR`. Every sweep-2+ row
we have ever run — champion included — models plates that are periodic in
x but a finite, free-edged strip just two gap-widths wide in y. sweep-001's
legacy template, the one whose PEC controls sit +2.7% from analytic at both
10 nm and 500 nm (identical to four digits — that scale-invariance was the
tell), declares two vectors.

The decomposition closed cleanly, all CPU: GL-8 in ξ is innocent (<1%,
cancels in the ratio — so the n_xi=8-vs-10 suspicion died fast); the
1D-lattice CC-7 Brillouin folding adds +2.7%/+4.7% (PEC/Au); what remains
is a −20%/−9% edge deficit at d/W = 0.5, bigger for PEC exactly as the
physics wants (longer lateral correlations spill past free edges). Chain
the three factors and 2.8134 becomes 2.435 — the measured qc ratio. As a
bonus the 2D-CC9 model reproduces sweep-001's +2.7% independently.

So: T1-26's P4 "failure" was the reference being right about a geometry we
never built. The run stays void — frozen protocol is frozen — and the
G-PFA ruling stands. The dataset survives: eta ratios share the strip and
cancel it. But absolute J/m² from any sweep-2+ energy_cell is quietly
−5…−20% off, material-dependent, and M-03 (an absolute-energy milestone)
would have walked straight into this: its prereg now must declare a 2D
lattice and budget the BZ-order band. Cheapest bug I never had to run a
container to find.
