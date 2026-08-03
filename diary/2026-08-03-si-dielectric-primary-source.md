---
tags: [diary, t1, casimir, materials, silicon, dielectric, lifshitz, kramers-kronig]
type: diary
date: 2026-08-03
---

# 2026-08-03 — Getting Si's ε(iξ) from actual measurements

CPU-only, no Docker, no SCUFF-EM. run-002 still owns the container and I did
not go near it. One task, `docs/t1-material-levers-plan.md` §6b caveat 1:
find and validate a primary Si ε(iξ) that tends to 1 as ξ→∞, for use at
ξ_c ≈ 3e16 rad/s.

Deliverables: `docs/t1-si-dielectric-reference.md`,
`scripts/t1_si_eps_ixi.py`, `data/materials/si/`,
`foundry/tests/test_si_dielectric.py` (9/9), plus §6b and the §0 ceiling
table restated and a STATE.md paragraph.

## What was actually wrong

The repo's Si was SCUFF-EM's `SiliconSlabs` example,
`ε = 1.035 + 10.835/(1+(ξ/6.6e15)²)`. Two defects, and I had the second one's
importance backwards going in.

The obvious one: it saturates at 1.035. A passive medium must go to 1; a
constant floor is a fitting device valid only below the oscillators it stands
in for. The one that actually bites: G-CA collapses every family ceiling onto
the closest-approach gap s_min = 5 nm, whose characteristic frequency is
ξ_c = c/2s = 3.0e16 rad/s — **4.5× the model's single resonance**. We were
reading a two-parameter fit far outside its range at precisely the point the
whole §6b lever is decided.

## The source

Not Palik in the end. `refractiveindex.info` carries **Franta et al., Appl.
Surf. Sci. 421, 405 (2017)** — a temperature-dependent dispersion model of
*float-zone* c-Si spanning **0.004–40 eV in one KK-consistent, sum-rule-
constrained fit**. Float zone means high resistivity means no free-carrier
term, which is the right sample class. Palik's Si chapter is a compilation
across groups with no enforced consistency at the seams; Franta is a single
fit with the sum rules imposed as constraints, so its ε₁ and ε₂ are mutually
consistent *by construction* — which is what makes the ε(0) closure test below
mean something. Above 40 eV: **Henke et al., ADNDT 54, 181 (1993)** (CXRO
`si.nff`), which carries the L- and K-shell edges.

Then ε(iξ) = 1 + (2/π)∫ω ε₂(ω)/(ω²+ξ²)dω, and a 4-oscillator
Ninham–Parsegian fit to the result (max error 0.029% over five decades) so the
thing stays a closed form and can go into a SCUFF `MATERIAL` block.

## Where to join the two sources — the one real judgement call

Below ~30 eV the Henke atomic tables ignore solid-state structure and
**overstate ε₂ by up to 4×** (2.72 vs 1.27 at 10 eV). Franta is measurement,
Henke is atomic theory, so Franta wins wherever it exists. The reward for
handing over at 40 eV rather than earlier: at the join the two independent
sources agree to **2.5%**. That agreement is not an input to anything — it is
free evidence that both are right there, and it is the check I would look at
first if this ever needs re-deriving.

## Validation

Four constraints that nothing in the construction was tuned to hit:

- **f-sum rule**: n_eff(30 keV) = 14.20 vs Z = 14 (+1.5%, the usual Henke
  overshoot).
- **Valence plasmon**: ħω_p for 4 e⁻/atom = 16.60 eV vs the measured c-Si bulk
  plasmon at 16.7 eV.
- **KK closure**: ε(iξ→0) = 11.6855 from the integral vs Franta's own
  ε₁(4 meV) = 11.6832 — **0.02%**. The two come from opposite halves of the
  dispersion relation, so this is a genuine closure, not a tautology.
- **Independent source**: the Klimchitskaya–Mostepanenko approximation
  (Palik-based KK of ρ = 1000 Ω·cm Si) agrees to **2.1%** across three
  decades — and disagrees only above 2e16 rad/s, exactly where its own 1.035
  floor takes over. Two different primary datasets, two different groups,
  agreeing where both are valid.

`scripts/t1_si_eps_ixi.py --validate` runs all of it as gated pass/fail.

## The thing worth remembering

**§6b's own estimate of this model risk had the wrong sign.**

The caveat sized the error by patching `epsf → 1` and reported "costs 1.35% at
5 nm". The correctly-sourced model does not cost 1.35% — it **buys 2.1%**.

The reason is worth spelling out: setting `epsf → 1` deletes the constant
floor without restoring the UV/VUV oscillator strength that the floor was
crudely standing in for. The real ε at ξ_c is **1.609**, not 1.536 — *higher*
than the old model, even though it decays to 1 while the old one never does.
The single-oscillator form was wrong in both directions at once (1.6–1.9% high
below 8e15, 4.5% low at ξ_c), and a one-parameter patch can only ever move one
of those.

So: **a single-parameter sensitivity patch is not a model-risk estimate. It is
direction-unreliable.** I have written that into §6b and STATE.md, because the
same reflex is available for `eps_au` and `eps_sio2`, neither of which has been
audited to this standard. SiO₂'s UV oscillator sits at 2.03e16 rad/s — right
on top of ξ_c — so it is the next one to do if any SiO₂ closest-approach claim
ever has to carry weight.

## Numbers of record

| quantity | was | now |
|---|---|---|
| ε_Si(i·3e16) | 1.536 | **1.609** |
| Si ceiling @ 5 nm | 2.3173e-4 J/m² | **2.3655e-4** |
| bulk Si / bulk Au @ 5 nm | ×1.118 | **×1.141** |
| Si(10 nm)/Au, both plates @ 5 nm | ×1.133 | **×1.156** |
| Si / Au @ 50 nm | ×0.693 | **×0.686** |
| η_max(50 nm, s=5 nm, Si) | 271.4 | **279.9** |

Every §6b conclusion survives: small, in-palette, firewall-clean, sign still
reverses with gap, still under the envelope cap. It is just a slightly better
lever than the plan thought, measured with a model I would now defend.

## Two loose ends, neither mine

1. The plan's ×1.133 does not reproduce in the one-plate convention (that
   gives ×1.124). It reproduces to 4 s.f. as the **both-plates** symmetric
   stack — worth recording because the prose doesn't say which. Confirmed
   independently, on the same new ε and via a different code path, by the
   parallel session writing `docs/t1-envelope-corollary-review.md` (F3 gets
   ×1.156 too). Nice to have two implementations land on the same number.
2. `foundry/tests/test_multilayer.py::test_nlayer_zero_layers_matches_bare_substrate`
   **fails, and it is not mine** — it compares an Au-upper/Si-substrate
   configuration against a symmetric Si/Si one and they are not the same
   quantity. It fails identically under `eps_si_legacy`, so it predates this
   change; the file is another session's uncommitted work-in-progress, so I
   left it alone rather than editing under them. Flagged, not fixed. The fix
   is to pass `EPS["Si"]` as the upper half-space.
