---
tags: [foundry, t1, materials, plan, bound, g-ca, casimir]
type: plan
date: 2026-08-02
status: active — repo only, not relayed to Filip
anchor: data/research/agent_reports/theorist/2026-08-02_report.md
---

# T1 post-geometry research plan: ranking the material levers

**Scope note.** This document is repo-internal per Filip's instruction relayed
2026-08-02 (approved the task; explicitly do not send this doc to him — he'll
read it here if/when he wants to). No Docker was run to produce it.

## 0. Why this doc, and why now

`data/research/agent_reports/theorist/2026-08-02_report.md` closed the
geometry question for T1: the **G-CA closest-approach bound** (Kenneth–Klich
T-operator positivity + Weyl monotonicity, proven, asymptotically saturated)
shows that for passive nonmagnetic media, no corrugation of Au at 50 nm can
gain more than **1.99×** over the current champion (η=84.541 at 50.3% of
`eta_max`=168.2), and — the sharper statement — the **absolute** `|E/A|`
ceiling is *independent of the mean gap* and collapses to
`|E_flat,m(s_floor=5nm)|`:

| material | absolute ceiling at the 5 nm fab floor | fraction of PEC | reflection-plane systematic ±0.1 / ±0.3 nm † |
|---|---|---|---|
| Au | 2.0728e-4 J/m² | 0.0598 | −7.9%/+8.9% · −21.2%/+30.6% |
| Si | 2.3655e-4 J/m² ‡ | 0.0682 ‡ | −8.3%/+9.4% · −22.1%/+32.2% ‡ |
| SiO₂ | 5.5094e-5 J/m² | 0.0159 | −8.4%/+9.6% · −22.6%/+33.0% |
| *any passive nonmagnetic material* (PEC) | 3.4672e-3 J/m² | 1 | −11.1%/+13.0% · −28.8%/+46.7% |

† Two-sided systematic from a rigid displacement of each surface's
reflection plane (spatial-dispersion proxy) — see **§5.1**, computed by
`scripts/t1_reflection_plane_systematic.py`. It is a *systematic on the
ceiling*, not a lever: it moves the target, it does not let a design beat
it. The ceiling values themselves are unchanged (direct quadrature agrees
with the interpolated `E_flat` in `t1_closest_approach_bound.py` to
<0.02%).

‡ **Updated 2026-08-03** (was 2.3173e-4 / 0.0668). The Si rows are recomputed
on the primary-source ε(iξ) that closes §6b caveat 1 — a KK transform of
Franta et al. (2017) + Henke et al. (1993) optical data, replacing the SCUFF
`SiliconSlabs` example model. **`docs/t1-si-dielectric-reference.md`.** Au,
SiO₂ and PEC rows are untouched. Si's ceiling moved **+2.1 %**, i.e. the Si
lever got *bigger*. The reflection-plane systematics are ratios, so they
barely move — but they *do* move in the last quoted digit (was
−8.2%/+9.3% · −22.0%/+32.0%), and the regenerated
`data/artifacts/t1_reflection_plane_systematic.json` carries the new Si
values; every other entry in that artifact is bit-identical.

Champion measured `|E/A| = 1.0419e-4 J/m²` = 50.3% of the Au ceiling. Shape
is nearly exhausted. This plan asks the question the theorist report leaves
open: **what, if anything, moves the material prefactor, and by how much?**
`docs/t1-weyl-casimir-literature.md` (2026-07-18) already ruled out every
reciprocal scalar-ε material in the literature beating gold — this plan
concentrates on what that survey didn't close: μ≠1 media (explicitly outside
the new bound's protection), heterogeneous stacks (inside the bound, but not
covered by its same-material form), and the two honest caveats (nonlocality,
fab floor) the bound itself flags.

The ranking below was drafted by a `nullbreak-physicist` (Opus) sub-agent
given full context (the theorist proof, `docs/t1-weyl-casimir-literature.md`,
the literature-miner reports, `scripts/t1_closest_approach_bound.py`,
`scripts/lifshitz_ref.py`/`lifshitz_multilayer.py`) and instructed to flag
anything unverifiable rather than guess. §§1–5 are that output, lightly
reformatted for repo heading conventions; §6 (the 3-month workstream plan)
is mine, written after reading the ranking.

**Provenance callout — read before citing any number below.** Entries tagged
**[CPU-A]** are new throwaway Python arithmetic from this pass (built on the
already-validated `scripts/lifshitz_ref.py` quadrature and
`scripts/lifshitz_multilayer.py` Fresnel algebra), run in a scratchpad —
**not committed, no container, not SCUFF-EM-verified.** Same evidence class
as `docs/t1-al-amendment-proposal.md` §2–3: planning inputs, not results.
None of them may be quoted as a measured number without a logged run ID and
a committed script. `literature_miner/2026-08-02_report.md` **has since
landed** (2026-08-03), and the one number gated on it (§2, EMT-breakdown
enhancement magnitude) is resolved in §3: the answer is that no such number
exists in the literature — every published HMM enhancement figure uses a
non-Au baseline. It was marked **PENDING** rather than guessed while the
report was outstanding, which is why it could be filled cleanly.

---

## 1. Summary ranking

| # | lever | G-CA status | expected multiple vs Au 2.0728e-4 J/m² | firewall |
|---|---|---|---|---|
| 5a | lower the fab floor `s_floor` | inside; changes the ceiling itself | **×6.6 at 2 nm, ×2.9 at 3 nm** [CPU-A] | clean |
| 5b | Si / Si-capped-Au at the closest-approach point | inside; new envelope corollary | **×1.14 measured-analytic, ×1.304 rigorous cap** [CPU-A] (§6b, on the 2026-08-03 primary ε_Si) | clean |
| 2 | multilayer Au/SiO₂ stacks, EMT breakdown | inside, fully | **≤×1.025 rigorous; ×0.67–1.00 in flat TMM — supremum IS bulk Au** [CPU-A] (T1-28) | clean |
| 4 | nonlocal / spatial dispersion | violates hypothesis (vii) | **×0.9–1.0 (a correction, not a lever)**, ORDER-UNKNOWN | clean |
| 1 | μ-engineered magnetic metamaterial | VOID (hypothesis iii) | **×1.0001 realistic; ×16.2 only at μ→∞** [CPU-A] | F1-adjacent, manageable |
| 3 | gain media | VOID (passivity) | **REJECTED — no number assigned** | **F1/F3 violation** |

**Headline: no material lever inside T1's representable physics moves the
2.0728e-4 J/m² Au ceiling by more than ~27%** — the full {Au,Si,SiO₂}
envelope ceiling is 2.6429e-4 J/m² (§2), 7.6% of PEC. Against the mission's
~30-order-of-magnitude gap (CLAUDE.md), every lever on this page is noise at
the density level. That is a finding, not a failure to find one — see §6 for
what it implies for where T1 should actually spend the next three months.

---

## 2. μ-engineered magnetic metamaterials — directionally *wrong* at small μ, dead at the frequencies that matter

**Mechanism.** With μ≠1 the Lifshitz reflection coefficients become
`r_TM = (εκ − κ₁)/(εκ + κ₁)`, `r_TE = (μκ − κ₁)/(μκ + κ₁)`, `κ₁ = √(k² +
εμξ²/c²)`. At μ=1 the TE channel is starved at short range; the hope is that
μ>1 opens it and pushes both `|r|` toward the PEC value 1.

**G-CA status: VOID.** Violates hypothesis **(iii) μ=1** in theorist §1.3
directly, at **Step 2**: after Wick rotation the magnetic term is a
*negative* operator, so `T>0` and its monotonicity in χ fail. Per theorist
§1.7 this cuts both ways — the PEC cap doesn't forbid a μ-material, but it
offers it no protection either.

**Direction — the load-bearing judgment call.** Two results, and they
disagree with the naive hope:

1. *Sign is safe.* Boyer repulsion (*PRA* 9, 2078 (1974)) needs an
   **asymmetric** pair (one predominantly electric, one predominantly
   magnetic) so `r_TM,A·r_TM,B < 0`. For a **mirror-symmetric** pair of
   identical magnetodielectric plates, Kenneth & Klich (*PRL* 97, 160401
   (2006)) prove attraction for arbitrary ε *and* μ. A symmetric μ-design
   cannot flip sign — repulsion (explicitly not an S2 target, per
   `docs/s2-benchmark.md` §7) is a design-rule problem, not intrinsic:
   **keep any μ-configuration mirror-symmetric.**
2. *Magnitude is not.* Direct magnetodielectric Lifshitz evaluation, Au ε
   with constant μ=1+Δ on both plates **[CPU-A]**:

   | Δ | ratio to μ=1, d=5 nm | ratio, d=50 nm |
   |---|---|---|
   | 0.001 | 0.9998 | 0.9997 |
   | 0.01 | 0.9981 | 0.9965 |
   | 0.1 | 0.9931 | 0.9675 |
   | 0.5 | 1.1376 | 0.8718 |
   | 1.0 | 1.4728 | 0.7975 |
   | 10 | 5.179 | 0.6472 |
   | 10⁶ | 16.244 (0.971 of PEC) | 2.590 |

   **Small μ suppresses.** `r_TE ≈ (μ−1)/(μ+1)` enters the energy squared
   (O(Δ²/4)), while μ degrades `r_TM` through `κ₁` at O(Δ). Net sign is
   negative until Δ ≳ 0.3–0.5, and stays negative out to Δ=10 at 50 nm. This
   is the opposite of the naive intuition and is the single most important
   correction in this document: **μ>1 is a small-parameter *penalty*, not
   an enhancement, until it reaches O(1) permeability.**

**And O(1) permeability is unavailable at these frequencies.** The Casimir
integral at s=5 nm is dominated by ξ ~ c/2s ≈ 3e16 rad/s (λ≈63 nm, ~20 eV);
at 50 nm, ξ_c ≈ 3e15. Landau & Lifshitz, *ECM* §79: μ(ω)→1 at optical
frequencies for all natural media. Metamaterial magnetism scales as
`μ−1 ~ f·(a/λ)²` with unit cell `a`; at the 5 nm min-feature floor and
λ≈63 nm this caps μ−1 ≲ 1e-2 before loss, and a narrow resonance contributes
almost nothing to `μ(iξ)` through the Kramers–Kronig integral. Modelling a
*generous* metamaterial as `μ(iξ) = 1 + 1/(1+(ξ/ω_c)²)` (μ(0)=2)
**[CPU-A]**:

   | ω_c | ratio at 5 nm | ratio at 50 nm |
   |---|---|---|
   | 1e13 rad/s (THz — best demonstrated) | **1.0001** | 0.9997 |
   | 1e15 rad/s (near-IR — not demonstrated) | 1.0041 | 0.9489 |
   | 3e16 rad/s (EUV — unphysical) | 1.1541 | 0.7994 |

Rosa, Dalvit & Milonni (*PRL* 100, 183602 (2008), arXiv:0803.2908; *PRA* 78,
032117 (2008), arXiv:0807.3572) reach a compatible conclusion from the
repulsion-literature side: magnetic dissipation and any Drude background
restore attraction in realistic metamaterials — i.e. the exotic term washes
out, not the ordinary one.

**Expected multiple: ×1.0001 for anything buildable; ×16.2 only in the
unphysical μ→∞ limit** — which is just the PEC ceiling approached from
below, not an escape from it. Note: even with the theorem void, flat-plate
energy is still bounded by `|r|≤1` for passive media, so μ-engineering
cannot exceed 3.4672e-3 J/m² for flat plates. Whether a *structured* μ-body
could exceed that is genuinely open, but there is no known route to the
required μ.

**Experiment (specify, do not run).** Would need a `Mu(w)` block added to
`MATERIAL_BLOCKS` in `scripts/run_t1_sweep.py`, which today defines **only
`Eps(w)`** for Au/Si/SiO₂ — no magnetic material exists in the palette.
SCUFF-EM's material syntax supports `Mu(w)`, but the repo has never
exercised that path. If ever justified: a 3-row flat-plate G2 batch,
mirror-symmetric, Au ε with `Mu(w) = 1 + f/(1-(w/w0)^2)`, f∈{0.5,1},
w0∈{1e15,1e16}, gap 50 nm, ny16, GL-8 ξ, CC BZI — gated against the
**[CPU-A]** table above (agreement to the 0.2–8% protocol class) plus a hard
sign gate (E<0; positive E is a Boyer-configuration bug, not a result).

**Risk.** *Physics:* high — the frequency argument is decisive, sign of the
small-μ effect is against us. *Firewall:* F1-adjacent — "metamaterial-
enhanced Casimir" is the exact phrasing of the TechRxiv item already
rejected in `literature_miner/2026-07-23_report.md` §3 and
`docs/s2-benchmark.md` §7. Any μ result must be reported as an energy
*ceiling*, never as extractable work. F2/F3/F4 not implicated.

**Verdict: not a lever. Documented so nobody re-opens it.**

---

## 3. Multilayer Au/SiO₂ stacks and EMT breakdown — rigorously capped at +2.5%

**Mechanism.** A hyperbolic metamaterial is literally a sub-wavelength
Au/dielectric stack; each layer is locally scalar/isotropic, so SCUFF-EM can
mesh it even though the effective anisotropic tensor is unrepresentable
(`docs/t1-weyl-casimir-literature.md` §4d). Hu, Wu, Ge & Huang, *J. Appl.
Phys.* 134, 093102 (**2023**, not 2024 — `literature_miner/2026-07-23_report.md`
§3 has the year wrong) show EMT is accurate for Casimir only when the gap
exceeds ~100× the unit-cell period, so at our scales the exact calculation
is mandatory. Their exact method is the transfer-matrix method — for *flat*
stacks that's a 1-D problem answerable on CPU.

**G-CA status: fully inside the theorem, but not via the same-material form
(B1').** Hypothesis (vi), "both bodies the same material," isn't met by a
heterogeneous stack. The tempting shortcut — "χ_stack ≤ χ_Au pointwise, so
any Au/SiO₂ stack ≤ bulk Au" — is **invalid**: ε_Au(iξ) drops below
ε_SiO₂(iξ) above ξ≈1.6e16 rad/s **[CPU-A]**, right where the 5 nm gap's
characteristic frequency lives.

What *is* valid is an **envelope corollary**, derived this pass. Define
`ε_env(iξ) = max_m ε_m(iξ)` pointwise over the palette. Any body composed of
those materials, in any arrangement, with `s_min ≥ 5 nm`, obeys
`|E/A| ≤ |E_flat,env(5 nm)|`:

   | envelope | ceiling **[CPU-A]** | vs Au ceiling |
   |---|---|---|
   | {Au, SiO₂} | 2.1245e-4 J/m² | **×1.025** |
   | {Au, Si, SiO₂} (full T1 palette) | 2.6429e-4 J/m² | ×1.275 |

**So the entire Au/SiO₂ multilayer/HMM family — every layer count, every
thickness, corrugated or not — has at most 2.5% headroom over the pure-Au
number.** This rigorously kills lever 2 as a *magnitude* lever and
supersedes theorist §4 recommendation 5 ("weight T1-ML over further
trapezoid search") in the magnitude reading: **T1-ML cannot be a
material-prefactor lever.** It remains valuable as multi-region SCUFF-EM
plumbing validation and as the lateral-contrast physics test it was
pre-registered as (its own hypothesis, unrelated to EMT breakdown).

Direct flat-stack TMM confirms this **[CPU-A]**: every periodic Au/SiO₂
stack on Au *loses* to bulk Au (ratios 0.92–0.97 at 5 nm, 0.67–0.93 at
50 nm, converged by ~5 periods); a bare SiO₂ cap on Au costs 14–58% at 5 nm.

**Closed analytically 2026-08-03 (T1-28), and the answer is stronger than
"loses": the supremum is bulk Au itself.** The arbitrary-N recursion
`lifshitz_nlayer_E_per_A` gives, for `[Au(t)/SiO₂(10 nm)]×3` on Au, a ratio
to bulk Au that rises **monotonically to 1 from below** as the top Au layer
thickens — 0.873 → 0.984 → 0.99994 → 1.00002 at t = 2/10/50/100 nm and a
5 nm gap (0.776 → 0.938 → 0.99915 → 1.00002 at 50 nm; the trailing 2e-5 is
cross-family quadrature noise). Converged by ~5 periods at every thickness.
So **no vertical Au/SiO₂ layer schedule beats bulk Au — the best it can do
is stop diluting.** The physics is one-line obvious in hindsight (burying a
lower-ε material under Au can only lower the stack's reflectivity), but it
is now measured over the whole two-parameter family rather than at a few
sample points, and it needs no SCUFF-EM row. Consistent with, and tighter
than, the ×1.025 envelope cap above.

**Expected multiple: ≤×1.025 rigorous; ×0.67–0.97 in every flat stack
actually evaluated.** The slot below this line was **PENDING** until
`literature_miner/2026-08-02_report.md` landed; it is now **filled, and the
answer is that there is no number** (§1b/§1d of that report, wording applied
here by this file's owner 2026-08-03 as the report requested):

> **No paper reports an Au/SiO₂ HMM Casimir enhancement against a same-gap
> bulk-Au baseline; every published HMM enhancement figure uses a dielectric,
> bulk-SiC, bare-hBN, or perfect-conductor baseline.**

Every apparent large-enhancement claim in this space is a baseline mismatch,
and most are additionally outside the {Au, SiO₂} palette: Song *PRA* 95,
023814 (2017) vs *dielectrics*; the *Nanotechnology* 33, 245001 (2022) ~4×
vs bulk **SiC** in a nonequilibrium rotating geometry; *Nanomaterials* 12
(2022) at 0.145 F₀ vs **PEC** — i.e. far *below* the PEC ceiling, not above
Au; *Sci. Rep.* 10, 16515 (2020) qualitative and running *against* HMM;
Song *Opt. Express* 26, 34461 (2018) **wrong sign** (repulsive = less
negative energy). **Zero** claims were found that would need adjudicating
against the ×1.025 envelope corollary — nothing in the literature challenges
it. The closest quantitative anchor inside our materials, Esquivel-Sirvent &
Schatz (arXiv:1103.6267, Au inclusions in an SiO₂ matrix), sizes the whole
**EMT-ambiguity effect at tens of percent, not orders of magnitude** (~8% at
f=0.015 to ~62% at f=0.25, always as a reduction η<1 vs perfect conductors)
— consistent with the ×0.67–0.97 TMM numbers above and with a ≤×1.025 cap.
Its baseline is PEC, so it does not fill the slot either.

The JAP paper remains about EMT *accuracy*, not enhancement over Au, and is
dated **2023, not 2024** (`literature_miner/2026-07-23_report.md` §3
citation, corrected by the 2026-08-02 report §3).

**Is EMT-breakdown the same experiment as T1-ML? No.** T1-ML
(`scripts/run_multilayer_batch.py`) tests *lateral* contrast — one etched
coating over a substrate, groove floors expose substrate, ridge tops expose
metal. EMT-breakdown is a *vertical* question — N alternating layers at
period p, sweeping p/d through the EMT-validity boundary. A different batch
design would be needed: flat stacks, N∈{2,5,10}, period∈{10,20,40} nm at
50/50 fill, gap 50 nm, measured against bulk-Au and an EMT-tensor reference.
**Recommendation: do not spend container time on it.** The flat vertical
question is a 1-D transfer-matrix problem answerable on CPU by extending
`scripts/lifshitz_multilayer.py` to N layers (a four-line recursion), and
the envelope corollary already caps the answer.

**Risk.** *Physics:* low — doubly supported (rigorous cap + direct TMM); the
envelope corollary itself is new and unreviewed. *Firewall:* clean.

---

## 4. Gain media — REJECTED, verdict already settled

`docs/t1-weyl-casimir-literature.md` §5 already ruled this
**reject-by-construction**, and it stands. Three independent reasons: (i)
F1/F3 — non-equilibrium pumped media are the canonical vacuum-energy-
extraction shape; (ii) genuine gain violates the Kramers–Kronig/passivity
relations the entire Lifshitz/SCUFF-EM formalism rests on, so a causal
scalar ε(iξ) structurally *cannot* encode net gain — the solver is its own
firewall here; (iii) the one paper with direct numbers (arXiv:0902.1613)
finds gain **reduces** attraction and can drive it to zero or repulsive —
the wrong direction even taken at face value. It also violates hypothesis
(ii) *passivity* of the theorem, so it inherits no bound either. **No
expected multiple is assigned — assigning one would launder a rejected
class.** Not ranked. Not to be re-litigated.

---

## 5. Nonlocality / spatial dispersion — an accuracy caveat on our own numbers, not a lever

**Mechanism.** At few-nm gaps the local Drude/Lorentz ε(ω) used by SCUFF-EM
and `lifshitz_ref.py` breaks down: electron spill-in/spill-out, surface-
enabled Landau damping, and finite Thomas–Fermi screening shift the
effective reflection plane. The modern formulation is Feibelman
d-parameters. Zhang & Ding, *PRL* 134, 146901 (2025), arXiv:2403.11849 —
mechanism is *force softening*, "surface electrons effectively altering the
distance seen by the Casimir interaction," explicitly stating it **"can
either enhance or suppress… depending on materials and crystal facets."**

**G-CA status: this is the theorem's own stated soft spot.** Hypothesis
**(vii)** requires `s_min` above the spatial-dispersion regime. The
champion's `s_min = 5.146 nm` sits right at the boundary the literature
flags (classical theory degrades below 10–20 nm). This is the single most
important honest caveat on the whole bound — shared by our own Lifshitz
reference, so it doesn't favour either side of the eta/ceiling comparison,
but the *fraction-of-ceiling* number (50.3%) inherits an unquantified
systematic on both numerator and denominator.

**Direction: mostly suppression, sign not universal for Au.** The dominant
framing in the literature is softening/reduction; older nonlocal-screening
estimates put the correction at ~1% at 100 nm and "a few percent" at small
separations. But Au specifically is reported to spill *in* at some
frequencies and *out* at others, so the net sign for a real Au facet is
genuinely ambiguous rather than certainly negative. **Magnitude at 5 nm:
ORDER-UNKNOWN** — full text of arXiv:2403.11849 was not machine-extractable
this pass (PDF binary), no per-material percentage recovered. Working
estimate O(few%) to O(10%) at 5 nm, **UNVERIFIED**.

**Not a design lever.** d-parameters are a fixed material/facet property,
not something to optimise. The correct action is a caveat, not an
experiment: our absolute `|E/A|` numbers at `s_min≈5 nm` are probably a few
percent optimistic, and the G-CA ceiling inherits the same error.

**Experiment.** Not SCUFF-EM-representable as written — d-parameters need a
modified surface boundary condition, not a bulk ε. The tractable proxy is
CPU-only: recompute `E_flat,Au(s)` for s∈{3,5,10,25,50} nm with the
reflection plane shifted by ±d⊥∈{0,±0.1,±0.3} nm and report the induced
spread as a systematic band on the ceiling table. Cheap, honest, no
container.

**Risk.** *Physics:* the effect is real and well-established; risk is
over-claiming its size from a paper only abstract-read. *Firewall:* clean —
this makes the problem harder, the F3-safe direction.

### 5.1 Result of that experiment — the systematic band (2026-08-03)

Run: `python scripts/t1_reflection_plane_systematic.py --json`, CPU-only,
~18 s, no Docker, no SCUFF-EM. Output committed at
`data/artifacts/t1_reflection_plane_systematic.json`. Built on the
validated `lifshitz_ref.py` quadrature; `shift = 0` reproduces it bit-for-bit.

**Method and its one exact simplification.** Each surface's reflection
plane is displaced rigidly and frequency-independently by `shift` (positive
= into the bulk, both surfaces, so `s_eff = s + 2·shift`). At imaginary
frequency this multiplies each `r` by `exp(−2κ·shift)` on **both** TM and
TE, so the whole effect collapses *exactly* onto a gap relabelling
`s → s + 2·shift` — with the material factor `ρ_m` re-evaluated at `s_eff`,
which is why the band is not the naive PEC `(s/s_eff)³`. The script computes
it both ways and gates on their agreement (worst relative deviation 4.7e-16);
that gate is what caught a factor-of-2 error in the round-trip phase during
development. Negative shifts require the plane factor carried in the
exponent, not multiplied onto `r` — `exp(+2κ·shift)` overflows at the top of
the κ grid.

**`|E_flat,Au(s)|` (J/m²) and ratio to unshifted:**

| s (nm) | shift 0 | +0.1 | −0.1 | +0.3 | −0.3 |
|---|---|---|---|---|---|
| 3 | 5.9774e-4 | 0.876 | 1.152 | 0.687 | 1.580 |
| 5 | 2.0729e-4 | 0.921 | 1.089 | 0.788 | 1.306 |
| 10 | 4.7457e-5 | 0.958 | 1.045 | 0.881 | 1.143 |
| 25 | 6.2034e-6 | 0.982 | 1.018 | 0.947 | 1.057 |
| 50 | 1.2325e-6 | 0.991 | 1.010 | 0.972 | 1.029 |

The response scales as `2·shift/s` — negligible at 50 nm (±1% for ±0.1 nm),
severe at 3 nm (−31%/+58% for ±0.3 nm). **The systematic is concentrated
exactly where T1's ceiling lives**, because the ceiling is defined at the
5 nm floor.

**Recommended reporting.** Quote **±0.1 nm (≈1 Å) as the working band and
±0.3 nm as the pessimistic bracket**: 1 Å is already at the Thomas–Fermi
scale, and 3 Å is a deliberately generous upper bracket, not an estimate.
So the Au ceiling should be carried as **2.07e-4 J/m² −7.9%/+8.9%**, i.e.
**[1.91, 2.26]e-4 J/m²**, widening to [1.63, 2.71]e-4 at ±0.3 nm.

**The finding that changes something: the ratio does *not* protect `η`.**
The expectation going in was that `η_max = |E(s_min)|/|E(d)|` would be
robust, since numerator and denominator shift together. It is not — the
response goes as `2·shift/s`, and the champion's numerator sits at 5.15 nm
while its denominator sits at 50 nm, so the numerator moves ~10× more:

| shift (nm) | 0 | +0.1 | −0.1 | +0.3 | −0.3 |
|---|---|---|---|---|---|
| `η_max` | 158.35 | 147.58 | 170.41 | 129.24 | 199.36 |
| headroom vs measured η=84.541 | 1.87× | 1.75× | 2.02× | 1.53× | 2.36× |

The `η_max` band is **86% as wide** as the absolute-ceiling band, not a
small fraction of it. So the theorist report's **"≤1.99× remains from
shape" carries a ±7–8% systematic (±0.1 nm), 1.75–2.02×** — it survives as
a statement ("shape is nearly exhausted") but should not be quoted to three
figures. Caveat in the other direction: the measured η=84.541 would itself
move under the same physics (its local gaps span 5.1–95 nm), and that
correlated shift is **not** quantified here, so the headroom column is an
upper bound on the systematic rather than a confidence interval.

**What this does and does not change.** It does not touch §1's ranking:
every entry there is a *multiple* of the Au ceiling, and the ceiling moving
±8% moves all of them together. It does not rescue any lever — ×1.09 on the
ceiling against a 30-order-of-magnitude gap is still noise. It does put a
number on the plan's "unquantified systematic" language, and it retires the
hope that η being a ratio made it immune.

---

## 6. Other candidates

### 6a. Lower the fab floor — the largest real number in this document

`|E/A| ≤ |E_flat,m(s_floor)|`, and the ceiling scales as
`s_floor^-2.13…-2.28` (theorist §1.6). Relaxing the 5 nm min-feature
constraint moves the ceiling directly **[CPU-A]**:

   | s_floor | Au ceiling | × vs 5 nm |
   |---|---|---|
   | 10 nm | 4.7457e-5 J/m² | 0.23 |
   | **5 nm** | **2.0729e-4 J/m²** | **1.00** |
   | 3 nm | 5.9774e-4 J/m² | **2.88** |
   | 2 nm | 1.3694e-3 J/m² | **6.61** |
   | 1 nm | 5.5666e-3 J/m² | 26.9 |

Not a *material* lever — after G-CA, `s_floor` is the only free parameter
left in the ceiling formula, and ×6.6 at 2 nm dwarfs everything else on this
page. It's a fabrication/constraint-policy question for Filip, not a
physics question — and it collides directly with §5: at 2 nm the local-
response formalism is no longer trustworthy, so the ×6.6 is a formal
ceiling from a model outside its own validity range. **The ceiling grows
faster than our ability to compute it.** Roughness belongs in this same
bucket — engineered roughness is an uncontrolled reduction of `s_min`,
already fully accounted for by G-CA, with no separate mechanism.

### 6b. Si (or Si-capped Au) at the closest-approach point — real, small, in-palette

Si's absolute ceiling at 5 nm (**2.3655e-4 J/m²**) already exceeds Au's by
**14.1%**, because at ξ≈3e16 rad/s Au is nearly transparent (ε_Au≈1.21)
while Si's interband oscillator is still active (ε_Si≈1.61). Flat symmetric
TMM at a 5 nm gap **[CPU-A]**: bulk Si = **×1.141** vs bulk Au; a 10 nm Si cap
on Au (both plates) = **×1.156**; a `Si5/Au2 ×6` stack = **×1.154** (layering
buys ~1.3% over bulk Si, all under the envelope cap from §3 — ×1.304 on this
ε, see `docs/t1-envelope-corollary-review.md` F3). Direction reverses with
gap: at 50 nm bulk Si is only **×0.686** of Au — the lever is specifically
about *what material sits at the closest-approach surface*, exactly where
G-CA says all the energy lives.

**Caveat 1 — CLOSED 2026-08-03, and it moved the lever UP.** The repo's
`eps_si` was SCUFF's `SiliconSlabs` example model, which saturates at 1.035
instead of 1 and was being used 4.5× above its single resonance at ξ_c≈3e16.
It is replaced by a 4-oscillator fit to the Kramers–Kronig transform of
primary measured optical data — Franta et al., *Appl. Surf. Sci.* **421**, 405
(2017) below 40 eV, Henke et al., *ADNDT* **54**, 181 (1993) above — validated
against the f-sum rule (n_eff → 14.20 vs Z = 14), the c-Si valence plasmon
(16.60 vs 16.7 eV), ε(0) = 11.686 vs 11.7, and the independent Palik-based
Klimchitskaya–Mostepanenko approximation (agrees to 2.1% where that one is
valid). Source, method and the full validation battery:
**`docs/t1-si-dielectric-reference.md`**; code `scripts/t1_si_eps_ixi.py`,
tests `foundry/tests/test_si_dielectric.py`.

*This paragraph's own estimate was wrong in sign.* It guessed the fix by
patching `epsf→1` and found −1.35%; the correctly sourced ε is **+2.1%** at
5 nm, because that patch deletes the constant floor without restoring the
UV/VUV oscillator strength the single-oscillator form was standing in for
(ε_Si(i·3e16) = 1.609, not 1.536). Every ×-figure above is the updated one.
Residual model risk at ξ_c is now the ~2% inter-source spread, small against
the ×1.14 effect. **Lesson, generalisable: a one-parameter patch is not a
model-risk estimate — it is direction-unreliable.**

**Caveat 2 (open).** A flat-5-nm ratio doesn't transfer to a corrugated
d=50 nm geometry — must be measured.

**Experiment.** Two-row batch, champion geometry verbatim from
`winner_g8.json`, material the only changed variable — `champion_Si` and
`flat_Si` at ny16, 50 nm gap, GL-8 ξ with the MIN-GAP rule, CC BZI (style of
`scripts/t1_pec_limit.py`). Gates (all restated on the 2026-08-03 ε): G-CA
(`eta ≤ eta_max(50,hod,"Si")=279.9`, was 271.4 — a *looser* gate, so no
already-passing row is put at risk), the envelope cap
`|E/A| ≤ 2.7022e-4 J/m²` (was 2.6429e-4), plus a QC row
`E_flat,Si/E_flat,Au` at 50 nm = **0.686±10%** (was 0.693) **[CPU-A]** as free
insurance on the material path. Pre-register `|E/A|_Si/|E/A|_Au` before running;
predicted 0.7–1.15, wide band because the two ends of the profile favour
different materials. Cost ~1 container-day, same class as T1-26.

**Risk.** *Physics:* moderate — genuine effect, small size, real model
uncertainty, unproven transfer to corrugated geometry. *Firewall:* clean.

### 6c. Context, not ranked: aluminium

`docs/t1-al-amendment-proposal.md` (PROPOSAL ONLY, pending Filip's ruling on
the {Au,Si,SiO₂} constraint) quantifies bare Al at +31–48% over Au at
10–50 nm, compromised to +1–16% by native oxide. New this pass: at the
**5 nm floor** — the gap that actually sets the ceiling — bare Al is
**×1.542** over Au (3.1962e-4 J/m², 0.092 of PEC) **[CPU-A]**, bigger than
the doc quotes at larger gaps. But the oxide penalty scales the wrong way: a
2 nm oxide per side inside a 5 nm closest-approach gap leaves 1 nm of
vacuum. **G-CA makes the Al case both more attractive and more hopeless**;
the doc's "this is a save, not a green light" verdict stands.

---

## 7. Overall ranking (repeated from §1, with reasoning)

Ranked by realistic expected impact, weighted by physics risk and firewall
cleanliness:

1. **Lower the fab floor (§6a)** — the only parameter left in the ceiling
   formula, the only one worth more than 2×, but a constraint-policy
   decision for Filip that runs straight into the nonlocality wall it would
   create.
2. **Si at the closest-approach surface (§6b)** — small (×1.13, capped at
   ×1.275) but real, in-palette, cheap, firewall-clean, testable in two
   rows.
3. **Nonlocality (§5)** — not a lever, but the highest-value *epistemic*
   item on this page: the one assumption both our measurement and our
   ceiling share, one CPU-side sensitivity study away from being
   quantified.
4. **Multilayer/EMT breakdown (§3)** — now rigorously capped at +2.5% for
   {Au,SiO₂} and empirically below 1.0 in every flat stack evaluated;
   demoted from theorist §4 recommendation 5 to a plumbing-validation and
   lateral-contrast experiment only (T1-ML's actual pre-registered
   hypothesis).
5. **μ-engineered metamaterials (§2)** — outside the theorem but pointing
   the wrong way at small μ, requiring EUV-frequency magnetism no known
   mechanism supplies. Expected ×1.0001. Worth exactly this write-up and no
   container time.
6. **Gain media (§4)** — rejected, no ranking, no number.

**The honest headline:** no material lever inside T1's representable
physics moves the 2.0728e-4 J/m² Au ceiling by more than ~27%; the full
palette envelope is 2.6429e-4 J/m², 7.6% of PEC. Against the mission's
~30-order-of-magnitude gap, every entry on this page is noise at the density
level — which is exactly why §8 below turns to volume/area scale-up rather
than density.

**Container recommendation when run-002's window opens:** T1-26 (PEC limit,
already pre-registered, `docs/t1-pec-limit-prereg.md`) first, then the
two-row Si champion+flat batch (§6b) — nothing else on this page earns
solver time. §3, §6a and §5 are answerable CPU-only; §2 and §4 should not be
run at all.

---

## 8. Three-month parallel workstream plan (2026-08-02 → ~2026-11-02)

Two structural facts drive this plan: (a) run-002's container window doesn't
open until `data/t1_cmaes/run-002/summary.json` exists, est. 2026-08-05/06,
and the one-container rule means only one Docker job runs at a time; (b) the
hardware is 2 CPUs / 3.7 GB RAM (`STATE.md`), so CPU-only work is genuinely
parallel with a running container, but "parallel" for compute-heavy Python
(surrogate fits, TMM sweeps) means *interleaved*, not simultaneous with a
container-eval-adjacent process — schedule accordingly, don't launch two
CPU-heavy batch jobs at once either.

The density-lever survey above (§§1–7) closes out most of what a single
Casimir cell can give T1 — real leverage now has two remaining directions:
(i) the small, real, in-palette wins that are cheap to bank (§6a/6b, and
finishing the honest error budget in §5), and (ii) **scaling the assembly**
— since per-unit-area density is nearly maxed at ~2e-4 J/m² regardless of
material, the only way left to move total negative energy by orders of
magnitude is total *area/volume* of correctly-shaped Casimir cells, tiled
into a macroscopic structure ("bigger box"). That is a different kind of
problem (mechanical/structural, edge-effect, assembly-tolerance) than
anything T1 has designed for yet, and it's the more consequential of the two
threads for closing CLAUDE.md's ~30-order-of-magnitude scale gap. This plan
treats §8a (density mop-up) and §8b (bigger-box scale-up) as parallel
tracks, with §8b as the priority once the mop-up items are queued.

### Month 1 (Aug 2026) — CPU mop-up alongside run-002's tail, then two container rows

**CPU-only, start immediately (run-002 still owns the container):**
- Independent review + commit of the §3 envelope corollary
  (`ε_env(iξ)=max_m ε_m(iξ)` argument) — it's new, unreviewed, and
  load-bearing for demoting T1-ML's magnitude expectations. A second
  implementation should reproduce the {Au,SiO₂}=×1.025, {Au,Si,SiO₂}=×1.275
  numbers before they're cited outside this doc.
- ~~N-layer extension of `scripts/lifshitz_multilayer.py`~~ **DONE
  2026-08-03 (T1-28).** `lifshitz_nlayer_E_per_A`, arbitrary layer count,
  pinned against the 1-layer and bare-substrate limits. Verdict in §3: the
  vertical Au/SiO₂ question is closed — the supremum over all layer
  schedules is bulk Au, approached from below, never exceeded. No SCUFF-EM
  row needed for it.
- §5 reflection-plane sensitivity band: recompute `E_flat,Au(s)` for
  s∈{3,5,10,25,50} nm with the surface plane shifted ±0.1/±0.3 nm, report
  the induced spread as a systematic on the ceiling table. Small script,
  commits directly.
- ~~Source a better Si ε(iξ) (§6b caveat 1)~~ **DONE 2026-08-03.** Primary
  reference is Franta et al., *Appl. Surf. Sci.* **421**, 405 (2017) +
  Henke et al., *ADNDT* **54**, 181 (1993), KK-transformed and validated
  against four independent physical constraints; ε→1 as ξ→∞ by construction.
  `docs/t1-si-dielectric-reference.md`, `scripts/t1_si_eps_ixi.py`. The Si
  lever moved **+2.1%** (up, not down) — §6b restated throughout.
- ~~Dispatch a literature-miner pass to fill the PENDING slot in §3~~
  **DONE — `literature_miner/2026-08-02_report.md`, answer NEGATIVE.** No
  paper reports an Au/SiO₂ HMM enhancement versus same-gap bulk Au; every
  published figure uses a dielectric, bulk-SiC, bare-hBN or PEC baseline,
  and zero claims need adjudicating against the ×1.025 cap. The bullet's own
  prior ("the honest expectation is 'no' or 'small'") was right. Wording
  applied to §3 on 2026-08-03. **This closes the lead rather than feeding
  it** — it stops T1-ML being mis-scoped as a magnitude search, which
  together with T1-28 leaves T1-ML as a lateral-contrast test only.

**Once run-002 writes `summary.json` (est. 2026-08-05/06) and the container
window opens:**
- T1-26 PEC limit (already frozen in `docs/t1-pec-limit-prereg.md`) — this
  was queued ahead of everything in this doc and stays ahead of it.
- T1-ML retry, now explicitly reframed (per §3) as a plumbing-validation +
  lateral-contrast test, *not* a magnitude search — record that
  expectation before the run so a null/small result isn't mistaken for a
  bug.
- The §6b two-row Si batch (`champion_Si` + `flat_Si`), pre-registered
  predictions frozen before dispatch per repo convention.

**Decision to surface to Filip (not send this doc, just relay the
question when next in contact):** fab-floor policy. §6a shows lowering
`s_floor` below 5 nm is the single largest lever in this whole document
(×2.9 at 3 nm, ×6.6 at 2 nm) but pushes past where the nonlocal-response
formalism (§5) is trusted, and likely past what SCUFF-EM's mesh can resolve
without the corner-degeneracy pathology T1-24 already hit at ny32. This is a
fabrication-capability and risk-tolerance call, not a physics ruling with
precedent — appropriately Filip's to make, not mine to pre-empt.

### Month 2 (Sep 2026) — grade the Month-1 runs, start the bigger-box design

- Grade T1-26 and the Si batch against their pre-registered predictions
  (P1–P4 for PEC, the §6b band for Si); update `docs/t1-synthesis.md` or
  equivalent with the settled numbers.
- Begin a `docs/t1-scale-up-design.md` in the style of `docs/t1-l2-design.md`
  — pre-registered, not just prose — asking: **how does total achievable
  negative energy scale with the number/area of tiled Casimir unit cells**,
  given (i) each cell is now capped at ~2e-4 J/m² · (cell area), (ii) real
  assemblies need structural supports between cells (dead area, not
  Casimir-active), (iii) edge effects at a finite array's boundary reduce
  per-cell yield relative to the idealized infinite-plate 1D sweep geometry
  T1 has used throughout. This is the natural next design doc once density
  is understood — it was out of scope for the geometry/material search but
  is now the load-bearing open question.
- If Filip has ruled on the fab-floor question: either scope a sub-5nm
  mesh-feasibility check (extending the T1-24 ny32 corner-degeneracy
  lessons to smaller absolute gaps) or close that thread and note it as
  policy-closed.
- Keep the CPU-only mop-up items from Month 1 moving in whatever slack time
  the container schedule leaves; none of them are blocking.

### Month 3 (Oct 2026) — first scale-up numbers, mission-level synthesis

- First "bigger box" evaluation: a coarse-mesh, reduced-fidelity SCUFF-EM
  batch (or, if the geometry is separable, an analytic tiling of the
  already-measured single-cell result) giving a first total-`|E|`-vs-array-
  area curve, including the structural dead-area penalty from the Month-2
  design doc. This does not need to be a large or expensive batch — the
  goal is a first-order scaling law (linear in area minus a fixed dead
  fraction, or something worse if edge/finite-size effects are large), not
  a final number.
- Write a mission-level synthesis updating CLAUDE.md's "~30 orders of
  magnitude" scale-gap estimate with (a) the now-tightened per-area ceiling
  from this document (2.07e-4–2.64e-4 J/m² depending on palette, vs the
  project's earlier looser PEC-scaled estimates) and (b) the first
  scale-up curve from this month — i.e. answer, as concretely as the data
  allows, "how much *area* of ceiling-density Casimir cells would it take
  to meaningfully close the gap to the ~700 kg target, and is that area
  physically buildable." This is the number that actually tells the project
  whether the T1 foundry stretch goal is still alive after geometry+material
  are both understood, or whether effort should re-weight toward T2
  ignition (positive-energy solitons, the mission's floor) per CLAUDE.md's
  Floor/Stretch framing. That determination is a recommendation for Filip
  to rule on, not something this plan pre-decides.

**Firewall discipline across all three months:** every item above is a
*ceiling* or *scale* calculation — no extraction mechanism, no thrust claim,
no timeline promise, and any QI-adjacent number (if the scale-up work
touches dynamic configurations later) gets the Ford–Roman CI check before
being reported as anything but a bug candidate. F1–F4 apply throughout.

---

## Sources

- Kenneth & Klich, *PRB* 78, 014103 (2008), arXiv:0707.4017 — T-operator
  positivity, Lemma B.1; magnetic term negative after Wick rotation.
- Kenneth & Klich, *PRL* 97, 160401 (2006) — attraction for mirror-symmetric
  pairs, arbitrary ε and μ.
- Boyer, *PRA* 9, 2078 (1974) — electric/magnetic repulsion, asymmetric
  configuration.
- Rosa, Dalvit & Milonni, *PRL* 100, 183602 (2008), arXiv:0803.2908; *PRA*
  78, 032117 (2008), arXiv:0807.3572 — Casimir–Lifshitz theory and
  magnetodielectric metamaterials.
- Landau & Lifshitz, *ECM* §79 (μ(ω)=1 at optical frequencies), §123 (KK
  form of ε(iξ)).
- Hu, Wu, Ge & Huang, *J. Appl. Phys.* 134, 093102 (2023) — EMT validity for
  Casimir between HMMs (gap ≳100× unit cell).
- Zhang & Ding, *PRL* 134, 146901 (2025), arXiv:2403.11849 — nanoscale
  Casimir force softening from quantum surface responses.
- arXiv:0902.1613 — impact of amplifying media on the Casimir force (gain
  *reduces* attraction).
- Ordal et al., *Appl. Opt.* 24, 4493 (1985) — Al Drude parameters.
- Repo: `data/research/agent_reports/theorist/2026-08-02_report.md`;
  `docs/t1-weyl-casimir-literature.md` §§3, 4d, 5; `docs/t1-al-amendment-
  proposal.md`; `docs/s2-benchmark.md` §7; `data/research/agent_reports/
  literature_miner/2026-07-23_report.md` §§3, 5 and
  `literature_miner/2026-08-02_report.md` §§1b, 1d, 3 (the HMM/EMT
  negative that fills §3's last open slot); `scripts/
  t1_closest_approach_bound.py`; `scripts/lifshitz_ref.py`; `scripts/
  lifshitz_multilayer.py`; `scripts/run_multilayer_batch.py`; `scripts/
  run_t1_sweep.py` (`MATERIAL_BLOCKS` — `Eps(w)` only, no `Mu(w)`).

## Open items and honesty notes

- Three things in this doc contradict or supersede existing repo docs:
  (i) theorist §4 recommendation 5 ("weight T1-ML over further trapezoid
  search") is undercut by the §3 envelope corollary — T1-ML is now a
  plumbing/lateral-contrast test, not a magnitude lever; (ii)
  `literature_miner/2026-07-23_report.md` §3 dates the HMM/EMT paper as
  2024 — it is 2023 (**retracted by that miner itself** in
  `literature_miner/2026-08-02_report.md` §3, along with a method claim
  from the same earlier report); (iii) the μ-lever's small-Δ *suppression* result
  reads against the natural interpretation of theorist §1.7's "cuts both
  ways" caveat as an open opportunity — it's open, but the physics leans
  against us, not neutral.
- The §3 envelope corollary (`|E/A| ≤ |E_flat,env(s_floor)|`,
  `ε_env=max_m ε_m` pointwise in ξ) is new this pass, follows from Steps
  2/4/5 of the theorist's proof with no additional hypotheses, but has had
  **no independent review** — flag accordingly if cited elsewhere.
- All **[CPU-A]** numbers throughout §§2–6 are scratchpad arithmetic, not
  committed scripts, not container-verified. Re-implement and commit before
  treating any of them as more than a planning input.
- §5 (nonlocality) magnitude at 5 nm is ORDER-UNKNOWN, not merely
  approximate — the source paper's full text wasn't machine-readable this
  pass. Don't upgrade the "few % to ~10%" working estimate to a citable
  number without reading it properly.
- Not covered here (genuinely out of scope, not overlooked): finite-T
  effects beyond the passing mention that the theorem tolerates them if
  applied identically to both sides; roughness beyond folding it into the
  `s_floor` bucket (§6a); any T2/warp-metric implications — this is a T1
  document only.
