---
tags: [t1, theorist, research, casimir, qi, new-physics]
type: agent-report
date: 2026-08-05
author: theorist (Fable session)
status: delivered — coordinator merges; this file edits no frozen doc
---

# Theorist report 2026-08-05 — where the physics goes after the static ceilings

**Scope.** (1) New directions that escape the proven static bounds, ranked;
(2) independent review of the two parallel tasks (Au/SiO₂ dielectric audit,
lateral-contrast design); (3) anomaly scan of run-002. Per brief: no STATE.md
or diary edits, no Docker. All numbers here are CPU arithmetic on committed
code and data; anything marked [est] is an order-of-magnitude estimate, not a
number of record.

**TL;DR.**
- The static, equilibrium, passive, palette program is essentially *solved*:
  the supremum is the best bulk material, flat, at the closest-approach floor.
  Every remaining lever therefore lives in one of five dropped hypotheses:
  **the palette** (N1), **the objective** (N2, N7), **the 5 nm floor** (N3),
  **two-body-ness** (N4), or **equilibrium/staticity** (N5, N6).
- Before any of that: **Task A's in-flight Au audit is a bombshell if it
  holds** — pure-Drude Au underestimates ε_Au(iξ_c) by ~2.2× and
  |E_flat,Au(5 nm)| by ×1.94. Nearly every absolute number in STATE's
  headline block (ceiling table, η_max = 168.2, "shape ≤1.99×", "Au 16.7×
  below PEC", d* = 12.60 nm, the envelope ×1.30) is stale pending it. My
  independent plausibility check supports the correction (§5).
- Run-002 anomalies: the material c-law **confirms out of sample**
  (g_MAT = 1.60 ± 0.10 on 15 fresh deep evals vs 1.579 ± 0.051 fitted on
  run-001); the high-duty corner is **instrument-censored** (4/4 deep
  f > 0.6 attempts failed), so the optimizer's avoidance of high f is
  selection bias, not physics; and the panel estimator under-predicts real
  panel counts by 2.1–2.6×, which defeats the 720-panel cap and is the
  likely mechanism behind the run's 7 timeouts (§6).

---

## 0. The frame: what exactly is proven, and what the theorems do NOT say

The G-CA theorem + envelope corollary + μ≠1 closure + T1-28 + the lateral
closure together prove, for the palette:

> Static, T = 0, passive, local, μ = 1, **two-body** configurations of
> {Au, Si, SiO₂} in any arrangement obey |E/A| ≤ |E_flat,env(s_min)|, and at
> buildable scales the supremum is the best **bulk** material, flat, at
> s_min = 5 nm.

Each italicized hypothesis is a door. The static program walked through none
of them — it optimized *inside* the theorem. The directions below each name
the hypothesis they drop. Standing QI discipline (F3): a static boundary
configuration is a ground state and is not constrained by Ford–Roman QIs
(nothing can radiate energy out of a ground state — this is why Casimir is
the exotic-matter workhorse at all); *driven* states are constrained by
worldline QIs and quantum interest, and every proposal below is framed inside
that. A QI violation in any calculation remains a bug.

One number worth holding in mind throughout: at s = 5 nm,

| quantity | value | note |
|---|---|---|
| static PEC energy density, π²ħc/720s⁴ | −6.9e5 J/m³ | theorem-level cap, any passive nonmagnetic material |
| worldline QI bound at τ = s/c = 1.7e-17 s, 3ħ/32π²c³τ⁴ | −4.8e5 J/m³ | free-field Ford–Roman scale |
| static Au (Drude model of record) | ≈ −4.1e4 J/m³ | 2.073e-4 J/m² / 5 nm |
| static Au (Task A corrected, if it holds) | ≈ −8e4 J/m³ [est] | ×1.94 |

The static PEC slab *sits at the worldline-QI scale for its own light-crossing
time*. That coincidence is the single most important fact for judging the
dynamical proposals (§N5): there is no factor-of-1000 sitting in "driven"
that static configurations somehow missed. What driven states can do is
*redistribute* (in space, and into short-time bursts), not beat the ħc/s⁴
scale on sustained worldline averages.

---

## 1. New directions, ranked

Ranking = novelty × feasibility × QI-safety, best first. Each entry:
hypothesis dropped / physics / QI status / test / falsifier.

### N1. The palette is a manufacturing assumption — screen the periodic table at ξ_c with the KK pipeline Task A just built

- **Drops:** nothing in the theorems — it moves *within* them, along the one
  axis STATE itself identifies as binding (material 33×... now ~8.6× post
  Task A, vs shape ≤2×).
- **Physics.** The material lever is exactly ε(iξ) on ξ ∈ [3e15, 6e16] rad/s
  (2–40 eV): ε(iξ)−1 = (2/π)∫ ω ε₂(ω)/(ω²+ξ²) dω is a KK average of
  oscillator strength at and below ξ. The figure of merit is therefore
  *polarizable electron density with binding ≲ 20 eV* — nothing else.
  Task A's own result demonstrates the point: Au's 5d shell (~8 effective
  electrons/atom at 20 eV, wp_eff ≈ 25 eV) is what doubles |E_flat| over
  Drude. Candidates that plausibly rival or beat corrected Au on this FOM:
  - **5d metals denser than Au** (W, Re, Os, Ir, Pt): comparable or higher
    shallow-electron density (Ir: ~7.1e28 atoms/m³ × ~9 5d6s electrons ≈
    6.4e29 e/m³ vs Au ≈ 6.5e29 — a real horse race, decided by binding-energy
    distribution, i.e. by the actual data).
  - **Diamond**: valence density 7.0e29 e/m³, bulk plasmon 34 eV > ξ_c;
    crude single-oscillator estimate ε(i·19.7 eV)−1 ≈ 31²/(13²+19.7²) ≈ 1.7,
    i.e. *at or above* corrected Au's 1.63 [est]. A dielectric competing with
    gold at the closest-approach frequency would also sidestep Drude-model
    ambiguities entirely.
  - **Al** (already §6c context): wp 15.8 eV free-electron — loses to
    corrected Au at 5 nm ((15.8/19.7)² ≈ 0.64 < 1.63 [est]) but wins big at
    50 nm (ξ_c ≈ 2 eV: ε−1 ≈ 62 vs Au ≈ 21) — i.e. there is likely a
    *material-vs-gap crossover map*, not a single best material.
- **Honest ceiling.** PEC needs ε → ∞ at 20 eV, i.e. wp ≫ 40 eV — no
  condensed-matter electron density gets there (max solid-state plasmons
  ~35 eV). Expect *tens of percent* over corrected Au, not integer factors.
  Still the best available certain-payoff direction: it is the binding
  constraint, and the marginal cost collapsed this week — `t1_kk_core.py`
  + Henke `.nff` files make each new material ~a day of work, CPU-only.
- **QI:** static, exempt. **Test now:** yes — run the Task-A pipeline over
  W, Ir, Pt, Be, diamond, Al, TiN; produce ε(iξ) tables + |E_flat(s)| and a
  best-material-vs-gap map. Fab reality check afterwards (all listed are
  standard sputter/CVD materials; diamond 5 nm patterning is the hard one).
- **Falsifier:** the screening table itself — if nothing beats corrected Au
  by >10% anywhere on s ∈ [5, 50] nm, the palette was already optimal and
  this closes in a week.

### N2. The objective is per-area at one gap; the mission is per-volume — optimize the periodic stack u = |E|/(s + t)

- **Drops:** the *objective*, not a hypothesis. η and |E/A| are single-gap
  quantities; point-to-point transport needs J/m³ integrated over a region.
- **Physics.** A macroscopic volume is filled by tiling gaps: period
  Λ = s + t (gap + plate). Per-volume density u = |E_flat(s)|/(s+t). Thick
  plates waste volume; plates thinner than the skin depth (δ ≈ c/wp ≈ 22 nm
  for Au) leak and couple adjacent gaps — *exactly* what the T1-28 N-layer
  TMM computes. Nobody has run the TMM with u as the objective: minimize t
  until inter-gap coupling degrades |E| per gap faster than 1/(s+t) gains.
  There may be a nontrivial optimum t* ~ few nm [est], and the coupling term
  is the same physics as N4 (a thin interior slab is a three-body problem).
  Ballpark at t = 20 nm, corrected Au: u ≈ 4.0e-4/25e-9 ≈ 1.6e4 J/m³ →
  ρ ≈ 1.8e-13 kg/m³. (Defined this way the gap to ρ = 700 kg/m³ parity is
  ~15.6 orders; the project's canonical ~30-order figure uses a different
  normalization — total-mass targets vs single-gap densities — so quote
  side-by-side, don't substitute.)
- **QI:** static, exempt. **Test now:** yes — `lifshitz_nlayer_E_per_A` over
  periodic Au/vacuum stacks, one afternoon.
- **Falsifier:** if u is monotone in t down to the opacity limit (no interior
  optimum) and the optimal stack is just "plates as thin as opacity allows,"
  the answer is a formula, not a search — still worth having as the mission's
  volumetric number of record.

### N3. Is the 5 nm floor physics or fab? Compute the nonlocal Lifshitz curve to 1 nm and find where the s^−2.2 growth actually dies

- **Drops:** the fab-floor *constraint* (self-imposed), and simultaneously
  upgrades the §5.1 reflection-plane systematic from error bar to central
  object.
- **Physics.** Everything scales as ~s^−2.2 (Au, plasma-dominated). If the
  floor moved 5 → 2.5 nm: ×4.6; → 1 nm: ×34 [est]. What actually stops it:
  (i) nonlocality/Landau damping — the ±0.1 nm Feibelman shift *is* the
  leading-order version of this, and it is 4%/atom-spacing at 5 nm but O(1)
  at ~1 nm; known results (hydrodynamic Drude, specular-reflection model;
  Luo–Pendry-class calculations) show the local-model divergence is
  regularized around ~1 nm, below which growth saturates; (ii) electron
  tunneling shorting the gap below ~1 nm; (iii) atomic granularity ~0.3 nm.
  So the *physics* floor is plausibly 1–2 nm, worth ×4–15 over 5 nm [est] —
  larger than every material lever combined. Whether the *fab* floor can
  follow (2.5 nm half-pitch exists in production lithography roadmaps) is a
  question for Filip, but the physics ceiling should be computed first so we
  know what's being bought.
- **QI:** static, exempt. **Test now:** yes, CPU — implement hydrodynamic-
  corrected reflection coefficients (or d-parameter Lifshitz) in
  `lifshitz_ref`; 1–2 sessions. Validate against the §5.1 rigid-shift band
  at 5 nm (must reproduce ±8–9% there or one of the two is wrong).
- **Falsifier:** if saturation onsets at ≳4 nm (i.e. nonlocality already eats
  the gain just below the current floor), the 5 nm floor is effectively
  physics and §6a closes negative — a valuable ruling either way.

### N4. Interior bodies: the theorems are two-body — test three-body superadditivity today with the N-layer TMM

- **Drops:** hypothesis (v), two-body interaction. G-CA's operator-
  monotonicity proof runs on the two-body TGTG determinant; with a third
  body the expansion has irreducible A–C–B cycles with genuinely different
  structure (sign-changing three-body terms are known in the atom-wall-atom
  literature; non-monotonic lateral three-body forces: Rodriguez et al.,
  PRL 99, 080401 (2007)).
- **Physics.** Sharpest cheap version: A | gap | C(t) | gap | B in 1D — an
  interior slab between two half-spaces. The repo's arbitrary-N TMM computes
  the exact total E for the 5-region stack *today*. Question: is
  E(A|g|C|g|B) more negative than E(A|g|C) + E(C|g|B) (superadditive), and
  by how much, as a function of t and material of C? Note the per-volume
  objective (N2) automatically contains this — a stack IS a many-body
  configuration — so N4 is also the theory of N2's coupling term. The 3-D
  version (interior nanoparticle array between plates) violates the envelope
  corollary's geometry premise (material inside the gap region is not
  covered by χ_env·1_H over two half-spaces), so it is a genuine void in
  the proven bound structure — the only *static palette* void left standing.
- **QI:** static, exempt. **Test now:** 1D version, one session, decisive.
  3-D version needs SCUFF multi-region plumbing (exists but has the known
  diagnostic-swallowing bug — do not touch until fixed).
- **Falsifier:** 1D subadditivity at all t (likely for good conductors —
  screening) closes the flat version and bounds the exotic hope; 1D
  superadditivity at any t would justify the 3-D follow-up immediately.

### N5. Driven cavities: the QI-compliant answer to "can dynamical beat static" is *no on time-averages, yes on redistribution* — and the redistribution question is open and computable in the R2 QuTiP stack

- **Drops:** hypotheses (i)–(ii), equilibrium + stationary boundaries.
- **Physics, stated honestly (this answers the brief's direct question).**
  The dynamical Casimir effect creates *real photons* — cycle-averaged total
  energy goes UP under any parametric drive. What squeezing does deliver is
  local, transient dips below the (already-negative) boundary-vacuum
  baseline. Two rigorous constraints size this:
  1. **Worldline (difference) QIs**: extra time-averaged negative density
     over sampling time τ is bounded by ~ħ/c³τ⁴. At 5 nm the static slab
     already saturates this at τ = s/c (table in §0). A realizable drive has
     ω_d ≤ optical, so τ_d = 1/ω_d ≥ 1.6e-16 s ≈ 10 τ_gap, and the bound on
     the *sustained* driven surplus is suppressed by (τ_gap/τ_d)⁴ ≈ 1e-4:
     **≲ 50 J/m³ on top of −4e4 J/m³ static — negligible.** A microwave
     drive (the regime where DCE has actually been demonstrated, Wilson et
     al., Nature 479, 376 (2011)) is (1e-24)-suppressed. This kills the
     naive "modulate and win" version at nm gaps, permanently.
  2. **But sharp-time spatial averages are NOT QI-bounded in 4D** — proven:
     Ford, Helfer & Roman, PRD 66, 124012 (2002): no lower bound exists for
     energy density averaged over a spatial region at one instant. The
     legal room is therefore: *large-|ρ| slabs of short duration*, paid back
     with quantum interest, and *steady-state spatial redistribution* —
     total energy up, but ρ(x) pushed below the static baseline in a
     designated subvolume at the expense of positive density elsewhere.
     Whether a driven/squeezed intracavity state can hold time-averaged
     local ρ(x₀) below the static Casimir value at x₀ (global average above,
     locally below) is, to my knowledge, **open** — the G-CA machinery says
     nothing (not static), and QIs don't forbid it (worldline bounds
     constrain the τ-average at x₀, and the static baseline is ~10⁴ below
     that bound per constraint 1... note the irony: the same ×1e-4 that
     kills the naive version is *headroom* for the redistribution version).
- **QI:** compliant by construction — work inside difference-QIs; any state
  found violating a worldline QI is a bug (F3).
- **Test now:** yes — this is R2's QuTiP stack doing real work: multimode
  cavity with time-dependent boundary/ε(t), compute ⟨T₀₀(x,t)⟩ normal-
  ordered against the *static cavity* vacuum, optimize the drive/squeezing
  over Gaussian states for min time-averaged ρ(x₀). 1D cavity model first;
  the question is structural (can local time-averaged ρ go below baseline
  at all?), so a toy model answers it.
- **Falsifier:** if optimization over Gaussian driven states in the 1D model
  never pushes time-averaged local ρ below the static baseline, the
  dynamical route at nm scale is dead in its strongest form and the whole
  class closes; publishable either way.

### N6. If N5 finds redistribution works: quantum-interest engineering as the T1→T2 interface (the sharp-time frontier)

- **Drops:** same as N5, plus the assumption that T2 samples worldline
  averages at all.
- **Physics.** What a sourced metric "feels" is T_μν along the worldlines
  and sampling functions relevant to the geometry — Einstein's equations are
  instantaneous, QIs constrain along timelike curves. FHR 2002 (above) means
  a *pulsed* exotic slab of arbitrary depth is not forbidden at one instant;
  the price is repayment structure (quantum interest: Ford & Roman, PRD 60,
  104018 (1999)). The design question nobody in the repo has asked: **what
  sampling does the T2 demand curve actually correspond to?** If a soliton/
  pocket needs its exotic component only within a thin worldtube for a
  bounded lab-frame time (a *transport event*, not a static structure), the
  relevant constraint is the QI along the tube's generators — a different,
  possibly far weaker constraint than "hold −ρ statically forever." This is
  the only direction on the list that could change the *mission arithmetic*
  rather than the prefactor.
- **QI:** the direction *is* QI analysis; compliant by definition.
- **Test now:** paper-and-pencil + the S1-B vdb_pocket demand plumbing:
  compute the required (ρ, duration, worldtube) triple for the smallest T2
  pocket and compare against the Ford–Roman product for that τ — a
  demand-vs-QI-ceiling plot. No solver time.
- **Falsifier:** if every T2 family's demand triple sits above the QI
  ceiling by the same ~15 orders as the static comparison, dynamism buys
  nothing at the mission level and the static number is the honest one.

### N7. Supply–demand alignment: T1 optimizes ⟨T₀₀⟩, but T2 metrics buy NEC-violating *combinations* — compute the champion's full stress tensor

- **Drops:** the objective (again). Exotic-matter demands are ρ + p_i < 0
  along specific directions, not ρ < 0 alone.
- **Physics.** The Casimir slab is strongly anisotropic: for PEC plates
  ρ = −π²ħc/720s⁴, p_z = 3ρ (attractive tension... sign conventions per
  T_μν = diag(ρ, p_∥, p_∥, p_z) with p_∥ = −ρ, p_z = +3ρ·(−1)...) — the
  point is exactly that these signs and factors *matter* and no repo doc has
  ever written down the champion's p_z and p_∥, only its energy. Lifshitz
  pressure is already computable in `lifshitz_ref`-class code (it's the
  force, better-converged than the energy); the corrugated champion's full
  T_μν needs PFA + the g_MAT factor [est-grade] or a SCUFF stress row
  (later). Cross with S1-B's demand objective: which component does the
  vdb_pocket actually starve for? If it's the parallel pressure, corrugation
  (which breaks the in-plane isotropy!) may re-enter the game through a door
  the η objective never looked at.
- **QI:** static, exempt. **Test now:** flat-plate T_μν table, one session;
  champion via PFA, one more.
- **Falsifier:** if all T2 families demand precisely the component Casimir
  supplies worst, that's a mission-level negative worth knowing loudly.

### N8. Close the whole linear-passive class: extend Proposition M1 to bianisotropic (chiral / magnetoelectric / topological) media

- **Drops:** nothing — it *adds* hypotheses to the bound side, closing
  exotic-material hatches (Tellegen media, topological-insulator θ-terms,
  chiral metamaterials) before anyone spends a container on them.
- **Physics.** M1's proof (passivity ⇒ |r_p| ≤ 1 ⇒ |E| ≤ |E_PEC|) used
  isotropic (ε, μ). The general linear passive local boundary has a 2×2
  reflection matrix R(iξ, k) mixing polarizations; the natural conjecture is
  ‖R‖ ≤ 1 from passivity alone (Herglotz structure of the surface
  admittance), giving |E| ≤ |E_PEC| for the *entire* linear-passive-local
  class, magnetoelectric terms included. The known TI results (Grushin &
  Cortijo, PRL 106, 020403 (2011)) are repulsion-side (wrong sign, like
  Boyer) and O(α·θ/π) ~ 1e-2 in magnitude — and the μ≠1 KK-tail argument
  recurs: TI gaps are ~0.3 eV ≪ 20 eV, so their exotic response is absent at
  ξ_c anyway. Expected outcome: a one-page lemma + a 5000-config numerical
  falsification attempt, and the sentence "no linear passive material of any
  symmetry class escapes the PEC ceiling" becomes a theorem of record.
- **QI:** static, exempt. **Test now:** yes, CPU, ~1 session theory + 1
  session numerics.
- **Falsifier:** a passive bianisotropic R with ‖R‖ > 1 at imaginary
  frequency — which would be either a major discovery or (F3-style, far more
  likely) an algebra bug; treat accordingly.

### Recorded kills (so nobody reopens them from the wrong side)

- **Thermal non-equilibrium (plate temperature gradients).** At 5 nm,
  ξ_c ≈ 20 eV vs k_BT = 0.026 eV: thermal occupation of the modes that
  matter is e^(−760) — zero. Non-equilibrium Casimir physics
  (Antezza–Pitaevskii–Stringari) is real but lives at μm gaps and adds
  *positive*-energy thermal photons besides. Dead for the T1 objective at
  nm gaps; one finite-T Lifshitz run [CPU, an hour] can pin the <1e-6
  correction if anyone wants the number on file.
- **Superconducting mirrors.** Already correctly recorded in STATE: the
  brief's suspicion is right — Meissner/gap response is ~meV, ξ_c is 20 eV,
  the KK tail gives μ-side gains of ×(1+1e-7). The ε-side (BCS gap opening)
  changes ε(iξ) at meV scales only: same conclusion. Dead at 5 nm; only
  relevant if the program ever moves to μm gaps + mK temperatures, which
  the s^−2.2 law says never to do.
- **Gain media / active ε.** Settled (plan §4, F-class): a gain medium
  invalidates the passivity hypothesis but also the equilibrium free-energy
  framework the energy statement lives in; "Casimir energy" of an active
  medium is not a ground-state energy and the F1 firewall sits right behind
  that door. N5 is the disciplined version of this idea.

### Ranking table

| # | direction | drops | payoff if right | cost to first ruling | QI |
|---|---|---|---|---|---|
| N1 | periodic-table screen at ξ_c | palette | ×1.1–1.5 [est], certain info | ~1 wk CPU | exempt |
| N2 | volumetric stack objective | objective | mission number of record | 1 session | exempt |
| N4 | three-body TMM test | two-body (v) | opens only remaining static void | 1 session | exempt |
| N3 | nonlocal floor to 1 nm | 5 nm floor | ×4–15 [est] if fab follows | 1–2 sessions | exempt |
| N5 | driven local redistribution | (i)+(ii) | new physics class; bounded by §0 table | ~1 wk QuTiP | difference-QI |
| N7 | full T_μν alignment | objective | possible corrugation re-entry | 2 sessions | exempt |
| N8 | bianisotropic PEC lemma | — (closes hatches) | theorem of record | 2 sessions | exempt |
| N6 | quantum-interest / T2 sampling | mission arithmetic | could change the 15-order gap itself | paper + S1-B plumbing | is QI analysis |

The honest headline: N1–N4 are near-certain small-to-medium wins available
this month on CPU; N5–N6 are the only entries that could be *new physics* in
the strong sense, and they carry their own kill switches.

---

## 2. Independent review — Task A (Au/SiO₂ dielectric audit; in flight, not yet landed)

Reviewed from the working tree: `scripts/t1_au_eps_ixi.py`, `t1_kk_core.py`,
`data/materials/{au,sio2}/` (no doc committed yet; conclusions below are
about the method and the claimed headline, to be re-checked against the
final doc).

**The headline (ε_Au(i·3e16) = 2.63 vs Drude 1.21; |E_flat,Au(5 nm)| ×1.94)
passes an independent physicist smell test.** Free-electron check: the
claimed ε−1 = 1.63 at ħξ = 19.7 eV implies wp_eff ≈ 25 eV ⇒ n_eff ≈ 8
electrons/atom polarizable at 20 eV. Gold's 5d¹⁰6s¹ shell is 11 electrons
with binding ≲ 10 eV — 8 effective at 20 eV is exactly where it should be.
The Drude model's 1 electron/atom was never physical above ~2 eV; the Si
audit (which found the *same class* of error, milder) foreshadowed this.
Method choices are right: Ordal FIR anchor, Olmon template-stripped mid-range
(the correct sample class for a Casimir plate), Henke above 40 eV, log-log
interpolation (their V2 gate catching the linear-interp 2.5-electron artifact
is a good piece of QC), f-sum closure across the K edge, and a second
independent source spine carried as spread (2.2% at ξ_c).

**Requests / scrutiny for the final doc:**
1. **Carry a source systematic, not just the 2.2% spine spread.** Hagemann
   1975 VUV thin-film data has historic ±10–20% absolute-scale uncertainty
   in places; the spine comparison partially shares that ancestry. Recommend
   a §5.1-style band on the revised ceiling (the Si audit's own lesson:
   "a single-parameter patch is not a model-risk estimate" generalizes to
   "a two-source spread is not a source-systematic estimate").
2. **The ripple list is bigger than a ceiling-table edit.** If ×1.94 holds,
   the following are all stale: the Au ceiling 2.073e-4 (→ ~4.0e-4, which
   *exceeds the old full-palette envelope* 2.70e-4); "Au 16.7× below PEC"
   (→ ~8.6×); η_max = 168.2 and hence "shape ≤1.99×" (both ρ(s_min) and
   ρ(d) rise, unequally — recompute, don't scale); the s^2.2 exponent
   (interband strength at 20 eV pushes it back toward 3); the Si-vs-Au
   crossover d* = 12.60 nm and therefore the lateral doc's EMT window (see
   Task B review); the envelope ×1.304 (whether Si still enters the
   envelope at any ξ needs recomputation — Si may retain a mid-ξ window
   around 3–10 eV where its 4.3 eV oscillator beats Au's tail: do NOT
   assume the envelope collapses to pure Au without computing it).
3. **Every measured Au η row is Drude-conditioned.** `run_t1_sweep.py`'s
   `MATERIAL GOLD` block is the pure Drude closed form — run-001, run-002,
   all sweeps. η as a *ratio* is internally consistent under the model, but
   the physical η of the champion geometry is a different number (the
   numerator lives at s_min ≈ 5 nm where the correction is ×1.94, the
   denominator at 50 nm where it is ~×1.05–1.1 [est]) — the physical
   champion η is plausibly *higher* than 84.5, while η_max also rises.
   Consequence: the corrected model needs a SCUFF-compatible closed form
   (Drude + interband oscillators, like Si got) before run-003 or any
   future Au row. **Exception: the pre-registered PEC-limit run (T1-26 /
   Task 3) should run with the OLD Drude block** — its P1–P4 predictions
   were frozen under that model, P4 (E_flat,PEC/E_flat,Au = 2.813 ± 10%) is
   model-specific, and the run measures a diffraction factor, which is the
   model-conditioned quantity of interest. Changing the material between
   prereg and run would invalidate the prereg. Flag this explicitly in the
   Task A doc so the sequencing is forced.
4. Minor: verify the <1% Drude-vs-plasma-prescription claim still holds
   with the interband term included (it should at T = 0, but it's now a
   different function at low ξ).

**Verdict: methodologically sound, headline plausible, impact large.** This
is the most consequential material result of the program to date — bigger
than any lever in the levers plan — and it was found by auditing an input
everyone trusted. (Meta-lesson for STATE, coordinator's call: the two
largest corrections of the project — g_MAT and ε_Au — were both *reference*
errors, not solver errors.)

## 3. Independent review — Task B (lateral-contrast design; landed, 742eae9)

Read in full (`docs/t1-lateral-contrast-design.md`). **I agree with the
CANCEL recommendation and with all three load-bearing arguments,** with one
material caveat and two minor notes.

- **§2 (arrangement-agnostic envelope) — correct.** The Step-2 domination
  χ_Ω(x,ξ) ≤ χ_env(ξ)·1_H(x) is pointwise; a lateral pattern is just a
  particular χ_Ω. The refusal to homogenize for the *bound* (EMT enters only
  as a sharpening inside it) is exactly right and is the same
  constituents-not-effective-medium logic that closed μ≠1. Note the
  corollary's premise does require all material confined to the two
  half-spaces — bodies *inside* the gap region are outside it (that's my N4,
  a genuine remaining void, which the doc had no reason to address).
- **§3C (Wiener bracket) — valid as used.** Lamellar composites are
  anisotropic (arithmetic along stripes, harmonic across), so the isotropic
  arithmetic mixture is not the physical ε_eff — but via χ-monotonicity it
  is a legitimate *upper* bracket, which is all the argument needs. Fine.
- **§3A cross-pair claim ("cross pairs never beat the better parent") is
  numerical, not proven** — checked at 8 gaps, honestly labeled. Acceptable
  for a cancel recommendation; would need a lemma if it ever became
  load-bearing for a positive claim.
- **The material caveat: Task A supersedes every number in the doc's
  tables.** The additive supremum ("bulk Si ×1.141 at 5 nm"), the crossover
  d* = 12.60 nm, and the +5.7% EMT window at f_Au ≈ 0.18 are all computed
  with Drude Au. With corrected Au (+94% at 5 nm), Au plausibly beats Si at
  all gaps and the mixture window shrinks toward zero — but per my Task-A
  review point 2, a surviving mid-ξ Si window can't be excluded without
  recomputation. Either way the movement is *toward* "pure bulk metal wins,"
  so **the CANCEL verdict is robust — indeed strengthened — under the
  revision**; only the frozen §6 intervals (P2/P3 reference additive values
  from stale ε_Au) would need re-freezing under the new model if Filip ever
  overrides the batch into existence. Recommend a one-line addendum to the
  doc (supersede-don't-edit convention: as a dated note, not a table edit).
- Minor: the buildability pincer (Hu 2023, d ≳ 100Λ) is doing heavy lifting
  from a single reference; but since the additive and EMT brackets *already*
  close the question without it, the conclusion doesn't lean on it. Fine.

**Verdict: correct, honest, and the strongest of the three closure docs**
(vertical, μ≠1, lateral) — it closes the question three independent ways.

---

## 4. Anomaly scan — run-002 (`data/t1_cmaes/run-002/evals.jsonl`, 54 rows: 43 ok, 7 timeout, 3 geometry-reject, as of this read)

**A1 (result, not anomaly): the material c-law CONFIRMS out of sample.**
Computed g_MAT = η/η_pfa_material for all 15 deep evals (hod ≥ 1.3):
**1.603 ± 0.104 (cv 6.5%)** vs run-001's fitted 1.579 ± 0.051 — mean agrees
to 1.5% on fresh seed-2 geometries. The doubled scatter is ny8-consistent.
Shallow rows rise smoothly from g_MAT = 1.01 (hod 0.20) to ~1.17 (hod 0.54):
the diffraction factor is a clean monotone function of depth. T1-27's
"η ≈ 1.58·η_pfa_material" is now a *validated* surrogate feature, not a fit.

**A2 (the physicist's flag): the high-duty corner is instrument-censored.**
Every deep attempt at f > 0.6 failed — n=24 (f .613), n=25 (.662), n=32
(.773) timed out; n=40 (.722) geometry-rejected: **4/4**. Deep *successes*
end at f = 0.563. Three of the run's ten failures are `corner radius does
not fit` geometry rejects at r_nm pinned to its 5.0 floor. Consequences:
(i) CMA-ES penalizes failures, so the optimizer's drift toward f ≈ 0.3–0.5
is *selection bias, not physics* — the posterior says nothing about whether
high duty is good; (ii) the T1-27 bound-corner analysis (corner at
f = 0.7818, where PFA-fill 0.714 forces g_MAT ≤ 1.40 < measured 1.58 —
magnitude/non-additivity must trade) is **untestable by this instrument**:
the region where the interesting physics prediction lives is exactly the
region that times out; (iii) any surrogate trained on runs 001+002 has no
deep-f support above 0.56 and its extrapolation there is unconstrained.
If the corner question matters (T1-27 says it does), it needs a dedicated
long-timeout row, not more CMA-ES.

**A3 (pipeline): the panel estimator under-predicts by 2.1–2.6× and the
720-panel cap is not protecting anything.** n=22: `panels_total_est` 384 vs
actual 1008 panels (5.2 h wall — longest of the run); n=9: 336 vs 702;
n=35: 300 vs 804; n=42: 312 vs 786. Rows with *actual* totals over the
PANEL_CAP_TOTAL = 720 are running anyway, which means the cap gates on the
estimate. This is also the most economical explanation of the 7 timeouts
(~14+ container-hours burned): geometries whose true mesh blew past what
the estimator predicted. Cheap fix candidates: calibrate the estimator
against the 43 logged (est, actual) pairs (one linear fit), or mesh-first-
then-gate. Flagged for the worker queue; no code touched by this report.

**A4 (strategic): seed 2 is re-converging to run-001's basin.** Best so far
η = 62.25 (n=47, ny8) at hod = 1.7997 — pinned at the same hod = 1.8 wall
(= the 5 nm floor at d = 50, so the *bound* is doing its job) with run-001-
like parameters. No new basin after ~50 evals. Together with A1 this says
the champion basin is reproducible and further CMA seeds have diminishing
returns — consistent with STATE's standing recommendation to shift weight
from trapezoid search to material levers (now: to §1's list). Also noted:
at fixed hod ≈ 1.70, α = 83.0 (n=42, η 40.8) slightly beats α = 88.9
(n=41, η 37.8) — the α ridge is flat above ~80°; α is effectively
unidentifiable there (r_nm smoothing dominates), worth knowing for
surrogate feature design.

**A5 (healthy):** `xi_top_frac` ≤ 1.0e-5 across all rows and scales with
hod exactly as the MIN-GAP ξ-grid rule predicts (deepest rows highest) —
quadrature tail is clean; no action.

---

## Sources not already in repo docs

- Ford & Roman, PRD 60, 104018 (1999) — quantum interest.
- Ford, Helfer & Roman, PRD 66, 124012 (2002) — no spatially-averaged QIs
  in 4D (the load-bearing citation for N5/N6; verify edition on next
  web-enabled session — cited from memory).
- Wilson et al., Nature 479, 376 (2011) — DCE demonstration (microwave).
- Rodriguez et al., PRL 99, 080401 (2007) — non-additive three-body Casimir.
- Grushin & Cortijo, PRL 106, 020403 (2011) — TI Casimir repulsion.
- Antezza, Pitaevskii & Stringari, PRL 95, 113202 (2005) — non-equilibrium.
- Luo, Zhao & Pendry, PNAS 111, 18422 (2014) — nonlocality at nm gaps
  (class reference for N3; exact result to be pinned when N3 runs).

*All [est] tags are order-of-magnitude estimates for prioritization, not
numbers of record; each proposed direction carries its own computation to
produce the number of record.*
