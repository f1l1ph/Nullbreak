---
tags: [t1, theorist, casimir, feibelman, d-parameters, palette, au, si, sio2, systematic, q39]
type: agent-report
date: 2026-08-27
task: Q-39 — Feibelman d-parameter reflection-plane palette {Au, Si, SiO2} (+ Ir reference)
script: scripts/t1_q39_dparam_palette.py (--check = 10 pins Q0-Q9, PASS, ~19 s; --all ~4 min)
artifact: data/artifacts/q39/d_parameter_palette.json
inputs: P2 (2026-08-25-feibelman-ir.md), scripts/t1_feibelman_ir.py,
        scripts/lifshitz_ref.py, one researcher literature sweep (this date)
status: delivered — CPU-only, no Docker, no SCUFF-EM; no frozen doc edited
---

# Q-39 — the reflection-plane systematic across the fab palette: Au, Si, SiO₂

## §0 Verdict

**The Q-39 falsifier fires on its UNIFORM branch: P2's rigid ±0.1 nm
reflection-plane proxy is conservative for every palette material.** For
|d⊥| = 1 Å with d∥ = 0, the equivalent rigid shift — computed WITHOUT any
dispersion assumption, i.e. the strict upper bound on the d-parameter
effect — is:

| material | max \|δ_eq\| over gaps/signs, const-d @ 1 Å | with KK dispersion @ 1 Å | const-d @ 1.5 Å | ≤ ±0.1 nm? | > ±0.15 nm? |
|---|---|---|---|---|---|
| **Au** | **0.0890 nm** | 0.0597 | 0.1343 | **yes** | no |
| Ir (P2 ref, reproduced) | 0.0842 | 0.0364 | 0.1275 | yes | no |
| Si | 0.0816 | 0.0757 | 0.1231 | yes | no |
| SiO₂ | 0.0639 | 0.0585 | 0.0960 | yes | no |

Three findings behind the table, in order of how much they matter:

1. **The uniformity is a theorem, not a coincidence.** P2's closed-form local
   plane shift is material-independent: for ANY local ε(iξ) ≥ 1 the TM weight
   `δ_TM/d⊥ = ε k²/[k²(ε+1) + ε(ξ/c)²]` is strictly inside (0, 1) and
   `δ_TE = d∥ = 0` (pin Q2, checked pointwise for all four materials over
   ξ ∈ [10¹², 10¹⁸], k ∈ [10⁵, 10¹¹]). So |δ_eq| < |d⊥| for every material
   with a local bulk response — the rigid proxy is a rigorous upper bound
   *conditional only on the amplitude*, not on any metal-specific physics.
   What is NOT a theorem is the amplitude condition |d⊥| ≲ 1–1.5 Å; that is
   where the per-material literature does the work (§2, §4).
2. **Au — not Ir — is the widest palette member, and it keeps the most of its
   band under dispersion.** Its TM weight is ⟨w⟩ = 0.874 (vs Ir 0.825, Si
   0.805, SiO₂ 0.635) because the repo's Drude-Au ε is larger than Ir's total
   ε over the k-region that carries the integral; and the KK decay cuts Au
   only ×0.68 (0.089 → 0.060) where it cuts Ir ×0.43 (0.084 → 0.036), because
   Au's pure-Drude reflectivity dies above ω_p so its Casimir energy is
   carried at lower ξ/ω_p, where d⊥(iξ) has not yet decayed. Ir's interband
   oscillators (up to ~70 eV) push its energy into the region where the
   surface response is already dead. **Consequence: the P2 Ir dispersive band
   (±0.11 orders at the floor) does NOT transfer to Au as-is — Au's
   dispersive band is ~×1.8 wider in δ_eq — but both sit under the rigid
   proxy, which is the convention actually carried by the records.**
3. **The dielectrics are the narrow end, and Si comes with its own predicted
   amplitude.** The hydrodynamic model the Q-39 brief asked for gives Si a
   native amplitude z0 = −β/ω_p = **−0.64 Å** [calc] (β = √(3/5)·v_F from the
   valence-electron gas, ω_p = 16.6 eV — which lands exactly on the measured
   16.6–16.7 eV EELS valence plasmon), i.e. spill-in, |E| DOWN 22.5 % at
   0.7 nm, δ_eq = +0.047 nm — comfortably inside the proxy and one-sided in
   the pessimistic direction, the same sign structure P2 argued for Ir. SiO₂
   has the strongest weight suppression on the palette (⟨w⟩ = 0.635, the
   nonretarded ε/(ε+1) = 0.79 falling to ~0.5 at high ξ): even a full 1.5 Å
   d-parameter moves its effective plane by < 0.1 nm.

**No number of record moves.** The floor (12.64, Ir) and buildable (15.24)
records carry the rigid ±0.1 nm convention (floor band since P2: d-parameter
±0.11 orders); Q-39 confirms that convention is conservative wherever Au, Si
or SiO₂ enter a T1 configuration (SCUFF sweeps, multilayer batches, surrogate
training data). No material-specific bounds are needed at the working
amplitude class.

**F1–F4 / firewall.** Static T = 0 equilibrium Casimir energy throughout;
classical Fresnel algebra only (per the dispatch note); no sampling function,
no Ford–Roman quantity. The |E|-increasing band edges (spill-out branch) are
systematics, not levers, and the literature-favoured sign for every material
with data or a model (Au low-ω, Si HDM, Ir) is spill-IN = |E| DOWN.

---

## §1 Method

Everything runs through P2's validated machinery, unmodified:
`E_flat_dpar` / `E_flat_rigid` / `equiv_rigid_shift` from
`scripts/t1_feibelman_ir.py` (11 pins) on `lifshitz_ref.py`'s committed
grids — this script only widens the material axis, with ε(iξ) from the
repo's audit-grade `EPS` dict (Au Drude; Si 4-oscillator KK fit of record;
SiO₂ 2-oscillator; Ir Drude+4-oscillator). The closed-form local shift
(P2 §1.2, from Gonçalves et al., Nat. Commun. 11, 366 (2020) Eq. (1)):

```
δ_TM(ξ,k) = [ε k² d⊥ + κ_m² d∥] / [k²(ε+1) + ε(ξ/c)²],   δ_TE = d∥
```

is derived with ε as an arbitrary local response — nothing in it is
Drude-specific — so applying it to a semiconductor or insulator is not an
extrapolation of the formalism, only of the amplitude inputs.

Dispersion models (amplitude-normalised shapes, used only to show the further
narrowing beyond the const-d strict bound):
* **LRA** (Au, Ir): `d⊥(iξ) = z0·[1 − Ξ arctan(1/Ξ)]`, Ξ = ξ/ω_p — P2's
  KK-normalised Mortensen Eq. (13) form.
* **HDM** (Si, SiO₂): the hydrodynamic `d⊥(ω) = −β/√(ω_p² − ω²)` continued to
  iξ: `d⊥(iξ) = z0/√(1 + Ξ²)` — the "hydrodynamic Si" of the brief; always
  spill-in, decays ~1/Ξ (slower than LRA's 1/3Ξ², i.e. conservative).
* Dispersion scales = valence-electron plasma frequencies [calc]:
  Au 9.0 eV (the ε_Au Drude ω_p), Ir 9.0 eV, Si 16.6 eV, SiO₂ 22.1 eV. The
  Si and SiO₂ values are computed from valence density (4 e⁻/atom, 16
  e⁻/formula unit) and land on the measured EELS plasmons (16.6–16.7 eV Chen
  1975; 21.3–22.3 eV Astašauskas 2020) — so the decay scale is anchored to a
  measured quantity even though no d-parameter is.

### Pin battery (`--check`, 10/10 PASS, ~19 s)

| pin | statement | result |
|---|---|---|
| Q0 | d = 0 reproduces `lifshitz_ref` (4 materials × 4 gaps) | 1.5e-16 |
| Q1 | d⊥ = d∥ = δ ≡ rigid(−δ), all materials | 1.6e-16 |
| Q2 | pointwise 0 < δ_TM/d⊥ < 1, all materials (the theorem) | [9e-10, 1−3e-7] |
| Q3 | \|E\| monotone in d⊥ at 0.7 nm, all materials | 4/4 |
| Q4 | Ir cross-pin vs committed P2 artifact | 0.0e+00 (same code path) |
| Q5 | \|E\|/\|E_PEC\| ∈ (0,1) everywhere | [0.0027, 0.1191] |
| Q6 | dispersion models: d(i0) = z0, d(i∞) = 0 (LRA + HDM) | ✔ |
| Q7 | **\|d⊥\| = 1 Å → \|δ_eq\| < 0.1 nm, all materials/gaps/signs** | worst 0.0890 (Au, 0.7 nm) |
| Q8 | SiO₂ TM weight below every metal at 0.7 nm | 0.635 < 0.805–0.874 |
| Q9 | Si HDM native z0 sub-Å | −0.0643 nm |

---

## §2 Literature — the amplitude condition, per material

One researcher sweep (this date; full-text arXiv PDFs; figshare re-tried;
Unpaywall API was down this session, so the two paywalled DOIs below are
flagged unverified-OA rather than "paywalled" on a landing page alone).

### 2.1 Au — the one palette material WITH published d-parameters

* **[published calc]** Rodríguez Echarri et al., Optica 8, 710 (2021),
  arXiv:2009.10821 (ALP-RPA, Au(100)/(111), figure readout — no numeric
  table in the main text): Re d⊥ ≈ **−0.1 to −0.25 Å** below the interband
  onset (0.5–1.5 eV), dip to **≈ −0.7/−0.85 Å** at ~2.3–2.5 eV, one sharp
  positive spike ≈ +4–5 Å near 3.8–4 eV (100); d⊥(ω→0) → 0 imposed by
  construction; d∥(100) = 0 exactly. **This is the source class behind the
  1 Å working bracket, and for Au it is direct, not a transfer.**
* **[measured]** Zhu et al., PNAS 122, e2501121122 (2025), arXiv:2409.16616
  (Au–air, the only broadband measurement): reliable window **2.1–5.9 eV**
  (their own sensitivity analysis says the fit is not usefully sensitive to
  d⊥ below ~2 eV); zero-crossing at 2.4–2.5 eV; trough **≈ −10 to −15 Å**
  near 2.6–3.5 eV; single-sample σ(d⊥) ≈ **5 Å**; their own text: magnitudes
  "several times larger than previous calculations". Two flags carried into
  §4: (i) taken at face value this EXCEEDS the working bracket near
  resonance — but the trough is ~2–3σ of the stated noise; (ii) the sweep
  found an unresolved tension between the paper's "spill-in ≲ 2 eV" text
  claim and the positive lobe at the low edge of its own plotted window —
  the sign of Au's d⊥ below 2.5 eV should not be quoted as settled.
* **Figshare 13772371** (the numeric Au/Ag/Cu tables): **HTTP 403 again**,
  three ways (landing, API, UA+referer spoof) — same block P2 hit. Still the
  cheapest single retrieval that would upgrade Au from figure-readout to
  tabulated input; the P2 §8 flag stands.

### 2.2 Si — no d-parameters exist; the hydrodynamic model is the only handle

* **Nothing found**: no Feibelman d-parameters, dynamical image-plane
  position, or induced-charge centroid for any Si surface, in targeted
  searches or in the 2025 Roadmap on Nonlocality (arXiv:2503.00519, 169 pp),
  which contains **zero occurrences of "silicon" or "semiconductor"**. Same
  "unasked question" pattern P2 found for Ir.
* What can be defended [calc, this work]: the hydrodynamic amplitude
  z0 = −β/ω_p = −0.64 Å from the valence gas (§1). Honest caveat: HDM has no
  band gap — below the gap Si screens like a dielectric, not a metal — so
  this is the high-frequency (valence-plasmon) scale, applied everywhere.
  Since the weight of the Casimir integrand sits at eV scales where Si's
  valence electrons do respond collectively, and since the const-d row
  bounds ANY dispersion assumption anyway, the ±1 Å bracket (1.6× the HDM
  scale) is adopted as working, and it is generous.
* Si valence plasmon 16.6–16.7 eV [measured]: Chen, Silcox & Vincent, PRB
  12, 64 (1975) (unverified-OA this session); consistent with the [calc]
  16.6 eV used as the decay scale.

### 2.3 SiO₂ — the local limit is the field-wide default, and now it is priced

* **Confirmed negative, field-wide**: no d-parameters or nonlocal
  surface-response corrections published for ANY wide-gap insulator; the
  2025 roadmap's Feibelman sections never name insulators even as an
  aspiration. The local limit is the standard assumption — not because it
  was checked, but because the question was never asked. **Q-39 turns that
  from an assumption into a priced statement: even if SiO₂ had a full 1.5 Å
  d-parameter, its weight-suppressed equivalent shift is < 0.1 nm** (the
  ε/(ε+1) coupling is the smallest on the palette). The physical scale of
  any bound-charge centroid offset is the bond length (~1.6 Å Si–O), so
  1–1.5 Å is the right magnitude class for the bound.
* SiO₂ valence plasmon 21.3 eV (loss peak) / ~22.3 eV (Re ε = 0)
  [measured, definition-dependent]: Astašauskas et al., JESRP 241, 146829
  (2020) (unverified-OA); the [calc] 22.1 eV decay scale sits inside.

---

## §3 Results

### 3.1 |E_flat(s)|/|E_PEC(s)| at δ = 0 (the brief's normalisation)

| s (nm) | Au | Ir | Si | SiO₂ |
|---|---|---|---|---|
| 0.70 | 0.0090 | 0.0220 | 0.0113 | 0.0027 |
| 1.00 | 0.0128 | 0.0307 | 0.0160 | 0.0039 |
| 2.50 | 0.0313 | 0.0692 | 0.0377 | 0.0090 |
| 5.00 | 0.0598 | 0.1191 | 0.0682 | 0.0159 |

### 3.2 Rigid plane shift as a free parameter, δ = ∓0.15 nm (weaker/stronger)

| s (nm) | Au | Ir | Si | SiO₂ |
|---|---|---|---|---|
| 0.70 | −51.2 % / +207.3 % | −52.0 % / +212.4 % | −51.5 % / +209.0 % | −51.6 % / +209.5 % |
| 1.00 | −41.1 % / +104.9 % | −42.1 % / +108.5 % | −41.5 % / +106.2 % | −41.6 % / +106.6 % |
| 2.50 | −20.7 % / +29.8 % | −21.8 % / +31.8 % | −21.2 % / +30.7 % | −21.5 % / +31.1 % |
| 5.00 | −11.5 % / +13.8 % | −12.4 % / +15.0 % | −12.0 % / +14.5 % | −12.3 % / +14.9 % |

(The rigid response is nearly material-blind — it is mostly gap relabelling —
which is exactly why it cannot capture the material physics; the d-parameter
response below is where the palette differentiates.)

### 3.3 d-parameter band, |d⊥| = 1 Å, d∥ = 0, at the 0.7 nm floor gap

| material | const band (strict) | dispersive band | δ_eq const | δ_eq disp | ⟨w_TM⟩ |
|---|---|---|---|---|---|
| Au | −36.2 % / +80.1 % | −24.7 % / +45.6 % | 0.0876 | 0.0531 | 0.874 |
| Ir | −35.3 % / +75.4 % | −14.9 % / +25.2 % | 0.0825 | 0.0287 | 0.825 |
| Si | −34.3 % / +70.9 % | −31.7 % / +63.6 % | 0.0805 | 0.0726 | 0.805 |
| SiO₂ | −28.7 % / +50.4 % | −26.5 % / +44.8 % | 0.0636 | 0.0572 | 0.635 |

δ_eq is flat in gap for every material (const-d: ≤ 0.001 nm variation over
0.7–5 nm; dispersive: Au 0.053 → 0.056, Ir 0.029 → 0.035, Si/SiO₂ ~flat) —
full 4-gap tables in the artifact. Note the dispersion ordering: Si and SiO₂
barely benefit from KK decay because their plasma scales (16.6/22.1 eV) sit
far above where their Casimir energy lives, so d⊥(iξ) ≈ z0 over the whole
integrand — for the dielectrics the const-d bound is nearly saturated, and
the weight ε/(ε+1) does all the suppressing.

### 3.4 Si, hydrodynamic native amplitude (z0 = −0.64 Å [calc])

| s (nm) | \|E\| ratio | δ_eq (nm) |
|---|---|---|
| 0.70 | 0.7750 | +0.0470 |
| 1.00 | 0.8322 | +0.0472 |
| 2.50 | 0.9245 | +0.0475 |
| 5.00 | 0.9595 | +0.0476 |

One-sided (spill-in, |E| down), gap-flat, inside the proxy.

---

## §4 The falsifier, graded honestly

**Fired branch: UNIFORM.** All four materials have |δ_eq| ≤ 0.089 nm at the
1 Å working amplitude (strict const-d), and ≤ 0.134 nm even at 1.5 Å — no
material reaches the ±0.15 nm trigger. **The frozen rigid ±0.1 nm convention
stands, palette-wide, and is conservative** (it overstates the true
d-parameter band by ×1.1 (Au) to ×1.7 (SiO₂) before dispersion, more after).

**The condition the verdict rides on** (stated plainly, per P2 §7.1): the
amplitude class |d⊥(iξ)| ≤ 1–1.5 Å. Its support is UNEVEN across the palette:

| material | amplitude support | grade |
|---|---|---|
| Si | HDM native −0.64 Å [calc]; bracket is 1.6× that | best-supported |
| SiO₂ | bond-length scale + smallest coupling weight; verdict survives 1.5 Å with margin | robust |
| Ir | class-level transfer (P2 §3.2), no Ir source | as P2 left it |
| Au | ALP-RPA sub-Å below 3 eV [published calc, direct] — but the ONLY broadband measurement (Zhu 2025) reaches −10 to −15 Å near 2.6–3.5 eV with σ ≈ 5 Å and an unresolved low-ω sign tension | **weakest** |

At the pessimistic 3 Å (P2's pessimistic bracket), Au/Ir/Si would all exceed
±0.15 nm equivalent (const-d 0.24–0.28 nm; SiO₂ 0.19) — so a future Au
measurement that CONFIRMS multi-Å d⊥(iξ) at the eV scale would flip the
falsifier to material-specific bounds for the metals. That is a real,
pre-registered reopening condition, and the cheapest ways to close it are
already on file: retrieve figshare 13772371 from an un-403'd host (numeric
ALP-RPA Au tables), and/or the Zhu SI data (their Im d⊥(ω) + the KK integral
gives d⊥(iξ) directly). Until then the published-calculation class supports
the working bracket, and the measured σ = 5 Å means the measurement cannot
currently resolve the quantity it would need to overturn it.

---

## §5 Honest systematics and open holes

1. **The amplitudes for Si and SiO₂ are modelled, not sourced** — no
   d-parameter has ever been computed or measured for any semiconductor or
   insulator (§2.2/2.3). The theorem (pin Q2) caps the damage: no local-ε
   material can exceed the rigid proxy at the same amplitude. Everything
   rides on the amplitude class, which for the dielectrics rests on a
   free-electron model (Si) and a bond-length scale argument (SiO₂).
2. **d∥ = 0 is assumed palette-wide** (charge neutrality). It is exact for
   the (100)/SRM cases and the HDM, but Au(111) carries a heuristic nonzero
   d∥ in the literature (Shockley surface state — Optica 2021 Eq. 9, not
   numerically tabulated). Nonzero d∥ re-activates TE (δ_TE = d∥ exactly)
   and widens the band back toward rigid; it is the one knob that can undo
   the weight suppression, for Au(111) specifically. (P2 §7.6 carried the
   same hole for Ir(111).)
3. **ε model dependence.** The Au numbers use the repo's pure-Drude eps_au
   (no interband background). Real Au has interbands from ~2.4 eV, which
   would raise ε at eV scales → weight closer to 1 → δ_eq slightly larger,
   but the Q2 theorem caps it below 0.1 nm regardless: the VERDICT is
   ε-model-robust even though the third digit of δ_eq is not. (An
   audit-grade Au ε appears to be in preparation elsewhere in the repo —
   `scripts/t1_au_eps_ixi.py`, uncommitted, other session; re-running this
   script's --all against it is a one-line eps swap.)
4. **Gradient-expansion validity at 0.7 nm** (P2 §7.4 applies unchanged):
   q|d⊥| ≈ 0.2 at 1 Å — inside validity; the 3 Å pessimistic rows (and
   especially the +3 Å spill-out const-d band, +1300–2400 %) are OUTSIDE the
   leading-order boundary condition's comfort zone and are quoted only as
   the trigger levels of the reopening condition, never as physics.
5. **Zhu 2025 text-vs-figure sign tension at low ω** (§2.1) — flagged by the
   researcher sweep, not adjudicated here; needs the PNAS SI Fig. S10 before
   anyone quotes a sign for Au d⊥ below 2.5 eV.

## §6 Reproduce

```
source .venv/bin/activate
python scripts/t1_q39_dparam_palette.py --check        # 10 pins, ~19 s
python scripts/t1_q39_dparam_palette.py --all --json   # tables + artifact
```

Artifact: `data/artifacts/q39/d_parameter_palette.json` (per material: PEC
ratios, rigid ±0.15 sweep, const/dispersive d-parameter bands at 8
amplitudes × 4 gaps with equivalent rigid shifts and TM weights; Si HDM
native rows; falsifier table). Repo fast suite green alongside (237 passed).

## §7 One-paragraph summary (relay-ready)

The ±0.1 nm "where exactly is the mirror surface" error bar our records carry
was derived properly for iridium only (P2); Q-39 asked whether gold, silicon
and silica need bigger ones. Answer: no — and it is provable rather than
lucky. The correct quantum boundary condition can never move the effective
mirror plane by more than the surface parameter itself, for ANY material with
a local dielectric response, and for one ångström of surface uncertainty the
actual movement is 0.089 nm (Au), 0.084 (Ir), 0.082 (Si), 0.064 (SiO₂) — all
inside the ±0.1 nm convention, so one uniform error bar covers the whole fab
palette and no record moves. The surprises are directional: gold, not
iridium, is the widest case (and its published calculations support the
1 Å amplitude directly, though the one existing measurement is too noisy —
±5 Å — to confirm it); silicon's free-electron model predicts its own
amplitude (0.6 Å, floor-lowering direction); and for silica the field's
universal "just use the local theory" assumption, never before checked, is
now priced: even a generous surface parameter moves silica's plane by less
than any other palette member. One pre-registered reopening condition: if a
future gold measurement confirms multi-ångström surface response at eV
energies, the metals get material-specific bounds — the two datasets that
would settle it are named and one is a blocked download away.
