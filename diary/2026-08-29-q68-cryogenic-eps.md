---
tags: [diary, t1, q-68, casimir, lifshitz, cryogenic, iridium, gold, superconductors, null-result]
type: diary
date: 2026-08-29
author: Physicist (Opus)
task: Q-68 — low-T optical constants of Ir/Au/Nb/Ta/V (2010–2026) and the 0.7 nm Lifshitz floor
verdict: GATE FIRES (+0.05 orders) — cryogenic operation is cost-only
---

# Q-68 — we cooled the model to 4 K and the floor did not move

## What was asked

Does running T1 cold help? Specifically: find low-temperature (T < 50 K)
optical constants for iridium, gold and the candidate superconductors Nb, Ta,
V across 2010–2026; for anything with extractable ε, recompute the
parallel-plate Lifshitz floor at s = 0.7 nm against the room-temperature
baseline; fire a pre-registered gate at +0.05 orders.

## What happened

Two things, and the second one is the interesting one.

**First, the data does not exist.** For iridium the empty set that P3a found
for room-temperature ε₂ in the 10–25 eV band turns out to extend all the way
down in temperature: arXiv 2010–2026 returns **zero** for `iridium AND
ellipsometry`, **zero** for `iridium AND cryogenic AND optical`, **zero** for
`iridium AND "low temperature" AND optical`, against a green control of 304
iridium papers. The two hits for `iridium AND "4 K"` are pyrochlore iridates
and Sr₂IrO₄ — correlated oxides, not the metal. Gold is barely better: every
cryogenic query is zero, and the single genuinely cryogenic gold dataset that
exists anywhere is **Weaver et al. 1981**, a Physik Daten volume from
*forty-five years ago*, which is outside the requested window and which we
only know is cryogenic because Olmon's 2012 PRB says so in passing. Tantalum
and vanadium are worse than empty — every "vanadium optical constants" hit is
VO₂ metal-insulator-transition work, which is a different question wearing the
same words.

So the naive version of this task — digitise the tables, redo the integral —
had nothing to digitise. That could have been the report. It would have been a
weak report, because "no data" is not the same as "no effect".

**Second, the effect is bounded without the data.** The thing that made this
tractable is an identity that I did not expect to be so clean:

    ε(iξ) = ε_core + ω_p²/(ξ(ξ+γ))   --- γ → 0 --->   ε_core + ω_p²/ξ²

The γ → 0 limit of a Drude metal **is** the T = 0 two-fluid superconductor —
the London/plasma dielectric function, all carriers condensed and lossless.
That single line collapses two of the three cryogenic mechanisms into one
number. Whatever cooling does to the scattering rate, and whatever
condensation does to the carriers, neither can push ε(iξ) past the γ = 0
curve. So `|E(γ=0)| / |E(γ=γ₀)|` is a ceiling, and it needs no Nb, Ta or V
optical data to evaluate — which is fortunate, because there isn't any.

At 0.7 nm that ceiling is **+0.0016 orders**. Sixteen ten-thousandths.

Adding thermal lattice contraction (which, notably, the Casimir literature
routinely *neglects* — Bimonte says so explicitly) gets the maximum physical
number to **+0.0037 orders** for gold, **+0.0019** for iridium. The gate was
+0.05. It fires by a factor of 13.5.

And above the Drude ceiling there is still a model-free bracket: override the
Fresnel coefficients below a cutoff to |r| = 1 or to 0. Since |r| ≤ 1 for any
passive medium, that brackets literally any modification of ε below that
cutoff — Mattis-Bardeen, strong coupling, anomalous skin effect, anything
anyone might discover. At the real BCS gap edges (Al through NbTiN, 0.36 to
4.31 meV) the bracket is **±1e-04 to ±4e-04 orders**.

## Why the answer is so small — one line

At 0.7 nm the Lifshitz integrand lives at ξ ~ c/2s = 2.1×10¹⁷ rad/s. Every
cryogenic energy scale — the residual scattering rate, the BCS gap, k_BT —
sits five to six orders of magnitude below that. Bimonte writes it as "the
transition modifies the optical properties only for frequencies of order
k_BT_c/ℏ, which is a very small fraction of the spectrum that contributes";
for submicron gaps he calls it "tens of thousands times smaller". At 0.7 nm
it is a hundred times worse than that. **T1's whole programme is pushing s
down, which pushes ξ_c up, which makes this lever weaker every step we take.**

## What I checked myself against

I did not want to hand back a null that rested only on my own integral, so it
is anchored three ways:

- **Bimonte, PRA 99, 052507 (2019)**: Mattis-Bardeen Casimir, ΔP/|P| = 8×10⁻⁵
  for Au–NbTiN at 100 nm. Also — and this is the useful bit — he shows the
  two-fluid model *overestimates* the true effect by more than 500×. So my
  ceiling is not just an upper bound, it is a generous one.
- **Norte et al., PRL 121, 030405 (2018)**: they built the experiment and
  measured a **null** across T_c. Bimonte later showed the expected signal was
  250× below their sensitivity, so the null is a confirmation, not a miss.
- **arXiv:2504.10579 (2025)**: the largest signal anyone has ever reported,
  −0.65 mPa on NbTiN at 190 nm, ~10⁻³ fractional. Even taking that at face
  value — and its own authors flag it as bigger than theory and unexplained —
  it is a hundred times under our gate.

Three independent groups, one theoretical and two experimental, all landing in
the same place I did. That is about as good as a null gets.

## The unplanned find

Olmon 2012, footnote 18: *"Note that Ordal tabulates data from Weaver et al.,
but significantly abbreviates it, and neglects to mention the measurement
temperature of T = 4.2 K."*

We have `data/materials/au/ordal-1987-au.txt` on disk. So part of a file in
our own materials tree is a 4.2 K dataset with the temperature filed off.

I went and checked rather than assumed: `t1_au_eps_ixi.py` uses that file
**only** in gate V1 (the far-IR Drude closure check below 0.06 eV) and never
in a spine — `build()` assembles from Olmon-TS / Hagemann / Henke. So the
corrected-Au reference is not contaminated and nothing on the record moves.
But if a future audit ever promotes Ordal to a spine it would silently blend a
cryogenic branch into a 300 K assembly, so it is written down. (The delicious
part: per §4, if it *did* happen, the error would be ~10⁻³ orders. The bug
would be real and the consequence would be nothing.)

## Two tooling lessons that cost me two full re-runs

Both are the same failure mode — an API that answers your question with
something other than the answer, and does not tell you.

1. **arXiv's API returns HTTP 500 for `max_results=0`.** My first battery of
   47 queries came back 47/47 `ERR`, and the retry loop then earned an HTTP
   429 IP block that took a 90-second backoff to clear. The important
   discipline: **a 500 is not a zero.** I threw the log away rather than let
   any of it into the report. Use `max_results=1` and 8-second spacing.
2. **OpenAlex's `search=` parameter is relevance-fuzzy, not boolean.**
   `iridium AND "optical constants"` returns **446** results whose top hits
   are OLED chemistry. The same query through
   `filter=title_and_abstract.search:` returns **11**, all actually about
   iridium optics. I ran the whole battery on the fuzzy form first and the
   counts were meaningless — large, plausible, and wrong. Discarded and re-run.

The Q-9/P3a control methodology is what caught both: every zero I report sits
next to a non-zero control sharing its conjuncts. When *every* control came
back dead, that was the tell.

## Verdict and disposition

**Cryogenic operation is cost-only.** It buys lower thermal and Johnson
noise, cryopumped surface cleanliness, and less expansion mismatch at a 0.7 nm
gap. Those are real reasons every precision Casimir group cools. None of them
is energy density, and they come attached to a cryostat.

- **Ir cryogenic ε: closed by physics, not by absence of data.** Unlike the
  P3 room-temperature ε₂ watch, this one does not need re-opening when new
  measurements land — even a perfect 4 K iridium ellipsometry dataset is
  bounded at ≤ +0.002 orders. Re-open only for an eV-scale change on cooling,
  which would be new physics.
- **Nb/Ta/V: not added to the palette on cryogenic grounds.** If anyone wants
  them it has to be a room-temperature material-screen argument — and there
  is no Lifshitz-usable Ta or V metal ε set either, so that is a different
  hole for a different day.
- No SCUFF run made; none warranted. **12.64 / 15.24 untouched.** No frozen
  document edited.

For scale, since that is what this project is about: the maximum enhancement
found is 0.0037 orders against a 30-order portal gap. That is **0.012 %** of
the problem. Twelve thousandths of one percent. It is worth knowing precisely
because it is the kind of idea that sounds like it should work.

## Artifacts

- Report: `data/research/agent_reports/theorist/2026-08-29-q68-cryogenic-ir.md`
- Script: `scripts/t1_q68_cryogenic_eps.py` (`--check` = 12 gates, PASS, ~2 s;
  `--all` ~5 min)
- Lit scripts: `scripts/q68_lit_arxiv.py`, `scripts/q68_lit_openalex.py`
- Artifacts: `data/artifacts/q68/{floor.json, arxiv_battery.log,
  arxiv_queries.json, openalex_queries.json, unpaywall.json}`
- F1–F4 clean: static T = 0 Lifshitz throughout, no cycle, no cooling loop,
  no QI claim anywhere; F3 exercised as gate P7 (all energies finite and
  negative).
