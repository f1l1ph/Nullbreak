# Q-70 — Oxide/nitride passivation layers on Ir: literature audit + Lifshitz pricing

**Date** 2026-08-29 · **Track** T1 · **Author** theorist (Opus) · **CPU-only, no Docker**
**Script** `scripts/t1_q70_oxide_passivation.py` (`--check` 18 pins PASS ~50 s; `--all` ~4 min)
**Lit scripts** `scripts/q70_lit_arxiv.py`, `scripts/q70_lit_openalex.py`
**Artifacts** `data/artifacts/q70/{oxide_passivation,arxiv_queries,openalex_queries}.json`
**Record path** `t1_floor_volumetric` two-sided multilayer TMM — the exact N8/Q-37 machinery

---

## 1. Verdict

**GATE FIRES (pre-registered: FIRES on < +0.05 orders over bare Ir at
s = 0.7 nm). The lever is closed, and it is closed with the expected sign:
every passivation arm is strongly NEGATIVE.**

- Best arm inside the task's 1–3 nm range: **IrO₂ 1 nm, −0.4927 orders**.
- Best arm overall: IrO₂ at native-monolayer scale 0.3 nm (below the task
  range, included for realism): **−0.2198 orders**.
- The 1–3 nm family spans **−0.49 to −1.19 orders** across all four
  materials.
- **Model-free family ceiling**: a 1 nm coat of *Ir itself* — the supremum
  over every passive coating with ε(iξ) ≤ ε_Ir(iξ) pointwise (pin P7
  verifies all four oxides and both generous bracket endpoints satisfy
  this) — still loses **−0.2816 orders** (3 nm: −0.6192), because the
  record's t\* already prices the last nm of period by construction
  (du/dt < 0 above t\*). So the verdict does not hinge on any oxide's ε
  parameters: **no coat of any thickness ≥ the task's 1 nm can clear the
  gate even in principle.**

Central **12.636 / buildable 15.24 untouched**. This is the coating-geometry
complement of Q-57 (which closed oxide *mixed into* the film): the oxide
*on top of* the film is now also physics-closed.

---

## 2. Literature audit (2015–2026)

### 2.1 Method

Q-68 tooling reused as q70 variants. arXiv API: `max_results=1`, ≥ 8 s
spacing (`max_results=0` → HTTP 500; retry storm → HTTP 429 IP block — the
Q-68 lesson; a 500 is NOT a zero). OpenAlex: strict boolean via
`filter=title_and_abstract.search:` only (plain `search=` is
relevance-fuzzy), ≤ 3 conjuncts, window 2015–2026. Every zero is paired
with a green control sharing its conjuncts. OA status read off OpenAlex
(login wall ≠ paywall, repo policy).

*Tooling incident, logged:* OpenAlex began returning 429 mid-battery at
1.2 s spacing and the block was **persistent**: three staged retries
(75 s cool-down / 30 s spacing; 300 s / 30 s; 900 s / 45 s, with and
without the `mailto` polite pool) all 429'd — an IP-scale block, not a
pacing problem. The last 7 OpenAlex rows (HFO-4, TIO-1..3, X-1..3) were
therefore filled from **Semantic Scholar bulk search** (boolean
title+abstract, own green control `Casimir` = 5620, artifact
`data/artifacts/q70/s2_fallback_queries.json`) — marked ⁽ˢ²⁾ below. The
arXiv battery also collected 429 backoffs — partly self-inflicted by two
direct `export.arxiv.org` curl calls I made mid-battery for an unrelated
lookup. **Do not touch an API ad hoc while a battery runs on it from the
same box.** arXiv: 38/38 integer counts (one post-battery re-query).

### 2.2 Query matrix — arXiv (window 2015–2026 unless "all-time")

| label | query | hits |
|---|---|---|
| CTRL | all:Casimir | 2587 |
| CTRL | all:"optical constants" | 216 |
| CTRL | all:iridium | 223 |
| CTRL | all:"iridium oxide" (all-time) | 60 |
| CTRL | all:Al2O3 | 475 |
| CTRL | all:HfO2 | 195 |
| CTRL | all:TiO2 AND optical | 145 |
| CTRL | all:"atomic layer deposition" | 322 |
| CTRL | all:nitride | 4647 |
| CTRL | all:Hamaker | 110 |
| OX-1 | oxide AND Casimir AND "thin film" | 0 |
| OX-2 | oxide AND Casimir AND coating | 1 |
| OX-3 | nitride AND Casimir | 7 |
| OX-4 | Casimir AND passivation | 15 |
| OX-5 | Casimir AND overlayer | 1 |
| OX-6 | Hamaker AND oxide AND "thin film" | 1 |
| IRO-1 | "iridium oxide" AND "optical constants" (all-time) | 0 |
| IRO-2 | "iridium oxide" AND "dielectric function" (all-time) | 0 |
| IRO-3 | "iridium oxide" AND ellipsometry (all-time) | 0 |
| IRO-4 | "iridium oxide" AND Casimir (all-time) | 0 |
| IRO-5 | IrO2 AND "optical conductivity" (all-time) | 1 |
| IRN-1 | "iridium nitride" (all-time) | 0 |
| IRN-2 | IrN AND nitride (all-time) | 1 |
| IRN-3 | iridium AND nitride AND optical (all-time) | 0 |
| ALO-1 | Al2O3 AND Casimir | 0 |
| ALO-2 | alumina AND Casimir | 1 |
| ALO-3 | Al2O3 AND Hamaker | 0 |
| ALO-4 | Al2O3 AND "dielectric function" AND ellipsometry | 1 |
| HFO-1 | HfO2 AND Casimir | 0 |
| HFO-2 | HfO2 AND "optical constants" | 1 |
| HFO-3 | hafnia AND ellipsometry | 1 |
| HFO-4 | HfO2 AND Hamaker | 0 |
| TIO-1 | TiO2 AND Casimir | 0 |
| TIO-2 | "titanium dioxide" AND Casimir | 0 |
| TIO-3 | TiO2 AND Hamaker | 0 |
| XM-1 | oxide AND metal AND Casimir | 3 |
| XM-2 | "native oxide" AND Casimir | 0 |
| XM-3 | "oxide layer" AND Casimir | 1 |

(IRO-3 hit a 429 mid-battery and was re-queried post-battery: 0. All 38
rows carry integer counts in `data/artifacts/q70/arxiv_queries.json`.)

### 2.3 Query matrix — OpenAlex (title+abstract boolean, 2015–2026)

| label | query | hits | note |
|---|---|---|---|
| CTRL-1 | Casimir | 12476 | green |
| CTRL-2 | "optical constants" | 5285 | green |
| CTRL-3 | "iridium oxide" | 1904 | green |
| CTRL-4 | "atomic layer deposition" AND iridium | 107 | green |
| CTRL-5 | Casimir AND "thin film" | 69 | green |
| IRO-1 | "iridium oxide" AND "optical constants" | 1 | spin-coated IrOx, vis-range SE |
| IRO-2 | "iridium oxide" AND "dielectric function" | 0 | |
| IRO-3 | "iridium oxide" AND ellipsometry | 6 | electrocatalyst films, vis/NIR only |
| IRO-4 | "iridium oxide" AND Casimir | 0 | |
| IRO-5 | "iridium oxide" AND "refractive index" | 1 | |
| IRN-1 | "iridium nitride" | 5 | molecular Ir≡N complexes + IrN₄/IrN₇ HP-DFT |
| IRN-2 | iridium AND nitride AND synthesis | 30 | none = Ir–N thin film |
| IRN-3 | IrN2 AND "high pressure" | 3 | HP synthesis/DFT only |
| OX-1 | Casimir AND oxide AND coating | 1 | off-topic |
| OX-2 | Casimir AND oxide AND "thin film" | 6 | GST phase-change (2025) closest |
| OX-3 | Casimir AND passivation | 148 | Casimir-the-name noise dominates |
| OX-4 | Casimir AND "native oxide" | 1 | off-topic |
| OX-5 | Casimir AND nitride | 31 | hBN/hyperbolic; none oxide-on-metal |
| ALO-1 | Casimir AND Al2O3 | 3 | force *between* bulk media, not coats |
| ALO-2 | Casimir AND alumina | 6 | |
| ALO-3 | Al2O3 AND "dielectric function" AND "imaginary frequency" | 0 | |
| ALO-4 | alumina AND Hamaker | 12 | colloid science |
| HFO-1 | Casimir AND HfO2 | 0 | |
| HFO-2 | Casimir AND "hafnium oxide" | 0 | |
| HFO-3 | HfO2 AND "optical constants" | 26 | real-axis n,k only |
| HFO-4 | HfO2 + ellipsometry + "dielectric function" ⁽ˢ²⁾ | 4 | all real-axis SE (Tauc/Cody-Lorentz films) |
| TIO-1 | Casimir + TiO2 ⁽ˢ²⁾ | 1 | nanosheet-in-liquid repulsion, not a coat |
| TIO-2 | Casimir + "titanium dioxide" ⁽ˢ²⁾ | 0 | |
| TIO-3 | TiO2 + Hamaker ⁽ˢ²⁾ | 11 | colloid science |
| X-1 | "imaginary frequency" + "dielectric function" + Casimir ⁽ˢ²⁾ | 0 | |
| X-2 | Lifshitz + oxide + metal ⁽ˢ²⁾ | 42 | S2 fuzzy on "Lifshitz" (LSMO/Lifshitz-point noise); top hits inspected, none on point |
| X-3 | Casimir + multilayer + coating ⁽ˢ²⁾ | 2 | SiC-Si/C vs Ru; TI multilayers — neither a coat-on-metal |

⁽ˢ²⁾ Semantic Scholar bulk-search fallback (OpenAlex IP-blocked, see §2.1);
counts in `data/artifacts/q70/s2_fallback_queries.json` with titles.

### 2.4 Audit findings

1. **No published Casimir study of an oxide/nitride passivation coat on a
   metal at sub-10 nm gaps exists.** All OX/XM/ALO/HFO/TIO Casimir
   crossings are 0–7 hits (arXiv) / ≤31 (OpenAlex, apart from the
   Casimir-name-noise row OX-3 = 148, inspected), and every hit was
   title-inspected (`data/artifacts/q70/arxiv_hit_titles.json`): they are
   Casimir-Polder atom diffraction off hBN gratings, active-matter
   "Casimir-name" noise, or forces between *bulk* oxide bodies. Nearest
   neighbours, none on point: arXiv:2207.02305 (switchable Casimir with
   transparent conductive *oxide plates*, not coats on a metal),
   arXiv:1807.07271 / 1705.03223 (the ITO free-carrier puzzle), and the
   2025 GST phase-change film work (OpenAlex OX-2) at ≥ 20 nm gaps.
2. **IrO₂**: the only ε(iξ)-usable dataset remains **Kim et al.,
   arXiv:cond-mat/0607027** (reflectivity 3.7 meV–20 eV + KK +
   Drude–Lorentz) — already in the repo since Q-57, pins P2/P3. The
   2015–2026 window adds only visible-range spectroscopic ellipsometry on
   electrocatalytic IrOx (IRO-3 hits: in-operando/porosity studies) —
   band too narrow for the 1–35 eV source band, and hydrous IrOx phases
   besides.
3. **Al₂O₃/TiO₂**: canonical Ninham–Parsegian ε(iξ) representations exist
   (Bergström 1997; refined self-consistent tabulations in Gudarzi &
   Aboutalebi, Sci. Adv. 7, eabg2272 (2021), 55 materials incl. Al₂O₃ and
   TiO₂ — gold OA, but full-text mirrors are CAPTCHA/403-walled from this
   box; parameters below verified through a secondary quotation instead).
4. **HfO₂**: plenty of real-axis n,k (26 hits) — **no published ε(iξ) or
   oscillator table for Lifshitz use found**. Constructed here (§3) with
   brackets; flagged for future characterization *only if* a coat could
   ever matter, which §4 rules out.
5. **Ir–N: no data found, and no material.** All "iridium nitride" hits
   are molecular Ir≡N complexes, or IrN₂/IrN₄/IrN₇ high-pressure
   synthesis/DFT (IrN₂ at ~47 GPa; Young et al., PRL 96, 155501 (2006)
   class). No ambient-stable Ir-nitride thin film exists, hence no ε and
   no arm — and the task's F3 rider (thermodynamically-stable surface
   layers only) excludes it anyway. Flagged as a non-candidate, not a
   data gap.

---

## 3. ε(iξ) models (three provenance grades, all pinned)

| material | grade | source | model |
|---|---|---|---|
| IrO₂ | **measured** | Kim cond-mat/0607027 Table I via Q-57 `eps_ox` (imported, not re-typed) | Drude–Lorentz, 7 osc + Drude + W_∞ lump |
| Al₂O₃ | **canonical N-P** | Bergström, Adv. Colloid Interface Sci. 70, 125 (1997); numbers verified via OSTI 756099 Table 2 | C_IR 7.03 @ 1.0e14 rad/s; C_UV 2.072 @ 2.0e16 rad/s. Internal checks: 1+C_UV = n² (1.753²), 1+C_UV+C_IR = ε₀ = 10.1 — both pinned (P3b) |
| TiO₂ | **constructed** | anchors: n̄ ≈ 2.7 (DeVore, JOSA 41, 416 (1951)); ε₀ ≈ 114 avg (Parker, PR 124, 1719 (1961)); ω_UV = WD E₀ = 5.24 eV (Wemple–DiDomenico, PRB 3, 1338 (1971)) | C_UV = n²−1 = 6.2; ω_UV bracketed [3.6, 6.6] eV, both endpoints priced |
| HfO₂ | **constructed** | film ellipsometry anchors: n ≈ 2.0 @ 633 nm, ε₀ ≈ 17, gap 5.7 eV / VUV absorption 7–9.5 eV | C_UV = 3.0; ω_UV = 7.5 eV bracketed [5.7, 9.5] eV, both priced |

Constructed models are the same documented-gap-filling class as Q-57's
IrO₂ Drude. Their known bias: two-oscillator N-P carries no strength above
~10 eV, understating ε in the upper source band — that pushes those arms
*down*, and is exactly why the ε-independent ceiling arm (§4) carries the
verdict, not the constructed ε.

ε(iξ) at band frequencies (all coats ≤ Ir pointwise, pin P7, incl. the
generous bracket endpoints):

| ξ [eV] | Ir | IrO₂ | Al₂O₃ | HfO₂ | TiO₂ |
|---|---|---|---|---|---|
| 1.0 | 101.8 | 18.5 | 3.09 | 3.97 | 7.44 |
| 7.6 | 6.56 | 3.71 | 2.56 | 2.48 | 3.01 |
| 31.2 | 1.77 | 1.41 | 1.31 | 1.16 | 1.17 |

---

## 4. Method and results

**Geometry**: the record cell [Ir(t\*=0.5203 nm) | vac(0.7 nm)]_∞ with a
coat of thickness t_ox on *each* film face; vacuum gap held at the 0.7 nm
granularity floor (Q-51/Q-69 convention), so period = s + t\* + 2t_ox.
**Machinery**: `lifshitz_twosided_gap` — the record path's own two-sided
multilayer transfer-matrix code (the family covered by
`foundry/tests/test_multilayer.py`; the brief's preferred option — no
series/parallel mixing rule anywhere). The coat's ε(iξ) enters directly.
Validation pins: P0 record reproduction to 1.8e-8; P1 transparent coat ==
bare stack at s+2t_ox (4.8e-5); P2 ε_Ir coat == thicker bare film,
**exact to 0.0e0** (zero-contrast interfaces are exact in the TMM).

**Results** (u/u0 in the floor's volumetric currency; E/E0 = same-gap
energy ratio, separating the reflectivity channel from period dilution;
baseline = local uncorrected u0 = 1.5944e7 J/m³, Q-51/Q-69 convention):

| arm | E/E0 | u/u0 | Δ orders |
|---|---|---|---|
| IrO₂ 0.3 nm (native-ML scale, sub-range) | 0.899 | 0.603 | **−0.220** |
| IrO₂ 1 nm | 0.849 | 0.322 | **−0.493** |
| IrO₂ 2 nm | 0.837 | 0.196 | −0.708 |
| IrO₂ 3 nm | 0.835 | 0.141 | −0.850 |
| Al₂O₃ 1 nm | 0.481 | 0.182 | −0.739 |
| Al₂O₃ 3 nm | 0.423 | 0.072 | −1.146 |
| HfO₂ 1 nm | 0.437 | 0.166 | −0.781 |
| HfO₂ 3 nm | 0.379 | 0.064 | −1.194 |
| TiO₂ 1 nm | 0.592 | 0.224 | −0.649 |
| TiO₂ 3 nm | 0.553 | 0.094 | −1.029 |
| TiO₂ ω_UV bracket @ 1 nm | 0.44–0.72 | 0.17–0.27 | −0.78…−0.57 |
| HfO₂ ω_UV bracket @ 1 nm | 0.35–0.53 | 0.13–0.20 | −0.87…−0.70 |
| **CEILING Ir-coat 1 nm** | 1.380 | 0.523 | **−0.282** |
| **CEILING Ir-coat 3 nm** | 1.422 | 0.240 | **−0.619** |

**Mechanism, decomposed.** Two channels, both negative for a dielectric:

1. *Reflectivity softening* (E/E0 < 1 at the SAME gap): a dielectric coat
   replaces the strongest available surface response with a weaker one —
   Al₂O₃ costs 52 % of the same-gap energy at 1 nm. Only the Ir "coat"
   deepens the same-gap energy (E/E0 = 1.38) — more metal is better optics.
2. *Period dilution* (the dominant channel): 2 t_ox of period against a
   1.22 nm cell is a factor 2.6 (1 nm) to 5.9 (3 nm) straight off u. Even
   the Ir ceiling loses to it, because t\* is *defined* as the point where
   the last nm of metal exactly pays for its period — anything past it,
   metal included, is net-negative.

**Why the closure is family-wide, not four-material:** pin P7 shows every
coat model (and every generous bracket endpoint) satisfies
ε_coat(iξ) ≤ ε_Ir(iξ) pointwise on [1e13, 1e19] rad/s; |E| is monotone in
layer ε on every row computed (empirical, Q-57 P8 precedent — the material
arms all sit below the same-thickness Ir arm, 19/19 rows); and the Ir arm
itself is t\*-suboptimal *by construction*. That chain prices **every
thermodynamically-stable oxide/nitride passivation layer at once** — the
Q-57 "kill it with a bound, not a ladder" lesson applied to coatings.

Direction audit (F3-style): all 19 arms u ≤ u0 — an |E|-increasing coat
row would have been a bug; none occurred.

---

## 5. Gate

**Pre-registered: FIRES on < +0.05 orders; HOLD on > +0.05.**
Best arm in range: **−0.4927 orders (IrO₂ 1 nm)** → **GATE FIRES.**
No SCUFF design work is warranted. As the brief anticipated, the fire
comes with a *negative* signed delta — reported as such, not as "no
enhancement found."

Uncertainty does not rescue it: the constructed-model brackets move
arms by ≤ 0.11 orders; the model-free ceiling (−0.28 at 1 nm) is
0.33 orders below the gate on its own.

---

## 6. Ledger / scope notes

- **No double-charging**: Q-70 arms are *design* arms (would we add a
  coat? No), not new uncertainty on the record — nothing enters the
  uncertainty ledger. The *involuntary* native-oxidation risk on the
  record's own films is Q-57's band (12.75–12.94, governed by Q-36's
  −0.322 worst case) and is charged there once. The 0.3 nm IrO₂ row here
  (−0.22, coat-on-top geometry) is consistent with, and inside, that
  standing worst case.
- Central 12.636 / buildable 15.24 untouched. No frozen doc edited.
- **F1–F4 clean**: static T = 0 equilibrium Lifshitz throughout; no
  sampling time, no QI quantity anywhere; only thermodynamically-stable
  layers priced (Ir–N excluded on stability + no-data); all energies
  finite and negative.

---

## 7. Reproduce

```
source .venv/bin/activate
python scripts/t1_q70_oxide_passivation.py --check   # 18 pins, ~50 s
python scripts/t1_q70_oxide_passivation.py --all --json
python scripts/q70_lit_arxiv.py --json data/artifacts/q70/arxiv_queries.json     # ~10 min
python scripts/q70_lit_openalex.py --json data/artifacts/q70/openalex_queries.json
```

## 8. References

- Kim, J. Y. *et al.*, *Dielectric constants of Ir, Ru, Pt, and IrO₂:
  contributions from bound charges*, arXiv:cond-mat/0607027 (via Q-57).
- Bergström, L., *Hamaker constants of inorganic materials*, Adv. Colloid
  Interface Sci. **70**, 125 (1997). Al₂O₃ N-P parameters quoted via
  Chinn/OSTI report 756099, Table 2 (source column cites Bergström).
- Gudarzi, M. M. & Aboutalebi, S. H., *Self-consistent dielectric
  functions of materials*, Sci. Adv. **7**, eabg2272 (2021) — the modern
  ε(iξ) tabulation (Al₂O₃ exponent 1.73 noted; full tables unretrievable
  from this box, not load-bearing).
- van Zwol, P. J. & Palasantzas, G., Phys. Rev. A **81**, 062502 (2010) —
  the Casimir-community ε(iξ) fitting methodology.
- DeVore, J. R., JOSA **41**, 416 (1951); Parker, R. A., Phys. Rev.
  **124**, 1719 (1961); Wemple, S. H. & DiDomenico, M., PRB **3**, 1338
  (1971) — TiO₂ anchors.
- Young, A. F. *et al.*, PRL **96**, 155501 (2006) — IrN₂ requires
  ~47 GPa (no ambient Ir-nitride).
- Internal: Q-57 (`2026-08-29-q57-ir-oxidation.md`), Q-51/Q-69 coated-stack
  conventions, N8/Q-37 record path.
