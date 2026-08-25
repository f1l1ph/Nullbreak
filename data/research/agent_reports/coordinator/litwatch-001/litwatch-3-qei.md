# Literature watch — scan 3/4 — QEI/QNEC 2024–2026

Protocol P3 (lever roadmap, `diary/2026-08-19-lever-roadmap.md`). CPU-only,
web search + fetch, no repo changes. Target: falsifier "a QEI construction
(or proof of its failure) that changes the τ⁻⁴ scaling" for the project's
Ford–Roman baseline (`docs/qi-analysis.md`: ρ_QI(τ) = −3ħ/(32π²c³τ⁴)).

All sources arXiv (OA by default) unless noted; journal versions checked
where found (Springer/AIP paywalled but arXiv preprint is the OA copy used).

---

## 1. Palessandro, "Quantum Inequalities from the Second Law" — arXiv:2608.11817 (Aug 12, 2026)

Single author (A. Palessandro). Couples a free massless scalar field to a
small harmonic-oscillator thermal detector (Unruh–DeWitt coupling) on an
inertial worldline; uses non-negativity of entanglement entropy between
field and detector (⇒ a coarse-grained second-law statement) to derive a
state-independent lower bound on the detector's mean heat loss ⟨Q⟩ (their
eq. 6.24). Read the full derivation (pp. 1–13) plus appendices — the paper
ends at Appendix A with no separate "recovery of Ford–Roman τ⁻⁴" section.

**Key finding for us:** the bound is on ⟨Q⟩, a linear functional of the
field's symmetric two-point function W_S with a *detector-defined* kernel
G(s)cos(Ωs) (Appendix A, eq. A.10) — not literally the standard smooth
compactly-supported sampling function g(t)² used in Fewster-type QIs. The
paper itself states (Appendix A) that ⟨Q⟩ and the standard smeared energy
𝓔_g[ψ] are "linear functionals of the same W_S... with different kernels,"
and calls the result "naturally interpreted as" a QI on a nonlocal,
operationally-defined probe — explicitly hedged language, not a claim of
recovering the exact Fewster–Eveson coefficient or τ⁻⁴ power law.

**Classification: CLOSED, with a note.** A genuinely new *derivation route*
(thermodynamic/entanglement, independent of microlocal spectrum conditions)
that reproduces Ford–Roman-*flavored* physics (heat loss/negative-energy
tradeoff bounded below), but does not itself demonstrate, weaken, or
strengthen the τ⁻⁴ scaling for the standard sharp-time worldline QI — it's
a different observable (detector heat, not T₀₀ averaged against a smooth
weight). Reinforces confidence in the qualitative Ford result via an
independent method; no falsifier trip. Very fresh (posted the same week as
this scan) — flag for re-check next scan once it accumulates citations/a
peer-reviewed version confirming the object it bounds.

---

## 2. Fliss, Freivogel, Kontou, Pardo Santos, "How negative can null energy be in large N CFTs?" — arXiv:2412.10618 (Dec 2024)

Directly category (a): interacting-CFT QEI. Confirms the *known* fact that
smeared null energy is bounded below for free **minimally coupled** QFTs
but is **unbounded** for free **conformally coupled** bosonic theories
(loophole known since Fewster/Flanagan-era non-minimal-coupling work, not
new). The new 2024 result: for **interacting** large-N CFTs, using
superpositions of scalar-primary/stress-tensor states, the negative smeared
null energy is argued to scale **at worst as the central charge C_T** of
the theory — i.e. interactions/large-N *restore* a bound (state-independent
up to a C_T prefactor) even in the conformally-coupled sector where free
theories have none.

**Classification: MEASUREMENT INPUT (background, no falsifier trip).**
This is a *null*-energy bound (smeared along a null direction), a different
object from the timelike worldline τ⁻⁴ Ford–Roman bound our dynamic-Casimir
analysis uses. The EM field around real conductors (our T1/dynamic-Casimir
setup) is minimally coupled — the conformal-coupling unboundedness loophole
this paper discusses does not apply to our configuration. Net effect:
reinforces that "go interacting/large-N" does not open an escape hatch;
if anything it closes one relative to the free conformally-coupled case.

Companion/precursor: Fliss, Freivogel, Kontou, Pardo Santos, "Non-minimal
coupling, negative null energy, and effective field theory," arXiv:2309.10848
(Sept 2023, just outside the 2024–2026 window but the direct antecedent):
shows that under an EFT-cutoff assumption on the non-minimally-coupled
scalar's field range, ANEC is obeyed both classically and in QFT, and
establishes a *state-dependent* smeared-NEC bound (depends on the allowed
field range) — CLOSED, reinforces standard picture once EFT validity is
imposed.

---

## 3. Kontou, "Wormhole restrictions from quantum energy inequalities" — arXiv:2405.05963 (May 2024, review, Universe journal)

Review of how worldline QEIs restrict traversable-wormhole construction
(both "short" and causality-preserving "long" wormholes), plus one new
result: a constraint on the Maldacena–Milekhin–Popov "long" wormhole derived
from the **doubled smeared null energy condition (DSNEC)** (Fliss-Freivogel
et al., arXiv:2111.05772, 2021 — a bosonic-field bound on null energy
smeared over *two* null directions, i.e. a genuine worldtube/2D-region
average rather than a single worldline sample). Category (c) relevant:
this is exactly the "sampled over a spacetime region rather than a
worldline" style bound the falsifier asks about.

**Classification: MEASUREMENT INPUT.** DSNEC is a distinct bound family
(different observable — double-null-smeared T_{++} — and different scaling
in the two smearing widths) from the single-worldline Ford–Roman/Fewster-
Eveson τ⁻⁴ bound our project cites; it constrains wormhole throats, not
dynamic Casimir cavities. No impact on the τ⁻⁴ falsifier. Fermionic DSNEC
extension: Fragoso & Guo, arXiv:2405.10228 (May 2024) — extends the same
bosonic DSNEC machinery (Fewster–Mistry method) to 4D free fermions;
explicit massless-case formula + numerical mass-dependence given but no
comparison to τ⁻⁴ offered. CLOSED (technical extension, consistent family,
not our field content — our Casimir EM/scalar sector is bosonic anyway and
this doesn't touch the worldline case).

---

## 4. Grosse & Much, "A Quantum Energy Inequality for a Non-commutative QFT" — arXiv:2503.24068 (Apr 2025; published JHEP 08 (2025) 190)

Extends Fewster's positivity-of-smeared-quadratic-forms QEI technique to
QFT on non-commutative Minkowski spacetime (canonical [q_μ,q_ν]=iΘ_μν,
Θ ~ Planck-length² scale, Grosse–Lechner "warped convolution" framework).
Read pp. 1–6 directly (PDF): derives positivity of a deformed smeared
energy-density operator via the Waldmann positivity map; establishes
existence of a lower bound on the deformed averaged energy density, but
does **not** give an explicit closed-form τ-scaling formula in the sections
read, nor a stated θ→0 recovery of the ordinary Fewster bound.

**Classification: CLOSED / not applicable.** Non-commutative spacetime is
not a hypothesis in play for the project (ordinary flat-spacetime QFT
around real conductors). Existence-only result in an exotic framework; no
bearing on τ⁻⁴.

---

## 5. Hollands & Longo, "A New Proof of the QNEC" — arXiv:2503.04651 (Mar 2025; Comm. Math. Phys. 2025)

Simplified/generalized proof of QNEC via an explicit formula for the shape
derivative of relative entropy w.r.t. an entangling cut, bypassing the
Ceyhan–Faulkner analytic-continuation argument. **Methodological only** —
same bound, cleaner proof, broadened domain of applicability (state
assumptions relaxed v1→v2).

**Classification: CLOSED.** No new bound, no scaling change. QNEC itself
(a null-direction, holographic/entanglement-entropy statement) is a
different inequality family from the timelike Ford–Roman worldline QI in
any case — relevant to holographic/entanglement contexts, not to the
project's flat-space Casimir/dynamic-Casimir sampling.

Related: "Curious QNEIs from QNEC: New Bounds on Null Energy in QFT,"
arXiv:2510.26247 (Oct 2025) — derives new **quantum null energy
inequalities** (semi-local lower bounds on ⟨T_vv⟩) for interacting theories
in d>2 from QNEC + strong subadditivity + defect-operator expansions,
"first of this kind for interacting theories in higher dimensions."
**Classification: MEASUREMENT INPUT**, same caveat as item 2/3 — null-energy
family, not the timelike worldline object our falsifier tracks, and
strengthens (adds new bounds where none existed) rather than weakens.
"Quenched 2D CFTs" QNEC check, arXiv:2503.17448 (Mar 2025) — confirms QNEC
holds at early times post-quench in a specific 2D CFT setup; **CLOSED**,
consistency check only.

---

## 6. Warp-drive-specific QI applications (category d)

- **Celmaster & Rubin (assumed; author list not independently confirmed
  beyond the WebFetch summary), "Violations of the Weak Energy Condition
  for Lentz Warp Drives," arXiv:2511.18251 (Nov 2025).** Finds derivation
  errors in Lentz's original 2020 claim of non-negative energy density;
  shows even a corrected Lentz geometry still violates WEC.
  **Classification: CLOSED** — independent confirmation of the project's
  own R3 Warp Factory result (Sprint 0: "WF finds NEC/WEC violated,
  reproduces Helmerich 2024, contra Lentz positive-energy claim," and the
  project's own `docs/qi-analysis.md` QI-forbidden verdict on the
  lentz_smoothed champion). No new QI bound; corroborates existing
  reproduction, worth citing as a second independent source.

- **"General formalism, classification, and demystification of the current
  warp-drive spacetimes," arXiv:2602.16495 (Feb 2026).** Abstract fragment
  retrieved: "A geodesic-integrated averaged null energy condition and a
  Ford–Roman comparison preserve the ordering: every drive violates, and
  the Rodal geometry is the mildest." Uses Ford–Roman as a *ranking tool*
  across warp families (Alcubierre, Natário, Van den Broeck, Lentz, Rodal),
  not a new bound. **Classification: CLOSED** (no scaling change) but
  **methodologically useful** — ranks warp-drive families the same way
  the project's own qi-analysis.md task did.

- **"Observer-robust energy condition verification for warp drive
  spacetimes," arXiv:2602.18023 (Feb 2026).** Introduces **warpax**, a JAX
  toolkit for boost-invariant (Hawking–Ellis eigenstructure) energy-
  condition classification of warp metrics; finds single-frame (Eulerian)
  analysis misses ~72% of WEC violations seen by boosted observers, and a
  "universal scaling law" for the null-energy deficit vs. warp speed (not
  further specified in the fetched summary). **Classification: CLOSED**
  for the QI falsifier (no τ⁻⁴ claim), but flagging as a **possible T2
  tooling lead**: a JAX-native (matches our surrogate stack) warp-metric
  energy-condition checker could be worth a look for T2 ignition
  (currently MATLAB/Octave Warp Factory) — separate from this scan's
  mandate, noting for whoever triages tooling.

---

## 7. Tangential hits, noted but not QEI-scaling-relevant

- Frassino, Hennigar, Pedraza, Svesko, "Quantum Inequalities for Quantum
  Black Holes," PRL 133, 181501 (2024) / arXiv:2403.13063 — quantum
  Penrose / reverse-isoperimetric inequalities for 3D quantum-corrected AdS
  black holes. Different "quantum inequality" (horizon-area/entropy, not
  Ford–Roman negative-energy). Not relevant.
- Hafemann & Kontou, "Penrose inequality for integral energy conditions,"
  arXiv:2504.19794 (Apr 2025) — Penrose inequality generalized to averaged
  energy conditions / a QI-inspired condition for evaporating BHs. Not a
  worldline/worldtube QI result per se; tangential.
- Moghtaderi, Hull, Quintin, Geshnizjani, "How Much NEC Breaking Can the
  Universe Endure?," arXiv:2503.19955 (Mar 2025) — uses the smeared NEC to
  bound cosmological NEC violation (dark-energy w<−1, bounce duration vs.
  Hubble growth rate). Cosmological application, not lab-scale Casimir;
  tangential, no scaling change to our object.
- Fliss, "Modave lectures on energy conditions in quantum field theory and
  semi-classical gravity," arXiv:2605.18964 (May 2026) — comprehensive
  current pedagogical review (classical EC, singularity theorems, QEIs,
  energy/quantum-information bounds). Good reference anchor for a future
  scan; did not confirm/deny τ⁻⁴ status from the abstract alone (would
  need a full read — deferred, abstract-level relevance only this pass).
- "Energy Conditions and Quantum Information," arXiv:2509.01286 (Sep 2025)
  — noted in search, not fetched this pass (title-only relevance, likely
  overlaps with the Modave lectures' QI-QI-information section).

---

## Negative results (explicit)

- **No construction found (2024–2026) that changes the τ⁻⁴ scaling for
  the standard case relevant to the project**: a massless, minimally
  coupled free scalar/EM field, timelike worldline, smooth compactly
  supported sampling function, flat spacetime. Every 2024–2026 hit either
  (a) proves a *different* bound (null-smeared, double-null-smeared,
  detector-heat, black-hole-horizon, cosmological) that doesn't map onto
  the project's dynamic-Casimir worldline sampling, or (b) *strengthens*
  bounds in a previously-unbounded exotic sector (conformal coupling +
  large-N interactions) rather than weakening the standard one.
- **No sustained sub-QI-bound negative-energy-density construction found.**
  Nothing resembling a "loophole exploit" achieving persistent negative
  energy beyond τ⁻⁴ turned up; the one genuine unboundedness result
  (conformally-coupled free bosonic null energy, pre-existing knowledge)
  is not new to this window and does not apply to minimally-coupled EM
  fields around real conductors.
- **No worldtube/spacetime-volume QEI found that is a drop-in generalization
  of Ford–Roman for the project's demand-side worldtube sampling.** DSNEC
  (item 3) is the closest structural analog (spacetime-region rather than
  single-worldline averaging) but bounds a different quantity (double-
  null-smeared T_{++}) with its own scaling, not a direct substitute.
- **Honest headline: the τ⁻⁴ scaling stands unchallenged as of 2026-08.**
  The falsifier condition in the roadmap ("a QEI construction that changes
  the τ⁻⁴ scaling") has NOT fired. The field is active (≥12 relevant
  papers in this 2024–2026 window) but all activity is in adjacent
  directions (null-energy bounds, interacting-CFT bounds, alternative
  proof techniques, wormhole/cosmology/black-hole applications) that
  either reinforce or are orthogonal to the specific worldline bound the
  project's dynamic-Casimir verdict rests on.

---

## Citation list (arXiv IDs)

2608.11817 (Palessandro, Aug 2026) · 2412.10618 (Fliss/Freivogel/Kontou/
Pardo Santos, Dec 2024) · 2309.10848 (same authors, Sep 2023, antecedent) ·
2405.05963 (Kontou, May 2024) · 2111.05772 (Fliss/Freivogel et al., 2021,
DSNEC origin) · 2405.10228 (Fragoso & Guo, May 2024, fermionic DSNEC) ·
2503.24068 (Grosse & Much, Apr 2025) · 2503.04651 (Hollands & Longo, Mar
2025) · 2510.26247 (QNEIs from QNEC, Oct 2025) · 2503.17448 (quenched 2D
CFT QNEC, Mar 2025) · 2511.18251 (Lentz WEC violation, Nov 2025) ·
2602.16495 (warp-drive formalism/classification, Feb 2026) · 2602.18023
(warpax, Feb 2026) · 2403.13063 / PRL 133,181501 (quantum BH inequalities,
2024) · 2504.19794 (Hafemann & Kontou, Apr 2025) · 2503.19955 (NEC-breaking
cosmology, Mar 2025) · 2605.18964 (Fliss, Modave lectures review, May
2026) · 2509.01286 (Energy Conditions and Quantum Information, Sep 2025,
title-only).

Baseline (project's own, unchanged): Ford & Roman PRD 51, 4277 (1995);
PRD 55, 2082 (1997); Ford, Helfer & Roman PRD 66, 124012 (2002); Fewster &
Eveson PRD 58, 084010 (1998); Flanagan PRD 56, 4922 (1997); Fewster,
"Lectures on quantum energy inequalities," arXiv:1208.5399.
