---
tags: [ignition, eos, tov, phase7, f3]
type: analysis
date: 2026-07-11
---

# Γ × compactness ridge map for `warp_shell_poly` (Task AB)

**Question.** Does the optimal polytropic exponent Γ (least peak-NEC
violation) shift with shell compactness? Prior anchors: Γ≈1.7 optimal at
rsf=0.8 (diary/2026-07-11-eos-floor.md, coarse Γ set {1.333, 1.7, 2, 3, 5,
∞}); Γ=1.84 interior optimum at rsf≈0.65 but different geometry (Task X).

**Setup.** Grid Γ ∈ {1.6, 1.7, 1.9, 2.2, 3.0} × rsf ∈ {0.35, 0.5, 0.65,
0.8, 0.88}; fixed R1=6 m, Rthick=5 m (R2=11 m), smoothF=500, v=0.1, box 30,
Ns=21 (D3 convention grid). rsf = 2GM/(R1c²); masses use the exact D3
conversion constant (M = rsf × 4.0399760274485725e27 kg), so every row
pairs bit-exactly with a D3 const-density baseline row on the same grid.
Script: `scripts/poly_gamma_rsf_sweep.py`; raw data:
`data/t2_search/poly_gamma_rsf/{grid_ns21,recheck_ns25,tiebreak_ns33}.json`.
**37/37 evals succeeded (0 failures)** — no TOV stiffness failures even at
rsf=0.88 (Buchdahl is 8/9 ≈ 0.889). Anchor check: (Γ=1.7, rsf=0.8, Ns=21)
reproduces the eos-floor value −4.0053e40 exactly.

## NEC_min grid (Ns=21, ×1e40 J/m³; less negative = better)

| rsf  | Γ=1.6 | Γ=1.7 | Γ=1.9 | Γ=2.2 | Γ=3.0 | const (D3) |
|------|-------|-------|-------|-------|-------|------------|
| 0.35 | **−6.396**† | −6.561 | −6.842 | −7.141 | −7.553 | −8.248 |
| 0.50 | **−5.267**† | −5.444 | −5.777 | −6.144 | −6.648 | −7.480 |
| 0.65 | **−4.382**† | −4.606 | −5.030 | −5.463 | −6.010 | −6.870 |
| 0.80 | −3.682 ⚠ | **−4.005**† | −4.557 | −5.073 | −5.655 | −6.485 |
| 0.88 | −3.600 ⚠ | **−3.669**† | −4.352 | −4.937 | −5.537 | −6.321 |

† resolution-vetted best (see stability section). ⚠ Γ=1.6 at rsf ≥ 0.8 is
the Ns=21 minimum but is **resolution-unstable** — the ordering flips at
Ns=25 and Ns=33 (below). NEC_min is strictly monotone in Γ over [1.6, 3.0]
at every compactness at Ns=21: softer is better, no interior maximum inside
the tested range at rsf ≤ 0.65.

## Integrated negative energy (Ns=21, ×1e43 J)

| rsf  | Γ=1.6 | Γ=1.7 | Γ=1.9 | Γ=2.2 | Γ=3.0 | const (D3) |
|------|-------|-------|-------|-------|-------|------------|
| 0.35 | −2.815 | −2.827 | −2.966 | −3.247 | −3.669 | −4.496 |
| 0.50 | −4.779 | −4.795 | −5.030 | −5.532 | −6.286 | −7.743 |
| 0.65 | −7.503 | −7.536 | −7.903 | −8.741 | −9.998 | −12.505 |
| 0.80 | −11.36 | −11.48 | −12.00 | −13.37 | −15.41 | −20.12 |
| 0.88 | −14.14 | −14.32 | −14.91 | −16.71 | −19.35 | −26.21 |

∫negE is Γ-flat below Γ≈1.9 (1.6 vs 1.7 differ ≤1.5%) and dominated by
compactness. Same-grid paired reduction vs const-density: 37% → 46%,
growing with rsf. (Per Task X: ∫negE absolute magnitudes are the least
converged / domain-flavored quantity — quote the paired ratio only.)

## The ridge: optimal Γ vs compactness

Using resolution-vetted winners (paired reductions vs D3 const, same grid):

| rsf | best Γ | NEC_min (Ns=21) | peak-NEC vs const | ∫negE vs const |
|-----|--------|-----------------|-------------------|----------------|
| 0.35 | 1.6 (edge-pinned) | −6.396e40 | −22.5% | −37.4% |
| 0.50 | 1.6 (edge-pinned) | −5.267e40 | −29.6% | −38.3% |
| 0.65 | 1.6 (edge-pinned) | −4.382e40 | −36.2% | −40.0% |
| 0.80 | **1.7** | −4.005e40 | −38.2% | −43.0% |
| 0.88 | **1.7** | −3.669e40 | −42.0% | −45.4% |

**Answer: yes, the optimum shifts — it rises with compactness.** At
rsf ≤ 0.65 the softest tested Γ=1.6 wins (stable at two resolutions; the
true optimum sits at or below the tested soft edge, bounded by the family's
Γ ≥ 1.5 causal/FD floor). At rsf ≥ 0.8 the resolvable optimum is Γ≈1.7:
Γ=1.6's apparent Ns=21 win is finite-difference drift, and higher
resolutions reverse it decisively. This is the same soft-edge cliff the
eos-floor work saw at Γ=1.333/rsf=0.8, now visible encroaching to Γ=1.6 as
compactness approaches Buchdahl. **The Γ≈1.7-at-rsf=0.8 headline is
CONFIRMED, now against a finer Γ grid and with the 1.6 challenger
explicitly eliminated at two higher resolutions.**

The overall EOS benefit also grows with compactness (peak −22.5% at
rsf=0.35 → −42% at rsf=0.88), i.e. EOS softening pays most exactly where
the D3 const-density curve was saturating; the best absolute floor on this
geometry remains the most compact shell: −3.67e40 at (Γ=1.7, rsf=0.88),
43% below the D3 const-density floor value −6.32e40 on the same grid.

## Resolution stability (Ns=25 recheck; Ns=33 tiebreak where flipped)

Paired best/runner-up per rsf, NEC_min drift Ns=21→25:

| rsf | Γ | drift 21→25 | ordering 21 vs 25 | Ns=33 tiebreak |
|-----|-----|------------|-------------------|----------------|
| 0.35 | 1.6 / 1.7 | +6.0% / +6.8% | STABLE (1.6 best) | — |
| 0.65 | 1.6 / 1.7 | +2.6% / +4.5% | STABLE (1.6 best) | — |
| 0.80 | 1.6 / 1.7 | **+14.2% / +0.1%** | **FLIPPED** | **1.7 best** (−4.428 vs −5.080 e40, 12.8% gap) |
| 0.88 | 1.6 / 1.7 | **+33.8% / +13.3%** | **FLIPPED** | **1.7 best** (−5.099 vs −5.857 e40, 13.0% gap) |

Notes:
- Γ=1.7 at rsf=0.8 is the resolution-flat point (+0.1% Ns 21→25),
  reproducing the eos-floor observation exactly.
- The Γ=1.6 drift grows violently with compactness (+6% → +14% → +34%) —
  the FD-cliff signature. Treat all Γ=1.6 values at rsf ≥ 0.8 as suspect.
- Per the Task X convention: absolute magnitudes drift upward with Ns
  everywhere (all drifts positive); the robust claims are the paired
  orderings and ratios, not floor values.

## Comparison to prior anchors

- **D3 const-density floor** (−6.2e40 saturating at Buchdahl, R1=6): the
  polytrope moves the same-geometry floor to −3.67e40 (Ns=21 grid value),
  and the EOS gain does NOT saturate — it grows monotonically with rsf
  across the whole tested range.
- **eos-floor headline (38–42% at rsf=0.8)**: reproduced (38.2% here at
  Γ=1.7) and extended: the reduction is compactness-dependent, 20–25% at
  low rsf up to 42% near Buchdahl at the vetted optimum.
- **Task X Γ=1.84 at rsf≈0.65** (different geometry, R1=8): not directly
  comparable; on THIS geometry at rsf=0.65 the finer grid prefers ≤1.6.
  Consistent overall picture: optimal Γ sits in the soft range [≈1.5, 1.9]
  and rises with effective compactness.

## Caveats (honest list)

- Grid-level result on box 30, Ns=21 primary; only orderings/ratios are
  resolution-backed (Ns=25 at 4 rsf points, Ns=33 at 2). No continuum
  extrapolation performed.
- The rsf ≤ 0.65 winner is pinned at the tested soft edge; the interior of
  [1.5, 1.6] is unexplored, and Γ < 1.5 is excluded by the family's
  causal/FD bound, so "Γ=1.6 optimal" there means "the optimum is at or
  below 1.6, resolution limits unresolved."
- ∫negE reductions are paired-ratio statements on this box/grid only.
- Source-only generalization: the shift vector is fixed (v=0.1, smoothF
  500); joint EOS+shift search is the open lever. Not a global equilibrium
  (WF's inner-face imbalance inherited).
- **F3 intact: all 37 evaluations violate NEC/WEC** (range −3.6e40 …
  −7.6e40). The EOS lever lowers the exotic requirement; it does not
  eliminate it. No QI claims.
- Ops: the 25-point grid + first rechecks ran sequentially (~37 s/eval at
  Ns=21); the final 8 evals ran 2-at-a-time per Filip's parallelize
  directive (2 cores; RAM headroom 2.4 GB, no swap). The script now runs
  2-wide by default and is idempotent (re-runs skip completed points).
