---
tags: [t1, casimir, iridium, thin-film, percolation, systematics, n8, literature, q31]
type: agent-report
date: 2026-08-26
run_date: 2026-08-26
task: Q-31 (TASK_QUEUE) — Altunin 2025 film-percolation cross-check on the N8
      volumetric floor. Find Ir-specific percolation thresholds for <5 nm
      films; recompute the N8 floor (volumetric u* with SRM + worst-variant
      tunneling) under a film-continuity constraint; report whether the floor
      moves and by how much; grade the queue falsifier.
author: nullbreak-physicist (Opus), with a literature-mining subagent pass
compute: CPU-only, no Docker. Driver `scripts/t1_ir_percolation_floor.py`
         (`--check` 10 gates PASS, ~2 min; `--all --json` ~35 min); artifact
         `data/artifacts/q31/ir_percolation_floor.json`. All energies on the
         N8 record path `u_of(s, t, tun="worst", srm=True)` imported verbatim
         from `scripts/t1_floor_volumetric.py` — that file was NOT modified.
status: delivered — recommends a re-priced systematic, NOT a change to the
        number of record
---

# Q-31 — Ir film percolation vs the N8 volumetric floor

**Verdict in one line.** Every measured percolation threshold for a
comparable metal film is *thicker* than N8's optimal 2.35-monolayer Ir film —
Pt sputtered at RT percolates at 1.0 nm, Ir by ALD at 3.1–12.1 nm — so the
record floor's film input is literature-disfavoured; but forcing the film to
be a **measured-continuous metal** at the record 0.7 nm gap costs only
**+0.05 to +0.84 orders** (u falls ×0.89 → ×0.14), which is a *sharpened
one-sided-DOWN systematic*, not a new number of record.

---

## 1. Brief, provenance and what this does / does not do

Q-25's literature watch flagged (F-2) Altunin et al. 2025: sputtered Pt films
are discontinuous island arrays below a ~1.0 nm percolation threshold. N8's
physics floor sits at gap s = 0.7 nm with an **unconstrained** optimal film
t\* = 0.5201 nm = **2.35 Ir(111) monolayers** (ML = 0.2217 nm), i.e.
class-level sub-percolation. N8 §7.5 already carries "bulk ε for a sub-nm
film" as a one-sided-DOWN systematic; Q-31 sharpens that from a caveat into
an existence argument with numbers.

**Framing — read this before the table.** The percolation constraint is an
**existence / validity statement about a model input**, not a new energy
term. Nothing in the Casimir physics changed. The claim is narrower and
harder: at t\* = 0.52 nm the film is not a metallic continuum, so the bulk
ε(iξ) that N8 feeds the transfer matrix is the wrong optical input, and the
true response of a 2.4-nm-wide island array lies somewhere **between vacuum
and the bulk-ε film** — i.e. the error is one-sided, and the record floor is
the optimistic edge. This is fully consistent with N8 §7.5 and with Q-25's
F-2 flag; there is no contradiction to resolve, only a magnitude to price.

The numbers in §5 are therefore **"the film must be a measured-continuous
metal" floors**: rigorous lower bounds on |u| for a stack whose film has a
literature-backed continuity certificate.

*Machinery.* `scripts/t1_ir_percolation_floor.py` imports `u_of`, `t_star`,
`C_LIGHT`, `D_ML_IR_NM`, `M_PERIODS`, `N_QUAD` from `t1_floor_volumetric` and
evaluates only the record path (worst-variant tunneling × SRM reflection-plane
shift, M = 24 periods, n = 64 Gauss–Legendre nodes per axis). Sanity gates
(all PASS, §5.1) reproduce the record before any constrained number is
reported.

---

## 2. Altunin et al. 2025 — extraction

**Citation.** Altunin et al., "Thickness Effect on Structural, Electrical,
and Optical Properties of Ultrathin Platinum Films," *Molecules* **30**(24),
4794 (2025). DOI 10.3390/molecules30244794. **OA confirmed** (MDPI gold OA;
PMC12735758).

**Deposition (Sec. 4.1).** Pulse-DC magnetron sputtering, four 2-inch
magnetrons, base vacuum 1e-6 Torr, working Ar 3e-3 Torr, 11.5 W/inch²,
0.10 nm/s, substrate at **room temperature**. Substrates: amorphous quartz
(JGS1) and amorphous-carbon TEM grids.

**Method (Sec. 2.3.1).** Four-probe DC resistance vs thickness, cross-checked
against SEM / AFM / TEM morphology and SAED structure.

**Quantitative thresholds (verbatim):**

> "The percolation threshold (the thickness at which the film becomes
> conductive) in the platinum films is determined to be reached upon
> achieving a thickness of 1.0 nm, which is in good agreement with the data
> obtained earlier, namely 0.83 nm in [63] and 1.3 nm in [65]."

> "SEM and AFM data show the platinum films with an average thickness of
> ~0.5 nm consist of individual platinum particles, with a lateral dimension
> of ~2.4 nm and a height of ~0.6–1.1 nm."

- **Island regime 0.2–0.7 nm** — the second quote is the load-bearing one for
  us: a *0.5 nm* Pt film is a 2.4-nm-wide particle array. N8's optimum film is
  0.5201 nm.
- **Percolation 1.0 nm**, literature band **0.83–1.3 nm**.
- **Near-continuity ~2.0 nm**: 95 % coverage, ρ = 142.8 µΩ·cm.
- **Full geometric continuity ~3.0 nm**: 100 % coverage.
- Bulk-like resistivity only by 20 nm (ρ = 23.6 vs bulk 10.5 µΩ·cm) — i.e.
  even a "continuous" film is not optically bulk for another decade in
  thickness.

**Growth mode / generality.** Mixed 2D/3D (Blackman–Wilding), coverage
exponent α = 0.82:

> "The value of the coefficient α = 0.82 obtained in this work is higher than
> the known literature data for gold (α = 0.64) and copper (α = 0.71)… which
> means that the platinum film becomes continuous at a lower thickness than
> gold and copper films."

Substrate generality is claimed only qualitatively ("…will be characteristic
of the initial stage of platinum film growth when sputtered onto **any**
amorphous substrates at room temperature"). **The paper says nothing about
iridium.**

**Error bars.** Lattice constant a = 3.92 ± 0.02 Å; no explicit uncertainty
is quoted on the 1.0 / 2.0 / 3.0 nm thresholds themselves (≈ ±0.2–0.3 nm can
be inferred from the two literature comparators).

---

## 3. Ir-specific literature — the thresholds exist, and they are all ALD

Q-31's prompt anticipated that no Ir threshold might be found. **It was
found, twice, both open access** — but with a method confound (§4).

**3.1 Schmitt et al., "Influence of Substrate Materials on Nucleation and
Properties of Iridium Thin Films Grown by ALD," *Coatings* **11**(2), 173
(2021), DOI 10.3390/coatings11020173. OA confirmed (MDPI gold).**
Method: ALD (MeCpIr(CHD) + O₂), four-probe / van der Pauw resistance plus
AFM/SEM vs cycle count, across nine substrates.

> "Percolation of the Ir layers… occurs between 75 cycles and 100 cycles
> [on non-conductive substrates], corresponding to about **3.1–5.2 nm** layer
> thickness or layer density of about **58 %–67 % of the bulk material**."

> "Ultra-thin (almost) closed Ir layers grow on a Ta₂O₅ seed layer after 100
> cycles corresponding to about 5 nm film thickness."

Al₂O₃ / HfO₂ seed layers strongly inhibit nucleation → higher effective
threshold. **3.1–5.2 nm ≈ 14–23 ML.** Confidence HIGH: direct Ir measurement,
quantitative, cross-validated by two independent probes.

The "58–67 % of bulk density" clause is a second, independent hit on N8: even
*at* percolation the ALD Ir film is a third short of bulk density, so bulk
ε(iξ) is still not the right input there.

**3.2 Han et al., "Oxidation Dynamics and Surface Chemistry of Iridium and
Iridium Oxide Films Grown by ALD Using O₂ and O₃," *Small* **21**(48),
2504724 (2025), DOI 10.1002/smll.202504724, PMC12674098. OA confirmed
(hybrid, CC BY-NC).**
Method: four-point probe (van der Pauw) resistivity vs thickness, four
process variants. Fig. 2e, Minimum Thickness for Conductivity (MTC):
Ir1 (O₂, 100 sccm, 8 s) = **12.1 nm**; Ir2 (O₂, 100 sccm, 30 s) = 9.2 nm;
Ir3 (O₃, 100 sccm, 5 s) = 7.1 nm; Ir4 (O₃, 500 sccm, 5 s) = **5.2 nm**.

> "An increase in oxidation potential (O₃ > O₂), pressure (flow rate), or
> exposure time (feeding time) facilitates nucleation, allowing thinner
> continuous films to form."

**5.2–12.1 nm ≈ 23–55 ML**, strongly process-dependent — a 2.3× spread from
oxidant chemistry alone, which is *real process dependence, not error bars*.
Confidence HIGH.

**3.3 Chung et al., *J. Phys. Chem. Lett.* **14**, 6614 (2023), DOI
10.1021/acs.jpclett.3c01369 — NOT open access** (Unpaywall `is_oa = false`,
no repository copy; abstract only). Abstract confirms Volmer–Weber isolated-
nanoparticle nucleation on oxides and that higher T + Al₂O₃ gives smaller,
denser nuclei → continuity at smaller thickness. A web-search synthesis
attributing "continuous, smooth Ir below 4 nm via a nucleation-promoting
layer" to this paper is **UNVERIFIED / INFERRED** and is not used as a number
here. Best unresolved lead.

**3.4 Mattinen et al., *Langmuir* **32**(41), 10559 (2016)** — likely closed;
abstract gives qualitative nucleation rankings only, no threshold.

**3.5 NASA/Athena Ir X-ray mirror coatings** (SPIE, paywalled, unverified) —
baseline 10–15 nm chosen for reflectivity/stress, **not** a continuity floor.
Not a useful analogue; explicitly discarded.

**3.6 Methodological caveat — thresholds are LOWER bounds.**
Kopnov & Gerber, arXiv:2503.01377 (2025, OA, read in full): in CoPd/GaAs the
*conductance-onset* threshold t_cR = 2.0 ± 0.2 nm understates the true
*geometric* continuity threshold t_c = 7.7 ± 0.1 nm — a factor ~4. Both the
Pt 1.0 nm and every Ir MTC number here are conduction-onset measurements.
**Every rung of the §5 ladder is therefore a lower bound on the thickness at
which the film is genuinely a continuum**, which pushes the constrained floor
further down, not up. One-sided, in the same direction as everything else in
this report.

**3.7 Analogue table**

| Metal | Threshold (nm) | Substrate | Method | Year | Source |
|---|---|---|---|---|---|
| Pt | **1.0** (islands 0.2–0.7; near-cont. 2.0; full cont. 3.0) | amorph. quartz / C, RT | sputter, 4-probe R(t) | 2025 | Altunin, *Molecules* **30**, 4794 |
| Pt | 0.83 | — | lit. comparator | earlier | ref [63] in Altunin |
| Pt | 1.3 | — | lit. comparator | earlier | ref [65] in Altunin |
| Au | perc. ~5–6.5; "continuous" ~10–20 | dielectric, RT | evaporation, R(t) | synthesis, UNVERIFIED | multiple |
| Ti | 2.7–3.1 ± 0.1 | — | in-situ ellipsometry | 2004 | PRB **70**, 195406 |
| **Ir** | **3.1–5.2** (14–23 ML); best ~5 (Ta₂O₅ seed) | 9 substrates | **ALD**, R(cycles) + AFM/SEM | 2021 | Schmitt, *Coatings* **11**, 173 |
| **Ir** | **5.2–12.1** (23–55 ML), process-dep. | oxide | **ALD**, 4-probe MTC | 2025 | Han, *Small* **21**, 2504724 |
| Ir | "<4" (INFERRED, abstract only) | Al₂O₃ nucleation layer | ALD, 2-T process | 2023 | Chung, *JPCL* **14**, 6614 (paywalled) |
| CoPd | conductance threshold ~4× thinner than true continuity | GaAs | R(t) + EHE | 2025 | Kopnov & Gerber, arXiv:2503.01377 |

---

## 4. Scaling assessment — can Pt's 1.0 nm be transferred to Ir?

**4.1 Wigner–Seitz / lattice scaling is a non-factor.** Ir fcc a = 3.839 Å →
r_WS ≈ 1.50 Å, d₁₁₁ = 0.2217 nm; Pt a = 3.9242 Å → r_WS ≈ 1.53 Å,
d₁₁₁ = 0.2266 nm. Atomic-volume ratio Ir/Pt ≈ 0.94, ML-spacing ratio ≈ 0.98 —
a **2–6 % correction**. A naive WS transfer of Pt's 1.0 nm gives Ir ≈
0.95–1.0 nm (≈ 4.3–4.5 ML). This is *not* used as the answer, because it is
swamped by §4.3.

**4.2 Surface energy and adatom mobility point in opposite directions.**
γ_Ir(111) ≈ 3.02–3.05 J/m² vs γ_Pt ≈ 2.30–2.49 (20–30 % higher → stronger
Volmer–Weber islanding → **higher** threshold); but Ir's much higher melting
point (2446 vs 1768 °C) → lower adatom mobility → denser nuclei → **lower**
threshold (the same trend that gives Pt α = 0.82 > Au α = 0.64 in Altunin).
**No defensible net sign from first principles.** (γ values are
secondary/derived MAEAM–DFT tabulations, not verified against one primary
source.)

**4.3 The dominant confound is deposition method, not material.** Every Pt
number in §2 is *sputtered*; every quantitative Ir number in §3 is *ALD*. ALD
nucleation on oxides is Volmer–Weber and far sparser than PVD, which is
exactly why Han's own MTC moves 5.2 → 12.1 nm on oxidant chemistry alone. The
Ir/Pt material difference (a few per cent) is an order of magnitude smaller
than the ALD/PVD method difference (a factor 3–12). **No sputtered or
evaporated Ir percolation measurement exists** (§7).

**4.4 Best transferable estimates.**
- Ir-specific, measured (ALD): central **~4–5 nm (18–23 ML)**; full defensible
  range **3.1–12.1 nm (14–55 ML)**.
- Sputter-analogy for Ir (Pt method-matched, INFERRED only, **not
  citation-backed**): **~1–2 nm (~5–9 ML)**. Treat as a speculative *lower
  edge* on any Ir PVD threshold, and remember §3.6 says even that is a
  conduction-onset lower bound.
- **Either way, every candidate threshold is far above N8's t\* = 0.5201 nm
  (2.35 ML).** The N8 optimum film is sub-percolation on any credible reading;
  it sits squarely inside Altunin's measured *island* regime (0.2–0.7 nm),
  where a nominally-0.5 nm film is a 2.4-nm-wide particle array.

---

## 5. The constrained-floor computation

### 5.1 Sanity gates (all PASS, run `--check`, 10 gates)

| gate | content | result |
|---|---|---|
| Q0 | record reproduction u(0.7, 0.5201) = **1.455900e7 J/m³** vs 1.4559e7 | dev 1.9e-7 |
| Q0 | orders = **12.6356** vs 12.636 | dev 2.9e-5 |
| Q1 | unconstrained t\*(0.7) = 0.52028 nm vs 0.5201 | dev 3.5e-4 |
| Q2 | u(0.7, t) monotone **decreasing** for t ≥ t\* over the whole ladder | PASS |
| Q3 | every constrained u ≤ the unconstrained record u\* (a constraint can only hurt) | PASS |
| Q4 | at fixed t = t_perc, u monotone **increasing** as s → 0.7 nm (t_perc = 1.0 and 5.2) | PASS |
| Q5 | t\*/s = 0.7433 @ 0.7 nm, 0.5969 @ 5 nm — matches M-03's 0.743 / 0.597 | PASS |
| Q6 | t\* = 2.35 ML < every ladder rung | PASS |

Q2 is what makes the constrained problem trivial in t: u is single-peaked at
t\* and falls monotonically above it, so **the constrained optimum in t sits
exactly on the constraint, t = t_perc**. Q4 is what makes it trivial in s: the
0.7 nm gap floor is granularity + adhesion physics (N8 §5) and is independent
of the film constraint, and u(s, t_perc) rises monotonically all the way down
to it. So *reading (1) below IS the constrained global optimum* (reading (2)
reproduces it, by construction).

For scale: N8's own carried film-continuity floor is 3 ML = 0.665 nm, giving
u = 1.4319e7 J/m³ = 12.643 orders — only **+0.007 orders**. N8's internal
continuity assumption is 1.5×–18× thinner than any *measured* threshold and
prices the effect **7×–120× too small**. That is the substantive finding of
this report.

### 5.2 The ladder

Record baseline: s = 0.7 nm, t\* = 0.5201 nm, u\* = 1.4559e7 J/m³ =
**12.636 orders** below 700 kg/m³.

Three readings per rung:
1. **u(0.7, t_perc)** — constrained floor at the record gap (= the constrained
   global optimum, per Q2/Q4).
2. **s_perc** — the gap at which the *unconstrained* optimal film first
   reaches t_perc, i.e. `t*(s_perc) = t_perc` (brentq, xtol = 0.02 nm).
3. **u(s_perc, t_perc)** — the floor if you insist the film be simultaneously
   percolating **and** at its own unconstrained optimum.

| t_perc (nm) | ML | class | u(0.7, t_perc) [J/m³] | orders | Δ vs 12.636 | s_perc (nm) | u(s_perc, t_perc) [J/m³] | orders | Δ vs 12.636 |
|---|---|---|---|---|---|---|---|---|---|
| — (record t\*) | 2.35 | *unconstrained* | 1.4559e7 | 12.636 | — | 0.700 | 1.4559e7 | 12.636 | — |
| 0.665 (N8 3 ML) | 3.0 | assumed | 1.4319e7 | 12.643 | +0.007 | — | — | — | — |
| **1.0** | 4.5 | Pt sputter perc. (analogue) | **1.2963e7** | **12.686** | **+0.050** | 1.471 | 1.6659e6 | 13.577 | +0.941 |
| **2.0** | 9.0 | Pt sputter near-cont. (analogue) | **9.1388e6** | **12.838** | **+0.202** | 3.136 | 1.6506e5 | 14.581 | +1.945 |
| **3.1** | 14.0 | **Ir ALD perc. onset (measured)** | **6.7026e6** | **12.973** | **+0.337** | 5.235 | 3.3599e4 | 15.272 | +2.636 |
| **5.2** | 23.5 | **Ir ALD closed / best MTC (measured)** | **4.3888e6** | **13.156** | **+0.520** | 10.115 | 4.1650e3 | 16.179 | +3.543 |
| **12.1** | 54.6 | **Ir ALD worst process (measured)** | **2.0371e6** | **13.490** | **+0.854** | 36.931 | 5.8743e1 | 18.030 | +5.394 |

(Δ positive = *more* orders below target = **worse**. u ratios to record:
×0.890 / ×0.628 / ×0.460 / ×0.301 / ×0.140.)

### 5.3 Reading the three columns

**Reading (1) is the answer.** +0.05 → +0.84 orders. The film-continuity
constraint costs **less than one order** everywhere, because u(s, t) is a
*shallow* function of t above t\*: going from 0.52 to 1.0 nm costs only 11 %
of u, because the extra film thickness both lengthens the period (bad) and
raises the reflectivity (good, and saturating). Those two effects nearly
cancel until the reflectivity saturates: |E_add(0.7 nm)| is 2.589e-2 J/m² at
t = 5.2 nm and 2.608e-2 at t = 12.1 nm (0.7 % apart), so above ~5 nm the film
is bulk-reflective, u ∝ 1/t with no compensation, and the cost finally becomes
appreciable — which is exactly where the ×0.14 / +0.85-order worst rung comes
from.

**Reading (3) is a strictly dominated design point and should not be quoted as
a floor.** It answers the brief's literal phrasing ("the gap where Ir reaches
the percolation thickness"), but insisting that the film also sit at its own
unconstrained optimum forces the *gap* open to 1.5–37 nm, and the gap is the
lever worth ×403 volumetrically (N8 §3). u(0.7, t_perc) > u(s_perc, t_perc) on
every rung, by 0.9–5.4 orders. The correct engineering statement is: **keep
the gap at 0.7 nm and pay for the thicker film**; t\* is a soft optimum, s is
not.

**Reading (2) = reading (1).** The s-scan over
s ∈ {0.7, 0.85, 1.0, 1.3, 1.8, 2.5, 3.5, 5.0} nm with
t = max(t\*(s), t_perc) is monotone-decreasing in s on every rung (verified,
`s_scan` block in the artifact), so the constrained global optimum is at the
gap floor. **Percolation does not move the optimal gap.**

**Incidental — M-03's t\*/s rule extended upward.** M-03 forensics recorded
t\*/s *rising* as the gap closes (0.597 / 0.743 / 0.940 at s = 5 / 0.7 /
0.5 nm). The s_perc solves here walk the same rule the other way, into the
retarded regime, and it keeps falling: t\*/s = 0.682 (s = 1.47), 0.638
(3.14), 0.592 (5.24), 0.514 (10.12), **0.328 (36.93)**. Reported as a
by-product, not as a number of record; it is the same `t_star` machinery on
the same record path, and it shows N2's "t\* ≈ 0.5 s" is only accidentally
right near s ≈ 10 nm for Ir.

### 5.4 The buildable point is untouched

The buildable number of record uses s = t = 5 nm with `tun=None` (confirmed
from `t1_floor_volumetric.record()`: `("a_buildable", 5.0,
FAB_MIN_FEATURE_NM, None, ...)`). Reproduced here: u = 3.6147e4 J/m³ =
**15.241 orders** (record 3.615e4 / 15.24).

- t_perc = 1.0, 2.0, 3.1 nm: **slack** — the 5 nm min-feature rule is already
  stricter than the threshold. **No change at all.**
- t_perc = 5.2 nm: **binds marginally** → u = 3.5747e4 J/m³ = 15.246 orders,
  **+0.0048 orders**. Two thousandths of the existing systematic width.
- t_perc = 12.1 nm (Han worst ALD process): binds → u = 2.3642e4 J/m³ =
  **15.425 orders**, **+0.184 orders**.

**The 15.24-order buildable number — the one quoted externally — is
percolation-safe** on every rung up to the 5 nm min-feature rule, and costs
0.005 orders at the best measured Ir ALD threshold. Only the pessimistic
12.1 nm ALD variant reaches +0.18 orders, and that is a *process choice*
(Han's own O₃/500 sccm recipe gets to 5.2 nm), not a physics limit. Worth
stating plainly to anyone reading the VC pages: **the constraint bites on the
physics-ceiling number, essentially not at all on the buildable number.**

---

## 6. Verdict, falsifier grading, and the number of record

### 6.1 Falsifier, graded as written

Queue text: *"if percolation threshold occurs above 0.7 nm, the floor shifts
higher (worse); if below 0.7 nm, the current floor assumption is still
defensible."*

**Graded as written: the falsifier FIRES on its "above" branch.** Every
measured threshold — Pt 1.0 nm sputtered, Ir 3.1–12.1 nm ALD — is above
0.7 nm. The floor shifts higher (worse) by **+0.05 to +0.84 orders**
depending on which threshold you accept.

**Distinction that must be recorded.** The falsifier compares the threshold to
*0.7 nm*, which in N8 is the **gap** s. A percolation threshold is a
constraint on the **film** thickness t. The two are different axes and the
comparison is a coincidence of numbers. The physically correct comparison is
threshold vs **t\* = 0.5201 nm**, against which every threshold is 1.9×–23×
too thick — the falsifier fires *harder* on the correct axis than on the
written one. And percolation says nothing whatsoever about the vacuum gap:
**s = 0.7 nm is untouched by this report** (it rests on granularity +
adhesion, N8 §5, and the Q4 monotonicity gate confirms 0.7 nm remains the
optimal gap under the constraint).

### 6.2 Should the number of record change? **No — the band should.**

Recommendation, with precedent: **P2** (Feibelman reflection plane) narrowed
the plane systematic ±0.38 → ±0.11 orders and left the central 12.64
untouched; **M-03 forensics** re-derived the whole floor, confirmed the
±0.13 Ir-ε band, and moved no number. Q-31 lands in the same class:

- **Central number of record UNCHANGED: u\* = 1.4559e7 J/m³ = 12.64 orders.**
- **N8 §7.5's film systematic is re-priced** from a qualitative one-sided-DOWN
  caveat with a 3-ML (0.665 nm, +0.007 orders) internal floor to a
  **quantified, one-sided-DOWN, literature-anchored band**:

  | reading | t_perc | floor | Δ orders |
  |---|---|---|---|
  | sputter-analogy bracket (physics-limit statement) | 1–2 nm | 12.69–12.84 | +0.05 … +0.20 |
  | **ALD process-of-record bracket** | 3.1–5.2 nm | 12.97–13.16 | +0.34 … +0.52 |
  | ALD worst process (pessimistic edge) | 12.1 nm | 13.49 | +0.85 |

**My call on the headline.** Quote the **sputter-analogy 1–2 nm bracket
(12.69–12.84, −0.05…−0.20 orders)** as the *physics-limit* film systematic,
and the **ALD 3.1–5.2 nm bracket (12.97–13.16)** as the *process-of-record*
systematic — and say which is which every time. Justification:

1. N8's floor is a **physics ceiling, not a device** (repo's own standing
   framing, `data/vc/2026-08-26-buildability-onepager.md`). A physics-ceiling
   statement should be constrained by the *best method anyone could use*, and
   PVD nucleates far denser than ALD. Charging the ALD penalty against a
   physics ceiling would import a process artifact into a fundamental bound.
2. But the sputter bracket is **INFERRED, not measured, for Ir** (§4.3–4.4).
   It cannot carry a headline alone. Hence the two-bracket presentation.
3. The ALD bracket is the honest number for anything anyone would actually
   *fabricate* today, and it is the one that belongs in a fab-facing document.

**Consistency check that makes this comfortable:** the repo already quotes a
"realistic 12.9–13.0" reading of the floor once N8's one-sided systematics are
charged (lever-roadmap audit, `literature_miner/2026-08-22`). The ALD-bracket
constrained floor is **12.97–13.16** — it lands *inside / just past* that
already-published realistic band. Q-31 does not create a new gap; it supplies
the first traceable, literature-anchored *reason* for a band the record was
already quoting on judgement.

### 6.3 Honest statement of what remains optimistic

Three one-sided-down effects are stacked here and **none of them is charged in
the record number**:

1. The record film (2.35 ML) is sub-percolation — priced above at
   0.05–0.84 orders.
2. Even *at* the ALD percolation threshold, Schmitt measures the film at
   **58–67 % of bulk density**, so bulk ε(iξ) still overstates it there
   (M-03 already named "the film-density deficit" as the dominant edge of the
   Ir ε band, needing a density measurement rather than an ε₂ measurement).
3. Every threshold quoted is a *conduction-onset* number, understating true
   geometric continuity by up to ~4× (§3.6).

Charging (2) and (3) is out of Q-31's scope and neither is quantifiable
without new data. But the direction is unambiguous: **the 12.64-order floor is
the optimistic edge of its own systematic band, and Q-31 moves the realistic
centre toward 13.0–13.2.** Still sub-order. Still not a mission-arithmetic
change: the ship gap remains ~13 orders and the portal gap ~30.

---

## 7. The documented gap → **RIG-Q31**

**No percolation study of sputtered or evaporated Ir exists.** Every
quantitative Ir threshold on the record (§3.1, §3.2) is ALD-grown; every
method-matched threshold (§2) is Pt. That single missing measurement is what
forces this report to carry a 1–12 nm ladder instead of a number.

**RIG-Q31 (proposed, cheap, standard).** R(t) percolation measurement of
PVD Ir on an amorphous dielectric.

- **Measurement.** DC four-point-probe / van der Pauw sheet resistance vs
  nominal thickness for magnetron-sputtered (and, as a second arm,
  e-beam-evaporated) Ir on amorphous SiO₂ or fused quartz at room temperature,
  0.2 → 6 nm in ~15 steps; AFM/SEM coverage on the same coupons.
- **Why it resolves the ambiguity.** It matches Altunin's method exactly, so
  the Pt→Ir comparison becomes material-only (a 2–6 % WS correction, §4.1)
  instead of material-plus-method (a factor 3–12, §4.3). One number replaces
  the whole ladder.
- **Cost/difficulty.** Standard thin-film metrology; a sputter tool with a
  calibrated QCM, a probe station and an AFM. No cryogenics, no synchrotron,
  no exotic sample prep. Days, not months. This is the cheapest open
  experimental question the T1 track has.
- **Second-priority add-on (higher value, higher cost).** X-ray reflectivity
  on the same coupons for **film mass density vs thickness** — this attacks
  the §6.3(2) density deficit, which M-03 already identified as the dominant
  edge of the Ir ε band. Density, not ε₂, is the binding datum.
- **Third arm, if funded.** Because conduction onset understates geometric
  continuity (§3.6), pair R(t) with a non-transport continuity probe (AFM
  coverage statistics, or the EHE-style approach of Kopnov & Gerber) so the
  reported threshold is a continuity threshold, not a percolation-of-current
  threshold.
- **Related open rig already on the books:** RIG-P2 (TD-DFT Feibelman
  d-parameters with explicit 5d electrons). RIG-Q31 is the *experimental*
  counterpart and is far cheaper.
- **Best unresolved literature lead:** Chung et al. 2023 (§3.3, paywalled) —
  possibly reports continuous Ir below 4 nm via a two-temperature ALD process.
  Worth an interlibrary/author request before commissioning anything.

---

## 8. F1–F4

- **F1 (vacuum energy extraction).** Not implicated. Every number here is a
  static T = 0 equilibrium Casimir energy density of a fixed configuration. No
  cycle, no extraction, no work claim.
- **F2 (reactionless thrust).** Not implicated. No propulsion claim; no
  momentum flux computed or asserted.
- **F3 (QI-violating results).** **No exposure, and the direction is
  protective.** No sampling time is introduced and no quantum inequality is
  evaluated — u is quoted as a static energy density, per N8's own convention.
  Moreover every constrained number in §5 is *smaller* in magnitude than the
  unconstrained record (gate Q3, enforced in `--check`: a constraint can only
  hurt), so this report can only move the floor **away** from any bound, never
  toward one. The N8 envelope gate (P7) is untouched — this driver adds no new
  energy term and calls only the frozen `u_of`.
- **F4 ("portal by <year>").** No timeline, no marketing claim. The mission
  arithmetic is *worse* by 0.05–0.84 orders after this report, and is stated
  as such.

---

## 9. Reproduction

```
source .venv/bin/activate
python scripts/t1_ir_percolation_floor.py --check          # 10 gates, ~2 min
python scripts/t1_ir_percolation_floor.py --all --json     # ~35 min
```

Artifact: `data/artifacts/q31/ir_percolation_floor.json` (ladder rows with
per-rung provenance, s-scans, s_perc brentq results, buildable block).
Frozen N8 machinery imported, not modified.

**Files**
- `scripts/t1_ir_percolation_floor.py` (new)
- `data/artifacts/q31/ir_percolation_floor.json` (new)
- this report (new)

**Not edited:** `scripts/t1_floor_volumetric.py`,
`data/research/agent_reports/theorist/2026-08-06-floor-volumetric.md` (N8),
STATE.md, `.claude/TASK_QUEUE.md`.
