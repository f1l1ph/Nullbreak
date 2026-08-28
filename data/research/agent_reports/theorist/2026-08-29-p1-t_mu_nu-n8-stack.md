---
tags: [theorist, t1, t2, casimir, stress-tensor, warp, eos, n8, f3]
type: analysis
date: 2026-08-29
status: complete
supersedes: none
related: 2026-08-29-p1-test1-tmuv.md
---

# P1 — the N8 stack's full stress tensor T_μν, and whether its *shape* is closer to the Alcubierre demand than a flat Ir pair

**Task.** Extract ρ, p_∥, p_z, η and ρ+p_z for the **N8 stack on the record
path (SRM + tunneling)**, compare component-by-component to the **flat Ir pair
baseline**, and rule whether the stack's equation-of-state *structure* is
closer to or farther from the Alcubierre stress-energy demand.

**One-line verdict.** **CLOSER — but by 0.0027 in cosine (0.34°), not by the
0.036 the P1 headline implies, and only because of tunneling, not stacking.**
Comparing like with like (gap-attributed on both sides), the N8 record cell
moves the shape overlap with a thin Alcubierre wall from **cos 0.859888 →
0.862544**. **93 % of the previously published +0.0365 improvement is the
per-cell bookkeeping convention (P1 caveat C2), not physics.** And the residual
7 % is itself decomposable: **stacking makes the shape WORSE (−0.0089); the
SRM + tunneling record path makes it better (+0.0115)**; the net is a small
positive wash.

**The reason there is nothing left to win: a new closed-form ceiling.** Any
*traceless* stress tensor — which is to say **any** vacuum-gap Casimir tensor,
any material, any gap, any geometry — has a maximum possible shape overlap with
the thin-wall Alcubierre EOS of exactly

$$\cos\theta_{\max} = \frac{\sqrt3}{2} = 0.8660\quad(\theta = 30.00^\circ),
\qquad\text{at }\ \eta = \tfrac53,\ \ w_\parallel = -\tfrac13,$$

with a least-squares residual floor of **exactly 50 % of ‖T_warp‖**. The N8
record cell already sits at **99.66 % of that ceiling** and the flat Ir pair at
**99.35 %**. **Casimir shape optimisation is saturated**: the entire remaining
headroom on this axis is 0.34 % of a cosine, worth 0.4 percentage points of
residual. Against a *realistic* momentum-carrying wall the ceiling collapses to
**cos 0.4007** (residual floor 91.6 %) and the record cell reaches **97.4 %**
of *that*.

**F1–F4 clean.** Static T = 0 equilibrium supply; classical Einstein-tensor
demand; the ceiling is an upper **bound** on a shape match, never a source of
energy; no QI claim attaches to any number here. F3 is exercised as a *designed
gate*: N6 asserts every physical (traceless) row sits **below** the ceiling, and
the rows that *exceed* it are flagged as convention artefacts rather than
reported as gains (§4.3).

---

## 0. Verify-briefs — what the dispatch assumed, and what the record says

Per the standing practice of cross-checking relayed instructions against the
frozen record before executing:

1. **The dispatch asked me to "extract" the components as if they had to be
   computed fresh. They exist.** `data/artifacts/p1/tmunu_eos.json` (commit
   `30cab5e`, P1 Test 1, 2026-08-29) already carries every requested component
   for both objects, and `scripts/t1_p1_tmunu_eos.py --check` re-derives the
   committed Q-18 rows to **dev 0.00e+00**. I re-ran the full battery (11 gate
   groups, PASS) and reproduce every number below; the extraction is therefore
   a **reproduction**, and I have spent the new work on the part that turned
   out to be actually load-bearing — the convention audit and the ceiling.

2. **"N8 stack" is a 1-D planar Ir-film/vacuum multilayer, not a corrugated
   design.** (Restating P1 §0.2 because it is easy to re-conflate: the
   corrugated objects in this repo are the 50 nm SCUFF designs, ~9 orders
   shallower.) "Ir" = **iridium**.

3. **The comparison the dispatch asks for was, as published, not
   apples-to-apples.** P1's §4.1 table quotes the flat pair in the
   **gap-attributed** convention (ρ = E/s) and the N8 stack **per cell**
   (ρ = E_add/(s+t)). Those two conventions differ by the factor s/(s+t) =
   0.5738 applied to ρ but **not** to p_z. P1 flagged the consequence for η as
   caveat C2 ("w_z,cell > 3 is a convention artefact") but the **shape-overlap
   headline inherits the same artefact and was not flagged**. Correcting it is
   the main quantitative result of this report (§4).

Nothing below edits a frozen number. Central **12.64** / buildable **15.24**
untouched; `data/artifacts/p1/tmunu_eos.json` reproduced, not modified
(verified by `git status` — the Q-39 argparse trap did not fire; the new
artifact is written to a distinct path).

---

## 1. Method

All supply and demand machinery is **imported** from the committed
`scripts/t1_p1_tmunu_eos.py`; this report adds no new physics engine. The new
module `scripts/t1_p1_n8_shape.py` contributes (a) the convention-matched
tables, (b) the traceless ceiling, and (c) a 6-group gate battery that pins
both against the upstream record.

Conventions, restated because they are load-bearing:

* **p_z = T_zz in the gap = −dE/ds** — exact, convention-free, and constant
  across the gap *and through the films* (static equilibrium, ∂_z T_zz = 0).
* **ρ̄ = E/s** — a **gap-attributed** mean density, not a local field value
  (exact only for PEC; caveat C1 of P1 carries over verbatim).
* **p_∥ = (ρ̄ − p_z)/2** — forced by tracelessness of the free EM field in the
  vacuum gap.
* **Per-cell** — ρ_cell = E_add/(s+t), p_z unchanged, p_∥,cell = p_∥,gap·s/(s+t).
* **record path** = N3 SRM/nonlocal reflection-plane shift + N3b worst-variant
  QCM tunneling, both re-evaluated at the displaced gap. This is the path that
  produces the certified floor u\* = 1.4559003 × 10⁷ J/m³ = 12.636 orders.
* Sign convention: **ρ < 0 is negative energy; p < 0 is tension, p > 0 is
  compression.**

Geometry of record: s = 0.700 nm, t\* = 0.5200 nm, period 1.220 nm, iridium,
static T = 0.

---

## 2. (a) The N8 stack's pressure breakdown

### 2.1 Full stress tensor, all rows (J/m³)

| config | convention | ρ | p_∥ | p_z | η = p_z/ρ | w_∥ = p_∥/ρ | ρ+p_z | ρ+p_∥ | trace |
|---|---|---|---|---|---|---|---|---|---|
| **flat Ir pair** | gap (= cell) | −3.96786e7 | +2.08059e7 | −8.12904e7 | **2.0487** | −0.5244 | −1.20969e8 | −1.88727e7 | **0.0** |
| N8 local | gap-attributed | −2.77893e7 | +1.90507e7 | −6.58906e7 | 2.3711 | −0.6855 | −9.36798e7 | −8.73859e6 | **0.0** |
| N8 local | per cell | −1.59447e7 | +1.09307e7 | −6.58906e7 | 4.1325 | −0.6855 | −8.18352e7 | −5.01394e6 | −2.81e7 |
| **N8 RECORD** | **gap-attributed** | **−2.53743e7** | **+1.17839e7** | **−4.89420e7** | **1.9288** | **−0.4644** | **−7.43162e7** | **−1.35904e7** | **0.0** |
| **N8 RECORD** | **per cell** | **−1.45590e7** | **+6.76123e6** | **−4.89420e7** | 3.3616 | −0.4644 | **−6.35010e7** | **−7.79777e6** | −2.09e7 |

The per-cell record ρ is **−u\*** by construction: |ρ_cell| = 1.4559e7 J/m³ =
1.6198e−10 kg/m³ = **12.636 orders** below the 700 kg/m³ ship target
(gate N1, dev 6.6e−8).

### 2.2 What the pressure breakdown says

* **p_∥ and p_z have opposite signs, and this is forced, not incidental.**
  Tracelessness (−ρ + 2p_∥ + p_z = 0) with ρ < 0 and p_z < 0 **requires**
  p_∥ > 0. The gap is under **tension along the plate normal** (p_z < 0) and
  **compression in-plane** (p_∥ > 0). There is no material choice and no
  geometry that changes this while the gap is vacuum.
* **The anisotropy is large and it is not PEC's.** η = 2.0487 (pair) → 2.3711
  (stack, local) → **1.9288 (stack, record)**, against PEC's exact 3. The stack
  *raises* η (neighbouring gaps stiffen the s-dependence); the record path's
  tunneling suppression *lowers* it below the pair, because suppression grows
  as the gap shrinks and therefore flattens d|E|/ds.
* **|p_z| exceeds |ρ| by a factor of ~2 in every row.** The normal stress, not
  the energy density, is where the Casimir vacuum does its work: |ρ+p_z| =
  (1+η)|ρ| = 2.93 × |ρ| for the record gap vs |ρ+p_∥| = 0.54 × |ρ|.
* **Both NEC combinations are violated** in every row (ρ+p_z and ρ+p_∥ both
  < 0). Expected and not a claim: this is exactly what a Casimir gap is.
* **The one exactly-zero entry is the whole story of §4.** Every
  gap-attributed row has trace **identically 0.0** (gate N2, residual
  0.00e+00). The per-cell rows do not, and §4.3 shows that is where the
  published shape improvement came from.

### 2.3 Record path vs local path — a trade the repo had not recorded

The SRM + tunneling record path costs **|E_add| ratio 0.9131** (a −0.0395-order
debit in magnitude) and simultaneously moves η from 2.3711 → 1.9288, i.e.
**toward** the shape optimum derived in §3. So on the N8 stack the two figures
of merit pull in opposite directions:

| | magnitude | shape (cos vs thin wall) |
|---|---|---|
| N8 local (gap) | 1.0000 (ref) | 0.851010 |
| N8 record (gap) | 0.9131 | **0.862544** |

This is a **factor-level trade, not an orders-level one**, and it is reported
here as structure, not as a lever: 0.0115 of cosine is not worth 0.04 orders of
depth, and neither is worth anything against 32 orders.

---

## 3. The demand, and a closed-form ceiling on any traceless supply

### 3.1 Demand (reproduced from P1, gate-checked)

| wall | ρ (J/m³) | w₁, w₂, w₃ | T^μ_μ/ρ | \|j\|/\|ρ\| |
|---|---|---|---|---|
| gen_alc best (R = 9.46, σ = 0.953) | −2.7338e39 | +3.0000, +1.4437, −0.5563 | 2.8874 | 4.4369 |
| champion-scale (R = 5, σ = 2.36) | −1.6765e40 | +3.0000, +1.3390, −0.6610 | 2.6780 | 3.3898 |
| thin wall (R = 100, σ = 10) | −3.0101e41 | +3.0000, +1.0040, −0.9960 | 2.0080 | 0.0400 |

Thin-wall limit (gate G8b of P1, converging as 4/(σR)):
**(p₁,p₂,p₃) = (3ρ, ρ, −ρ), T^μ_μ = 2ρ**, with **+3 tension along the direction
of travel**, +1 along the other wall tangent, and **compression (−1) along the
wall normal**.

### 3.2 New: the traceless ceiling

A vacuum-gap Casimir tensor is `diag(ρ, p_∥, p_∥, p_z)` with `−ρ + 2p_∥ + p_z =
0`. In units of |ρ| that is a **one-parameter family**:

$$w_\parallel = \frac{1-\eta}{2},\qquad
v_C = (-1,\ \eta,\ w_\parallel,\ w_\parallel)\ \ \text{(plate normal on axis 1)}.$$

Gate N3 confirms all four physical rows sit on this manifold to ≤ 1.1e−16.
Against the ideal thin wall `v_W = (−1, 3, 1, −1)`, ‖v_W‖ = √12:

$$\langle v_C, v_W\rangle = 1 + 3\eta + w_\parallel(1) + w_\parallel(-1)
= 1 + 3\eta .$$

**w_∥ cancels identically** — the wall's two non-dominant principal stresses
are +1 and −1, and the Casimir in-plane pressure is isotropic, so the in-plane
pressure contributes *nothing* to the alignment while still contributing to the
norm. Hence

$$\cos\theta(\eta) = \frac{1+3\eta}{\sqrt{12}\,\sqrt{\tfrac32 - \eta + \tfrac32\eta^2}},
\qquad \frac{d\cos\theta}{d\eta}=0 \iff \boxed{\eta^\star = \tfrac53},$$

giving **w_∥\* = −1/3**, **cos θ_max = √3/2 = 0.8660254** exactly, **θ = 30.00°**,
and — since the optimal-λ least-squares residual is exactly sin θ — a
**residual floor of exactly 1/2**. Gate N4 pins all four to ≤ 1e−8 (closed form
to 1.3e−16); gate N5 confirms the numerically-differentiated σR = 1000 wall
converges onto it (0.865525 vs 0.866025, 5.8e−4).

**Read plainly: no vacuum-gap Casimir configuration of any material or geometry
can ever remove more than half of an idealised thin Alcubierre wall's stress
tensor, and the best conceivable one is 30° away in shape.**

Two corollaries worth having on record:

* **η = 3 is not the target; η = 5/3 is.** Ideal PEC (η = 3, w_∥ = −1) reaches
  only cos 0.8326 — **worse than every real dispersive row here**. Real metals
  at sub-nm gaps land in the vdW→retarded crossover at η ≈ 1.9–2.4, which is
  *nearer* the optimum than the textbook PEC limit. That is a genuinely
  counter-intuitive and, I think, previously unstated point: **the "ideal"
  Casimir mirror is the worst-shaped one.**
* **With momentum, the ceiling collapses and the trace stops being the binding
  constraint.** For the realistic gen_alc wall the traceless ceiling is
  **cos 0.4007** (residual floor 91.6 %) *with* momentum vs **0.8188** without.
  **Obstruction O3 (momentum), not O1 (trace), is what actually binds** once the
  wall is not idealised.

---

## 4. (b) Closer or farther? — the verdict

### 4.1 Convention-matched overlap (gap-attributed on both sides)

| supply row | vs thin wall | % of ceiling | vs champion-scale | vs gen_alc |
|---|---|---|---|---|
| **flat Ir pair (gap)** | **0.859888** (30.70°) | 99.35 % | 0.477355 | 0.387335 |
| N8 local (gap) | 0.851010 (31.68°) | 98.32 % | 0.468720 | 0.379323 |
| **N8 RECORD (gap)** | **0.862544** (30.40°) | **99.66 %** | **0.480500** | **0.390339** |
| ideal PEC (gap) | 0.832555 (33.64°) | 96.19 % | 0.453499 | 0.365623 |
| *traceless ceiling* | *0.865525* | *100 %* | *0.489496* | *0.400653* |
| N8 record (per cell) | *0.896376* | *103.56 %* ✗ | *0.508660* ✗ | *0.415731* ✗ |
| N8 local (per cell) | *0.886380* | *102.41 %* ✗ | *0.499769* ✗ | *0.407612* ✗ |

✗ = **exceeds a provable ceiling ⇒ not a physical shape** (§4.3).

### 4.2 Verdict

**The N8 stack on the record path is CLOSER to the Alcubierre demand than the
flat Ir pair — robustly in sign across all three wall configurations, and
negligibly in magnitude.**

* Δcos = **+0.002656** vs the thin wall (30.70° → 30.40°, a **0.34°**
  improvement), **+0.003145** vs the champion-scale wall, **+0.003004** vs
  gen_alc. Same sign, same order, three independent walls.
* In residual terms: 51.0 % → **50.6 %** of ‖T_warp‖. The stack removes
  **0.4 percentage points more** of an idealised thin wall than a flat pair
  does. The floor is 50.0 %.
* Framed against the headroom that exists at all: the pair is 0.005636 below
  the ceiling, the record stack 0.002981 — **the stack closes 47 % of the flat
  pair's remaining shape gap**, and the *entire* remaining gap is 0.0030 of a
  cosine.

**Mechanism, decomposed (thin wall, matched convention):**

| step | cos | Δ |
|---|---|---|
| flat Ir pair | 0.859888 | — |
| + stacking (N8 local) | 0.851010 | **−0.008878** (stacking HURTS) |
| + SRM & tunneling (N8 RECORD) | 0.862544 | **+0.011534** (tunneling HELPS) |
| **net physics** | | **+0.002656** |

So the honest sentence is: **"the stack is closer, but stacking is not why —
tunneling is."** Stacking raises η from 2.05 to 2.37, *away* from η\* = 5/3;
the N3b junction suppression pulls it back to 1.93, *past* the pair and toward
the optimum. If a future revision of the tunneling model weakens that
suppression, this verdict flips sign. It is that marginal.

### 4.3 The correction: 93 % of the published improvement is convention

P1 §4.1/§4.3 quotes the pair at cos 0.8599 and the N8 cell at cos 0.8964, a
**+0.0365** improvement. Decomposing:

| contribution | Δcos | share |
|---|---|---|
| physics (pair → N8 record, both gap-attributed) | +0.002656 | **7 %** |
| per-cell bookkeeping convention | +0.033832 | **93 %** |

**Why the convention inflates it, and why that is provably not physics.** The
per-cell tensor divides E_add by (s+t) but leaves p_z alone, so it manufactures
a **spurious trace**: trace/ρ = **+1.4328** (record) and **+1.7614** (local),
against 0 for any vacuum gap. Since the wall *wants* T^μ_μ = 2ρ, a fake
positive trace of 1.43ρ looks like exactly the missing ingredient — and it
lifts the per-cell rows **above the traceless ceiling** (103.6 % and 102.4 % of
cos_max), which is the self-diagnosis: a genuinely traceless source cannot
exceed √3/2, so anything that does has borrowed trace from the bookkeeping.

**And the trace it borrowed is not the one the films actually have.** The Ir
films' rest-energy density diluted over the cell is 22 560 kg/m³ × c² ×
t/(s+t) = 8.65e20 J/m³, which is **13.77 orders above |ρ_cell|** (gate N2b).
The real plate matter would not supply a trace of 1.43ρ; it would supply
+10^13.8 ρ of the wrong sign and swamp the entire negative-energy budget. The
per-cell trace is a bookkeeping intermediate that corresponds to **neither** the
vacuum (0) **nor** the matter (10^13.8) — so it must not be quoted as a shape
gain. This is P1's own "component-not-net" rider, now with a tensor mechanism.

**This does not overturn any P1 conclusion.** All three obstructions stand, the
32.27-order magnitude gap stands, and the qualitative "not orthogonal, but
capped" verdict stands. What changes is the size and attribution of one
comparative number, and the addition of a provable ceiling that shows the axis
is exhausted.

---

## 5. Where this leaves the shape axis

* **Shape is saturated; do not optimise it.** The record cell is at 99.66 % of a
  *provable* ceiling against an idealised wall and 97.43 % against a realistic
  one. The maximum conceivable prize from any further Casimir shape engineering
  is **0.34 % of a cosine**, against a 32.27-order magnitude gap. Any future
  proposal justified as "better tensor match" should be checked against
  √3/2 first.
* **The binding obstruction is momentum, not trace.** Against a realistic wall,
  even a *perfectly* shaped traceless source is capped at cos 0.4007, and the
  best-case residual is 91.6 %. Static Casimir has T^{0i} ≡ 0 identically. This
  is a **negative** result and is stated as one — no thrust is claimed or
  implied (**F2**).
* **The residual stays exotic.** In all pairings the least-squares residual
  after the best Casimir subtraction is NEC-violating (−3.9e41 J/m³ for the N8
  record gap row vs the thin wall). Casimir does not convert the exotic-matter
  problem into a non-exotic remainder — it removes at most half of a stylised
  wall and ~8 % of a realistic one.
* **The strategic reading is unchanged and, if anything, firmer.** The T2 branch
  worth pursuing is the one that tries to *avoid needing* negative energy. This
  report adds a bound rather than a datum: even with unlimited Casimir energy
  density and perfect freedom over material and geometry, the shape match is
  capped at 30° — and the cap is reached already.

---

## 6. Caveats

**C1 — ρ̄ = E/s is an attribution, not a local density.** Inherited verbatim
from P1 §6 C1. Every η, w_∥ and overlap here inherits it. The *verdict* is
robust to it in sign: it needs only sgn(ρ) < 0, sgn(p_z) < 0 and the ordering
η(record) < η(pair), all of which are convention-stable.

**C2 — the verdict is marginal and mechanism-fragile.** Δcos = +0.0027 is the
difference of two ~0.86 numbers. It is robust across three walls and it is
sign-stable, but it rests entirely on the N3b tunneling suppression (§4.2). It
should not be quoted without the mechanism sentence attached.

**C3 — single-point, upper-bound overlaps.** Evaluated at the wall's peak-|ρ|
point, where f″ = 0 and the momentum density is locally minimal. This is the
*most* favourable point for a static source. Inherited from P1 C4; the ceiling
derived here shares the caveat.

**C4 — the ceiling is Alcubierre-specific in its numbers, generic in its
form.** η\* = 5/3 and cos = √3/2 follow from the wall EOS (3, 1, −1). A
different family gives different constants — but the *structure* (tracelessness
reduces Casimir to one shape parameter; the two non-dominant wall stresses
cancel against the isotropic in-plane pressure whenever w₂ + w₃ ≈ 0) recurs
whenever the wall is close to trace-2ρ. **Recompute per family before
generalising** (P1 C5 applies unchanged).

**C5 — demand side is a classical Einstein-tensor source.** Not a quantum
expectation value; reading it as "what a quantum field must supply" is the
standard Pfenning–Ford device and is heuristic. **No QI statement attaches to
any number in this report** (P1 C3).

**C6 — no frozen number edited.** Central 12.64 / buildable 15.24 untouched;
`data/artifacts/p1/tmunu_eos.json` reproduced and verified unmodified; the
demand ledger (31.6–33.2 orders above the floor; 68.5–75.3 above the
Ford–Roman ceiling) restated, not moved.

---

## 7. Reproduce

```
source /home/filip/nullbreak/.venv/bin/activate
python scripts/t1_p1_tmunu_eos.py --check              # upstream, 11 groups, ~9 s
python scripts/t1_p1_n8_shape.py  --check              # this report, 6 groups, ~25 s
python scripts/t1_p1_n8_shape.py  --all --json         # tables + artifact, ~30 s
```

Gate battery (all **PASS**):

* **N1** upstream P1/Q-18 pins through this module (pair ρ̄, p_z, p_∥ to ≤ 7.7e−8;
  u\* dev 6.6e−8; N8 record gap η bit-exact 0.00e+00).
* **N2** tracelessness — all four gap-attributed rows residual **0.00e+00**;
  per-cell rows carry trace/ρ = +1.4328 / +1.7614 (asserted large, i.e. the
  artefact is *required* to be visible, not tolerated).
* **N2b** the per-cell trace is not the films' trace — Ir rest energy over the
  cell is **13.77 orders** above |ρ_cell|.
* **N3** traceless manifold w_∥ = (1−η)/2 for every physical row (≤ 1.1e−16).
* **N4** the ceiling: η\* = 5/3 (6.6e−6), cos_max = √3/2 (7.5e−12), residual
  floor 1/2 (2.2e−11), closed form at η = 5/3 (1.3e−16).
* **N5** numerical σR = 1000 wall converges onto the analytic ceiling (5.8e−4).
* **N6** F3 direction gates — every traceless row **≤ ceiling**; residual ≡
  √(1−cos²) to 4.4e−16; record/local |E_add| = **0.9131 ≤ 1** (no
  |E|-increasing claim anywhere).

Fast suite: **109 passed, 3 deselected** (unchanged from the record).
Artifact: `data/artifacts/p1/tmunu_n8_shape.json` (new path; the committed
`tmunu_eos.json` is byte-unchanged).
Script: `scripts/t1_p1_n8_shape.py`.

---

## 8. F1–F4 audit

* **F1 (vacuum energy extraction)** — nothing extracted. Every supply number is
  a static T = 0 equilibrium energy or stress; u\* is a *bound* energy density.
  The ceiling is an upper **bound on a geometric shape match** and supplies no
  energy of any kind.
* **F2 (reactionless thrust)** — no thrust claim. The momentum discussion is a
  **negative** result (T^{0i} ≡ 0 is why Casimir *fails*, §3.2, §5).
* **F3 (QI-violating results are bugs)** — exercised as designed gates. N6
  requires every physical row to sit **below** the traceless ceiling; the two
  rows that exceed it are **flagged as convention artefacts and excluded from
  the verdict**, not reported as gains. The record path is verified to
  **suppress** |E| relative to the local path (0.9131 ≤ 1). No configuration
  produced a larger |u| than the frozen record. **No QI claim is attached to
  any number here**; had one appeared it would be a bug in this calculation,
  not a discovery.
* **F4 (portal by year)** — no timeline stated or implied.

---

## References

* **L. S. Brown & G. J. Maclay**, Phys. Rev. **184**, 1272 (1969) — the PEC
  Casimir stress tensor ∝ diag(−1,−1,−1,3)/720a⁴: η = 3, traceless.
* **E. M. Lifshitz**, Sov. Phys. JETP **2**, 73 (1956); **Dzyaloshinskii,
  Lifshitz & Pitaevskii**, Adv. Phys. **10**, 165 (1961).
* **M. Alcubierre**, Class. Quantum Grav. **11**, L73 (1994).
* **F. S. N. Lobo & M. Visser**, Class. Quantum Grav. **21**, 5871 (2004),
  gr-qc/0406083 — stress-energy structure of Alcubierre/Natário bubbles.
* **J. Santiago, S. Schuster & M. Visser**, arXiv:2105.03079 — generic warp
  drives violate the NEC.
* **L. H. Ford & T. A. Roman**, Phys. Rev. D **51**, 4277 (1995);
  **M. J. Pfenning & L. H. Ford**, Class. Quantum Grav. **14**, 1743 (1997) —
  the QI ledger this report deliberately does not touch.
* Internal: **P1 Test 1**
  `data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md` and
  `scripts/t1_p1_tmunu_eos.py`; **Q-18**
  `2026-08-27-t2-demand-side.md`, `data/t2_demand/`; **N8**
  `2026-08-06-floor-volumetric.md`, `scripts/t1_floor_volumetric.py`;
  N3b tunneling model; `docs/qi-analysis.md`.

---

*Prepared under the F1–F4 firewall. Every number traces to
`scripts/t1_p1_n8_shape.py` (6 gate groups PASS) over the committed
`scripts/t1_p1_tmunu_eos.py` (11 gate groups PASS), and to the artifact
`data/artifacts/p1/tmunu_n8_shape.json`. CPU-only, no Docker, no SCUFF-EM run.*
