# Literature watch — scan 2/4 (P3), thin-film ε(iξ) + sub-5nm Casimir

Date: 2026-08-25. Scope: arXiv/PRL/PRB/PRApplied/Nature journals, 2024–2026,
(a) Casimir sub-5nm metals, (b) ε(iξ) or ε(ω) of 2–4-ML metal films.
OA checked via Unpaywall/Crossref before calling anything paywalled.

## HIT 1 — Altunin et al., "Thickness Effect on Structural, Electrical, and
Optical Properties of Ultrathin Platinum Films", *Molecules* 30(24), 4794
(2025-12-16). DOI: 10.3390/molecules30244794. OA (MDPI, full text pulled via
PMC12735758 XML).

**Skim.** Experimental (TEM/SAED/SEM/AFM/spectrophotometry/4-point resistance)
study of Pt films 0.2–20 nm (1–100 ML, Pt 1 ML ≈ 0.2 nm). Quote: *"The
ultrathin films (0.2–0.5 nm) demonstrate high transparency, typical for a
discontinuous insular structure in which the substrate is partially
uncovered."* Percolation threshold (first conduction path) at ≈1.0 nm (≈5 ML);
films become "almost continuous" only at ≈2.0 nm, fully polycrystalline-3D
continuous by 3.0 nm. Growth mode at 0.2–2.0 nm is mixed 2D islands (amorphous-
like) + 3D crystalline nanoislands — not a uniform slab.

**Classification: MEASUREMENT INPUT, potentially sharpens toward REOPENS
(flag, not adopted).** Direction: pessimistic for the project's floor
geometry. The repo's 0.52 nm / 2.35-ML Ir film (N8 floor input) sits *below*
the percolation threshold measured here for the sibling 5d transition metal
Pt — i.e. a "2.35-ML film" may not be a coherent, well-defined dielectric
slab at all (island + bare-substrate mix), which is a *harder* problem than
"which ε to assign it" (N8's framing). This is a class-level transfer (Pt→Ir,
same caution as the P2 Feibelman report), not an Ir measurement, so it is
flagged rather than adopted — but it is a genuinely new, quantitative,
directly-on-point 2025 result that the floor-table owner should see. Does not
change the number of record; strengthens the case that N8's "bulk ε for a
sub-nm film" input is a one-sided-optimistic simplification (real answer:
film may not exist as continuum at all → effective response weaker still).

---

## HIT 2 — Akolzina, Kravets, Berdyugin, Grigorenko, "Optical Constants and
Optical Anisotropy of Ultrathin Gold Films", *Adv. Photonics Res.* (2024,
online 2023-11-02). DOI: 10.1002/adpr.202300238. OA (CC-BY, Unpaywall
confirmed).

**Skim.** Ellipsometry of Au films 3–50 nm (thinnest = 3 nm ≈ 15 ML at
0.2 nm/ML), Drude fits. Plasma frequency ≈ constant (~8.45 eV) down to 3 nm;
Drude relaxation time collapses from bulk ~14 fs to **~2 fs at 3 nm**
(confinement/surface-scattering effect); thinnest film (3 nm) better fit by
an anisotropic layer than isotropic.

**Classification: MEASUREMENT INPUT.** Direction: more loss (larger ε₂,
shorter τ) as thickness drops — consistent with, and a real anchor for, the
"real ultrathin-film ε is weaker/lossier than bulk" one-sided direction
already assumed for the floor. Does not reach 2–4 ML (thinnest data point is
~15 ML), so it does not directly source the repo's number, but it is the
closest OA experimental anchor for gold found this scan.

---

## HIT 3 — Fedorov & Teplinskaia, "Fast calculation of the permittivities of
gold thin films in the frequency range of 0–6 eV", *J. Chem. Phys.* 162,
214103 (2025-06-07). DOI: 10.1063/5.0257482. **Not OA** (Unpaywall: closed,
no repository copy found).

**Skim (abstract only, via Crossref).** Theory: quantum-well model (electron
motion in a 1D infinite well, Fermi's golden rule) for the out-of-plane ε⊥,
plus a DFT-interband + tabulated-bulk interpolation for the in-plane ε∥, for
Au nanofilms of orientation (001)/(110)/(111) and *any* thickness. States
"significant differences from the bulk gold permittivity," strong peaks in
Re/Im ε at 0–2 eV. Ships as a fast Python tool.

**Classification: MEASUREMENT INPUT (methodological).** This is exactly the
kind of first-principles ε(h,ω) machinery the project's floor needs for a
few-ML film — but for Au, real frequency only (would need KK/Matsubara
continuation to ε(iξ)), and gold, not iridium. Flagged as a candidate method
to adapt (or to email the authors about) rather than a sourced number. Full
text not obtained (paywalled); minimum film thickness in ML not confirmed
from the abstract.

---

## HIT 4 — Fedorov et al. (same group), "Fast calculation of plasmonic
metals nanofilms permittivity in THz–ultraviolet range", *J. Chem. Phys.*
164, 094106 (2026-03-07/02). DOI: 10.1063/5.0312178. **Not OA.**

**Skim (abstract only).** Extends HIT 3's method to Au, Ag, **and Cu**
nanofilms of any thickness; validated against experiment via Bruggeman
effective-medium theory for "several thin gold films."

**Classification: MEASUREMENT INPUT (methodological), narrow.** Same
caveat — free-electron "plasmonic" metals only (Au/Ag/Cu), explicitly *not*
Pt/Ir or any 5d transition metal. Confirms (again) that no group has yet
extended a first-principles ε(h,ω) thin-film method to Ir.

---

## HIT 5 — Citation check on Zhang & Ding, *PRL* 134, 146901 (2025)
(arXiv:2403.11849) via Semantic Scholar Graph API.

**Result: 1 total citation** (as of this scan): Beverungen, Reiche, Busch,
Intravaia, "Casimir-Polder interaction between atoms and hollow-core
fibers," arXiv:2512.11603 (2025) — atom-fiber Casimir-Polder, no d-parameters
for real metals, no Ir/Au/Pt thin-film content.

**Classification: CLOSED.** No follow-up work has yet built on the
Ir-relevant Feibelman↔Casimir mechanism since the 2026-08-25 P2 report.
Re-check next scan.

---

## HIT 6 — Yakubovsky et al., "Graphene-Inspired Wafer-Scale Ultrathin Gold
Films", *Nano Lett.* (2024/2025), DOI: 10.1021/acs.nanolett.4c04311; and
"Wafer-Scale Atomically-Thin Gold" (companion, *Adv. Sci.*,
DOI/URL: 10.1002/advs.76495). Both paywalled to the fetch tool (403); read
via search snippets only.

**Skim.** Fabrication (template-stripping + graphene-assisted transfer) of
continuous, transferable Au films down to a **minimum continuous thickness of
1.5 nm** (from 3.5 nm previous best), 6-inch wafer scale.

**Classification: CLOSED (weak corroboration).** No ε(iξ) reported in the
snippet-level material; relevant only as independent confirmation that
*continuous* few-nm metal films are hard to make at all — same qualitative
message as HIT 1 (Pt percolation), for gold. 1.5 nm Au ≈ 7–8 ML, still above
the project's 2–4 ML target.

---

## HIT 7 — Boström, Pal, Gopidi, Osella, Gholamhosseinian, Palasantzas, Malyi,
"Casimir-Lifshitz force variations across heterogeneous gapped metal
surfaces," *PRB* 110, 045424 (2024-07-12), and companion Pal, Osella, Malyi,
Boström, *Phys. Lett. A* 531, 130162 (2025) (arXiv:2406.08058).

**Skim.** "Gapped metals" here means **electronic band-gapped** (off-
stoichiometric semiconducting) materials, Teflon vs. metal **across a liquid
medium**, aiming at attractive↔repulsive switching — not physical vacuum
gaps, not sub-5nm, not thin-film ε(iξ).

**Classification: CLOSED.** Different meaning of "gap"; wrong regime
(liquid-medium, band-gap engineering) for this project's vacuum-gap floor
question.

---

## HIT 8 — Xu et al., "High-Resolution Casimir Force Sensing Across a
Superconducting Transition," arXiv:2504.10579 (submitted 2025-04, revised
2026-02).

**Skim.** On-chip superconducting nanomechanical platform, STM-based gap
control, area/separation ratio 3 orders of magnitude beyond prior work,
µPa force resolution. Gap scale and material (Nb/NbN?) not resolved from the
fetch (tool could not extract full text; abstract-only access attempted,
insufficient detail).

**Classification: CLOSED (insufficient info this scan).** Flag for a closer
read next scan if it turns out to reach sub-5nm gaps — its stated
area-to-gap improvement suggests it might, but this was not confirmed.

---

## HIT 9 — Ma, Takhistov, Iizuka, "Casimir Geometry as a Probe of Short
Range Forces," arXiv:2603.22413 (2026).

**Skim.** New-physics (Yukawa/fifth-force) bounds from Casimir geometry
(sphere-sphere vs. plate-plate), reaching λ ≲ 10 nm. Not about thin-film ε or
the floor's material systematics.

**Classification: CLOSED.** Off-topic for P3 (BSM constraints, not floor
inputs).

---

## Negative results (searches run, nothing new/on-point found)

- **"iridium ultrathin film optical constants / dielectric function 2024–2026"**
  — nothing dated 2024–2026. Only hit was Michaelis et al. REELS *Appl. Surf.
  Sci.* 2018 (bulk Ir, out of window) and a general Ir-properties review of
  uncertain/earlier date (LIDSEN *Recent Progress in Materials*). **No new Ir
  ε(ω) or ε(iξ) measurement/calculation found this scan — the "biggest
  un-modelled systematic" remains genuinely un-modelled in the literature.**
- **"d-parameter Casimir 2025" / citing Zhang & Ding** — exhausted (HIT 5);
  no second Feibelman-Casimir paper found.
- **"van der Waals to contact metallic gap tunneling 2024–2026"** — search
  surfaced only 2D-material (MoS₂/CNT) van-der-Waals-gap *tunneling
  spectroscopy* papers (different meaning: electronic tunneling across a
  vdW-bonded heterostructure gap, not the mechanical jump-to-contact/
  gap-shorting question). No new metal-metal jump-to-contact or gap-shorting
  measurement at sub-1 nm found this scan; N8/N3's tunneling-floor treatment
  (0.4–0.7 nm) stands unchallenged.
- **"Casimir extreme near field" / "sub-nm Casimir theory 2025 2026"** —
  nothing new specific to metal-metal sub-1nm static Lifshitz theory; hits
  were dynamical-Casimir (arXiv:2410.21420, finite-T near-field, different
  physics — F3-adjacent, not a floor input) and geometry-engineering papers
  (Nano Lett. 2025, sub-micron pillars) that don't reach sub-5nm gaps.
- **"quantum size effect thin film permittivity 2025"** — hits were either
  out-of-window (Al(111) DFT, arXiv:1404.5641, 2014) or general 2D-oxide
  band-gap papers unrelated to metals.

## Bottom line for the project

Nothing found this scan **reopens** any verdict (no enhancement mechanism at
small gaps, no QI-relevant result). Two genuine **measurement inputs**, both
pushing the same direction the project already assumes (one-sided down/
pessimistic on the floor):
1. Pt percolation data (HIT 1) suggests a "2.35-ML Ir film" may not even be a
   coherent continuum at that thickness — a harder problem than N8's
   "bulk-ε-as-upper-bound" framing already flags, but not yet Ir-specific.
2. Two new fast ε(h,ω) tools exist for Au (and Ag/Cu) nanofilms of any
   thickness (HIT 3, HIT 4) — a candidate method to eventually port to Ir,
   currently gated by cost/DFT input (same RIG-P2 gap the 2026-08-25
   Feibelman report already flagged). No group has done Ir.
No change recommended to the number of record (1.456e7 J/m³, 12.64 orders).
