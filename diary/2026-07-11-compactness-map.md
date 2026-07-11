---
tags: [diary, ignition, phase6, tov, compactness]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11: D3 compactness map — the constant-density TOV route is bounded

ADR-003 D3. TOV shell (R1=6 m, thick 5 m, smooth 500), v=0.1, Ns=21, mass
swept so the inner compactness rsf = 2GM/R1c² runs 0.10 → 0.88 (≈ Buchdahl
8/9; WF clamps at 0.9). Data: data/t2_search/compactness_sweep.json.

| rsf | M (kg) | NEC peak | ∫ neg. energy |
|---|---|---|---|
| 0.10 | 4.0e26 | −9.99e40 | −0.98e43 |
| 0.20 | 8.1e26 | −9.22e40 | −2.18e43 |
| 0.35 | 1.4e27 | −8.25e40 | −4.50e43 |
| 0.50 | 2.0e27 | −7.48e40 | −7.74e43 |
| 0.65 | 2.6e27 | −6.87e40 | −12.5e43 |
| 0.80 | 3.2e27 | −6.48e40 | −20.1e43 |
| 0.88 | 3.6e27 | −6.32e40 | −26.2e43 |

**Findings (robustness-gated before writing):**
1. **The peak violation SATURATES — it does not approach zero.** Total
   reduction over the full compactness range: 37%, with the final step
   (0.80→0.88) buying only 2.5–3.3%. Extrapolated floor ≈ −6.2e40 at this
   geometry. Per ADR-003's pre-declared trigger: the constant-density
   positive-energy route is BOUNDED; the bound is the result.
2. **The trade is peak-vs-total:** integrated negative energy grows 27×
   over the same range — compactness concentrates benefit in the peak while
   the shell's gravitational structure spreads and deepens the total
   negative budget. The paper's measure-dependence lesson, reproduced
   inside a single family's mass axis.
3. Robustness: Ns 21→25 shifts both curve ends uniformly (+6.5%/+5.7% —
   shape intact, saturation re-confirmed at 3.3%); R1=4.5 moves the floor's
   value (−5.4e40) but not its existence. Spot-check scope only; a full
   certified curve would need the offset/continuum treatment.

**Consequence:** the next lever for route (i) is the EQUATION OF STATE —
constant density is what saturates; whether pressure-profile freedom moves
the floor is exactly the question BM's program needs answered. Queued
behind D2 (bigger lift: TOVconstDensity replacement).

D1 (QI objective) shipped earlier today; D2 (QI-weighted searches)
launching now.
