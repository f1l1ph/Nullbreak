---
tags: [literature, film-eps, ir, casimir, t1, n8, systematics, rig, metrology]
type: agent-report
date: 2026-08-28
filename-date: 2026-09-12 (roadmap-assigned; see §0.1)
task: roadmap §9 P3 — literature audit of ultrathin-metal-film dielectric data.
      (1) 2022–2026 measurements of eps for metal films < 2 nm by STEM-EELS,
      valence-EELS, in-situ SE, or XRR/reflectometry-based extraction;
      (2) Ir eps_2 over 10–25 eV, ultrathin AND bulk. Gap analysis + costed
      measurement plan + which single measurement most tightens the T1 band.
inputs: N8 §7.5 (theorist/2026-08-06-floor-volumetric.md); Q-31
        (literature_miner/2026-08-26-ir-percolation-crosscheck.md); Q-36
        (coordinator/2026-08-27-film-eps-gap.md); Ir ultrathin audit
        (literature_miner/2026-09-12-ir-ultrathin-film-audit.md);
        m03-floor-forensics §4.1 (frozen spectral weights); Ir promotion audit
        (literature_miner/2026-08-06-ir-promotion-audit.md, eps model of record)
compute: CPU-only, no Docker, no SCUFF-EM, no solver runs. Literature only.
         No repo number recomputed; no frozen doc edited.
status: delivered
---

# Ultrathin-metal-film ε audit — what exists 2022–2026, and Ir ε₂ at 10–25 eV

## §0 Bottom line up front

**22 records assessed as relevant; 15 are new to the repo record. Neither of
the two gaps closes.**

1. **Metal films < 2 nm with a measured dielectric function: still effectively
   zero, for ANY metal, over the band that carries the T1 floor.** The single
   sub-2 nm PVD-metal optical dataset found anywhere in the 2022–2026 window is
   an Ag series 1–9 nm (Inorganics **10**, 235, 2022) that reports only a
   visible-range refractive index — not a ε₂ over 1–35 eV, and not on a
   palette metal. The one genuinely sub-1 nm continuous-metal materials
   platform that now exists (Nature 2025 vdW-squeezed 2D metals: Bi 6.3 Å,
   Sn 5.8 Å, Pb 7.5 Å, In 8.4 Å, Ga 9.2 Å) reports **no optical constants at
   all**, and its metals are not in our palette.
2. **Ir ε₂ over 10–25 eV rests on measurements from 1967, 1977, 1988 and 2018.
   No new measurement exists in that band in 2022–2026.** One new *model*
   does — Vargas et al. 2022 (`10.21926/rpm.2204019`, CC-BY), an extended
   Drude–Lorentz parameterization of bulk Ir over 0.2–40 eV — but it is a
   re-fit of Weaver's 1970s data, not new data.
3. **Two genuinely new and useful 2026 items were found.**
   - **Saadeh et al., Opt. Express 34, 28239 (2026)**, `10.1364/OE.595748`,
     **gold OA CC-BY** — synchrotron angle-resolved reflectometry optical
     constants for 16 transition metals **including Ir**, with the explicit
     finding that widely used compilations show *"significant scale deviation
     or previously unresolved fine-structure."* Machine-readable via the PTB
     OCDB. **But its band is EUV (peer OCDB entries: Pt 68.9–124 eV,
     Ru 52.2–155 eV), i.e. an order of magnitude above 10–25 eV** — it lands
     where ≤ 4 % of the floor's energy sits. Free to download; worth one
     afternoon as a check on the repo's Ir spine above 50 eV, worth ~nothing
     as a band-tightener.
   - **arXiv:2606.14527 (2026)** — XUV multi-angle reflectivity of **mono- and
     bilayer MoS₂**, 25–90 eV, from which the authors extract a complex optical
     response using a **2D sheet-conductivity model** and only then derive an
     "effective refractive index" by assuming a thickness. Not a metal, but it
     is (a) an existence proof that the measurement class we want is feasible
     at monolayer thickness today, and (b) **independent 2026 experimental
     support for the record's own objection** that a 2.35-ML slab with a
     homogeneous bulk ε is the wrong object.
4. **Which single measurement most tightens the band: unchanged — RIG-Q31-B,
   monochromated low-loss STEM-EELS → KK → ε(ω) 0–50 eV on a PVD-Ir thickness
   series 0.3–2 nm.** It addresses ~0.6 orders of live band width
   (12.65–12.67 vs 12.97–13.23). The Ir 10–25 eV axis, by contrast, is worth
   **~0.015 orders** (12 % of a ±0.13-order band, per the frozen m03
   forensics) — a factor ~40 less. **This audit adds one design change to
   RIG-Q31-B: the deliverable must be a sheet response σ_2D(ω), not only a
   slab-ε fit** (§4.3, per arXiv:2606.14527).
5. **Nothing here moves the number of record.** Central 12.64 unchanged,
   buildable 15.24 untouched, no frozen doc edited, no escalation. F1–F4 clean.

### §0.1 Filename / date note

The roadmap assigned the stem `2026-09-12-`. Today is **2026-08-28**; the
front-matter `date:` is the real work date. Same convention as
`2026-09-12-ir-ultrathin-film-audit.md` (worked 2026-08-27). Collides with no
existing file.

### §0.2 Relation to the audit of one day earlier

`2026-09-12-ir-ultrathin-film-audit.md` (2026-08-27) asked *"does bulk Ir
ε(iξ) survive down to 0.52 nm?"* and answered **no**, on Ir-specific evidence.
This audit is the **material-agnostic and band-specific complement**: it asks
whether *anyone, for any metal*, has measured a sub-2 nm ε in 2022–2026, and
what the Ir ε₂ evidence base at 10–25 eV actually is. It **confirms the
earlier audit's emptiness finding on a wider net** and adds the four items in
§0.3. No conflict with that report; no number of record is touched by either.

### §0.3 New-to-the-record items (the four that matter)

| # | item | why it is new |
|---|---|---|
| 1 | Saadeh 2026, `10.1364/OE.595748` | first modern (2026) synchrotron Ir optical constants; explicitly disputes existing compilations; free machine-readable data |
| 2 | Vargas 2022, `10.21926/rpm.2204019` | published closed-form Drude–Lorentz ε for bulk Ir, 0.2–40 eV — an independent cross-check on our own 4-oscillator ε(iξ) spine, at zero cost |
| 3 | arXiv:2606.14527 (2026) | sheet-conductivity, not slab-ε, is the measured observable at ML thickness — experimental, 2026, independent of us |
| 4 | Inorganics **10**, 235 (2022) | the only sub-2 nm PVD-metal film with any extracted optical constant in the window (Ag, 1–9 nm) — and it shows how little that buys |

---

## §1 Search-parameter log

All searches run 2026-08-28, CPU-only. Where a database supports a date
filter, the window is **2022-01-01 → 2026-12-31** unless stated. For the Ir
10–25 eV axis the window is deliberately **all-time**, because the question
there is "what is the evidence base", not "what is new".

### 1.1 WebSearch (Google-indexed; no engine-side date filter — year tokens are
inside the query string)

| id | exact query string | date scoping |
|---|---|---|
| W1 | `STEM-EELS dielectric function ultrathin metal film monochromated low-loss Kramers-Kronig 2024` | token "2024" |
| W2 | `valence electron energy loss spectroscopy thickness-dependent dielectric function sub-nanometer metal film` | none |
| W3 | `atomically thin 2D metal monolayer gold dielectric function optical constants measurement 2025` | token "2025" |
| W4 | `in situ spectroscopic ellipsometry ultrathin gold film sub-2 nm optical constants thickness dependence` | none |
| W5 | `iridium optical constants extreme ultraviolet 10-30 eV reflectance thin film measurement` | none (all-time, Ir axis) |
| W6 | `Windt 1988 optical constants thin films iridium 24 to 1216 angstrom Applied Optics` | all-time |
| W7 | `Weaver Olson Lynch optical properties iridium 0.1 to 35 eV Physical Review B` | all-time |
| W8 | `reflection electron energy loss spectroscopy iridium optical properties excitation energies 2 to 200 eV Yang` | all-time |
| W9 | `Saadeh Sokolov 2026 "Optical constants" Sc V Cr Co Ni Nb Mo Rh Pd Hf W Re Os Ir Pt Au ZrO2 extreme ultraviolet Optics Express` | token "2026" |
| W10 | `PTB soft X-ray reflectometry optical constants iridium EUV 2026 wavelength range nm Bayesian thin film thickness` | token "2026" |
| W11 | `2D metals van der Waals squeezing Nature 2025 angstrom thick bismuth gallium optical properties dielectric` | token "2025" |
| W12 | `"1 nm" OR "sub-2 nm" metal film spectroscopic ellipsometry dielectric function 2024 2025 percolation optical constants` | tokens "2024 2025" |

### 1.2 OpenAlex REST API (polite pool, `mailto=filipmasarik04@gmail.com`)

Filter on every query:
`from_publication_date:2022-01-01,to_publication_date:2026-12-31`.

Relevance mode (`&search=`, default relevance sort):

| id | query | total |
|---|---|---|
| O1 | `dielectric function ultrathin metal film electron energy loss spectroscopy` | 5168 |
| O2 | `optical constants ultrathin gold film thickness dependent ellipsometry` | 572 |
| O3 | `monochromated low-loss EELS dielectric function metal thin film Kramers-Kronig` | **13** |
| O4 | `ultrathin ruthenium film optical constants ellipsometry` | 62 |
| O9 | `iridium energy loss function inelastic mean free path optical data` | 84 |
| O10 | `first principles calculation dielectric function iridium interband transitions` | 45 |
| O11 | `low-loss EELS dielectric function thin film thickness dependence metal` | 724 |

Boolean title+abstract mode
(`&filter=...,title_and_abstract.search:<expr>`, `sort=publication_date:desc`):

| id | expression | total |
|---|---|---|
| O5 | `dielectric function AND ultrathin AND film AND (EELS OR electron energy loss)` | 7 |
| O6 | `optical constants AND (sub-nanometer OR subnanometer OR angstrom) AND metal film` | 9 |
| O7 | `iridium AND dielectric function` | 9 |
| O8 | `iridium AND optical constants` | **24** ← yielded Saadeh 2026 |
| O12 | `two-dimensional metal AND (monolayer OR bilayer) AND optical response AND (gold OR silver OR bismuth OR gallium)` | 23 |
| O13 | `quantum size effect AND optical properties AND (few monolayer OR ultrathin) AND metal film` | 12 |
| O14 | `electron energy loss spectroscopy AND plasmon AND ultrathin AND (silver OR gold) AND film thickness` | **0** |
| O15 | `X-ray reflectivity AND optical constants AND ultrathin film AND determination` | **0** |

> **Method caveat, recorded so the next sweep does not misread it.** O14 and
> O15 return **0** while the strictly-broader O5 returns 7. OpenAlex's boolean
> `title_and_abstract.search` degrades to an empty result set once the
> expression carries ≳ 4 conjuncts with parenthesised disjunctions — a
> **parser artifact, not evidence of absence**. Every zero in this table was
> therefore re-tested against arXiv (§1.3) and WebSearch (§1.1) before being
> reported as a gap. Recommend future sweeps cap OpenAlex boolean expressions
> at 3 conjuncts.

### 1.3 arXiv API (`https://export.arxiv.org/api/query`, HTTPS only)

All-time, `sortBy=submittedDate&sortOrder=descending`. HTTPS is mandatory —
the frozen Q-45 lesson is that `http://export.arxiv.org` 301s to a 0-byte body
that mimics "no results".

| id | search_query | total |
|---|---|---|
| A1 | `all:"dielectric function" AND all:"ultrathin metal film"` | 2 |
| A2 | `abs:"atomically thin" AND abs:"metal film" AND abs:"dielectric function"` | 0 |
| A3 | `all:"electron energy loss" AND all:"ultrathin gold film"` | 0 |
| A4 | `abs:iridium AND abs:"optical constants"` | 1 |
| A5 | `all:"Spectroscopic Ellipsometry for Two-Dimensional Materials"` | 1 |
| A6 | `abs:"2D metals" AND abs:"thickness limit"` | 0 |
| A7 | `abs:"extreme ultraviolet" AND abs:reflectivity AND abs:"optical constants" AND abs:"thin film"` | 1 |
| A8 | `abs:"2D conductivity" AND abs:"optical response"` | 1 |
| A9 | `all:"ultrathin" AND all:"iridium" AND all:film` | 2 |
| A10 | `id_list=2606.14527` (metadata fetch) | 1 |

A6 returning 0 is a genuine result and is informative: **the Nature 2025 2D-metals
paper has no arXiv preprint**, which is why Unpaywall reports it closed (§2).

### 1.4 Crossref REST API (`query.bibliographic`, 2–3 rows, `select=DOI,title,container-title,issued`)

Used for DOI resolution only, all-time: Windt 1988; Weaver/Olson/Lynch 1977;
Hass & Hunter 1967; Yang REELS Ir; Graessle Ir synchrotron.

### 1.5 Unpaywall API (`api.unpaywall.org/v2/<DOI>?email=filipmasarik04@gmail.com`)

**16 DOIs checked. Every OA verdict in §2 is an Unpaywall verdict, not an
inference from a landing page** (standing project rule). Verdicts recorded
verbatim below including `oa_status`, `host_type`, `version`, `license`.

### 1.6 Non-bibliographic sources

| source | what was retrieved |
|---|---|
| `ocdb.ptb.de` + `ocdb.ptb.de/news` | PTB Optical Constants Database scope (1–220 nm); confirmation that Ir was added in the July 2026 upgrade |
| PyPI `ocdb` 0.2.1 sdist (data-file inspection, not execution) | wavelength ranges of the closest OCDB peers: **Pt 10.0–18.0 nm (68.9–124.0 eV)**, **Ru 8.0–23.75 nm (52.2–155.0 eV)** — the basis for the Saadeh-band inference in §3.1 |
| GitHub API `PTB-SR/ocdb` | repo carries code only; data ships with the package |
| `adlershof.de` press release; `lidsen.com` abstract page | abstract-level metadata for Saadeh 2026 and Vargas 2022 |

**Reading discipline:** abstracts and metadata only. No full text was
downloaded or ingested for any item in this audit.

---

## §2 Hit list

OA column = **Unpaywall verdict** (`is_oa` / `oa_status` / best-location host
and version). "REC" = already on the repo record before this audit.

### 2.1 Axis 1 — dielectric functions of metal films < 2 nm, 2022–2026

| # | citation | DOI / id | OA (Unpaywall) | thickness | energy range | technique | relevance / what it does NOT cover |
|---|---|---|---|---|---|---|---|
| 1 | Anon. (RF-sputtered Ag), *Ultrathin Films of Silver by Magnetron Sputtering*, **Inorganics 10, 235 (2022)** | `10.3390/inorganics10120235` | **gold**, publisher, published | **1–9 nm** | UV-Vis (≈1.2–6 eV) | RF magnetron sputtering + SE + UV-Vis + AFM/SEM | **The only sub-2 nm PVD-metal film with an extracted optical constant found in the window.** Reports refractive index *n* only, framed around plasmon resonance; **no ε₂ above ~6 eV, no k tabulation, not a palette metal, substrates PET/glass not SiO₂.** Class-level support that a 1 nm sputtered film can be characterised at all — nothing more |
| 2 | Akolzina et al., *Optical Constants and Optical Anisotropy of Ultrathin Gold Films*, **Adv. Photonics Res. (2023/24)** | `10.1002/adpr.202300238` | **gold**, publisher, published | **3–50 nm** | 240–1700 nm = **0.73–5.17 eV** | VASE, Cu-oxide seed layer | Primary source for the repo's Au class anchor: **ω_p flat at ≈8.45 eV over 3–50 nm; τ 14 fs → 2 fs at 3 nm**; thinnest films need an *anisotropic* layer model. **Stops 3× above t\* and 6× below the floor's median photon energy (7.6 eV)** |
| 3 | Zhao et al., *Realization of 2D metals at the ångström thickness limit*, **Nature (2025)** | `10.1038/s41586-025-08711-x` | **closed** (verified; **no arXiv preprint** — A6 = 0) | **Bi 6.3 Å, Sn 5.8 Å, Pb 7.5 Å, In 8.4 Å, Ga 9.2 Å** | — | vdW squeezing between MoS₂-coated sapphire anvils | The only route that makes genuinely sub-1 nm *continuous* metal today, with 1-year stability. **Reports no optical constants; metals are Bi/Sn/Pb/In/Ga, not Au/Ir/Pt/Si; MoS₂-encapsulated so any ε would be of the heterostructure.** Watch-item, not a data source |
| 4 | *Realization of 2D metals and emergent quantum phenomena*, **Nature Rev. Phys. (2026)** | `10.1038/s42254-026-00937-6` | **closed** (verified) | — | — | review | One-year status review of the above. Used only to confirm that no optical-constant measurement on 2D metals has appeared |
| 5 | *Graphene-Inspired Wafer-Scale Ultrathin Gold Films*, **Nano Lett. (2024)** | `10.1021/acs.nanolett.4c04311` | **hybrid**, publisher | "ultrathin", wafer-scale, transferable | — | growth + transfer | Reports sheet resistance (10 Ω/sq) and transparency (80 %) — **no ε extraction, no thickness series, no spectroscopic constants.** Relevant only as evidence that continuous wafer-scale ultrathin Au is now fabricable |
| 6 | Metrologia **62** (2025), *Instrumentation and uncertainty evaluation for absolute characterization of thin films and nanostructured surfaces* | `10.1088/1681-7575/adbbf3` | **green**, repository, published | **29–32 nm** | EUV at **14.5 and 15 nm (82.7 / 85.5 eV)**; SE 200–1200 nm | specular XRR + EUV reflectometry + Mueller SE | **The state of the art in traceable XRR/EUV-based optical-constant extraction** — and it is demonstrated at **30 nm**, with 0.5 nm thickness uncertainty. Sets the realistic uncertainty floor for the XRR route and shows the community does not currently attempt < 2 nm |
| 7 | *Extreme-ultraviolet optical response of atomically-thin molybdenum disulfide*, **arXiv:2606.14527 (2026-06-12)** | arXiv:2606.14527 | **green** (arXiv); no journal DOI yet | **mono- and bilayer** | **25–90 eV** | multi-angle XUV reflectivity + **2D sheet-conductivity model** + first-principles | **Methodological template and independent model warning.** Feasibility of ML-thickness optical extraction at XUV energies is demonstrated *today*; and the authors extract σ_2D and only then *derive* an effective index "by introducing a thickness equal to the interlayer spacing" — exactly the step N8/Q-36 flag as ill-defined for a 2.35-ML Ir slab. **Not a metal; band starts at 25 eV** |
| 8 | *Spectroscopic Ellipsometry for Two-Dimensional Materials: Methods, Optical Modeling, and Emerging Phenomena*, **arXiv:2512.14294 (2025-12-16)** | arXiv:2512.14294 | **green** (arXiv) | monolayer→few-layer | UV-Vis-NIR | review of SE modelling | Methodology reference for the "what thickness do you assign a sheet" problem. **2D semiconductors/vdW, not metals; visible-range** |
| 9 | *Theory of electron energy-loss spectroscopy in atomically thin metallic films*, **Phys. Rev. Research 2, 023096 (2020)** | `10.1103/PhysRevResearch.2.023096` | **gold**, publisher | **down to a few atomic layers** | low-loss | RPA theory + phenomenological band structure | **Outside the 2022–26 window but the key theory anchor on this axis.** Finds classical dielectric theory agrees well with EELS for Ag and Au down to a few atomic layers, *once* spill-out, surface orientation, and quantum-well effective mass are handled. This is the strongest published argument *in favour* of a local-ε treatment at ML thickness — recorded honestly as counter-evidence to our own one-sided-down framing (§4.2) |
| 10 | *Quantum Size Effect on Dielectric Properties of Ultrathin Metallic Film: A First-Principles Study*, **arXiv:1404.5641 (2014)** | arXiv:1404.5641 | **green** | ultrathin | — | DFT | Outside window. The only first-principles treatment surfaced by A1. Class-level |
| 11 | Hövel et al., *PRB* **81**, 035402 (2010) | arXiv:0904.4335 | **green** | around percolation (Au) | vis–NIR | SE | **REC** (Q-36). EMT fails below percolation; "film ε" not a well-defined single quantity there |
| 12 | Paul et al., **ACS AMI (2023)** | `10.1021/acsami.2c22590` | **green**, repository, *submitted* version | Ir sublayers **0.1–7.6 nm** | SE ≤ 6.5 eV; XPS | ALD, XPS/XRR/HRTEM | **REC** (2026-08-27 audit). 0.9 nm Ir = 68 % metallic; metallic Ir "from about 1 nm" |
| 13 | Schmitt et al., **Coatings 13, 787 (2023)** | `10.3390/coatings13040787` | **gold**, publisher, published | Ir **1.6–24.7 nm** | 0.56–6.53 eV | ALD, XRR + SE | **REC**. Ir *nanoparticle* series; 18–38 % of bulk density at 1.6–2.0 nm |
| 14 | *Properties of ultrathin molybdenum films for interconnect applications*, **Materialia (2022)** | `10.1016/j.mtla.2022.101511` | **bronze** — publisher free-to-read; note Unpaywall's best location resolves to a graphical-abstract JPEG, a known artifact | "ultrathin" Mo | — | — | Abstract not indexed by OpenAlex; assessed **low relevance** (interconnect resistivity/structure class). Listed for completeness, **not** counted as a ε source |

### 2.2 Axis 2 — Ir ε₂ over 10–25 eV (bulk and ultrathin), all-time

| # | citation | DOI | OA (Unpaywall) | sample | energy range | technique | covers 10–25 eV? |
|---|---|---|---|---|---|---|---|
| 15 | Hass & Hunter, *Optical Properties of Evaporated Iridium in the Vacuum Ultraviolet from 500 Å to 2000 Å*, **JOSA 57, 758 (1967)** | `10.1364/JOSA.57.000758` | **closed** (verified) | evaporated Ir film | 500–2000 Å = **6.2–24.8 eV** | VUV reflectance | **YES — the only dataset whose range is essentially the target band.** 59 years old. REC (spine cites "Hass") |
| 16 | Weaver, Olson & Lynch, *Optical investigation of the electronic structure of bulk Rh and Ir*, **PRB 15, 4115 (1977)** | `10.1103/PhysRevB.15.4115` | **closed** (verified) | bulk polycrystalline Ir | **0.2–40 eV** (absorptivity 0.2–4.4 eV @ 4.2 K; reflectivity 3–40 eV @ RT) | calorimetric absorptivity + reflectivity + KK | **YES, fully.** The de-facto standard bulk Ir ε. **New as an explicit repo citation** (spine listed Hass/Windt/Henke/Yang) |
| 17 | Windt et al., *Optical constants for thin films of Ti, Zr, Nb, Mo, Ru, Rh, Pd, Ag, Hf, Ta, W, Re, Ir, Os, Pt, and Au from 24 Å to 1216 Å*, **Appl. Opt. 27, 246 (1988)** | `10.1364/AO.27.000246` | **closed** (verified) | e-beam-evaporated films | 24–1216 Å = **10.2–517 eV** | reflectance vs incidence angle + NLLS fit | **YES at the lower edge.** REC. **Note the access asymmetry: the paper is closed but the numeric n,k are freely redistributed via refractiveindex.info and CXRO** — data access ≠ paper OA |
| 18 | Yang, Menyhárd, Sulyok, Tőkési & Ding, *Optical properties and excitation energies of iridium derived from REELS spectra*, **Appl. Surf. Sci. 456, 999 (2018)** | `10.1016/j.apsusc.2018.06.077` | **closed** (verified) | polycrystalline bulk Ir, UHV | ELF **2–200 eV** | REELS (500/1000/2000 eV) + reverse Monte Carlo; ps- and f-sum validated | **YES, fully.** REC ("Yang REELS"). The only 21st-century Ir measurement spanning the band |
| 19 | Vargas et al., *Optical, Charge Transport, Thermal, Magnetic, Plasmonic, and Quantum Mechanical Properties of Iridium*, **Recent Progress in Materials 4(4), 019 (2022)** | `10.21926/rpm.2204019` | **hybrid / CC-BY**, publisher | bulk Ir (model) | **0.2–40 eV** | extended Drude–Lorentz fit (SPGM-assisted simulated annealing) to Weaver's data; ELF decomposition; DFT comparison | **YES — but it is a MODEL, not a measurement.** **New to the record.** Directly comparable to the repo's own 4-oscillator ε(iξ) spine ⇒ a free, independent cross-check (§5, action Z1) |
| 20 | Saadeh, Sokolov, Störmer, Krishnamurthy, van de Kruijs, Gullikson, Quintanilha, Philipsen, Meltchakov, Delmotte et al., *Optical constants of Sc, V, Cr, Co, Ni, Nb, Mo, Rh, Pd, Hf, W, Re, Os, Ir, Pt, Au, and ZrO₂ in the EUV range*, **Opt. Express 34, 28239 (2026)** | `10.1364/OE.595748` | **gold / CC-BY**, publisher, published | sputtered coatings (+ capping tests) | **EUV — inferred ≈50–155 eV** (see §3.1) | angle-dependent synchrotron reflectance, Bayesian inference | **NO — almost certainly above the band.** **New to the record.** Its own headline is that existing compilations show *"significant scale deviation or previously unresolved fine-structure"* — a live, free check on the repo's Ir spine **above 50 eV**, where ≤ 4 % of floor energy sits |
| 21 | Graessle et al., *Iridium optical constants from synchrotron reflectance measurements over 0.05- to 12-keV*, **SPIE 5488 (2004)** | `10.1117/12.563160` | **closed** (verified) | Chandra Ir witness mirrors (~30 nm on Zerodur) | **50 eV – 12 keV** | synchrotron reflectance | **NO — starts at 50 eV, just above the band.** New to the record. The X-ray-optics community's careful Ir dataset; anchors the high-ξ tail |
| 22 | Polyanskiy, *Refractiveindex.info database of optical constants*, **Sci. Data 11, 94 (2024)** | `10.1038/s41597-023-02898-2` | **gold**, publisher | — | — | data infrastructure | The citable provenance for how we access Windt-1988 Ir n,k. Housekeeping |

**Count: 22 records listed; 15 new to the repo record** (#1–#10, #14, #16,
#19, #20, #21, #22 minus the four marked REC — precisely: 1, 2, 3, 4, 5, 6, 7,
8, 9, 10, 14, 16, 19, 20, 21, 22 = 16 new, of which #14 is listed but not
counted as a source ⇒ **15 usable new**).

---

## §3 What the new items actually say, and the two things worth checking

### 3.1 Saadeh 2026 — modern Ir, wrong band (inference, flagged as such)

The abstract says only "parts of the EUV spectral range". Three converging
lines put it at roughly **50–155 eV**, i.e. **λ ≈ 8–25 nm**:

- **OCDB peers, read directly from the shipped data files** (PyPI `ocdb` 0.2.1,
  columns = λ/nm, n, k): **Pt spans 10.0–18.0 nm = 68.9–124.0 eV**;
  **Ru spans 8.0–23.75 nm = 52.2–155.0 eV**.
- The PTB soft-X-ray radiometry beamline at BESSY-II, where this class of
  measurement is done, covers **45–1800 eV**.
- The OCDB front page advertises the database (not this dataset) as 1–220 nm.

**This is an inference, not a read fact, and is labelled as such.** Falsifying
it is cheap and is filed as action **Z2** in §5: download the Ir entry from
OCDB once the July-2026 upgrade propagates to the Python package and read its
first and last rows. If Ir *does* extend below 25 eV, this item is promoted
from housekeeping to a direct band-tightener and this audit's §6 bottom line
should be re-read.

Either way it does **not** reach 10–25 eV's lower half, and the repo's frozen
spectral weights say 50–100 eV carries **3.3 %** and > 100 eV **0.77 %** of
the floor's energy. Expected value of acting on it: small.

### 3.2 Vargas 2022 — a second opinion on bulk Ir, free

A published extended Drude–Lorentz parameterization of bulk Ir ε over
**0.2–40 eV**, fitted to Weaver's absorptivity + reflectivity data with a
simulated-annealing optimiser, with an explicit **decomposition of the energy
loss function** and a comparison of Lorentz resonance energies against DFT.

The repo's Ir ε(iξ) model of record is *also* a closed-form oscillator fit
(4 oscillators; m03-forensics validated it as reproducing its parent spine to
×1.0000 at the floor despite being 45 % low at 800 eV). **We now have an
independently published oscillator model over the same band to difference
against.** That is a genuine, zero-cost, zero-beamtime check on the
10–25 eV region — the exact region this audit was pointed at. Filed as **Z1**.

### 3.3 arXiv:2606.14527 — the model, not just the number, is the gap

The measurement extracts a **2D sheet conductivity** and derives an effective
refractive index only afterwards, "by introducing a thickness equal to the
interlayer spacing", and reports that the monolayer response is reproduced by
halving *either* the 2D conductivity *or* the effective thickness.

That last clause is the whole problem, stated by an unrelated group in 2026:
**at monolayer thickness, σ_2D and (ε, t) are degenerate.** The N8 floor cell
resolves this degeneracy by fiat — it fixes t = t\* = 0.5201 nm and assigns
bulk Ir ε. Any measurement we commission that reports only "the ε of a 0.5 nm
Ir film" would inherit the same degeneracy and would not be a clean input.
Hence the design change in §4.3.

---

## §4 Gap analysis

The frozen m03-forensics §4.1 spectral weights for the s = 0.7 nm floor:
0–5 eV **37.1 %**, 5–10 eV **22.1 %**, 10–25 eV **26.5 %**, 25–50 eV **10.2 %**,
50–100 eV **3.3 %**, > 100 eV **0.77 %**; median **7.6 eV**; 90 % below
31.2 eV. The 10–25 eV band is **26.5 % of the floor energy and 44 % of the Ir
source band**.

### 4.1 GAP A — ε(ω) of a PVD metal film below 2 nm, over 1–35 eV (ANY metal)

**Status: OPEN, and this audit could not narrow it for any metal.**

What exists, arranged by how close it gets:

| how close | best in class | what stops it |
|---|---|---|
| thinnest PVD metal with any optical constant | **Ag 1–9 nm** (Inorganics 2022) | *n* only, ≤ ~6 eV, PET/glass, plasmon framing, no k tabulation |
| thinnest well-characterised *palette* metal | **Au 3 nm** (Akolzina 2023) | 6× t\*; 0.73–5.17 eV only; needs an anisotropic model at 3 nm |
| thinnest Ir of any kind | **Ir 1.6 nm** (Schmitt 2023), **0.9 nm** (Paul 2023) | ALD nanoparticles / oxide-neighboured; ≤ 6.53 eV |
| thinnest continuous metal of any kind | **Bi 6.3 Å** (Nature 2025) | no optical constants; wrong metals; encapsulated |
| thinnest object with a measured ε above 10 eV | **MoS₂ monolayer** (arXiv:2606.14527) | not a metal; 25–90 eV |
| best XRR/EUV-based extraction | **30 nm** (Metrologia 2025) | 60× t\*; 82.7/85.5 eV points only |

**Two facts fall out that are worth stating plainly.**

1. **Every thickness-resolved optical dataset for every metal still stops
   below ~6.6 eV** — below the floor's *median* photon energy of 7.6 eV. That
   is the Q-36 finding, and a wider 2022–2026 net **re-confirms it without a
   single exception.**
2. **≥ 40.7 % of the floor's energy sits above 10 eV, and above 10 eV there is
   no thickness-resolved optical measurement for ANY metal at ANY thickness.**
   Above 10 eV all data — Ir included — is bulk or thick-film.

### 4.2 Counter-evidence, recorded honestly

The record's framing on this axis is "one-sided down". The strongest published
argument *against* that framing is **Phys. Rev. Research 2, 023096 (2020)**:
classical local-dielectric theory reproduces EELS of **Ag and Au films down to
a few atomic layers**, provided spill-out, surface orientation and quantum-well
effective mass are included.

Three reasons it does not overturn the record's direction, and one reason it
partially supports it:

- It is **theory**, benchmarked against EELS of *epitaxial, continuous* films.
  The floor's film is neither (Q-31: 2.35 ML is deeply sub-percolation;
  Altunin's morphology at 0.5 nm is 2.4 nm-wide, 0.6–1.1 nm-tall islands).
- It is **Ag and Au** — free-electron-like sp metals whose optical response in
  the relevant band is Drude-dominated. Ir's ε over 1–35 eV is **5d-interband**
  dominated, a bulk-band quantity (the argument in the 2026-08-27 audit §4.1).
- The corrections it says you must include (spill-out, quantum-well subbands)
  are exactly the corrections the repo does **not** include — so "classical
  theory works if you add the quantum corrections" is not a licence to use
  uncorrected bulk ε.
- **Partial support:** it says the *local* framework survives, which is
  consistent with the repo continuing to price this as a scaling of ε rather
  than as a change of formalism — while §3.3 says the *slab thickness* in that
  scaling is the ill-defined part.

Net: **direction unchanged, confidence in the framing slightly reduced, band
unchanged.** No record edit.

### 4.3 GAP B — Ir ε₂ over 10–25 eV

**Status: OPEN in the sense of "not modern", CLOSED in the sense of
"not empty" — and worth far less than Gap A.**

Four independent measurements cover the band: **1967** (Hass & Hunter,
6.2–24.8 eV, evaporated film), **1977** (Weaver, 0.2–40 eV, bulk), **1988**
(Windt, 10.2–517 eV, e-beam film), **2018** (Yang REELS, 2–200 eV, bulk, sum-rule
validated). Plus one 2022 model re-fit (Vargas) and one 2026 measurement that
starts above the band (Saadeh).

So the gap here is **not absence of data**; it is:

- **Vintage and mutual disagreement.** Three of the four are 38–59 years old
  and were taken with different sample preparations (evaporated film vs bulk
  polycrystal). Their spread is what produces the record's Ir ε band, priced
  in m03-forensics as **u(0.7 nm) ∈ [1.369e7, 1.820e7] = 12.539–12.662, width
  0.124 orders**.
- **The band is asymmetric and closing it buys little.** m03-forensics prices
  the 10–25 eV contribution at **−0.027 (A→B) / +0.094 (f-sum renorm)**, i.e.
  **closing this band buys ≈ 12 % of the ±0.13-order width ⇒ ~0.015 orders.**
- **Zero thickness resolution.** Every one of the four is bulk or thick-film.
  None constrains a 2 ML slab, which is Gap A.
- **Saadeh 2026's warning is unaddressed in this band.** A 2026 synchrotron
  group states that widely used compilations carry "significant scale
  deviation" for these metals in the EUV. Their measurement is above 25 eV, so
  it does not test the 10–25 eV data — but it is a reason not to treat the
  1967/1988 numbers as settled.

### 4.4 GAP C — the observable itself (new, raised by this audit)

**Status: OPEN, un-priced, and free to attack.**

Per §3.3, at ML thickness the pair (ε, t) is degenerate against a single
measured sheet response σ_2D(ω). The N8 floor cell breaks that degeneracy by
assuming a slab. **Nobody has bounded what that assumption costs the floor.**

This is not a literature gap — it is a modelling gap that the literature has
now made visible. It costs **zero dollars and ~1–2 days of CPU** to bound:
re-express the floor cell's film as a 2D conductivity sheet boundary condition
(σ_2D = ∫ σ dz over the film) instead of a t = 0.5201 nm slab of bulk ε, and
compare u. Filed as **Z3**.

---

## §5 Costed measurement plan

Estimates are best-judgment, with the reasoning stated so a wrong assumption is
visible. Two access routes are priced throughout: **(a) commercial /
proprietary** — fast, you pay; **(b) national-facility user programme** —
cheap, you queue. Currency mixed as sourced; ≈ 1 EUR ≈ 1.08 USD.

### 5.1 Zero-cost actions first (do these before spending anything)

| id | action | cost | schedule | closes |
|---|---|---|---|---|
| **Z1** | Difference the repo's 4-oscillator Ir ε(iξ) spine against **Vargas 2022**'s published Drude–Lorentz parameters over 0.2–40 eV; propagate any deviation through `u_of(0.7, t\*)`. Two independent oscillator models, same band | **$0** | **1 day CPU** | quantifies part of Gap B without beamtime; may shrink the ±0.13 Ir band or expose a spine error |
| **Z2** | Download the Ir entry from **PTB OCDB** (`pip install ocdb`, or Zenodo record) once the July-2026 upgrade propagates; read its actual energy range; if it overlaps 10–25 eV, re-run Z1 against it; regardless, check it against Windt/Henke above 50 eV | **$0** | **0.5 day**, gated on OCDB release | falsifies or confirms the §3.1 inference; tests Saadeh's "significant scale deviation" claim on our high-ξ tail |
| **Z3** | Re-express the N8 floor film as a 2D sheet conductivity instead of a bulk-ε slab; bound the resulting Δu | **$0** | **1–2 days CPU** | **Gap C** — currently entirely un-priced |
| **Z4** | Extract the Ag 1–9 nm *n* from Inorganics 2022 (CC-BY) and test whether the 1 nm point is even consistent with a slab model | **$0** | **0.5 day** | supplies a real sub-2 nm PVD-metal datum, weak but measured |

**Z1–Z4 together cost nothing and address more of the live band than any
single purchasable measurement except RIG-Q31-B. They should be scheduled
first.**

### 5.2 GAP A — monochromated low-loss STEM-EELS → KK → ε(ω), PVD Ir 0.3–5 nm
(= RIG-Q31-B, re-costed at package level)

| line item | commercial route | facility route | reasoning |
|---|---|---|---|
| **Sample fabrication** — magnetron-sputtered and/or e-beam Ir on amorphous SiO₂/Si₃N₄, 7 thicknesses (0.3/0.5/0.7/1.0/1.5/2.0/5.0 nm), in-situ capped (2 nm a-C or Al₂O₃) against oxidation, plus uncapped controls | **$2–5k** | **$1.5–3k** | 4–8 h of PVD tool time at $150–400/h (university cleanroom external rate) + substrates + a QCM calibration run. Sub-nm nominal thickness needs a calibrated rate, so budget one extra deposition day |
| **Cross-section lamella prep (FIB)** — 7 lamellae, low-kV final polish (≤ 2 kV) to keep amorphous damage below the film thickness | **$3.5–8.4k** | **$1–2k** | Commercial FIB lamella $500–1200 each (Eurofins EAG / Covalent-class rates). This is the **cost driver and the technical risk**: a 0.5 nm film in a 30–50 nm lamella is a 1–2 % volume fraction |
| **Monochromated low-loss STEM-EELS** — Nion HERMES / Themis-Z-class, 0.1–0.3 eV resolution (sub-30 meV not needed), loss spectrum acquired to ≥ 50 eV, dual-EELS for zero-loss reference, 4–6 h/sample | **$4–10k** | **$0** (peer-reviewed proposal) + **$2–4k** travel/shipping | $150–400/h recharge × ~30–40 h. Facility route: ORNL CNMS, NIST, SuperSTEM (UK), EMAT (BE) run free competitive user programmes |
| **Plan-view HAADF-STEM** for continuity/islanding (Altunin-style morphology, but Ir and PVD) | **$1–2k** | included | 2 samples suffice to settle continuous-vs-island at 0.5 and 1.0 nm |
| **XRR density + 4-point R(t) + AFM** on the same coupons (RIG-Q31, retained as context) | **€1–2k** | **€0.5–1k** | table-top; XRR €183–271/sample + €97 setup per the Q-36 quote |
| **Analysis** — relativistic KK with surface/retardation and Čerenkov correction, σ_2D extraction, ε(iξ) reconstruction | **$0** | **$0** | in-house CPU; algorithm published (relativistic KKA) |
| **TOTAL** | **≈ $12–27k** | **≈ $5–10k** | |
| **ELAPSED** | **3–5 months** (deposition 2–4 wk → FIB 3–6 wk → microscope queue 2–4 wk → analysis 2 wk) | **8–14 months** (adds a 3–6 month proposal cycle with 1–2 deadlines/year) | |

Consistency with the standing filing: the 2026-08-27 audit quoted
"~$2–8k/sample, 4–8 wk" for the microscope + lamella. Seven samples ×
$2–3.5k = $14–25k, which brackets the commercial total above. **No revision to
RIG-Q31-B's cost class; this is the package-level version of the same number.**

**Design change added by this audit (per §3.3 / §4.4): the deliverable must be
σ_2D(ω) with its (ε, t) degeneracy stated, not a single "film ε".** Concretely,
the ask should require (i) the raw single-scattering loss function per
thickness, (ii) the extracted σ_2D(ω), and (iii) *any* slab-ε fit reported with
its assumed t and a covariance with t. Without (i)–(ii) the measurement
reproduces the exact ambiguity it was bought to remove.

**Named risks.** (1) A 0.5 nm Ir layer is 1–2 % of a lamella cross-section —
the signal is a small perturbation on the SiO₂/cap loss function; require a
substrate-only reference lamella from the same FIB session. (2) FIB Ga
implantation and beam damage act on the length scale of the film itself; low-kV
final polish is mandatory and should be a written spec, not a preference.
(3) Sub-nm nominal thickness on a QCM is a *deposited mass*, not a film — pair
every EELS number with the XRR density from the same coupon or the result is
uninterpretable. (4) A plausible outcome is "the 0.3 and 0.5 nm samples are
islands and have no ε" — which is itself the answer Q-31 predicts and would
**close** the axis rather than tighten it.

### 5.3 GAP B — a modern Ir ε₂ measurement over 10–25 eV

10–25 eV = **50–124 nm** wavelength: the awkward VUV window between
table-top ellipsometers (stop ~6.5 eV) and EUV/soft-X-ray reflectometry
(starts ~45–50 eV). It requires a synchrotron VUV beamline.

| line item | proprietary route | user-programme route | reasoning |
|---|---|---|---|
| **Beamline** — reflectivity/polarimetry continuously across 10–25 eV. Best single match: **Elettra BEAR** (3 eV – 1.6 keV, reflectometry + polarimetry, one instrument spans the whole band). Alternatives: **PTB MLS** (VUV, Berlin), **SOLEIL DESIRS** (5–40 eV), **ASTRID2 AU-Matline** | **€3–8k** (3–5 shifts × €1000–1600/shift, 8 h/shift) | **€0** | Non-proprietary beamtime at EU facilities is free on peer review; proprietary access is charged per shift |
| **Samples** — thick (≥ 30 nm) sputtered Ir on super-polished Si, plus a thin (≈ 10 nm) companion to test film-vs-bulk, UHV transfer or capped | **€0.5–1.5k** | **€0.5–1.5k** | Standard coating run; the "bulk" answer needs opacity, not thinness |
| **Analysis** — multi-angle reflectivity → n,k; KK-consistency and f-sum check against Yang 2018's ELF | **$0** | **$0** | in-house |
| **TOTAL** | **≈ €4–10k** | **≈ €0.5–1.5k** | |
| **ELAPSED** | **3–6 months** | **8–14 months** (proposal deadlines typically twice yearly) | |

**Value: ~0.015 orders** (§4.3). Cheap in the user-programme route, but the
return is 40× smaller than Gap A's. **Recommendation: do not commission this as
a standalone. Do Z1 and Z2 first — they attack the same band for $0 — and only
escalate to beamtime if Z1 shows the published models disagree by more than the
record's assumed band.**

### 5.4 GAP A′ — sub-2 nm ε on a proxy metal (contingency, if Ir sample prep stalls)

If Ir deposition calibration below 1 nm proves to be the schedule risk, the
same STEM-EELS package on **Au** (where 3 nm continuous films are routine, and
where Akolzina 2023 + the PRResearch 2020 theory give two independent
benchmarks) costs **≈ $8–15k / 3–4 months** and would at least establish
whether the technique resolves a ML-scale metal ε at all. It does **not**
transfer to Ir quantitatively (5d-interband vs Drude; Q-39's finding that Au is
the widest-band palette member and that Ir's dispersive behaviour does not
transfer to Au as-is). **Method de-risking only, not a band-tightener.**

---

## §6 Bottom line — the one measurement

**Monochromated low-loss STEM-EELS → Kramers–Kronig → ε(ω) over 0–50 eV on a
PVD-Ir thickness series 0.3–2 nm on amorphous SiO₂, in-situ capped, with
plan-view HAADF for continuity and paired XRR density — reported as a sheet
conductivity σ_2D(ω), not only a slab ε.**

**Why this one, in the roadmap's own framing.** The roadmap calls the missing
sub-2 nm ε "the biggest un-modelled systematic at the floor, one-sided down".
The live width on that axis is the distance between the sputter/physics-limit
bracket **12.65–12.67** and the ALD-density-analogue bracket **12.97–13.23**
(±1σ 12.89–13.49) — **≈ 0.6 orders, and the ladder is unbounded below because
pure ε-scaling has no floor** (2026-08-27 audit §3). That entire span exists
because the only measured anchors are ALD nanoparticles at 3–4× the floor's
thickness and 5× below its median photon energy. A direct PVD-Ir ε at
0.3–2 nm over 0–50 eV collapses the span to a number, in every outcome branch:

- ε within ~10 % of bulk at ≤ 1 nm ⇒ **12.65–12.67** becomes the quoted band
  and the ALD analogue retires as process-specific;
- ε suppressed like the density ⇒ the band collapses onto a single number in
  **12.9–13.2**, giving the repo's long-standing judgement-based "realistic
  12.9–13.0" a measurement instead of an analogy;
- film not continuous at 0.5 nm ⇒ Q-31's construction is the correct pricing
  and the axis closes permanently.

**Why not the Ir 10–25 eV measurement**, despite being the band this audit was
partly pointed at: the data are not missing, only old (1967/1977/1988/2018),
and the frozen forensics price closing that band at **≈ 0.015 orders** — 12 %
of a ±0.13-order width, ~40× less than Gap A. Its cheap fraction (Z1, Z2) is
free and should be done anyway; its expensive fraction (VUV beamtime) is not
worth commissioning on its own.

**Direction is unchanged and remains one-sided down.** No branch of any
measurement priced here can make the floor *deeper* than 12.64. This axis can
only cost orders, never earn them — which is why it is a band question and not
a lever, and why closing it is worth doing precisely so it stops being quoted
as uncertainty.

**Escalation rule inherited unchanged from RIG-Q31-B:** a *measured* PVD-Ir
ε(iξ) putting the floor beyond **13.14** (= 12.64 + the 0.50-order Q-34 bar)
escalates to Filip. Literature ladders alone do not escalate.

---

## §7 Bookkeeping, firewall, caveats

- **F1** none — no energy extraction claimed or implied; this is a materials
  data audit.
- **F2** none — no thrust.
- **F3** clean and not exercised: **no number was recomputed in this audit.**
  Every quantity quoted (12.64, 12.65–12.67, 12.97–13.23, ±0.13, the spectral
  weights, the ±0.015 pricing) is cited from a frozen report and is not
  re-derived here. Nothing in this audit can deepen the floor.
- **F4** none — no timeline to capability appears; the schedules in §5 are
  metrology procurement schedules for a specific measurement, not capability
  forecasts.
- **Compute:** CPU-only, no Docker, no SCUFF-EM, no solver runs, no script
  added, no artifact produced. Literature and public APIs only.
- **Numbers Filip sees:** every physics number in this report traces to an
  existing logged run — `scripts/t1_ir_film_eps_audit.py` (2026-08-27,
  `data/artifacts/ir_film_eps_audit/audit.json`) for the brackets, and
  `scripts/t1_m03_floor_forensics.py` (`data/artifacts/m03_forensics/`) for the
  spectral weights and the ±0.13 Ir band. **The cost and schedule figures in
  §5 are estimates, explicitly not measurements**, and are labelled as
  best-judgment with their reasoning shown.
- **Inference flagged for falsification:** the §3.1 energy range of Saadeh
  2026's Ir data is **inferred** from OCDB peers and beamline scope, not read.
  Action Z2 falsifies it for $0.
- **Method caveat for the next sweep:** OpenAlex `title_and_abstract.search`
  silently returns 0 for boolean expressions with ≳ 4 conjuncts (§1.2). Cap at
  3 conjuncts, and cross-check every zero against arXiv and WebSearch.
- **Shared-file discipline:** `STATE.md` and `.claude/TASK_QUEUE.md` are owned
  by concurrent sessions and were **not** edited (T1-26 precedent).
  `.claude/SHARED_MEMORY.md` received an append-only status note; its diff was
  inspected before staging.
