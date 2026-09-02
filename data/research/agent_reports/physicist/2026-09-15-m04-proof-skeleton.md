---
tags: [physicist, m04, proof-skeleton, t1, t2, q114]
type: agent-report
date: 2026-09-15
written: 2026-09-02 (Q-114, physicist Opus, CPU-only, no Docker, no solver, no new number)
task: Q-114 — logical backbone of the M-04 static-wall proof (target 2026-09-30, owner Filip)
status: BACKBONE ONLY — Filip writes the prose. Nothing here is a new result.
inputs:
  - data/research/agent_reports/theorist/2026-09-05-next-lever-roadmap.md   # P1–P8 §1–§8, headroom §9, bottom line §10
  - data/vc/deliverables/2026-09-06-t1-viability-window.md                  # Q-98 T1 closure
  - data/research/agent_reports/theorist/2026-09-10-q108-demand-ceiling-all.md   # Q-108, 12-row table §3, S1-B null §4
  - data/research/agent_reports/theorist/2026-09-10-p1-test2-demand-ceiling.md   # Q-77, six on-disk rows, robustness floor
  - data/research/agent_reports/theorist/2026-08-31-finite-t-floor.md       # Q-88 finite-T sensitivity
  - data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md        # Q-76, P1 Test 1
  - decisions/2026-08-31-q97-au-eps-model-ruling.md + diary/2026-08-31-q97-au-damping.md
  - decisions/2026-08-30-next-lever-plan.md                                 # M-04 branch-2 decision of record
  - data/research/agent_reports/coordinator/2026-09-12-s1d-crossing-chart.md    # Q-113
  - data/research/agent_reports/coordinator/2026-09-12-q112-s1b-status.md       # Q-112
  - STATE.md (Q-113, Q-111, Q-110, Q-107, Q-106, Q-105, Q-103, Q-102, Q-97, Q-96 headers)
compute: none. grep/cat only. Every figure below is quoted verbatim from a frozen file
         and carries its source; nothing was recomputed, rounded or interpolated.
---

# M-04 — proof skeleton for the static-wall bound

**What this file is.** The logical backbone only: a dependency tree of lemmas,
each with (i) its frozen source, (ii) its explicit assumptions, (iii) the
falsifier that would reopen it. No prose, no narrative, no new physics. Filip
writes the paper from this.

---

## §0 Verify-briefs — corrections carried into the M-04 draft

Checked against the frozen record before writing, per standing practice.

| # | brief said | frozen record says | consequence for M-04 |
|---|---|---|---|
| **0.1** | "`theorist/2026-09-10-p1-test2-demand-ceiling.md` = Q-108" | That path is the **Q-77 / P1 Test 2** six-family report (2026-08-29 work, filed under a 09-10 date stamp). **Q-108** is `theorist/2026-09-10-q108-demand-ceiling-all.md` (12 families + the null S1-B row). | Cite **Q-108** for the 12-row table and the widened band 28.7–36.3 / 70.4–77.1; cite **Q-77** for the six on-disk rows (32.00–34.32 / 70.4–75.8) and for the 3.6560e38 robustness floor. Two different row sets, never merged. |
| **0.2** | "Q-88 finite-T sensitivity" | The label **Q-88 does not appear in any STATE.md header**; it appears only in `.claude/TASK_QUEUE.md` line 708 (`Task Q-88 … [STATUS: DONE]`). The deliverable is `theorist/2026-08-31-finite-t-floor.md`. | Cite as "Q-88 (`2026-08-31-finite-t-floor.md`)" so the task ID and the file are both traceable. STATE carries the result under the "finite-T" digest, not under a Q-number. |
| **0.3** | "Q-97 … Au damping" | Q-97's floor Δ and band Δ are **exactly 0.0000, and STRUCTURALLY so**: the N8 record is an **Ir/vacuum** stack and the ±0.1411 band is driven by **Ir** d-parameters, so Au carries zero weight in both code paths (gate G7: perturb `eps_au` by ×1e3 → both Ir anchors bit-identical). | Q-97 is **not** a sensitivity number to quote as "small". It is a structural independence result and must be stated as such, or a referee will read 0.0000 as an unconverged calculation. |
| **0.4** | "alignment cos 0.90" (P1 Test 1 / Q-76) | 0.90 is the rounded **N8-cell vs *idealised thin wall*** overlap, cos = **0.8964** (26.3°). Against a **realistic** family (`gen_alcubierre best`, momentum included) the same table gives cos = **0.4157** (65.4°). Residuals: **44.3 %** (idealised) vs **90.9 %** (realistic). | M-04 must quote **both columns**. Quoting 0.90 alone overstates the match by a factor ~2 in residual. |
| **0.5** | (implicit) "±0.1411 could be tightened by Feibelman d-parameters for Ir" | **Refused twice** — Q-80 (2026-08-30) and Q-105 (2026-09-01, third dispatch, closed without execution). No Feibelman d-parameters exist for Ir or any 5d metal; the ±0.1411 band **already is** the post-Feibelman-formalism band; the Q-80 anchor citation "C.J. Feibelman, PRB 3, 220 (1971)" **is fabricated** (correct: P. J. Feibelman, *Prog. Surf. Sci.* **12**, 287 (1982)); "d_10 / d_12" is LEED interlayer notation, not d⊥/d∥. | M-04 states the band's provenance and the refusal history; the only open item is RIG-P2 (TD-DFT), an **error-bar** job, not a lever. |
| **0.6** | (implicit) "the ~70-order QI excess is a violation" | **Q-96 correction (STATE line 44, correction 4):** a literal reading of "any worldline-QI violation = stop" would make every S1-B run a bug. The ~70-order excess is the **EXPECTED, frozen** result (Q-18 → Q-77 → Q-104 → Q-108). | The F3 trip conditions are the **inverse** (§E). Must be written into M-04's methods section or the paper reads as an F3 self-report. |
| **0.7** | (recurring artefact, logged for the M-04 author) | **4.129250e-4 J/m² is the 5 nm per-area record**, not 0.7 nm; the 0.7 nm LOCAL per-area record is **2.7775018e-2 J/m²**; neither is u\*. "ξ_c = 141 eV" has recurred **seven** times (Q-80/81/82/90/100/103/111) — the frozen band median is **7.58 eV**, with 83.00 % of weight in 1–35 eV. | Any per-area number in M-04 must be labelled with its gap; u\* is the volumetric quantity (E/A ÷ period). |
| **0.8** | (implicit) "S1-B feeds M-04" | S1-B `vdb_pocket` **has never run** (Q-112 check 1, 2026-09-02: `data/t2_search/demand/` does not exist). Q-108 emits its row with nulls; Q-113 freezes S1-D with a hatched forecast band and **no number entered**. | M-04 carries S1-B as a **labelled null**, not as a missing input. Its own prereg rates prob(Γ_ρ < 12.6) ≈ 0. |

---

## §0.5 The claim being proved

**Claim (M-04, branch 2 of `decisions/2026-08-30-next-lever-plan.md` §1).**

> Under the stated assumptions (§D), the **static, passive, local, linear,
> μ = 1, T ≈ 0 Casimir supply** available at the smallest gap this project can
> defend (s = 0.7 nm, Ir/vacuum) is bounded above by
> **u\* = 1.4559003e7 J/m³**, which sits **12.6356 ± 0.1411 orders** below the
> 700 kg/m³ ship anchor (**15.24** orders below it for the *buildable* 5/5 nm
> stack), and the **entire remaining identified supply-side board is worth
> under 0.5 orders combined** (roadmap §9, "combined, honest"). Independently,
> **every T2 configuration on the frozen record** — 6 on-disk optima and 6
> published soliton families — **demands 28.67–36.30 orders more energy
> density than u\***, and every QI-bounded one sits **70.4–77.1 orders above
> its own Ford–Roman ceiling** at its own sampling time. Supply and demand are
> therefore bounded apart by a margin no identified mechanism closes.

**Units discipline (load-bearing, from Q-77 §0.1 / Q-108 §2).** Two distinct
quantities that must never be added:

* **12.6356 = log₁₀(700·c²/u\*)** — a *supply-vs-ship-target* distance. Contains
  no demand quantity.
* **Γ_ρ = log₁₀(ρ_req/u\*)** — a *demand/supply* ratio, 28.67–36.30 (Q-108).

**What the claim does NOT assert.**

1. **Not** "portals are impossible in principle." The proof is a bound on an
   enumerated, assumption-labelled supply class and on the *configurations on
   the frozen record*, not a theorem about nature.
2. **Not** a claim about topological censorship being evaded or upheld beyond
   the ground-truth statement already in CLAUDE.md.
3. **No date** attaches to any portal, ship or demonstrator (**F4**).
4. **No** "% of the way" statement anywhere (roadmap §10 discipline).
5. **Not** a claim that the dynamic/driven class is closed *as physics* — it is
   closed **on this evidence**, which is the static-supply ledger (Q-77 §5.3
   limit 2).
6. **Not** a claim about the zero-violation (ρ_req = 0) soliton branch, which is
   untouched by every ratio in Part B (Q-77 §5.3 limit 3, §0.4).

---

# Part A — T1 supply: the static wall

Dependency tree (arrows = "is a premise of"):

```
A1 (Lifshitz floor, N8, u*)
   ├─> A2 (systematic band ±0.1411)
   ├─> A3 (finite-T bracket)          }
   ├─> A4 (material-model independence)}  all three: "the floor number is stable"
   └─> A5 (lever axes P1–P8 all bounded or empty)
            └─> A6 (M-03 certifies numerics; S1-B cannot raise supply)
                     └─> Conclusion A
```

## A1 — The Lifshitz floor and the numbers of record

**Statement.** The certified static supply floor is
**u\* = 1.4559003e7 J/m³** at s = 0.7 nm on the N8 Ir/vacuum periodic stack
(t\* = 0.520 nm, period s + t\* = 1.22 nm; record path = SRM + worst-variant
tunneling). It sits **12.6356** orders below the 700 kg/m³ = 6.291e19 J/m³ ship
anchor. The **buildable** 5/5 nm point is **3.615e4 J/m³** (Q-77 §1.3 renders
it 3.6144e4), **15.24** orders below the anchor (15.2407 in Q-77 gate G3b).

Per-area anchors of record (NOT u\*, see §0.7):
**4.129250e-4 J/m² at 5 nm**, **2.7775018e-2 J/m² at 0.7 nm (LOCAL)**.

Three renderings of u\* exist on the record and must be reconciled in one
sentence in the paper, not silently: **1.4559003e7** (Q-108 §2 / Q-113 G1),
**1.456e7** (N8 headline), **1.455974e7** (roadmap §9, "300 K film").
Q-88 §7 shows the spread is the finite-T bracket itself (Δ ≤ 1.65e-3 orders).

**(i) Sources.** `theorist/2026-08-06-floor-volumetric.md` (N8);
`data/artifacts/n8/t1_floor_volumetric.json`; Q-77 §1.3; Q-108 §2 + gates
G2a–G2c; Q-113 §1 panel (1) + gates G1–G3.

**(ii) Assumptions.**
* A1.a Lifshitz/Matsubara formalism with local, isotropic, passive ε(iξ) is the
  correct description of the gap at 0.7 nm.
* A1.b The Ir ε(iξ) of record (4 interband oscillators, ε_b,static = 76,
  19/19 audit gates, 2026-08-06 promotion) is the material response. **Assumes
  no new Ir ε(ω) dataset above 25 eV appears** — the load-bearing band is
  1–35 eV (83.00 % of weight, median ξ = 7.58 eV; Q-103).
* A1.c s = 0.7 nm is **granularity-limited**, not adhesion-limited (P2 sub-nm
  report §0); every sub-0.7 nm row is a *conditional ceiling*.
* A1.d The volumetric convention is E/A ÷ period; per-area numbers are not u\*.
* A1.e The numerics are certified — deferred to **A6** (M-03).

**(iii) Falsifier.** A measured ε(iξ) of any material exceeding Ir's in the
load-bearing band (P3 area (a)); a **measured** sub-5-nm Casimir force at metal
surfaces, or a demonstration that Ir survives below two atomic diameters
without jump-to-contact (P2 remainder B falsifier). Threshold for (a):
a candidate that cannot clear ~**24× Ir electron density** is CLOSED on sight
(protocol §6.2).

## A2 — The systematic band is ±0.1411 orders, and it is one-signed against us

**Statement.** The material-blind ±0.1 nm/surface reflection-plane proxy is
retired in favour of per-ξ material-aware d-parameters. The systematic band
**narrows ×2.17** from ±0.3064 to **±0.1411** orders half-width (full width
0.2823; governing band **12.5038–12.7861**). The central value is unmoved in
the band convention and **+0.079 DEEPER** in the signed one; **all four
screened material-informed models put the floor 0.079–0.140 orders deeper**,
and the record's plane already sits on the *lower bound* of the d-parameter
family. `--rp-mode dparam` is the **default** in `t1_floor_volumetric.py`.

**(i) Sources.** `theorist/2026-08-29-p2-dparam-integrated.md` §0; roadmap §2;
STATE Q-105 header (band 12.5038–12.7861, ×2.17 / 54 % tighter); Q-95 pin P12
(δ_eq(M4) = +0.003385 nm, 9 s.f.).

**(ii) Assumptions.**
* A2.a The reflection plane is a **dynamical** (induced-charge centroid)
  quantity, not the geometric LEED plane (Q-105 correction 2).
* A2.b The d-parameter family screened is representative; the record sits on
  its lower bound (stated, not proved, in the source).
* A2.c **No Feibelman d-parameters exist for Ir or any 5d metal** — this is a
  *data absence*, re-confirmed by fresh literature search on 2026-08-30 (Q-80),
  2026-09-01 (Q-105) and 2026-09-02 (Q-109 scan 003, Q-111). The band is the
  post-Feibelman-formalism band computed without measured Ir d's.
* A2.d The structural (as opposed to parametric) side is bounded at
  **≤ 0.002 orders** (Q-95).

**(iii) Falsifier — pre-registered, RIG-P2.** A computed Ir **d⊥(iξ)** (TD-DFT
with explicit 5d electrons) putting the floor **outside ±0.1411**. Direction
note for the paper: every model so far moves the central value *deeper*, so the
realistic outcome is a tighter bar around a slightly worse number. Cost of
record: **[not on frozen record]** — STATE L136 carries no committed hour or
cash estimate; the cheap partial upgrade (Optica figshare numeric d-parameter
dataset) is **403 from this host**. Not a lever; do not fund it as one.

## A3 — Finite temperature is neither a lever nor a threat (Q-88)

**Statement, quoted from `2026-08-31-finite-t-floor.md` §0 and §7.**

* §7 verdict, verbatim: *"The N8 T = 0 number, u\* = 1.456e7 J/m³, is a
  realistic upper bound. Cryogenic operation cannot exceed it by more than
  **+1.65e-3 orders (+0.38 %)**, for any temperature and any achievable sample
  purity… For a physically realistic nm-scale Ir film the gain from 300 K → 4 K
  is **+4.13e-4 orders (+0.095 %)**. **Temperature is neither a lever nor a
  threat for T1.**"*
* §0.2 floor bracket at **0.7 nm** (|F|, J/m²): **2.777452e-2** (nm film,
  300 K) → **2.780095e-2** (nm film, 4 K) → **2.788080e-2** (RRR = 1000 bulk,
  4 K) → **2.788083e-2** (γ = 0, absolute ceiling). At **5 nm**:
  **4.129094e-4 → 4.134231e-4 → 4.150470e-4 → 4.150483e-4**.
* §0.3 orders of loss 4 K → 300 K: realistic **−4.131e-4** (0.7 nm),
  **−5.400e-4** (5 nm); worst case **−1.659e-3 / −2.243e-3**.
* §0.4 the Matsubara (thermal-photon) channel is **|Δ| ≤ 1.20e-6 orders at
  0.7 nm**, **≤ 1.76e-5 at 5 nm**; damping dominates it by **30–1400×**.
  λ_T/s = **1.1e4 (0.7 nm)** to **1.5e3 (5 nm)** at 300 K.
* §7 u\* bracket, orders below 700 kg/m³: nm film 300 K **12.63561**; nm film
  4 K **12.63519**; bulk RRR = 1000 at 4 K **12.63395**; **γ = 0 absolute
  ceiling 12.63395**; N8 record **12.63560**.
* §7 headline: the floor of record moves by **at most 0.0017 orders** across
  the entire 4–300 K × sample-quality space — **83× smaller** than the ±0.1411
  systematic already carried.

**(i) Sources.** `theorist/2026-08-31-finite-t-floor.md` §0 (six-line verdict),
§2 (transport data), §7 (verdict + bracket table), §8 (limitations);
`.claude/TASK_QUEUE.md` line 708 (task ID Q-88, STATUS DONE);
`data/artifacts/finite_t/finite_t_floor.json`.

**(ii) Assumptions.**
* A3.a γ(T) is derived from **Matthiessen** ρ(T) = ρ_res + ρ_ideal(T), with
  Wiedemann–Franz reported as the *output*, because **κ_Ir(4 K) and κ_Ir(77 K)
  could not be obtained** (§2.2: Ho–Powell–Liley, Touloukian TPRC and
  White–Woods all 403/paywalled). **[Primary κ(T) at 4 K / 77 K: not on frozen
  record.]**
* A3.b The u\* bracket is a **proportional scaling** of the N8 headline by the
  **flat half-space** |E_flat,Ir| ratio, *not* a re-run of the N8 periodic-stack
  calculation (§8 limitation 1). Defensible because γ enters every interface
  identically, but it is an assumption.
* A3.c The n = 0 Matsubara term uses the frozen **Drude prescription** (§4.3) —
  i.e. the paper takes a side in the Drude-vs-plasma controversy and must say so.
* A3.d The audit-grade γ corresponds to ρ = **20.67 μΩ·cm** = 3.97× bulk Ir,
  i.e. **film-like**, which is the right choice for a nm stack; the
  RRR 10–1000 bulk-crystal limb is a counterfactual for a 0.52 nm (2 atomic
  layer) plate.

**(iii) Falsifier (as pre-registered in TASK_QUEUE Q-88).** *"If the floor
**drops** below T = 0 when thermal damping is included, the zero-T number is
not buildable-relevant."* **Did not fire** — the bracket is one-signed and the
γ = 0 limit is a strict ceiling already reached by RRR ≈ 100. Reopening now
requires a temperature-dependent channel that is **not** a γ in a Drude
denominator (Q-97 Ruling 1).

## A4 — The floor is independent of the Au model; and there is no demand-side material argument

**A4a — Q-97, structural independence.** Floor Δ = **0.0000 orders**, band
Δ = **0.0000 orders** under **every** damped Au model tested — and both are
**STRUCTURAL, not numerical**: the N8 record is an **Ir/vacuum** stack
(`t1_floor_volumetric.record()`) and the ±0.1411 band is driven by **Ir**
d-parameters (`dperp_srm_ir(... eps_fn = eps_ir)`), so Au enters neither code
path with non-zero weight. Proved **behaviourally** by gate **G7**: perturb
`lifshitz_ref.eps_au` by ×1e3 → both Ir anchors return **bit-identical**.

Collateral (all neutral or **adverse** for T1, none is headroom):
Ir-over-Au margin @5 nm **0.29929 → 0.01904** orders; Au-built N8
counterfactual penalty @0.7 nm **0.38652 → 0.00157** (×246 collapse);
{Au,SiO₂} envelope corollary **tightens ×1.025 → ×1.000 exactly**;
Si lever **reverses ×1.141 → ×0.599** (−0.22291 orders); Q-95's ×16.7
free-surface delta_eff contrast collapses to **×2.3 / ×3.4** (91.6 % was the
missing ε_b). The damping axis itself is closed by measurement: γ = 0 buys
**+0.00176 (5 nm) / +0.00164 (0.7 nm)** orders; the whole γ = 0 → γ×10 span is
**0.0165 orders**, one-signed downwards.

**A4b — Q-107, the demand side has no ε(iξ) argument.** A material enters the
ledger **exactly once**, through the Lifshitz supply integral. Therefore
**∂(demand)/∂ε(iξ) ≡ 0** for every material — checked numerically: the
violation-ratio spread over **17** candidate ε(iξ) functions is **0.0** for both
T2 families. Asking a material to "improve demand matching" is a category
error. Supply priced anyway @0.7 nm vs Ir (orders): W **−0.0889**, Pt
**−0.0761**, Rh **−0.0623**, Au corrected **−0.0016**, Re/Os like-for-like
**−0.0849 / −0.0309**, Re/Os f-sum **ceilings** +0.0658 / +0.1044 (bounds that
overstate Ir itself by +0.1266), pointwise-max envelope of all screened spines
**+0.0216**, PEC **+1.6579** (×45.49). Fifth consecutive NEGATIVE on the Ir
supply axis (Q-2, Q-81, Q-99, Q-101, Q-107).

**(i) Sources.** `decisions/2026-08-31-q97-au-eps-model-ruling.md` Rulings 1–4;
`diary/2026-08-31-q97-au-damping.md`; STATE.md **line 42** (Q-97 header);
`data/artifacts/q97_damping_screen/report.md`; STATE.md line 22 (Q-107);
`theorist/2026-09-03-q107-demand-material-screen.md`.

**(ii) Assumptions.**
* A4.a Passivity ⇒ every ε(iξ) = 1 + (2/π)∫ ω ε₂(ω)/(ω²+ξ²) dω is a
  **positively weighted average of the whole absorption spectrum** (Herglotz:
  real, ≥ 1, monotone decreasing on the imaginary axis).
* A4.b The **f-sum** caps redistribution: a material cannot add electrons
  (Q-99 general result; Q-101 corollary for alloys).
* A4.c Rakić 1998 Table 1 (Au Lorentz–Drude, closed Herglotz continuation) is a
  **strict lower bracket** (5.85 of gold's 79 electrons) — every Q-97
  conclusion holds on it alone, which matters because
  `scripts/t1_au_eps_ixi.py --validate` **exits 1** today (Hamaker anchor
  regression, Ruling 3, promotion BLOCKED pending re-audit).
* A4.d The Ir model is audit-grade and already carries four interband
  oscillators — "the physics missing from Au was never missing from Ir".

**(iii) Falsifier.** A supply mechanism that is **not** a γ in a Drude
denominator and **not** a redistribution of an existing f-sum (Q-97 Ruling 1 +
Q-99). Operationally: P3 area (a). Standing rule for the queue: do not dispatch
further tasks against material damping, or against "a material that improves
demand matching".

## A5 — Every identified lever axis P1–P8, with its ceiling

Quoted from roadmap §9 ("honest headroom"), orders relative to the certified
floor; **positive = would close part of the gap**.

| axis | verdict | headroom (orders) | sign | closing bound / source |
|---|---|---|---|---|
| **P1** demand-side alignment | BOUNDED (sliver closed 09-12) | **0** on supply | none | Q-76 §verdict (shape); Q-77 §verdict (32.0–34.3 above floor) |
| **P2** reflection plane | BOUNDED, **adverse** | **−0.079…−0.140** (band ±0.1411) | **negative** | p2-dparam-integrated §0 (A2) |
| **P2b** sub-0.7 nm | OPEN, **uncertified** | **+0.4 [calc]** at **−46 %** image-force risk | + at risk | roadmap §11.2; p2-subnm-floor §0; p_u,min = **1.504 at s = 0.469 nm**, 100 % tunneling drag |
| **P2c** RIG-P2 TD-DFT | OPEN, not a lever | **0** (error bar only) | none | Q-80 / Q-105 rulings; STATE L136 |
| **P3** literature watch | OPEN, standing | **0 to date** | none | Q-87, Q-89, Q-109 (3 scans, 0 reopens); Q-81 best **0.583×** Ir, kill-bound **0.970×** |
| **P4** driven / dynamic | BOUNDED | **−34.7** at transport τ | **negative** | roadmap §2: ρ ≥ −A/τ⁴, A = **3.718e-62**; ρ = −700 kg/m³ legal only for τ ≤ **4.93e-21 s** (cτ = 1.48 pm); at τ = 1 m/c the legal density is **3.00e-28 J/m³ = 47.3 orders** below target; the **static** PEC slab at 0.7 nm is **1.80e9** vs a QI ceiling of **1.25e9 J/m³ = ×1.44** |
| **P5** structured stacks | BOUNDED ×2 | **≤ +0.00014** (flat, 5 nm; +0.00004 @0.7 nm); **−0.146** (lateral, Q-66); **≤ +0.1** (3-D, Q-78) | ~0 / negative | **Q-82 §4 admittance/Riccati lemma** + `decisions/2026-08-30-q82-hyperbolic-axis-closed.md`; **Q-90** 1440 stacks × 2 gaps = **2880 evaluations, zero positive rows**, best anywhere −6.6e-6 |
| **P6** nonlocal / many-body | BOUNDED | **−0.4…−2.6 %** | **negative** | roadmap §9 P6 (N3 recession; Kenneth–Klich Lemma B.1 + Weyl monotonicity; N4 §3 helpful term **≤ 0.11 %**) |
| **P7** vacuum-engineered states | BOUNDED | **0**; finite-T ≤ **0.0017** | none | N5 Theorems T1/T2 + covariance corollary §6.1 (global state optimality); thermal population suppressed by **e^(−760)**; gain media hit **F1**; Q-88 (A3); Q-68 best arm **+0.0037** |
| **P8** exotic / unknown | **OPEN, UNFINANCED** | **≤ +1.85** theorem cap, mechanism **unidentified** | unknown | roadmap §7.1/§7.4/§10: PEC limit **×45.5 per area / ×71 volumetrically ≈ 1.85 orders**, requiring **n_e ≳ 1.44e31 m⁻³ = 24× solid-state electron density**; no such material known or proposed. Even taken in full it leaves **~10.7–12.2 orders with no identified mechanism** |
| | **combined, honest** | **< 0.5 orders** | most likely ~0, small negative sign risk | next-lever-plan §2; roadmap §9 last row |

Adjacent screens against a pre-registered **+0.05-order** gate: Q-62 **−0.131**,
Q-64 null, Q-68 **+0.0037**, Q-69 **+0.0002…+0.0063**, Q-70 **−0.49…−1.19**
(model-free ceiling −0.28 even for a coat of iridium itself), Q-75 supremum
**+0.0362**, Q-99 model-free supremum **−0.0106 (0.7 nm) / −0.0211 (5 nm)**,
Q-101 hybrid bound **≤ +0.0097**. **Largest positive number in the whole
post-roadmap set: +0.0063 orders.**

**P8's four doors and their walls** (roadmap §7.4) — anything closing ~12
orders must break exactly one:
1. **Passivity** → gain media → not a ground state → **F1 wall**.
2. **Staticity** → dynamics → **QI wall, −34.7 orders** (P4).
3. **Linearity / locality** → no known material; the nonlocal channel we can
   compute has the **wrong sign** and is shrinking (P6).
4. **The demand side** → the only door with orders-scale room → **audited**,
   returned 32.0–34.3 (Q-77) / 28.7–36.3 (Q-108) — see Part B.

**(i) Sources.** `theorist/2026-09-05-next-lever-roadmap.md` §1–§8 (per-axis),
§9 (headroom table), §10 (bottom line); `2026-08-26-lever-roadmap.md`
§0/§1-2/§2/§7.1/§7.4/§9/§10/§11.2; the per-axis reports named in its `inputs`.

**(ii) Assumptions.**
* A5.a **The enumeration is complete over identified mechanisms.** This is the
  weakest link in Part A and must be stated as such: P8 is open precisely
  because no theorem closes "unknown physics".
* A5.b Passivity, staticity, locality, linearity, μ = 1, T ≈ 0 hold for the
  boundary (the six assumptions the wall is a supremum over).
* A5.c The Q-82 Riccati/admittance lemma applies to **all flat 1-D structuring**
  of the gap-facing surface (Q-51/Q-52/Q-70 are special cases).
* A5.d Fabrication floor: min feature ≥ 5 nm for buildable claims; the 0.7 nm
  floor is explicitly **not buildable** (roadmap §1.2 caveat 2).
* A5.e The same stack's **iridium rest-mass exceeds the negative Casimir
  density by 13.8 orders** (roadmap §1.2 caveat 1) — the floor is a *component*
  number, not a net. M-04 must carry this rider or the bound is over-sold.
* A5.f One un-priced sliver is **explicitly not claimed closed**: the
  gyrotropic/θ-term channel is structurally outside scalar reciprocal Lifshitz
  (`docs/t1-weyl-casimir-literature.md`), bounded to **O(α) per Chern layer**,
  and its sign is **REPULSIVE** (wrong direction). Closing it needs a 2×2
  reflection-matrix Lifshitz kernel and a real θ(iξ) for an Ir-compatible Chern
  layer; **neither exists**.

**(iii) Falsifiers.** The four P3 REOPENS-LEVER triggers (protocol §6.2), plus
the P8 fifth-door test:

| id | area | pre-registered trigger |
|---|---|---|
| FA-1 | P3 (a) Ir optical data | measured ε(iξ) of any material exceeding Ir's above 100 eV → re-price the floor; candidate must clear **~24× Ir electron density** or it is CLOSED on sight |
| FA-2 | P3 (b) thin film / small gap | measured ε(ω) or ε(iξ) of a metal film **≤ 2.5 nm**, especially above 6.6 eV; escalate if it moves the film systematic **> 0.3 orders**; also **any sub-5-nm Casimir measurement** |
| FA-3 | RIG-P2 | computed Ir **d⊥(iξ)** putting the floor **outside ±0.1411** |
| FA-4 | M-03 | the 3-D BEM certification **FAILs** (see A6) |
| FA-5 | P8 fifth door | a **named** mechanism closing **≥ 1 order** without breaking passivity, staticity, locality, or the audited demand ledger. **Nobody has named one.** |
| FA-6 | P2b sub-nm | a sub-5-nm **measurement** (not calculation), or a demonstration Ir survives below two atomic diameters without jump-to-contact |

## A6 — M-03 certifies the numerics; it cannot raise the floor. S1-B cannot raise supply.

**Statement.** The corrected 3-D SCUFF-EM certification runs **2026-09-06 →
2026-09-15** (backstop 09-16). It **certifies** the floor geometry in 3-D BEM;
by construction it **cannot raise it**. Dispatch of record (unchanged since the
Q-86 packet, re-gated by Q-102 at **7/7 PASS**, 3.1 s):

```
setsid python scripts/t1_m03_scuff.py --go --set v4 \
  > data/artifacts/m03_scuff_v4/t1_m03_scuff_v4.log 2>&1 &
```

on/after **2026-09-06 UTC**, no live pidfile, `docker ps` empty; `V3_NOT_BEFORE`
refuses `--go` before then. **Only `--go --set v4` on/after 2026-09-06 is
valid** — v1 RAN 2026-08-25 and graded **FAIL with cause** (R3 0.6185,
R4 3.9971, φ 4.384); v2 was **REFUSED** (Q-106) as superseded, pre-flight-barred
(19.3/20.2/20.2 % ξ-weight below the lowest node) and destructive to the v1
artifact of record.

S1-B: its own pre-registration caps the paired lever at **L ≤ 0.25** — a
**ratio** of pocket to baseline |E⁻| (×4 = **0.60 orders**), not "0.25 orders"
(Q-113 §3 correction 4) — and rates prob(demand-to-supply < 12.6) ≈ **0**.
S1-B is a **demand-side measurement**; it cannot move u\*.

**(i) Sources.** `physicist/2026-08-30-q86-m03-gate-check.md`;
`physicist/2026-09-01-q106-m03-v2-refused.md`; STATE.md Q-102/Q-106 headers;
`data/artifacts/m03_scuff_v4/q102-preflight-gate.txt` ("7/7 PASS");
`coordinator/2026-08-29-s1b-success-thresholds.md`; Q-113 §0 + §3.4.

**(ii) Assumptions.**
* A6.a The Q-67 ξ-quadrature ruling is correct — the earlier M-03 miss was a
  **bug in our runner**, not evidence against the floor.
* A6.b `--set v4` reproduces the Lifshitz floor within the pre-registered CI
  when it lands. **Until 09-15 this is an assumption, not a result.**
* A6.c 3-D BEM and the layered-TMM Lifshitz path are the same physics on the
  same geometry.

**(iii) Falsifier — FA-4, hard.** **M-03 FAIL** on 09-15 (backstop 09-16):
the floor is not "certified in 3-D BEM" and Lemma A1's assumption A1.e is
withdrawn. M-04 must then either (a) publish with the certification pending and
say so, or (b) slip past the 09-30 gate — Filip's call, hard stop **10-07**.

## Conclusion A

* Identified supply-side headroom, summed generously across **all eight axes**:
  **< 0.5 orders** (roadmap §9 final row; next-lever-plan §2), most likely ~0
  with a small negative sign risk.
* Against a gap of **12.6356 ± 0.1411** orders.
* The theorem-permitted ceiling above the floor is **~1.85 orders** (perfect
  mirror at the same gap), and it requires a solid at **24× solid-state
  electron density** that **nobody has proposed**; even granted in full it
  leaves **~10.7–12.2 orders with no identified mechanism**.
* Therefore: **the static wall holds on the supply side**, under assumptions
  A1.a–A6.c, subject to falsifiers FA-1…FA-6.

---

# Part B — T2 demand: the ceiling

Dependency tree:

```
B1 (Ford–Roman QI machinery, taken)
   └─> B2 (demand triple + τ convention)
          └─> B3 (Q-108 12-row table)
                 ├─> B4 (robustness floor, independent of row choice)
                 ├─> B5 (S1-B null row + prereg cap)
                 └─> B6 (P1 Test 1 — shape, not just magnitude)
                        └─> Conclusion B
```

## B1 — The QI machinery, taken not re-derived

**Statement.** Ford–Roman (1995) Lorentzian-sampled quantum inequality for a
massless minimally-coupled scalar in 4-D Minkowski:

  |ρ_QI(τ)| = A/τ⁴,  A ≡ 3ħ/(32π²c³) = **3.717796e-62 J·s⁴·m⁻³**.

**(i) Sources — path resolution corrected by Q-108 §1.2.** The heading
*"§2 The Ford–Roman wall, quantified — the load-bearing new arithmetic"* exists
in exactly one file: **`theorist/2026-08-26-lever-roadmap.md`, line 112**. It is
**not** in `2026-09-05-next-lever-roadmap.md` and **not** under `docs/`. The
constant A is taken from **`docs/qi-analysis.md` §1.2**; the τ-span protocol
{τ₀/3, τ₀, 3τ₀} from **§2.2**; the compliance-wall inversion
Δ_c = (A(vc)⁴/|T₀₀|)^(1/4) from **§4.1**; the self-consistent bound from **§4.2**.
Gates: Q-77 G1/G1b (A to 1e-6 from CODATA-2018 ħ; coefficient 3/(32π²) =
9.4988609665e-3 to 1e-12); Q-108 G1a–G1d.

**(ii) Assumptions.**
* B1.a **Ford–Roman QIs hold for the sampled worldlines** in the configurations
  considered (4-D, massless minimally-coupled scalar; the O(1) prefactor for
  general smooth sampling — Fewster & Eveson 1998 — is not load-bearing).
* B1.b **The τ⁻⁴ scaling is correct.** Watched continuously as P3 area (c);
  three scans, zero reopens. The one genuine near-miss is **Fewster & Thompson,
  CQG 40, 175008 (2023)**: on *stationary non-inertial* worldlines the bound
  gains λ⁻² and λ⁰ terms and plateaus at **11ħa⁴/(480π²c⁷)** — sustaining u\*
  that way needs **a = 6.0e25 m/s²** (c²/a = **1.50 nm**, the same nanometre as
  the static floor); at 1 g it buys **1.0e-92 J/m³**. Ruled CLOSED-with-a-note.
  **Fewster & Roman PRD 67, 044003 (2003):** no QI on null geodesics in 4-D;
  timelike smearing does satisfy one.
* B1.c **The Pfenning–Ford identification is load-bearing and heuristic**
  (Q-77 L1): T₀₀ here is a *classical Einstein-tensor source on a grid*, not
  ⟨T̂₀₀⟩, which is what the QI actually bounds. Flagged, not hidden.
* B1.d **The static Casimir floor does not "saturate" a Ford–Roman bound.**
  τ_eq = (A/u\*)^(1/4) = **7.1087e-18 s**, cτ_eq = **2.131 nm = 3.04×** the
  0.7 nm gap (Q-77 L4). FR constrains worldline-sampled densities in the
  *Minkowski* vacuum; a static Casimir configuration has a different ground
  state and is governed by *difference* inequalities. **Quoting this coincidence
  as a near-violation would be exactly the F3 error the project guards
  against.** Companion figure: the static PEC slab sits at **×1.44** of the
  Ford–Roman ceiling at τ = s/c (Q-113 panel 1, gate G6).
* B1.e **Quantum interest** (Ford & Roman, PRD 60, 104018 (1999)) forbids
  netting a pulsed scheme out over a cycle.

**(iii) Falsifier — FB-1, same-day escalation.** A QEI bound on T₀₀ smeared on a
**timelike worldline in 4-D** with **τ-power < 4** — or a proof that none
exists. P3 area (c); protocol §6.2; **escalate to Filip same day**. Searches
`"quantum energy inequality" AND "time-dependent"` = **0 all-time on arXiv**;
`"stationary worldline"` = 0 in the 08-15 → 09-02 window (Q-109 scan 003).

## B2 — The demand triple and the τ convention

**Statement.** For every family with a published or measured wall thickness Δ
and peak required density ρ_req:

| quantity | definition | source |
|---|---|---|
| **primary τ** | τ_v = Δ/(0.1 c) | Q-77 convention (wall transit at the repo's uniform search speed v = 0.1 c; Pfenning–Ford choice, qi-analysis §2.1) |
| secondary τ | τ_c = Δ/c | Q-104 convention (light-crossing of the wall) |
| ceiling | \|ρ_QI(τ)\| = A/τ⁴ | qi-analysis §1.2, FROZEN |
| margin_ceiling | log₁₀( ρ_req / (A/τ⁴) ) | "orders above ceiling" |
| **Γ_ρ** | log₁₀( ρ_req / u\* ), u\* = 1.4559003e7 J/m³ | demand/supply ratio (S1-B ledger convention) |

**The convention shift is exactly 4.00 orders.** Because the ceiling goes as
τ⁻⁴, moving from τ = Δ/(0.1c) to τ = Δ/c drops **every** margin_ceiling by
exactly **4·log₁₀(10) = 4.00** orders (Q-108 §3; gate G8c: ratio
**81.000000000** for the ×3 bracket). **Γ_ρ is τ-independent and unchanged.**
Q-77's quoted "±1.9 orders" is the narrower **τ₀/3 … 3τ₀** bracket,
±log₁₀(3⁴) = **±1.908** — same law, different bracket (Q-108 §1.6).

**(i) Sources.** Q-77 §1.1–§1.3; Q-108 §2, §1.6, §3; `docs/qi-analysis.md`
§1.2/§2.1/§2.2/§3/§4.1/§4.2.

**(ii) Assumptions.**
* B2.a **τ = Δ/(v c) is the right sampling time** — the Pfenning–Ford choice.
* B2.b **Δ is a gradient scale good to a factor ~2**, and it enters as Δ⁴
  (Q-77 L2). The {τ₀/3, τ₀, 3τ₀} span already absorbs a factor-3 ambiguity.
* B2.c Using the **peak** rather than the Lorentzian-sampled density is
  conservative in the correct direction by **< 0.3 orders** (qi-analysis §3
  preamble) — immaterial against 70.
* B2.d **Grid resolution:** absolute magnitudes drift **upward** with Ns
  (+11–18 % typical; ×3.4 for the poly row between Ns = 21 and 33), i.e.
  systematically in the **demand-increasing** direction, so the tabulated
  numbers are if anything optimistic (Q-77 L3).
* B2.e **Transfer-constant rule** (Q-77 §3.2, earned the hard way): *a quantity
  used as a transfer constant must be shown constant on the axis it is
  transferred along.* |T₀₀|/|NEC_min| is **not** a family constant — it tracks
  compactness, spanning **0.0135 → 6.01** across on-disk configurations
  (factor **444**). Two Q-18 `[est]` rows were corrected **upward in demand** by
  **+2.706** (poly) and **+2.184** (const-D3) orders.

**(iii) Falsifier.** A defensible τ convention differing from Δ/(0.1c) by more
than **~17 decades** — i.e. the amount needed to erase a 70-order margin at
4.00 orders/decade. Not a live risk; recorded so the arithmetic is explicit.

## B3 — The Q-108 table, all twelve families, verbatim

Primary convention **τ = Δ/(0.1 c)**, sorted by Γ_ρ descending. Reproduced
verbatim from `theorist/2026-09-10-q108-demand-ceiling-all.md` §3.

| family | group | ρ_req (J/m³) | Δ (m) | τ (s) | \|ρ_QI(τ)\| (J/m³) | orders above ceiling | Γ_ρ | QI-bounded |
|---|---|---|---|---|---|---|---|---|
| Fell–Heisenberg 2021 | **[lit]** | 2.8760e43 | 0.916 | 3.054e-08 | 4.271e-32 | 74.83 | **36.30** | **no [+E]** |
| Lentz 2021 @ v=c | **[lit]** | 4.2675e41 | 1.000 | 3.336e-08 | 3.003e-32 | 73.15 | **34.47** | **no [+E]** |
| warp_shell_poly eos-floor | repo | 3.0619e41 | 5.000 | 1.668e-07 | 4.805e-35 | 75.80 | **34.32** | yes |
| warp_shell const-density D3 | repo | 1.5580e41 | 5.000 | 1.668e-07 | 4.805e-35 | 75.51 | **34.03** | yes |
| lentz_smoothed champion | repo | 2.2105e40 | 0.424 | 1.414e-08 | 9.292e-31 | **70.38** | **33.18** | yes |
| Fuchs 2024 warp shell | **[lit]** | 1.3763e40 | 10.000 | 3.336e-07 | 3.003e-36 | 75.66 | **32.98** | **no [+E]** |
| Lentz 2021 @ v=0.1c | **[lit]** | 4.2675e39 | 1.000 | 3.336e-08 | 3.003e-32 | 71.15 | **32.47** | **no [+E]** |
| gen_alcubierre util-opt | repo | 2.4451e39 | 4.197 | 1.400e-07 | 9.679e-35 | 73.40 | **32.23** | yes |
| gen_alcubierre best | repo | 2.2010e39 | 4.197 | 1.400e-07 | 9.679e-35 | 73.36 | **32.18** | yes |
| warp_shell_tov best | repo | 1.4628e39 | 5.386 | 1.797e-07 | 3.569e-35 | 73.61 | **32.00** | yes |
| Helmerich 2024 Lentz-inspired | **[lit]** | 1.2039e38 | 10.000 | 3.336e-07 | 3.003e-36 | 73.60 | **30.92** | yes |
| Helmerich 2024 Alcubierre control | **[lit]** | 6.7751e35 | 266.667 | 8.895e-06 | 5.939e-42 | **77.06** | **28.67** | yes |
| **S1-B `vdb_pocket`** | repo | **NOT AVAILABLE** | — | — | — | — | — | — |

* `[lit]` = published-literature row (Q-104 provenance); unmarked = on-disk repo
  optimum (Q-77 provenance).
* `[+E]` = **`qi_bounded: false`** — the paper claims a purely positive
  stress-energy (Lentz 2021 ×2, Fuchs 2024, Fell–Heisenberg 2021). For these
  **the A/τ⁴ column is a reference scale, not a violation ratio** (gate G7a).
  Testing a positive peak against a negative-energy bound would itself be
  F3-adjacent.
* **Ranges (Q-108):** margin_ceiling(τ_v) **70.38 – 77.06**; Γ_ρ
  **28.67 – 36.30**.
* **Secondary convention τ = Δ/c:** every margin drops by exactly 4.00 →
  **66.38 – 73.06**; Γ_ρ unchanged.
* **Q-77 subset (six on-disk rows only), for the narrower claim:**
  **70.4 – 75.8** above ceiling, **32.00 – 34.32** above u\*, **34.61 – 36.93**
  above the buildable point. Nearest miss: **40.4** orders of ceiling margin,
  **17.0** orders of supply margin against the pre-registered bars (≥30 / ≥15).

**Compliance-wall inversion (Q-77 §4.2).** Holding each family's density fixed,
the wall thickness at which the QI would permit it is Δ_c = **5.596e-19 …
2.129e-18 m** — every family's wall is **17–19 orders too thick**
(actual Δ/Δ_c = 3.93e17 … 8.93e18). The self-consistent, family-independent
bound is harsher: **Δ_max(v = 0.1) = 1.579e-36 m ≈ 0.098 ℓ_P** (gate G8).

**(i) Sources.** Q-108 §3 (table), §1.3 (Alcubierre-control band nuance:
τ_R = 73.2618, τ_Δ = 73.0572, τ_v = 77.06 — all three printed so the convention
cannot be silently swapped), §6 (25/25 gates); Q-77 §4.1, §4.2, §5.2;
`data/artifacts/p1/demand_ceiling_all_families.{json,png}`;
`data/artifacts/p1/demand_ceiling_test2.json`.

**(ii) Assumptions.**
* B3.a All of B1 and B2.
* B3.b **Positive-energy solitons cannot be sourced by Casimir stress.** Two
  independent legs: (1) the repo's R3 result reproduces **Helmerich et al. 2024
  contra Lentz's positive-energy claim** — every T2 configuration logged in
  `data/t2_search/` has ρ_min < 0 and violates NEC/WEC; (2) **S1-C3
  Fell–Heisenberg 2021 FALSIFIED on CPU** (2026-08-25): for any smooth
  irrotational flat-slice shift the total Eulerian energy is **exactly zero by
  an integration-by-parts identity**, so a positive-semi-definite ρ_E is
  impossible; the m = n = 1 transcription has sign-changing ρ_E. **No container
  artifact exists on disk** for S1-C3 — the CPU verdict is all there is.
* B3.c **One row is not file-backed:** `gen_alcubierre best` ρ_req = 2.2010e39
  exists only as a number in `docs/qi-analysis.md` §1.4 (one authorized
  container eval). Flagged, not dropped; dropping it changes no verdict — the
  file-backed `util-opt` row is the same class and lands **0.05 orders** away.
* B3.d **Two families are excluded** for lack of a logged T₀₀:
  `family-natario-util-seed1` and `family-modified_time-util-seed1` log
  `nec_min` only. In NEC currency they sit at **33.79** and **33.62** orders —
  inside the tabulated band — but **no T₀₀ was manufactured for them**.
* B3.e **A ρ_req = 0 family is not representable in this table at all** — the
  ratio is undefined, not large (Q-77 §0.4). That is the zero-violation branch
  and it is untouched here.

**(iii) Falsifier — FB-2 / FB-6.** A T2 family whose demand lands **within
~12 orders** of the supply floor at its own sampling time (P3 area (d)); the
armed gate is **Γ_ρ < 15.00** ⇒ **FREEZE** (Q-108 gate G8b, min 28.67 — armed,
never fired). Crossing-zone definition used by S1-D: **Γ_ρ ≤ 12.6356**.

## B4 — Robustness floor: the verdict does not depend on which optimum represents a family

**Statement.** Scanning **all 119** logged `t00_min` entries under
`data/t2_search/`, the single least-demanding negative energy density anywhere
on disk is **3.6560e38 J/m³**
(`data/t2_search/boundary/poly_mshell_ext/nec_boundary_vs_bulk.json`,
`/tests/A_direct_positional/rows[2]`; mirrored in `qi_winners_eval.json` →
`gen_alcubierre/25`), **Γ_ρ = 31.40** — **16.40 orders above** the
pre-registered 15-order bar. Q-108 reproduces Q-77's frozen floor exactly
(gates G9a/G9b).

Minimum values across the full Q-108 12-row set:
**min ceiling margin = 70.38** (lentz_smoothed champion),
**min Γ_ρ = 28.67** (Helmerich 2024 Alcubierre exotic control).

**(i) Sources.** Q-77 §4.3 (five smallest, ranks 1–5: 3.6560e38 / 4.1108e38 /
1.3687e39 / 1.4628e39 / 2.1993e39; Γ_ρ 31.40 / 31.45 / 31.97 / 32.00 / 32.18);
Q-108 §3 "Robustness floor" + gates G9a/G9b; Q-113 §2.

**(ii) Assumptions.**
* B4.a `data/t2_search/` is the complete on-disk search record.
* B4.b Ranks 1–2 come from the **D2 qi-objective** run whose *conclusions* were
  withdrawn on 2026-07-11 (the "~4 orders" gain was a Δ-proxy grid artifact at
  sub-dx walls). The logged T₀₀ values are used **only as a lower bound on
  demand** — the conservative direction — and **no ceiling ratio is quoted for
  them** because their Δ is not trustworthy.
* B4.c **Assumes no family with Γ_ρ < 15 exists in the literature.** Monitored
  by P3 area (d): three scans (Q-87, Q-89, Q-109), **zero new positive-energy
  soliton families**, and **zero "warp drive" arXiv submissions** in the
  2026-08-15 → 09-02 window.

**(iii) Falsifier.** Any single configuration — on disk or published — with
**Γ_ρ < 15.00**. Fires the F3 freeze, not a discovery (§E).

## B5 — S1-B: a labelled null, with a pre-registered cap

**Statement.** S1-B `vdb_pocket` **has never run**. `data/t2_search/demand/`
does not exist; no `family-*vdb*` directory exists under `data/t2_search/`; the
only on-disk `vdb_pocket` code is the unexecuted driver
(`scripts/s1b_debug_dump.py`, `ignition/tests/test_s1_vdb.py`).
`data/t2_search/qi_winners_eval.json` holds **Q-77-era** t00_min, **not** S1-B
output. Row emitted with `rho_req: null` and `status: "NOT AVAILABLE --
campaign not run as of 2026-09-02"`; the script exits 0.

Status chain: **Q-112 check 1** (2026-09-02 09:46Z) — absent; final re-check due
**2026-09-11 23:59Z**. **Q-113** froze S1-D on 2026-09-12 with the placeholder
carrying only the **pre-registered forecast** Γ_ρ = **31.3–31.7** (baseline
branch, V_min ∈ {30, 100, 300, 1000} m³, v = 0.1) plus a pocket-branch penalty
of **+2.3–2.6 orders**, hatched and labelled as forecast, **with no number
entered**.

Pre-registered cap (`coordinator/2026-08-29-s1b-success-thresholds.md`):
paired lever **L = |E⁻|_pocket / |E⁻|_baseline ≤ 0.25** at ≥ 1 V_min — a
**ratio** (×4 = **0.60 orders**), not "0.25 orders"; **UNTESTED**.
Mission-relevant threshold **Γ_ρ < 15.00 at probability ≈ 0**; the
single-grid mechanism is ~**1 order**; split-shell lever cap **0.5 orders at
amp ≤ 9** / 1.15 at amp ≤ 200 (Q-96 §3).

**Structural law behind the penalty (the family's own exact λ-scaling): one
order of total-energy reduction costs TWO orders of demand density**, and
density is the binding currency against a fixed bulk supply u\*. The lever moves
the binding number the wrong way at **2:1**.

**S1-A, for completeness (BOUNDED, 42 container points, 40/42 ok):** global
floor **1.36e40 J/m³ = 33.0 orders** above u\*; campaign-1 lever responses
**0.28 / 0.32 orders**; the mass axis **RISES** (1.14 orders) and terminates at
a **compactness wall**, not the search box. Existence-proof branch **NOT
triggered**. Data live in **`data/t2_search/boundary/`**, not
`data/t1_surrogate/` (Q-113 §3 correction 1).

**Crossing detection (Q-113 §2), 15 rows scanned:** any row in zone **NO**;
nearest **Helmerich 2024 Alcubierre exotic control, Γ_ρ = 28.67**; **orders
short of the zone: 16.03**; nearest S1-A row Γ_ρ = 32.97 (20.3 short).

**(i) Sources.** Q-108 §4; Q-112 (both paragraphs); Q-113 §0 verdict box, §1
panel (3), §2, §3, §4 gates G13/G14/G15;
`coordinator/2026-08-29-s1b-success-thresholds.md`;
`simulationist/2026-08-25-s1c3-fell-heisenberg-scrutiny.md`.

**(ii) Assumptions.**
* B5.a The forecast band is a **forecast**, not a datum, and is labelled as
  such on every artefact.
* B5.b The pre-registered **N-1c confound** holds: the Ns = 33 reference grid
  has a minimum resolvable radius of **10.31 m** against a family radius of
  ≤ 10.0 m, so an amplitude collapse at Ns = 33 **does not count as a null**;
  the campaign must run at **Ns ≥ 51**.
* B5.c "Not run" is a **labelled result**, not a slip; the 09-12 date did not
  move (next-lever-plan §3).

**(iii) Falsifier — FB-3.** S1-B lands with a **grid-demonstrable** paired lever
**L ≤ 0.25** at ≥ 1 V_min, graded only on F2 (1.5×L box, ≤ 10 %) / F3
(Ns → Ns+16, ≤ 10 % separately on neck and wall) / F6 (payload-collapse,
measured-not-analytic) passing points. Even at the cap the row moves
**≤ 0.60 orders** against a 28.67-order nearest approach, so **FB-3 firing does
not by itself reopen the demand ceiling** — it reopens only the S1-B success
criterion. The demand-side falsifier that matters is **FB-2** (Γ_ρ < 15).

## B6 — P1 Test 1: the shape obstruction, independent of magnitude

**Statement (Q-76).** The Casimir and Alcubierre-wall stress tensors are **not
orthogonal** — best-case overlap **cos = 0.8964 (26.3°)** for the N8 cell
against an **idealised thin wall** ("0.90" in the roadmap) — but the match is
capped by **three independent structural obstructions no Casimir engineering
removes**:

1. the vacuum-gap stress is **exactly traceless**, while the wall needs
   **T^μ_μ = 2ρ_wall ≠ 0**;
2. the wall needs **tension tangentially and compression normally** — the
   **opposite sign pattern** to a plate gap, so at best two of three stress
   components can be sign-matched;
3. static Casimir has **T^{0i} ≡ 0**, while the wall's momentum density peaks
   at **34× its peak energy density** (independently reproduced as **33.95** by
   P1 Test 1's own Einstein-tensor code).

Overlap table (Q-76 §4.3), **both columns**:

| Casimir supply | vs thin wall | vs `gen_alcubierre best` (realistic, with momentum) |
|---|---|---|
| flat Ir pair (gap) | cos **0.8599** (30.7°) | cos **0.3873** (67.2°) |
| **N8 cell (record path)** | cos **0.8964** (26.3°) | cos **0.4157** (65.4°) |
| ideal PEC gap | cos 0.8326 (33.6°) | cos 0.3656 (68.6°) |

Least-squares residual after the best possible Casimir subtraction:
**51.0 % / 44.3 % / 55.4 %** (thin wall) and **92.2 % / 90.9 % / 93.1 %**
(realistic). Range as quoted in the roadmap: **44–55 %** idealised,
**86–92 %** realistic. **In every one of the twelve pairings the residual is
itself NEC-violating** (min(ρ+p) over the residual's principal axes:
**−4.6e41 J/m³** for N8-vs-thin-wall, **−5.5e39** for N8-vs-gen_alc).

Operational statement: *even with unlimited Casimir energy density, subtracting
the best-fitting Casimir tensor from a warp wall leaves a stress-energy that is
still exotic.* Casimir does not reduce the exotic-matter problem to a smaller
exotic-matter problem of the same kind.

Companion spectral facts (Q-103, re-run at 4 gaps): flat Ir pair, repo
convention (ρ < 0, p < 0 tension) at 0.7 nm: ρ = **−3.96786e7 J/m³**,
p_z = **−8.12904e7 Pa**, p_∥ = **+2.08059e7 Pa**, η = p_z/ρ = **2.0487**;
1 nm **2.0719**; 5 nm **2.2681**; 50 nm **2.5891** (E/E_PEC 0.435). η(ξ→0) =
**2.0000** exactly; η(ξ) → 1 + ξ/ξ_c for ξ ≫ c/2s and is **not** bounded by 3
pointwise. **Moving η requires shifting weight BELOW the crossover — the
opposite direction from every "141 eV" intervention proposed since Q-80 — and
it is not a lever, because the √3/2 shape ceiling is η-independent.**

**(i) Sources.** `theorist/2026-08-29-p1-test1-tmuv.md` §verdict, §4.2, §4.3;
roadmap §1 Test 1; STATE.md line 30 (Q-103 header);
`theorist/2026-09-03-p1-stress-tensor.md`; `data/artifacts/q103/`.

**(ii) Assumptions.**
* B6.a Overlap is defined as the cosine between the two stress tensors as
  Euclidean 10-vectors in the Eulerian frame (T^{0i} counted twice), maximised
  over the free orientation of the plate normal. **Scale-free** — this is a
  *shape* result, independent of and additional to the magnitude ledger.
* B6.b Boosting cannot fix obstruction 3: a boosted Casimir cell carries
  momentum, but the boost transforms ρ and the stresses **together**, and it is
  the **ratio** that is wrong.
* B6.c The wall models used (idealised thin wall; `gen_alcubierre best`) are
  representative of the Alcubierre class.

**(iii) Falsifier.** A metric family whose demanded stress tensor is
**trace-free, momentum-free and normally-compressive** — i.e. shape-compatible
with a static Casimir gap. None is on the record. Note this is a *different*
falsifier from FB-2: a family could in principle be shape-compatible and still
28 orders short, or magnitude-close and shape-wrong.

## Conclusion B

* **All twelve** T2 configurations on the frozen record demand **28.67–36.30
  orders** more energy density than the certified supply floor u\*.
* **Every QI-bounded one** sits **70.38–77.06 orders above its own Ford–Roman
  ceiling** at its own sampling time (66.38–73.06 in the secondary convention).
* The **least-demanding negative-energy configuration anywhere on disk** (119
  scanned) is **31.40 orders above u\***, **16.40 above the pre-registered
  15-order bar**.
* Every family's wall is **17–19 orders too thick** for QI compliance at fixed
  density; the family-independent self-consistent bound is **0.098 ℓ_P**.
* Even at perfect magnitude, the **shape** residual cannot fall below **~44 %**
  and is **itself NEC-violating**.
* The one unrun candidate (S1-B) is capped by its own pre-registration at
  **≤ 0.60 orders** of lever and rated **prob(Γ_ρ < 12.6) ≈ 0**.
* Therefore: **the wall holds on the demand side**, under assumptions
  B1.a–B6.c, subject to falsifiers FB-1…FB-6.

---

# §C Joint closure

## C.1 How A and B combine

* **Part A** bounds what the static vacuum can **supply**: u\* = 1.4559003e7
  J/m³, with a theorem cap only **1.85 orders** above it and identified
  headroom **< 0.5 orders**.
* **Part B** bounds what every known metric **demands**: **Γ_ρ = 28.67–36.30**
  orders above that same u\*.
* The two meet at the gap: even granting Part A's **entire** theorem-permitted
  headroom (1.85 orders, at 24× electron density nobody has proposed), the
  nearest demand row is still **28.67 − 1.85 = 26.8 orders** away — and the
  crossing zone (Γ_ρ ≤ 12.6356) is **EMPTY over 15 rows**, nearest miss
  **16.03 orders** (Q-113 §2).
* Note the two closures are **logically independent**: A does not use any T2
  number, and B's ratios use u\* only as a denominator. **A pivot from T1 to T2
  inherits the same wall from the other side** (Q-98).

## C.2 The single assumption that, if broken, reopens BOTH

> **Staticity — equivalently, the τ⁻⁴ Ford–Roman scaling (assumption B1.b).**

Why it is the joint hinge, and no other assumption is:

* On the **supply** side it is P8 **door 2**: breaking staticity is the only
  named door that has a *quantified* wall rather than a categorical one
  (**−34.7 orders**, roadmap §2). That wall is **built out of τ⁻⁴**.
* On the **demand** side it is **B1.b**: every one of the 70.4–77.1-order
  ceiling margins is A/τ⁴. **4.00 orders per decade of τ.**
* A QEI with τ-power **< 4** would simultaneously (a) remove P4's −34.7-order
  penalty and reopen the dynamic supply class, and (b) shrink every demand-side
  ceiling margin. **No other assumption appears in both halves.**
* Contrast: breaking **passivity** hits F1 and touches only Part A; breaking
  **locality** touches only Part A and has the wrong sign; a **new material**
  touches only Part A (Q-107: ∂demand/∂ε ≡ 0); a **new metric family** touches
  only Part B.
* Operationally this is **P3 area (c)**, the cheapest insurance the project
  has (~1 h/month, CPU-only, zero cash), and it carries the **only same-day
  escalation** in the falsifier set.

## C.3 Ordered falsifier list, with owner and date

| # | id | falsifier | pre-registered threshold | owner | date |
|---|---|---|---|---|---|
| 1 | FB-3 | S1-B `vdb_pocket` lands with a grid-demonstrable paired lever | **L ≤ 0.25** (ratio, ×4 = 0.60 orders) at ≥ 1 V_min, graded on F2/F3/F6 | Q-112 re-check owner | **2026-09-11 23:59Z** (check 1 done 09-02: absent) |
| 2 | (input) | S1-B / S1-D chart delivered; S1-B's pre-registered kill date | crossing zone Γ_ρ ≤ 12.6356 non-empty | Filip / coordinator | **2026-09-12** (Q-113 delivered early, frozen; zone EMPTY) |
| 3 | FA-4 | **M-03 3-D BEM certification FAILs** | any pre-registered CI row fails | physicist / container | **2026-09-15**, backstop **09-16** (run window opens 09-06) |
| 4 | FA-1 | P3 (a): measured ε(iξ) exceeding Ir's above 100 eV | candidate must clear **~24× Ir electron density** | P3 watch owner | **2026-09-25** |
| 5 | FA-2 | P3 (b): metal film ε at ≤ 2.5 nm, or a sub-5-nm Casimir **measurement** | film systematic moves **> 0.3 orders** | P3 watch owner | **2026-09-25** |
| 6 | FB-1 | P3 (c): QEI on a timelike 4-D worldline with **τ-power < 4** | any such bound, or a proof none exists | P3 watch owner | **2026-09-25**, **escalate same day** |
| 7 | FB-2 | P3 (d): a T2 family within **~12 orders** of the supply floor at its own τ | armed gate **Γ_ρ < 15.00** ⇒ FREEZE | P3 watch owner | **2026-09-25** |
| 8 | FA-5 | P8 **named fifth door**: a mechanism worth **≥ 1 order** breaking none of passivity / staticity / locality / the demand ledger | ≥ 1 order | unfinanced, standing | no date (**F4 discipline**) |
| 9 | FA-3 | **RIG-P2**: computed Ir d⊥(iξ) putting the floor outside **±0.1411** | outside the band | unfunded | **unscheduled**; cost **[not on frozen record]** |
| 10 | FA-6 | P2b: sub-5-nm Casimir **measurement**, or Ir surviving below two atomic diameters | measurement, not calculation | M-06/M-07 fab programme | **[no schedule of record]** |
| 11 | FB-4 | **Any metre-scale QI *compliance* report** | ⇒ **suspected BUG (F3)**: freeze, no number leaves the repo, **24 h escalation to Filip**, four clearances | all lines | standing |
| 12 | FB-6 | **Any row with Γ_ρ < 15.00** | ⇒ same F3 freeze (gates G8a/G8b, armed, never fired) | all lines | standing |
| 13 | FB-5 | A grid-verified **ρ_req = 0** soliton family (zero-violation branch) | existence | S1-A/S1-B/S1-C3 branch | standing; S1-A BOUNDED, S1-C3 FALSIFIED, S1-B not run |
| — | gate | **M-04 written static-wall proof** | Filip signs; branch 2 of next-lever-plan §1 | **Filip** (physicist drafts) | **2026-09-30** |
| — | gate | **Hard stop** | — | Filip | **2026-10-07** |

---

# §D Where new-physics assumptions enter

Each row: the assumption, the lemma it supports, how many orders it could
plausibly move **if it broke**, and whether the break condition is
pre-registered.

| assumption | lemma(s) | orders it could plausibly move | pre-registered? |
|---|---|---|---|
| **τ⁻⁴ Ford–Roman scaling holds** (staticity hinge) | B1, and A5/P4 via door 2 | up to **+34.7** on supply (removes P4's penalty) **and** shrinks every 70–77-order demand margin at **4.00 orders per decade** | **YES** — P3 (c), same-day escalation |
| **Passivity of the boundary** (no gain media) | A1.a, A4.a, A5.b, P8 door 1 | unbounded in principle; **blocked by F1** (not a ground state) | **YES** — F1, categorical |
| **Locality / linearity of the medium** | A1.a, A5.b, P6, P8 door 3 | computed channel is **−0.4…−2.6 %**, i.e. **wrong sign**; no known material breaks it favourably | **YES** — P3 (a)/(b) |
| **f-sum / electron-count cap** (a material cannot add electrons) | A4.b, A5 (P8) | theorem cap **≤ +1.85** orders, needing **24× solid-state electron density** = **n_e ≳ 1.44e31 m⁻³** | **YES** — 24× bar, CLOSED-on-sight rule |
| **Ir ε(iξ) of record is correct; no new data above 25 eV** | A1.b | film/ε systematics on disk span **−0.587 … +0.52** orders (one-sided down except Q-31's discontinuity term) | **YES** — P3 (a)/(b), >0.3-order escalation |
| **Reflection-plane band ±0.1411 is complete** | A2 | **±0.1411**, one-signed **deeper** by 0.079–0.140; structural side **≤ 0.002** | **YES** — RIG-P2, FA-3 |
| **s = 0.7 nm is a real floor** (granularity, not adhesion) | A1.c, P2b | **+0.4 [calc]** upside at **−46 %** image-force risk; interior exponent minimum p_u,min = 1.504 at 0.469 nm is **100 % tunneling drag** | partially — FA-6 names the measurement, **no schedule of record** |
| **Finite-T / damping channels are closed** | A3, A4 | **≤ 0.0017** orders (Q-88) and **≤ 0.0018** (Q-97 γ axis) | **YES** — Q-88 falsifier (did not fire); Q-97 Ruling 1 |
| **Lifshitz/SCUFF numerics certified** | A1.e, A6 | unknown until 09-15; a FAIL withdraws A1.e | **YES** — M-03, FA-4 |
| **Pfenning–Ford identification (classical G_μν source ↔ ⟨T̂₀₀⟩)** | B1.c | **[not quantified on the frozen record]** — flagged as heuristic in Q-18, Q-76 caveat C3, Q-77 L1 | **NO** — flagged, not gated |
| **Δ is a gradient scale good to ~2×** | B2.b | **±1.9** orders over the {τ₀/3, 3τ₀} bracket; **±4.00 per decade** | **YES** — τ-span protocol, qi-analysis §2.2 |
| **Positive-energy solitons cannot be sourced by Casimir stress** | B3.b, B6 | would not change any Γ_ρ (a ρ_req = 0 family is **not representable** in the ratio table) but reopens the T2 branch entirely | **YES** — P3 (d); S1-C3 falsified on CPU |
| **No family with Γ_ρ < 15 exists in the literature** | B4.c | a single such family collapses Part B | **YES** — FB-2 / FB-6 |
| **Enumeration over identified supply mechanisms is complete** | A5.a | **unbounded — this is P8** | **YES in form** (FA-5 "named fifth door"), **NO in content** — nobody has named one |
| **Gyrotropic / θ-term channel** (outside scalar reciprocal Lifshitz) | A5.f | bounded to **O(α) per Chern layer**, sign **REPULSIVE** (wrong direction); needs a 2×2 reflection-matrix kernel and a real θ(iξ) — **neither exists** | **NO** — explicitly *not* claimed closed |

---

# §E Firewall

* **F1 — vacuum energy extraction: rejected.** Nothing in either part claims a
  source. u\* is a static T = 0 **bound** energy density quoted as such; the
  Ford–Roman relation is used **only as an upper bound** on what a sampled
  worldline may see, never as a supply. Gain media are excluded on exactly this
  ground (P8 door 1).
* **F2 — reactionless thrust: rejected.** Neither part contains dynamics. The
  momentum discussion in B6 / Q-77 §3.2 is a **negative** result: T^{0i} is why
  a shape match is impossible and why a transferred ratio failed.
* **F3 — QI-violating "results" are bugs.** **The ~70-order worldline-QI margin
  is EXPECTED**, frozen since Q-18 → Q-77 → Q-104 → Q-108, and is reported as
  such. This is the **Q-96 correction** (STATE line 44, correction 4): read
  literally, "any worldline-QI violation = stop" would make every S1-B run a
  bug. **The trip conditions are the inverse:**
  * a **metre-scale QI *compliance*** report, or
  * **any Γ_ρ < 15.00**

  ⇒ **suspected bug**: freeze, **no number leaves the repo**, **24 h escalation
  to Filip**, four clearances. Gates G8a/G8b (Q-108) and G8/G15 (Q-113) are
  armed and have **never fired**. For the four `[+E]` literature rows the
  ceiling column is a **reference scale only** — testing a positive peak against
  a negative-energy bound would itself be F3-adjacent (Q-108 §7).
  The **×1.44** PEC-vs-Ford–Roman coincidence and the **cτ_eq = 3.04× gap**
  structural constant are **diagnosed, not quoted as near-violations** (Q-77 L4).
* **F4 — no portal date.** No date attaches to any portal, ship or capability
  anywhere in this skeleton. The dates in §C.3 are **internal review deadlines
  and falsifier check dates only**. An unidentified door (P8) is **not** a
  roadmap item and no date attaches to it. No "% of the way" statement appears.

---

# §F Status

* **Backbone only.** Filip writes the prose; this file is the dependency tree,
  the assumption list and the falsifier register.
* **12 lemmas** (A1–A6, B1–B6) + 2 conclusions + joint closure.
* **13 falsifiers** registered in §C.3 (FA-1…FA-6, FB-1…FB-6, plus the S1-D
  chart as a scheduled input), of which **6 are dated on the frozen calendar**
  and **4 are standing**.
* **No frozen doc edited. No computation run. No Docker, no solver, no Octave.**
  Every figure above is quoted verbatim from a committed file and carries its
  source section.
* **12.6356 / ±0.1411 / 15.24 / u\* UNTOUCHED.**
* **F1–F4 clean; no F3 trigger.**

## §F.1 Values a referee will ask for that are NOT on the frozen record

Written down so the M-04 draft does not silently invent them:

| missing value | where it would go | status |
|---|---|---|
| κ_Ir(4 K), κ_Ir(77 K) primary data | A3 (Q-88 §2.2) | **[not on frozen record]** — Ho–Powell–Liley, Touloukian TPRC, White–Woods all 403/paywalled; chain run in the ρ(T) direction instead |
| Feibelman d⊥/d∥ for Ir or any 5d metal | A2 | **[does not exist]** — four literature nulls (Q-24, Q-80, Q-105, Q-109/Q-111) |
| RIG-P2 cost / hours / schedule | A2, FA-3 | **[not on frozen record]** — STATE L136 carries no estimate; the Optica figshare d-parameter dataset is 403 from this host |
| Measured Ir ε(iξ) at 0.5–0.7 nm film thickness | A1.b | **[does not exist]**, experiment or DFT; every measured Ir film ≤ 4 nm is < 90 % of bulk density |
| A named P8 "fifth door" mechanism | A5, FA-5 | **[none named]** |
| θ(iξ) for an Ir-compatible Chern layer; a 2×2 reflection-matrix Lifshitz kernel | A5.f | **[neither exists]** — the one un-priced sliver, explicitly not claimed closed |
| S1-B `vdb_pocket` Γ_ρ | B5 | **[not run]** — Q-112 check 1; forecast band only, no number entered |
| S1-C3 container artifact | B3.b | **[does not exist]** — CPU verdict only |
| A quantified error for the Pfenning–Ford identification | B1.c, §D | **[not quantified on the frozen record]** |
| € cost band for Path A (funded fabrication programme) | outside this proof | **[not on frozen record]** (Q-110); none was invented |
| Ford–Roman ρ_QI for the four `[+E]` literature rows read as a bound | B3 | **not applicable by construction** — `qi_bounded: false`; reference scale only |

---

## Sources (paths of record)

`data/research/agent_reports/theorist/2026-09-05-next-lever-roadmap.md` §1–§10 ·
`data/research/agent_reports/theorist/2026-08-26-lever-roadmap.md` §0/§1-2/**§2 (line 112)**/§7.1/§7.4/§9/§10/§11.2 ·
`data/research/agent_reports/theorist/2026-09-10-q108-demand-ceiling-all.md` §0–§8 ·
`data/research/agent_reports/theorist/2026-09-10-p1-test2-demand-ceiling.md` (**Q-77**) §0–§8 ·
`data/research/agent_reports/theorist/2026-08-31-finite-t-floor.md` (**Q-88**) §0/§2/§7/§8 ·
`data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md` (**Q-76**) §verdict/§4.2/§4.3 ·
`data/research/agent_reports/theorist/2026-08-29-p2-dparam-integrated.md` §0 ·
`data/research/agent_reports/theorist/2026-08-29-p2-subnm-floor.md` §0 ·
`data/research/agent_reports/theorist/2026-08-30-q80-feibelman.md` · `…/2026-09-03-p2-feibelman.md` (Q-105) ·
`data/research/agent_reports/theorist/2026-08-30-q82-hyperbolic-casimir.md` §4 · `…/2026-08-31-engineered-multilayer.md` (Q-90) ·
`data/research/agent_reports/theorist/2026-09-15-q66-interdigitated-casimir.md` · `…/2026-08-30-q78-3d-topology.md` ·
`data/research/agent_reports/theorist/2026-09-01-q99-topological-ir.md` · `…/2026-09-01-q101-heusler-ir.md` ·
`data/research/agent_reports/theorist/2026-09-03-q107-demand-material-screen.md` · `…/2026-09-03-p1-stress-tensor.md` (Q-103) ·
`data/research/agent_reports/theorist/2026-09-10-p3-qei-watch.md` (Q-87) ·
`data/research/agent_reports/coordinator/2026-09-12-s1d-crossing-chart.md` (Q-113) ·
`data/research/agent_reports/coordinator/2026-09-12-q112-s1b-status.md` (Q-112) ·
`data/research/agent_reports/coordinator/2026-08-29-s1b-success-thresholds.md` ·
`data/research/agent_reports/coordinator/2026-08-31-p3-watch-baseline-upgrade.md` (Q-89) ·
`data/research/agent_reports/coordinator/2026-09-02-q109-p3-watch.md` ·
`data/research/agent_reports/physicist/2026-08-30-q86-m03-gate-check.md` · `…/2026-09-01-q106-m03-v2-refused.md` ·
`data/research/agent_reports/simulationist/2026-08-25-s1c3-fell-heisenberg-scrutiny.md` ·
`data/vc/deliverables/2026-09-06-t1-viability-window.md` (Q-98) · `…/2026-09-05-m04-pathway-commitment.md` (Q-110) · `…/2026-09-05-metric-search-roadmap.md` (Q-96) ·
`decisions/2026-08-30-next-lever-plan.md` · `decisions/2026-08-31-q97-au-eps-model-ruling.md` · `decisions/2026-08-30-q82-hyperbolic-axis-closed.md` ·
`diary/2026-08-31-q97-au-damping.md` · `docs/qi-analysis.md` §1.2/§2.1/§2.2/§3/§4.1/§4.2 ·
`docs/p3-literature-watch-protocol.md` §6.2 · `docs/t1-weyl-casimir-literature.md` ·
`STATE.md` (Q-113 / Q-111 / Q-110 / Q-107 / Q-106 / Q-105 / Q-103 / Q-102 / **Q-97 line 42** / Q-96 line 44 headers) ·
`.claude/TASK_QUEUE.md` line 708 (Q-88 task ID).

External: Ford & Roman PRD 51, 4277 (1995) · Ford & Roman PRD 60, 104018 (1999) ·
Pfenning & Ford CQG 14, 1743 (1997) · Fewster & Eveson PRD 58, 084010 (1998) ·
Fewster & Roman PRD 67, 044003 (2003) · Fewster & Thompson CQG 40, 175008 (2023) ·
Alcubierre CQG 11, L73 (1994) · Lentz CQG 38, 075015 (2021) ·
Bobrick & Martire CQG 38, 105009 (2021) · Helmerich et al. (Warp Factory, CQG 2024) ·
Fell & Heisenberg (2021) · Fuchs et al. (2024) ·
P. J. Feibelman, Prog. Surf. Sci. 12, 287 (1982) ·
Rakić, Djurišić, Elazar & Majewski, Appl. Opt. 37, 5271 (1998) ·
Jog & Gall, J. Appl. Phys. 130, 115103 (2021) · Kittel (Θ_D) · CRC Handbook 84th ed.
