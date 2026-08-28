---
tags: [diary, t1, t2, casimir, stress-tensor, warp, eos, n8, f3]
type: diary
date: 2026-08-29
---

# 2026-08-29 — P1: the N8 stack's T_μν, and a ceiling that says the shape axis is done

Task was, on its face, an extraction job: pull ρ, p_∥, p_z, η and ρ+p_z out of
the N8 stack on the record path, put them next to the flat Ir pair, and rule
closer-or-farther against the Alcubierre demand. The extraction turned out to
be a reproduction — P1 Test 1 (commit `30cab5e`) had already computed and
committed every component, and its gate battery re-derives the Q-18 rows to
dev 0.00e+00. So the interesting work was elsewhere, and it found two things.

## 1. The published comparison was not apples-to-apples

P1 §4.1 quotes the **flat pair gap-attributed** (ρ = E/s) against the **N8
stack per cell** (ρ = E_add/(s+t)). Those conventions differ by s/(s+t) =
0.5738 applied to ρ but *not* to p_z. P1 flagged the η consequence as caveat
C2 — "w_z,cell > 3 is a convention artefact" — but the **shape-overlap headline
inherits the same artefact and was not flagged**.

Matched (gap-attributed both sides), against the thin wall:

| | cos | Δ |
|---|---|---|
| flat Ir pair | 0.859888 | — |
| + stacking (N8 local) | 0.851010 | −0.008878 |
| + SRM & tunneling (N8 RECORD) | 0.862544 | +0.011534 |
| **net physics** | | **+0.002656** |
| + per-cell convention | 0.896376 | +0.033832 |

So the published +0.0365 is **93 % convention, 7 % physics**. Verdict still
**CLOSER**, sign-robust across all three walls (+0.0027 / +0.0031 / +0.0030),
but it is 0.34° of angle, and stacking is not what does it — **tunneling is**.
Stacking pushes η from 2.05 up to 2.37; N3b suppression pulls it back to 1.93.
If the tunneling model ever weakens, the verdict flips sign. That marginal.

## 2. A closed-form ceiling, which is the actual result

A vacuum-gap Casimir tensor is traceless. With ρ < 0 that forces
w_∥ = (1−η)/2 — a **one-parameter family**. Against the ideal thin wall
(−1, 3, 1, −1) the inner product is `1 + 3η + w_∥(1) + w_∥(−1)` and **w_∥
cancels identically**: the wall's two non-dominant stresses are +1 and −1 and
the Casimir in-plane pressure is isotropic, so p_∥ contributes nothing to the
alignment while still costing norm. Maximising over η:

**η\* = 5/3, w_∥\* = −1/3, cos θ_max = √3/2 = 0.8660254 exactly, θ = 30.00°,
least-squares residual floor exactly 1/2.**

No vacuum-gap Casimir configuration — any material, any gap, any geometry —
can ever remove more than **half** of an idealised thin Alcubierre wall. The
N8 record cell already sits at **99.66 %** of that ceiling, the flat pair at
99.35 %. The shape axis is **saturated**: total remaining prize is 0.34 % of a
cosine against a 32.27-order magnitude gap.

Two corollaries I did not expect:

* **η = 3 is not the target — η = 5/3 is.** Ideal PEC reaches only cos 0.8326,
  **worse than every real dispersive row**. The textbook-perfect mirror is the
  worst-shaped one; real metals at sub-nm gaps sit in the vdW→retarded
  crossover at η ≈ 1.9–2.4, nearer the optimum by accident.
* **Momentum binds, not trace.** Against the realistic gen_alc wall the
  traceless ceiling collapses to cos 0.4007 (residual floor 91.6 %) *with*
  momentum vs 0.8188 without. O3, not O1, is what actually stops this.

## 3. Why the per-cell rows beat a provable ceiling (they don't)

Best self-diagnosis of the day: the per-cell rows come out at **103.6 %** and
**102.4 %** of cos_max. A traceless source cannot exceed √3/2, so anything
that does has borrowed trace from the bookkeeping — and indeed the per-cell
trace/ρ is +1.4328 (record) and +1.7614 (local) instead of 0. The wall *wants*
trace 2ρ, so a fake positive trace looks exactly like the missing ingredient.

It isn't the films' trace either. Ir rest energy diluted over the cell is
8.65e20 J/m³ = **13.77 orders** above |ρ_cell| — the real matter would swamp
the whole budget with the wrong sign. The per-cell trace corresponds to
neither the vacuum (0) nor the matter (10^13.8). Gate N2b pins it.

## Lesson worth keeping

**A caveat that is written down but not propagated into the headline number is
still a bug.** P1 correctly flagged the per-cell convention as an artefact in
its C2 and then quoted a comparative overlap that inherits it — and the
inherited part was 93 % of the effect. Same species as the "documented trap
that still catches the next person is a missing guard" lesson from P2. The
guard here is gate N6: every physical row is *asserted* ≤ ceiling, so any
future row that breaks the bound announces itself as a convention error instead
of looking like a win.

## Housekeeping

* Script `scripts/t1_p1_n8_shape.py` — 6 gate groups PASS (~25 s), imports the
  committed P1 engine, adds no new physics.
* Artifact `data/artifacts/p1/tmunu_n8_shape.json` — **new path**; the
  committed `tmunu_eos.json` verified byte-unchanged (the Q-39 argparse trap
  did not fire this time).
* Report `data/research/agent_reports/theorist/2026-08-29-p1-t_mu_nu-n8-stack.md`.
* Fast suite 109 passed, 3 deselected. Central 12.64 / buildable 15.24
  untouched. F1–F4 clean; F3 exercised as gates N6 (ceiling) and the
  0.9131 ≤ 1 suppression check. No frozen doc edited, no P1 conclusion
  overturned — one comparative number resized and attributed.
* `diary/_index.md` is dirty/owned by another session; line added to the
  working tree, not staged (T1-26 precedent).
