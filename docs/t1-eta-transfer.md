---
tags: [foundry, t1, surrogate, analysis]
type: analysis
status: active
date: 2026-07-11
---

# T1 material transfer: the eta-ratio answer (and what the data actually says)

**Question (blueprint 40, lever 1):** does retargeting the surrogate to the
corrugation factor η = E(h)/E(0) — with the exact Lifshitz/PEC flat
reference multiplied back at inference — fix the 42.79% material-transfer
holdout?

**Answer: no — and the question was miscalibrated.** Reproducible numbers
(`scripts/eta_transfer_analysis.py`, artifacts in `data/surrogate/`):

| predictor | holdout median (Si+SiO₂ corrugated, n=8) | max |
|---|---|---|
| MLP, raw log10\|E/A\| target (recorded baseline) | 42.8% (seed 0) — **20–82% over seeds 0–3** | — |
| MLP, η target | 18.6% (seed 0) — **19–140% over seeds 0–7** | — |
| MLP, η target, 8-seed ensemble mean | 33.3% | 77.6% |
| **η copied from matching Au row (model-free floor)** | **2.2%** | **45.2%** |
| **Ridge poly(h/d, log₁₀ λ/d) on Au rows only** | **2.2%** | **46.5%** |

Three findings:

1. **Single-seed MLP holdout numbers are noise.** With 37 training rows, a
   (32,32) MLP's extrapolation error is initialization-dominated for BOTH
   targets. The recorded 42.79% was one draw from a 20–82% distribution;
   the η-target's seed-0 "improvement" to 18.6% was luck (its spread is
   worse). Any future holdout claim must be multi-seed.
2. **η is nearly material-universal — except SiO₂ in the diffraction
   regime.** Copying Au's η to Si costs 0.4–8%; to SiO₂ at λ/d=4 costs
   ≤2.2%; but SiO₂ at λ/d ≤ 1 deviates 15–45%. The physics reading: at
   long corrugation wavelength (PFA-approaching) η is geometry-dominated;
   at short wavelength the diffractive response is material-coupled, and
   the weak dielectric (SiO₂) departs most from the conductor-like Au/Si.
3. **An 8-coefficient ridge fit of log₁₀η on the 17 Au corrugated rows,
   applied to all materials, reaches the universal-η floor** (median 2.2%)
   — 20× better than any MLP variant, deterministic, no seed variance.
   Saved as `data/surrogate/eta_ridge.json`; usage:
   `E/A = 10**predict_log10_eta(coef, h/d, λ/d) × exact_flat_ref(material, gap)`.

**Production guidance (superseded same day — see below):** use ridge-η ×
exact reference. Error band: ~2% median for Au/Si everywhere and SiO₂ at
λ/d ≥ 2; up to ~47% for SiO₂ at λ/d ≤ 1. That regime is the ONLY place
the surrogate is not optimization-grade.

**Binding lever (data, not models):** ~4–6 targeted SCUFF-EM rows — SiO₂
(and 1–2 Si controls) at λ/d ∈ {0.5, 1} × h/d ∈ {0.5, 1.0} — to
characterize the material-coupled diffraction regime. ~10–25 min/row,
background-schedulable. Model/target tweaks cannot beat the universal-η
floor without them.

## Update (2026-07-11, same day): sweep-003 closes the gap

The 9 targeted rows landed (`data/t1_surrogate/sweep-003.jsonl`, 9/9 ok,
`scripts/run_t1_sweep3.py`), Filip's directive. Findings:

1. **Si is conductor-like everywhere tested** — deep-diffraction control
   at λ/d=0.5 deviates from Au's η by only 1.9%/5.3% (h/d 0.5/1.0). The
   universal-η picture holds for strong dielectrics.
2. **SiO₂'s coupling is WORSE than sweep-002 showed:** deviation from Au
   reaches **69.3%** at (λ/d=0.5, h/d=1.0) and is still 19.3% at
   (λ/d=2, h/d=1.0). Universality "turns on" gradually with λ/d, and the
   deviation grows with corrugation height — consistent with the weak
   dielectric's diffractive response coupling to material reflectivity.
   Updated model-free floor over 14 matched points: median 6.3%, max 69.3%.
3. **v2 material-coupled ridge (production model):** pooled fit on all
   31 corrugated rows, 12 features = the 8 geometric terms + 4
   interactions with p = 1 − (ε₀−1)/(ε₀+1) (static reflectivity deficit;
   p=0 for a conductor). **Leave-one-out CV: median 2.2%, max 15.6%**
   (Au 1.1%/15.6%, Si 6.3%/13.0%, SiO₂ 2.8%/13.5%).
   `data/surrogate/eta_ridge.json` now ships v2 (v1 kept inside for
   comparison; under v1 the same LOO puts SiO₂ at median 15.9%, max 65%).

**Surrogate status: optimization-grade across Au/Si/SiO₂ over the full
measured domain** (λ/d ∈ [0.5, 4], h/d ∈ [0.2, 1.0], gaps 50–100 nm),
with a ≤16% worst-case band. Honesty limits: n=31 rows, LOO CV (not an
untouched holdout); extrapolation outside the measured (λ/d, h/d) box is
unvalidated; the material proxy is a static-limit heuristic — a third
material family (e.g. a second weak dielectric) would test it properly.

F3/QC note: nothing anomalous — all energies remain in the
Lifshitz-anchored band; no negative-energy or QI claims are involved here.

## Update (2026-07-12): v3 retrain attempt — gate FAILED, v2 kept

Task T1-03 (`scripts/retrain_eta_v3.py`): retrain on pooled
sweep-002+003+004 corrugated rows, ship v3 only if LOO median ≤ v2's
2.22% AND max ≤ 16% on the expanded domain. **Verdict: no ship.** All
numbers are LOO CV — not an untouched holdout; the only true holdout
evidence remains the pre-registered sweep-004 prediction scores.

**Mesh caveat drives the design.** T1-02's G8 gate failed at h/d=1.6
(η ny16/ny8 = +23.7%; ny16 itself has no ladder point above), so the four
h/d=1.6 rows are mesh-soft targets biased low by an unknown ≳24%. They
are excluded from training — fitting them would bake mesh error into the
model, and no CV number over them means anything. Training pool:
35 rows = 31 (sweeps 2+3) + 4 clean sweep-004 rows (λ/d=0.25 ×
h/d∈{0.5,1.0}; h/d=1.3 × λ/d∈{0.5,1}).

| pool | best form | LOO median | LOO max | gate |
|---|---|---|---|---|
| 35 rows, h/d ≤ 1.3 (canonical) | v2 form (refit) | **2.70%** | **13.68%** | FAIL (median) |
| 40 rows incl. mesh-soft 1.6 (diagnostic) | v2+h³+p·h³ | 3.78% | 36.3% | FAIL |
| 36 rows, ny16-for-ny8 at 1.6 (diagnostic) | v2+h³ | 3.16% | 29.1% | FAIL |

**Cubic features are not justified.** On the trustworthy domain
(h/d ≤ 1.3) every cubic candidate LOSES to the plain v2 form (median
3.1–3.2% vs 2.70%); the h/d=1.3 rows fit the quadratic form at 0.9–4%
LOO. The h/d>1 misfit lives entirely at h/d=1.6, where model error
cannot be separated from the ≳24% mesh error — extending the feature set
against soft targets would be fitting the mesh, not the physics.

**Why the clean pool still fails the median gate:** the new λ/d=0.25
column is genuinely harder — worst LOO row is Au (λ/d=0.25, h/d=1.0) at
13.7%, and shipped-v2's blind extrapolation there scored 17.4%. The
2.70% vs 2.22% miss is a harder-domain effect, not a regression; per the
pre-registered rule, a miss is a miss.

**Shipped state:** `data/surrogate/eta_ridge.json` keeps the v2 model
byte-identical (coefficients, LOO band), now with machine-readable
`no_trust` zones + a `v3_attempt_2026-07-12` record for the T1-05
propose step.

**No-trust zones (binding for proposals):**
- **h/d ≥ 1.6** — SCUFF truth mesh-soft (G8 fail) AND v2 underpredicts
  18–60% with material ranking inverted. No model claim of either sign;
  needs the sweep-005 ny=32 ladder before this corner can train anything.
- **λ/d = 0.25 at h/d ≥ 1.0** — v2 extrapolation error 17%; pooled refit
  LOO still ~14%. Usable directionally, not optimization-grade.

**Validated-extension note (true holdout, from T1-02 scoring):** v2 at
h/d=1.3, λ/d∈{0.5,1} scored 0.25%/2.4% on pre-registered predictions —
v2's trust region extends empirically one h/d step beyond its training
box, without retraining.

**Binding lever (unchanged in kind):** data, not features — a ny=32
mesh ladder at the h/d=1.6 corner (+ Si ny16 probe) to convert mesh-soft
rows into trainable truth, and 1–2 more λ/d=0.25 rows if that column is
to enter the trust region.

---

## v3 attempt 2 (2026-07-13, post-sweep-005): gate FAILED again — v2 kept

Sweep-005 delivered what attempt 1 asked for: the ny ladder CONVERGED
(ny16→ny32 7.58% < 10%; Richardson prereg 1.1% off) so the h/d=1.6
zone is now backed by mesh-converged truth — and it also measured the
first 25 nm row, which BROKE gap-invariance: η(25nm)=2.229 vs
η(50nm)=2.480 at (Au, λ/d=0.5, h/d=1.0), −10.1%, with the ny8 h/d=1.6
pair at −28% ⇒ the gap coupling grows with depth.

Pool: **39 corrugated rows** (sweeps 2+3+4+5; finest-ny per geometry;
G8-flagged ny16 rows accepted — the flag indicts their ny8 partner;
3 ny8-only h/d=1.6 geometries still excluded as mesh-soft). New
candidates: cubic h/d (now justified) and gap features g·h, g·h²,
hinge min(g,0)·h with g=log10(gap/50nm); bare g excluded on physics
(η(h=0)=1 at every gap). `--dry` still reproduces v2's 2.22%/15.65%.

| pool | best form | LOO median | LOO max | gate |
|---|---|---|---|---|
| 39 rows, finest-ny, conv. h/d=1.6 in | v2+h³+gm·h | **4.05%** | **32.9%** | FAIL (both) |
| same, runner-up | v2+h³+p·h³ | 4.07% | 30.8% | FAIL |

**The failure is a data-count problem, not a form problem.** Worst LOO
rows: Si corner ny16 (30.8–32.9%), SiO₂ diffraction point (17–25%), Au
λ/d=0.25 corner ny16 (14.6–23.8%), the lone 25 nm row (~10–19%). With
THREE converged h/d=1.6 rows across three materials and ONE trusted
25 nm row, leaving any of them out forces a cross-material/cross-gap
extrapolation — LOO is testing exactly the data we don't have, as it
should. No feature set can fix a n=1 column.

**Unblock criteria (encoded in sweep-006-predictions.json):**
≥4 trusted 25 nm corrugated rows spanning h/d 0.5–1.6 (incl. 1 Si);
≥2 mesh-converged h/d=1.6 rows per material; ≥1 converged λ/d=0.25 row
outside the corner. Sweep-006 delivers all three axes in 11 rows,
est ~5.5–5.9 h.

**No-trust zones (updated, machine-readable in eta_ridge.json):**
- **gap ∉ {50,100} nm** — v2 gap-blind; measured −10% at 25 nm (h/d=1.0),
  depth-coupled. 25 nm predictions from v2 are systematically HIGH.
- **h/d ≥ 1.6 at ny8** — mesh-soft (+19–25%); ny16/ny32 converged rows
  ARE trustworthy (residual ~6–9%, biased low).
- **λ/d = 0.25 at h/d ≥ 1.0** — v2 underpredicts ~10–14% (measured
  gradient ≈ half of v2's +30% claim).

**Shipped state:** v2 byte-identical; `no_trust` + `v3_attempt_2026-07-13`
blocks updated. All numbers LOO CV, not an untouched holdout.

## v3 attempt 3 (2026-07-14, post-sweep-006): gate FAIL — diagnosis flips to FORM

Pool 45 rows (sweeps 2–6, finest-ny; all sweep-006 unblock criteria
MET: 5 trusted 25 nm rows, 3 converged Au corner geometries, SiO₂+Si
corners, λ/d=0.25 ny16).

| pool | best form | LOO median | LOO max | gate |
|---|---|---|---|---|
| 45 rows, finest-ny | v2+h³+p·h³ | **3.84%** | **78.6%** | FAIL (both) |
| baseline refit | v2-form | 6.72% | 33.3% | FAIL |

**The data-count fix worked where it could and exposed the real limit.**
Attempt 2's worst rows (the n=1 populations) are now well-predicted by
mechanistic transfer (sweep-006 pre-registered scoring: 3.03% median).
But every remaining worst-LOO row is a corner row that is the SOLE
example on its face (only SiO₂ corner, only λ/d=0.25 corner, only
25 nm corner) — LOO on those is extrapolation regardless of pool size —
and log₁₀η vs h/d is super-cubic toward the corner (slope 0.56→0.92→
1.72 per unit h/d): a global polynomial ridge cannot span η∈[1.02,16.9].

**Recommendation:** the de-facto production predictor is already the
hybrid in `t1_propose.py` (v2 in-domain + measured overrides +
mechanistic ratios) — it is what scored 3.03%/9.76% pre-registered on
sweep-006, beating every global refit's LOO. Next model step =
formalize the hybrid as v3 with its own pre-registered gate, OR buy
~6–10 corner-replication rows so LOO becomes interpolation.

**No-trust zones (updated in eta_ridge.json):** gap<50 nm (use measured
0.899 ratio, material-universal ±0.4% at h/d≤1.0, depth-coupled);
h/d≥1.6 at ny8 (mesh-soft +19–30%); λ/d=0.25 at h/d≥1.0 (~10–16%,
now PROVEN model-not-mesh: measured ny shift only +2.0%).

**Shipped state:** v2 byte-identical; `v3_attempt_2026-07-14` block has
the full selection table + diagnosis. LOO CV, not an untouched holdout.

---

## v3 SHIPPED (2026-07-15): the hybrid, formalized

The recommendation above is executed: the t1_propose.py hybrid is now a
reproducible, self-contained class — `surrogate/src/surrogate/hybrid_v3.py`
(class `HybridV3`) — shipped to `data/surrogate/eta_ridge.json` under key
`"v3"` (status **provisional**). Top-level v2 coefficients are untouched:
they ARE v3's fallback component.

**Rule cascade** (first match wins; every prediction carries provenance
`{rule, tier, band, sources}`):
R0 measured override → R1 mesh-lift (measured ny-shift from a
same-(λ/d,h/d) donor; same-material > cross-material mean) → R2
mesh-midpoint (bracket [1, s_max] when no donor exists) → R3 measured
cross-gap ratio (material-universal, verified 0.32%) → R4 fitted
gap-form ensemble (mean of lin/quad; constants FIT from measured
ratios, support gap<50 nm only) → R5 separability (support-restricted
to h/d≥1.3 + one factor-2 λ step — in the diffraction band it
measurably fails: SiO₂'s λ-response is non-monotonic, LOO 14–22% if
allowed) → R6 v2 ridge (T3 in-box, T4 no-trust outside).

**The form-vs-override split is the v3 novelty:** overrides are data
(update by construction each sweep), forms are the refit surface
(gap-coupling constants, mesh-shift table, gap-ratio table — refit by
`scripts/retrain_eta_v3.py`), and the error accounting never conflates
them (tiers T0–T4).

**Validation state:**
- Frozen benchmark (the one untouched-holdout number): fit on sweeps
  2–5 → the 7 pre-registered sweep-006 predictions reproduce to ≤0.12%
  (prereg rounding) and score **median 3.03% / max 9.76%** —
  `hybrid_v3.py --dry` asserts this; `test_hybrid_v3.py` pins it in CI.
- Leak-free hybrid LOO (45 rows, reduced model rebuilt per held-out
  row): T1 n=4 0.83%/4.5%, T2 n=6 3.7%/10.5%, T3 n=32 1.8%/11.0%,
  T4 n=3 18%/39% — every tier inside its declared band; T4 rows are
  DECLARED no-trust, which is the point: the model knows what it
  doesn't know. (LOO caveat: not an untouched holdout.)
- Global-ridge scan retained as diagnostic only
  (`global_ridge_diagnostic_2026-07-15`): best form 3.84%/78.6%,
  confirming the form diagnosis.

**Pre-registered confirmation gate** —
`data/t1_surrogate/sweep-007-hybrid-prereg.json` (committed before any
row is measured): Si-25nm corner ny16 pred 11.349 (T1, ≤7%); SiO₂-25nm
h/d=1.0 pred 1.314 (T1 universality stress test, ≤7%); Au-25nm h/d=1.3
ny16 pred 4.320 (T2 bracket + settles the lin/quad mesh confound,
≤15%); Au-40nm corner ny16 pred 13.164 (T2 form interpolation, ≤12%);
plus one **explicit no-trust discriminator** (Au-100nm corner ny16:
flat-transfer 14.97 vs lin 16.81 vs quad 19.58 — the measurement
defines the g>0 rule for v3.1). Gate: every measured T1 row within its
threshold AND median ≤6% AND all ≤15% → v3 provisional→confirmed;
a T1 fail demotes the broken rule to T2.
