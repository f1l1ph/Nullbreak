# N3b — The tunneling floor: growth dies at 0.4–0.7 nm; robust max gain ×30 at s ≈ 0.7 nm

**Task:** `.claude/TASK_QUEUE.md` Q-7 (N3b, follow-up to Q-4/N3).
**Date:** 2026-08-06. CPU-only, no Docker.
**Deliverables:** tunneling gap-shorting channel in
`scripts/t1_nonlocal_floor.py` (`lifshitz_E_per_A_srm_gap`, `E_srm_tun`,
`--tunneling` CLI; the committed `--check` gate is untouched); artifact
`data/artifacts/t1_tunneling_floor.json`; 2 new fast tests (7 total in
`foundry/tests/test_nonlocal_lifshitz.py`).

## §0 Verdict

**The |E_flat,Au(s)| growth actually dies at s\* ≈ 0.4–0.7 nm** (model
bracket), not at ~1 nm and not nowhere: tunneling gap-shorting is what N3's
nonlocality could not be — a genuine regularizer — but it acts a factor ~2
deeper than the naive "~1 nm" expectation, because tunneling is a
low-frequency (DC-ish) phenomenon and the T=0 Casimir integral is dominated
by ξ ~ c/2s in the UV, which a weak junction plasma cannot short. In the
task's [0.3, 1.5] nm window: every model variant keeps essentially full
growth down to 0.85 nm; the kill zone is 0.4–0.7 nm; below ~0.25 nm the
model exits validity into the metallic-adhesion crossover.

**Honest max realizable gain vs the 5 nm ceiling (2.073e-4 J/m²): ×30, at
s ≈ 0.7 nm, on the worst-variant (maximin) accounting** — squarely inside
the task's expected ×21–32 [est] window. The maximin curve rises ×10 (1.5 nm)
→ ×21 (1 nm) → **×30 (0.7 nm)** → collapses to ×14 (0.5 nm) as the
aggressive tunneling bracket bites. Optimistic variants permit up to ×86
(Drude) / ×199 (KK) at their s\* ≈ 0.4 nm knees, but those numbers require
believing a continuum junction model at ~1.4 Au atomic diameters — do not
certify them. **The number of record: the physics floor is s ≈ 0.7 nm and it
is worth ×30 (Drude) / ×67 (KK model, less certain) over today's 5 nm
ceiling.**

## §1 Model

Quantum-corrected-model class (Esteban, Nordlander & Aizpurua, *Nat.
Commun.* **3**, 825 (2012)) applied to the Lifshitz gap: the barrier
acquires a free-carrier Drude response from electrons that tunnel across,
with WKB transmission τ(s) = exp(−2κ_t s), κ_t = √(2m_e W)/ħ = 1.157e10 m⁻¹
for the Au work function W = 5.10 eV (decay length 0.086 nm; Simmons, *JAP*
**34**, 1793 (1963)). Two standard parametrizations, both matching the same
DC tunneling conductance σ_DC = ε₀ω_p²τ/γ and both recovering the plate
metal at τ = 1 (contact, E → 0, verified to 1e-24) and vacuum at τ = 0
(bit-exact vs the committed SRM path):

- **conductance** (QCM-faithful, pessimistic): full carrier density, barrier
  as resistance — ε₃(iξ) = 1 + ω_p²/(ξ(ξ + γ/τ)). Its diffusive 1/ξ tail
  extends up to γ/τ, so it shorts the mid-ξ band hardest.
- **density** (optimistic): carrier density ∝ τ, metallic scattering —
  ε₃(iξ) = 1 + ω_p²τ/(ξ(ξ + γ)).

Aggressive bracket on τ itself: τ_mid = exp(−κ_t s) (midgap density of the
two overlapping evanescent tails). The junction medium combines with the
N3 SRM surfaces exactly in the impedance language: r_TM = (κ₃/ε₃ − z_p)/
(κ₃/ε₃ + z_p), r_TE = (κ₃ − κ₁)/(κ₃ + κ₁), propagator e^{−2κ₃s}, with z_p,
κ₁ recovered algebraically from the committed `srm_r_coeffs` — nonlocality
and tunneling are charged simultaneously everywhere below.

## §2 The curve (Drude baseline; supp = ratio to SRM-only)

s (nm) | E_SRM (J/m²) | cond/WKB | dens/WKB | cond/midgap
---|---|---|---|---
1.5 | 2.078e-3 | 1.0000 | 1.0000 | 1.0000
1.0 | 4.365e-3 | 1.0000 | 1.0000 | 0.9883
0.85 | 5.820e-3 | 1.0000 | 1.0000 | 0.9428
0.7 | 8.141e-3 | 0.9998 | 0.9999 | 0.7552
0.6 | 1.055e-2 | 0.9981 | 0.9993 | 0.4743
0.5 | 1.421e-2 | 0.9836 | 0.9959 | 0.2112
0.4 | 2.018e-2 | 0.8766 | 0.9832 | 0.2849\*
0.3 | 3.089e-2 | 0.4247 | 0.9450 | 0.6526\*
0.25 | 3.980e-2 | 0.3036 | 0.9075 | 0.9055\*
0.2 | 5.330e-2 | 0.7015\* | 0.8601 | 1.2513\*

(\* = adhesion-crossover regime, see §4.) Growth-death results:

- **cond/WKB (primary): s\* = 0.38 nm, E_peak = 1.78e-2 J/m² (×86)** —
  running exponent crosses zero between 0.40 and 0.35 nm.
- **cond/midgap (aggressive): s\* = 0.73 nm, E_peak = 6.21e-3 J/m² (×30).**
- **dens/WKB (optimistic): growth does NOT die** above its validity edge —
  suppression only −5.5% at 0.3 nm.

The spread of s\* across defensible parametrizations *is* the answer: the
floor is **0.4–0.7 nm**, and it is set by which frequency-rolloff you assign
to the junction, not by κ_t (which all variants share).

## §3 Sensitivities

**Barrier height** (image-force lowering makes W_eff < 5.1 eV at sub-nm
gaps; κ_t ∝ √W): at W = 2 eV the cond/WKB suppression at 0.5 nm deepens
0.98 → 0.54, moving that variant's knee out to ≈ 0.55–0.65 nm — i.e.
*toward* the aggressive bracket. Barrier realism narrows the s\* bracket
toward its upper end, strengthening the s ≈ 0.7 nm floor. (The W = 2 eV
row at 0.3 nm is non-monotone — crossover contamination, flagged.)

**KK baseline** (primary-source Au ε, conductance/WKB): ×32 at 1 nm, ×67 at
0.7 nm, ×132 at 0.5 nm vs its own 5 nm ceiling (3.952e-4 J/m²). Same knee
location (tunneling parameters are baseline-independent); absolute values
carry the Task-A audit status.

**γ_t**: enters only as γ/τ; a ×10 change shifts s\* by ln10/(2κ_t) ≈
0.1 nm — inside the quoted bracket.

## §4 The adhesion crossover — where the question stops being Casimir

Below ~0.25 nm every variant's suppression curve turns back UP (marked \*),
some exceeding 1. That is not a Casimir gain: it is the junction medium's
own attraction to the walls (a three-body/cohesion term — the same
interior-body physics as N4), i.e. the fluctuation model's echo of metallic
bonding. The physical s → 0 anchor is contact cohesion 2γ_Au ≈ 2.4–3.0
J/m² — 130× above the largest clean fluctuation peak (1.78e-2 J/m², 0.6% of
2γ) — but it is chemistry in a closed gap: no vacuum region, no negative
field energy density in the T1 sense. **T1's usable resource ends where the
gap stops being a gap; that boundary is the s\* above, corroborated by
atomic granularity: 0.7 nm ≈ 2.4 Au atomic diameters (marginal but
meaningful), 0.4 nm ≈ 1.4 (not a continuum gap).** Three independent
cutoffs — tunneling knee, granularity, adhesion snap-in — converge on the
same half-nanometre.

## §5 Consequences

1. **The full floor ladder is now quantified end-to-end:** 5 nm (current
   fab, self-imposed) → 2.5 nm (production litho roadmap, ×3.8–4.7) →
   ~1 nm (tunneling-free, ×21–32) → **~0.7 nm (true physics floor, ×30
   worst-case-charged; the certifiable stretch target)** → below: adhesion/
   granularity wall, nothing to harvest. The ×4–15 [est] of §N3 and the
   ×21–32 [est] of Q-7 both sit inside the computed brackets.
2. Combined with N3: **neither nonlocality nor tunneling touches anything
   the project can currently build.** Both corrections are < 1.2% at
   s ≥ 1 nm. Every committed ceiling number stands.
3. The absolute record ceiling if fab ever reaches the physics floor:
   **~6.2e-3 J/m² (Drude, worst-variant) to ~2.7e-2 J/m² (KK at 0.7 nm)**
   — vs the QI-side numbers in §0 of the 2026-08-05 new-physics report,
   still ~9 orders below the 30-order mission gap: the floor lever alone
   does not change mission arithmetic, it buys ×30.
4. Suggested gate addition (not wired): the `--tunneling` run asserts the
   τ=0/τ=1 limits internally; the fast tests already pin them.

## Reproduce

    python scripts/t1_nonlocal_floor.py --tunneling
    pytest foundry/tests/test_nonlocal_lifshitz.py -q
