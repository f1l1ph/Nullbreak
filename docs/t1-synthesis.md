---
tags: [foundry, t1, synthesis, dataset]
type: analysis
date: 2026-07-18
---

# T1 measured-rows synthesis — sweeps 002–007 + feasibility batch

Canonical reference for every measured corrugated-plate Casimir row to
date. Dataset: `data/t1_surrogate/canonical-rows.json`, built
deterministically by `scripts/build_canonical_rows.py`. This doc is the
narrative layer: what the 65 rows collectively establish, with caveats.
Feeds: L1b Fourier design, sweep-008 audit, surrogate v3.1+, the T1 paper.

## Dataset

- **65 corrugated measured rows** (60 sinusoid, sweeps 002–007; 5
  profile rows — trapezoids/sawtooth/sinusoid anchor — from the
  2026-07-18 feasibility batch). The queue's "52-row" label undercounted;
  65 is the true figure.
- **55 canonical** after dedup: 9 mesh-ladder losers (coarser ny of a
  measured pair) + 1 cross-generator duplicate (feasibility F1 sinusoid
  anchor = sweep-002 row, dev 0.008% — kept as a generator regression
  check, not a new measurement). Non-canonical rows carry a reason
  field; nothing dropped silently.
- **29 flat baselines** stored separately (references, not measurements).
- Excluded by scope: sweep-001 (flat-only seed sweep), sphere–plate
  family (solver validation, different geometry class).
- QC: zero BUG rows. 4 `qc_flag_benign` rows (G8 flags indicting their
  coarser ny partner — standing rule from the sweep-005 audit) are
  canonical, as the finest mesh in their ladders.

## Champion ladder (canonical rows, S2 row = −1.233e-6 J/m²)

| # | Config | η | E/A (J/m²) | u (J/m³) | ×S2 |
|---|--------|-----|-----------|----------|-----|
| 1 | Au 10 nm, λ/d=1.0, h/d=1.0, ny8 | 1.548 | −7.346e-5 | −7346 | 59.6 |
| 2 | Si 25 nm, λ/d=0.5, h/d=1.6, ny16 | 13.132 | −6.968e-5 | −2787 | 56.5 |
| 3 | Au 25 nm, λ/d=0.5, h/d=1.6, ny16 | 10.382 | −6.440e-5 | −2576 | 52.2 |
| 4 | Au 50 nm, λ/d=0.5, h/d=1.8, ny16 | 40.800 | −5.028e-5 | −1006 | 40.8 |
| 5 | Au 40 nm, λ/d=0.5, h/d=1.6, ny16 | 13.109 | −2.741e-5 | −685 | 22.2 |

Two distinct strategies tie at the top: **small gap** (row 1: modest
η=1.55, but the flat reference scales ~1/d³) and **deep corrugation**
(rows 2–4: η 10–41 at larger gaps). Row 1 has no mesh-ladder pair yet
(ny8 only) — sweep-008's Au-10 ny16 row measures it; deep-corner ny8
rows historically read ~20–25% low, so the champion is plausibly a floor.
Standing caveat on every number: internal SCUFF-EM, no independent
validation.

## What the dataset establishes

1. **Depth (h/d) is the master lever and is super-cubic in log η.**
   Au/50 nm/λ/d=0.5 ladder: η = 1.31 (h/d 0.5) → 2.48 (1.0) → 4.68
   (1.3) → 15.31 (1.6, ny32) → 40.80 (1.8, ny16). This is why global
   polynomial surrogates failed three ship gates — no low-order form
   spans η ∈ [1.02, 40.8].
2. **Gap-dependence is real and depth-coupled.** η(25)/η(50) at matched
   coordinates: 0.96 (h/d 0.5) → 0.90 (1.0) → 0.88 (1.3) →
   0.68–0.84 (1.6). At the deep corner the ratio is
   **material-dependent** (Au 0.678 vs Si 0.844) — the finding that
   failed hybrid-v3's uniform cross-material rule at the sweep-007 gate
   and drove the v3.1 tier split.
3. **Material ordering is regime-dependent.** Au ≈ Si (within ~5%) at
   shallow corrugation; **Si > Au in every deep/diffraction corner**
   (confirmed across sweeps 004–007, survives mesh convergence); SiO₂
   is last everywhere, tracking its static reflectivity deficit.
4. **Mesh systematics are quantified, not guessed.** ny16/ny8 shift
   groups by h/d, not λ/d: ×1.02 (h/d 1.0), ×1.08 (1.3), ×1.19–1.30
   (1.6, n=5). The one ny8→ny16→ny32 ladder (Au corner) converged
   (+7.6% final step); ny16 residual ~6–9%, biased low. These factors
   are the v3.1 R1b rule.
5. **PFA is not a usable reference below λ/d≈4.** Measured
   η/η_pfa spans 0.46–1.16: above 1 in the shallow diffraction regime
   (λ/d ≤ 0.5, h/d ≤ 1.0), collapsing at deep corners (0.53–0.68) and
   at h/d=1.8 (0.46). Any constant-fraction PFA rule is dead; PFA
   bounds only the λ/d ≥ 4 regime.
6. **Profile shape is a large, mostly unexplored lever.** Feasibility
   batch at Au/50 nm/λ/d=1: ridge-heavy trapezoid (duty 0.7) η=3.919 vs
   sinusoid 2.218 — **+76.7%** at identical coordinates; sawtooth inert
   (≈sinusoid); one groove-heavy row *exceeds* its PFA profile integral
   (1.107). The L1a CMA-ES now searching (h/d, duty, sidewall angle,
   corner radius) is the systematic exploitation of this axis. All 60
   sinusoid rows say nothing about shape — this axis is orthogonal to
   everything above.
7. **The design loop works and its error is tracked.** Pre-registered
   prediction scores by iteration: 17.8% → 11.7% → 3.03% → 6.59%
   median. Gates failed honestly three times (v3 retrains) and once by
   frozen rule (v3.1 trigger); every failure produced a mechanistic
   diagnosis that the next iteration measured.

## No-trust map (for any consumer of these numbers)

- ny8-only rows at h/d ≥ 1.3: biased low ~8–25% (use the mesh-shift
  factors above; never compare across ny without them).
- 10 nm gap: single row, no ladder, largest known unknowns (sweep-008
  measures).
- h/d = 1.8: single row; PFA fraction collapse means no model
  extrapolates there yet.
- SiO₂ at λ/d ≤ 1: diffraction-band deviations up to 69% from any
  transfer rule; measure, don't predict.
- Feasibility profile rows: epr=2 corner meshing; the epr=4 ladder was
  OOM-deferred to the CMA winner-verify (mesh error at corners is
  bounded only indirectly so far).

## Open questions the next runs answer

- Does the champion survive its ny16 ladder? (sweep-008, frozen prereg
  1.5796.)
- Does Si beat Au at 10 nm too? (sweep-008 Si-10 row; would take the
  absolute record at −7.65e-5 J/m² if the frozen prediction lands.)
- What shape does free duty/angle optimization find, and does the
  +76.7% lever compound with depth and small gaps? (L1a CMA, running.)
- Does lateral material contrast (etched coating) escape the
  no-contrast interval? (multilayer batch, queued behind the CMA.)
