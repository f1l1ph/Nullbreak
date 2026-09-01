---
tags: [diary, t2, demand, qi, soliton, q104]
date: 2026-09-01
---

# 2026-09-01 — Q-104: what the positive-energy soliton papers actually say

The brief asked for published numerical T_μν peaks of positive-energy
solitons (Lentz 2021, Bobrick–Martire 2021, arXiv 2023–2025), a QI test at
τ = R/c, and a comparison to the N8 floor. Before dispatching I checked the
record: Q-18, P1 Test 2 and Q-77 had already ledgered every *on-disk* family
(1e39–1e41 J/m³, 70–76 orders above QI), but Q-77 §4 explicitly left the
papers' own numbers off the table. So this was a real gap, not a fifth
re-run — dispatched to the Opus physicist.

Result: six rows, |T₀₀|max = 6.8e35 … 2.9e43 J/m³. The uncomfortable
finding is methodological — **no paper prints a peak T₀₀**. Everything is a
figure-axis read or derived from quoted mass/radius/wall; the only directly
quoted density is Fell–Heisenberg's 3.2e26 kg/m³. Bobrick–Martire has no
numeric example of its own Class-I shell, and its single illustration is
nine orders self-inconsistent (reported with both repairs, not dropped).

Physics: positive-energy rows have no Ford–Roman-bounded demand at all — the
QI bounds negative energy. Testing a positive peak against a negative-energy
ceiling would be F3-adjacent, so the report prints |ρ_QI| only as a scale
and gives a real violation ratio only for the Alcubierre control (73 orders,
inside Q-77's frozen band — a free external check on the machinery). The
branch's honest currency is nuclear density: 10²²–10²⁶ kg/m³ is a 5.3–9.1
order equation-of-state wall. It swaps the ~70-order QI wall for a smaller
one; it does not remove it.

New and worth keeping: Fuchs et al.'s double-precision floor (1e34 J/m³) is
66 orders above their QI ceiling, so no Warp Factory-class computation can
certify QI compliance — only classical energy conditions. A zero-violation
claim needs an analytic positivity argument, not a finer grid.

Falsifier (≤ 1e12 J/m³) does not fire; nearest miss +23.8 orders. P1 stays
SPENT. Frozen numbers untouched. Commit 3e5eaf3 + bookkeeping.
