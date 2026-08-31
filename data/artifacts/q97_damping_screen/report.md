# Q-97 — Damping / interband sensitivity of the Au optical model

**Date** 2026-08-31 · **Mode** CPU-only, no Docker · **Owner** Physicist (Opus)
**Script** `scripts/t1_q97_au_damping.py` (`--check` 11/11 PASS, 3.9 s; `--run --json`)
**Artifacts** `damping_screen.json`, `run.log` (this directory)

---

## 0. Verdict against the pre-registered falsifier

> **Falsifier (queue Q-97):** damped Au gives *no floor improvement* **and**
> *no band tightening* ⇒ the Drude-only assumption is justified.

**THE FALSIFIER FIRES ON BOTH CLAUSES.**

| quantity | frozen | under damped Au | Δ |
|---|---|---|---|
| floor `u*` | 1.4559003e7 J/m³ = **12.6356 orders** | 1.4559003e7 = **12.6356 orders** | **0.0000 orders** |
| governing reflection-plane band | **±0.1411 orders** | **±0.1411 orders** | **0.0000 orders** |

Both deltas are **exactly zero and structural, not numerical**: the floor of
record is an **Ir/vacuum** stack (`t1_floor_volumetric.record()`) and the
governing band is driven by **Ir** d-parameters (`dperp_srm_ir(... eps_fn =
eps_ir)`). Au enters neither code path with non-zero weight. Verified
behaviourally by gate **G7**: perturbing `lifshitz_ref.eps_au` by ×1e3 leaves
both Ir anchors **bit-identical**.

So: **the Drude-only Au assumption is justified for the floor and the band —
and for nothing else.** Four Au-facing comparators of record move by
0.14–0.55, three of them past the 0.01-order threshold, one of them reversing
sign. Those are §3–§4.

### Two brief corrections (stated before any number is used)

1. **"ω_p only, no explicit damping poles" is not what the repo has.**
   `lifshitz_ref.eps_au` is `1 + ω_p²/(ξ(ξ+γ))` with an **explicit** Drude
   γ = 5.32e13 rad/s (0.035 eV). What it carries none of is **interband
   oscillator strength**. That distinction turns out to be the entire result:
   γ is worth ≤0.0018 orders; the missing interband is worth 0.28 orders on
   the Au pair.
2. **A primary-source damped+interband Au ε(iξ) already exists in this repo**
   and is simply not wired in: `t1_au_eps_ixi.eps_au_fit` (Drude + 3
   oscillators, KK of Ordal 1987 + Olmon 2012 + Hagemann 1975 + Henke 1993).
   Its own docstring already records "|E_flat,Au| at 5 nm rises by a factor
   1.94". Q-97 prices that against the pins; it does not discover it.

---

## 1. Models

| id | ε(iξ) | provenance | e⁻/atom carried |
|---|---|---|---|
| `drude_repo` | 1 + ω_p²/(ξ(ξ+γ)), ω_p 1.37e16, γ 5.32e13 | `lifshitz_ref.eps_au` — **model of record in every pin** | 1 |
| `drude_g0` | same, γ = 0 | damping-only isolation, upper limit | 1 |
| `drude_g10` | same, γ ×10 | damping-only isolation, film-dirty limit | 1 |
| `rakic_ld` | **NEW this task** | Rakić, Djurišić, Elazar & Majewski, *Appl. Opt.* **37**, 5271 (1998), Table 1, Au **Lorentz–Drude**: damped Drude + **5 damped Lorentz interband oscillators**, fitted 0.1–6 eV to Johnson & Christy / Palik-class data | 5.85 |
| `kk_primary` | `t1_au_eps_ixi.eps_au_fit` | repo audit-grade KK of primary data | 79 (f-sum closed) |

`rakic_ld` parameters as used (eV): ω_p = 9.03; f₀ = 0.760, Γ₀ = 0.053;
f_j = (0.024, 0.010, 0.071, 0.601, 4.384); Γ_j = (0.241, 0.345, 0.870, 2.494,
2.214); ω_j = (0.415, 0.830, 2.969, 4.304, 13.32). Cross-checked against the
refractiveindex.info reference implementation
(`polyanskiy/refractiveindex.info-scripts`, "Rakic 1998 - Au (LD model)").

**Continued to the imaginary axis in closed Herglotz form** — no KK numerics
needed, per the task's own instruction:

```
eps(i xi) = 1 + f0 wp^2 / (xi (xi + G0)) + sum_j f_j wp^2 / (w_j^2 + xi^2 + G_j xi)
```

Every term is real, positive and monotone decreasing on ξ > 0, so passivity is
built in rather than checked after the fact. It is checked anyway (gate G5).

**`rakic_ld` is used as a strict LOWER bracket, never as the headline.** Its
fit range stops at 6 eV, so it omits Au's 5p/O-shell (~17 eV) and 4f core
(~73 eV) strength entirely: Σf_j = 5.85 of gold's 79 electrons. It is the
*independent* confirmation — built here from published parameters, touching no
repo data file and no repo KK code — that the direction and the sign of every
conclusion below do not depend on `eps_au_fit`.

Measured bracketing, gate **G10**: at 5 nm
`drude_repo` 2.0729e-4 < `rakic_ld` 3.0103e-4 < `kk_primary` 3.9521e-4 J/m².

### ε_Au(iξ) ladder

| model | 0.658 eV | 1.97 | 4.33 | 6.58 | 10.5 | 19.7 | 65.8 |
|---|---|---|---|---|---|---|---|
| drude_repo | 179.209 | 21.491 | 5.300 | 2.867 | 1.731 | 1.208 | 1.019 |
| drude_g0 | 188.690 | 21.854 | 5.335 | 2.877 | 1.733 | 1.209 | 1.019 |
| drude_g10 | 123.513 | 18.713 | 5.011 | 2.782 | 1.710 | 1.205 | 1.019 |
| rakic_ld | 141.501 | 21.180 | 7.342 | 4.725 | 3.087 | 1.872 | 1.104 |
| kk_primary | 174.958 | 26.570 | 9.692 | 6.333 | 4.218 | 2.604 | 1.313 |

---

## 2. Gates (`--check`, 11/11 PASS, 3.9 s)

| gate | result |
|---|---|
| G0 Ir\|Ir 5 nm ≡ frozen 4.129250e-4 J/m² | PASS, −1.5e-8 rel |
| G1 Ir\|Ir 0.7 nm LOCAL ≡ 2.77750e-2 J/m² | PASS, 0.0e+00 rel |
| G2 current-Au 5 nm ≡ doc 2.0728e-4 J/m² | PASS, +6.3e-5 rel |
| G3 envelope {Au,SiO₂} ≡ doc 2.1245e-4, ratio ×1.025 | PASS, 2.124483e-4, ×1.02487 |
| G4 Si lever vs current Au ≡ doc ×1.141 | PASS, ×1.14113 |
| **G5 Herglotz** (real, ≥1, monotone) all 5 models, 4001 nodes 1e11–1e19 | **PASS** |
| G6 current-Au `delta_eff(Au\|Au)` ≡ Q-95 0.056598622829 nm | PASS, 0.0e+00 |
| **G7 Ir anchors bit-identical under a ×1e3 perturbation of `eps_au`** | **PASS** |
| G8 quadrature 400→600 on the damped model, 5 nm | PASS, 1.1e-9 rel |
| **G9 F3: every pin row attractive and under the PEC ceiling** | **PASS, 0 violations** |
| G10 `rakic_ld` brackets between the other two | PASS |

**F3 status: clean.** No row is repulsive, no row exceeds |E_PEC|, ρ_PEC ranges
0.0578–0.1140 at 5 nm (all well under 1), and ε(iξ) is Herglotz at every
quadrature node for every model. Nothing here is a QI-violating result.

---

## 3. The five standing pins, both models, deltas in orders

Comparators of record located before running: `E_Ir(5 nm) = 4.129250e-4`
(`t1_engineered_multilayer.py` L76, Q-9 record); `E_Ir(0.7 nm) LOCAL =
2.77750e-2` (ibid. L77 / `t1_q95_substrate_dparam.py` L124);
`E_Au(5 nm) = 2.0728e-4`, `E_env{Au,SiO₂} = 2.1245e-4`, ratio ×1.025
(`t1_envelope_review.py` `DOC{}` ← `docs/t1-material-levers-plan.md` §3);
Si lever ×1.141 (§6b); `half_width_orders = 0.14112686758796933`
(`data/artifacts/p2-dparam/floor_dparam.json`); `delta_eff(Au|Au) =
0.05659862282946015 nm` (`data/artifacts/q95_dparams/interaction.json`).

### P1 — 5 nm flat pair, Ir vs Au

| model | \|E_Au\| J/m² | × vs record Au | Ir/Au | **orders Ir − Au** | ρ_PEC |
|---|---|---|---|---|---|
| drude_repo | 2.07293e-4 | 1.0000 | 1.9920 | **0.29929** | 0.0598 |
| drude_g0 | 2.08133e-4 | 1.0040 | 1.9840 | 0.29753 | 0.0600 |
| drude_g10 | 2.00391e-4 | 0.9667 | 2.0606 | 0.31399 | 0.0578 |
| rakic_ld | 3.01027e-4 | 1.4522 | 1.3717 | **0.13727** | 0.0868 |
| kk_primary | 3.95209e-4 | 1.9065 | 1.0448 | **0.01904** | 0.1140 |

**Δ = −0.280 orders** (kk) / −0.162 (Rakić lower bracket) on the *Ir-over-Au
margin*. The margin does not survive: on primary Au data, Ir beats Au at 5 nm
by **4.5 %**, not by ×1.99.

### P2 — N8 stack @ 0.7 nm (the floor)

| model | Δ orders vs record | \|E_Au(0.7 nm)\| | Au-built counterfactual penalty |
|---|---|---|---|
| drude_repo | **0.0000** | 1.14061e-2 | 0.38652 orders |
| drude_g0 | **0.0000** | 1.14492e-2 | 0.38488 |
| drude_g10 | **0.0000** | 1.10322e-2 | 0.40099 |
| rakic_ld | **0.0000** | 1.85214e-2 | 0.17598 |
| kk_primary | **0.0000** | 2.76750e-2 | **0.00157** |

Column 2 is exactly zero because Au has zero weight in the record stack (G7).
The last column is the *counterfactual*: how many orders you would lose by
building the N8 stack in Au instead of Ir. Under the record Au model that
penalty reads **0.387 orders**; on primary Au data it is **0.0016 orders** —
a **×246 collapse**. The material choice Ir-over-Au is worth essentially
nothing at 0.7 nm. *(Ratio proxy at fixed geometry, the Q-90 convention;
u ∝ |E| at fixed s, t. Not a re-run of the nonlocal + tunneling record path.)*

### P3 — envelope corollary {Au, SiO₂} ×1.025

| model | \|E_env\| J/m² | ratio env/Au | Δ vs 1.025 | SiO₂ overtakes Au at |
|---|---|---|---|---|
| drude_repo | 2.12448e-4 | 1.02487 | −0.00013 | 11.18 eV |
| drude_g0 | 2.13258e-4 | 1.02463 | −0.00037 | 11.23 eV |
| drude_g10 | 2.05804e-4 | 1.02701 | +0.00201 | 10.92 eV |
| rakic_ld | 3.01027e-4 | **1.00000** | −0.02500 | **never** |
| kk_primary | 3.95209e-4 | **1.00000** | −0.02500 | **never** |

**The ×1.025 headroom is an artefact of the missing interband strength, and
the corollary TIGHTENS to ×1.000 exactly.** The 2.5 % existed only because
Drude-Au falls below SiO₂ above 11.18 eV; with any interband term present,
ε_Au(iξ) > ε_SiO₂(iξ) at *every* ξ, so the pointwise envelope **is** Au and
`sup |E| = |E_bulk Au|` identically. This is a strengthening of a frozen
result, in the adverse direction for T1 (less headroom, not more).

### P4 — Si lever vs Au at 5 nm (frozen ×1.141)

| model | Si/Au | Δ vs 1.141 | orders | direction |
|---|---|---|---|---|
| drude_repo | 1.14113 | +0.00013 | +0.05734 | Si wins |
| drude_g0 | 1.13653 | −0.00447 | +0.05558 | Si wins |
| drude_g10 | 1.18043 | +0.03943 | +0.07204 | Si wins |
| rakic_ld | 0.78581 | −0.35519 | **−0.10468** | **Au wins — lever reverses** |
| kk_primary | 0.59854 | −0.54246 | **−0.22291** | **Au wins — lever reverses** |

**The Si lever inverts.** §6b's stated mechanism is *"at ξ ≈ 3e16 rad/s Au is
nearly transparent (ε_Au ≈ 1.21) while Si's interband oscillator is still
active (ε_Si ≈ 1.61)"*. On primary Au data ε_Au(i·3e16) = **2.60**, not 1.21 —
larger than Si's 1.61, not smaller. The premise is false and so is the
conclusion. **Δ = −0.280 orders (kk) / −0.162 (Rakić).** Note §6b's own
Caveat 1 already recorded this exact failure mode for Si ("a one-parameter
patch is not a model-risk estimate — it is direction-unreliable"); the same
lesson had never been applied to the Au *denominator* of its own ratio.

### P5 — reflection-plane ±0.1 nm systematic

| model | Δ band half-width | Au free-surface `delta_eff` (nm) | Δ vs Q-95 |
|---|---|---|---|
| drude_repo | **0.0000** | 0.056599 | +0.000000 |
| rakic_ld | **0.0000** | 0.011565 | −0.045034 |
| kk_primary | **0.0000** | 0.007857 | −0.048742 |

Governing band **±0.1411 orders unchanged** (legacy rigid proxy ±0.3064 also
unchanged): both are Ir d-parameter quantities.

**What does move is exactly the artefact Q-95 flagged.** Q-95 reported an
Au-vs-Ir free-surface contrast of `delta_eff` 0.0566 vs 0.0034 nm (**×16.7**)
and warned it was "mostly an eps-model artefact — identical Drude ω_p to
0.5 %, but Ir carries four interband oscillators (ε_b,static = 76) screening
the SRM longitudinal term while the repo's Au model carries none; do NOT relay
it as physics." **That flag is now quantified and confirmed: giving Au its own
interband background collapses the contrast to ×2.3 (kk) / ×3.4 (Rakić),
i.e. 91.6 % of the ×16.7 was the missing ε_b.** Same code path
(`dperp_srm_ir`), same geometry, same root-find as Q-95; gate G6 pins the
reproduction of Q-95's own number to 0.0e+00.

---

## 4. Summary: what moved, in orders

| pin | record-Au | kk_primary | Δ orders | Rakić lower bracket | past 0.01? |
|---|---|---|---|---|---|
| **floor `u*` (12.6356)** | 12.6356 | 12.6356 | **0.0000** | 0.0000 | **no** |
| **band half-width (±0.1411)** | 0.1411 | 0.1411 | **0.0000** | 0.0000 | **no** |
| P1 Ir−Au margin @5 nm | 0.29929 | 0.01904 | −0.28025 | −0.16202 | yes |
| P2 Au-built penalty @0.7 nm | 0.38652 | 0.00157 | −0.38495 | −0.21054 | yes |
| P3 envelope headroom | ×1.025 | ×1.000 | −0.01072 | −0.01072 | yes |
| P4 Si lever @5 nm | +0.05734 | −0.22291 | −0.28025 | −0.16202 | yes (sign flip) |
| P5 Au `delta_eff` | 0.056599 nm | 0.007857 nm | (−0.0487 nm) | (−0.0450 nm) | n/a |

---

## 5. Mechanism — why, on the imaginary axis

**Band-weighted median of the Casimir integrand** (this run, not the naive
ξ_c = c/2s):

| gap | median | naive c/2s | ε_Au drude | Rakić | kk | Drude share of true ε−1 | γ/ξ |
|---|---|---|---|---|---|---|---|
| 5 nm | **4.04 eV** | 19.7 eV | 5.944 | 7.965 | 10.478 | **52.2 %** | 8.7e-3 |
| 0.7 nm | **5.62 eV** | 141.0 eV | 3.563 | 5.538 | 7.385 | **40.1 %** | 6.2e-3 |

*(The 141 eV figure is the known brief artefact; the true weight sits two
decades lower, consistent with the frozen 7.58 eV Ir band-weighted median.)*

1. **Damping cannot be a lever, because γ/ξ ≈ 6–9e-3 where the energy lives.**
   After the Wick rotation the Drude term is ω_p²/(ξ(ξ+γ)); γ enters only
   through the ratio γ/ξ, and at the 4–5.6 eV band median that ratio is under
   1 %. A ×10 change in γ moves ε−1 by −5 to −7 % and the *energy* by −0.0147
   orders; removing damping entirely (γ = 0, the absolute ceiling) buys
   **+0.00176 orders at 5 nm and +0.00164 at 0.7 nm**. The whole
   γ = 0 → γ×10 span is 0.0165 orders and it is **one-signed downwards** —
   more damping always costs, less damping saturates immediately.
   *Independent cross-check: the frozen finite-T work reports the same γ = 0
   ceiling for Ir at +2.2241e-3 (5 nm) / +1.6488e-3 (0.7 nm) orders — same
   sign, same order of magnitude, same mechanism, different material and a
   different script.*
2. **Interband strength is a lever on ε, and it is the only one.** Every
   passive ε(iξ) is a Herglotz function — real, ≥1, monotone decreasing, and
   equal to 1 + (2/π)∫ ω ε₂(ω)/(ω²+ξ²) dω. That integral is a *positively
   weighted average of the entire absorption spectrum*: oscillator strength at
   ANY real frequency raises ε at EVERY imaginary frequency. Gold's 5d→6s
   interband edge at 2.4 eV, its 5p/O-shell at ~17 eV and its 4f core at
   ~73 eV therefore all contribute at the 4–5.6 eV band median. A single Drude
   pole carries exactly one electron per atom; gold has 79. That is why the
   record model retains only **40–52 %** of the true ε−1 in the band that
   decides the answer, and why |E| is low by ×1.45 (5.85 e⁻/atom) to ×1.91
   (79 e⁻/atom).
3. **The error is gap-dependent, which is why it survived.** The band median
   scales roughly as c/2s, so at the 100 nm–3 µm gaps where published Casimir
   data lives the median falls to ~1 eV, where the Drude term still carries
   most of ε−1 — the record Au model reproduces Lambrecht–Reynaud's reduction
   factors to −2 to −6 % there (0.518 / 0.834 / 0.956 vs 0.55 / 0.85 / 0.97).
   The model was validated in a regime that does not constrain it at T1 gaps.
   Errors of this class are invisible until you go below ~10 nm.
4. **Why none of this reaches the floor or the band.** Both are pure-Ir
   quantities, and the repo's Ir model *already* carries four interband
   oscillators (ε_b,static = 76, 19/19 audit gates). The physics that is
   missing from Au was never missing from Ir. Fixing Au therefore cannot
   raise the floor — it can only remove the *apparent* reason Ir was chosen
   over Au, which it does, almost entirely.

---

## 6. Gate failure found in a neighbouring audit (reported, not fixed)

`python scripts/t1_au_eps_ixi.py --validate` **exits 1 today**: V9's Hamaker
anchor gives **A_H(Au) = 5.154e-19 J = ×1.283 of Tolias 2020's 4.018e-19**,
against a gate band of 0.90–1.12. The 2026-08-06 Ir-promotion audit records
the Au audit's value as **4.02e-19**, so this is a regression, not a
mis-stated gate. Diagnosis done here, no fix attempted:

* It is **not** quadrature — the value is identical to 5 s.f. on a ξ grid
  extended to 1e21 with 800 nodes and a k grid to 1e13.
* The probe is **not d-stationary** as the docstring claims ("converged to
  4 s.f. by 1 nm"): A_H = 5.27e-19 (0.3 nm) → 5.15e-19 (0.6) → 4.99e-19 (1.0)
  → 4.59e-19 (2.0). A 15 % drift over 0.3–2 nm means the non-retarded limit is
  not actually being taken, so the gate as written is ill-posed independently
  of the model.
* The file is internally inconsistent about its own model order: the module
  docstring says "Drude + 3-oscillator", `scuff_material_block()` prints
  "Drude + 4 oscillators", and `refit()` defaults to `n_osc = 4` while the
  committed `AU_C`/`AU_W` have three entries.

**This does not change the Q-97 verdict.** Every conclusion above already
holds on `rakic_ld` alone — an independent published Lorentz–Drude fit that is
a *strict lower bracket* on the interband contribution (5.85 of 79 electrons)
and touches no repo data file. The two remaining independent anchors on
`kk_primary` (Lambrecht–Reynaud ρ_E at 100 / 500 / 3000 nm) pass.
**Recommend a follow-up task** to re-audit `t1_au_eps_ixi.py` V9 before
`eps_au_fit` is promoted into `lifshitz_ref.EPS`.

---

## 7. Recommendations (no frozen doc edited by this task)

1. **Do not open a damping axis.** γ is bounded at ≤0.0018 orders of upside
   and is one-signed downward. Closed by measurement, consistent with the
   frozen finite-T Ir result.
2. **`lifshitz_ref.eps_au` should be replaced** by a primary-source Au ε(iξ) —
   but only after §6 is discharged. Until then it is a documented ×1.9-low
   model at T1 gaps.
3. **Three frozen Au-facing statements are now known to be model artefacts**
   and should be annotated (not deleted — repo convention) when their owners
   next touch them: the ×1.025 envelope headroom (`docs/t1-material-levers-
   plan.md` §3, which *tightens* to ×1.000), the ×1.141 Si lever (§6b, which
   *reverses* to ×0.599), and the ×17 Au-vs-Ir `delta_eff` contrast (Q-95,
   already flagged by its own author, now quantified at 91.6 % artefact).
   **None of the three is headroom; two of the three move adversely for T1.**
4. **Numbers of record are untouched.** 12.6356 / ±0.1411 / 15.24 / u\* all
   verified invariant, structurally (G7) and behaviourally.

## Firewall

F1 clean · F2 clean · **F3 clean** (all 11 gates pass; every pin row
attractive and under the PEC ceiling; ε(iξ) Herglotz at every node for every
model; no QI-violating row) · F4 clean.

## References

* A. D. Rakić, A. B. Djurišić, J. M. Elazar, M. L. Majewski, *Optical
  properties of metallic films for vertical-cavity optoelectronic devices*,
  **Appl. Opt. 37, 5271 (1998)**, Table 1, Au Lorentz–Drude.
  DOI 10.1364/AO.37.005271.
* P. B. Johnson & R. W. Christy, **PRB 6, 4370 (1972)** — the data class
  Rakić's LD fit targets.
* M. A. Ordal et al. (1987); R. L. Olmon et al., **PRB 86, 235147 (2012)**;
  H.-J. Hagemann et al. (1975); B. L. Henke et al., **ADNDT 54, 181 (1993)** —
  the sources behind `kk_primary`.
* A. Lambrecht & S. Reynaud, **Eur. Phys. J. D 8, 309 (2000)**, Eq. (20) —
  reduction-factor anchor.
* P. Tolias, **arXiv:2003.00571**, Table II — Hamaker anchor (§6).
* Repo: `scripts/lifshitz_ref.py`, `scripts/t1_au_eps_ixi.py`,
  `scripts/t1_q39_dparam_palette.py`, `scripts/t1_q95_substrate_dparam.py`,
  `scripts/t1_floor_volumetric.py`,
  `data/artifacts/p2-dparam/floor_dparam.json`,
  `data/artifacts/q95_dparams/interaction.json`,
  `docs/t1-material-levers-plan.md` §3 / §6b.
