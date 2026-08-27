---
tags: [literature, ir, film-eps, casimir, t1, n8, systematics, rig]
type: agent-report
date: 2026-08-27
filename-date: 2026-09-12 (brief-specified; see §0.1)
task: audit — does bulk Ir eps(i xi) extrapolate correctly to the N8 floor's
      0.52 nm film? Cross-ref Q-36 + Schmitt 2023; 2024-26 STEM-EELS/XAS
      sweep on <2 nm sputtered/evaporated Ir; price any >10 % eps2 divergence
inputs: N8 §7.5 (theorist/2026-08-06-floor-volumetric.md), Q-31
        (literature_miner/2026-08-26-ir-percolation-crosscheck.md), Q-36
        (coordinator/2026-08-27-film-eps-gap.md), m03-floor-forensics §4.1
        (frozen spectral weights), P2 Feibelman-Ir
compute: CPU-only, no Docker, no SCUFF-EM.
         scripts/t1_ir_film_eps_audit.py (--check 6 pins PASS; --all 155 s)
         -> data/artifacts/ir_film_eps_audit/audit.json
status: delivered
---

# Ir ultrathin-film ε audit — does bulk ε(iξ) survive down to 0.52 nm?

## §0 Verdict

**NO. Bulk Ir ε(iξ) does not extrapolate to the N8 floor's t\* = 0.5201 nm
(2.346 Ir(111) ML) film, and the failure is not a ±10–20 % error bar that
Schmitt-2023 already prices — it is a change of material class. Risk
direction is ONE-SIDED DOWN (the floor can only get shallower, never
deeper), so the record is the optimistic edge and F3 is not exposed. The
>10 % ε₂-divergence branch FIRES: the best measured Ir data at 1.6–2.0 nm
sits at 18–38 % of bulk density with n,k suppressed ~50–80 %, i.e. a
divergence of 60–80 %, not 10 %.**

Two things changed on the record as a result of this audit:

1. **Correction of a logged input.** Q-36 (and the comment block in
   `scripts/t1_film_eps_floor_sensitivity.py`) records Schmitt 2023's
   2.0 nm XRR density as **62 ± 9 % of bulk**. The primary source Table 1
   reads **4.1 ± 2.0 g/cm³**, i.e. **18 ± 9 %** of bulk (ρ₀ = 22.562 g/cm³,
   Arblaster 2010 — the paper's own reference). The 1.6 nm anchor
   (8.5 ± 2.0 → 37.7 ± 8.9 %) is correct as recorded. Re-run on the exact
   Q-31/Q-36 record path, the ALD-density-analogue bracket moves from the
   published **12.80–12.96** to **12.97–13.23** central
   (**12.89–13.49** on the ±1σ density edges).
2. **New evidence of sub-1 nm physics that no ε-scaling can carry.** Paul et
   al. 2023 (ACS AMI, `10.1021/acsami.2c22590`; arXiv:2212.08435) measure by
   XPS that an ALD Ir layer of **0.9 nm** flanked by oxide is only **68 %
   metallic / 32 % oxidic**, and that at **0.1 nm** the Ir is *entirely*
   Al–O–Ir–O–Al bonded — no metallic Ir at all. Their own conclusion:
   *"precisely controlled growth of an atomically thin Ir metallic layer
   (≈ 68 % metallicity) starting from about 1 nm."* At 2.35 ML **every Ir
   atom in the floor's film is an interface atom**; there is no bulk-
   coordinated Ir for a bulk band structure — and Ir's ε(iξ) over the
   floor's source band is 5d-interband dominated, i.e. a bulk-band quantity.

**Ruling (precedent P2 / Q-31 / Q-36 — bands move, centrals don't): the
number of record, u = 1.4559e7 J/m³ = 12.64 orders, STANDS.** The band on
this axis widens. The corrected central 2.0 nm rung (13.23) pokes **+0.07
orders above the top of Q-31's ALD process-of-record percolation bracket
(13.16)**, so Q-36's "entirely dominated, charge one never both" phrasing
is now only *marginally* true against that bracket; it remains true against
Q-31's full ladder (worst rung 13.490 at 12.1 nm). The move is +0.27 orders
on a band edge — below the 0.5-order escalation bar (Q-34 precedent).
**No escalation. Correction logged, band restated, central unchanged.**

**Literature result: NOTHING NEW.** No STEM-EELS, no valence-EELS, no
thickness-resolved XAS, and no ellipsometry of any kind exists for a
sputtered or evaporated Ir film below 2 nm, at any energy — 2024–2026 or
earlier. arXiv full-text search for `iridium AND "electron energy loss"`
returns **zero** records. Gap re-filed and upgraded: **RIG-Q31-B** (§6).

### §0.1 Filename / date note

The brief specified the filename `2026-09-12-...`. Today is **2026-08-27**;
the front-matter `date:` is the real work date and every number here traces
to a run executed 2026-08-27. The 09-12 stem is kept only because the brief
named it (it collides with no existing file).

---

## §1 What the repo already carried, and what this audit had to check

| record item | source | status after this audit |
|---|---|---|
| N8 §7.5: bulk ε for a 2.35-ML film is "the biggest un-modelled systematic", one-sided down | theorist/2026-08-06 | **UPHELD and sharpened** |
| Q-31: every measured percolation threshold is thicker than t\*; forcing continuity costs +0.05…+0.85 orders; bracket 12.97–13.16 (ALD process-of-record) | literature_miner/2026-08-26 | **UPHELD**, new independent Ir rung added (§4.3) |
| Q-36: transfer function shallow — χ×0.9 → −0.034 orders; ALD analogue 12.80–12.96; dominated by Q-31 | coordinator/2026-08-27 | **transfer function UPHELD; one input anchor CORRECTED** (§3); "dominated" now marginal |
| Q-36: no measured ε at t\* or in the floor's band for any metal | coordinator/2026-08-27 | **UPHELD** by an independent 2024–26 sweep (§5) |
| m03-forensics §4.1: floor median 7.6 eV, 90 % < 31.2 eV, ξ_c carries 0.77 % | theorist/2026-08-26 (frozen) | used as-is |

Everything below is priced over the real source band (~1–35 eV), never at
ξ_c = 141 eV, per the frozen forensics.

---

## §2 Is the Schmitt-2023 uncertainty "already baked in"? — No, for three
reasons

### 2.1 The dataset is not a film series; it is a nanoparticle series

The paper's own title is *"Linear and Nonlinear Optical Properties of
**Iridium Nanoparticles** Grown via Atomic Layer Deposition"* (Schmitt,
Paul, et al., **Coatings 13, 787 (2023)**, DOI `10.3390/coatings13040787`,
CC-BY; preprint arXiv:2210.05369). Verbatim from §3:

> "The initial Ir ALD thin-film formation follows the Volmer-Weber growth
> type. Similar to physical vapor deposition (PVD) processes, the small Ir
> NPs continuously grow, coalesce, form a coherent network, and finally
> form a closed ultrathin film. The size of the isolated NPs ranges from
> 2 – 20 nm."

> "While the system is in the NP growth regime, the optical constants are
> relatively low. As the Ir NP system approaches the percolation threshold,
> a significant rise in the optical constants can be observed."

So the 30- and 45-cycle samples that the repo quotes as "1.6 nm and 2.0 nm
films" are **isolated 2–20 nm Ir islands**, and the quoted thickness is an
XRR-fit *effective* slab thickness for an object that is not a slab. Using
their n,k as "the ε of a thin Ir film" is a category substitution, and the
paper says so.

### 2.2 The XRR density in that regime is a degenerate fit parameter, not a
measurement

Primary Table 1 (fused-silica substrate, thermal ALD), with
ρ₀ = 22.562 g/cm³:

| cycles | t_XRR (nm) | ρ_XRR (g/cm³) | ρ/ρ₀ |
|---|---|---|---|
| 30 | 1.6 ± 1.0 | 8.5 ± 2.0 | **37.7 ± 8.9 %** |
| 45 | 2.0 ± 1.0 | 4.1 ± 2.0 | **18.2 ± 8.9 %** ← repo had 62 ± 9 % |
| 60 | 3.0 ± 1.0 | 11.8 ± 1.0 | 52.3 ± 4.4 % |
| 75 | 4.0 ± 1.0 | 18.0 ± 1.0 | 79.8 ± 4.4 % |
| 100 | 5.7 ± 1.0 | 20.1 ± 0.5 | 89.1 ± 2.2 % |
| 150 | 8.7 ± 1.0 | 22.5 ± 0.5 | 99.7 ± 2.2 % |
| 200 | 11.7 ± 1.0 | 22.3 ± 0.2 | 98.8 ± 0.9 % |
| 400 | 24.7 ± 1.0 | 22.4 ± 0.1 | 99.3 ± 0.4 % |

Three things this table says that a "±10–20 % uncertainty" reading misses:

- **It is non-monotonic.** ρ *falls* from 8.5 to 4.1 g/cm³ as nominal
  thickness *rises* 1.6 → 2.0 nm. No physical film densifies backwards.
  That is the signature of the slab-model thickness–density degeneracy in
  an XRR fit to an island layer (note the thickness bar: ±1.0 nm on a
  1.6 nm sample is ±63 %). Pin **A4** in the audit script asserts this
  non-monotonicity so it can never be quietly smoothed over again.
- **The uncertainties are ±9 percentage points on a 18–38 % central**, i.e.
  ±24–50 % *relative*, not ±10–20 %.
- **Bulk density is only reached at ≳ 8.7 nm** — 17× the floor's film.

### 2.3 The measured band does not reach the floor's band

The SE instrument (SE850 DUV) runs **190–980 nm = 1.27–6.53 eV**. Per the
frozen m03 forensics §4.1, at s = 0.7 nm the floor's energy distribution
is 0–5 eV 37.1 %, 5–10 eV 22.1 %, 10–25 eV 26.5 %, 25–50 eV 10.2 %,
50–100 eV 3.3 %, >100 eV 0.77 %; median 7.6 eV. **At least 40.7 % of the
floor's energy sits strictly above 10 eV, where no thickness-resolved
optical measurement exists for any metal**, and the floor's *median* photon
energy (7.6 eV) is above the top of the only Ir thickness series. The
"ALD density analogue" therefore extrapolates a ≤6.5 eV observation across
the entire 6.5–35 eV region that carries most of the floor.

**Conclusion of §2: not baked in.** The Schmitt uncertainty is (i) larger
than stated, (ii) attached to nanoparticles rather than films, and (iii)
measured outside the band that matters.

---

## §3 Corrected transfer function — the numbers

Run: `scripts/t1_ir_film_eps_audit.py --all`, 2026-08-27, CPU-only,
155 s wall, artifact `data/artifacts/ir_film_eps_audit/audit.json`.
Path is byte-identical to Q-31/Q-36: `u_of(0.7, t, tun="worst", srm=True)`,
M = 24 periods, n = 64 GL nodes/axis, `eps_plate` override only. Record
reproduced to 1.9e-7 (pin A1). Six pins PASS.

The knob is the same linear-EMA proxy Q-36 used: χ = ε − 1 scaled by the
measured density fraction. `floor` = 12.64 − Δorders (orders below the
700 kg/m³ ship target; larger = worse).

| anchor | χ factor | u (J/m³) | Δ orders | floor | t\* re-opt |
|---|---|---|---|---|---|
| record | 1.000 | 1.4559e7 | +0.000 | **12.64** | 0.520 nm |
| Schmitt 8.7 nm | 0.997 | 1.4529e7 | −0.001 | 12.64 | — |
| Schmitt 5.7 nm | 0.891 | 1.3361e7 | −0.037 | 12.68 | — |
| Schmitt 4.0 nm | 0.798 | 1.2301e7 | −0.073 | 12.71 | — |
| Schmitt 3.0 nm | 0.523 | 8.9110e6 | −0.213 | 12.85 | 0.537 nm |
| Paul XPS metallicity @ 0.9 nm | 0.680 | 1.0901e7 | −0.126 | 12.77 | 0.530 nm |
| *(Q-36 rung being corrected)* | *0.620* | *1.0159e7* | *−0.156* | *12.80* | — |
| **Schmitt 1.6 nm** | **0.377** | 6.8853e6 | **−0.325** | **12.97** | 0.547 nm |
| Schmitt 1.6 nm, −1σ | 0.288 | 5.5449e6 | −0.419 | 13.06 | — |
| **Schmitt 2.0 nm (CORRECTED)** | **0.182** | 3.7680e6 | **−0.587** | **13.23** | 0.576 nm |
| Schmitt 2.0 nm, −1σ | 0.093 | 2.0570e6 | −0.850 | 13.49 | — |
| Schmitt 2.0 nm, +1σ | 0.270 | 5.2634e6 | −0.442 | 13.08 | — |

**Readings.**

- **The Q-36 transfer function itself is unchanged and still shallow.** The
  10 %-weaker branch is −0.034 orders; the measured-Au-supported channels
  (γ_FS ×7.9, ω_p² deficit) are −0.01…−0.03. Nothing in this audit touches
  those; the sputter/physics-limit bracket **12.65–12.67 stands**.
- **What changed is the deep end.** ALD-density analogue: **12.97–13.23**
  central (was 12.80–12.96), **12.89–13.49** on ±1σ.
- **t\* barely moves and recovers nothing** — re-optimisation shifts t\*
  from 0.520 to 0.530–0.576 nm and buys back ≤ 0.001 orders on every rung.
  Same behaviour Q-36 found; the floor is flat in t near t\*.
- **Every rung is smaller than the record.** F3-clean by construction: this
  ladder cannot deepen the floor, only shallow it (pin A5).
- **The ladder is unbounded below.** χ → 0 sends u → 0. That is *not* a
  physical bound; it is the sign that pure ε-scaling is the wrong model
  below percolation. The physically-bounded version of this systematic is
  Q-31's (force t ≥ t_perc), which is why Q-31 and not this ladder is the
  quotable band.

---

## §4 Is there NEW physics below 1 nm that no ε-extrapolation can carry?

Yes — at least four mechanisms, all one-sided down, none of which is a
scale factor on bulk χ.

### 4.1 Bonding / valence change (the strongest evidence, and it is direct)

Paul et al. 2023, *Atomically Thin Metal-Dielectric Heterostructures by
Atomic Layer Deposition*, **ACS Appl. Mater. Interfaces**, DOI
`10.1021/acsami.2c22590`; green OA **arXiv:2212.08435** (full text read).
Ir/Al₂O₃ ALD heterostructures, Ir sublayers from **0.1 nm (2 cycles) to
7.6 nm (128 cycles)**; XRR + GIXRD + HRTEM + XPS + SE + UV/VIS/NIR.

Verbatim XPS result:

> "The red curve illustrates a heterostructure with 16 cycles of Ir
> (≈ 0.9 nm) … A quantitative analysis shows an approximately **68 %
> metallic and 32 % oxidic chemical composition**. This chemical composition
> can be interpreted as about 16 % of oxidation along the Ir–Al₂O₃ interface
> on each side … **about 1–2 monolayers of Ir are assumed to be oxidized
> along the interfaces** with Al₂O₃ on both sides."

> "With further decreasing the Ir contribution (2 ALD cycles ≈ 0.1 nm) … we
> obtain a significant shift towards higher binding energies indicating the
> presence of an **Al–O–Ir–O–Al bonding state**. The bond length of Ir–Ir is
> about 2.7 Å; therefore, compositions having 2, 4, and 8 cycles of Ir
> mainly consist of **O–Ir–O bonded layers**, whereas with 16 cycles of Ir
> (0.9 nm), 2–3 metallic stacks are sandwiched between Ir–O bonded
> monolayers."

Conclusion section: *"We observed a precisely controlled growth of an
atomically thin Ir metallic layer (≈ 68 % metallicity) **starting from
about 1 nm**."*

**Arithmetic against the floor.** N8's film is 0.5201 nm = **2.346 ML**.
Paul measures **1–2 ML consumed per interface** by non-metallic bonding.
Two interfaces × 1–2 ML = **2–4 ML** — i.e. at t\* the interfacially-bonded
shells *meet or overlap*, leaving **zero metallic core**. The floor's film
is exactly at, or past, the thickness where Paul et al. say metallic Ir
stops existing.

**Honest scope limits on this evidence, stated plainly:**
- Paul's Ir is grown by thermal ALD at 380 °C with **molecular O₂ as the
  co-reactant**, against **Al₂O₃** neighbours. The oxidic shell is partly a
  chemistry of that specific process/neighbour pair. A PVD Ir film grown in
  UHV onto SiO₂ would not oxidise the same way. This is **not** a
  measurement of the N8 floor cell.
- What *does* transfer, process-independently, is the counting argument:
  at 2.35 ML there is **no bulk-coordinated Ir atom**. Ir's ε(iξ) over the
  1–35 eV band that carries the floor is dominated by 5d interband
  oscillator strength — a bulk-band-structure quantity. A 2–3 ML slab has
  quantum-well subbands, a narrowed d band and a modified 5d hole count, not
  bulk bands. The repo's audit-grade Ir ε(iξ) spine is built from 10–50 nm
  film and bulk data (Schmitt-MS/ALD, Hass, Windt, Henke, Yang REELS); none
  of it constrains a 2-ML slab.
- The surface half of this is already priced separately as P2 (Feibelman
  d-parameters, ±0.11 orders, literature-favoured half one-sided down). The
  bonding/band half priced here is **not** the same object and is not
  double-counted with P2.

### 4.2 Effective-medium ε is model-ill-defined at 0.52 nm — now measured,
twice, on Ir itself

Both Jena/Fraunhofer papers report that EMA **fails** on their own Ir
systems:

- Schmitt 2023 §3: *"the extinction profiles were not suitably predicted by
  the MG model … the large extinction coefficient of metallic inclusions and
  the resulting strong contrast in the refractive index to the host material
  lead to discrepancies in EMA theories."*
- Paul 2023: *"neither the BG model nor the MG model was able to accurately
  predict the behavior of the dielectric function of the [64:15]\*25
  heterostructure … the material models that estimate the closest match …
  have a **significantly lower Ir contribution than expected**."*

The second sentence is directionally important: the real heterostructure
behaves optically like one containing **less** Ir than it actually
contains. Under the linear-EMA proxy used in §3, that means the measured-
density χ-scaling is itself **optimistic** — the true effective χ sits
*below* the density fraction. This is the same sign as everything else here.

This is exactly the "sub-percolation film-ε is model-ill-defined" caveat
Q-36 carried from Hövel 2010 (Au), now confirmed on Ir by the two Ir papers
themselves.

### 4.3 Structure: the floor's film is deeply sub-percolation, and a new
independent Ir rung

Coverage, from Q-31's extraction of Altunin 2025 (sputtered Pt, RT,
θ = 0.50·t^0.82, percolation at t = 1.0 nm ⇒ θ_c ≈ 0.50):

| t (nm) | θ (areal coverage) | vs θ_c = 0.50 |
|---|---|---|
| **0.5201 (N8 t\*)** | **0.293** | **0.59×** |
| 1.0 | 0.500 | 1.00× (percolation) |
| 2.0 | 0.883 | near-continuous |

At the floor point the surface is ~29 % covered — a **41 % shortfall** on
the coverage needed to percolate, in the metal (sputtered Pt) that
percolates *earliest* of any comparable system. Altunin's morphology at
0.5 nm: islands **2.4 nm wide, 0.6–1.1 nm tall** — i.e. the islands are
*taller* than the nominal film is thick. A Lifshitz TMM slab of thickness
0.52 nm with a homogeneous ε is not an approximation to that object; it is
a different object.

**New Ir rung for the Q-31 ladder (independent method).** Paul 2023 locates
the effective **insulator-to-metal transition at Ir sublayer thickness
2–4 nm** (32–64 ALD cycles), by optics rather than by conduction. On the
Q-31 ladder that maps to **12.84–13.07**, which sits inside Q-31's ALD
process-of-record bracket (12.97–13.16) and above its Pt-sputter rung
(12.69). **Corroborating, not escalating.** Q-31's ladder is unchanged.

**One genuine piece of counter-evidence, recorded.** Paul et al. argue from
XRR (Bragg peak at 2.8° even for **2 cycles** of Ir) and HRTEM that Ir in
their heterostructure grows **layer-by-layer**, *not* Volmer-Weber, and
their STM shows **97 % coverage after 4 ALD cycles** on Au-coated mica. So
geometric continuity at sub-nm thickness is achievable in at least one
system. This weakens a *purely geometric* percolation objection — but it
does not help the floor, because the same paper's XPS says those continuous
sub-nm layers are **chemically O–Ir–O, not metallic Ir**. Continuous ≠
metallic. The ε objection survives the continuity counter-example.

### 4.4 Classical surface scattering (already priced, listed for completeness)

Fuchs–Sondheimer at t\* gives γ_s/γ_bulk = **7.86** (audit pin P5 of the
Q-36 script). Worth only **−0.021 orders** because the floor's source band
is interband-dominated. Unchanged; not the issue.

---

## §5 Literature sweep 2024–2026 — result: empty

Searched OpenAlex (full-text, `mailto` polite pool), arXiv API (HTTPS —
note the frozen lesson that `http://export.arxiv.org` 301s to a 0-byte
response that mimics "no results"), and web search. OA status checked
before any "inaccessible" call; both key hits turned out to be green-OA on
arXiv and were read in full from the preprint PDFs.

| query class | window | hits on <2 nm sputtered/evaporated Ir |
|---|---|---|
| STEM-EELS / valence-EELS + ultrathin Ir, dielectric function | 2023–2026 | **0** |
| arXiv full text `iridium AND "electron energy loss"` | all time | **0 records** |
| XAS / XANES / EXAFS + thickness-resolved Ir film | 2020–2026 | 0 (all Ir XAS hits are electrocatalysis: IrOx, single atoms, OER — different material, no film-thickness series, no ε) |
| Ir ALD ultrathin films | 2021–2026 | Schmitt 2021, Schmitt 2023, Paul 2023, Han 2025 — all already on the record or added here; **all ALD, none PVD** |
| PGM sub-2.5 nm optical constants, VUV | 2022–2026 | 0 for Ir; 0 for Pt (Q-36 finding re-confirmed) |
| adjacent class | — | Silver island→percolation IR optics (Coatings 13, 1910, 2023, `10.3390/coatings13111910`); 2D metals at the Å limit (Nature 2025, `10.1038/s41586-025-08711-x`) — class-level only, no Ir, no ε(iξ) |

**Nothing found. The gap Q-36 documented is confirmed by an independent
sweep and has not closed.** The two papers that *are* new to the record
(Paul 2023 full text; Schmitt 2023 primary Table 1) sharpen the problem
rather than resolve it: they are ALD, they are oxide-neighboured, and their
optical data stop at 6.53 eV.

**Sources used (all OA-verified):**

| ref | DOI / URL | OA |
|---|---|---|
| Schmitt, Paul et al., *Coatings* **13**, 787 (2023) — Ir NPs by ALD, 1.6–24.7 nm, XRR + SE | `10.3390/coatings13040787` · preprint arXiv:2210.05369 | gold (CC-BY) + green |
| Paul, Schmitt et al., *ACS Appl. Mater. Interfaces* (2023) — atomically thin Ir/Al₂O₃, 0.1–7.6 nm, XPS + XRR + HRTEM | `10.1021/acsami.2c22590` · preprint **arXiv:2212.08435** | green |
| Schmitt et al., *Coatings* **11**, 173 (2021) — Ir ALD nucleation vs substrate | `10.3390/coatings11020173` | gold |
| Han et al., *Small* **21**, 2504724 (2025) — Ir/IrOx ALD, min conductive thickness | `10.1002/smll.202504724` | gold |
| Altunin et al., *Molecules* **30**, 4794 (2025) — sputtered Pt 0.2–20 nm, percolation 1.0 nm | `10.3390/molecules30244794` | gold (PMC12735758) |
| Arblaster, *Platinum Met. Rev.* **54**, 93 (2010) — Ir ρ₀ = 22.562 g/cm³ | `10.1595/147106710X493124` | — |
| Hövel et al., *PRB* **81**, 035402 (2010) — EMT failure below percolation (Au) | arXiv:0904.4335 | green |

---

## §6 The gap, and the RIG filing

**RIG tracking note.** The repo has no dedicated RIG tracker file; RIG items
live as prose blocks in `STATE.md` and `.claude/SHARED_MEMORY.md`
(RIG-Q31, RIG-P2 precedent). This entry is therefore filed **here** as the
canonical text, with a pointer block added to `STATE.md`. `SHARED_MEMORY.md`
and `.claude/TASK_QUEUE.md` were dirty from concurrent sessions at commit
time and were **not** touched (T1-26 precedent).

### RIG-Q31-B — STEM-EELS ε(ω) of PVD Ir, 0.3–2 nm (UPGRADED to primary)

**Statement of the gap.** No measured ε(ω) — by any technique, at any energy
— exists for a sputtered or evaporated Ir film below 2 nm. The N8 floor's
optical input at t\* = 0.5201 nm is a bulk extrapolation across (i) a factor
3–5 in thickness beyond the thinnest measured Ir, (ii) a deposition-method
change (all Ir thin-film data is ALD; the floor assumes PVD), and (iii) a
factor ≥ 5 in photon energy beyond the top of the only thickness series.

**Why the priority changes.** Q-36 recommended XRR density first and gated
STEM-EELS on *"contingent on density < 70 % bulk"*. **That gate is now
pre-satisfied by literature**: the corrected Schmitt Table 1 puts ALD Ir at
**18–38 % of bulk density at 1.6–2.0 nm**, i.e. far below 70 %, three to
four times thicker than the floor point. A further XRR density measurement
would confirm a deficit already known to be large; what is *not* known — and
what the corrected ladder shows now spans **0.6 orders** (12.89–13.49) — is
the ε that deficit corresponds to over 1–35 eV. **STEM-EELS is promoted from
contingent follow-up to the primary ask on this axis.**

**Ask (one sample package).** PVD (magnetron-sputtered and/or e-beam) Ir on
amorphous SiO₂, thickness series **0.3 / 0.5 / 0.7 / 1.0 / 1.5 / 2.0 / 5 nm**,
capped in-situ against oxidation:
1. **Monochromated low-loss STEM-EELS**, cross-section, → loss function →
   KK → **ε(ω) over ~0–50 eV**. This is the only single-shot route that
   covers the floor's actual source band (median 7.6 eV, 90 % < 31.2 eV).
   ~$2–8k/sample, 4–8 wk, contract facility.
2. **XRR density + 4-point R(t) + AFM coverage** on the same coupons —
   retained, but now as *context* for the EELS, not as the gate.
   ~€1–2k total, ~2 wk, table-top.
3. **Plan-view HAADF-STEM** to settle continuity vs islands directly
   (Altunin-style morphology, but for Ir and for PVD).

**What each outcome does to the record.**
- ε(iξ) within 10 % of bulk at ≤ 1 nm → the sputter/physics-limit bracket
  **12.65–12.67** becomes the quoted band and the ALD analogue is retired as
  process-specific. Best realistic case; the floor does **not** improve past
  12.64 (direction is one-sided down; there is no branch in which this
  measurement deepens the floor).
- ε suppressed like the density → the band collapses onto a single number in
  **12.9–13.2**, and the repo's long-standing judgement-based "realistic
  12.9–13.0" finally has a direct measurement instead of an analogy.
- Film not continuous at 0.5 nm (expected, per §4.3) → Q-31's construction is
  the correct pricing and this axis is closed by it, permanently.

**Escalation rule (pre-registered).** If a measured PVD-Ir ε(iξ) puts the
floor beyond **13.14** (= 12.64 + 0.50, the Q-34 escalation bar), escalate to
Filip. Nothing in the literature ladder alone escalates: the corrected
central rungs reach 13.23 but rest on an ALD-nanoparticle density proxy
extrapolated 4× in thickness and 5× in energy, which is analogy, not
measurement.

**Relation to existing RIGs.** RIG-Q31 (4-point R(t), PVD Ir 0.2–6 nm on
SiO₂) is unchanged and remains the cheap continuity gate. RIG-Q31-B is its
promoted spectroscopic half. RIG-P2 (TD-DFT with explicit 5d electrons for
Ir d-parameters) is a *different* axis — surface response, not film response
— and the two are additive only in the sense that a 2-ML film has no
"surface plus bulk" decomposition at all; do not sum their bands.

---

## §7 Bookkeeping, firewall

- **F1** none — no energy extraction claimed or implied.
- **F2** none — no thrust.
- **F3** clean and exercised: every recomputed |u| in §3 is **smaller** than
  the record (pins A5, A6). This audit can only shallow the floor. No
  quantum inequality is approached, let alone violated; the object under
  audit is a static T = 0 Casimir energy density, and the QI ceiling is
  untouched by it.
- **F4** none — no timeline to capability appears here.
- Compute: CPU-only, no Docker, no SCUFF-EM, no solver runs. All numbers
  trace to `scripts/t1_ir_film_eps_audit.py` (2026-08-27, `--check` 6 pins
  PASS, `--all` 155 s) → `data/artifacts/ir_film_eps_audit/audit.json`.
- **Downstream flag (carried forward from Q-36, still owed):** M-03 feeds
  scuff-cas3D the *same bulk-Ir MATERIAL block* the TMM reference uses, so
  M-03 verifies the floor cell's numerics, not the bulk-ε assumption. This
  band rides on top of any M-03 verdict and must be quoted alongside it.
- **Suggested follow-up edit, not made here:** the comment block in
  `scripts/t1_film_eps_floor_sensitivity.py` (lines ~12–14) and the Q-36
  report both still say "62 ± 9 % at 2.0 nm". Those are frozen
  deliverables owned by the Q-36 session; superseded, not deleted, per repo
  convention. This report is the correction of record.
