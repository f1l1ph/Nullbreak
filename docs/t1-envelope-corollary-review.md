---
tags: [foundry, t1, materials, review, bound, g-ca, casimir]
type: review
date: 2026-08-03
status: active
reviews: docs/t1-material-levers-plan.md §3
anchor: data/research/agent_reports/theorist/2026-08-02_report.md §1.3
script: scripts/t1_envelope_review.py
---

# Independent review — the §3 envelope corollary

**Verdict: CONFIRMED.** Both headline numbers reproduce, the derivation is
sound, and the corollary survives a 3321-configuration falsification attempt.
Five clarifications are attached; **one of them (F1) is load-bearing for the
next container run**, one (F4) affects how the T1-ML demotion should be
worded, and one (F3) means **×1.275 is already superseded — cite ×1.304**
following the same-day replacement of the repo's Si `ε(iξ)` model. The
{Au,SiO₂} = ×1.025 number is unaffected and may be cited as-is.

The corollary was flagged in that doc's own honesty notes as "new this pass
… **no independent review** — flag accordingly if cited elsewhere." This
document is that review, per the Month-1 CPU-only item in §8. CPU-only, no
Docker, no SCUFF-EM (run-002 still owns the container).

## 0. What was reviewed

> Define `ε_env(iξ) = max_m ε_m(iξ)` pointwise over the palette. Any body
> composed of those materials, in any arrangement, with `s_min ≥ 5 nm`,
> obeys `|E/A| ≤ |E_flat,env(5 nm)|`.
>
> | envelope | ceiling | vs Au ceiling |
> |---|---|---|
> | {Au, SiO₂} | 2.1245e-4 J/m² | **×1.025** |
> | {Au, Si, SiO₂} | 2.6429e-4 J/m² | ×1.275 |

Call this **(B2)**. It is the heterogeneous-material generalization of the
theorist's closest-approach bound **(B1)**, which requires hypothesis (vi)
"both bodies the same material."

## 1. Reproduction — PASS

`python scripts/t1_envelope_review.py` (~3.5 min, CPU-only). Every number
was recomputed on **three** implementations: the log-grid trapezoid
quadrature of `scripts/lifshitz_ref.py`, the Gauss–Legendre/Möbius
quadrature family of `scripts/lifshitz_multilayer.py`, and a general N-layer
imaginary-frequency TMM written fresh for this review (the existing scripts
only reach one coating on one plate; the falsification test in §3 needs
stacks on *both*). The new TMM is pinned against both existing scripts, and
against the `lifshitz_nlayer_E_per_A` extension added the same day by the
parallel Month-1 task — 8/8 pins agree to ≤0.002%.

| quantity | trapezoid | GL-TMM | doc | dev vs doc |
|---|---|---|---|---|
| Au @ 5 nm | −2.07293e-4 | −2.07296e-4 | −2.0728e-4 | 0.006% |
| Si @ 5 nm | −2.31756e-4 | −2.31758e-4 | −2.3173e-4 | 0.011% |
| SiO₂ @ 5 nm | −5.51012e-5 | −5.51022e-5 | −5.5094e-5 | 0.013% |
| **env {Au,SiO₂}** | **−2.12448e-4** | −2.12458e-4 | −2.1245e-4 | **0.001%** |
| **env {Au,Si,SiO₂}** | **−2.64290e-4** | −2.64326e-4 | −2.6429e-4 | **0.000%** |

**Ratios: {Au,SiO₂} = ×1.0249, {Au,Si,SiO₂} = ×1.2750** on both quadratures
— the doc's ×1.025 and ×1.275 exactly. `ρ_PEC` values (0.0598 / 0.0668 /
0.0159) also reproduce, consistent with theorist §1.5.

The Si and full-envelope rows are computed with `eps_si_legacy` — the SCUFF
`SiliconSlabs` model that was the repo default when the plan doc was
written, and that `lifshitz_ref.py` superseded on 2026-08-03 while this
review was in progress. That is the correct basis for a *reproduction*; see
**F3** for the updated numbers of record.

Two incidental sub-numbers elsewhere in the plan doc reproduce as free
by-products: §6b's "10 nm Si cap on Au = **×1.133**" (this review finds the
best flat palette stack, `Si(10nm)/Au` on both plates, at 88.88% of the
legacy-Si {Au,Si,SiO₂} ceiling = ×1.1333 over bulk Au) and §6b caveat 1's
"correcting `epsf→1` costs **1.35%** at 5 nm" (reproduced exactly under the
`ε(0)=11.87`-preserving normalization; the alternative offset-subtracting
normalization gives 1.56%).

*Cosmetic:* the Au ceiling is `2.0729e-4` to 5 s.f.; §0/§1/§7 round it to
`2.0728e-4` while §6a's table gives `2.0729e-4`. Same number, inconsistent
rounding.

## 2. Derivation — VALID, no gap found

Checked against theorist §1.3 Steps 2/4/5. The corollary's claim that it
"follows from Steps 2/4/5 with no additional hypotheses" is **correct**.

- **Step 2** (`χ ≤ χ′ ⇒ T ≤ T′`, from Kenneth–Klich Lemma B.1 via
  `T⁻¹ = χ⁻¹/ξ² + G₀` and antitonicity of inversion) is applied to
  `χ_Ω(x,ξ) ≤ χ_env(ξ)·1_H(x)`, which holds pointwise: inside `Ω` because
  `ε_env` is a pointwise max over the palette, outside because `χ_Ω = 0`
  there and `χ_env·1_H ≥ 0`. Vacuum voids inside a stack are covered
  (`χ = 0`). Nothing here needs the materials to be equal.
- **Step 4** (Weyl monotonicity ⇒ `|E|` non-decreasing under enlarging
  *either* body or raising its permittivity) is applied twice, once per
  body. This is legitimate: Step 3 establishes monotonicity of `M` in each
  `T` separately.
- **Step 5** (domain inclusion) puts both bodies inside the two half-spaces
  bounded by the closest-approach planes; the comparison configuration has
  separation exactly `s_min` and the same projected footprint, so `|E/A|`
  compares like-for-like. Disjointness survives because `s_min > 0`.

**The key structural point the doc leaves implicit:** hypothesis (vi) is not
*dropped* by the corollary, it is **restored**. The comparison configuration
is `ε_env | vacuum | ε_env` — same material on both sides — so (B2) lands
back inside (B1)'s hypothesis set rather than extending it. That is why no
new hypothesis is needed, and it is the cleanest way to state why the
corollary is safe.

**Inherited, unchanged:** the `χ_δ = χ + δ, δ↓0` regularization for
differing supports in Step 2 (standard, and here the supports are nested,
so the domination is direct); hypothesis (iii) `μ = 1` (all palette
materials are nonmagnetic — fine); hypothesis (vii), the
spatial-dispersion caveat at 5 nm, which (B2) inherits in full and which
§5.1 of the plan doc has since quantified as −7.9%/+8.9% at ±0.1 nm.

## 3. Falsification attempt — PASS

3321 configuration pairs at `s_min = 5 nm`, both plates varied independently
over bulk half-spaces, single coatings (4 thicknesses × 6 material pairs)
and periodic stacks (3 periods × {2,5,10} periods × 6 orderings), all
palette materials. **None exceeds its envelope ceiling.**

| test | worst case | fraction of ceiling |
|---|---|---|
| vs {Au,Si,SiO₂} = 2.7022e-4 (current `eps_si`) | `Si(10nm)/Au` both plates | **88.71%** |
| vs {Au,Si,SiO₂} = 2.6429e-4 (doc-era `eps_si`) | `Si(10nm)/Au` both plates | **88.88%** |
| vs {Au,SiO₂} = 2.1245e-4 (no Si) | bulk Au both plates | **97.58%** |

The monotonicity underlying Steps 2/4 was also tested directly: scaling
`χ = ε−1` by 0.25 → 16 gives monotonically increasing `|E_flat|` for all
three materials, and `|E_flat,env| ≥ |E_flat,m|` for every `m`.

**Scope limit, stated honestly:** this is a 1-D flat-multilayer test. It
cannot reach the corrugated and 3-D arrangements (B2) also claims — those
rest on the analytic argument in §2 alone. What the test does establish is
that the bound is *tight enough to be non-vacuous*: at 97.58%, the
{Au,SiO₂} envelope is very nearly saturated by plain bulk Au, so it is a
real constraint, not a loose formality.

## 4. Findings

**F1 — (B2) requires BOTH bodies to be palette-composed; §3 says "any
body," singular.** The corollary is a statement about a *pair*. Pairing a
palette body with a body outside the palette voids it — most immediately,
**the queued T1-26 PEC-limit run** (`docs/t1-pec-limit-prereg.md`), whose
whole point is a PEC plate. Its predictions (P3 `η_PEC = 462`, absolute
`|E/A|` well above 2.64e-4) are **not** in violation of anything; the
applicable ceiling there is the PEC one, 3.4672e-3 J/m². Worth a word in
the doc before someone gates a PEC row against an envelope cap.

**F2 — the envelope ceiling is provably unattainable, so ×1.275 is a strict
upper bound and not an achievable target.** `ε(iξ)−1` for any passive
medium is a Stieltjes transform of a positive measure, hence real-analytic
on `(0,∞)`. `ε_env` has a genuine corner where the maximum switches
material (at `ξ = 5.30e15 rad/s` for Au/Si the two slopes differ by ~7×), so
it is **not** the imaginary-axis response of any passive material. (B2)
remains valid — the Lifshitz integrand is dominated pointwise in `(ξ,k)`,
which is all the proof uses — but no real body reaches it. The best
*realizable* in-palette value found here is ×1.133 (§1), and the best
homogeneous one is bulk Si at ×1.118.

**F3 — ×1.275 is a pure Au/Si number, and it is already superseded: cite
×1.304.** SiO₂ contributes *nothing* to the full-palette envelope —
`ε_Si(iξ) ≥ ε_SiO₂(iξ)` at every frequency, with no crossing anywhere — so
`env{Au,Si,SiO₂} ≡ max(ε_Au, ε_Si)` identically. Si takes over from Au above
`ξ ≈ 5.4e15 rad/s`, and the 5 nm gap's characteristic frequency is
`ξ_c = c/2s = 3.0e16`, deep in the Si-dominated region. So the number is
fully exposed to §6b caveat 1's Si model risk.

That risk was realized the same day: the parallel Month-1 task replaced
`lifshitz_ref.eps_si` with a 4-oscillator Ninham–Parsegian fit to
Franta et al. (2017) + Henke et al. (1993) data (`eps_si_legacy` retained
for reproducibility). Recomputing on the new model:

| quantity | doc-era `eps_si` | Franta-based `eps_si` |
|---|---|---|
| Si ceiling @ 5 nm | 2.3176e-4 J/m² (×1.118) | **2.3655e-4 J/m² (×1.141)** |
| env{Au,Si,SiO₂} | 2.6429e-4 J/m² (×1.275) | **2.7022e-4 J/m² (×1.304)** |
| best realizable flat stack | ×1.133 | **×1.156** (`Si(10nm)/Au`, both plates) |

**+2.2%, and note the sign.** This review's pre-replacement sensitivity
estimate — patching the old model's `ε_inf` from 1.035 to 1 — predicted
×1.260, i.e. *softer*. The properly-sourced model is *harder*, because it
carries genuine high-frequency oscillator strength (the Henke X-ray range)
that the two-parameter example model simply lacked; the `ε_inf` offset was
the smaller of the two errors and pointed the other way. Conclusion for
citation: **use ×1.304 / 2.7022e-4 J/m²**, and treat single-parameter patch
estimates of model risk as direction-unreliable. The {Au,SiO₂} = ×1.025
number contains no Si and is untouched by any of this; its crossing is
Au/SiO₂ at `ξ = 1.70e16` (the doc says "≈1.6e16"; 1.70e16 is the value).

None of the §1/§7 rankings change: every entry is a multiple of the Au
ceiling, which is unaffected, and ×1.304 vs ×1.275 is noise against the
mission's 30-order-of-magnitude gap.

**F4 — "at most 2.5% headroom" is ceiling-to-ceiling, not headroom over the
champion.** §3's "the entire Au/SiO₂ multilayer/HMM family … has at most
2.5% headroom over the pure-Au number" is correct as written (it compares
ceilings) but is easy to misread as "a multilayer can gain at most 2.5%
over what we have." The champion measures 1.0419e-4 J/m² = 49.0% of the
{Au,SiO₂} envelope ceiling, so **(B2) still permits ×2.04 over the
champion** for an Au/SiO₂ multilayer — the same ~2× that (B1) already
permits any Au design from shape alone. The correct statement of the T1-ML
demotion is therefore: *multilayering buys no material-prefactor gain* (the
ceiling barely moves), **not** *multilayering can gain at most 2.5%*. The
demotion itself stands; only the phrasing invites over-reading.

**F5 — recommend adopting `--check` as a standing CI gate.** The script
exits non-zero if the doc's numbers stop reproducing, if the three
quadratures diverge by >0.5%, or if any palette stack exceeds its envelope
ceiling — the same "a violating row is a bug" convention as G-CA. ~3.5 min,
CPU-only. Not wired into CI by this task (no test-suite change made);
flagged for whoever next touches the foundry test config.

## 5. What this unblocks

The Month-1 gate in `docs/t1-material-levers-plan.md` §8 — "a second
implementation should reproduce the {Au,SiO₂}=×1.025, {Au,Si,SiO₂}=×1.275
numbers before they're cited outside this doc" — is **met**. The corollary,
and the T1-ML magnitude demotion that rests on it, may now be cited
elsewhere, carrying F2 (the bound is unattainable), F3 (**quote ×1.304, not
×1.275**) and F4 (ceiling-to-ceiling, not headroom over the champion).

The plan doc's own "no independent review" flag in its honesty notes should
be updated to point here, and its §3 table's ×1.275 row restated at ×1.304.
Not edited by this task: that file had uncommitted in-flight edits from the
parallel §5.1 / Si-`ε(iξ)` task at the time of writing, and `STATE.md` /
`diary/_index.md` likewise — see the diary entry for the handoff.

## Sources

- `data/research/agent_reports/theorist/2026-08-02_report.md` §1.2–1.3 —
  Steps 1–5, hypotheses (i)–(vii).
- Kenneth & Klich, *PRB* **78**, 014103 (2008), Lemma B.1 — T-operator
  positivity and monotonicity in χ.
- Landau & Lifshitz, *ECM* §123 — KK form of `ε(iξ)`; the Stieltjes
  representation used in F2.
- Rahi, Emig, Graham, Jaffe & Kardar, *PRD* **80**, 085021 (2009), Eq. V.16
  — the `log det(1−N)` master formula.
- Repo: `scripts/t1_envelope_review.py` (this review),
  `scripts/lifshitz_ref.py`, `scripts/lifshitz_multilayer.py`,
  `scripts/t1_closest_approach_bound.py`, `docs/t1-pec-limit-prereg.md`.
