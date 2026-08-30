---
tags: [decision, t1, casimir, lifshitz, metamaterial, anisotropy, hbn, multilayer, bound, q82, m04]
type: decision
status: active
date: 2026-08-30
---

# Q-82 — the flat-structuring lemma: hyperbolic metamaterials cannot beat the best constituent

**Authority:** Filip's 2026-07-31 directive delegates scientific rulings with
precedent to Claude directly. Precedent: `2026-08-30` Q-81 (axis closed by a
kill bound), Q-75 (strain axis closed by a bound rather than a ladder), Q-78
(topology priced and closed). This note records a directional closure and the
lemma it establishes; it is the ruling, not a proposal.

## The decision

**The hyperbolic / anisotropic optical-engineering axis is CLOSED for T1, by a
bound, at the class level.** It is not a screen result that a better candidate
could overturn. It is a theorem about what the Lifshitz integrand can see.

Supremum over the entire in-scope design space:

| gap | bound on every arrangement | best real candidate |
|---|---|---|
| s = 5 nm | **+0.00014 orders** | −0.0096 orders |
| s = 0.7 nm (LOCAL) | **+0.00004 orders** | −0.0009 orders |

Gate was +0.5 orders. Missed by a factor of 3600.

## Why it is a bound and not a screen

Three steps, all in report §4.

1. **There is no hyperbolic band on the imaginary axis.** Hyperbolic
   dispersion is defined by Re ε_∥ and Re ε_⊥ carrying opposite signs. After
   the Wick rotation every passive ε(iξ) is Herglotz — real, ≥ 1, monotone
   decreasing. The hyperboloid isofrequency surface and the large-wavevector
   mode divergence that make HMMs interesting are simply not present in the
   quantity being integrated.

2. **Anisotropy is a strict loss.** What survives is uniaxial ε_o ≠ ε_e,
   entering the TM surface admittance as
   `Y_TM = sqrt(ε_o ε_e) / sqrt(ε_e ξ²/c² + k²)`, which is increasing in
   *both* components. At a fixed ceiling E on each component the admittance is
   maximised at ε_o = ε_e = E — by the **isotropic** material. Making
   ε_∥ ≫ ε_⊥ can only lose.

3. **Layering is a squeeze.** The stack surface admittance obeys the
   transmission-line recursion `Y ← Y_j (Y + Y_j T)/(Y_j + Y T)`,
   `T = tanh(κ_j t_j) ∈ (0,1)`, which for positive admittances always returns
   a value *between* `Y_j` and `Y`. By induction the stack lies between its
   minimum and maximum layer. Substrate, layer count, thickness and ordering
   cannot escape it.

Together: **|E_stack| ≤ |E| of the pointwise-best constituent**, with
retardation, for arbitrary anisotropy and arbitrary layering. Verified
pointwise against nine trial stacks on a 60×60 (ξ, k) grid (max excess
0.00e+00 TM, 7.6e−17 TE).

## The lemma this establishes (named, for Q-83 / M-04)

> **FLAT-STRUCTURING LEMMA.** For two half-spaces separated by a vacuum gap,
> where one side is any flat 1-D structure — periodic, aperiodic or graded
> multilayer; arbitrary coating; hyperbolic metamaterial; any uniaxial crystal
> at any optic-axis orientation — built from a material set M, the T = 0
> Lifshitz energy magnitude is bounded above by that of a homogeneous
> half-space carrying the pointwise envelope
> ε_env(ξ) = max_{m ∈ M} ε_m(iξ).
>
> **Corollary: for flat geometries, the T1 supply lever is a MATERIAL
> problem, not a STRUCTURING problem.**

Q-51 (graphene overlayer), Q-52 (MoS₂ overlayer), Q-70 (oxide passivation) are
all special cases and are re-derived by it. The only structural freedom left
open is **lateral** structuring — gratings, corrugation, 3-D interlocking —
which Q-66 and Q-78 bound separately.

Recommend Q-83 cite report §4 as a named lemma in the M-04 wall proof. It is
the strongest form of the "no structuring lever" leg currently on record.

## What this decision does NOT close

- **Lateral structuring.** Different bound, different track (Q-66/Q-78).
- **The material search itself.** The lemma bounds *mixtures and arrangements*
  of {Au, Si, SiO₂, hBN, Ir}. A hypothetical constituent with ε(iξ) > ε_Ir
  across 1–35 eV would move the envelope. Q-9, Q-51/Q-52 and Q-81 have
  progressively closed that search; the envelope machinery built here is the
  right tool to reuse for any future candidate — one ε(iξ) curve in, one bound
  out.
- **Nonlocal corrections in the layers.** All candidate rows here are local.
  Since nonlocal corrections are strictly suppressive (Q-4/N3), the negative
  verdict is one-sidedly safe: a suppression cannot rescue a loser.

## Method rulings folded in

- **EMT is not decision-grade at our gaps and was not used as such.** Hu, Wu,
  Ge & Huang, *J. Appl. Phys.* **134**, 093102 (2023), DOI 10.1063/5.0168064:
  EMT is accurate for Casimir only when gap ≳ 100 × unit-cell period. Fab
  min feature 5 nm ⇒ period ≥ 10 nm ⇒ required gap ≳ 1 µm ⇒ short by **2.30
  orders at 5 nm and 3.15 orders at 0.7 nm**. All EMT rows are flagged
  heuristic-only. The exact method for a flat stack is the layer-resolved
  Lifshitz TMM, and that is what decided every number.
- **New, and worth keeping:** the EMT error direction, which the Hu abstract
  does not give. Against the exact TMM for the same 50 % Au 5/5 nm structure,
  EMT **understates** |E| by −10.1 % (5 nm) and −11.3 % (0.7 nm), because the
  real stack presents the gap a slab of *pure Au* that the near field cannot
  see past.
- **No mismatched-baseline multiple is quoted anywhere.** The 2026-08-03
  frozen negative — no published HMM Casimir enhancement versus a same-gap
  bulk-metal baseline exists — was re-tested against the one genuinely
  on-topic paper (Hu, Wu, Liu & Huang, *Nanophotonics* **13**(16), 2983
  (2024), gold OA, read in full). Its enhancement is in-band vs out-of-band
  spectral density at d = 50 nm on the real axis, with no metal baseline. The
  frozen negative survives and is stronger.

## New reusable tool

A **two-constraint kill bound** on ε(iξ) requiring no ε₂ table: with
S(ω) = ω ε₂(ω) ≥ 0, the f-sum ((2/π)∫S dω = ω_p²) and the static sum
((2/π)∫S/ω² dω = ε(0) − 1) plus concavity of the kernel in u = 1/ω² give, by
Jensen,

```
ε(iξ) ≤ 1 + ω_p² / (ξ² + ω_p²/(ε(0) − 1))
```

tight, attained by the single-oscillator material with the same two moments.
Inputs: density, valence-electron count, one measured static permittivity.
Used here to close hBN without inventing a dielectric model. Reuse it for any
future candidate lacking machine-readable optical data.

## Records

`|E_flat,Ir(5 nm)| = 4.12925e-4 J/m²`, `u* = 1.4559003e7 J/m³`, `12.6356`,
`±0.1411`, `15.24` — **all untouched.** No escalation, no re-pin.

Every 0.7 nm number produced under this decision is **LOCAL** and is not
comparable to the certified nonlocal floor `u*`; it is comparable only to the
other local rows computed with the same machinery, which is all a
candidate-vs-Ir screen requires.

## Provenance

- Report: `data/research/agent_reports/theorist/2026-08-30-q82-hyperbolic-casimir.md`
- Gate: `scripts/t1_hyperbolic_screen.py --check` — 28 gates, 28 PASS, ~90 s,
  CPU-only, no Docker
- Artifact: `data/artifacts/q82/hyperbolic_screen.json`, `.log`
- Diary: `diary/2026-08-30-q82-hyperbolic-casimir.md`
- Firewall: F1/F3 clean by construction (passive dielectric response, static
  T = 0 Lifshitz, no extraction, no QI claim). One F1-rejected TechRxiv
  preprint re-encountered in the literature sweep and re-rejected.
