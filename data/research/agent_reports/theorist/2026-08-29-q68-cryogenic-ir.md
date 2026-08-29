---
tags: [t1, theorist, q-68, casimir, lifshitz, cryogenic, iridium, gold, superconductors, literature-audit, null-result]
type: agent-report
date: 2026-08-29
task: Q-68 — low-temperature (T < 50 K) optical constants of Ir/Au/Nb/Ta/V, 2010–2026,
      and the Lifshitz floor at s = 0.7 nm under cryogenic ε
sources: arXiv API (47 queries), OpenAlex title_and_abstract boolean (32 queries),
         Unpaywall (10 DOIs), WebSearch (4); ADS UNAVAILABLE (401, no token)
script: scripts/t1_q68_cryogenic_eps.py (--check = 12 gates, PASS, ~2 s; --all ~5 min)
lit-scripts: scripts/q68_lit_arxiv.py, scripts/q68_lit_openalex.py
artifacts: data/artifacts/q68/{floor.json, arxiv_queries.json, arxiv_battery.log,
           openalex_queries.json, unpaywall.json}
gate: pre-registered +0.05 orders at s = 0.7 nm
verdict: GATE FIRES — cryogenic operation is COST-ONLY
status: delivered — no frozen doc edited, no number of record moved
---

# Q-68 — cryogenic ε buys +0.0037 orders. The gate fires.

## §0 Verify-briefs check (corrections on the record)

1. **"Ir" = IRIDIUM, the metal — not infrared.** Confirmed against
   `data/materials/ir/` (Hass/Roberts/Schmitt/Windt/Henke/OCDB n,k),
   `lifshitz_ref.eps_ir` (Drude ω_p = 1.36301e16 rad/s, γ = 3.39944e14 rad/s,
   + 4 oscillators) and the Q-9 palette registration. Every Ir query below is
   for the element. The brief already said this; recorded because the P1
   report had to correct the same thing.

2. **The brief's framing ("if enhancement < +0.05 orders → cost-only") is
   sound but was worth sharpening in one place**: temperature enters the
   Lifshitz free energy **twice** — through ε(iξ,T) (the brief's question) and
   through the Matsubara spacing ξ₁ = 2πk_BT/ħ (a *separate* channel). The
   second is already frozen: the 2026-08-26 finite-temperature report found
   |F(300 K)|/|F(0)| = 1.0000028 at 0.7 nm. **Both channels are priced here**
   so the "cost-only" conclusion covers the whole of T, not half of it.

3. **The gate is scored at s = 0.7 nm only.** The brief specifies 0.7 nm; the
   script also runs 5 nm for context, and those rows are *excluded* from the
   gate arithmetic (5 nm numbers are slightly larger — see §4.4 — and it would
   be sloppy to let them decide a 0.7 nm gate).

4. **Two of the eight bracket rows in §4.3 are deliberately non-physical**
   (ε overridden below 1 eV and 10 eV). 1 eV = 11 600 K. They are
   dynamic-range **controls** proving the bracket is not degenerate, they are
   tagged `role: "control"` in the JSON, and they are excluded from the gate
   by construction. Saying so up front because they are the two largest
   numbers in the artifact and would otherwise read as a near-miss.

5. **Superconductors are in scope as ε sources, not as an ignition claim.**
   Nb/Ta/V here are candidate *plate materials* whose ε changes below T_c. No
   F1/F2 reading is available: a Casimir cavity that gets 0.4 % deeper on
   cooling is still a static, passive, positive-net-energy object.

## §1 Verdict in six lines

1. **Maximum PHYSICAL enhancement at s = 0.7 nm: +3.700e-03 orders** (Au,
   γ → 0 *and* thermally-contracted ω_p together). Ir: **+1.861e-03**.
   The gate is +0.05. **It fires by a factor of 13.5.**
2. **Even the deliberately over-generous rows stay under the gate**: a 5×
   exaggerated lattice contraction (ω_p × 1.05) buys +2.108e-02 orders (Au),
   and granting a superconductor *ten times* its own BCS gap as a
   perfect-reflector window buys +2.687e-03. Nothing documented at T < 50 K
   reaches +0.05.
3. **The reason is structural, not material.** The γ → 0 limit of the Drude
   ε(iξ) **is** the T = 0 two-fluid / plasma superconductor
   (ε = ε_core + ω_p²/ξ², gate P4, exact to 1e-13). So
   |E(γ=0)|/|E(γ=γ₀)| is a **strict ceiling** on what carrier-scattering
   freeze-out *or* superconducting condensation can buy for any Drude metal.
   At 0.7 nm that ceiling is **+1.639e-03 (Au) / +1.649e-03 (Ir)** — 0.38 %.
4. **Above that there is a model-free bracket.** Overriding the Fresnel
   coefficients below ξ_s to |r| = 1 (largest possible) or 0 (smallest)
   brackets *any* modification of ε below ξ_s — Mattis-Bardeen included,
   since |r| ≤ 1 for passive media. At the real BCS gap edges the bracket is
   **±1.1e-04 to ±4.0e-04 orders** (Ir; Al→NbTiN).
5. **Literature: there is essentially nothing to extract.** arXiv 2010–2026
   returns **0** for `iridium AND ellipsometry`, **0** for `iridium AND
   "low temperature" AND optical`, **0** for `iridium AND cryogenic AND
   optical`, **0** for `gold AND "optical constants" AND "low temperature"`,
   **0** for `gold AND ellipsometry AND cryogenic` — against green controls
   (`iridium` 304, `cryogenic` 4975, `gold AND "dielectric function"` 34).
   **The only actual T = 4.2 K ε dataset for any of the five materials is
   Weaver et al. 1981** (Au, 0.1–4 eV) — pre-window, identified as cryogenic
   only by an in-window source (Olmon 2012). For Ir, Nb, Ta and V: **no
   T < 50 K tabulated ε over a Lifshitz-usable range exists.**
6. **Independent confirmation from the Casimir experiments themselves.**
   Bimonte (PRA 99, 052507, 2019) computes ΔP/|P| = **8e-5** across the
   superconducting transition of a Au–NbTiN cavity at 100 nm with
   Mattis-Bardeen (= 3.5e-5 orders), and shows the two-fluid model
   *overestimates* it by >500×. Norte et al. (PRL 121, 030405, 2018) measured
   a **null result**. The largest measured signal anywhere (Nature-class
   2025, arXiv:2504.10579, NbTiN at 190 nm) is ΔP = −0.65 ± 0.07 mPa, of
   order 1e-3 fractional = **~5e-4 orders**, and is itself flagged as
   anomalously large and unexplained.

**Conclusion: cryogenic operation is COST-ONLY for T1. It buys noise floor,
thermal drift, contamination control and adhesion margin — not energy
density. Nothing here is flagged for a Lifshitz-level redesign or a SCUFF
follow-up.**

## §2 Method and its controls

### 2.1 Why zeros are believable

Following the Q-9 / P3a methodology (STATE.md 2026-08-29): every zero is
reported next to a **control** that shares its conjuncts and is non-zero. A
zero with a dead control is a query artefact; a zero with a green control is
an empty set.

Three failure modes were hit and are recorded so the next audit skips them:

- **arXiv `max_results=0` returns HTTP 500**, and the retry storm that follows
  earns an **HTTP 429 IP block**. The first battery returned 47/47 `ERR`.
  Re-run with `max_results=1` and 8 s spacing (`scripts/q68_lit_arxiv.py`).
  *A 500 is not a zero* — the failed log was discarded, not counted.
- **OpenAlex `search=` is relevance-fuzzy, not boolean.** `iridium AND
  "optical constants"` returns **446** fuzzy (top hits: OLED chemistry) vs
  **11** with `filter=title_and_abstract.search:` (strict AND). The first
  OpenAlex battery was discarded and re-run on the boolean filter.
- **ADS: HTTP 401, no token.** Same as P3a. Standing action item — a free ADS
  token would add a fourth independent modality. Substituted with Unpaywall
  + WebSearch, so the audit still rests on **four** disjoint sources.

### 2.2 Access species (repo policy: a wall is not a paywall)

Unpaywall was queried on every closed-looking DOI before any "paywalled"
claim (`data/artifacts/q68/unpaywall.json`). Three distinct wall species were
met, none of which is a paywall:

| DOI | verdict |
|---|---|
| `10.1103/physrevb.86.235147` (Olmon 2012) | **green OA**; `link.aps.org/accepted` → 403, but the author copy at `nano-optics-upgrade.colorado.edu` serves the full PDF |
| `10.1103/physreva.99.052507` (Bimonte 2019) | **green OA**, arXiv:1902.09136 |
| `10.1103/physrevlett.121.030405` (Norte 2018) | **bronze OA** at APS |
| `10.1515/aot-2022-0016` (Zollner 2022) | **hybrid OA**; degruyter → 301 → degruyterbrill → **HTTP 405** (a *method* wall) — abstract recovered via OpenAlex |
| `hal.science/hal-00709527` (Castillo-Garza 2012) | green OA, but HAL serves an **Anubis bot wall at 403** |
| `10.1364/fio.2010.fthr4` | **genuinely closed** — and a one-paragraph FiO conference abstract, so no ε table exists to be behind it |

### 2.3 The physics being priced

For a metal, everything that happens to ε on cooling from 300 K to 4 K lives
in three places. This decomposition is not ours — it is exactly the one used
by the in-window ab-initio+ellipsometry study of Au/Ag/Cu
(PRB 96, 115154 (2017)): *"the electron-phonon coupling is key to determining
the temperature dependence of electron lifetime and intraband dielectric
function … the temperature dependence of the interband dielectric function is
mainly determined by the thermal expansion effect."*

- **M1 — relaxation freeze-out**, γ → γ₀/RRR. Sourced: Bimonte 2019 Eq. (5)
  and Sec. II uses exactly this convention with RRR ∈ [1, 10];
  Padalka & Shklyarevskii 1961 (via Olmon 2012) measured γ_ep dropping
  **1.94e13 → 0.74e13 s⁻¹** from 295 K to 82 K (**factor 2.62**); Weaver 1981
  at 4.2 K has "the lowest ε₂ in the intraband region, reflecting the
  decreased electron-phonon damping rate" (Olmon 2012), *"lower by nearly a
  factor of 2 compared to the TS data"*.
- **M2 — lattice contraction**, ω_p ∝ √n ∝ V^(−1/2). Both Bimonte 2019 and
  the Norte-class analyses **neglect** this; it is included here as a
  generosity term. ΔL/L(293→4 K) = 3.2e-3 (Au, Corruccini–Gniewek class),
  1.4e-3 (Ir, scaled by α_Ir/α_Au = 6.4/14.2) → δ ln ω_p = +0.48 % / +0.21 %.
- **M3 — the BCS gap** (Nb/Ta/V/Al/NbTiN), Mattis-Bardeen, confined to
  ħξ ≲ 2Δ(0) = 2 × 1.76 k_B T_c: **0.36 meV (Al) → 4.31 meV (NbTiN)**.

The **4th** channel, the Matsubara spacing, is priced separately in §4.5.

### 2.4 Why M1's ceiling also covers M3 (the structural argument)

Set γ = 0 in the Drude term:

    ε(iξ) = ε_core + ω_p²/(ξ(ξ+γ))  →  ε_core + ω_p²/ξ²

which is **identically** the T = 0 two-fluid (Casimir–Gorter / London /
plasma) superconductor, in which the entire carrier density has condensed
into a lossless channel. Gate **P4** verifies this to 1e-13 relative. So:

> `|E(γ=0)| / |E(γ=γ₀)|` is a strict upper bound on what *any* amount of
> scattering freeze-out **or** superconducting condensation can buy, for any
> Drude metal — no Nb/Ta/V ε model is needed to bound the superconducting
> lever.

That matters because §3 shows no such ε model exists to be built. It is also
*generous*: Bimonte 2019 §V shows the two-fluid model overestimates the true
Mattis-Bardeen ΔP by a factor >500 (−265 mPa vs −0.42 mPa at 100 nm).

### 2.5 The model-free bracket

Beyond Drude, the reflection coefficients below a cutoff ξ_s are overridden:

    ξ < ξ_s :  r_TM² = r_TE² = 1   ("PEC", the largest a reflection can be)
    ξ < ξ_s :  r_TM² = r_TE² = 0   ("VAC", the smallest)

Since |r| ≤ 1 for any passive medium, these **bracket every conceivable
ε(iξ) modification below ξ_s** — Mattis-Bardeen, strong-coupling corrections,
anomalous skin effect, anything. Gate **P3** verifies the ordering.
Everything else (grids, Fresnel algebra, quadrature) is the committed
`lifshitz_ref.lifshitz_E_per_A` pipeline, so every ratio is
common-mode-cancelled — gate **P0** shows the baseline reproduces
`lifshitz_ref` to **0 relative deviation** (identical code path).

## §3 Literature audit — queries, hit counts, controls

Windows: arXiv `submittedDate:[2010-01-01 → 2026-12-31]`; OpenAlex
`publication_year:2010-2026`. Full logs:
`data/artifacts/q68/{arxiv_battery.log, arxiv_queries.json,
openalex_queries.json}`.

### 3.1 arXiv (47 queries)

**Controls (all green):**

| control | hits |
|---|---|
| `all:iridium` (all-time / 2010–26) | 318 / **304** |
| `all:"optical constants"` | 247 |
| `all:"dielectric function"` | 1011 |
| `all:cryogenic` | 4975 |
| `all:"low temperature" AND all:"optical constants"` | 10 |
| `all:niobium` | 962 |
| `all:"surface impedance"` | 197 |
| `all:"Mattis-Bardeen"` | 43 |
| `all:"terahertz time-domain"` | 175 |
| `all:gold AND all:"dielectric function"` | 34 |
| `all:Casimir` | 3797 |

**Iridium — the empty set, reconfirmed and extended to cryogenics:**

| query | hits | what they are |
|---|---|---|
| `iridium AND "optical constants"` | **1** | ALD Ir nanoparticles (2022), room T |
| `iridium AND "dielectric function"` | **0** | — |
| `iridium AND "refractive index"` | **1** | same 2022 paper |
| `iridium AND "low temperature" AND optical` | **0** | — |
| `iridium AND cryogenic AND optical` | **0** | — |
| `iridium AND ellipsometry` | **0** | — |
| `iridium AND "4 K"` | **2** | R₂Ir₂O₇ pyrochlores, Sr₂IrO₄ — **iridates, not Ir metal** |
| `iridium AND "optical conductivity"` | **2** | SrPt₂As₂, RuCl₃ — neither is Ir |
| `iridium AND Casimir` | **0** | — |

Independently, OpenAlex boolean: `iridium AND "optical constants" AND
cryogenic` = **0**, `iridium AND ellipsometry AND "low temperature"` = **0**,
against controls `iridium` = 30 611, `iridium AND "optical constants"` = 11,
`iridium AND ellipsometry` = 26 (all room-T: mirror coatings, sputtered
films, IrO_x electrochemistry). **Zeros are real.**

**Gold:**

| query | hits |
|---|---|
| `gold AND "optical constants" AND "low temperature"` | **0** |
| `gold AND "dielectric function" AND cryogenic` | **0** |
| `gold AND ellipsometry AND cryogenic` | **0** |
| `gold AND "optical constants" AND "4 K"` | **0** |
| `"gold film" AND "Drude" AND "low temperature"` | **0** |
| `gold AND "relaxation rate" AND "residual resistivity"` | **0** |
| `gold AND Casimir AND "low temperature"` | 2 (Castillo-Garza 2012; phase-change 2020) |

OpenAlex: `gold AND "optical constants" AND cryogenic` = **3**, of which the
only on-topic one is a **closed FiO 2010 conference abstract**
(`10.1364/fio.2010.fthr4`, "Measurement Of The Optical Properties Of Gold At
Cryogenic Temperatures") — an abstract, so there is no table behind the wall.
`gold AND ellipsometry AND "4 K"` = **0**.

**Nb / Ta / V:**

| query | arXiv | OpenAlex |
|---|---|---|
| `niobium AND "optical constants"` | 1 | 34 (all Nb₂O₅/ITO:Nb oxides) |
| `niobium AND "dielectric function" AND superconduct*` | 1 | 1 |
| `niobium AND "surface impedance"` | 5 | — |
| `niobium AND "Mattis-Bardeen"` | 3 | — |
| `niobium AND "optical conductivity" AND terahertz` | 3 | 10 |
| `niobium AND Casimir` | **0** | — |
| `tantalum AND "optical constants"` | **0** | 33 (all Ta₂O₅/TaC) |
| `tantalum AND "surface impedance"` | **0** | 0 |
| `tantalum AND Casimir` | **0** | — |
| `vanadium AND "optical constants"` | 2 | 79 (**all VO₂/V₂O₅**, the MIT literature) |
| `vanadium AND "dielectric function" AND superconduct*` | **0** | — |
| `vanadium AND "optical conductivity" AND terahertz` | **0** | — |
| `vanadium AND Casimir` | 2 (phase-change VO₂, not V metal) | — |

**Closure queries:**

| query | arXiv | notes |
|---|---|---|
| `Casimir AND superconduct* AND "critical temperature"` | 3 | |
| `Casimir AND "superconducting transition"` | 6 | the full SC-Casimir corpus, §3.3 |
| `Casimir AND "temperature dependence" AND "dielectric function"` | 2 | |
| `Casimir AND cryogenic AND force` (OpenAlex) | 33 | |
| `Lifshitz AND cryogenic` | 2 | **both are Lifshitz *transitions*** (band structure) — a homonym artefact, recorded so it is not mistaken for a hit |

### 3.2 Per-material data availability

| material | tabulated ε(ω) or ε(iξ) at **T < 50 K**? | best available |
|---|---|---|
| **Ir (iridium)** | **NO — nothing, in any modality, any year.** | Room-T only: Hass 1967, Roberts 1986, Windt 1988, Schmitt 2022, Saadeh/OCDB 2026 (all already in `data/materials/ir/`). Repo spine unaffected. |
| **Au** | **YES, one, and it is pre-window**: **Weaver, Krafka, Lynch & Koch, *Optical Properties of Metals* Pt. II, Physik Daten (Fachinformationszentrum, 1981)** — electropolished (110) Au, **T = 4.2 K**, KK on reflectance, **0.1–4 eV**. Identified as cryogenic *only* by the in-window Olmon 2012. | Quantified only as ε₂(4.2 K) ≈ **0.5 ×** ε₂(295 K, template-stripped) in the intraband region (Olmon 2012). See §3.4 for the provenance caveat this raises about a file already in this repo. |
| **Nb** | **NO** full-spectrum set. Only narrow-band THz σ(ω) below T_c (Mattis-Bardeen fits, ~0.1–2 THz) — 4–5 decades too narrow for a Lifshitz integral. | Bimonte 2019 uses room-T Drude + γ/RRR. |
| **Ta** | **NO.** `tantalum AND "optical constants"` = 0 on arXiv; every OpenAlex hit is Ta₂O₅ or TaC. One 2026 bronze-OA THz ultra-thin-film paper. | as Nb |
| **V** | **NO.** The entire "vanadium optical constants" literature is **VO₂/V₂O₅** metal-insulator-transition work, not V metal. | as Nb |
| **NbTiN** (bonus) | **Partially**: Norte et al. 2018 ellipsometry at **16 K**, 1.89e11–1.13e16 rad/s, fitted to a 4-oscillator Lorentz-Drude model — but **"the values of the corresponding parameters were not reported explicitly"** (Bimonte 2019). Unextractable. | Ω = 5.33 eV/ħ, γ(16 K) = 0.415 eV/ħ (RRR = 1.12) |

### 3.3 What the 2010–2026 window *does* contain (and it is the answer)

Since no cryogenic ε tables exist, the field answered the question directly,
by building Casimir cavities and cooling them:

- **Bimonte, "Casimir effect between superconductors", PRA 99, 052507 (2019)
  / arXiv:1902.09136** (green OA). Mattis-Bardeen ε for the superconductor,
  Drude + γ₀/RRR for the normal metal. Results: Al–Al at 100 nm,
  **ΔP/|P(T_c)| < 7e-6**; Au–NbTiN at 100 nm, T = 0.5 T_c,
  **ΔP/|P(T_c)| = 8e-5** (ΔP = −0.42 mPa). The two-fluid model gives
  −265 mPa = 5.1 % for the same cavity, i.e. it **overestimates by >500×**.
  Explicit mechanism, quoted: *"the transition modifies significantly the
  optical properties of a superconductor only for frequencies of the order of
  k_B T_c/ℏ … [which] represents only a very small fraction of the spectrum of
  frequencies that contribute to the Casimir interaction … up to ω_c = c/a,
  which for typical submicron separations is tens of thousands times larger."*
  **At 0.7 nm that ratio is not "tens of thousands" but ~10⁵–10⁶.**
- **Norte et al., PRL 121, 030405 (2018)** (bronze OA). Two 18 nm Al films,
  on-chip; **null result** across T_c. Bimonte shows the expected effect was
  **>250× below their sensitivity** — the null is a confirmation, not a miss.
- **arXiv:2504.10579 (2025)**, NbTiN (T_c ≈ 14.2 K) at a **190 nm** gap:
  ΔP = **−0.65 ± 0.07 mPa**, ΔF = −0.33 ± 0.04 nN. Against |P| ~ O(0.5 Pa)
  that is ~1e-3 fractional ≈ **5e-4 orders** — and the authors flag it as
  larger than BCS predicts and not understood. Even taking this anomaly at
  face value and *not* discounting it for separation, it is 100× under the
  Q-68 gate.
- **Castillo-Garza et al., PRB 85, 035426 (2012)**, Au–Au and Au–Si at low
  temperature, 100–400 nm: cooling is used as a **noise/parasitics** tool.
- Zollner et al., *Adv. Opt. Technol.* **11**, 89 (2022), hybrid OA — the
  in-window review of variable-temperature ellipsometry, 10–700 K. Its metal
  content does not include Au/Ir/Nb/Ta/V.
- PRB **96**, 115154 (2017), Au/Ag/Cu finite-T ε — the closest thing to a
  first-principles cryogenic ε, but the measurements run **300–700 K**
  (upward). The entire 2010–2026 T-dependent-metal-ε literature goes **up**
  in temperature (plasmonics/photothermal driven), not down.

### 3.4 Unplanned finding — a provenance caveat on a file already in this repo

Olmon 2012, footnote 18, verbatim:

> *"Note that Ordal tabulates data from Weaver et al., but significantly
> abbreviates it, and neglects to mention the measurement temperature of
> T = 4.2 K."*

`data/materials/au/ordal-1987-au.txt` (Ordal et al., Appl. Opt. **26**, 744
(1987), 52 rows, 0.00434–1.859 eV) is therefore **partly a transcription of
Weaver's 4.2 K data with the temperature stripped**.

**Impact on the record: none, and it was checked, not assumed.**
`scripts/t1_au_eps_ixi.py` uses `ordal-1987-au.txt` **only** in gate V1 (the
far-IR Drude closure check, restricted to E < 0.06 eV); `build()` assembles
the spine from Olmon-TS / Hagemann / Henke and never touches the Ordal file.
So the corrected-Au reference is not contaminated. Recorded here because a
future audit that promotes Ordal to a spine would silently mix a 4.2 K branch
into a 300 K assembly — and, per §4, would then find the difference is
~1e-3 orders anyway. Suggested one-line addition to
`data/materials/au/_index.md`; not made here (that index is a frozen-adjacent
pointer file and this session did not own it).

## §4 The Lifshitz numbers

`scripts/t1_q68_cryogenic_eps.py`, artifact `data/artifacts/q68/floor.json`.
Baselines at s = 0.7 nm (repo models of record, T = 0):

    Au  E/A = -1.140612e-02 J/m²      Ir  E/A = -2.777502e-02 J/m²

`--check`: **12/12 gates PASS** (~2 s). P0 baseline ≡ `lifshitz_ref` (0 dev);
P1 the committed Q-9 Ir pin 4.129e-4 J/m² @ 5 nm (ratio 1.00006);
P2 ε → 1e10 reproduces the PEC formula (0.99976); P3 bracket ordering;
P4 γ=0 ≡ plasma to 1e-13; P5 freeze-out never shallows; P6 the same lever is
4.6× larger at 1 µm (so 0.7 nm smallness is physics, not a dead code path);
P7 F3 — all energies finite and negative.

### 4.1 M1 — relaxation freeze-out, s = 0.7 nm

| case | Au Δ(orders) | Ir Δ(orders) |
|---|---|---|
| RRR = 2.62 (Padalka's measured 295→82 K) | +1.012e-03 | +1.004e-03 |
| RRR = 3 | +1.091e-03 | +1.084e-03 |
| RRR = 10 | +1.474e-03 | +1.478e-03 |
| RRR = 100 | +1.622e-03 | +1.632e-03 |
| RRR = 1000 | +1.637e-03 | +1.647e-03 |
| **γ = 0 — T=0 two-fluid / plasma CEILING** | **+1.639e-03** | **+1.649e-03** |

The ladder **saturates by RRR ≈ 100**: the residual +2e-6 orders between
RRR = 1000 and γ = 0 is the entire remaining headroom in this channel, for
any material, forever. The reason is elementary — at 0.7 nm the Lifshitz
integrand is dominated by ξ ~ c/2s = 2.1e17 rad/s, where
ε(iξ) = 1 + ω_p²/(ξ(ξ+γ)) differs from its γ → 0 value by γ/ξ ≈ 2.5e-4 (Au).
γ is a low-frequency parameter and 0.7 nm is a high-frequency problem.

### 4.2 M2 — lattice contraction, s = 0.7 nm

| case | Au | Ir |
|---|---|---|
| ω_p × (1 + 1.5·ΔL/L), physical (ΔL/L = 3.2e-3 / 1.4e-3) | +2.069e-03 | +2.106e-04 |
| ω_p × 1.05 (**5×-generous**, `role: generosity`) | +2.108e-02 | +5.047e-03 |
| **γ = 0 AND contracted ω_p (max physical)** | **+3.700e-03** | **+1.861e-03** |

M2 is the *larger* of the two Au channels and it is the one the Casimir
literature routinely neglects. It is also the one with the loosest input
(the ΔL/L values are cryogenic-materials-handbook class, ±20 %), which is
why the 5×-exaggerated row is carried: **even a 5× error in the contraction
leaves the gate un-fired.**

### 4.3 M3 — the model-free bracket (any ε change below ξ_s)

s = 0.7 nm. `PEC` = ε → perfect reflector below ξ_s (upper limb),
`VAC` = r → 0 (lower limb). Any real ε modification lies strictly inside.

| cut (2Δ(0) = 3.52 k_B T_c) | eV | Au PEC / VAC | Ir PEC / VAC | role |
|---|---|---|---|---|
| Al (T_c 1.20 K) | 3.640e-04 | +2.90e-05 / −2.90e-05 | +1.19e-05 / −1.19e-05 | physical |
| Ta (T_c 4.47 K) | 1.356e-03 | +1.22e-04 / −1.22e-04 | +5.01e-05 / −5.01e-05 | physical |
| V (T_c 5.40 K) | 1.638e-03 | +1.48e-04 / −1.48e-04 | +6.08e-05 / −6.08e-05 | physical |
| **Nb (T_c 9.25 K)** | 2.806e-03 | **+2.62e-04** / −2.62e-04 | **+1.08e-04** / −1.08e-04 | physical |
| NbTiN (T_c 14.2 K) | 4.307e-03 | +4.01e-04 / −4.01e-04 | +1.65e-04 / −1.65e-04 | physical |
| 10 × Nb 2Δ (granted free) | 2.806e-02 | +2.69e-03 / −2.70e-03 | +1.11e-03 / −1.11e-03 | generosity |
| 1 eV = 11 600 K | 1.0 | +8.73e-02 / −1.04e-01 | +3.79e-02 / −3.97e-02 | **control** |
| 10 eV | 10.0 | +6.46e-01 / −1.20e+00 | +3.42e-01 / −3.91e-01 | **control** |

The two control rows are the point of the table: the bracket **is** capable of
producing >0.05 orders — it just needs a cutoff 300–3000× above any BCS gap
in the periodic table to do it. That is the quantitative content of Bimonte's
"only a very small fraction of the spectrum".

Consistency check against the literature: Bimonte's Au–NbTiN
ΔP/|P| = 8e-5 at 100 nm = **3.5e-5 orders**; our NbTiN *upper limb* at 0.7 nm
is **+4.0e-04 orders (Au)** — an order of magnitude larger, as an upper bound
should be, and pointing the same way (superconductors reflect better; the
floor gets very slightly deeper).

### 4.4 Separation dependence (context, NOT gated)

At s = 5 nm the same levers give: Au γ=0 **+1.755e-03**, Ir γ=0
**+2.224e-03**, Au max-physical **+3.642e-03**, Ir max-physical
**+2.429e-03**. The lever grows slowly with s (gate P6: at 1 µm the Au γ=0
lever is +7.48e-03, still 6.7× under the gate) — consistent with ξ_c = c/2s
sliding down towards γ. **The T1 floor path runs the wrong way for this
lever**: everything T1 does pushes s *down*, which pushes ξ_c *up*, which
makes cryogenic ε matter *less*.

### 4.5 The other temperature channel — Matsubara, s = 0.7 nm

Cooling 300 K → 4 K in the Matsubara sum (ε held fixed):

| T | Au Δ vs 300 K | Ir Δ vs 300 K |
|---|---|---|
| 300 K | 0 | 0 |
| 77 K | +4.87e-07 | −1.15e-06 |
| 20 K | +5.61e-07 | −1.22e-06 |
| 4 K | **+5.67e-07** | **−1.23e-06** |

Sign-split between the two materials, magnitude ~1e-6 orders — reproducing
the 2026-08-26 finite-temperature result (the sign flip is the TM-vs-TE
Euler–Maclaurin competition documented there). **Three orders of magnitude
below even the ε channel, and four below the smallest systematic already
carried on the record (±0.11 orders reflection plane).**

### 4.6 Ranked, gated result

    +2.1077e-02  generosity  Au: ω_p × 1.05 (5×-generous contraction)
    +5.0469e-03  generosity  Ir: ω_p × 1.05
    +3.7001e-03  PHYSICAL    Au: γ = 0 AND contracted ω_p   <-- max physical
    +2.6868e-03  generosity  Au: PEC below 10× Nb 2Δ
    +2.0694e-03  PHYSICAL    Au: ω_p contraction alone
    +1.8614e-03  PHYSICAL    Ir: γ = 0 AND contracted ω_p
    +1.6488e-03  PHYSICAL    Ir: γ = 0 (two-fluid/plasma ceiling)
    ...
    +4.0e-04     PHYSICAL    Au: PEC below NbTiN 2Δ
    +5.7e-07     PHYSICAL    Au: Matsubara 300 K → 4 K

    MAX PHYSICAL          = +3.7001e-03 orders
    MAX incl. generosity  = +2.1077e-02 orders
    GATE (+0.05, s=0.7nm) = FIRES

## §5 Gate verdict

**The gate FIRES.** Max enhancement across all materials at s = 0.7 nm is
**+0.0037 orders** (physical) / **+0.021 orders** (including a deliberately
5×-exaggerated input), against a threshold of **+0.05**.

**Cryogenic operation is COST-ONLY.** It buys nothing in energy density. What
it *does* buy is real but belongs on the practicality ledger, not the physics
ledger: lower thermal/Johnson noise and drift (which is why every precision
Casimir group that cools does so — Castillo-Garza 2012), cryopumped surface
cleanliness, and reduced thermal expansion mismatch at 0.7 nm gaps. Those are
metrology and fabrication arguments, and they come with a cryostat.

**Nothing is flagged for Lifshitz-level design or SCUFF follow-up.** No
candidate exceeded +0.05 orders; per the brief, no SCUFF run was made and
none is warranted. The certified record (central 12.64 / buildable 15.24) is
**untouched**; no frozen document was edited.

**Recommended dispositions:**

- **Ir cryogenic ε — CLOSED, not "watch".** Unlike P3a's Ir ε₂ band question
  (which is a live data-watch because new room-T measurements keep landing),
  this one is closed *by the physics*, not by the absence of data: even if a
  perfect 4 K Ir ellipsometry dataset appeared tomorrow, §4.1/§4.3 bound what
  it could do to ≤ +0.002 orders. Re-open only if someone reports a
  **≥ 1 eV-scale** change in ε on cooling, which would be new physics.
- **Nb/Ta/V — do not add to the palette on cryogenic grounds.** If they are
  ever wanted, it must be on their *room-temperature* ε (an ordinary
  material-screen question, and one nobody has data for either: no
  Lifshitz-usable Ta or V metal ε set surfaced in this audit). That is a
  separate, non-cryogenic question and is **not** opened here.
- **Standing action (2nd time of asking, after P3a): get a free ADS API
  token.** Two of three planned modalities in this audit degraded (ADS 401,
  OpenAlex fuzzy-vs-boolean); the audit survived on arXiv + a corrected
  OpenAlex + Unpaywall + WebSearch, but the margin was thinner than it should
  have been.

## §6 Firewall

- **F1 (vacuum energy extraction)** — not engaged. Every quantity here is a
  static, equilibrium free energy per unit area of a passive two-plate
  cavity. No cycle, no work extraction, no cooling loop is proposed or
  implied. A cavity whose Casimir energy is 0.4 % deeper at 4 K than at 300 K
  is not a source; assembling it at 300 K and cooling it costs vastly more
  than 0.4 % of |E|.
- **F2 (reactionless thrust)** — not engaged. No momentum quantity computed.
- **F3 (QI-violating results)** — **exercised as designed.** Gate P7 asserts
  every computed E is finite and strictly negative (ordinary Casimir
  attraction). No sampling function, no time-averaged energy density, no
  Ford–Roman quantity is evaluated anywhere in this work, so no QI claim is
  made and none could be. Had any modification produced |E| growing without
  bound (e.g. the ε → ∞ limb without the exponential cutoff), that would have
  been read as a bug in the override, not a result. It did not: the PEC limb
  converges to the finite ideal-mirror value (gate P2, 0.99976 × the PEC
  formula).
- **F4 ("portal by <year>")** — not engaged. This report closes a lever; it
  makes no schedule claim. For scale: the max enhancement found, +0.0037
  orders, is **0.012 %** of the 30-order portal (T1) mission gap and
  **0.025 %** of the 15-order ship gap.

## §7 Reproduction

    source .venv/bin/activate
    python scripts/t1_q68_cryogenic_eps.py --check              # 12 gates, ~2 s
    python scripts/t1_q68_cryogenic_eps.py --all \
        --json data/artifacts/q68/floor.json                    # ~5 min
    python scripts/q68_lit_arxiv.py    --json data/artifacts/q68/arxiv_queries.json
    python scripts/q68_lit_openalex.py --json data/artifacts/q68/openalex_queries.json

CPU-only, no Docker, no SCUFF. Total wall ~6 min compute + ~15 min network.

## §8 References

- G. Bimonte, *On the Casimir effect between superconductors*, **PRA 99**,
  052507 (2019); arXiv:1902.09136 — green OA. Mattis-Bardeen Casimir,
  ΔP/|P| = 7e-6 (Al–Al) and 8e-5 (Au–NbTiN) at 100 nm; two-fluid overestimates
  by >500×; γ = γ₀/RRR convention.
- R. A. Norte *et al.*, *Platform for Measurements of the Casimir Force
  between Two Superconductors*, **PRL 121**, 030405 (2018) — bronze OA. Null
  result across T_c; NbTiN ellipsometry at 16 K (fit parameters unpublished).
- arXiv:2504.10579 (2025), *Measuring Casimir Force Across a Superconducting
  Transition*; arXiv:2501.13759 (2025), *Measurement of the Casimir force
  between superconductors*. ΔP = −0.65 ± 0.07 mPa at 190 nm, NbTiN
  T_c ≈ 14.2 K.
- R. L. Olmon *et al.*, *Optical dielectric function of gold*, **PRB 86**,
  235147 (2012) — green OA. Identifies Weaver 1981 as T = 4.2 K; ε₂(4.2 K)
  ≈ ½ ε₂(295 K, TS); γ_ep 1.94e13 → 0.74e13 s⁻¹ (295 → 82 K, after Padalka &
  Shklyarevskii 1961); footnote 18 on Ordal's untemperatured transcription.
- J. H. Weaver, C. Krafka, D. W. Lynch, E. E. Koch, *Optical Properties of
  Metals, Pt. II*, Physik Daten, Fachinformationszentrum (1981) — the only
  T = 4.2 K ε dataset for any Q-68 material. Au (110) electropolished,
  0.1–4 eV.
- M. A. Ordal *et al.*, **Appl. Opt. 26**, 744 (1987) / **24**, 4493 (1985) —
  closed; the 1987 Au table is in-repo as `data/materials/au/ordal-1987-au.txt`.
- **PRB 96**, 115154 (2017), *Role of electron-phonon coupling in
  finite-temperature dielectric functions of Au, Ag, and Cu* — the M1/M2
  decomposition used here; measurements 300–700 K.
- S. Zollner *et al.*, *Spectroscopic ellipsometry from 10 to 700 K*,
  **Adv. Opt. Technol. 11**, 89 (2022), DOI 10.1515/aot-2022-0016 — hybrid OA.
- R. Castillo-Garza *et al.*, *Casimir force measurements in Au-Au and Au-Si
  cavities at low temperature*, **PRB 85**, 035426 (2012).
- In-repo: `data/research/agent_reports/theorist/2026-08-26-finite-temp-lifshitz.md`
  (the Matsubara channel); `2026-08-29-p3a-ir-eps2-scan.md` (literature_miner —
  the Ir room-T empty set this audit extends to cryogenics); `scripts/lifshitz_ref.py`.
