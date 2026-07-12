# S2 follow-up: the "Xu/Chan 2021 ~500× vs PFA" lead — RESOLVED, thread closed

**Verdict: the measurement is real, but the "~500×" is a PFA-breakdown
ratio in a regime where PFA predicts ≈ zero force. It is NOT an
absolute energy/force enhancement. As an S2 lever it is BUSTED —
strictly weaker in |E/A| than our existing target row. Thread closed.**

## Citation correction

The lead was tracked as "Xu/Chan 2021". The actual paper has **no Xu**
among the authors:

> Mingkang **Wang**, L. Tang, C. Y. Ng, R. Messina, B. Guizal,
> J. A. Crosse, M. Antezza, C. T. Chan, H. B. **Chan**,
> "Strong geometry dependence of the Casimir force between
> interpenetrated rectangular gratings,"
> **Nature Communications 12, 600 (2021)**.
> DOI: [10.1038/s41467-021-20891-4](https://doi.org/10.1038/s41467-021-20891-4)
> · arXiv: [2009.02187](https://arxiv.org/abs/2009.02187) (full text used here)

Same HKUST group as Chan 2008 and Tang 2017 (Nat. Photon.), with the
Antezza group (Montpellier) doing the scattering-theory cross-check.
Full text obtained from the arXiv PDF (Nature's site blocks fetches;
the arXiv preprint is the accepted version).

## 1. Geometry (fully confirmed this time)

Two identical, interpenetrating rectangular **silicon** combs
(p-doped SOI, carrier density 7.2×10¹⁸ cm⁻³, sheet resistivity
0.013 Ω·cm at 4 K), defined in a single e-beam step:

| Parameter | Value |
|---|---|
| Period p | 2 μm |
| Tooth width w | 908 nm |
| Tooth length h | 1.5 μm |
| Device-layer thickness (z) | 2.58 μm |
| Lateral sidewall gap g = p/2 − w | **~92 nm** (≤5 nm drift over full stroke) |
| Initial tip-to-body separation s | 430 nm |
| Unit cells | 30, on a 100 μm doubly-clamped beam |

Measured at 4 K, <10⁻⁶ torr; force gradient via resonance-frequency
shift (ω_R ≈ 1.02 MHz, Q ≈ 91,600), displacement via on-chip comb
actuator. Force obtained by integrating the gradient.

## 2. What the "~500×" actually is

ρ ≡ F_measured / F_PFA. Measured peak **ρ = 473 at d = 426 nm** —
*just before* the combs interpenetrate (s = 430 nm). Perfect-geometry
theory gives ρ ≈ 1000 at d = 430 nm.

The denominator is the trick: before interpenetration, PFA sees only
surface pairs facing each other in y at ≥1.5 μm separation, so
**F_PFA ≈ 0** there. The real (measured + SCUFF-EM) force is already
substantial because the tooth sidewalls are ~92 nm apart laterally —
geometry PFA is structurally blind to. Large ρ = tiny denominator,
not a large numerator.

**After** interpenetration the force goes constant (independent of d),
and its value **agrees with plain PFA** applied to the overlapping
sidewalls: parallel-plate energy −π²ħc/720g³ per unit overlap area.
Their own supplementary sweep (PEC blocks, g = 60–600 nm) fits
F ∝ 1/g³·⁰⁸ — i.e. pure flat-plate scaling at the sidewall gap.
PAA (pairwise additivity) overestimates that region by ~50%.

**Nowhere does the absolute force/energy exceed flat-plate physics at
the smallest local gap.** The paper's own framing is "geometry
dependence" / PFA breakdown, and it is honest about that; the
"enhancement" reading was our (and press-coverage) over-extrapolation.

## 3. Absolute numbers vs our S2 target

Sidewall-gap energy at their g ≈ 90 nm, ideal-PEC ceiling:
E/A = −π²ħc/720g³ = **−5.9×10⁻⁷ J/m²** — and their doped Si is well
below that ceiling.

| Row | E/A (J/m²) |
|---|---|
| Wang 2021 sidewall, g≈90 nm, PEC ceiling | −5.9e−7 |
| Our S2 target row (real Au flat, d=50 nm, Lifshitz) | −1.233e−6 |
| Our sweep-002 corrugated result (η=2.48) | −3.06e−6 |

Even the idealized version of their geometry sits **~5× below** our
internal sweep-002 figure. Per unit *device* footprint the comb helps
only by the fill factor of overlapping sidewall area (h/p per side),
which is < 1 — no route to >1× there either.

## 4. What IS valuable for us

1. **SCUFF-EM validation precedent, at our exact use case.** They
   computed the force with SCUFF-EM on a digitized 2D-invariant unit
   cell, cross-checked against scattering theory (FMM+ASR, 1% at
   N=100 Fourier components) in the pre-penetration region, and
   matched *experiment* over the full range. This is the strongest
   published experiment-vs-SCUFF anchor we can cite for T1
   methodology (stronger than our R1 analytic-only anchor).
2. **Reproducible in our framework**: doped-Si Lorentz–Drude ε(iξ)
   given explicitly in their Methods (ω₀=6.6e15, ω_p=2.37e14,
   Γ=6.45e13 rad/s, ε_∞ interpolation 1.035→11.87); geometry is a 2D
   extruded unit cell — directly compatible with our periodic-box
   SCUFF setup if we ever want a literature-anchored regression row.
   Not scheduled; no Docker work spent on this task.
3. **Design lesson for T1**: "deviation vs PFA" is a *metric* trap to
   avoid in our own claims. S2 comparisons must stay in absolute
   E/A at fixed minimum gap vs the flat-plate reference — exactly the
   η definition we already use. Any future literature lead quoting
   "N× vs PFA" should be presumed a denominator artifact until the
   absolute number is checked.

## 5. Status of the S2 claim-blocking flag

`docs/s2-benchmark.md` flagged this paper as the sole
enhancement-direction lead and blocked external S2 claims pending
follow-up. **The flag can be cleared**: the deep-groove/grating
literature contains, as far as we can find, *no* published absolute
same-gap enhancement beating flat plates — our sweep-002 η=2.48
remains unchallenged as an on-paper figure (still needs independent
validation before any external claim, as before).
