---
tags: [audit, roadmap, levers, casimir, qi, t1, t2, vc, independent-review]
type: agent-report
date: 2026-08-22
run_date: 2026-08-20
task: VC COMMAND 4 (brief 2026-08-19T20:27Z demand #1) — independent audit of
      the lever roadmap `theorist/2026-08-26-lever-roadmap.md`: re-derive every
      CLOSED verdict from its primary report, re-derive the 12.64 / 15.24
      numbers from raw artifacts, sanity-check the single ranked priority (P1)
auditor: independent session (Fable); did NOT trust the roadmap's own verdicts
inputs re-read in full: N8 floor-volumetric, N3 nonlocal-floor, N4 three-body,
        N5 driven-redistribution, N6 coherence-budget, 2026-08-05 new-physics,
        2026-08-03 mu-neq1 (§0–1), Ir promotion audit, docs/qi-analysis.md,
        STATE.md (G-CA / envelope / T1-28 / lateral / μ≠1 entries),
        data/artifacts/n8/t1_floor_volumetric.json, data/vc/2026-08-19-update.md
compute: CPU-only, no Docker. Re-ran `scripts/t1_floor_volumetric.py --check`
         (11/11 PASS, 11 s) and `lifshitz_ref` Ir/PEC pins; all closed-form
         arithmetic reproduced in §10.
status: delivered — coordinator merges; no frozen doc edited
---

# Lever-roadmap audit — every CLOSED verdict re-derived from source

**Verdict in one line.** The roadmap's four CLOSED verdicts all survive
independent re-derivation; none REOPENS. Two *sub-claims* are **disputed on
wording/attribution, not on substance** (the "nonlocality's sign is against
us" line is model-conditioned, and "CLOSED-by-theorem" for stacked layers is
carried by the envelope corollary + N4 grouping, not by T1-28). Every number
the roadmap quotes re-derives to ≤0.3 % from the raw artifacts. The one
ranked priority (P1, demand-side) is sound as a *decision gate*; the phrase
"only axis with orders-scale room" should be read as "only axis not yet
computed", and I recommend that rewording for the VC one-pager.

Rating scale used: **CLOSED-verified** (re-derived; theorem and applicability
window check out), **CLOSED-disputed** (conclusion stands, but a stated
reason/number/wording does not survive scrutiny and should be corrected),
**REOPENS** (conclusion does not follow from the sources).

---

## §0 Audit table

| # | lever (roadmap verdict) | source re-checked | audit verdict | what I found |
|---|---|---|---|---|
| 1 | Stacked layers — vertical / lateral / μ≠1 / N-body — **CLOSED-by-theorem** | STATE (G-CA, envelope, T1-28, lateral), N4 §2, μ≠1 §0–1 | **CLOSED-verified** (attribution corrected) | The *theorem* is G-CA + envelope corollary (arrangement-agnostic) + N4 grouping. T1-28 is a numerical sweep of one family, not a theorem. Applicability window: T = 0, local, passive, μ = 1 at the constituent level, all material in two half-spaces (planar-separable). Cap ≤ ×1.068 (0.03 orders) at 5 nm on {Au, Ir}; **the cap at 0.7 nm is not computed anywhere** (extrapolated, [est]). Open slivers correctly recorded: interdigitated 3-D (N4 §2b), structured intrinsically-magnetic bodies (moot at ξ_c). §3 |
| 2 | Nonlocal / resonant / many-body — **CLOSED (sign is against us)** | N3 §0–6, N8 §5, N4 §3 | **CLOSED-verified as a lever; "sign is against us" CLOSED-disputed** | N3 §6.1 says explicitly the HDM is one-sided (hard wall ⇒ recession only) and jellium d-parameters can spill *out*. The sign of the real-surface correction is **undetermined**; the magnitude is bracketed by the ±0.1 nm band (±0.4 orders at the floor). Roadmap's own P2 already concedes +0.15/−0.34. Resonant shape: G-CA applies (same-material, two-body) ✔. Three-body: N4 ≤0.11 % helpful, planar 1-D, Drude-Au-conditioned ✔. §4 |
| 3 | Driven / dynamic Casimir — **CLOSED, −34.7 orders penalty** | N5 §0,4; N6 §0,3,7; new-physics §0,N5; qi-analysis §1 | **CLOSED-verified; "−34.7-order penalty" framing CLOSED-disputed** | Magnitude (N5, O(δ₀²)/~120 vs O(δ)), duration (N6 law, t_hold ~1e-18 s at nm gaps) and the τ⁻⁴ QI ceiling all re-derive. But the 47.3 − 12.6 = 34.7 subtraction compares **what dynamics can add** (≤3e-28 J/m³ at τ = 1 m/c) with **what static supplies** (1.456e7): dynamics is static + ~1e-35, not 34.7 orders *worse* than static. Also: the N5 static/driven ratio is **66×** for the narrow-slab champion, not 600–2400× (that range is the default geometry); verdict unchanged because realistic δ₀ ~ 1e-3 makes it ≥5 orders. The §2 "×1.44 coincidence" is an exact identity 32π⁴/2160 for every s, not a coincidence. §5 |
| 4 | Vacuum-engineered states (squeezed / prepared / gain / thermal) — **CLOSED-by-theorem** | N5 §2 (T1, T2), N6 §5.1, roadmap §6.1 corollary | **CLOSED-verified** | T1 re-derived; it also survives degenerate spectra (3-D cavities) because ρ̄ = Tr(N·W) with both N and W PSD — stronger than N5 states. T2 + the roadmap's Gaussian→all-states corollary is correct (⟨:T₀₀:⟩ is affine in V; every V ⪰ −iΩ/2 is Gaussian-realizable) and in fact already implicit in T2's Tr(N^F W̃) form. Window: free/quadratic dynamics, infinite-time averages; transients are QI-shaped (FHR 2002 door priced correctly in §6.4). Thermal e^(−762) ✔, critical-Casimir 4.1e3 J/m³ ✔, gain = F1 ✔. §6 |
| — | Certified floor 12.64 / buildable 15.24 / band 12.15–13.00 | N8 JSON, N8 §2–4, Ir audit | **re-derived ✔** — but "certified" should read "model-of-record upper bound" | All six numbers reproduce from `E_add/(s+t)`; pins 11/11 re-run PASS; `lifshitz_ref` gives Ir/PEC = 0.1191 / 0.0307 / 0.0220 at 5 / 1 / 0.7 nm exactly as quoted. N8 itself says (c) is an **upper bound** on the film-ε axis and carries a one-sided −46 % image-force risk → the one-sided-charged floor is **~12.9–13.0 orders**, not 12.64. §2 |
| — | Materials ≤0.1 orders; PEC cap ×45.5 / 1.85 orders; 24× n_e | Ir audit, Q-2 screen, N8 §6 | **verified** | ×45.5 per area ✔; ×71 volumetric uses the Ir period (1.22 nm) — zero-thickness PEC plates would give ×124 (2.09 orders); either way unreachable. n_e = 1.44e31 m⁻³ ✔. §7 |
| P1 | Demand-side alignment = single priority | new-physics N6/N7, qi-analysis, N8 §8 | **sound as a decision gate; reword** | Cheap, unrun, decision-relevant ✔. PEC stress diag(ρ, −ρ, −ρ, 3ρ): NEC violation is 4\|ρ\| along the normal and **exactly zero** in-plane → component factor ∈ [0, 4], "a factor, not orders" ✔. Sampling: for any τ ≳ 1 ns the QI ceiling is ≥45 orders below target, so the static ground-state number is the honest supply at *every* τ; Test 2's outcome for the two computed families is already predictable (≥33 orders). "Orders-scale room" = "uncomputed for positive-energy families", where a positive answer makes T1 *irrelevant*, not closer. §8 |

**Net for the VC:** the static wall verdict is audit-clean. No closed lever
reopens. The corrections owed are to *wording* (four items, §9), and one of
them moves the headline the wrong way for marketing and the right way for
honesty: the floor is 12.64 **central**, ~12.9–13.0 once the one-sided
systematics N8 itself lists are charged.

---

## §1 Method

1. Read the roadmap once, then **put it aside** and read each primary report
   in full (N3, N4, N5, N6, N8, new-physics, μ≠1 §0–1, Ir audit,
   qi-analysis, the STATE theorem entries) *before* re-reading the roadmap's
   verdict on it.
2. For every number tagged `[N#]` I went to the artifact (`n8/*.json`,
   report tables); for every `[calc]` I recomputed from constants (§10).
3. Re-ran what is cheap and CPU-only: `t1_floor_volumetric.py --check`
   (11 pins, PASS, 11 s) and the `lifshitz_ref` Ir/PEC ratios at 5/1/0.7 nm.
4. For each theorem-closure I wrote down the hypothesis list and checked
   whether the lever's physics sits inside it (applicability window), and
   whether the source report itself flags any one-sidedness the roadmap
   dropped.

Nothing in this audit is a new solver run; nothing edits a frozen doc.

---

## §2 The numbers of record, re-derived from raw artifacts

From `data/artifacts/n8/t1_floor_volumetric.json` `record` block
(E_add in J/m², period in nm), `u = |E_add|/(s+t)`, `ρ = u/c²`,
orders = log₁₀(700/ρ):

| point | E_add | period | u (J/m³) | ρ (kg/m³) | orders | roadmap |
|---|---|---|---|---|---|---|
| (a) 5/5 nm | −3.6147e-4 | 10.000 | 3.6147e4 | 4.0217e-13 | **15.241** | 15.24 ✔ |
| (b) 2.5/1.63 | −1.3694e-3 | 4.1345 | 3.3122e5 | 3.6851e-12 | **14.279** | 14.28 ✔ |
| (c) 0.7/0.52 | −1.7766e-2 | 1.2203 | 1.4559e7 | 1.6198e-10 | **12.636** | 12.64 ✔ |
| (c) plane −0.1 | | | 3.5225e7 | 3.92e-10 | 12.25 | |
| (c) plane +0.1 | | | 6.7215e6 | 7.48e-11 | 12.97 | |
| (c) worst-on-worst | | | 6.3e6 / 4.4e7 | 7.0e-11 / 4.9e-10 | **13.00 / 12.15** | ✔ |

Cross-checks that do not depend on N8's own script:

* `lifshitz_ref.lifshitz_E_per_A(s, EPS["Ir"])`: −4.1292e-4 (5 nm),
  −1.3323e-2 (1 nm), −2.7775e-2 (0.7 nm) J/m²; PEC −3.4672e-3 / −0.4334 /
  −1.2636. Ratios **0.1191 / 0.0307 / 0.0220** — the roadmap's §7.1 table to
  4 s.f. ✔. Headroom to PEC ×8.4 / ×32.5 / ×45.5 ✔.
* Plate rest-mass vs |ρ\*| at (c): 22.56e3 × 0.426 = 9.62e3 kg/m³ vs
  1.62e-10 → 5.9e13 = 13.77 orders ✔ (roadmap "13.8").
* VC update (`data/vc/2026-08-19-update.md` lines 7–10) does say 15.5 / 13.7 /
  "~1.3 orders headroom" / "~14 unfinanced"; N8 (run later the same day)
  supersedes to 15.24 / 12.64 / 2.6 banked + ~0.4 / ~12.6. Roadmap §11.1–2 ✔.

**Audit finding F-A (wording): "certified" overstates (c).** N8 §7.5 states
(b) and (c) are **upper bounds** on the thin-film-ε axis (2.35 ML of Ir with
bulk ε), and §7.4 lists image-force barrier lowering at −46 % (one-sided,
W_eff = 2 eV → 7.87e6 J/m³ → **12.90 orders**). Neither is folded into 12.64.
The defensible relay is: *central 12.64, symmetric band 12.15–13.00 from the
reflection plane, one-sided systematics push the realistic floor toward
12.9–13.0.* Nothing in the roadmap's conclusions depends on the difference
(it is 0.3 orders against a 12.6-order gap), but "certified" is the wrong
word for a number two of whose inputs are stated upper bounds.

---

## §3 Lever — stacked layers (vertical / lateral / μ≠1 / N-body): CLOSED-verified, attribution corrected

**What the roadmap claims.** "Closed by theorem, four independent arguments";
T1-28 cited first ("the supremum over all layer schedules is bulk Au itself").

**What the sources actually establish.**

| layer | nature | hypotheses (applicability window) | source |
|---|---|---|---|
| G-CA closest-approach ceiling | **theorem** (Kenneth–Klich PRB 78 Lemma B.1 + Weyl monotonicity on RGEJK) | T = 0, local, isotropic, passive, **μ = 1**, two-body, same material both sides | STATE headline; 166/166 rows gate |
| §3 envelope corollary | **theorem** (restores "same material" via ε_env; Step-2 domination χ_Ω ≤ χ_env·1_H is **pointwise**, so arrangement-agnostic) | as above; all material confined to the two half-spaces | docs/t1-envelope-corollary-review.md, STATE; 3321-config falsification, none |
| N4 grouping | **theorem-grade extension** to planar N-body: split at any vacuum plane, each gap obeys the envelope cap | needs *some* separating vacuum plane | N4 §2 (P4 gate 9/9) |
| T1-28 vertical sweep | **numerical**, one family [Au(t)/SiO₂(10 nm)]×N, ratio → 1 from below | — | STATE T1-28 entry |
| lateral closure | envelope (theorem) + two dilution limits (additive: convex combination; EMT: Wiener bracket ≤ +5.7 % at 10 nm, +0.00 % for Au/SiO₂) + buildability pincer | EMT window needs Λ ≤ d/100 ≈ 0.05–0.5 nm vs 5 nm feature floor | docs/t1-lateral-contrast-design.md, STATE |
| μ≠1 | Prop. M1 (flat, passivity ⇒ \|r\| ≤ 1 ⇒ ≤ PEC) + frequency argument (μ(iξ_c) − 1 ≤ 1.1e-7) + **constituents-not-effective-medium** (a metamaterial of nonmagnetic constituents is pointwise μ = 1) | structured *intrinsically* magnetic bodies remain "bounded by nothing proven" (STATE) — moot: no intrinsic magnetic response at 20 eV, less at 141 eV | μ≠1 §0 |

**Audit reading.** The closure is genuine and *is* by theorem — but the
theorem is the **envelope corollary + N4 grouping**, with T1-28 as a numerical
confirmation for one family. The roadmap's table (§4) puts T1-28 first and
calls its result a "supremum over all layer schedules", which T1-28 does not
prove (it sweeps one two-material family). Recommend re-attributing in the
one-pager: *"closed by the envelope corollary (theorem, arrangement-agnostic)
and the N4 grouping argument; confirmed numerically by T1-28 and the lateral
bounds."*

**Cap at the floor is extrapolated.** The ×1.068 / ×1.30 caps are 5 nm
numbers (Ir audit §0; STATE). No document computes the {Au, Ir} envelope at
0.7 nm. The roadmap's "at the 0.7 nm floor this lever is worth less than its
own systematic" is physically plausible (both ε(iξ) are Henke-tail dominated
at 141 eV and converge) but is `[est]`, not `[N#]`. It is bounded trivially
by PEC (×45.5) and practically by "tens of %". Not load-bearing.

**Open slivers the roadmap records correctly:** N4 §2b interdigitated 3-D
topology (escapes the premise, unmeshable, G-CA s_min accounting says nothing
lives there); structured intrinsically-magnetic media (no response at ξ_c).
**One sliver the roadmap does not name under this lever:** hypothesis "local"
— nonlocal media are outside G-CA (see §4; N3 §7 says the local-model
ceilings remain valid upper brackets *in the HDM class*, with the spill-out
caveat). This is the same ±0.1 nm systematic, not a new door.

**Verdict: CLOSED-verified.** Upside ≤ 0.03 orders at 5 nm on the current
palette (≤ 0.11 on the stale one); at the floor, unquantified but bounded and
small.

---

## §4 Lever — nonlocal / resonant / many-body: CLOSED-verified as a lever; the sign claim is disputed

**Nonlocal response.** N3 (SRM/hydrodynamic Drude, Kliewer–Fuchs) gives a
rigid recession +0.064 nm/surface for Drude Au; N8 recomputes +0.0031–0.0037
nm for audit-grade Ir (interband background ε_b = 76 screens the longitudinal
plasmon). Charge on u: −0.39 % at 5 nm, −2.6 % at 0.7 nm ✔ (N8 §5). All
reproduce.

**But the roadmap's headline "the sign is against us" is model-conditioned,
and N3 says so itself.** N3 §6.1, verbatim: *"The HDM confines the electron
fluid with a hard wall; its reflection plane can only recede … Jellium TDDFT
d-parameters for real surfaces can have the opposite sign (spill-out,
strengthening) at some frequencies. So this is one-sided model evidence; the
two-sided ±0.1 nm rigid-shift band remains the honest systematic."* For
simple-metal jellium surfaces the static centroid of induced charge d⊥ lies
*outside* the jellium edge (Feibelman), i.e. the effective reflecting plane
moves **toward the gap** — the favourable direction. What the real Ir surface
does at ξ ~ 20–140 eV is not known to the repo. The correct statement is:
*nonlocality is not a lever (|effect| ≤ the ±0.1 nm band = ±0.4 orders at
the floor); its sign is undetermined; the HDM bracket says penalty.* The
roadmap's own P2 ("+0.15 / −0.34 orders, expected value 0") already concedes
this — so the §5 line and the P2 line disagree with each other, and P2 is the
right one.

**Resonant geometries.** G-CA applies (same material, two-body, μ = 1,
local); 166/166 rows; "≤1.99× from shape" is an η artifact at d = 50 nm ✔.
Nothing here lives at the floor.

**Three-body.** N4: dE_queue < 0 at 216/216 points (transmission), capped
per-gap by grouping; irreducible term screening-type for Au/Si, attractive
only for SiO₂ interior at g = 5 nm, ≤ 0.11 % of E_tot, Drude-Au-conditioned
and 1-D ✔. N8 §7.6: periodic cross-talk adds +1.5–3.3 % ✔.

**Tunneling.** N3b/N8: −6.3 % at 0.7 nm (Ir), suppressive only ✔.

**Verdict: CLOSED-verified as a lever (≤ 0 expected, ±0.4 orders bracket);
"sign is against us" → CLOSED-disputed (replace with "sign undetermined,
HDM bracket says penalty"). Routes to P2, which the roadmap already
prioritizes.**

---

## §5 Lever — driven / dynamic Casimir: CLOSED-verified; the "−34.7 orders penalty" framing is disputed

Three legs, each re-derived:

**(i) Magnitude (N5 §4.2).** Driven dressing is O(δ₀²) with δ_eff ≈ δ₀²/120;
static insertion O(δ). From N5's own tables: static/driven = 4.49e-2/7.4e-5 =
**607×** (default geometry, δ₀ = 0.2), 1.12e-2/4.6e-6 = **2435×** (δ₀ = 0.05)
— the "600–2400×" range ✔. **However** the best driven configuration
(narrow slab, −6.8e-4) against the same static point is only **66×**. N5
says this explicitly ("even the best driven configuration … is 1.5 % of the
matched static dip"); the roadmap and N6 quote only the default-geometry
range. Honest range: **~66–2400× at δ₀ = 0.05–0.2**. This does not reopen
anything: an ε-modulation depth δ₀ ~ 0.2 at ω ~ 1e17 rad/s is, per N5 §6,
"science fiction" (real electro-optic δε ~ 1e-3 at ≪ ω₁), and with δ₀ = 1e-3
the O(δ₀²)/O(δ) ratio is ~1e-3/120 → **≥ 5 orders**, not 2–3.

**(ii) Duration (N6).** `ρ̄(t) = ρ_ss + (ρ_F − ρ_ss)e^(−κt)`,
`t_hold = ln(1+r)/κ`, r = 0.0107 default (per-device, [0.002, 0.8]); at
L = 10 nm, ω₁ = πc/L = 9.42e16 rad/s, Q = 10: t_hold = ln(1.0107)·10/ω₁ =
**1.13e-18 s** ✔. r independent of δ₀ (hold cannot be bought with drive
power) ✔; nothing measured held longer than 1/κ (needs r > e − 1) ✔.

**(iii) The QI ceiling (roadmap §2).** A = 3ħ/(32π²c³) = 3.718e-62 ✔
(matches qi-analysis §1.2). τ at −700 kg/m³: 4.93e-21 s, cτ = 1.48 pm ✔.
ρ_QI(τ = 1 m/c) = 3.00e-28 J/m³ → 47.32 orders below target ✔. At the lentz
champion's own τ₀ = 1.41e-8 s it is 49.8 orders — the roadmap's 47.3 is the
*lenient* end; any τ ≳ 1 ns gives ≥ 45. Optical-drive surplus at 5 nm:
(τ_gap/τ_d)⁴ = 1.0e-4 × 4.8e5 = 48 J/m³ ✔.

**Two framing corrections (substance unchanged):**

1. **"Going dynamic is a penalty of −34.7 orders" subtracts two different
   quantities.** 47.3 is the ceiling on the *sustained excess a
   time-dependent state can add* relative to its background; 12.6 is the
   *static ground-state supply*. A driven scheme keeps the static component
   and may add ≤ 3e-28 J/m³ on top of 1.456e7 — i.e. it adds **~1e-35 of the
   static number**. Dynamics is worth +0 orders, not −34.7. The −34.7 reading
   is correct only for a scheme that *replaces* the static plates by a
   driven-field source (DCE photons, squeezed pulses in an empty cavity),
   which nobody proposed. Recommended sentence for the VC: *"at any mission-
   relevant duration the QI caps what modulation can add at ~35 orders below
   what the plates already supply sitting still."*
2. **The "×1.44 coincidence … holds across the whole floor ladder" is an
   identity, not a coincidence:** PEC energy density π²ħc/720s⁴ over the
   Lorentzian QI scale 3ħc/32π²s⁴ is **32π⁴/2160 = 1.443 for every s**. Worth
   saying so — it is *stronger* than a coincidence (both are ħc/s⁴ with O(1)
   coefficients), and it is the structural reason "make it dynamic" never had
   a hidden factor.

**One structural precision the roadmap should carry.** The τ⁻⁴ leg (iii)
bounds *excitations* on top of a background. N5's Floquet-vacuum dip is a
*dressed ground state* — N5 §5 and N6 §5.3 argue (correctly, Fewster–Davies
precedent) that it is not governed by the Minkowski/static-vacuum QI at all,
exactly as static Casimir is not. That channel is closed by legs (i)+(ii)
(magnitude and coherence), **not** by leg (iii). The roadmap's §3 lists all
three legs, so the closure is complete; but the headline should not imply the
τ⁻⁴ arithmetic alone closes the Floquet-redistribution channel.

**Verdict: CLOSED-verified.** Upside ≈ 0 orders at nm gaps; the FHR
redistribution result stays publishable and worth nothing to T1.

---

## §6 Lever — vacuum-engineered states: CLOSED-verified

**N5 Theorem T1 (static cavity, any state).** Re-derived: expand :T₀₀(x₀): in
mode quadratures; under free evolution anomalous terms ⟨a_m a_n⟩ rotate at
ω_m + ω_n > 0 and coherences ⟨a_m† a_n⟩ at ω_m − ω_n; the infinite-time
average keeps N_n w_n(x₀), w_n = (ω_n f_n² + f_n'²/ω_n)/2 > 0 ✔ (N5 verifies
to 3e-5). **Extension the audit adds:** N5 assumes a nondegenerate spectrum
(1-D). In 3-D cavities degeneracies are generic, so coherences within a
degenerate multiplet *survive* the average — but then
ρ̄(x₀) = Tr(N·W) with N_mn = ⟨a_m† a_n⟩ (PSD for any state) and
W_mn = (ω v_m v_n + u_m u_n/ω)/2, v = f(x₀), u = f'(x₀) (rank ≤ 2, PSD), and
the trace of a product of two PSD matrices is ≥ 0. **T1 holds with
degeneracy**, i.e. in 3+1-D and for the EM field (local energy density is a
PSD quadratic form in the mode amplitudes). The 1+1-D caveat does not weaken
this lever's closure.

**N5 Theorem T2 + roadmap §6.1 corollary.** Floquet basis, same argument:
ρ̄ = ρ̄_vacF + Tr(N^F W̃) ≥ ρ̄_vacF. The roadmap's upgrade — inf over all
states = inf over Gaussian states because ⟨:T₀₀:⟩ is affine in the covariance
matrix V and every V with V + iΩ/2 ⪰ 0 is realized by a Gaussian state — is
**correct** for quadratic observables under quadratic dynamics, and is in
fact already implicit in T2's Tr(N^F W̃) form (N^F ⪰ 0 for *any* state).
Recording it as "upgrade to N5 T2" is fine; it is not new physics.

**Applicability window (stated correctly in the roadmap):** free/quadratic
dynamics (no Kerr-type media — that is door 3, "linearity"), infinite-time
averages (transients are QI-shaped; the FHR sharp-time door is priced in
§6.4 at τ ≤ 4.93e-21 s, 1.48 pm — ✔ re-derived), fixed or periodic boundary.
Gain media → passivity broken → not a ground-state energy → F1 ✔. Thermal:
ξ_c/k_BT = 19.7/0.02585 = **762** ✔; critical Casimir k_BT/ξ³ = 4.14e3 J/m³
at 10 nm ✔ (classical fluid free energy, wrong quantity ✔).

**Verdict: CLOSED-verified, 0 orders.**

---

## §7 Materials and the PEC cap (quick verification)

* Q-2 screen / Ir audit: Ir ×1.045 [0.994, 1.231] over corrected Au at 5 nm;
  already banked in N8. Residual ≤ tens of % → ≤ 0.1 orders ✔.
* PEC cap at 0.7 nm: E_PEC/A = 1.2636 J/m²; Ir 2.778e-2 → 0.0220 → ×45.5 ✔.
  Volumetric ×71 uses the Ir period 1.22 nm; zero-thickness PEC plates at
  period 0.7 nm would be ×124 (2.09 orders). Either is unreachable: ε(iξ) ≫ 1
  at 141 eV needs ω_p ≫ 141 eV → n_e = ε₀m_eω_p²/e² = **1.44e31 m⁻³** = 24×
  the 6e29 reference ✔. Even a ×3 partial gain would need ε(iξ_c) ~ 10, i.e.
  ω_p ~ 450 eV. Closed by atomic physics ✔.
* Material and gap levers anti-correlate (11.9 % → 2.2 % of PEC, 5 → 0.7 nm)
  — reproduced exactly by `lifshitz_ref` ✔.

---

## §8 Sanity check of the single ranked priority (P1, demand-side alignment)

**Is it the right next computation?** Yes, on three grounds the audit
confirms independently: it is unrun (no repo doc has the stack's p_∥, p_z, or
any positive-energy-family demand triple), it is cheap (finite-difference
Lifshitz pressure is one derivative of E(s); in the vacuum gap the free EM
field is traceless so p_∥ = (ρ − p_z)/2 for gap-averaged quantities — ~1
session each test is credible), and it is the named input to VC COMMAND 3 /
M-04.

**Component mismatch — pre-computed here so nobody is surprised.** For PEC
plates the stress tensor is T^μ_ν = E₀·diag(−1, +1, +1, −3) with
E₀ = π²ħc/720s⁴, i.e. ρ = −E₀, p_∥ = +E₀, p_z = −3E₀ (tracelessness gives
p_∥ = (ρ − p_z)/2 ✔, roadmap's "p_z = 3ρ" ✔). NEC combinations:
**ρ + p_z = 4ρ** (four times more "exotic" than ρ alone along the plate
normal) and **ρ + p_∥ = 0** (exactly marginal in-plane). So a T2 family that
needs NEC violation along one axis can be fed by a stack oriented normal to it
with an effective factor up to 4 (+0.6 orders); one that needs isotropic
exotic matter gets *zero* from the in-plane components. Real Ir plates will
soften both numbers. Roadmap's "a factor, not orders" ✔.

**Sampling mismatch — the answer is already constrained.** The QI ceiling
A/τ⁴ for any macroscopic crossing time (τ ≳ 1 ns) is ≥ 45 orders below the
700 kg/m³ anchor and ≥ 16 orders below the N8 floor; the only τ-independent
sustained negative density physics allows is a ground-state (Casimir-type)
configuration. So at *every* τ the static number is the honest supply, and
for the two computed families (lentz_smoothed 2.2105e40 J/m³ → 33.2 orders
above the floor ✔; gen_alcubierre 2.2e39 → 32.2) Test 2's result is
foreseeable. The genuinely open question is the **positive-energy soliton
families** (Lentz 2021, Bobrick–Martire 2021) — and the honest prior is
Santiago–Schuster–Visser 2022 (generic warp drives violate the NEC) plus
topological censorship: if those families hold, they need *zero* negative
energy and T1 becomes irrelevant to the ship rather than closer to it.

**Recommended rewording for the VC one-pager.** "Only axis with orders-scale
room" → *"the only axis not yet computed; it decides whether T1's product is
the right quantity and whether any buildable T2 family needs it at all."*
It is a go/no-go gate on T1's mission relevance, not a lever. The roadmap's
§8(d) already says "0 orders of supply"; the §0 table line should match it.

**Verdict: P1 sound; P2 (reflection-plane metrology, ±0.4 orders) correctly
ranked below it; ranking of P4–P7 as CLOSE is audit-clean.**

---

## §9 Findings for the record (what to correct, what not to)

| # | item | type | action |
|---|---|---|---|
| F-A | "certified floor 12.64" | wording | N8's (c) is an upper bound on the film-ε axis with a −46 % one-sided image-force risk; relay as "central 12.64, band 12.15–13.00, realistic 12.9–13.0 once one-sided systematics are charged" |
| F-B | "nonlocality: the sign is against us" (roadmap §0, §5) | disputed sub-claim | N3 §6.1: HDM is one-sided; real-surface sign undetermined. Use the roadmap's own P2 language (+0.15/−0.34, EV 0) |
| F-C | "−34.7 orders penalty for going dynamic" | framing | dynamics adds ≤ ~1e-35 of the static supply at τ ≥ 1 ns; it is not worse than static. The ×1.44 is an exact identity (32π⁴/2160), not a coincidence |
| F-D | "600–2400× weaker than static" | incomplete range | 66× for N5's best driven configuration; ≥ 5 orders at realistic δ₀. Verdict unchanged |
| F-E | stacked layers "closed by T1-28 theorem" | attribution | the theorem is envelope corollary + N4 grouping; T1-28 is numerical; envelope cap at 0.7 nm not computed ([est]) |
| F-F | N5 T1 stated for nondegenerate spectra | strengthening | holds with degeneracy (Tr of PSD·PSD ≥ 0) → valid in 3-D / EM; supersede-don't-edit note for N5 |
| F-G | P1 "only axis with orders-scale room" | framing | "only axis not yet computed"; decision gate, not lever |
| — | all `[N#]` numbers, all `[calc]` numbers, §11 discrepancies 1–5 | verified | no action |

None of F-A…F-G changes a verdict. **Nothing reopens.**

---

## §10 Reproduce (CPU, < 1 min + 11 s)

```
python scripts/t1_floor_volumetric.py --check      # 11 pins, PASS (re-run 2026-08-20)
python - <<'EOF'
import math,sys; sys.path.insert(0,'scripts')
from lifshitz_ref import lifshitz_E_per_A, pec, EPS
hbar=1.054571817e-34; c=2.99792458e8; kB=1.380649e-23; eps0=8.8541878128e-12
me=9.1093837015e-31; e=1.602176634e-19; pi=math.pi
for u in (3.615e4,3.312e5,1.456e7,6.3e6,4.4e7): print(u, math.log10(700/(u/c**2)))   # 15.24 14.28 12.64 13.00 12.15
for s in (5e-9,1e-9,0.7e-9): print(s, abs(lifshitz_E_per_A(s,EPS["Ir"]))/abs(pec(s)))  # .1191 .0307 .0220
A=3*hbar/(32*pi**2*c**3); T=700*c**2
print((A/T)**.25, c*(A/T)**.25)                 # 4.93e-21 s, 1.48e-12 m
print(math.log10(T/(A*c**4)))                   # 47.32 at tau = 1 m/c
print(32*pi**4/2160)                            # 1.443 = PEC/QI identity, all s
print(eps0*me*(141*e/hbar)**2/e**2/6e29)        # 24.0
print(math.log10(2.2105e40/1.456e7))            # 33.18
print(19.7/(kB*300/e), kB*300/(10e-9)**3)       # 762, 4.1e3
print(math.log(1.0107)*10/(pi*c/10e-9))         # 1.13e-18 s
print(4.49e-2/7.4e-5, 4.49e-2/6.8e-4, 1.12e-2/4.6e-6)  # 607, 66, 2435
EOF
```

Sources: `data/artifacts/n8/t1_floor_volumetric.json` (record block);
N3 §0–6; N4 §2–3; N5 §0, §2, §4; N6 §0, §3, §7; 2026-08-05 new-physics §0,
N5–N8; 2026-08-03 μ≠1 §0–1; Ir audit §0–4; `docs/qi-analysis.md` §1–3;
STATE.md G-CA / envelope / T1-28 / lateral / μ≠1 entries.

**F1–F4.** No extraction, no thrust, no QI violation claimed or found (every
QI number here is used as a ceiling), no timeline. The audit's only
"favourable" remark (spill-out sign) is a statement that a systematic is
two-sided, inside an already-quoted ±0.1 nm band — not a lever.
