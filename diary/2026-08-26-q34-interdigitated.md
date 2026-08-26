---
tags: [diary, t1, casimir, n4, q-34, bound]
date: 2026-08-26
---

# 2026-08-26 — Q-34: interdigitated 3-D topology priced, formal void CLOSED

Priced the last unpriced sliver in the static bound structure — the N4
§2b interdigitated 3-D Ir/vacuum topology that escapes the envelope
corollary's separating-plane premise. CPU-only, no Docker, ~1 h.

**Method.** Worst-case ceiling as a generosity ledger, computed on the
exact N8 record path (SRM + worst-variant tunneling; record u(0.7,
0.5201) = 1.4559e7 reproduced to 1.9e-7): facing-pair packing bound
Σ ≤ 1/(s+t_wall) (stereology; planar saturates it, comb/pin/gyroid cells
all come out at or below — pin optimum 1/(2s)), per-facet energy granted
at the corrected **bulk**-Ir pair 2.6094e-2 J/m² (a real wall is
translucent, φ_film(t*) = 0.6808 — granted away), and a ×1.15
beyond-planar allowance covering the measured beyond-PFA excess
(+7–14% sweeps, +12.4% sphere anchor) and the N4 three-body term
(≤ +0.11% attractive branch) with margin.

**Numbers.** Realizable ceiling +0.061 orders over the 12.64 floor
(12.575); 3-ML bulk-opaque walls +0.179; the self-contradictory
zero-volume-bulk-opaque cap +0.469 (local-Lifshitz variant +0.496);
allowance doubled ×2.0 → +0.301. **Nothing crosses the +0.5 escalation
bar; the realizable number is under the 0.3 close bar.** Fab scale:
interlocking walls are *lateral* ≥ 5 nm features vs planar *films* at
0.52 nm — interdigitation is dominated, not just capped (×1.31 paper
edge inside the allowance). Meshability: floor-scale pin cell ≈ 15k
panels (T1-26's corrugated ny16 = 936 × ny), LU = the box's entire RAM,
O(10³–10⁴) container-hours with 2-D BZ at CC-11+ — unmeshable, with
numbers, confirming N4 §2b's own reading. T1-24's ny32-infeasible
corner ruling applies a fortiori.

**Verdict (Q-34 rule, both closure branches fire): formal void CLOSED
at design-study level.** The §9 falsifier stays as written in the frozen
roadmap — a meshable realization with measured super-stereological
packing would re-open it; none exists within measured physics. Static
bound structure now has zero unpriced voids.

Verify-briefs: the dispatch's "N4 §7 upside estimate" doesn't exist (N4
ends at §6; no upside number existed anywhere — this study supplies it),
and its "13.2/13.0 orders" grading is VC score-direction, translated on
the record in doc §0. Also recorded: "alternating offset layers" is
planar-separable — already inside the N4 §2 theorem, not in the void.

Deliverables: `docs/n4-interdigitated-design-study.md`,
`scripts/t1_interdigitated_ceiling.py` (--check 6 pins PASS, ~4 s),
`data/artifacts/q34/interdigitated_ceiling.json`. F1–F4 clean (static
T = 0; ceilings used to close a lever, no F3 exposure). Queue Q-34 →
DONE. `diary/_index.md` dirty/owned elsewhere — not indexed.
