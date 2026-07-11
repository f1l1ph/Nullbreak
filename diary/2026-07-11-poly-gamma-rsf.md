---
tags: [diary, ignition, phase7, eos, tov]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11 (Task AB): Γ × compactness ridge map — optimal Γ RISES toward Buchdahl

25-point grid (Γ ∈ {1.6, 1.7, 1.9, 2.2, 3.0} × rsf ∈ {0.35..0.88}) on the
D3 geometry (R1=6, Rthick=5, v=0.1, box 30, Ns=21), masses bit-paired to
the D3 const-density rows. 37/37 evals ok (0 TOV failures, even at
rsf=0.88 near Buchdahl). Anchor reproduced exactly (Γ=1.7/rsf=0.8 →
−4.0053e40). Doc: docs/poly-gamma-rsf-sweep.md; data:
data/t2_search/poly_gamma_rsf/.

**Ridge:** at Ns=21, Γ=1.6 wins everywhere (NEC monotone in Γ). But the
stability recheck caught it: at rsf ≥ 0.8 the ordering FLIPS at Ns=25 and
the Ns=33 tiebreak confirms — **Γ≈1.7 is the resolvable optimum at high
compactness; Γ=1.6's win there is FD drift** (+14.2%/+33.8% Ns21→25 at
rsf=0.8/0.88 vs +0.1%/+13.3% for Γ=1.7). At rsf ≤ 0.65 the Γ=1.6 win is
resolution-stable (drifts ≤6.8%, ordering holds), optimum pinned at/below
the tested soft edge (family floor Γ≥1.5). So the optimal-Γ ridge rises
from ≲1.6 at low compactness to ≈1.7 at rsf 0.8–0.88 — the soft-edge FD
cliff (eos-floor's Γ=1.333 pathology) encroaches rightward as rsf →
Buchdahl. The Γ≈1.7 headline at rsf=0.8 is CONFIRMED against a finer grid.

**Magnitudes (vetted winners, paired vs D3 const, same grid):** peak-NEC
reduction grows with compactness, −22.5% (rsf=0.35) → −42% (rsf=0.88);
∫negE reduction −37% → −45%. EOS softening pays most exactly where the
const-density curve saturated. Best floor on this geometry: −3.67e40 at
(Γ=1.7, rsf=0.88), 43% below D3's −6.32e40.

**Ops:** grid ran sequentially (~37 s/eval) before Filip's mid-task
parallelize directive arrived; final 8 rechecks ran 2-at-a-time (2 cores,
2.4 GB RAM headroom, no swap) — script now defaults to 2 workers and is
idempotent. Ns=25 recheck at 4 rsf points; automatic Ns=33 tiebreak where
orderings flipped (the rsf=0.8 recheck was added after the 0.88 flip and
proved decisive).

**F3:** all 37 evals violate NEC/WEC (−3.6e40 … −7.6e40). The lever lowers
the exotic requirement, never eliminates it. Caveats: grid-level orderings/
ratios only; [1.5, 1.6) unexplored; ∫negE ratios box-flavored; shift fixed
(joint EOS+shift search remains the open lever).
