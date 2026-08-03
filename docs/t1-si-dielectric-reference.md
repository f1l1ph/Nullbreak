---
tags: [foundry, t1, materials, silicon, dielectric, lifshitz, casimir, reference]
type: reference
date: 2026-08-03
status: active — supersedes the SCUFF `SiliconSlabs` eps_si repo-wide
supersedes: "scripts/lifshitz_ref.py eps_si (SCUFF SiliconSlabs model), all uses before 2026-08-03"
closes: "docs/t1-material-levers-plan.md §6b caveat 1"
---

# Si ε(iξ) from primary optical data — source, method, validation

**One line.** The repo's Si permittivity is now a 4-oscillator fit to the
Kramers–Kronig transform of *measured* c-Si optical data (Franta 2017 +
Henke 1993); it tends to 1 as ξ→∞ as the f-sum rule requires, and at the
closest-approach frequency ξ_c ≈ 3e16 rad/s it gives **ε = 1.609**, where the
superseded SCUFF `SiliconSlabs` model gave 1.536 (**4.5 % low**).

**Net effect on §6b: the Si lever gets slightly BIGGER, not smaller.** The
plan's caveat guessed the correction would cost ~1.35 %; it in fact *buys*
**+2.1 %** at a 5 nm gap. See §5.

---

## 1. What was wrong

`scripts/lifshitz_ref.py` and `scripts/run_t1_sweep.py` used SCUFF-EM's
`SiliconSlabs` example model

    ε(iξ) = 1.035 + (11.87 − 1.035) / (1 + (ξ/6.6e15)²)

— a single Sellmeier-type oscillator with a constant floor. Two defects:

1. **It saturates at 1.035, not 1.** A passive medium must have ε(iξ) → 1 as
   ξ→∞ (f-sum rule / causality). A constant floor is a fitting device valid
   only *below* the range where the neglected oscillators live.
2. **It was being used far above its fitted range.** The G-CA bound puts every
   family ceiling at the closest-approach gap s_min = 5 nm, whose
   characteristic frequency is ξ_c = c/(2 s_min) = 3.0e16 rad/s (ħξ_c = 19.7 eV)
   — 4.5× the model's single resonance. Model risk there was comparable to the
   ×1.13 effect size §6b is trying to measure.

## 2. Primary sources

| Range | Source | What it is |
|---|---|---|
| 0.004 – 40 eV | **D. Franta, A. Dubroka, C. Wang, A. Giglia, J. Vohánka, P. Franta, I. Ohlídal,** *Temperature-dependent dispersion model of float zone crystalline silicon*, **Appl. Surf. Sci. 421, 405–419 (2017)**, doi:10.1016/j.apsusc.2017.02.021 — 25 °C table | KK-consistent, sum-rule-constrained universal dispersion model fitted to combined ellipsometric + spectrophotometric + synchrotron-VUV data on **float-zone** c-Si. Float zone ⇒ high resistivity ⇒ no free-carrier term, which is the right sample class for Casimir work. |
| > 40 eV | **B. L. Henke, E. M. Gullikson, J. C. Davis,** *X-ray interactions: photoabsorption, scattering, transmission, and reflection at E = 50–30 000 eV, Z = 1–92*, **At. Data Nucl. Data Tables 54, 181 (1993)** — CXRO `sf/si.nff`, 10 eV – 30 keV | Atomic scattering factors f₁, f₂; ε₂ = n_a r_e λ² f₂ / π. Carries the L- and K-shell core edges, which is what closes the electron-count sum rule. |

Data files, verbatim, in `data/materials/si/` (see its `_index.md` for
retrieval URLs and units). The Franta table is redistributed from the
refractiveindex.info database, which is CC0.

**Why Franta rather than Palik.** Palik's Si chapter is a compilation of
several groups' data with no enforced KK consistency across the seams;
Franta's model is a single fit to a wide-range dataset *with* the sum rules
imposed as constraints, so its ε₁ and ε₂ are mutually consistent by
construction — which is exactly what makes the ε(0) check in §4 meaningful.
The two agree where it matters (§4, V4).

## 3. Method

    ε(iξ) = 1 + (2/π) ∫₀^∞ ω ε₂(ω) / (ω² + ξ²) dω,      ε₂ = 2 n k

Franta is used wherever it exists (≤ 40 eV), Henke above. The handover is at
40 eV because **below ~30 eV the Henke atomic tables ignore solid-state
structure and overstate ε₂ by up to 4×** (2.72 vs 1.27 at 10 eV); by 40 eV
the two independent sources agree to **2.5 %**, which is the seam validation.

*Truncations, both deliberate.* Below 4 meV nothing is added: c-Si is
non-polar, the multiphonon IR strength is ≈ 0.04 in ε, and the KK integral
still reproduces ε(0) to 0.02 % (§4, V1). Above 30 keV the spectrum is past
the last core edge and the tail contributes < 0.01 % at ξ ≤ 1e17 rad/s.

Implementation and the gated validation battery:
**`scripts/t1_si_eps_ixi.py --validate`**. Tests: `foundry/tests/test_si_dielectric.py` (9 pass).

## 4. Validation — six independent checks, all green

| # | Check | Result | Gate |
|---|---|---|---|
| V1 | **KK self-consistency.** ε(iξ→0) from the KK integral vs the source model's own ε₁(ω→0) — a nontrivial closure, since the two come from different halves of the dispersion relation | 11.6855 vs 11.6832 (**0.02 %**); literature c-Si 11.7 | ratio ∈ [0.995, 1.005] |
| V2 | **f-sum rule.** n_eff(ω) → Z | n_eff(30 keV) = **14.20** vs Z = 14 (+1.5 %, the usual Henke-table overshoot) | 13.5–14.6 |
| V3 | **Valence plasmon.** ħω_p for 4 valence e⁻/atom | **16.60 eV** vs measured c-Si bulk plasmon 16.7 eV | 16.2–17.2 eV |
| V4 | **Independent source.** vs the Klimchitskaya–Mostepanenko analytic approximation ε = 1.035 + 10.73/(1+(ξ/6.6e15)²), itself a Palik-based KK of ρ = 1000 Ω·cm Si, valid only over the Matsubara range of micron-scale experiments | max deviation **2.1 %** on ξ ≤ 1e16 rad/s | < 5 % |
| V5 | **Seam.** Franta vs Henke ε₂ at the 40 eV handover | ratio **1.025** | 0.90–1.10 |
| V6 | **The defect is gone.** ε(i·1e19) − 1 | **1.6e-5** (old model: 0.035, forever) | < 1e-3 |

V4 deserves a word: the K–M approximation is the Casimir community's standard
Si model and is *derived from a different primary dataset* (Palik). Agreement
to 2.1 % across three decades where both are valid is the strongest single
piece of evidence that this transform is right. It disagrees only where K–M is
known to be invalid — above ~2e16 rad/s, where K–M's constant 1.035 takes over
and ours keeps falling toward 1.

## 5. The result, and what it does to §6b

Closed form (Ninham–Parsegian, → 1 by construction; **max 0.029 % error vs the
KK curve over ξ ∈ [1e13, 1e18] rad/s**):

    ε(iξ) = 1 + Σ_j C_j / (1 + (ξ/ω_j)²)

| j | C_j | ω_j [rad/s] |
|---|---|---|
| 1 | 7.24669 | 5.58631e15 |
| 2 | 3.25951 | 9.11400e15 |
| 3 | 0.159546 | 2.73281e16 |
| 4 | 0.0179006 | 2.35820e17 |

ε(0) = 1 + ΣC_j = **11.6836**. Live in `scripts/lifshitz_ref.py` (`eps_si`,
with the old model retained as `eps_si_legacy`) and in the `MATERIAL SILICON`
block of `scripts/run_t1_sweep.py`.

**ε(iξ) old vs new**

| ξ [rad/s] | ħξ [eV] | KK (primary) | 4-osc fit | old model | old error |
|---|---|---|---|---|---|
| 1e14 | 0.066 | 11.681 | 11.681 | 11.868 | +1.6 % |
| 1e15 | 0.658 | 11.418 | 11.420 | 11.627 | +1.8 % |
| 6.6e15 | 4.34 | 6.332 | 6.332 | 6.453 | +1.9 % |
| 1e16 | 6.58 | 4.360 | 4.361 | 4.323 | −0.9 % |
| **3e16** | **19.7** | **1.609** | **1.609** | **1.536** | **−4.5 %** |
| 1e17 | 65.8 | 1.076 | 1.076 | 1.082 | +0.6 % |
| 1e18 | 658 | 1.0016 | 1.0016 | 1.0355 | +3.4 % |

**Recomputed §6b numbers** (all `scripts/lifshitz_ref.py` / `lifshitz_multilayer.py`, CPU-only):

| Quantity | plan §6b (old ε) | **new ε** | shift |
|---|---|---|---|
| \|E_flat,Si\| at 5 nm, J/m² | 2.3173e-4 | **2.3655e-4** | +2.1 % |
| bulk Si / bulk Au at 5 nm | ×1.118 | **×1.141** | +2.1 % |
| ρ_Si(5 nm) = \|E_Si\|/\|E_PEC\| | 0.0668 | **0.0682** | +2.1 % |
| bulk Si / bulk Au at 50 nm | ×0.693 | **×0.686** | −1.0 % |
| η_max(d = 50 nm, s_min = 5 nm, Si) | 271.4 | **279.9** | +3.1 % |
| 10 nm Si cap on Au at 5 nm † | ×1.133 | **×1.156** | +2.0 % |
| Si5/Au2 ×6 stack at 5 nm † | ×1.132 | **×1.154** | +2.0 % |

† Both plates coated — reproduced to 4 s.f. (legacy ε: ×1.1332 and ×1.1322 vs
the plan's ×1.133 and ×1.132) with `t1_envelope_review.tmm_E_per_A`. Worth
recording because the one-plate reading of the same words gives ×1.124, not
×1.133: the plan's §6b cells are the symmetric stack. The ε-driven shift is
stable at +2.0…2.1 % across every convention and every cap thickness from 2 to
100 nm. Independently obtained the same day, on the same new ε, by
`docs/t1-envelope-corollary-review.md` F3 (×1.156) — two sessions, two code
paths, same number.

**Everything §6b concluded survives, marginally strengthened.** The lever is
still small, still in-palette, still under the §3 envelope cap (which is itself
Si-dependent and moves ×1.275 → ×1.304 on the new model — see
`docs/t1-envelope-corollary-review.md` F3), and its sign still reverses with
gap. Two numbers to carry into the experiment:

- the pre-registered QC row `E_flat,Si/E_flat,Au` at 50 nm becomes
  **0.686 ± 10 %** (was 0.693);
- the G-CA gate for the Si rows becomes **η ≤ η_max(50, hod, Si) = 279.9**
  (was 271.4) — a *looser* gate, so no already-passing row is put at risk.

**The caveat's own arithmetic was wrong in sign.** The plan estimated the fix
by patching `epsf → 1` and found −1.35 %. That patch is not the correction: it
deletes the constant floor without restoring the UV/VUV oscillator strength
the single-oscillator form was standing in for. The properly transformed ε is
*higher* than the old one at ξ_c (1.609 vs 1.536) despite decaying to 1, and
lower below 8e15 — net **+2.07 %** at 5 nm. Model risk at ξ_c is now the
2.1 % V4 spread, i.e. small compared with the ×1.14 effect size. **§6b caveat 1
is closed.**

## 6. Scope

Zero temperature; bulk, isotropic, local response (the §5 nonlocality caveat
is untouched by this and still applies at s_min); float-zone/high-resistivity
c-Si at 25 °C, no free carriers, no doping, no surface oxide. Franta's paper
carries 10–500 K tables if the temperature lever is ever wanted. Gold and
silica models are unchanged — **`eps_au` and `eps_sio2` have not been audited
to this standard**, and `eps_sio2` also saturates above 1 at high ξ by
construction (a two-oscillator N-P form, so it does tend to 1 — but its UV
oscillator at 2.03e16 rad/s sits right at ξ_c and deserves the same treatment
before any SiO₂ closest-approach claim).
