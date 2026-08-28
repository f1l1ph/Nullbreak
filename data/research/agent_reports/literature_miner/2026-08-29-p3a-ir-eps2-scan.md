---
tags: [t1, literature, iridium, dielectric, p3-watch]
type: literature-scan
status: done
task: P3a (queue Q-58)
date: 2026-08-29
band: 10-25 eV (49.6-124.0 nm)
window: 2024-01-01 .. 2026-12-31
agent: nullbreak-physicist (Opus)
---

# P3a — Ir ε₂ data watch, 10–25 eV, 2024–2026

**Task:** find any NEW *experimental* optical data for iridium in the
10–25 eV band published 2024–2026, Unpaywall-check it, and either close the
scan ("no data — P3 watch stands") or price a falsifier arm against the
repo's Ir dielectric model of record.

---

## §0 Verdict

**NO NEW MEASURED Ir ε₂ EXISTS IN 10–25 eV. THE P3 WATCH STANDS.** The
evidence base for the band is unchanged from the 2026-08-28 audit: Hass &
Hunter 1967 (6.2–24.8 eV), Weaver/Olson/Lynch 1977 (0.2–40 eV), Windt 1988
(10.2–517 eV), Yang REELS 2018 (2–200 eV). Nothing published in 2024–2026
adds a measurement inside the band. **Q-58's escalation falsifier ("any
dataset >20 % above our assumed bulk ε₂ in this band") does NOT fire — no
dataset exists in the band to fire it.**

**But the scan is not empty.** It found the **first new measured Ir optical
dataset since Yang 2018**, published inside the search window, covering
**35.42–247.97 eV** — i.e. immediately *above* the target band, overlapping
the upper ~17 % of the floor's source weight:

> **Q. Saadeh, A. Sokolov, M. Störmer, S. Krishnamurthy, R. van de Kruijs,
> E. Gullikson, V. Soltwisch, A. Quintanilha, V. Philipsen, E. Meltchakov,
> F. Delmotte** *et al.*, "Optical constants of Sc, V, Cr, Co, Ni, Nb, Mo,
> Rh, Pd, Hf, W, Re, Os, Ir, Pt, Au, and ZrO₂ in the extreme ultraviolet
> range," **Opt. Express 34(15), 28239–28292 (2026)**,
> **DOI `10.1364/OE.595748`**, published 2026-06-23.
> **OA: GOLD, CC-BY, publisher version** (Unpaywall `is_oa=true`,
> `oa_status=gold`, `license=cc-by`; OpenAlex and Semantic Scholar agree;
> journal in DOAJ).

The paper was already on the repo record as a *title-level* watch item from
the 2026-08-28 thin-film audit, where its Ir energy range was **inferred**
from OCDB peer entries as "≈50–155 eV, almost certainly above the band".
**This scan resolves that inference against the actual data file** (§3) and
prices its effect on our ε(iξ) of record.

**Result of that pricing — one-line headline:**

> Substituting the new measured Ir data for the Windt-1988 branch over
> 35.4–248 eV changes the model-of-record ε(iξ) by **at most +0.096 %**
> anywhere on the imaginary axis (+0.048 % at the floor's 7.58 eV band
> median). **The 12.636-order floor is untouched at the 4th decimal.**
> Median ε₂ ratio OCDB/Windt over the overlap = **0.9856**.

That is a **free external validation of spine A**, in the same class as
Q-57's accidental Kim-2006 cross-check — and it is the first Ir dataset ever
published with a quantified uncertainty band (3σ, median 1.7 % on ε₂).

**No escalation to Filip. No frozen doc edited. Central 12.64 / buildable
15.24 untouched. F1–F4 clean.**

---

## §1 Queries run (reproducible)

All searches run 2026-08-29, CPU-only, no Docker. Helper scripts used for
the API legs are trivial one-liners; the exact query strings are the
reproducible artifact and are given verbatim.

### 1.1 arXiv API — `https://export.arxiv.org/api/query`

HTTPS only (frozen Q-45 lesson: `http://` 301s to a 0-byte body that mimics
"no results"). `sortBy=submittedDate&sortOrder=descending`, `max_results=40`,
all-time (a 2024–2026 restriction would hide the fact that the band is empty
*for all time* on arXiv).

| id | `search_query` | total |
|---|---|---|
| A1 | `abs:iridium AND abs:ellipsometry` | **0** |
| A2 | `abs:iridium AND abs:"dielectric function"` | **0** |
| A3 | `abs:iridium AND abs:"optical constants"` | 1 (2210.05369, 2022, ALD Ir nanoparticles) |
| A4 | `all:iridium AND all:ellipsometry` | **0** |
| A5 | `all:iridium AND all:"electron energy loss"` | **0** |
| A6 | `all:iridium AND all:reflectance` | 4 (none optical-constants) |
| A7 | `all:iridium AND all:reflectivity` | 4 (same 4) |
| A8 | `all:iridium AND all:"vacuum ultraviolet"` | **0** |
| A9 | `all:iridium AND all:"extreme ultraviolet"` | **0** |
| A10 | `all:"optical constants" AND all:"extreme ultraviolet" AND all:mirror` | 0 |
| A11 | `all:"optical constants" AND all:"extreme ultraviolet"` | 3 |
| A12 | `all:"VUV ellipsometry"` | **0** |
| A13 | `all:"synchrotron ellipsometry"` | **0** |
| A14 | `abs:"optical constants" AND abs:"thin films" AND abs:synchrotron` | 2 (both ≤2021) |
| CTRL | `abs:iridium` | 293 |
| CTRL2 | `all:ellipsometry` | 561 |
| CTRL3 | `all:iridium AND all:film` | 25 |

> **Zero-verification discipline.** A1/A2/A4 returning 0 was checked against
> the controls: `abs:iridium` = 293 and `all:ellipsometry` = 561 individually,
> and `all:iridium AND all:film` = 25, so the AND operator is working and the
> zeros are real. **arXiv carries no iridium ellipsometry / EELS / dielectric-
> function preprint at all, ever.** (This reproduces the 2026-08-27 audit's
> "arXiv full text `iridium AND \"electron energy loss\"` returns zero".)

### 1.2 OpenAlex REST — `api.openalex.org/works`, polite pool

Filter on every query:
`from_publication_date:2024-01-01,to_publication_date:2026-12-31`,
`title_and_abstract.search:<expr>`, `sort=publication_date:desc`.
Expressions capped at **3 conjuncts** per the frozen 2026-08-28 method caveat
(OpenAlex's boolean parser silently degrades to an empty set above ~4
conjuncts with parenthesised disjunctions).

| id | expression | total | Ir-optical hits |
|---|---|---|---|
| O1 | `iridium AND (ellipsometry OR "optical constants")` | 4 | **2** (Saadeh 2026; JJAP 2026) |
| O2 | `iridium AND "dielectric function"` | **0** | — |
| O3 | `iridium AND "energy loss"` | 19 | 0 (all electrocatalysis / RIXS / photochemistry) |
| O4 | `iridium AND (VUV OR "vacuum ultraviolet" OR "extreme ultraviolet")` | 2 | **1** (Saadeh 2026) |
| O5 | `iridium AND (reflectance OR reflectivity) AND film` | 10 | 0 (SPIE mirror-coating stress; PEM electrolysis) |
| O6 | `iridium AND (absorptivity OR "absorption coefficient") AND (film OR bulk)` | 26 | 0 (all Ir(III) complexes / IrOₓ catalysis) |
| O7 | `("optical constants" OR "dielectric function") AND ("platinum group" OR iridium OR osmium OR rhenium)` | **9** | **2** (same two) |
| O8 | `iridium AND (n AND k) AND EUV` | 0 | — |
| O9 | `"optical constants" AND (iridium OR "Ir coating") AND (mirror OR telescope OR x-ray)` | **0** | — |
| O10 | `"optical constants" AND synchrotron AND (reflectometry OR "reflectance measurements")` | 10 | 1 (Saadeh) + 1 adjacent (a-Si, §5) |

**O7 is the closure query**: nine papers in three years across the whole
platinum-group + Re + Os optical-constants space, and exactly one of them is a
measurement of Ir optical constants. The search space is genuinely that small.

### 1.3 Crossref REST — `api.crossref.org/works`

`query.bibliographic`, `filter=from-pub-date:2024-01-01,until-pub-date:2026-12-31,type:journal-article`.

| id | query | total | usable |
|---|---|---|---|
| C1 | `iridium optical constants extreme ultraviolet reflectance` | 119 492 | 0 |
| C2 | `iridium dielectric function ellipsometry thin film` | 194 024 | 0 |

> **Method note for the next sweep:** Crossref `query.bibliographic` has no
> boolean mode and returns a relevance-ranked slice of a six-figure candidate
> set; the top-12 for both queries contained **no Ir paper at all**. Crossref
> is a DOI-resolution tool for this task, not a discovery tool. Discovery
> belongs to OpenAlex boolean + arXiv. Recorded so the zero above is not
> mistaken for evidence.

### 1.4 NASA ADS

`api.adsabs.harvard.edu/v1/search/query` returns **HTTP 401** without a
token, and no ADS token is provisioned in this repo. Per the brief's
alternative, the ADS leg was run as **WebSearch** (§1.5, S2), which surfaced
the ADS-indexed Ir literature (Graessle SPIE 2004, Hass 1967, Yang REELS
2018, Kim cond-mat/0607027) — **all already on the repo record, none new.**
*Action for the owner: an ADS token is free and would make this leg
first-class next cycle.*

### 1.5 WebSearch (Google-indexed; year tokens inside the query string)

| id | exact query |
|---|---|
| S1 | `Saadeh Sokolov "Optical constants" Ir Pt Au EUV Optics Express 2026 wavelength range nm iridium` |
| S2 | `NASA ADS iridium "optical constants" OR "dielectric function" 2024 2025 2026 EELS ellipsometry measurement` |
| S3 | `iridium optical constants measurement 2025 VUV 10-25 eV reflectometry synchrotron thin film new data` |

S1/S3 returned only pre-2024 Ir sources (Graessle 2004, Hass 1967, Windt
1988, Kim 2006, Vargas 2022) plus the Saadeh announcement pages. S2 returned
nothing post-2023 on Ir. **Three independent search modalities converge on
the same empty set for the target band.**

### 1.6 Non-bibliographic sources

| source | retrieved |
|---|---|
| `github.com/polyanskiy/refractiveindex.info-database` (API + raw) | full enumeration of the Ir shelf — see §4 |
| `pypi.org/pypi/ocdb/json` + sdist `ocdb-0.2.1.tar.gz` (data files inspected, not executed) | **no `Ir.txt`** — package 0.2.1 (2026-01-26) predates the July-2026 Ir upload |
| `ocdb.ptb.de/news`, `/download` | Ir confirmed added July 2026; direct data-file URL obtained |
| `ocdb.ptb.de/fileadmin/documents/ocdb/data/Ir_nk.txt` | **the Ir dataset itself, 235 rows** — see §3 |
| `api.unpaywall.org/v2/<DOI>` | 3 DOIs checked (§2) |
| `api.semanticscholar.org/graph/v1/paper/DOI:...` | OA cross-check on `10.1364/OE.595748` |
| `ebi.ac.uk/europepmc/.../search` | full-text availability check on Saadeh 2026 (none) |

---

## §2 Hit list — everything 2024–2026 touching measured Ir optical constants

| # | citation | DOI | OA (Unpaywall verdict) | sample | coverage | technique | inside 10–25 eV? |
|---|---|---|---|---|---|---|---|
| 1 | Saadeh, Sokolov, Störmer *et al.*, "Optical constants of Sc, V, Cr, Co, Ni, Nb, Mo, Rh, Pd, Hf, W, Re, Os, Ir, Pt, Au, and ZrO₂ in the EUV range", **Opt. Express 34(15), 28239 (2026)** | `10.1364/OE.595748` | **is_oa=true / gold / publisher / publishedVersion / CC-BY** | **43 nm Ir film on Si**, measured 10/2024 | **5.0–35.0 nm = 35.42–247.97 eV**, 235 pts, 3σ bounds | angle-dependent reflectance, monochromatized synchrotron radiation, Bayesian inference | **NO** — lower edge sits **10.4 eV above** the band top |
| 2 | *Design and spectroscopic characterization of a multilayer optical cavity structure for iridium optical transition-edge sensors*, **Jpn. J. Appl. Phys. (2026-08-24)** | `10.35848/1347-4065/ae9dcd` | **is_oa=true / hybrid / publisher / CC-BY-NC-ND** | RF-sputtered Ir single layers + cavity | **NIR, 1547 nm = 0.80 eV** | spectroscopic ellipsometry | **NO** — 1.2 orders of magnitude below the band |

**That is the complete 2024–2026 Ir optical-measurement literature.** Two
papers. Neither enters 10–25 eV.

Item 2 deserves one line beyond dismissal: it is a **PVD (RF-sputtered) Ir
film characterised by SE** — the exact sample class RIG-Q31/RIG-Q31-B asks
for — but at 0.80 eV it constrains only the Drude tail our spine already
fits from Schmitt-2022-MS, and the paper reports a cavity design, not a
tabulated n,k series. Not a usable ε source; logged as a **weak positive
signal that the PVD-Ir SE community is active**, which matters for the
RIG-Q31-B ask.

---

## §3 The one new dataset, verified and priced

### 3.1 What it actually is

Retrieved directly from PTB (public, no login):
`https://www.ocdb.ptb.de/fileadmin/documents/ocdb/data/Ir_nk.txt`

Verbatim header:

```
# Optical constants for Ir created by PTB
# Determined from reflection measurements in the wavelength range 5.0 - 35.0 nm
# 43 nm Ir thin film on Si (measured 10/2024)
# n = (1-delta) - (i*beta)
# Citation: Q. Saadeh, A. Sokolov, M. Stormer, et al., "Optical constants of
#   Sc, V, ... Ir, Pt, Au, and ZrO2 in the extreme ultraviolet range,"
#   Opt. Express 34(15), 28239-28292 (2026).
# The values are provided with their 3-sigma uncertainty bounds.
# lambda/nm  1-delta  beta  1-delta_LB  1-delta_HB  beta_LB  beta_HB
```

- **235 points**, 5.0–35.0 nm ⇒ **35.424–247.968 eV** (`hc = 1239.842 eV·nm`).
- **Measured**, not computed: angle-dependent synchrotron reflectance +
  Bayesian inversion. Verified against the paper abstract ("determined from
  angle-dependent reflectance measurements collected using monochromatized
  synchrotron radiation") and the file's own provenance line.
- **First Ir dataset with a published uncertainty band**: converting the 3σ
  bounds to ε₂ = 2nk gives a median 3σ relative uncertainty of **1.67 %**
  (max 2.92 %). Hass/Windt/Weaver publish no error bars at all.
- Sample is a **43 nm film** — thick enough to be a fair bulk proxy (≫ every
  measured Ir percolation threshold, Q-31: ALD 3.1–12.1 nm), so this is a
  *bulk-ε* datum, **not** a thin-film-ε datum. It does **not** touch the
  Q-36/Q-50 ultrathin gap.

Copied into the repo as **`data/materials/ir/ocdb-2026-ir.txt`** in the
standard `wavelength_um n k` format (`n := 1-delta`, `k := beta`), verified
loadable by `t1_kk_core.load_nk` → 35.424–247.968 eV, ε₂ ∈ [0.0310, 0.4568].
The 3σ columns are **not** carried into the repo file; use the upstream file
if the falsifier arm needs them.

### 3.2 OA verification (full chain, per the standing rule)

- **Unpaywall** `10.1364/oe.595748`: `is_oa: true`, `oa_status: gold`,
  `journal_is_in_doaj: true`, best location = publisher, `publishedVersion`,
  `license: cc-by`.
- **OpenAlex**: same DOI, open, Optics Express.
- **Semantic Scholar**: `openAccessPdf.status = GOLD`, `license = CCBY`.
- **Europe PMC**: indexed (PMID 42596461), no PMC full text.
- **Access note, not a paywall:** `opg.optica.org` returns a **Radware
  bot-mitigation captcha page (HTTP 200)** to automated fetches. That is a
  *bot wall*, exactly the class the project rule warns about — **the article
  is fully open CC-BY.** The numeric data needed for the falsifier arm were
  obtained from PTB's OCDB mirror without touching the publisher site.

### 3.3 Cross-check against the model of record

Model of record (`scripts/t1_ir_eps_ixi.py`): **spine A** = Drude tail
(Schmitt-MS) + Schmitt-MS 0.06–6.2 eV + Hass-300C 6.2–10.2 eV + **Windt-1988
10.2–517 eV** + Henke >517 eV, KK-transformed to ε(iξ) then fitted to
Drude + 4 oscillators. The new dataset overlaps the **Windt** branch only.

ε₂ = 2nk on the OCDB grid vs spine-A's log-log-interpolated Windt branch:

| E (eV) | ε₂ OCDB | ε₂ Windt | ε₂ Henke | OCDB/Windt | OCDB/Henke |
|---|---|---|---|---|---|
| 35.42 | 0.4445 | 0.3892 | 0.5870 | 1.142 | 0.757 |
| 42.75 | 0.2694 | 0.2625 | 0.3982 | 1.027 | 0.677 |
| 51.23 | 0.4258 | 0.3911 | 0.4349 | 1.089 | 0.979 |
| 60.80 | 0.2499 | 0.3431 | 0.3481 | 0.728 | 0.718 |
| 64.87 | 0.3637 | 0.3264 | 0.3533 | 1.114 | 1.029 |
| 92.53 | 0.0887 | 0.0891 | 0.0870 | 0.996 | 1.019 |
| 144.17 | 0.0331 | 0.0306 | 0.0365 | 1.082 | 0.907 |
| 199.97 | 0.0360 | 0.0260 | 0.0350 | 1.382 | 1.027 |

**OCDB/Windt over the full overlap: median 0.9856, mean 1.0110, range
0.718–1.392. OCDB/Henke: median 0.8922, range 0.677–1.142.**

> **The ±30–40 % local excursions are a sampling artefact, not a
> discrepancy.** Windt-1988 contributes exactly **8 tabulated points**
> between 35.4 and 248 eV (37.9, 40.8, 48.4, 51.0, 72.3, 91.5, 108.8,
> 183.4 eV) against OCDB's 235. Log-log interpolation across an 8-point
> sampling of Ir's N₆,₇ edge region necessarily smears structure — which is
> precisely the paper's own headline claim ("previously unresolved
> fine-structure in the widely used optical data compilations"). **The
> load-bearing number is the median, 0.9856: our spine is 1.4 % high in the
> mean over a band it barely samples.**

### 3.4 Effect on ε(iξ) — the number that matters

Spine A rebuilt with the Windt branch **replaced by OCDB** over
35.42–247.97 eV (593 of 4000 grid points), same KK kernel
(`t1_kk_core.eps_ixi`), same Drude tail:

| ξ (rad/s) | ħξ (eV) | ε_A(iξ) | ε_OCDB(iξ) | change |
|---|---|---|---|---|
| 1.00e15 | 0.658 | 186.2015 | 186.2048 | +0.0018 % |
| 1.00e16 | 6.582 | 7.83348 | 7.83669 | +0.0409 % |
| 1.78e16 | 11.705 | 4.06106 | 4.06400 | +0.0722 % |
| **3.16e16** | **20.814** | **2.37720** | **2.37948** | **+0.0958 %** ← max |
| 1.00e17 | 65.821 | 1.25884 | 1.25970 | +0.0686 % |
| 3.16e17 | 208.1 | 1.04298 | 1.04384 | +0.0819 % |
| 1.00e18 | 658.2 | 1.00694 | 1.00712 | +0.0177 % |

Named points: **band median 7.58 eV → +0.0479 %**; **ξ_c(5 nm) 19.7 eV →
+0.0949 %**; **VC falsifier point 141 eV → +0.0931 %**.

**Interpretation.** The shift is (a) **≤ +0.1 % everywhere**, (b) **positive**
— the new measurement makes Ir marginally *stronger*, i.e. the floor
marginally *deeper*, so this is not even a one-sided-down risk — and (c) far
smaller than the systematics already on the ledger (Q-36's −0.322 orders;
Q-57's −0.30 ± 0.02; the ±0.089 P2 reflection-plane half-width). Since
d ln|E| / d ln ε < 1 for a Lifshitz gap, a +0.1 % ε(iξ) shift bounds the
floor move at **< 0.0005 orders**. **12.636 is unchanged at the 4th
decimal.** No re-pricing is warranted, and none is claimed here — §5 states
how to compute it properly if anyone ever wants the exact figure.

**This is the second independent external validation of the floor's Ir
ε(iξ)** (the first was Kim 2006, Q-57, max rel dev 0.15 over six decades).
Both were free by-products of scans aimed at something else.

---

## §4 refractiveindex.info audit — no missed handbook entries

Enumerated `database/data/main/Ir/nk/` on
`github.com/polyanskiy/refractiveindex.info-database` (GitHub contents API,
`main` branch, 2026-08-29):

| RII entry | in repo as | band |
|---|---|---|
| `Hass-300C.yml` | `hass-1967-ir-300c.txt` | 6.2–24.8 eV |
| `Hass-40C.yml` | `hass-1967-ir-40c.txt` | 6.2–24.8 eV |
| `Roberts.yml` | `roberts-1986-ir.txt` | 1.65–4.96 eV |
| `Schmitt-ALD.yml` | `schmitt-2022-ir-ald.txt` | 0.06–6.2 eV |
| `Schmitt-MS.yml` | `schmitt-2022-ir-ms.txt` | 0.06–6.2 eV |
| `Windt.yml` | `windt-1988-ir.txt` | 10.2–517 eV |

**Six entries upstream, six in the repo. Nothing missed. No Palik Ir entry
exists** (consistent with Q-52's finding that "NIST Palik" conflates two
publishers and has no entry for several of our materials). Saadeh 2026 has
**not** propagated to refractiveindex.info yet — it lives only in OCDB, which
is why the two-database check was necessary.

**OCDB status (closes prior action Z2):** the PyPI `ocdb` package at 0.2.1
(2026-01-26) ships **no** `Ir.txt`; the Ir data went live on the website with
the July-2026 upgrade and is downloadable directly. Peer OCDB entries measured
for comparison — Pt 10.0–18.0 nm (68.9–124.0 eV), Ru 8.0–23.75 nm
(52.2–155.0 eV), Mo 10.0–19.8 nm, Ni 10.0–16.0 nm, Co 8.0–25.0 nm, Ta
5.0–24.0 nm — **which is why the prior audit's inference "Ir ≈ 50–155 eV" was
directionally right and numerically wrong: Ir is the widest entry in the
database at 5–35 nm.**

---

## §5 Falsifier arm

The band-scoped falsifier is **not fired** and the arm below is therefore
**pre-registered but NOT executed** — it is the recipe for whoever gets a
10–25 eV Ir measurement, plus the (already-computed, negligible) arm for the
dataset that did arrive.

### 5.1 Arm A — executed: the Saadeh/OCDB 35–248 eV substitution

- **Test:** rebuild spine A with `data/materials/ir/ocdb-2026-ir.txt`
  replacing the Windt branch over 35.42–247.97 eV; recompute ε(iξ); if the
  band-median ε(iξ) moves by **> 2 %**, re-run `t1_floor_volumetric` on the
  record path and re-price.
- **Result: +0.048 % at the band median, +0.096 % max. Gate not tripped.
  Arm closed.** Reproduce with the substitution described in §3.4 (593 grid
  points, `t1_kk_core.eps_ixi`, spine-A tail).
- **F3 direction check:** the shift is *upward* in ε, i.e. it can only make
  |E| larger. It is +0.0005 orders at most and is **not** claimed as
  headroom; the floor of record stays 12.636.

### 5.2 Arm B — pre-registered: what a real 10–25 eV Ir measurement must do

The band carries **26.5 % of the floor energy** (2026-08-28 audit partition;
1–35 eV carries 83.00 % per P2) and is currently held by **exactly two
independent measurements**: Windt-1988 (spine A, e-beam film, reflectance vs
angle) and Hass-1967 (spine B, evaporated film, VUV reflectance). Weaver-1977
and Yang-2018 span it but are not in either spine. The pinned test
`test_spine_b_within_band_at_xic` asserts the two spines agree within **10 %**
at ξ_c — that 10 % is the *entire* current bound on the band.

**Falsifier statement (pre-registered):** a new measured Ir ε₂ over 10–25 eV
falsifies the model of record if, after substitution into spine A and KK
transform, **ε(iξ) at the 7.58 eV band median moves by more than ±10 %** —
the width the two existing spines already bracket. Below ±10 % the datum
*tightens* the band (report as a reduction of an assumed uncertainty, Q-57
precedent); above ±10 % it **re-prices** the floor and the number goes on the
ledger next to Q-36's −0.322.

**Escalate to Filip** only if the re-priced floor moves by **> 0.5 orders**
(the standing Q-34 escalation bar), or if the sign is *upward* by > 0.3
orders (a deeper floor is a claim, and claims get audited before they travel).

**Execution recipe** (any future owner, ~30 min CPU):
1. Drop the table into `data/materials/ir/` as `wavelength_um n k`.
2. Add a branch to `SPINES["A"]` in `scripts/t1_ir_eps_ixi.py` covering its
   range; run `python scripts/t1_ir_eps_ixi.py --validate` (19-gate battery,
   f-sum + spine-agreement gates will catch a bad table).
3. `python scripts/t1_ir_eps_ixi.py --fit` to refresh the closed-form
   constants, then `pytest foundry/tests/test_ir_dielectric.py -q` — note
   `test_material_blocks_registration_pinned` pins the SCUFF `MATERIAL
   IRIDIUM` block to the verbatim generator output, so a refit **must** be
   propagated to `run_t1_sweep.MATERIAL_BLOCKS` or the suite goes red. This
   is by design (2026-08-19 palette ruling) and is the tripwire that stops a
   silent ε change from reaching the solver.
4. Re-run the record path in `scripts/t1_adhesion_ceiling.py --check` and
   compare `u*(0.7, t*)` against 1.4559003e7 J/m³.

### 5.3 Adjacent finding worth one line — the method the RIG ask needs

**"Beyond the bulk: probing the EUV optical constants of nanoscale amorphous
silicon films", Opt. Express 33(25), 52978 (2025)**, DOI `10.1364/oe.578082`
— **Unpaywall: is_oa=true / gold / publisher / CC-BY**. Same DESY/PTB
synchrotron-reflectometry community as Saadeh. **5–50 nm thickness series**,
EUV reflectometry + XRR + TEM-EDX, reporting thickness-dependent optical
constants and near-edge deviations. It is a-Si, not Ir, so it changes no
number here — but it is a **published, OA, worked example of exactly the
protocol RIG-Q31-B specifies** (thickness series → reconstructed ε in the
EUV), demonstrated down to 5 nm by a group that has now measured Ir. **File
it against RIG-Q31-B as evidence the ask is routine for this community, and
as a candidate collaboration target.** It does not lower the RIG-Q31-B
sub-2 nm bar — 5 nm is still ~10× t\* — and it is not counted as Ir data.

---

## §6 Corrections of record

1. **Prior audit's Saadeh band inference superseded.** The 2026-08-28
   thin-film audit inferred "EUV — inferred ≈50–155 eV (see §3.1)" from OCDB
   peer entries. **Measured value: 35.424–247.968 eV.** The inference method
   (peer-entry proxy) was sound and its *conclusion* ("above the band") holds,
   but the numbers should be updated wherever they are quoted. Ir is the
   widest-range entry in OCDB, not a typical one.
2. **Prior action Z2 closed.** "Download the Ir entry from PTB OCDB once the
   July-2026 upgrade propagates" — done here; the PyPI package does **not**
   carry it, the website does. Route recorded in §1.6.
3. **Brief pointer correction (verify-briefs discipline).** The dispatch
   pointed at `scripts/t1_au_eps_ixi.py` for "what we currently assume" about
   Ir. That file is the **gold** reference; the Ir model of record is
   **`scripts/t1_ir_eps_ixi.py`** (spines A/B, `eps_ir_fit`, `XI_C`,
   `scuff_material_block`). `t1_au_eps_ixi` enters the Ir tests only through
   `test_ir_beats_au_below_crossing_only`. `t1_kk_core.py` was correctly
   cited and is the shared KK machinery.
4. **Standing repo flag, restated (not mine to fix):**
   `scripts/t1_kk_core.py` and `scripts/t1_au_eps_ixi.py` are still
   **untracked** in the working tree, so `t1_ir_eps_ixi.py` — and therefore
   `foundry/tests/test_ir_dielectric.py` — will not run from a clean
   checkout. Flagged by Q-52 on 2026-08-28; still open on 2026-08-29. The
   Q-50 owner should commit them.
5. **Method caveat added:** Crossref `query.bibliographic` is a
   DOI-resolution tool, not a discovery tool, for this class of query (§1.3).
   Its zeros must not be reported as gaps.
6. **New access-class note:** `opg.optica.org` is behind a **Radware
   captcha** that returns HTTP 200 with a captcha body. This is a *bot wall*,
   a third species alongside the known *login wall* (ACS, Q-57) and a genuine
   *paywall*. Chain that works for Optica: Unpaywall/OpenAlex/Semantic
   Scholar for OA status → the data host (OCDB, RII, CXRO) for the numbers.

---

## §7 Firewall & discipline

- **F1** no vacuum-energy-extraction claim. **F2** no thrust claim.
- **F3** exercised as a direction gate: the only numeric change this scan
  produces is **+0.096 % in ε(iξ)** (floor marginally deeper). It is
  explicitly **not** claimed as headroom; below the noise of every
  systematic already on the ledger, and the floor of record is left at
  12.636. No QI claim attaches (static, T = 0).
- **F4** no timeline stated or implied.
- **Reading discipline:** abstracts, metadata and public data files only. No
  publisher full text was downloaded; every OA verdict is an API verdict
  (Unpaywall / OpenAlex / Semantic Scholar), never a landing-page inference.
- **Central 12.64 / buildable 15.24 untouched. No frozen doc edited. No
  escalation.**

---

## §8 Next P3a cycle

**P3 watch stands — continue.** Recommended next scan **2026-11-29** (one
quarter), or immediately on any of these triggers:

| trigger | source to check |
|---|---|
| refractiveindex.info adds an Ir entry | GitHub `data/main/Ir/nk/` listing (§4) |
| OCDB publishes a second Ir dataset or a wider range | `ocdb.ptb.de/news` |
| `ocdb` PyPI ≥ 0.3.0 ships `Ir.txt` | `pypi.org/pypi/ocdb/json` |
| any new hit on OpenAlex O7 (9 papers in 3 years — cheap to re-run) | `("optical constants" OR "dielectric function") AND ("platinum group" OR iridium OR osmium OR rhenium)` |
| a 5d-metal VUV/EUV ellipsometry paper appears on arXiv | A1/A4 (currently zero, all time) |

**Cheapest high-value action if the band ever needs closing for real:** the
Elettra BEAR beamline (3 eV – 1.6 keV, reflectometry + polarimetry) spans
10–25 eV in one instrument, and the Saadeh consortium (DESY/PTB/HZB) has now
demonstrated the full inversion pipeline on Ir at 35–248 eV. **Extending
their own measurement downward is a smaller ask than commissioning a new
one** — a concrete, named collaboration route that did not exist before this
scan.
