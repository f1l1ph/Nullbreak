---
tags: [decision, t1, materials, epsilon-model, q97, q95]
type: decision
status: active
date: 2026-08-31
supersedes: none
---

# Au ε-model ruling: damping axis closed; the record Au model is ×1.9 low at T1 gaps, and it stays in place for now

**Authority:** Filip's 2026-07-31 directive (scientific/QC rulings with
precedent decided directly, written down, not bounced). Precedent:
`2026-08-29-q67-scuff-xi-rule-ruling`, `2026-08-30-q82-hyperbolic-axis-closed`.
**Evidence:** `data/artifacts/q97_damping_screen/report.md`, script
`scripts/t1_q97_au_damping.py` (11/11 gates PASS, 3.9 s), STATE Q-97 header.

## Ruling 1 — the damping (γ) axis is CLOSED by measurement

γ enters the imaginary axis only through the ratio γ/ξ, which is 6–9e-3 at
the band-weighted median of the Casimir integrand (4.04 eV at 5 nm, 5.62 eV at
0.7 nm). Removing damping entirely — γ = 0, the absolute physical ceiling —
buys **+0.00176 orders at 5 nm and +0.00164 at 0.7 nm**. The full γ = 0 → γ×10
span is 0.0165 orders and is one-signed *downwards*: more damping always costs,
less damping saturates immediately.

This reproduces, on a different material and through a different script, the
frozen finite-T Ir result (γ = 0 ceiling +2.2241e-3 / +1.6488e-3 orders).

**Consequence: do not dispatch further tasks against material damping as a
supply lever.** It is bounded at under 0.002 orders of upside against a
12.6356-order gap. Reopening requires a mechanism that is not a γ in a Drude
denominator.

## Ruling 2 — `lifshitz_ref.eps_au` STAYS as the model of record, for now

The repo's pin-carrying Au model is Drude-only and is measurably **×1.9 low**
in |E| at 5 nm and ×2.4 low at 0.7 nm, because it retains only 40–52 % of the
true ε−1 at the band-weighted median. That is not in dispute: it is confirmed
by two independent models — Rakić 1998's published Lorentz–Drude fit (a strict
lower bracket, 5.85 of 79 electrons) and the repo's own primary-source KK fit.

It is nevertheless **not replaced today**, because the obvious replacement
(`t1_au_eps_ixi.eps_au_fit`) currently fails its own validation battery
(§ Ruling 3). Replacing a known-wrong model with an unvalidated one is not an
improvement. The record Au model is therefore retained and **relabelled**: it
is a documented ×1.9-low approximation at T1 gaps, valid to 2–6 % at
100 nm–3 µm where it was originally anchored (Lambrecht–Reynaud).

**This costs the mission nothing.** The floor and the band are pure-Ir
quantities and are provably invariant to the Au model (gate G7: a ×1e3
perturbation of `eps_au` leaves both Ir anchors bit-identical). The Ir model
already carries four interband oscillators and is audit-grade (19/19).

## Ruling 3 — `eps_au_fit` is BLOCKED from promotion pending re-audit

`python scripts/t1_au_eps_ixi.py --validate` exits 1: V9's Hamaker anchor
gives A_H(Au) = 5.154e-19 J = ×1.283 of Tolias 2020's 4.018e-19, against a
0.90–1.12 gate. The 2026-08-06 Ir-promotion audit records the Au audit's own
value as 4.02e-19, so this is a regression, not a mis-stated gate. Diagnosis
(Q-97, no fix attempted): it is not quadrature (identical to 5 s.f. on a ξ grid
to 1e21); the probe is not d-stationary (5.27e-19 at 0.3 nm → 4.59e-19 at
2.0 nm) despite the docstring claiming convergence by 1 nm, so the gate is
ill-posed as written independently of the model; and the file disagrees with
itself on whether it is a 3- or 4-oscillator fit.

**No Au number from `eps_au_fit` enters a frozen doc, a ceiling table or
`lifshitz_ref.EPS` until this is discharged.** Q-97's own verdict is exempt
because every one of its conclusions also holds on the Rakić lower bracket,
which touches neither that file's data nor its KK code.

## Ruling 4 — three frozen Au-facing statements are model artefacts

Flagged for annotation by their owners when next touched. **Not rewritten by
Q-97, not deleted** (repo convention: superseded, never deleted). None is
headroom; two move adversely for T1.

| statement | location | status under primary Au |
|---|---|---|
| envelope corollary {Au, SiO₂} = ×1.025 | `docs/t1-material-levers-plan.md` §3 | **tightens to ×1.000 exactly** — SiO₂ never overtakes a gold with interband strength, so the pointwise envelope *is* Au |
| Si lever = ×1.141 vs Au at 5 nm | `docs/t1-material-levers-plan.md` §6b | **reverses to ×0.599** — §6b's premise "ε_Au(i·3e16) ≈ 1.21" reads 2.60 on primary data |
| Au-vs-Ir free-surface `delta_eff` contrast ×17 | Q-95, STATE line 12 | **91.6 % artefact** — collapses to ×2.3 when Au gets its own ε_b through the same code path. Q-95's author already flagged this; it is now quantified |

The Ir-over-Au material margin also collapses (0.299 → 0.019 orders at 5 nm;
0.387 → 0.0016 at 0.7 nm). **Ir remains the correct choice — it is still the
best material on the palette — but the margin over Au is ~0.2 %, not ×2.**
Anyone relaying "Ir beats Au by a factor two" is relaying the artefact.

## What this does not change

12.6356 / ±0.1411 / 15.24 / u\* — all four verified invariant, structurally
and behaviourally. F1–F4 clean, no F3. The gap is unchanged and no new lever
was found; one more axis was closed by measurement.
