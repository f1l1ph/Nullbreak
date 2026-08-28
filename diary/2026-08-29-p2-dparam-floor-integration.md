---
tags: [diary, t1, p2, q39, n8, feibelman, d-parameters, iridium, floor, f3]
date: 2026-08-29
---

# 2026-08-29 — the mirror plane stops being a guess

Task via Mike: take the per-ξ iridium d-parameters that the previous P2 task
computed and actually *put them into the floor*. `scripts/t1_floor_volumetric.py`
had been charging the reflection-plane systematic as a rigid ±0.1 nm/surface
displacement since N8 §7.2 — a material-blind proxy chosen when there was no
iridium surface-response number to use. Replace it with the measured/computed
d-parameters, keep the old mode behind a flag, re-run the 0.7 nm record path
(SRM + worst tunneling), and report against the old band. CPU-only, no Docker.

## Headline

**Both pre-registered falsifiers pass with margin. Central 12.6356 unchanged;
the band tightens ×2.17, from 12.3745–12.9874 (±0.3064) to 12.5038–12.7861
(±0.1411).**

The new content is the part the proxy structurally could not deliver: a
**sign**. All four screened, material-informed models put iridium's reflection
plane further *into* the metal, so the floor is 0.079–0.140 orders **deeper**
(worse) than the record — one-sided, small, and now quantified instead of
guessed at.

## The thing I did not expect

The record path already applies a plane shift: the N3 SRM nonlocal correction,
+0.0031266 nm/surface. The d-parameter row extracted from that very same SRM
machinery (M4) comes out at +0.003385 nm — +8.3 %. Two consequences, one
comfortable and one not:

* **Comfortable:** it proves the accounting. A d-parameter is an *absolute*
  plane location including bulk nonlocality, so charging δ_eq on top of δ_SRM
  would double-count. M4 landing on δ_SRM shows the record already charges the
  M4 row, so δ_eq *replaces* rather than augments. That is measured, not
  assumed, and it is now the header comment.
* **Not comfortable:** M4 is explicitly a **lower bound** (no surface density
  profile, bulk longitudinal nonlocality only). So the floor of record has been
  sitting on the most optimistic member of the d-parameter family all along,
  without anyone having said so. The better-founded rows are 8–15× further out.

## Two accounting bugs found while wiring it up

1. **The old band was not the same model as the record it banded.** The
   `record()` band rows minimised over the three tunneling variants at the
   **film** γ_t only, while `u_of` takes the full maximin over 3 variants × 3
   γ_t rungs. At the record plane that is a 5.5 % inconsistency — the band's
   shift-zero point did not equal u\*. The new `u_at_shift` uses the full
   maximin, and pin **P11 asserts `u_at_shift(δ_SRM) == u_of(srm=True)` to
   dev 0.00e+00**. Now the band is provably the record model evaluated at a
   different plane, which is the only thing that makes the ratios meaningful.
2. **I walked straight into the Q-39 argparse trap, the one that is written
   down in STATE.** A bare `--json` with `const=<committed N8 path>` fired from
   the `--dparam` pathway and clobbered
   `data/artifacts/n8/t1_floor_volumetric.json` with a stripped payload. Caught
   within one command by `git status`, restored with `git checkout`. Lesson
   applied structurally rather than by care: the const is now a sentinel
   resolved per pathway, **and** the script hard-refuses (rc 2) to write the N8
   artifact from a pathway that did not recompute it. A documented trap that
   still catches the next person is a missing guard, not a missing warning.

## The F3 flag, honestly

The brief set a sign-risk gate at "the conservative palette ±0.11". There is no
±0.11 anywhere in the frozen record — the neighbours are ±0.1 nm (the rigid
proxy), 0.08423 nm (Q-39's Ir palette bound at 1 Å), ±0.15 nm (Q-39's
material-specific-bounds trigger), and ±0.307 / ±0.253 *orders* (the report's
band half-widths). So I evaluated both readings rather than picking the
flattering one:

* **shift currency — CLEAR.** max |δ_eq| = 0.04574 nm, inside the Q-39 bound
  and inside the old proxy. Nothing widened; every material-aware displacement
  is smaller than the number it replaces, at every gap, for every model.
* **orders — FIRES**, ±0.1411 > 0.11. Reported as raised. But the comparison
  it invites is 0.1411 against the previous 0.3064, i.e. a narrowing, and the
  row that pushes it over is M3 HDM native — the model with *no free
  amplitude*. The flag is raised by being conservative.

The genuine sign risk is a different object and is flagged separately: the
unscreened Persson–Zaremba jellium row **M5** is the only model that puts the
plane into the gap and raises |E| (12.5052, −0.1304 orders). Iridium's fitted
conduction gas is r_s = 3.02, exactly the row those constants belong to, so it
cannot be waved away — it is contradicted by every screened estimate and by
both published Ag facets, and it is on the record as a band edge and **never as
headroom**. Pin P13 asserts it is the only |E|-increasing row.

## Detail that earns its place

t\* re-optimised at the shifted plane drifts 0.5203 → 0.5934 nm (M2) and
0.6490 nm (M3) — the physical film has to grow to keep the same *optical*
thickness — but recovers only 0.0024 / 0.0077 orders. The band is not an
artefact of a stale t. Side effect worth noting: that pushes t\* from 2.35 to
2.68–2.93 Ir(111) monolayers, closer to but still under the 3 ML continuity
floor, so it does not repair the buildability flag that separates 12.64 from
15.24.

## State

14 pins PASS (~23 s, four new: P11 bit-exact record path, P12 live δ_eq ≡
committed Q-39 artifact to 0.0e+00, P13 F3 direction, P14 palette
conservativeness). Fast suite 109 passed, 3 deselected. Central 12.64 and
buildable 15.24 untouched, no frozen doc edited, N8 artifact byte-verified
unchanged. Static T = 0 throughout — no sampling function, no QI claim; F1/F2/F4
untouched. Report
`data/research/agent_reports/theorist/2026-08-29-p2-dparam-integrated.md`;
artifact `data/artifacts/p2-dparam/floor_dparam.json`.
