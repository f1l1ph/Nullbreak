---
tags: [t1, prereg, casimir, materials, lateral, g-ca, bound]
type: prereg
date: 2026-08-05
status: FROZEN predictions — recommendation: CANCEL the Docker batch (§8)
anchor: docs/t1-envelope-corollary-review.md
script: scripts/t1_lateral_contrast_bounds.py
supersedes: nothing — extends docs/t1-material-levers-plan.md §3 to the lateral case
---

# T1-ML lateral contrast — bound-first design + pre-registration

**Frozen 2026-08-05. Do not edit the predictions in §6 after any run.**
CPU-only analysis; no Docker was used (run-002 still owns the container —
verified at write time: `goofy_shaw` up, no `run-002/summary.json`).

**TL;DR.** Lateral material contrast is **not** a void in the bound
structure — the §3 envelope corollary is *arrangement-agnostic* and caps
every lateral pattern (§2). Both computable physical limits of a lateral
composite (large-period additive, small-period EMT) are evaluated on a
committed script (§3–§4): the additive limit's supremum is the best bulk
material (lateral contrast only dilutes), and the EMT limit — the only
regime where a mixture beats the best bulk, by at most **+5.7% at a 10 nm
gap** — requires a unit cell ≥100× smaller than the 5 nm feature floor
permits. At every SCUFF-meshable gap (25–50 nm) the *rigorous* cap over
bulk Au is ×1.0018–×1.0001 for Au/SiO₂ and the *achievable* estimate for
the full palette is ≤×1.0006, versus a 0.2–8% solver protocol class and a
±8–9% reflection-plane systematic. **The instrument cannot resolve the
effect the experiment would measure. Recommend cancelling the lateral
Docker batch (§8).** Predictions are frozen anyway (§6) in case Filip
overrides.

## 1. Question, and why it was open

The G-CA closest-approach theorem assumes **same material both bodies**
(hypothesis vi), so it caps shape, not composition. T1-28 closed the
*vertical* composition axis by direct computation: the supremum over all
Au/SiO₂ layer schedules is bulk Au itself. The §3 envelope corollary
(independently reviewed, `docs/t1-envelope-corollary-review.md`) caps
palette-composed *pairs* at `|E_flat,env(s_min)|` = 2.7022e-4 J/m² at the
5 nm floor. What no document had addressed: **in-plane (lateral)
patterning**, where Au and Si/SiO₂ sit side by side in the gap plane and
the reflecting surface alternates material along x. Is that inside the
envelope corollary, or a genuine void like μ≠1 was (briefly) feared to be?

## 2. The theorem that binds: the envelope corollary is arrangement-agnostic

**Lateral contrast is inside (B2). It is not a void.** The corollary's
Step-2 domination is `χ_Ω(x,ξ) ≤ χ_env(ξ)·1_H(x)` — *pointwise in space*.
A lateral stripe pattern, a checkerboard, or any 3-D palette arrangement
satisfies it exactly as a vertical stack does: each point of the body is
some palette material (or vacuum, `χ=0`), so its susceptibility is
dominated by the pointwise envelope over the half-space. Steps 4–5 never
reference the arrangement. The review's structural observation transfers
verbatim: hypothesis (vi) is not dropped but *restored* — the comparison
configuration `ε_env | vacuum | ε_env` is homogeneous and symmetric. No
homogenization/EMT step is needed or used, so EMT validity is irrelevant
to the *bound* (the same logic that closed the μ≠1 hatch: the hypotheses
bind the constituents, not the effective medium).

Hence, for **both bodies palette-composed** and `s_min ≥ 5 nm`:

```
|E/A|  ≤  |E_flat,env(s_min)|        (any arrangement, lateral included)
```

with the per-gap ceilings (computed in §E of the script; 5 nm row matches
the review's numbers of record):

| s_min | env{Au,Si,SiO₂} (J/m²) | × vs bulk Au | × vs best bulk | env{Au,SiO₂} × vs Au |
|---|---|---|---|---|
| 5 nm | 2.7022e-4 | 1.3036 | 1.1423 (Si) | 1.0249 |
| 10 nm | 5.8095e-5 | 1.2242 | 1.1750 (Si) | 1.0126 |
| 15 nm | 2.2866e-5 | 1.1702 | 1.1702 (Au) | 1.0065 |
| 25 nm | 6.8410e-6 | 1.1028 | 1.1028 (Au) | 1.0018 |
| 50 nm | 1.2733e-6 | 1.0331 | 1.0331 (Au) | 1.0001 |

Caveats inherited unchanged: the ceiling is **unattainable** (review F2 —
`ε_env` has a corner, not a Stieltjes transform), the pair must be
**palette-composed on both sides** (F1 — do not gate a PEC row against
these), and the ±8–9% reflection-plane systematic applies (plan §5.1).

**Answer to the brief's Stieltjes question:** a lateral composite does
*not* need to reduce to an effective homogeneous plate for the bound to
apply — the bound never homogenizes. Where homogenization *is* valid
(period ≪ gap), the effective response is additionally constrained by the
Wiener bounds, which is what §3C exploits; but that is a sharpening inside
the bound, not the mechanism of the bound.

## 3. CPU brackets (committed: `scripts/t1_lateral_contrast_bounds.py --check`, ~4 min)

All numbers below are from the committed script (PASS at write time),
built on the validated `lifshitz_ref` quadrature; symmetric pairs pin to
`lifshitz_E_per_A` to 1e-12. These are committed, logged numbers — not
[CPU-A] scratchpad class.

**A — large-period (additive) limit, `Λ ≫ d`.** Locally each surface
patch pairs with the patch opposite, so any stripe/checkerboard pattern at
any lateral shift is an area-weighted **convex combination** of the three
pair energies {E_AA, E_BB, E_AB}. Its supremum is the best pure pair.
Cross pairs never beat the better parent (checked at 8 gaps; near the
crossover they legitimately dip below *both* parents — the frequency-
domain winner switches, so this is real physics, not a bug). Ratios to
bulk Au/Au:

| d | Au/Si | Si/Si | Au/SiO₂ | SiO₂/SiO₂ | additive supremum |
|---|---|---|---|---|---|
| 5 nm | 1.0213 | 1.1411 | 0.4637 | 0.2658 | bulk Si, ×1.1411 |
| 10 nm | 0.9816 | 1.0419 | 0.4391 | 0.2312 | bulk Si, ×1.0419 |
| 25 nm | 0.8897 | 0.8526 | 0.3830 | 0.1718 | bulk Au, ×1.0000 |
| 50 nm | 0.7911 | 0.6857 | 0.3289 | 0.1299 | bulk Au, ×1.0000 |

**In the additive regime, lateral contrast strictly dilutes.** The
Si-vs-Au bulk crossover is at **d\* = 12.60 nm** (§B): Si wins below, Au
above. Every meshable gap is on the Au side.

**C — small-period (EMT) limit, `Λ ≪ d`.** The only mechanism by which a
lateral composite could beat the best bulk: a percolating metal fraction
makes the mixture metallic at low ξ while staying nearly Si-like at high
ξ — a realizable approximation to the envelope's corner. Wiener bounds
give `ε_harm ≤ ε_eff ≤ ε_arith` componentwise at each iξ, and `|E|` is
monotone in ε pointwise (Kenneth–Klich Lemma B.1; spot-checked
numerically, §F), so the isotropic arithmetic mixture is a rigorous
**upper bracket** on any homogenized lateral composite, the harmonic the
lower. Maximum over fill fraction:

| d | max arith Au/Si (× vs best bulk) | at f_Au | max arith Au/SiO₂ | max harm (either) |
|---|---|---|---|---|
| 5 nm | **×1.0365** | 0.100 | ×1.0000 (f=1) | ≤1 |
| 10 nm | **×1.0570** | 0.175 | ×1.0000 (f=1) | ≤1 |
| 15 nm | ×1.0469 | 0.300 | ×1.0000 (f=1) | ≤1 |
| 25 nm | ×1.0006 | 0.875 | ×1.0000 (f=1) | ≤1 |
| 50 nm | ×1.0000 | 1.000 | ×1.0000 (f=1) | ≤1 |

So even granting perfect homogenization: **Au/SiO₂ lateral contrast buys
exactly nothing at any gap** (the optimum is always pure Au), and Au/Si
buys at most **+5.7%, peaked near the crossover gap**, collapsing to
+0.06% at 25 nm and +0.00% at 50 nm. The 5 nm arith maximum (2.4519e-4)
sits at 90.7% of the envelope ceiling — consistent, and confirming the
ceiling's corner is not reachable by any fixed-f mixture.

**D — buildability pincer.** Min feature 5 nm ⇒ period `Λ ≥ 10 nm`. EMT
validity for Casimir needs `d ≳ 100·Λ` (Hu et al., *JAP* 134, 093102
(2023)), i.e. `Λ ≤ 0.05–0.5 nm` at d = 5–50 nm — sub-atomic.
**Unreachable at every gap**, and worst exactly where the EMT window pays
(d ≤ 15 nm, where additionally SCUFF-EM cannot mesh the gap at all —
house floor for meshed gaps is 25 nm). This is the same structural
collision that closed the μ≠1 hatch: *the smallest buildable cell is
larger than the gap that would need it.*

## 4. What remains genuinely unmeasured — and why it doesn't merit a container

The intermediate regime `Λ ~ d` (the only buildable one) is covered by
neither limit — only by the §2 ceiling. The open quantity is the
**beyond-additive correlation term**: does a stripe pattern at `Λ/d =
0.2–0.5` sit above or below its additive convex combination? That is a
legitimate, falsifiable question. Its payload, however, is pinned on both
sides at the gaps we can mesh:

- **Au/SiO₂ at 50 nm:** additive value ×0.5650 (duty 0.5, aligned) vs
  rigorous cap ×1.0001 over bulk Au. Any measured value *above bulk Au*
  beyond quadrature noise is a (B2) violation — a solver bug by the F3
  convention, not a result. The pattern cannot win; it can only lose by a
  measurable amount.
- **Au/Si at 25 nm:** the widest legal window at a meshable gap — additive
  ≤ ×1.00, achievable-estimate ≤ ×1.0006 (arith-EMT), rigorous cap
  ×1.1028 (unattainable corner). A positive correlation term would have to
  fill a gap between an unattainable bound and two limits that both say
  ~zero, and any plausible size (percent-level) sits inside the 0.2–8%
  SCUFF-vs-Lifshitz protocol class, under a 10% G8 tolerance, under the
  ±8–9% reflection-plane systematic.

The vertical analogue of this question needed **no** SCUFF row (T1-28
closed it with a TMM recursion); the lateral analogue has no comparably
cheap exact method (a grating problem), but it also has no room left in
which a measurable effect could live.

## 5. Geometry family (for the record, and in case of override)

Specified so the frozen predictions in §6 are well-defined. **Stripes
only** (1-D lattice, house standard); checkerboard is excluded — it needs
a 2-D Brillouin-zone integration (≈ BZI-order× the cost per row) and no
bracket in §3 distinguishes it from stripes at this precision.

**Variant L (flat-flush lateral inlay — the clean test; NEW plumbing).**
Both plates flat, mirror-aligned; each is substrate A with inlaid stripes
of B, flush with the surface, depth `t_in = 20 nm` (≥ 2/κ at these gaps,
so the material below the inlay is invisible). Parameters: period `Λ`,
duty `f` (Au fraction), gap `d`. Constraints: `f·Λ ≥ 5 nm`,
`(1−f)·Λ ≥ 5 nm` ⇒ `Λ ≥ 10 nm`, `f ∈ [5/Λ, 1−5/Λ]` (nm units). Requires
vertical internal material interfaces in `scuffgeo` — a multi-region
topology the repo has never exercised (the T1-ML etched-coating plumbing
has only horizontal interfaces + one corrugated surface). Budget +1–2
sessions of plumbing + G2-class validation before any physics row.

**Variant E (etched coating — existing T1-ML plumbing).** Corrugated
coating over substrate, groove floors exposing substrate: lateral contrast
entangled with height corrugation. Already pre-registered in
`data/t1_surrogate/multilayer-batch-prereg.json` (eta-interval
hypothesis); those frozen intervals stand — this doc does not re-freeze
them. Note the 2026-07-28 failed batch's diagnostic-swallowing bug
(`run_one_layered()` re-raises before reading the container log) **must
be fixed before any retry**, per STATE.

**Rows (Variant L, if overridden into existence)** — mesh tiers ny8+ny16,
`elems_per_r = 4`, G8 tolerance 10%, GL-8 ξ with MIN-GAP rule, CC BZI,
flats first so a QC failure aborts cheaply:

| row | d | pattern | Λ | f_Au | why |
|---|---|---|---|---|---|
| R1/R2 | 25, 50 nm | flat bulk Au / bulk Si | — | — | P4 QC anchors |
| R3 | 25 nm | Au/Si stripes | 10 nm | 0.5 | deepest buildable sub-gap ratio, Λ/d = 0.4 |
| R4 | 25 nm | Au/Si stripes | 10 nm | 0.9 | arith-EMT optimum duty (f = 0.875 → nearest legal 0.9) |
| R5 | 50 nm | Au/Si stripes | 25 nm | 0.5 | Λ-dependence of the correlation term |
| R6 | 50 nm | Au/SiO₂ stripes | 25 nm | 0.5 | the theorem-gate row (cap ×1.0001) |

Mesh-risk note: a 5 nm stripe at ny16 within the 720-panel cap is
untested; treat a panel-budget failure like T1-24's corner pathology
(record, don't force).

## 6. Frozen predictions

Baselines: `E_flat,Au` = 6.2034e-6 (25 nm), 1.2325e-6 J/m² (50 nm)
(Lifshitz; operationally, the measured SCUFF flat-Au companions). All
ratios are |E/A| vs same-gap flat bulk Au, ny-matched.

| # | prediction | value | falsifier |
|---|---|---|---|
| P1 | **(sign, load-bearing)** every lateral row at 25–50 nm lands **below** its same-gap flat-Au baseline | ratio < 1 | a G8-passing row above baseline by more than the 0.2–8% protocol class **violates (B2)** → solver bug (F3-static convention), not a discovery — the CI gate, not a finding |
| P2 | (sign) beyond-additive correlation term is **positive**: measured ratio ≥ additive convex combination | R5: measured ∈ [0.843, 1.00] vs additive 0.843; R6: ∈ [0.565, 0.68] vs additive 0.565 | measured below additive by > protocol class → correlation term is screening-type (negative); informative either way, bounded either way |
| P3 | R3 (Au/Si, 25 nm, duty 0.5) | ratio ∈ [0.87, 1.00] (additive 0.921 ± correlation) | > 1.00 → correlation term exceeds the arith-EMT achievable estimate; > 1.1028 → (B2) violation, bug |
| P4 | QC: flat companions vs `lifshitz_ref` | within the 0.2–8% protocol class | outside → material path wrong; **abort before patterned rows** |
| P5 | G8: ny8 → ny16 dev | < 10% on every patterned row | ≥ 10% → mesh-soft, magnitudes quarantined (sweep-004 precedent) |

## 7. Cost and CI gate

Estimated Docker cost if run: 6 rows × 2 tiers ≈ **14–20 eval-hours**
(patterned dielectric rows are multi-region: expect the ~2× dielectric
penalty over PEC plus region overhead), **plus** the Variant-L plumbing
build and its G2-class validation (~3–4 eval-hours more). Total ≈ 1
container-day — comparable to T1-26 + the §6b Si batch *combined*, for a
bounded ≤percent-level payload.

**CI gate (standing, CPU-only, whether or not the batch ever runs):**
`python scripts/t1_lateral_contrast_bounds.py --check` (~4 min) — pins,
cross-pair upper inequality, mixture-vs-envelope ceilings, envelope ≥
best-bulk, χ-monotonicity. Any measured lateral row must additionally
satisfy `|E/A| ≤ |E_flat,env_pair(s_min)| × 1.10` (G8-class tolerance),
with `env_pair` the envelope of the *materials actually present in that
pair* — the lateral analogue of the G-CA gate. Not wired into the test
suite by this task (no test-config change); flagged for the next foundry
test-config edit, same as the envelope review's F5.

## 8. Recommendation: CANCEL the lateral-contrast Docker batch

Closing a question is progress, and this one closes on CPU:

1. **Bounded, not a void** — the envelope corollary covers every lateral
   arrangement (§2); ceilings ×1.0001–1.10 over bulk Au at meshable gaps.
2. **Both physical limits say "stop diluting"** — additive supremum is the
   best bulk (§3A); the EMT window peaks at +5.7% at an unmeshable gap and
   needs a sub-atomic unit cell (§3C–D).
3. **Unresolvable payload** — the only open quantity (intermediate-Λ
   correlation term) is smaller at meshable gaps than the protocol class,
   the G8 tolerance, and the reflection-plane systematic (§4).

Consequences: the T1-ML *retry* should be descoped to the 3-row flat-stack
G2-ML plumbing-validation subset **only if** multi-region plumbing is
needed for some future purpose (none currently queued) — and only after
the diagnostic-swallowing bug fix; the corrugated lateral rows and the
Variant-L build are cancelled. `docs/t1-material-levers-plan.md` §3's
"remains valuable as … the lateral-contrast physics test" is hereby
answered rather than contradicted: the test was run, on CPU, and came back
negative-to-unresolvable (supersede-don't-delete: that wording described
the pre-analysis state).

**What would reopen this:** (i) a fab-floor ruling below 5 nm *combined
with* sub-25 nm meshing capability (moves both the window and the
instrument); (ii) a palette extension (e.g. Al — though the mixture
optimum stays at pure metal at every gap Au wins, so the mechanism doesn't
change); (iii) any measured (B2) violation elsewhere (which would be a bug
hunt first, per F3). Absent those, lateral contrast joins vertical
multilayers: **closed — the supremum over palette compositions at
buildable, meshable scales is the best bulk material.**

## Sources

- `docs/t1-envelope-corollary-review.md` — (B2), F1–F5; Steps 2/4/5.
- `data/research/agent_reports/theorist/2026-08-02_report.md` §1.3 — G-CA
  hypotheses; Kenneth & Klich, *PRB* 78, 014103 (2008), Lemma B.1.
- `docs/t1-material-levers-plan.md` §3, §5.1, §6b — vertical closure
  (T1-28), reflection-plane systematic, Si lever.
- Hu, Wu, Ge & Huang, *J. Appl. Phys.* 134, 093102 (2023) — EMT validity
  for Casimir needs gap ≳ 100× unit cell.
- Wiener bounds: e.g. Milton, *The Theory of Composites*, §1 (elementary
  arithmetic/harmonic bounds on two-phase effective tensors).
- `scripts/t1_lateral_contrast_bounds.py` (this task, committed, --check
  PASS); `scripts/lifshitz_ref.py`; `scripts/lifshitz_multilayer.py`;
  `scripts/run_multilayer_batch.py` (Variant E plumbing + its prereg).
