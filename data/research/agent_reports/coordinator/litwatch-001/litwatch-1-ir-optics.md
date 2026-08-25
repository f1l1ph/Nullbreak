---
scan: 1 of 4
protocol: P3 lever roadmap literature watch
date: 2026-08-25
scope: iridium optical properties 2024-2026 (eps2, 10-25 eV, bulk-density),
       Feibelman d-parameters for Ir / any 5d transition metal
method: web search + arXiv API + OpenAlex API (no Docker, no repo code touched)
---

# Litwatch scan 1 — iridium ε₂(10-25 eV) and Feibelman d-parameters

## Context (why this scan exists)
Project's own audit (`data/research/agent_reports/literature_miner/2026-08-06-ir-promotion-audit.md`)
found the 5 nm-floor "Ir beats corrected Au" claim hinges on a
Windt(1988)-vs-Hass(1967) discrepancy in the 10.2–25 eV band (ξ_c(5 nm) =
19.7 eV sits there), giving central ×1.045, band [×0.994, ×1.231]. The
audit explicitly flagged: "the one measurement that would settle the 5 nm
floor: a modern ε₂ determination of bulk-density Ir over 10–25 eV
(the Windt-vs-Hass band). No such dataset exists; flagged as a literature
watch item." This scan re-checks that flag. P2
(`data/research/agent_reports/theorist/2026-08-25-feibelman-ir.md`)
separately closed the Feibelman-d-parameter question for Ir as of 2026-08-25
("no Feibelman d-parameters exist for Ir, or for any 5d transition metal").
This scan re-checks that too.

---

## Hits

### 1. Windt (1988) synchrotron reflectance — pre-existing, spine A (no change)
Windt, D. L. et al., synchrotron reflectometry of e-beam-evaporated Ir films,
EUV–soft-X-ray range (~10–1000 eV region, exact venue/DOI not re-verified
this scan — already the project's spine A). CLOSED. Pre-2024, already in
the project's dataset; resurfaces in every search as the standard EUV
mirror-coating reference. No update found.

### 2. Hass & Waylonis-class 1967 normal-incidence reflectance — pre-existing, spine B (no change)
Hass, G. et al. (1967), evaporated-film normal-incidence reflectance,
already the project's spine B over the disputed 6–25 eV band. CLOSED.
No newer measurement supersedes or reconciles it with Windt.

### 3. Lynch/Weaver-class 1972–1981 tabulations (via the LIDSEN review, see #6) — pre-existing (no change)
Weaver et al., near-IR to VUV (0.2–40 eV) optical constants of Ir, and
related 1966/1967/1972 filament/reflectivity papers. All pre-2024, already
either in or adjacent to the project's spine assembly. CLOSED.

### 4. Optical properties and excitation energies of iridium from REELS (2–200 eV)
ScienceDirect, *Applied Surface Science* (title: "Optical properties and
excitation energies of iridium derived from reflection electron energy
loss spectroscopy spectra"), DOI resolves via
`S016943321831643X`. Combined experiment (REELS) + DFT comparison of
resonance energies, spanning 2–200 eV — covers the 10–25 eV band via a
completely independent method (electron energy-loss, not photon
reflectometry). Publication year predates 2024 (this is the same paper
cited as ref [24] in the LIDSEN review, published earlier than the
review's 2022 date — not a 2024–2026 hit; flagged here because it is the
closest thing to an independent third method in the disputed band, and is
apparently NOT one of the two spines already in the project's assembly).
CLASSIFICATION: **MEASUREMENT INPUT** (worth checking against the audit's
spine A/B if not already used) — but NOT NEW (pre-2024), so out of this
scan's date window; flagging for the audit owner rather than as a fresh
literature-watch result.

### 5. "Optical, structural and functional properties of highly reflective and stable iridium mirror coatings for infrared applications" (Optica OME 12, 2022)
opg.optica.org/ome/fulltext.cfm?uri=ome-12-2-545. Covers 200 nm–20 µm
(i.e. ~0.06–6 eV) via spectrophotometry + FTIR + ellipsometry — below the
10–25 eV band of interest, and pre-2024. CLOSED, not relevant to the
disputed band.

### 6. LIDSEN "Recent Progress in Materials" iridium review
*Recent Progress in Materials* (LIDSEN), "Optical, Charge Transport,
Thermal, Magnetic, Plasmonic, and Quantum Mechanical Properties of
Iridium," DOI via lidsen.com/journals/rpm/rpm-04-04-019, **published
2022-10-12** (pre-2024, repeatedly surfaces as the top hit for every Ir
optics query because it is the only broad recent review). Uses an
extended Drude–Lorentz model fit (SPGM-assisted APCSA simulated annealing,
the same group's method previously applied to Pd, Zr, Rh) to **existing**
Weaver et al. data, with fitted oscillators at 11.10 eV and 19.43 eV
(inside the disputed 10–25 eV band) — but this is a re-fit of old
reflectivity data, **not a new bulk-density measurement**. No Feibelman
d-parameter content. CLASSIFICATION: **CLOSED** (re-parametrization of
pre-existing film data, not new physical measurement; already
qualitatively consistent with the project's spine assembly since both
draw on Weaver/Hass-era data).

### 7. Zhang & Ding, "Nanoscale Casimir Force Softening Originated from
Quantum Surface Responses," PRL 134, 146901 (2025)
Already in the project's inventory (P2 report). Confirmed via search: this
is the paper using Na+Ag Feibelman d-parameters for a Casimir-force
calculation — no Ir. CLOSED (no update).

### 8. Chen, Yang, Xie et al., "Broadband measurement of Feibelman's
quantum surface response functions," PNAS 122 (2025); arXiv:2409.16616
Already in inventory (Au–air ellipsometric measurement). Confirmed as the
most recent d-parameter *measurement* paper found anywhere in this scan
(submitted 2024-09-25, published PNAS 2025). No Ir, no 5d metals beyond Au.
CLOSED (no update).

### 9. Four 2024–2026 theory papers citing "Feibelman" (arXiv full-text/abstract search)
- Xue & Liu, "Perturbation theory of mesoscale plasmonic waveguide..." arXiv:2608.18856 (2026-08-19)
- Zolla, "Nonlocal Optical Response and Surface Susceptibilities: A Systematic Derivation via Spatial Moment Expansion," arXiv:2605.15716 (2026-05-15)
- Liu, "Fourier modal method and coordinate transformation method under nonclassical electromagnetic boundary condition..." arXiv:2506.22838 (2025-06-28)
- Liu, Yang & An, "Quantum surface effects on quantum emitters coupled to surface plasmon polariton," arXiv:2411.02990 (2024-11-05)

All four are methodological/theoretical (boundary-condition formalisms,
Maxwell-solver techniques, general nonlocal-response derivations). None
mention iridium or any 5d transition metal as subject matter per abstract
review; they use jellium or generic/noble-metal parametrizations as
worked examples, consistent with the P2 report's inventory. CLASSIFICATION:
**CLOSED** — methodology advances only, no new material-specific
d-parameter data for Ir or any 5d metal.

### 10. Roadmap on Nonlocality in Photonic Materials and Metamaterials, arXiv:2503.00519
Already read in full by P2 (2026-08-25); reconfirmed present in this scan's
searches as the standard reference. Mentions iridium zero times (per prior
full read). CLOSED, no update since P2.

---

## Negative results (searches that came up empty for 2024-2026 hits)

All of the following were run and returned **no** 2024–2026 papers on bulk
Ir dielectric function / ε₂ in 10–25 eV, or on Feibelman d-parameters for
Ir or any 5d transition metal:

- "iridium dielectric function 2025 ellipsometry EUV"
- "iridium optical constants 10-25 eV bulk"
- "Feibelman d-parameter iridium 2025"
- "Feibelman d-parameters 5d transition metal calculation 2025 2026"
- "arxiv iridium dielectric function optical properties 2024 2025 2026"
- "iridium epsilon2 interband transitions thin film ellipsometry"
- "iridium EELS loss function optical constants 2024"
- "iridium optical constants mirror coating XUV 2024 2025"
- "iridium optical constants Advanced Light Source beamline 6.3.2 reflectance 2024 2025"
- "Feibelman parameters platinum OR tungsten OR rhenium OR osmium first-principles TDDFT"
- arXiv API: `abs:iridium AND abs:dielectric` (all dates) — 2 hits total,
  both irrelevant (spintronics interface concentration; graphene
  intercalation), zero on optics
- arXiv API: `abs:Feibelman` sorted by date — 7 papers from 2024-2026 found
  and reviewed (item 9 above + the two already-known measurement papers);
  none touch Ir or 5d metals
- OpenAlex: "iridium dielectric function optical constants" filtered
  2024-01-01+ — 5 hits, all spintronics/perovskite/heterostructure
  materials-science papers, zero optical-constants papers
- OpenAlex: "Feibelman d-parameter" filtered 2024-01-01+ — hits were
  unrelated computational-chemistry/DFT papers using "transition-metal
  surfaces" in an unrelated sense (catalysis, oxide ion mobility);
  zero Ir/5d-metal Feibelman results

**Bottom line: as of 2026-08-25 (this scan), no modern bulk-density
iridium ε₂ measurement over 10–25 eV exists, and no Feibelman
d-parameter calculation or measurement exists for iridium or any 5d
transition metal.** Both verdicts from the project's own August 2026
reports (ir-promotion-audit.md and feibelman-ir.md) are RECONFIRMED, not
reopened, by this independent search pass. Neither the Windt-vs-Hass
10–25 eV discrepancy nor the Feibelman-for-Ir gap has closed.

## One item for the audit owner (not a scan finding, a pointer)
The REELS paper (item 4 above, Applied Surface Science, "Optical
properties and excitation energies of iridium derived from reflection
electron energy loss spectroscopy spectra," 2–200 eV) is pre-2024 so is
outside this scan's window, but it is worth the ir-promotion-audit owner
checking whether it was already folded into spine A/B — REELS is a third,
independent technique that could in principle adjudicate the Windt vs.
Hass split in the 10-25 eV band if it wasn't already used. This is a
pointer, not a new result — not chased further this scan per scope.
