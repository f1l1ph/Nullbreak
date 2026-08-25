---
tags: [t1, casimir, iridium, feibelman, systematic, p2, theorist]
type: diary
date: 2026-08-25
---

# 2026-08-25 — P2: Feibelman d-parameters for Ir (CPU-only, no Docker)

Task from the roadmap: replace the rigid ±0.1 nm reflection-plane proxy — the
dominant systematic on the 12.64-order floor number — with the real Feibelman
d-parameter physics for iridium. Pre-registered as a *systematic, not a
lever*, expected value 0 on the headline. It behaved exactly like that, which
is the good outcome.

## What the literature actually yielded

Nothing for iridium. That is the honest headline and it took six papers to
establish properly. The whole published d-parameter inventory is:

* jellium — Al, Na, alkalis (TD-DFT, since the 1980s);
* Ag/Au/Cu × (111)/(100) — one atomistic ALP-RPA calculation (Optica 2021);
* Au–air — one broadband ellipsometric *measurement* (PNAS 2025);
* Na + Ag(100) + Ag(111) — the only Casimir-specific application
  (Zhang & Ding, PRL 2025, the paper the levers plan already cites).

The clincher is the 2025 community **Roadmap on Nonlocality**
(arXiv:2503.00519, 169 pp, read): it has a whole chapter on Feibelman
parameters, says out loud that "the values … are not prescribed by the
framework itself. For real materials, they must be obtained by experimental
measurements or other sophisticated theoretical modeling", and the word
*iridium* appears **zero times in 612 k characters**. No 5d transition metal
has d-parameters at all. Filed as RIG-P2 for a future TD-DFT rig, priced
honestly as an error-bar job.

## What I could still do — and the part that turned out to matter

Rather than fabricate a central value, I derived what the d-parameter
boundary condition *does* to the Lifshitz integral, and it is not what a
rigid plane shift does. Expanding the retarded d-parameter Fresnel
coefficients (Gonçalves 2020 Eq. 1) to first order gives a closed, pole-free,
(ξ,k)-resolved plane displacement:

```
delta_TM(xi,k) = [eps k^2 d_perp + kappa_m^2 d_par] / [k^2 (eps+1) + eps (xi/c)^2]
delta_TE(xi,k) = d_par                     (exactly, everywhere)
```

Two things fell out of that, and both are now CI pins:

1. **`d⊥ = d∥ = δ` reproduces the rigid shift EXACTLY** (3.8e-16 on the
   energies, 3.3e-16 pointwise). So the repo's proxy isn't wrong — it is the
   d-parameter formalism at one specific, unphysical corner of the parameter
   space. That also nails the sign convention once and for all:
   repo `shift` (into the bulk) = `−d⊥`.
2. **A charge-neutral surface has `d∥ = 0`**, and then TE stops responding
   altogether and TM only responds through a weight `ε/(ε+1) < 1`. Worth a
   flat ×0.82 on the band at every gap.

Then the Kramers–Kronig requirement `d⊥(iξ→∞) = 0` — which a rigid shift
violates by construction — costs another ×0.35 at the 0.7 nm floor, because
`ξ_c = c/2s = 141 eV` is 15.7× above Ir's `ħω_p = 8.97 eV`. Nice accident:
imposing that on the LRA closed form of Mortensen 2021 Eq. (13) forces
`a = z0`, which *also* makes the same model's `d∥ = z0 − a = 0`. The two
constraints agree, so the model collapses to one free parameter — the only
one that doesn't exist for Ir.

## Numbers

`|E_flat,Ir|` band at ±1 Å of surface uncertainty:

| s (nm) | rigid (current) | d-par, dispersive |
|---|---|---|
| 0.70 | −40.4% / +98.7% | **−14.9% / +25.2%** |
| 5.00 | −8.5% / +9.7% | **−3.1% / +3.4%** |

Equivalent rigid shift for `|d⊥| = 1 Å` at the floor: **0.029 nm**, vs the
0.1 nm the record assumes. Floor bracket **12.25–13.01 → 12.53–12.74**, i.e.
±0.38 orders → ±0.11. And the sign argument (spill-in for bound-screened,
high-work-function metals — Ir has `ε_b(0) = 76` and `W = 5.27 eV`) makes it
one-sided *downward*: the floor gets slightly worse, not better. Which is the
direction a firewall should like.

## Two things I found by accident

* **N8's own band is asymmetric in a way it shouldn't be.** Its `+141.9%`
  upper edge at 0.7 nm holds the tunneling suppression fixed while shrinking
  the effective gap to 0.5 nm. Re-charge tunneling at `s_eff` and that edge
  drops to `+82.5%`. The lower edge barely moves. Flagged for the floor-table
  owner; not corrected (frozen doc).
* **The as-published rational form has a spurious pole at `q|d⊥| ≈ 1`,** and
  a 0.7 nm gap with 3 Å d-parameters reaches it. Burned ~30 minutes on
  `+4e9%` energies before I recognised it as physics-of-the-model rather than
  a bug: the gradient expansion simply has nothing to say there. Fixed by
  working with the equivalent-shift form (exact in the rigid limit, `|r| ≤ 1`
  by construction) and carrying the rational form only as a cross-check
  behind a `q|d| ≤ 0.5` validity mask. The two agree to 0.4% at 0.7 nm.

## Lessons

* When a leading-order boundary condition blows up, check whether you left
  its validity domain before you debug the code. `q|d| ~ 1` was written on
  the tin.
* Resumming `r₀·exp(r_d/r₀ − 1)` is a trap when `r₀ → 0`; the same
  resummation done on the *linearised* ratio (which has a closed form with
  the zeroth-order denominator) is bounded, pole-free, and exact in the
  rigid limit. Worth remembering next time a Fresnel correction needs
  exponentiating.
* Checking `Im d⊥ ≥ 0` would have "proved" every metal enhances Casimir at
  imaginary frequency. Passivity for d-parameters is `Im(ω d⊥⟦1/ε⟧) ≥ 0`, not
  `Im d⊥ ≥ 0` — the ⟦1/ε⟧ flips sign across the plasma edge. Caught it by
  reading the measurement paper's Eq. (4a) instead of assuming.

## Deliverables

* `data/research/agent_reports/theorist/2026-08-25-feibelman-ir.md`
* `scripts/t1_feibelman_ir.py` (11 pins, `--check` ~4 s; `--all` ~60 s)
* `data/artifacts/t1_feibelman_ir.json`
* STATE.md prepended. `diary/_index.md` is dirty/owned by a concurrent
  session — **not** indexed, per the task spec.

No Docker touched. No frozen doc edited. F1–F4 clean: static `T = 0`
equilibrium Casimir throughout, no sampling time, no Ford–Roman quantity, and
the branch that would make |E| larger is the branch the literature disfavours.
