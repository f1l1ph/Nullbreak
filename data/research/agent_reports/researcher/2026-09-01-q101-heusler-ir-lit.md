---
tags: [t1, researcher, casimir, materials, heusler, iridium, optics, q-101]
type: agent-report
date: 2026-09-01
task: Q-101 — Ir-Heusler / half-Heusler literature sweep (optical response)
---

# Q-101 literature scan: Ir-containing Heusler/half-Heusler optical data

## §0 Verdict

**No measured or DFT-predicted optical response (ε(ω), σ(ω), n/k, plasma
frequency, or reflectivity) was found, fetched, and verified for any
Ir-containing Heusler or half-Heusler compound.** One DFT paper claims to
report a dielectric function for an Ir-Heusler — **IrZrSb** (Amzaoued et
al., *Physica B* 2026, DOI 10.1016/j.physb.2026.418428) — but the journal
is closed-access (Unpaywall `is_oa: false`) and every fetch attempt on
ScienceDirect returned HTTP 403; the actual ε(ω)/n,k numbers could **not**
be verified from the primary source and are marked UNVERIFIED below. Every
other Ir-Heusler paper located (about a dozen, half-Heusler and
full-Heusler, spanning 2008–2026) reports only structural, elastic,
magnetic, and electronic-band-structure quantities (lattice constant,
formation energy, magnetic moment, half-metallic gap) — **zero** report
DC resistivity, plasma frequency, or any optical constant. This extends
the pattern already logged for Q-81 (lanthanides) and Q-99 (topological
Ir surfaces): materials-discovery DFT on Ir compounds essentially never
computes optical response, because the community driver is spintronics
(TMR/GMR/half-metallicity), not photonics.

For a class-typical bracket, the generic (non-Ir) Heusler optical
baseline **does exist and was found**: NiMnSb has a measured dielectric
tensor (Gao et al., PRB **59**, 9965, 1999) and PtMnSb/CoMnSb have
measured ellipsometric optical + magneto-optical constants (Lobov et al.,
*Phys. Met. Metallogr.* **113**, 113, 2012); both are APS/Springer
paywalled and their headline numbers here are relayed from search-engine
abstract snippets, not from a fetched primary PDF — flagged UNVERIFIED
throughout §3. Co2MnGa has a 2024 gold-OA optical-conductivity paper
(*Adv. Sci.*, DOI 10.1002/advs.202400247) that the fetch tool could not
retrieve past a Wiley 403 despite `is_oa: true` in OpenAlex.

## §1 Candidate table — Ir-Heusler / half-Heusler compounds found

VEC = valence electron count per formula unit, group-number convention
(Ir=9, Rh=9, Mn=7, Cr=6, V=5, Nb=5, P=5, Sb=5, Ti=4, Zr=4, Sn=4, Si=4,
Ge=4, Al=3, Ga=3, B=3, Sc=3). Half-Heusler (C1b) Slater–Pauling:
Mt = Zt − 18. Full-Heusler (L21, formula Ir2XY) Slater–Pauling:
Mt = Zt − 24, with Zt = 2×9 + VEC(X) + VEC(Y).

| Formula | Structure | a (Å) | VEC(f.u.) | Class (VEC rule) | Reported electronic state | Synthesized? | Optical data |
|---|---|---|---|---|---|---|---|
| IrMnSb | C1b | not fetched | 21 | metallic | metal (ambient P); half-metal above 47.8 GPa (predicted transition) | not established here | **NULL** |
| IrMnAl | C1b | not fetched | 19 | ~metallic | metallic in both spin channels (missing HMF); F-4̄3m→P-4̄3m transition at 5.6 GPa | not established here | **NULL** |
| IrMnGa | C1b | not fetched | 19 | ~metallic | antiferromagnetic, T_N≈60 K (per search summary, unverified); high Ir/Mn site disorder (neutron diffraction) | **yes — bulk** (calorimetry + neutron diffraction need real samples) | **NULL** |
| IrMnSn | C1b | not fetched (MP mp-11480: Mn–Ir 3.07 Å, Mn–Sn/Ir–Sn 2.66 Å bond lengths) | 20 | metallic | metal; pressure transition at 62.1 GPa (per search summary, unverified) | **yes — bulk** (calorimetry) | **NULL** |
| IrVSi | C1b | — | 18 | semiconductor (by rule) | no dedicated paper found | unknown | **NULL — no paper found at all** |
| IrTiSi | C1b | — | 17 | metallic (by rule) | no dedicated paper found | unknown | **NULL — no paper found at all** |
| IrTiP | C1b | — | 18 | semiconductor (by rule) | no dedicated paper found | unknown | **NULL — no paper found at all** |
| IrNbSn | C1b | not fetched | 18 | semiconductor | non-magnetic semiconductor, gap ≈0.72 eV (UNVERIFIED, from search summary not primary fetch); lowest Debye temp. of the {Co,Ir,Rh}NbSn family | unknown | **NULL** |
| **IrZrSb** (not in original list — found) | C1b | not fetched | 18 | semiconductor | indirect gap 1.33 eV (DFT) | DFT only | **claimed but UNVERIFIED** — paper says it reports dielectric function, closed-access, 403 on every fetch |
| Ir2MnAl | L21 (full) | 5.872–6.187 Å window for HM stability (UNVERIFIED — search summary) | 28 | Mt=4 μB (rule) ✓ matches reported 4 μB | half-metallic, minority gap 0.382 eV at Γ–X (UNVERIFIED — search summary; source blocked by bot-wall) | DFT only (per this paper) | **NULL** |
| Ir2MnGa | L21 (full) | not fetched | 28 | Mt=4 μB (rule) | claimed "metallic, 96% spin pol., 4.02 μB" — **could not confirm source; see caution note below** | unclear | **NULL** |
| Ir2CrAl | L21 (full) | not fetched | 27 | Mt=3 μB (rule) | half-metallic, minority indirect gap 0.195 eV (UNVERIFIED — search summary) | DFT only | **NULL** |
| Ir2CrB (bonus) | L21 (full) | not fetched | 27 | Mt=3 μB (rule) | "nearly half-metallic," gap 0.027 eV (UNVERIFIED) | DFT only | **NULL** |
| Ir2CrGa, Ir2CrGe (bonus) | L21 (full) | not fetched | 27 / 28 | Mt=3 / 4 μB (rule) | DFT paper exists (Phys. Solid State 2026), content not fetched (Springer login-wall) | DFT only | **NULL** |
| Ir2CrSi, Ir2CrGe, IrRhCrSi, IrRhCrGe (bonus) | L21 / quaternary | not fetched | 28 (Ir2Cr Z=Si/Ge); 28 (IrRhCr Si/Ge) | Mt≈4 μB (rule) | half-metallic ferromagnets, Slater–Pauling-consistent (CONFIRMED via direct fetch of Paudel et al. 2022) | DFT only (confirmed: "theoretical/DFT-only study") | **NULL — explicitly confirmed absent** ("No optical, dielectric, or conductivity measurements are reported") |
| Ir2YSi family, Y=Sc,Ti,V,Cr,Mn,Fe,Co,Ni (bonus; includes an Ir2VSi analog of the requested IrVSi) | L21 (full) | not fetched | varies | varies | structural/electronic/magnetic DFT screen (title only) | DFT only | **NULL** (not fetched, but title gives no optical scope) |
| IrCrMnZ, Z=Al,Ga,Si,Ge (bonus, quaternary) | quaternary Heusler | not fetched | — | half-metallic (predicted) | electrode material for MgO MTJ; ballistic spin-transport calc only, no bulk optical constants | DFT only | **NULL — confirmed via direct fetch** |

## §2 Per-candidate notes with sources

**IrMnSb** — J. Alloys Compd. first-principles study of Mn-based
half-Heuslers (DOI 10.1016/j.jallcom.2017.03.092, closed access,
Unpaywall confirms `is_oa: false`); also a dedicated structural/elastic
paper "Structural and elastic properties of the half-Heusler compounds
IrMnZ (Z=Al, Sn and Sb)" (*Mater. Chem. Phys.* 2008, DOI
10.1016/j.matchemphys.2008.10.038, closed access); also a Turkish
thesis "Kübik AlLiSi yapıdaki XMnSb (X=Au ve Ir)..." (DOI
10.25092/baunfbed.363737, 2017) covering structural/mechanical/dynamical
properties in the C1b (AlLiSi-type) structure. None of the three were
fetched past their abstracts; none report optical data per the abstracts
retrieved by search.

**IrMnAl** — arXiv:2410.07668, "Phase Transition and Magnetic Suppression
in Heusler Alloy IrMnAl" (fetched directly, full abstract confirmed):
GGA+U first-principles, pressure-induced F-4̄3m→P-4̄3m transition at
5.6 GPa, weak ferromagnetism in the high-P phase, calculated Curie
temperature (no value in abstract). **Explicitly no resistivity, optical,
or dielectric data** — confirmed by direct fetch, not a search summary.
Also present in the 2008 IrMnZ elastic paper above.

**IrMnGa** — enthalpy-of-formation measurement,
"Standard enthalpies of formation of selected XYZ half-Heusler compounds"
(*J. Chem. Thermodyn.* 2015, DOI 10.1016/j.jct.2015.07.016): ΔH_f(IrMnGa)
= −40.9 ± 1.7 kJ/mol-atom (calorimetry — genuinely synthesized bulk
sample; this specific number is from a search-summary, not fetched
directly, mark UNVERIFIED-secondary). Search summaries additionally
describe antiferromagnetism (T_N ≈ 60 K) and 62.6%/37.4% Ir/Mn
site-disorder from neutron diffraction (Matsumoto et al., cited
secondhand) — plausible but **not independently verified** here, no
DOI recovered for the neutron-diffraction paper itself.

**IrMnSn** — same 2015 enthalpy paper: ΔH_f(IrMnSn) = −29.4 ± 1.8 kJ/mol-
atom (UNVERIFIED-secondary, same caveat). Materials Project entry
mp-11480 ("MnSnIr") confirmed by direct fetch: cubic F-4̄3m, Mn–Ir bond
3.07 Å, Mn–Sn and Ir–Sn bonds 2.66 Å (DFT-relaxed structure; no lattice
parameter a or band gap surfaced in the fetched page — would need the
raw MP JSON API for that, not pursued further under the fetch budget).

**IrVSi, IrTiSi, IrTiP** — genuine literature nulls. Multiple targeted
OpenAlex/WebSearch queries ("IrVSi half-Heusler dielectric", "IrTiSi
Heusler thermoelectric", "IrTiP half-Heusler DFT") returned **zero**
dedicated hits; OpenAlex full-text search for "IrTiSi Heusler" and
"IrTiP Heusler" returned zero results outright (see §4).

**IrNbSn** — Osafile & Nenuwe, "Lattice Dynamics and thermodynamic
Responses of XNbSn Half-Heusler Semiconductors" (*J. Nigerian Soc. Phys.
Sci.*, DOI 10.46481/jnsps.2021.174, 2021; fetched directly — page gave
only the abstract, not the numeric tables). The abstract as fetched says
literature on IrNbSn is "scanty," confirms it is treated alongside
CoNbSn/RhNbSn, and states its Debye temperature is the lowest of the
three (favoring thermoelectric use) — but **no numeric values were
retrievable** from the fetched page. The band-gap value 0.72 eV and
"non-magnetic semiconductor" characterization came from the WebSearch
AI-generated summary of the same source and could **not** be
independently confirmed — VEC=18 for IrNbSn is at least *consistent*
with a semiconducting ground state by the standard half-Heusler rule.

**IrZrSb** (new find, not on the original candidate list) — Amzaoued,
Khattab, Zriouel, Mounkachi, Mabrouki, "Advanced Half-Heusler IrZrSb
compounds: unveiling electronic, optical, and tunable magnetic properties
for spintronic and optoelectronic applications," *Physica B: Condensed
Matter* (2026), DOI 10.1016/j.physb.2026.418428. Semantic Scholar
confirms title/authors/year/DOI but returns `abstract: null` (very recent
in-press article). Unpaywall: `is_oa: false`. WebFetch of the
ScienceDirect abs page returned HTTP 403 on every attempt (4 tries with
different URL forms). The only characterization available is a
WebSearch-engine-generated summary claiming: pristine IrZrSb is
semiconducting with an **indirect band gap of 1.33 eV**, and the paper
includes "detailed analysis of its optical properties including the
dielectric function" — **this is the single closest hit to the task's
target ("Ir Heusler with reported ε or n,k"), but it is UNVERIFIED: no
ε(0), ε_∞, ω_p, or n/k value was recovered from a primary source.** If
Filip/the physicist wants this pursued, the next step is a
paywall-bypass or library-proxy fetch of the DOI, or emailing the
corresponding author for a preprint — this report does not fabricate the
missing numbers.

**Ir2MnAl, Ir2MnGa** — "A study on magnetic, electronic, elastic and
vibrational properties of Ir2MnAl Heusler alloy for spintronic
applications" (*Mater. Res. Express*, IOP, DOI 10.1088/2053-1591/ab308b,
2019). Unpaywall confirms `is_oa: true` (bronze, publisher-hosted PDF),
but every WebFetch attempt on iopscience.iop.org was intercepted by a
Radware/PerimeterX bot-check page (`validate.perfdrive.com`) and could
not be completed within this session. Numbers relayed above (minority
gap 0.382 eV, HM-stable lattice window 5.872–6.187 Å, moment 4 μB,
ductility indices) come from a WebSearch AI summary of the same DOI and
are **UNVERIFIED against a primary fetch**. **Caution flag:** an earlier
WebSearch summary separately claimed Ir2MnAl and Ir2MnGa were
"established experimentally" with 96%/100% spin-polarization values,
attributing this to what looked like the paper "Electronic and magnetic
properties of iridium-based novel Heusler alloys" (*J. Magn. Magn.
Mater.* 2022, DOI 10.1016/j.jmmm.2022.169405). **This was checked by
direct fetch of the green-OA copy (osti.gov/biblio/1868478) and found to
be WRONG** — that paper is actually about **Ir2Cr(Si,Ge) and
IrRhCr(Si,Ge)**, a DFT-only study with no mention of Ir2MnAl/Ir2MnGa. The
"experimentally established" claim about Ir2MnAl/Ir2MnGa should be
treated as an unsourced/likely-fabricated search-engine artifact and is
explicitly **not** relied on anywhere in the JSON deliverable
(`synthesized: null` for both).

**Ir2CrAl, Ir2CrB** — "Ab initio investigation of structural, magnetic,
electronic, mechanical, and strain-dependent properties of full-Heusler
compounds Ir2CrZ (Z = B, Al)" (*AIP Advances*, DOI 10.1063/5.0317663,
2026, Unpaywall `is_oa: true`). WebFetch on pubs.aip.org returned HTTP
403 (not the bot-wall, a flat 403). Search-summary numbers: L21,
ferromagnetic ground state preferred, Ir2CrAl minority-spin indirect gap
0.195 eV (half-metallic), Ir2CrB nearly-half-metallic gap 0.027 eV;
paper cites an earlier ~2018/2019 LSDA study also finding Ir2CrAl
half-metallic (plausibly the IOPscience "Halfmetallicity, mechanical and
thermodynamic study on iridium based compounds," DOI not confirmed here).
No optical/dielectric/conductivity data mentioned anywhere in the search
summary — the paper's scope is explicitly structural/mechanical/strain.

**Ir2CrGa, Ir2CrGe** — "First Principles Study of Structural, Electronic,
Magnetic, and Elastic Properties of Ir2CrZ (Z = Ga,Ge)" (*Phys. Solid
State*, DOI 10.1134/s1063783425603133, 2026, Unpaywall `is_oa: true`).
WebFetch redirected to a Springer institutional-login wall
(idp.springer.com); not pursued further. No content verified beyond
title/DOI/OA-flag.

**Ir2CrSi, Ir2CrGe, IrRhCrSi, IrRhCrGe** — Paudel, KC, Adhikari, Zhu,
Ahmad, Chandra Kaphle, Paudyal, "Electronic and magnetic properties of
iridium-based novel Heusler alloys" (*J. Magn. Magn. Mater.*, DOI
10.1016/j.jmmm.2022.169405, 2022). **Fetched directly** via green-OA
copy at osti.gov/biblio/1868478. Confirmed: ab-initio study of chemical
formation, dynamical stability, electronic structure and magnetic
properties of Ir2Cr(Si,Ge) and IrRhCr(Si,Ge); several are half-metallic
ferromagnetic (100% spin polarization), Slater–Pauling-consistent, large
magnetic moments (no numeric values recovered from the fetched excerpt).
**Explicitly theoretical/DFT-only; explicitly no optical, dielectric, or
conductivity data reported** (direct quote from the fetched content:
"No optical, dielectric, or conductivity measurements are reported").

**Ir2YSi family (Y = Sc,Ti,V,Cr,Mn,Fe,Co,Ni)** — "Prediction of
structural, electronic and magnetic properties of full Heusler alloys
Ir2YSi (Y = Sc, Ti, V, Cr, Mn, Fe, Co, and Ni) via first-principles
calculation" (*AIP Advances*, DOI 10.1063/9.0000101, 2021). Title only;
not fetched. Includes Ir2VSi, the closest full-Heusler analog to the
requested IrVSi (which itself returned zero hits as a half-Heusler).
Scope per title is structural/electronic/magnetic; no optical data
expected or claimed.

**IrCrMnZ (Z=Al,Ga,Si,Ge)** — arXiv:2108.08501, fetched directly, full
abstract confirmed: quaternary Heusler electrode materials for MgO-based
magnetic tunnel junctions, Curie temperatures >1300 K for
IrCrMnAl/IrCrMnGa (mean-field estimate), spin-orbit-coupling effects on
band structure near E_F, ballistic spin-transport (majority-spin
conductance) calculations for the MTJ stack. **No lattice constants and
no standard bulk optical/dielectric/conductivity data — confirmed
absent by direct fetch of the abstract.**

## §3 Generic Heusler optical baseline (non-Ir)

This class-typical bracket exists in the literature and was located, but
**none of the primary sources were successfully fetched** (all paywalled
or bot-blocked); the numbers below are relayed from search-engine
abstract-level summaries and are marked UNVERIFIED-secondary throughout.
They are included per the dispatch instruction ("Ir-specific optical data
may be null and the physicist needs a class-typical bracket") rather than
as verified numbers for direct Lifshitz pricing.

- **NiMnSb** (C1b half-Heusler, half-metallic ferromagnet) — MEASURED.
  Gao, Woollam, Kirby, Sellmyer, Tanaka, Nowak, Moodera, "Dielectric
  tensor for magneto-optic NiMnSb," *Phys. Rev. B* **59**, 9965 (1999),
  DOI 10.1103/PhysRevB.59.9965. Unpaywall: `is_oa: false`; APS abstract
  page returned HTTP 403 on fetch. UNVERIFIED-secondary values from
  search summary: ex-situ spectroscopic ellipsometry over ~0.7–6.2 eV
  (a companion/earlier description in the same search thread also gave
  reflectance 50–50,000 cm⁻¹ ≈ 0.006–6 eV plus ellipsometry 0.5–4 eV —
  the two descriptions were not reconciled to a single source and may
  refer to two different papers by the same/overlapping author groups);
  diagonal dielectric component free-carrier (Drude) dominated below
  1.15 eV, interband-dominated above 2.0 eV; JDOS/optical-conductivity
  onsets at ≈0.6 eV and ≈0.2 eV (majority/minority channels); zero-
  frequency (DC) conductivity σ(RT) ≈ 14,000 S/cm → ρ ≈ 71 μΩ·cm
  (order-of-magnitude plausible for a Heusler half-metal, but **this
  specific number could not be traced to a fetched primary page** —
  treat as a rough class-typical DC conductivity, not a citable NiMnSb
  constant). No explicit ħω_p value was recovered.
  A companion measured paper, "Optical absorption and magnetooptical
  effects in the Heusler alloy NiMnSb" (*Phys. Met. Metallogr.* 2008,
  DOI 10.1134/s0031918x08120041, Unpaywall `is_oa: false`), was located
  but not fetched.

- **CoMnSb, PtMnSb** (C1b half-Heuslers) — MEASURED. Lobov, Makhnev,
  Kirillova, "Optical and magnetooptical properties of Heusler alloys
  XMnSb (X = Co, Pt)," *Phys. Met. Metallogr.* **113**, 113 (2012), DOI
  10.1134/S0031918X12020081, Unpaywall confirms `is_oa: false`.
  Search-summary description: ellipsometric measurement of optical
  constants and the transverse Kerr effect over ħω ≈ 0.1–5.0 eV (0.4–4.5
  eV specifically quoted for the Kerr channel). No numeric ε or n,k
  table recovered — UNVERIFIED-secondary, existence-only.
  Earlier landmark measurement for the class: van Engen, Buschow,
  Jongebreur, Erman, "PtMnSb, a material with very high magneto-optical
  Kerr effect," *Appl. Phys. Lett.* **42**, 202 (1983) — polar Kerr
  rotation measured 280–2000 nm (≈0.62–4.4 eV) at room temperature, peak
  double-Kerr-rotation >2.5° at 720 nm (≈1.72 eV). This is a genuine,
  famous, measured optical/magneto-optical dataset for a Heusler alloy —
  not fetched here (not attempted, would require AIP paywall access) —
  but its existence and the peak-rotation number are well established in
  secondary literature and used only as context, not as an ε(ω) value.

- **Co2MnGa** (L21 full-Heusler, Weyl/topological semimetal) — MEASURED,
  recent (2024). "Optical Conductivity and Photo-Induced Polaronic
  Formation in Co2MnGa Topological Semimetal," *Adv. Sci.*, DOI
  10.1002/advs.202400247. OpenAlex reports `is_oa: true` (gold,
  Wiley-hosted pdfdirect link) but WebFetch returned HTTP 403 on both
  the abstract page and the pdfdirect URL; PMC mirror
  (PMC11538699) was blocked by a reCAPTCHA interstitial. **No numeric
  values recovered at all** — existence confirmed via DOI/OpenAlex
  metadata only.

- **Co2MnSi, Co2FeSi, Co2MnGe** — magneto-optic (MOKE/QMOKE)
  spectroscopic characterization exists (e.g., a 2019 Bielefeld thesis,
  DOI 10.4119/unibi/2937503, "Quadratic magnetooptic Kerr effect
  spectroscopy of magnetic thin films with cubic crystal structure") but
  no ε(ω)/σ(ω)/ω_p numeric values were located or fetched for these
  specific compounds in this session — flagged as a further NULL for
  quantitative optical constants (qualitative MOKE-technique-availability
  only).

**Baseline take for the physicist:** the only semi-quantitative number
recoverable at all is the search-summary NiMnSb σ(RT) ≈ 1.4×10⁴ S/cm
(UNVERIFIED-secondary — do not treat as citable). No ħω_p was recovered
for any metallic/half-metallic Heusler, Ir-based or not. If a bracket is
needed for pricing, it will have to come from a primary-source fetch of
Gao et al. 1999 or Lobov et al. 2012 (both APS/Springer paywalled, not
accessible under this session's fetch tool) or from re-deriving ω_p from
a measured free-carrier density n and Ir/Mn/Co effective mass via
ω_p² = ne²/(ε₀m*) — no such n or m* was found either.

## §4 Queries run + nulls

WebSearch queries run (verbatim or close paraphrase):
"IrMnSb half-Heusler optical" · "IrMnSb half-metal DFT" · "IrVSi
half-Heusler dielectric" · "Ir2MnAl Heusler alloy properties" ·
"IrZrSb half-Heusler optical dielectric plasma frequency" · "Ir2CrZ
full-Heusler Ir2CrAl AIP Advances" · "IrTiSi Heusler thermoelectric OR
half-Heusler" · "IrMnSn IrMnGa Heusler synthesis" · "IrNbSn OR IrTiP
half-Heusler DFT" · "NiMnSb optical conductivity ellipsometry plasma
frequency measured" · "Co2MnSi Co2FeSi optical conductivity ellipsometry
Drude Heusler" · "NiMnSb "reflectance" "ellipsometry" optical
conductivity half-metallic thin film paper" · "PtMnSb magneto-optical
Kerr effect optical constants n k measured van Engen" · "NiMnSb
"14,000 S/cm" OR "14000 S/cm" optical conductivity" · ""IrMn" based
compounds Kerr rotation LSDA+U magneto-optical half-Heusler paper" ·
"IrVSb IrCrSb half-Heusler Galanakis Slater-Pauling half-metallic" ·
"Co2MnSi optical conductivity spectrum plasma frequency thin film
measured infrared" · "NiMnSb optical conductivity "free-carrier"
"interband" ellipsometry reflectance paper authors".

OpenAlex `works?search=` API queries run: "IrZrSb half-Heusler",
"Ir2CrZ full-Heusler", "Structural elastic properties half-Heusler
IrMnZ", "Optical and magnetooptical properties of Heusler alloys XMnSb",
"IrMnSb magneto-optical Kerr effect", "Ir2MnAl Ir2MnGa crystal structure
magnetic moment", "Ir2VAl Heusler" **(zero results — NULL)**,
"IrMnSb lattice constant half-metallic electronic structure",
"Electronic and magnetic properties of iridium-based novel Heusler
alloys", "Optical absorption magnetooptical effects Heusler alloy
NiMnSb", "magneto-optical Kerr effect Co2MnGa optical properties",
"IrTiSi Heusler" **(zero results — NULL)**, "IrTiP Heusler" **(zero
results — NULL)**, "IrMnGa enthalpy formation Heusler", "Ir2MnGa
crystal structure magnetic moment Kanomata" **(zero results — NULL)**,
"Ir2MnAl half-metallic strain stability band gap spintronics", "Ir2MnAl
Ir2MnGa elastic mechanical thermodynamic properties", "Ir2YSi full
Heusler first-principles Sc Ti V Cr Mn Fe Co Ni", "IrVSb IrCrSb
half-Heusler Galanakis Slater-Pauling half-metallic" (returned only
generic Slater-Pauling review papers, no Ir-specific hit — NULL),
"iridium manganese aluminium gallium Heusler alloy susceptibility"
(no relevant hit — NULL), "Physical Review Materials 3 104603 2019"
(returned unrelated battery/materials-policy papers — NULL, dead end).

Confirmed pure NULLs (zero papers found on any Ir-containing compound of
that exact formula, across both WebSearch and OpenAlex): **IrVSi,
IrTiSi, IrTiP, Ir2VAl**.

## §5 References

Primary sources fetched directly and confirmed (content used as stated
above): arXiv:2410.07668 (IrMnAl); arXiv:2108.08501 (IrCrMnZ);
osti.gov/biblio/1868478 = J. Magn. Magn. Mater. 10.1016/j.jmmm.2022.169405
(Ir2Cr(Si,Ge), IrRhCr(Si,Ge)); journal.nsps.org.ng article view for
10.46481/jnsps.2021.174 (XNbSn family, abstract only); OSTI dataset
1187872 / MP mp-11480 (MnSnIr structure).

Sources located (DOI/metadata confirmed via OpenAlex/Semantic
Scholar/Unpaywall) but NOT fetched past 403/bot-wall/login-wall:
10.1016/j.physb.2026.418428 (IrZrSb); 10.1088/2053-1591/ab308b
(Ir2MnAl); 10.1063/5.0317663 (Ir2CrZ B,Al); 10.1134/s1063783425603133
(Ir2CrZ Ga,Ge); 10.1016/j.jallcom.2017.03.092 (Mn-based half-Heuslers
incl. IrMnSb); 10.1016/j.matchemphys.2008.10.038 (IrMnZ Al,Sn,Sb
elastic); 10.1016/j.jct.2015.07.016 (formation enthalpies incl.
IrMnGa, IrMnSn); 10.25092/baunfbed.363737 (IrMnSb thesis);
10.1103/PhysRevB.59.9965 (NiMnSb dielectric tensor); 10.1134/
S0031918X12020081 (CoMnSb/PtMnSb optical+MO); 10.1134/
s0031918x08120041 (NiMnSb absorption+MO); 10.1002/advs.202400247
(Co2MnGa optical conductivity); 10.1063/9.0000101 (Ir2YSi family);
10.4119/unibi/2937503 (QMOKE thesis, Co2Mn-based films).

Historical / context-only (not fetched, well-known result cited via
secondary literature): van Engen et al., *Appl. Phys. Lett.* **42**,
202 (1983) — PtMnSb giant Kerr rotation.
