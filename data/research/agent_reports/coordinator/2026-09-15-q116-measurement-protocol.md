---
tags: [t1, experiment, casimir, metrology, protocol, q116]
type: design-study
status: active
date: 2026-09-15
work_date: 2026-09-02
task: Q-116 — cryo-SPM protocol to measure the T1 floor (Ir/vac/Ir @ 0.7 nm)
scripts: scripts/t1_q116_f3_check.py
artifacts:
  - data/artifacts/q116/f3_check.json
inputs:
  - STATE.md                                                        # frozen floor, finite-T bracket, Q-31
  - data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md # §2.1/§2.2 E_flat, p_z, eta, u*
  - data/research/agent_reports/coordinator/2026-08-29-poc-measurement-design.md # prior design, §1/§7/§8/§11
  - data/research/agent_reports/theorist/2026-09-03-p2-feibelman.md  # Q-105 d-parameter ruling
  - data/research/agent_reports/theorist/2026-08-31-finite-t-floor.md # Q-88 finite-T bracket
  - docs/qi-analysis.md                                              # §1.2 Ford–Roman SI convention
  - scripts/lifshitz_ref.py                                          # IR_WP / IR_G frozen Drude params
  - scripts/p3_watch_queries.json                                    # P3 area-B "sub-5-nm Casimir"
run: t1_q116_f3_check.py --check --aux  (2026-09-02, CPU-only, no Docker, 18/18 PASS, exit 0)
---

# Q-116 — measuring the T1 floor: a cryo-SPM protocol for Ir/vacuum/Ir at 0.7 nm

---

## §0 Verify-briefs corrections (repo precedent)

Fifteen brief claims checked against the frozen record. Eleven right, four wrong
or imprecise. Nothing in this report recomputes the floor.

| # | brief claim | verdict | frozen record |
|---|---|---|---|
| 1 | `E_flat = −2.77750e-2 J/m²` at 0.7 nm, Ir/vac/Ir, T = 0, film-like Drude γ = 3.39944e14 | **RIGHT** | `theorist/2026-08-29-p1-test1-tmuv.md` §2.1 (table at lines 160–171, §2.1 header line 158 — the brief's "line ~162" lands inside the table) |
| 2 | "2.198 % of the PEC value −1.2636 J/m² at the same gap" | **RIGHT** | same table, verbatim. Reproduced here as gate G3 (0.02198) |
| 3 | "the 5 nm record is 4.129250e-4 J/m²; do NOT confuse them" | **RIGHT**, and the warning is warranted — this is the fifth logged recurrence | Q-90 gate list; guarded here as gate G6 (ratio 67.26) |
| 4 | finite-T bracket 2.777452e-2 (film, 300 K) → 2.780095e-2 (film, 4 K) → ~2.788e-2 (bulk RRR limb) | **RIGHT**, at STATE.md line 56 as stated | `theorist/2026-08-31-finite-t-floor.md` |
| 5 | that report is "Q-68 / 2026-08-31 finite-T report" | **IMPRECISE** — two different items. Q-68 priced the **ε channel** with RRR as a free knob at T = 0 energies; the 2026-08-31 report (called **Q-88** in TASK_QUEUE L708, per Q-114 §verify-briefs) is the third pass and is the one that owns the bracket. The 2026-08-26 report priced the **Matsubara** channel only. Cite the 08-31 file. | STATE.md line 56; Q-114 |
| 6 | "u\* ≈ 1.456e7 J/m³ — see STATE.md line ~10 and Q-108 header ~line 22 for the convention and the Ford–Roman bound formula" | **WRONG PATH.** STATE.md line 10 is the Q-114 header and carries u\* only by reference. The Ford–Roman SI formula and `A = 3.7178e-62 J s⁴ m⁻³` live in **`docs/qi-analysis.md` §1.2, lines 54–71**, which Q-108 cites in its *frontmatter* (line 13), not in its §0 verdict at line ~22. Also: the nine-figure value is **u\* = 1.4559003e7 J/m³**; 1.456e7 is the rounded form. | `docs/qi-analysis.md` §1.2; `theorist/2026-09-03-p2-feibelman.md` |
| 7 | "Q-31 prices the metal/vacuum discontinuity systematic at +0.33…+0.52 orders (dominant)" | **RIGHT on the numbers** (12.973 = +0.337 at the Ir-ALD onset 3.1 nm; 13.156 = +0.520 at 5.2 nm) but **MIS-SCOPED for this task.** Q-31's own recorded distinction: *"the threshold constrains the FILM t, not the GAP s"*. A **bulk Ir(111) single-crystal** pair has no percolation rung at all. So the experiment proposed here does **not** test the +0.33…+0.52 systematic — that systematic belongs to the 0.5201 nm N8 *plate*, which this experiment does not build. See §2.4. | STATE.md L2214–2258 |
| 8 | "Q-111 / Schmitt 2023: no measured Ir film ≤ 4 nm reaches > 90 % bulk density; 89 % first at 5.7 nm" | **RIGHT on the density series** (18–38 % at 1.6–2.0 nm, 80 % at 4.0 nm, 89 % first at 5.7 nm). **Year UNVERIFIED**: the frozen Q-31 citation is *Schmitt 2021, Coatings 11, 173*; no "Schmitt 2023" appears in STATE.md. Treat "2023" as a brief typo until someone re-pins it. | STATE.md line 16; STATE.md L2226 |
| 9 | "the Feibelman/reflection-plane ambiguity (d⊥ ~ 0.05–0.1 nm) is already inside the ±0.1411 band (Q-105)" | **HALF RIGHT and materially misleading.** The band statement is right: ±0.1411 *is* the post-Feibelman band. But the **theoretical** reflection-plane shift for Ir at 0.7 nm is **δ_eq = +0.003385 nm — 3.4 picometres**, pinned to nine figures in `scripts/t1_feibelman_ir.py` (Q-24 pin P12). The "0.05–0.1 nm" figure is **Q-39's worst case** (*"\|d⊥\| = 1 Å maps to ≤ 0.089 nm equivalent shift palette-wide"*), not Ir's value. The brief overstates the theory-side d-zero ambiguity by ≈ 26×. The **experimental** d-zero problem is a separate and much larger thing (§5.4) and it is the real blocker — but it must not be justified by the theory number. | `theorist/2026-09-03-p2-feibelman.md` |
| 10 | "the retarded Casimir regime starts at ~ λ_p/(2π) ≈ 20–30 nm" | **RIGHT**, and now pinned: `c / IR_WP = 21.99 nm` with the frozen `IR_WP = 1.36301e16 rad/s` (`scripts/lifshitz_ref.py:63`). Gate G17. | this run |
| 11 | "for the PEC limit E ∝ d⁻³ so F/A = 3E/d; for real metals in the vdW limit E ∝ d⁻² so F/A ≈ 2E/d — state which you use, or bracket both" | **NEITHER IS NEEDED.** The exact exponent is frozen: **η = p_z/ρ̄ = 2.0487** at 0.7 nm, so **\|F/A\| = 8.1290e7 Pa = 81.29 MPa exactly**, from the exact stress tensor. The two brackets (7.936e7 / 1.190e8 Pa) are quoted only for orientation. Gate G5. | `p1-test1-tmuv.md` §2.1 |
| 12 | "torsion balances are not applicable below ~0.6 µm (POC §7) — that likely rules out the cryo-torsion-balance option" | **RIGHT, and now definitively.** Beyond the POC's transducer table: a 1 cm² flat pair at 0.7 nm would carry **8129 N** and require gap uniformity of **0.0342 nm over 1 cm** for a 10 % measurement — ten times harder than the POC §1(a) requirement already ruled "infeasible by 2–4 orders". Torsion balance is **DEAD**, §3.1. | POC §7; this run |
| 13 | "CLAUDE.md min feature ≥ 5 nm; the 0.7 nm gap is below the fab-feature floor" | **RIGHT**, and the consequence is bigger than the brief states: this experiment cannot validate the **N8 stack**, only the **flat-pair Lifshitz kernel**. §2.4. | CLAUDE.md TRACKS |
| 14 | "Ir(111) step height 0.222 nm" | **RIGHT**: a/√3 = 3.839 Å/√3 = **0.2216 nm**. | this run |
| 15 | "P3 watch lists 'sub-5-nm Casimir measurement' as a falsifier (`scripts/p3_watch_queries.json`)" | **RIGHT file, imprecise object.** The string lives as the **title of query area B** (`"eps(i xi) of 2-4 ML metal films; sub-5-nm Casimir"`), not as a standalone falsifier row; the falsifier prose is in the Q-109 report / roadmap. Cross-referenced in §6.4. | `scripts/p3_watch_queries.json` line 42 |

**Length deviation, declared.** The brief targets 400–700 lines; this report is
~930. Repo precedent for this document class is 942 (`2026-08-29-poc-measurement-design.md`)
and 981 (`physicist/2026-09-15-m04-proof-skeleton.md`); the overrun is table
rows (§0 15-row verify grid, §6 24 citations, §10 provenance), not prose. No
section was padded and none was dropped.

**Repo-precedent note for the queue writer.** Items 5, 6, 8 and 9 are the same
class of drift flagged in Q-105, Q-111 and Q-114: a plausible-looking number
attached to the wrong file or the wrong scope. Item 9 is the one that matters —
it would have made the report's central blocker rest on a number that is 26×
too large, which would have been correct in conclusion and wrong in argument.

---

## §1 Verdict and feasibility

> ### BLOCKER (1 of 2) — ABSOLUTE GAP CALIBRATION
> A 10 % absolute measurement at d = 0.7 nm requires the absolute separation
> zero to be known to **Δd ≤ 0.0342 nm = 34 pm**, because |E| ∝ d^−2.0487 gives
> dE/E = η·dd/d = **2.93 % per 10 pm of distance error**.
> No technique defines d = 0 between two metals to better than ≈ 50 pm, and the
> definition itself (jellium edge vs. topmost ion core vs. tunnelling zero vs.
> point-contact G₀) is model-dependent at that level. **This alone is 14.6 % and
> it fails the gate before any other term is added.**

> ### BLOCKER (2 of 2) — THE PREDICTION IS NOT SPECIFIED TO 10 %
> The frozen theory band on the floor is **±0.1411 orders = +38.4 % / −27.7 %**,
> one-signed. There is no 10 %-specified Lifshitz number at 0.7 nm to compare a
> 10 % measurement against. A 10 % measurement would *beat* the theory, which is
> scientifically valuable but is **not** the test the brief asks for. Stating
> "theory and experiment agree at 10 %" at 0.7 nm would be meaningless.

**Feasibility score: LOW** for the brief's stated target (10 % absolute
measurement of the Ir/vac/Ir interaction energy at d = 0.7 nm).

**Feasibility score: MEDIUM** for the two relaxed targets defined in §1.3, both
of which are worth doing and one of which is cheap.

**Nothing here is impossible on the vacuum, thermal or vibration axes.** §4
checks every environmental spec against what commercial 2026 LT-UHV SPM systems
deliver; **no spec is a BLOCKER**. Statistics is not the limit either — a qPlus
sensor at 4 K sees the signal at SNR ≈ 3.5 × 10⁶ in one second (§3.4). The
experiment is blocked by two metrological/epistemic items, not by engineering
and not by money (§7).

### 1.1 What this experiment would and would not settle

| | |
|---|---|
| **Would** | Test the Lifshitz kernel with Ir ε(iξ) **in the non-retarded (van der Waals) limit** — which is exactly the regime the frozen floor lives in (0.7 nm ≪ c/ω_p = 22.0 nm). |
| **Would** | Collapse or confirm the **±0.1411-order ε-source band** on the flat-pair kernel — i.e. it is a **certification** instrument, in the same category as M-03. |
| **Would NOT** | Move the **12.6356-order gap**. Even a perfect measurement collapsing ±0.1411 → ±0.01 leaves 12.6356 untouched. This is the M-03 logic and it must be said to any funder before they see a hardware quote. |
| **Would NOT** | Validate the **N8 stack**. The stack has 0.5201 nm Ir plates; this experiment uses bulk single crystals (§3.2). It validates the flat-pair kernel only (§2.4). |
| **Would NOT** | Test the **Q-31 percolation/discontinuity systematic** (+0.33…+0.52 orders), which is a *film-thickness* systematic and is absent by construction from a bulk-crystal pair (§0 item 7). |

### 1.2 Ranked blockers and near-blockers

| rank | item | size | class |
|---|---|---|---|
| 1 | absolute gap zero at 0.7 nm | 14.6 % (at 50 pm) | **BLOCKER** |
| 2 | theory band on the comparison number | +38.4 %/−27.7 % | **BLOCKER** (epistemic) |
| 3 | nonlocal / spill-out / tunnelling-mediated force in the total interaction | **UNQUANTIFIED** for Ir | near-blocker, §5.6 |
| 4 | tip apex condition + effective-radius uncertainty | 5 % + 5 % | manageable |
| 5 | roughness | 1.6 % at σ = 0.05 nm | manageable |
| 6 | drift/creep, patch potentials, finite T | ≤ 0.4 % each | non-issues |

### 1.3 Nearest feasible relaxed targets

**RT-1 — shape test (recommended, cheapest, MEDIUM–HIGH).** Do not attempt an
absolute single-point energy. Measure Δf(z) continuously over **0.5–3 nm** on
one atomically flat Ir(111) terrace with one characterised tip, deconvolve to
F(z), and fit the frozen Lifshitz curve with **two** free parameters: an
amplitude A and a distance offset d₀. The **shape** — specifically the running
exponent η(d) = −d ln|E|/d ln d, which the frozen record fixes at 2.0487 at
0.7 nm and which rises toward the retarded 3 as d → 22 nm — is a genuine,
offset-insensitive prediction of Ir's ε(iξ). This tests the physics that the
floor rests on without ever needing an absolute zero. It is also *precisely*
what the two-blocker analysis leaves standing.

**RT-2 — 10 % absolute at 2–3 nm (MEDIUM).** The quadrature budget (§5.8) passes
the 10 % gate at 2 nm (8.74 %) and 3 nm (7.86 %), because the gap term falls as
1/d while the other terms are gap-independent. 2–3 nm is still **below the
smallest separation at which any Casimir force has been measured** (Ederth 2000:
20–100 nm, POC §11) and would be a genuine first. It also lands exactly on
**P3's own "sub-5-nm Casimir" watch** (§6.4) — i.e. this project would be
generating the datum it is currently watching for.

**Not recommended: RT-3, 10 % absolute at 0.7 nm.** Would require a defensible
34 pm absolute zero. See §5.4 for what that would take and why it is not
available.

---

## §2 The observable, stated precisely

### 2.1 The quantity of record

The number to be tested is the **Casimir–Lifshitz interaction energy per unit
area of two semi-infinite iridium half-spaces separated by vacuum**:

```
E_flat(d = 0.7 nm)  =  −2.77750e-2  J/m²         [FROZEN]
```

at **T = 0**, computed from the Lifshitz formula on the imaginary frequency
axis with Ir ε(iξ) built on the **film-like Drude** parameters
ω_p = 1.36301e16 rad/s, γ = 3.39944e14 rad/s. Convention: E < 0 is binding
(attractive); the energy is referenced to infinite separation, so E(∞) ≡ 0 and
the measured object is a **difference**, never an absolute vacuum energy.

Auxiliary frozen quantities at the same gap, all from the same table:

| quantity | value | meaning |
|---|---|---|
| ρ̄ = E/d | −3.9679e7 J/m³ | gap-attributed energy density |
| p_z | −8.1290e7 J/m³ | exact T_zz — **this is the measurable pressure**, 81.29 MPa attractive |
| η = p_z/ρ̄ | **2.0487** | the exact local exponent; PEC would be 3, ideal vdW 2 |
| |E|/|E_PEC| | 2.198 % | how far real Ir is from the ideal-conductor cavity |

### 2.2 What an SPM actually measures, and the conversion chain

A qPlus/nc-AFM measures a **frequency shift** Δf(z) of a stiff oscillator. The
chain to the number of record is:

```
Δf(z)  --Sader–Jarman--> F(z)  --PFA, /2πR-->  E_flat(d)  --compare-->  −2.77750e-2 J/m²
        (deconvolution)          (sphere-plate)   with d = z + d0
```

Three of the four arrows carry systematics; the last one is where the frozen
number enters. Explicitly:

- **Small-amplitude FM-AFM:** Δf = −(f₀/2k)·∂F/∂z. Valid when the oscillation
  amplitude A ≪ d/η ≈ 0.34 nm. qPlus routinely runs A = 10–100 pm (this is
  Giessibl's entire design rationale), so A = 50 pm is comfortable; the residual
  smearing is removed by the standard Sader–Jarman deconvolution.
- **PFA:** F(d) = 2πR·E_flat(d), valid for d ≪ R. At R = 100 nm, d/R = 0.007.
- **The distance:** d = z + d₀, where z is the piezo reading and d₀ is the
  **absolute offset**. §5.4 is entirely about d₀.

### 2.3 Which theory, in which limit — say this out loud

At d = 0.7 nm the two Ir surfaces are **deep in the non-retarded (van der
Waals) limit**: the retardation length is c/ω_p = **21.99 nm**, so d/(c/ω_p) =
0.032. There is no "Casimir regime" here in the retarded sense. Consequences,
all of which must be in the abstract of any resulting paper:

1. **The experiment tests Lifshitz theory with Ir ε(iξ) in the vdW limit.** It
   is not a test of the Casimir effect as usually advertised.
2. **This is the correct target anyway**, because the frozen floor number *is*
   the vdW-limit number: the whole T1 supply argument lives at 0.7 nm.
3. **The measured exponent is η ≈ 2, not 3.** Any referee expecting a d⁻³
   pressure will be wrong, and the frozen record says by how much: 2.0487.
4. **Finite temperature is irrelevant at the 10 % level.** Q-88's bracket moves
   |E| from 2.777452e-2 (film, 300 K) to 2.780095e-2 (film, 4 K) to 2.788080e-2
   (bulk RRR-1000, 4 K) — a total spread of **0.38 %**, ≤ 0.0017 orders. **A 4 K
   vs 300 K comparison distinguishes nothing at 10 %.** Cryogenics is required
   here for *metrology* (drift, tip stability, adsorbate control), not for the
   physics.

### 2.4 Scope: what geometry this is, and what it is not

CLAUDE.md fixes the T1 fab constraint at **min feature ≥ 5 nm**. A 0.7 nm gap is
7× below that. Therefore:

- This is a **tip–surface experiment**, not a fabricated cavity. It cannot be
  built as a chip and it cannot be scaled to area.
- It measures the **flat-pair Lifshitz kernel**, the object in
  `p1-test1-tmuv.md` §2.1 — not the **N8 stack** of §2.2 (8 layers, 0.5201 nm
  Ir plates, period 1.2201 nm), which is what u\* is computed from.
- The link from what is measured to u\* is a **calculation**
  (`u* = E_add/(s+t)`, reproduced here as gate G4: 1.7763e-2 J/m² / 1.2201 nm =
  1.4559e7 J/m³), and that calculation carries the film systematics (percolation
  +0.33…+0.52 orders, thin-film ε, tunnelling suppression) which this experiment
  **does not touch**. Do not let a hardware pitch blur that boundary.
- The **buildable** floor remains 15.24 orders, unaffected.

---

## §3 Geometry

### 3.1 Transducer and geometry selection — torsion balance is dead

| option | verdict | reason |
|---|---|---|
| **cryo-torsion balance** | **RULED OUT** | POC §7 records torsion balances as usable only at **≳ 0.6 µm** — 860× above our gap. Independently: a 1 cm² flat pair at 0.7 nm carries **8129 N** (81.29 MPa × 10⁻⁴ m²) and needs **0.0342 nm gap uniformity across 1 cm** for a 10 % result. POC §1(a) already called a **0.354 nm**-over-1-cm requirement "infeasible by 2–4 orders of magnitude"; this is 10× stricter again. Not a close call. |
| **plate–plate** | **RULED OUT** | same arithmetic; 0.0342 nm over any macroscopic area = λ/18500 at 633 nm. |
| **MEMS torsional oscillator (Decca class)** | **RULED OUT at 0.7 nm** | k ≈ 1.4 N/m referred to the sphere. The force gradient at 0.7 nm with R = 100 nm is **51.08 N/m**. Snap-to-contact is instant. (It remains the right transducer at 100 nm–1 µm — that is POC's regime, not this one.) |
| **soft AFM cantilever (Mohideen class)** | **RULED OUT at 0.7 nm** | k = 0.01 N/m; unstable by 3–4 orders. |
| **stiff Si cantilever, k = 40 N/m** | **MARGINAL** | just below the 51.08 N/m gradient at R = 100 nm; stable at R = 10 nm (5.11 N/m). Usable but no margin. |
| **qPlus sensor, k = 1800 N/m** | **SELECTED** | 35× stiffness margin at R = 100 nm; sub-100-pm amplitudes; force noise 5.03 fN/√Hz at 4 K; simultaneous tunnelling current on the same tip — which is the *only* handle on the absolute distance (§5.4). |

**Stability criterion, explicitly.** The gap is stable against jump-to-contact
iff k > |∂F/∂z| = 2πR·|p_z| = 2πR × 8.1290e7 N/m:

| R | 10 nm | 100 nm | 1 µm | 10 µm |
|---|---|---|---|---|
| ∂F/∂z (N/m) | 5.11 | 51.08 | 510.8 | 5108 |
| qPlus k = 1800 N/m stable? | yes | yes | yes | **no** |

R = 10 µm is out. R ≤ 1 µm is fine for qPlus. Note this is the *dispersion*
gradient only; the short-range chemical gradient at true contact is much larger,
which is why the approach must be halted well before 0.4 nm (§5.6).

### 3.2 Material pair and specimen

**Ir on both sides. Yes, both.** Reasons, in order:

1. The frozen number is **Ir | vacuum | Ir**. A dissimilar pair (e.g. Ir tip on
   Au sample) measures a different kernel, and Q-97's Au structural zero /
   Q-107's ∂demand/∂ε ≡ 0 mean there is no free lunch in substituting.
2. Symmetric metals give a **flat contact-potential landscape** — the same work
   function on both sides, so V₀ → 0 rather than the ~0.5 V of a dissimilar
   junction. At 0.7 nm this is already a non-issue (§5.3), but it removes a
   free parameter.
3. It makes the point-contact reference (§5.4) interpretable: Ir–Ir single-atom
   contact has a known conductance scale near G₀.

**Sample: bulk Ir(111) single crystal, not a film.** Q-111 is decisive: no
measured Ir film ≤ 4 nm reaches > 90 % bulk density (18–38 % at 1.6–2.0 nm,
80 % at 4.0 nm, 89 % first at 5.7 nm). A film thin enough to be "interesting"
is not optically Ir. Specification:

- Ir(111) single crystal, ⌀ 8 mm × 2 mm, orientation < 0.1°, polish < 0.03 µm,
  from MaTecK / SPL / Surface Preparation Laboratory.
- Preparation is **the hard part of the sample side**: Ir is one of the more
  difficult surfaces in surface science. Standard protocol is repeated
  Ar⁺ sputtering (1–2 keV) → anneal in 1–5 × 10⁻⁷ mbar O₂ at ~1100–1200 K to
  burn off carbon → high-temperature flash to ≥ 1500 K in UHV to desorb oxygen.
  This needs an e-beam sample heater, not a resistive stage. Budgeted in §7.
- **Acceptance criterion: atomically flat terraces ≥ 50 nm wide**, verified by
  STM, with the measurement point at least 10 nm from any step edge (the PFA
  footprint at R = 100 nm is √(2Rd) = **11.8 nm**).
- If a thick epitaxial film must be used instead (e.g. Ir(111)/YSZ or Ir/W(110)),
  it must be **≥ 50 nm** to be unambiguously bulk-density; below ~6 nm the Q-31
  ladder reopens and the measurement stops testing what it claims to test.

**Tip: Ir, apex radius R = 100 nm, calibrated.** *R ≤ 20 nm* makes the apex a
nanoparticle rather than bulk Ir — the same finite-size objection Q-111 raises
against thin films — and d/R = 0.07 at R = 10 nm turns beyond-PFA into a 5–10 %
theory uncertainty. *R ≥ 1 µm* pushes the force gradient toward the qPlus
stiffness, grows the PFA footprint to 37 nm, and nobody can make a 1 µm apex with
0.05 nm sphericity. **R = 100 nm is the sweet spot:** d/R = 0.007 (beyond-PFA
≲ 1 %), footprint 11.8 nm (inside one terrace), gradient 51 N/m (35× margin), and
100 nm ≫ 5.7 nm so the apex is bulk-density Ir.

Tip fabrication: electrochemically etched Ir wire, then **FIB-milled to a
defined 100 nm hemispherical apex**, then in-situ cleaned by field emission /
controlled indentation into the Ir sample (which also guarantees an Ir-terminated
apex — the standard STM trick, and here it is a material requirement, not a
convenience). SEM/TEM characterisation of R before and after each campaign.

### 3.3 Geometry summary

```
        qPlus sensor, k = 1800 N/m, f0 ~ 25 kHz, A = 50 pm
                    |
            Ir wire, FIB apex R = 100 nm
                    v
    ---------------- d = 0.5 ... 3 nm  (vacuum) ----------------
    ============ Ir(111) single crystal, terrace >= 50 nm ======
              (sample bias V nulled to V0, |V - V0| < 30 mV)
```

Sphere–plate (strictly: tip–plate) in the PFA sense. Simultaneous readout of
Δf(z), I(z) and dissipation. **The tunnelling current is not a nuisance here —
it is the primary distance observable (§5.4).**

### 3.4 Signal levels — statistics is a non-issue

Thermal force noise √(4k_BTk/ω₀Q) and the resulting frequency shift for the
R = 100 nm tip at d = 0.7 nm:

| transducer | k (N/m) | F_noise | Δf at 0.7 nm | stable? | SNR in 1 s |
|---|---:|---:|---:|:---:|---:|
| **qPlus, 4 K** (Q = 1e5) | 1800 | **5.03 fN/√Hz** | −354.7 Hz | **yes** | **3.5e6** |
| qPlus, 300 K (Q = 2e4) | 1800 | 97.4 fN/√Hz | −354.7 Hz | yes | 1.8e5 |
| stiff Si cantilever, 4 K | 40 | 0.22 fN/√Hz | — | no | — |
| soft cantilever, 300 K (POC §7) | 0.01 | 0.30 fN/√Hz | — | no | — |
| MEMS torsional, 300 K (POC §7) | 1.4 | 22.8 fN/√Hz | — | no | — |

The signal is 17.45 nN on a 5 fN/√Hz sensor. **Every term in §5 is a
systematic.** As in the POC design, integration time is not a resource
constraint anywhere in this experiment.

---

## §4 Environment spec vs. commercial 2026 systems

Requirement column derived in §5; delivery column is manufacturer/published
capability. **Verified?** marks whether I could confirm the figure from a source
in this session; unconfirmed catalogue figures are marked UNVERIFIED and must be
re-pinned against a quotation before any procurement decision.

| axis | requirement here | why | commercial delivery (2026) | verified? | verdict |
|---|---|---|---|---|---|
| **base pressure** | ≤ 1 × 10⁻¹⁰ mbar at the sample, cryo-shrouded | an Ir(111) terrace must stay adsorbate-free for a multi-hour Δf(z) campaign; one CO molecule on the apex moves the closest-approach point by ~0.2–0.3 nm = 60–90 % error | Createc LT-STM/AFM operates in the 10⁻⁸–10⁻¹² mbar range; at 4 K the cryo-shroud pumps the junction volume to far below the gauge reading | Createc range: **verified** (createc.de product page). Exact base-pressure spec: **UNVERIFIED** | **MET** |
| **temperature** | 4–5 K bath, ΔT ≤ 10 mK over a Δf(z) run | thermal drift, not physics (§2.3): the 4 K↔300 K physics difference is 0.38 % | 4 K LHe-bath LT-STM/AFM is a commodity: Createc LT-STM/AFM (4–300 K operation), Scienta Omicron LT class, Unisoku USM1300 | Createc 4–300 K: **verified**. mK stability: **UNVERIFIED** | **MET** |
| **mK operation** | **NOT REQUIRED** | Q-88: temperature moves the floor ≤ 0.0017 orders. A dilution-fridge STM (Unisoku USM1600 class, 10–40 mK) buys **nothing** here and costs 2–3× | — | — | **NOT NEEDED — do not buy** |
| **z-stability / drift** | ≤ 1 pm over the sampling window; ≤ 5 pm over a full Δf(z) sweep | 1 pm = 0.29 % of E_flat at 0.7 nm | Createc: "extremely low drift rates and outstanding stability (dz < 1 pm)" | **verified** (createc.de) | **MET** |
| **vibration** | ≤ 10 pm rms sample vibration, 10–1000 Hz | 10 pm → ~3 % if coherent; the POC's own spec (§8.3, from Intravaia) is the same 10 pm and was achieved on a **standard optical table with active isolation** | pneumatic + active isolation on a concrete slab; every LT-STM lab meets this | POC §8.3 figure: **verified** (frozen repo). VC-class equivalence (VC-E / NIST-A): **UNVERIFIED** | **MET** |
| **acoustic** | ≥ 25 dB isolation enclosure | standard | standard acoustic hood on all listed systems | UNVERIFIED | **MET** |
| **piezo creep** | ≤ 1 pm/min after settling | see §5.5 | strongly suppressed at 4 K; standard practice is a 10-min settle after each z-step | UNVERIFIED | **MET** |
| **magnetic field** | none required | Ir is not magnetic; no spin physics in this measurement | — | — | **NOT NEEDED — do not buy the magnet** |
| **sample prep** | Ar⁺ sputter + O₂ anneal ~1200 K + UHV flash ≥ 1500 K | Ir carbon removal | e-beam sample heater; standard on prep chambers but **must be specified** — resistive stages do not reach 1500 K | UNVERIFIED | **MET with a specified option** |

**No environmental spec is a BLOCKER.** This is the single most important result
of §4 and it should be relayed as such: the failure mode of this experiment is
*not* "we can't get the vacuum/cold/quiet enough". Every requirement above is met
by systems that exist and are sold. Two line items (dilution fridge, magnet) are
things a naive proposal would buy and that the frozen record says are useless
here — striking them is worth ~€1–2 M (§7).

---

## §5 Systematic-error budget vs the 10 % gate

All terms expressed as **% of |E_flat|**. Scaling laws used throughout:

- energy: |E| ∝ d^−η with **η = 2.0487** (frozen, exact at 0.7 nm)
- distance error: dE/E = η · dd/d
- roughness (PFA-level, second order): dE/E = ½·η(η+1)·(σ/d)² = 3.126·(σ/d)²
- electrostatic: P_es = ε₀V²/(2d²), compared with |p_z| = 8.1290e7 Pa

### 5.1 Roughness and atomic corrugation

| σ_rms | dE/E at 0.7 nm |
|---|---|
| 0.01 nm (ideal terrace) | 0.064 % |
| 0.03 nm | 0.574 % |
| **0.05 nm (spec)** | **1.593 %** |
| 0.10 nm | 6.373 % |
| **0.2216 nm = one Ir(111) step** | **31.3 %** |

**Requirement: a single atomically flat terrace, no step inside the 11.8 nm PFA
footprint.** One monatomic step under the tip is a 31 % error — it is the
difference between a measurement and a story. This is achievable on well-prepared
Ir(111) (terraces of 50–200 nm are routine) but it must be *verified by STM
imaging immediately before and after each Δf(z) curve*, on the same tip.

**Atomic corrugation is not a problem, and here is why.** The lateral electronic
corrugation of a close-packed metal surface decays as exp(−G·d) with
G = 4π/(√3 a_nn) = 26.73 nm⁻¹ for Ir (a_nn = 0.2715 nm). At d = 0.7 nm this is
**7.5 × 10⁻⁹**. The surface is optically and mechanically *smooth* to the
fluctuating field at this gap. What is *not* smooth is the definition of where
that surface is (§5.4).

### 5.2 Contact potential and patch potentials — a genuine non-issue

| V (residual) | P_es | as % of Casimir |
|---|---|---|
| 10 mV | 903 Pa | **0.0011 %** |
| 30 mV | 8.13 kPa | 0.0100 % |
| 100 mV | 90.3 kPa | 0.111 % |
| 300 mV | 813 kPa | 1.000 % |
| 1 V | 9.03 MPa | 11.1 % |

Because P_Casimir ∝ d^−(η+1) ≈ d^−3.05 while P_es ∝ d^−2, the electrostatic
background is **suppressed by three orders relative to the 100 nm–1 µm regime**.
POC §8.1 needed V₀ nulled to 3.7 mV at 400 nm; here **30 mV gives 0.01 %**.
Typical patch-potential amplitudes on a clean single-crystal metal (10–100 mV
rms, and *much* smaller on a symmetric same-material same-facet junction) are
irrelevant. This is the one place where going to 0.7 nm makes life *easier*, and
it should be stated to anyone who assumes the POC's electrostatic worries carry
over. Procedure is unchanged from POC §8.1 (parabola sweep, verify V₀ is
z-independent), just with a 100× looser tolerance.

### 5.3 Thermal drift and piezo creep

At 4 K, Createc-class dz < 1 pm → **0.29 %** at 0.7 nm. Over a full 0.5–3 nm
sweep taking ~10 min, allow 5 pm → 1.5 % on the closest point, less further out.
Mitigations, all standard: (i) alternate up/down sweeps and average, which
cancels linear drift to first order; (ii) settle 10 min after each coarse z
change; (iii) re-image the terrace before/after to detect lateral drift.
**Not a blocker at 4 K. Absolutely a blocker at 300 K**, where drift is nm/min —
this is the real reason the experiment must be cryogenic.

### 5.4 Absolute gap calibration — THE BLOCKER

**Sensitivity.** dE/E = η·dd/d = 2.9267 % per 10 pm at d = 0.7 nm:

| dd | 5 pm | 10 pm | 20 pm | **34 pm** | 50 pm | 100 pm |
|---|---|---|---|---|---|---|
| dE/E | 1.46 % | 2.93 % | 5.85 % | **9.95 %** | 14.63 % | 29.27 % |

**A 10 % gate at 0.7 nm allows Δd ≤ 34 pm total.**

**How is d = 0 defined?** There are at least five inequivalent definitions, and
they differ by more than 34 pm:

| definition | where it sits | comment |
|---|---|---|
| topmost ion-core plane | reference | the crystallographic surface; what "0.7 nm gap" means in the Lifshitz calculation *by repo convention* |
| jellium edge | +½ interlayer ≈ +0.11 nm | the classical-electrodynamics boundary a Drude model implies |
| **dynamical reflection plane, d⊥(iξ)** | Ir: **+0.003385 nm** | frozen, Q-24 pin P12 (energy-matched equivalent rigid shift at 0.7 nm). This is **3.4 pm — inside the 34 pm allowance.** It is *not* the problem. |
| tunnelling zero (I → G₀) | ≈ 0.30 nm above the ion plane, tip-dependent | operationally accessible, model-bound |
| mechanical contact / jump-to-contact | 0.2–0.4 nm, tip-dependent, destructive | destroys the tip |

**The honest statement.** The *theory-side* reflection-plane ambiguity is 3.4 pm
and is already inside the frozen ±0.1411 band — the brief's "0.05–0.1 nm" is
Q-39's palette-wide worst case, not Ir's number (§0 item 9). The *experiment-side*
problem is different and larger: **there is no procedure that ties the piezo
z-reading to the crystallographic surface plane of a specific tip apex to better
than ≈ 50 pm.** You can find a *reproducible* zero; you cannot find a
*traceable* one.

**The three candidate calibrations, honestly graded:**

1. **Tunnelling-current distance calibration, log I(z).** At 0.7 nm with
   φ = 5.7 eV, κ = √(2mφ)/ħ = 12.23 nm⁻¹, so G/G₀ ≈ exp(−2κ(d−0.30 nm)) =
   **5.6 × 10⁻⁵**, i.e. **43.6 pA at 10 mV bias** — a comfortable STM current.
   The current changes by **21.7 % per 10 pm**, so log I(z) gives an exquisite
   *relative* z-scale (better than 1 pm). But its **offset** depends on the apex
   barrier height and on where the tip's own image plane sits.
   **Grade: solves relative z, does not solve d₀.**
2. **Point-contact G₀ reference.** Approach until the conductance reaches ≈ G₀
   (Kröger et al., NJP 11, 125006 (2009): smooth tunnelling→contact transition
   at ≈ G₀ for single-atom contacts). That defines an operational zero, but the
   physical separation *at* G₀ is itself a theory number (typically taken as
   0.25–0.35 nm) and is tip-geometry dependent. It also risks tip modification
   on every use. **Grade: gives a ~±0.05 nm zero, not ±0.034 nm.**
3. **Fit d₀ as a free parameter over a range of d.** Measure F(z) over
   0.5–3 nm and fit the frozen Lifshitz curve with (A, d₀) free. This is the
   only approach that is internally consistent, and it is the basis of RT-1.
   **Grade: the right answer — but it means you are testing the *shape*, not
   measuring an absolute point.**

**Ruling: option 3.** Options 1 and 2 are used as *cross-checks* on the fitted
d₀ (they should agree to ≤ 0.05 nm; if they do not, the campaign is not
publishable). A single-point absolute at 0.7 nm is not on the table.

### 5.5 Tip shape and PFA error

Two distinct terms:

- **PFA validity.** At R = 100 nm, d/R = 0.007. The leading beyond-PFA
  correction to a sphere–plate energy is O(d/R) with an O(1) coefficient, so
  ≲ 1 %. (At R = 10 nm, d/R = 0.07 → 5–10 %, which is one reason R = 10 nm is
  rejected.)
- **Effective radius.** F ∝ R, so ΔR/R goes straight into the answer. SEM alone
  gives ΔR/R ~ 20 % — unusable. The standard fix is an **electrostatic
  calibration at large separation** (10–100 nm), where ∂C/∂z is measurable and
  R can be extracted to ~5 %. Note the ordering: electrostatics is *useless* at
  0.7 nm (§5.2) but is the *only* radius calibration, so the campaign must sweep
  out to ≥ 30 nm on every tip. **Budget 5 %; 3 % with a careful two-method
  cross-check (electrostatic + TEM).**
- **Apex condition.** A non-hemispherical, faceted or adsorbate-decorated apex is
  the single most common failure mode in sub-nm force spectroscopy. Mitigation:
  in-situ Ir-on-Ir indentation to guarantee an Ir apex, atomic-resolution imaging
  before and after each curve, and rejection of any curve where the pre/post
  images differ. **Residual: 5 %.**

### 5.6 Electron tunnelling, chemical bonding, Pauli repulsion, spill-out — is "Casimir" even separable at 0.7 nm?

**Short answer: the *dispersion* interaction is dominant at 0.7 nm, but the
*Lifshitz-with-local-ε* model of it is not defensible to 10 % there, and no Ir
number exists to fix that. Honest verdict: NOT SEPARABLE TO 10 %.**

The long version, term by term:

- **Pauli repulsion / covalent bonding.** Overlap of the metallic charge tails
  decays as exp(−2κz), κ = 12.23 nm⁻¹. Between 0.3 nm (contact) and 0.7 nm the
  overlap falls by exp(−9.8) = 5.6 × 10⁻⁵. Chemical bonding between two clean
  metal surfaces is essentially dead by 0.5–0.6 nm. **At 0.7 nm this term is
  genuinely negligible**, and — importantly — 0.7 nm is *above* the
  jump-to-contact regime for a k = 1800 N/m sensor (§3.1). Ternes et al.,
  *Science* **319**, 1066 (2008), measured the lateral forces to move single
  adatoms at ~17–210 pN, three orders below our 17.45 nN dispersion signal, and
  those are *contact-range* forces. So **the classic "you can't do force
  spectroscopy at sub-nm because of chemistry" objection does not bite at
  0.7 nm.** It would at 0.4 nm.
- **Electron tunnelling as a force channel.** This one does bite. Procopio,
  Villarreal & Mochán, *J. Phys. A: Math. Gen.* **39** (2006), derive the force
  from the momentum flux of overlapping evanescent *electronic* fields; it has
  the same structure as Lifshitz's formula in terms of electronic reflection
  amplitudes, and — the key sentence — a self-consistent jellium treatment gives
  a force **significantly larger than local theory at nanometric distances**,
  because most of the screening charge sits *outside* the nominal surface. There
  is **no Ir evaluation of this** anywhere I can find. Magnitude for Ir at
  0.7 nm: **UNQUANTIFIED**, plausibly several tens of percent.
- **Nonlocality / spill-out in the EM channel itself.** The repo already prices
  part of this: the record path applies a spatially-dispersive (SRM) kernel plus
  worst-variant tunnelling suppression, taking the N8 per-period E_add from
  1.9452e-2 (local) to 1.7762e-2 J/m² — an **8.7 % suppression** — and the
  ±0.1411-order band is the ε-source envelope. But that is a *model* correction,
  not a measured one.
- **Consequence.** The quantity an experiment measures at 0.7 nm is the **total
  conservative interaction**, and there is no operational knife that separates
  "Casimir–Lifshitz" from "tunnelling-mediated" inside it, because at this gap
  they are the same physics computed in two different bases. **The right framing
  is therefore: the experiment measures the total dispersion interaction, and
  the frozen Lifshitz number is a *prediction of a model* of it.** A 10 %
  disagreement would not falsify "Casimir"; it would falsify local Lifshitz for
  Ir at 0.7 nm — which would be a genuinely interesting result and is arguably
  the strongest scientific case for doing this at all.

**This term is NOT placed in quadrature below.** You cannot average away a term
you have not bounded. It is carried as a separate line.

### 5.7 Finite temperature

Q-88 bracket at 0.7 nm: 2.777452e-2 (film, 300 K) → 2.780095e-2 (film, 4 K) →
2.788080e-2 (RRR-1000 bulk, 4 K) → 2.788083e-2 (γ = 0 ceiling). Total spread
**0.38 %**, ≤ 0.0017 orders. Assign **0.40 %** and stop thinking about it.
Corollary already stated in §2.3: **a 4 K vs 300 K measurement distinguishes
nothing at the 10 % level.**

### 5.8 The budget table

All numbers from `scripts/t1_q116_f3_check.py --aux` (2026-09-02). Four
scenarios on one axis; every term is % of |E_flat|.

| term | **S-A** 0.7 nm, best practice | **S-B** 0.7 nm, optimistic | **S-C** 2 nm | **S-D** 3 nm |
|---|---:|---:|---:|---:|
| absolute gap zero | **14.634** (Δd 50 pm) | 8.780 (Δd 30 pm) | 5.122 (50 pm) | 3.414 (50 pm) |
| tip radius & beyond-PFA | 5.000 | 3.000 | 5.000 | 5.000 |
| tip apex condition / adsorbate | 5.000 | 3.000 | 5.000 | 5.000 |
| roughness | 1.593 (σ 0.05 nm) | 0.574 (σ 0.03 nm) | 0.195 | 0.087 |
| thermal drift + creep (1 pm) | 0.293 | 0.293 | 0.102 | 0.068 |
| contact / patch potential (30 mV) | 0.010 | 0.010 | 0.040 | 0.090 |
| finite temperature | 0.400 | 0.400 | 0.400 | 0.400 |
| **QUADRATURE TOTAL** | **16.338 %** | **9.781 %** | **8.743 %** | **7.864 %** |
| **vs the 10 % gate** | **FAILS** | marginal | **PASSES** | **PASSES** |
| dominant term | gap zero | gap zero | gap zero | tip radius |

**S-A is the honest 0.7 nm number: 16.3 %, and the gap term alone (14.6 %) already
fails.** S-B "passes" only by asserting a 30 pm absolute zero that §5.4 says is
not available, and by excluding the unquantified nonlocal term — **S-B is not a
credible plan; it is the demonstration that even a heroic version has zero
margin.** S-C/S-D pass because the gap term falls as 1/d while everything else is
gap-independent; at 3 nm the dominant term flips to tip radius, which is the
healthy regime (it is reducible by better calibration; the gap zero is not).

**Carried outside quadrature — you cannot average away an unbounded term:**

| term | value |
|---|---|
| nonlocal / spill-out / tunnelling-mediated force (§5.6) | **UNQUANTIFIED** — no Ir number exists |
| theory-side band on the comparison number | **+38.4 % / −27.7 %** (frozen ±0.1411 orders) |

---

## §6 Literature anchors

Reused verbatim from POC §11 where applicable — not re-derived. New sub-nm and
2024–2026 entries added. **UNVERIFIED** marks anything I could not confirm from
a source in this session.

### 6.1 Casimir theory and precision force measurement — reused verbatim from POC §11

Not re-derived. The frozen anchors, with separation range and quoted precision:

| ref | year | separations | precision / role |
|---|---|---|---|
| **Lambrecht & Reynaud**, *EPJ D* 8, 309 — finite-conductivity Casimir between metallic mirrors | 1999 | theory, d ≲ λ_p | theory anchor. Named in the brief; **primary not read this session — bibliographic detail UNVERIFIED** |
| **Lamoreaux**, *PRL* 78, 5 | 1997 | 0.6–6 µm | ~5 %; torsion pendulum, cm plate — the negative lesson (POC §1a) |
| **Mohideen & Roy**, *PRL* 81, 4549; **Harris, Chen & Mohideen**, *PRA* 62, 052109 | 1998/2000 | 100–900 nm | ~1 % statistical; AFM sphere–plate |
| **Ederth**, *PRA* 62, 062104 | 2000 | **20–100 nm** | **the record short separation.** Everything below 20 nm is unmeasured |
| **Bressi, Carugno, Onofrio & Ruoso**, *PRL* 88, 041804 | 2002 | 0.5–3 µm | 15 %; the only true parallel-plate measurement |
| **Decca et al.**, *PRD* 75, 077101 | 2007 | 160–750 nm | **0.19 % at 160 nm** → 9.0 % at 750 nm (95 % CL). The precision yardstick |
| **Sushkov, Kim, Dalvit & Lamoreaux**, *Nat. Phys.* 7, 230 | 2011 | 0.7–7 µm | torsion balance, thermal Casimir |
| **Chan et al.**, *PRL* 101, 030401 | 2008 | 150–500 nm | Si trench arrays; up to 20 % PFA deviation |
| **Intravaia et al.**, *Nat. Commun.* 4, 2515 | 2013 | 200–1000 nm | **the environmental spec copied in §4**: 2.6e-5 Pa, vibration < 10 pm (10–1000 Hz), δD = 0.25 nm rms |
| **Liu et al.**, *PRB* 100, 081406(R) / *PRA* 100, 052511 | 2019 | 250–1300 nm | UV + Ar-ion cleaning protocol; 6× systematic reduction |
| **Klimchitskaya & Mostepanenko**, arXiv:2310.14026 | 2023 | review | "cm-scale surfaces prevent high precision" |
| **Shelden et al.** (Munday), *Nano Lett.* | 2025 | 100 nm class | 3D nanostructures; abstract-level only, **primary UNVERIFIED** |

### 6.2 Sub-nanometre force spectroscopy on metals — the new anchors

| ref | year | separation regime | relevance |
|---|---|---|---|
| **Giessibl**, qPlus sensor; review **Giessibl, *MRS Bulletin* (2023), "Atomic force microscopy with qPlus sensors"** | 1998–2023 | 0.2–2 nm, amplitudes 10–100 pm | The transducer. k ≈ 1800 N/m is what makes a 0.7 nm gap mechanically stable (§3.1). **Review title/venue verified via search; page numbers UNVERIFIED.** |
| **Ternes, Lutz, Hirjibehedin, Giessibl & Heinrich**, *Science* **319**, 1066–1069 | 2008 | contact range, single adatoms | *"The force needed to move an atom on a surface."* Vertical and lateral forces on single adsorbed atoms; lateral force dominates for metal-on-metal manipulation. **Verified (title, authors, journal, volume, pages, year).** Establishes the pN–nN scale of true contact-range forces — three orders below our 17.45 nN dispersion signal, which is why 0.7 nm is workable and 0.4 nm is not. |
| **Kröger, Néel, Sperl, Wang & Berndt**, *New J. Phys.* **11**, 125006 | 2009 | tunnelling → contact | *"Single-atom contacts with a scanning tunnelling microscope."* Smooth tunnelling-to-contact transition at ≈ G₀. **Verified (title, authors, journal, volume, article number, year).** The basis of the G₀ cross-check in §5.4. |
| **Néel, Kröger, Limot, Palotas, Hofer & Berndt**, *PRL* **98**, 016801 | 2007 | contact | Conductance and Kondo effect in a controlled single-atom contact (Co/Cu(100)); transition to contact at ≈ G₀. **Verified via search (title, journal, volume, article number).** |
| **Berndt, Kröger, Néel & Schull**, *PCCP* **12**, 1022 | 2010 | contact | Review: controlled single-atom and single-molecule contacts. **Verified via search (title, journal, volume, page).** |
| **Schull, Frederiksen, Brandbyge & Berndt**, *PRL* **103**, 206803 | 2009 | contact | "Passing current through touching molecules." **Verified via search.** Listed because the brief names Schull; it is a *contact*-regime paper, not a 0.7 nm dispersion paper. |
| **Hauptmann / Berndt** (named in the brief) | — | — | **UNVERIFIED — I could not identify a specific Hauptmann–Berndt paper relevant to sub-nm dispersion force spectroscopy from this box. Do not cite it until someone pins it.** |
| **Procopio, Villarreal & Mochán**, *J. Phys. A: Math. Gen.* **39** | 2006 | nanometric | *"Casimir-like tunnelling-induced electronic forces."* Force from the momentum flux of overlapping evanescent electronic fields; same structure as Lifshitz; **self-consistent jellium gives a force significantly larger than local theory at nanometric distances.** **Title/authors/journal/volume/year verified via Crossref; page numbers UNVERIFIED.** This is the single most important reference for §5.6. |

### 6.3 Sub-5-nm / sub-10-nm Casimir or vdW measurements 2024–2026 — web pass

A dedicated search pass (four queries, 2026-09-02) returned **no published
Casimir or vdW force measurement below ~20 nm separation** in the 2024–2026
window. What the window does contain:

| ref | year | separations | what it is |
|---|---|---|---|
| **Xu, Elbertse, Keşkekler, Bimonte, Lee, Otte & Norte**, *"High-Resolution Casimir Force Sensing Across a Superconducting Transition"*, arXiv:2504.10579 | 2025 (rev. 2026-02) | **~190 nm** (Casimir pressure on a suspended NbTiN membrane) | On-chip superconducting nanomechanical platform read out **by an STM tip with sub-atomic lateral positioning**; claims verified **µPa pressure resolution** and area-to-separation ratios 3 orders beyond prior superconducting-transition experiments. **Verified (title, authors, year, technique, 190 nm figure) from the arXiv abstract page.** Directionally the closest thing to this protocol's transducer concept; still 270× our gap. |
| **Klimchitskaya & Mostepanenko**, *"A Brief Review of Some Recent Precision Casimir Force Measurements"*, *Physics* **6**(2), 55 | 2024 | review | Confirms the field's working range remains **~32 nm to 1300 nm** for AFM-based measurements. **Verified via search result (title, journal, volume/article).** |
| **Munday-group / Shelden et al.**, *Nano Lett.* | 2025 | 100 nm-class | 3D nanostructure control of the Casimir force |
| Casimir-in-MEMS review, *PMC11278474* | 2024 | review | Materials/geometries/metrologies survey |

**Field-level statement, on the record: as of 2026-09-02 the shortest separation
at which a Casimir/vdW force has been measured between macroscopic bodies
remains Ederth 2000's 20 nm.** A measurement at 2–3 nm (RT-2) would be a
5–10× extension of the field's range; a measurement at 0.7 nm would be a 30×
extension. That is the honest framing of the novelty — and also the honest
framing of the risk.

### 6.4 Cross-reference to the P3 watch

`scripts/p3_watch_queries.json` area **B** is titled
`"eps(i xi) of 2-4 ML metal films; sub-5-nm Casimir"` (line 42), and the Q-109
report (`coordinator/2026-09-02-q109-p3-watch.md`) carries the falsifier prose.
**This protocol defines what P3 is watching for.** Concretely, P3 should fire on
any paper reporting:

- (i) a measured dispersion force between metals at **d < 5 nm**, with a stated
  absolute-separation uncertainty;
- (ii) an **absolute-separation calibration** at sub-nm gaps better than 50 pm
  (this is the item that would unblock RT-3);
- (iii) an Ir (or any 5d transition metal) **ε(iξ)** at 0.5–0.7 nm from
  experiment or ab initio;
- (iv) a computed **tunnelling-mediated force** for a specific transition metal
  in the 0.5–2 nm range (the §5.6 UNQUANTIFIED term).

Item (ii) is the highest-value trigger: it is the only external development that
would change the §1 verdict from LOW to MEDIUM at 0.7 nm.

---

## §7 Timeline and capital cost

**All figures are ESTIMATES, labelled as such, not citations.** They are
order-of-magnitude, 2026 €, and must be replaced by quotations before any
decision. Where a range spans a factor of 2 that reflects genuine uncertainty,
not padding.

### 7.1 Itemised capital, personnel and running

**All figures are ESTIMATES, labelled as such, not citations** — order of
magnitude, 2026 €, to be replaced by quotations before any decision.

| item | low (€) | high (€) | notes |
|---|---:|---:|---|
| LT-UHV STM/AFM, 4–5 K bath, qPlus, + UHV prep chamber (LEED/Auger, sputter gun, e-beam heater to 1500 K, evaporators) — Createc LT-STM/AFM, Scienta Omicron LT class or Unisoku USM1300 | 1 100 000 | 1 900 000 | turnkey; **no magnet, no dilution fridge** |
| *(struck)* dilution-fridge upgrade | — | — | **DO NOT BUY** — Q-88: T buys nothing (would add €1.0–2.0 M) |
| *(struck)* superconducting magnet | — | — | **DO NOT BUY** — Ir is not magnetic (would add €0.3–0.6 M) |
| active vibration isolation + acoustic enclosure on an existing slab | 80 000 | 250 000 | VC-E class or better |
| *(conditional)* purpose-built low-vibration lab | 500 000 | 2 000 000 | **only if no suitable room exists — this is the item that fires the €3 M falsifier** |
| He recovery + small liquefier (or cryogen-free premium) | 150 000 | 400 000 | ~1000 L LHe/yr thereafter |
| Ir(111) single crystals ×4, < 0.1° | 8 000 | 20 000 | MaTecK / SPL class |
| Ir tip wire, etching rig, FIB apex shaping, SEM/TEM characterisation | 20 000 | 80 000 | FIB may be charge-back |
| independent z reference (interferometric/capacitive) + standards | 50 000 | 150 000 | |
| electronics, lock-in, pA preamp, spares | 40 000 | 90 000 | |
| **CAPITAL — existing suitable room** | **1 448 000** | **2 890 000** | |
| **CAPITAL — greenfield lab** | **1 948 000** | **4 890 000** | |
| postdoc ×3 yr + PhD ×3 yr + PI 20 % ×3 yr + consumables/travel | 510 000 | 750 000 | fully loaded, EU |

### 7.3 Three scenarios

| scenario | capital | + personnel | **TOTAL** | timeline |
|---|---:|---:|---:|---|
| **A — collaboration / beamtime on an existing LT-STM/AFM** (marginal cost only: crystals, tips, metrology, 2 person-years) | 80 000 – 260 000 | 340 000 – 500 000 | **€0.42 M – 0.76 M** | 18–24 months |
| **B — new instrument in an existing suitable building** | 1.45 – 2.89 M | 0.51 – 0.75 M | **€1.96 M – 3.64 M** | 30–42 months |
| **C — greenfield instrument + purpose-built low-vibration lab** | 1.95 – 4.89 M | 0.51 – 0.75 M | **€2.46 M – 5.64 M** | 42–54 months |

**Timeline breakdown for scenario B:** pre-registration + theory freeze 2 mo →
procurement + delivery 9–15 mo → install/commission 4–6 mo → Ir(111) prep
protocol development 3–6 mo (Ir is a hard surface; this is a real, commonly
underestimated line) → tip development 3 mo → measurement campaign 6–12 mo →
analysis + publication 6 mo.

### 7.4 Does the €3 M falsifier fire?

The queue falsifier: *"if required vacuum/vibration/thermal spec or capital cost
exceeds €3 M, measurement is engineering-infeasible and the floor remains
theoretical."*

**Spec half: NO.** §4 shows every vacuum, thermal, vibration and drift
requirement is met by commercial 2026 systems. **No spec is impossible.**

**Cost half: CONDITIONALLY.**

- Scenario **A: does NOT fire** (€0.42–0.76 M).
- Scenario **B: does NOT fire** at the low/mid of the band; **fires at the top**
  (€3.64 M).
- Scenario **C: FIRES** (up to €5.64 M).

**Ruling.** The falsifier as written **does not fire on the recommended path**
(scenario A, executing RT-1/RT-2 as a collaboration), and it does fire on the
build-your-own-lab path. **But cost is not the binding constraint and the
falsifier should not be relied on either way.** The two BLOCKERs in §1 are
metrological and epistemic: buying scenario C would deliver an instrument that
*still* cannot define d = 0 to 34 pm and *still* has no 10 %-specified theory
number to compare against. **Spending €5 M would not fix either blocker.** That
is the sentence to relay.

---

## §8 F3 check (REQUIRED)

**Script:** `scripts/t1_q116_f3_check.py` (numpy only, ~0.1 s).
**Run:** `python scripts/t1_q116_f3_check.py --check --aux`, 2026-09-02,
CPU-only, no Docker, no network. **18/18 gates PASS, exit 0.**
**Artifact:** `data/artifacts/q116/f3_check.json`.

### 8.1 The bound and the convention

The repo convention (`docs/qi-analysis.md` §1.2, lines 54–71) — massless,
minimally coupled scalar field in 4-D Minkowski, Lorentzian sampling along an
inertial worldline, Ford & Roman (1995):

```
|rho_QI(tau)| = 3 hbar c / (32 pi^2 (c tau)^4) = 3 hbar / (32 pi^2 c^3 tau^4) = A / tau^4
A = 3.717796e-62  J s^4 m^-3
```

Gate G1 recomputes A from CODATA constants and reproduces the frozen value to
< 2 × 10⁻⁵ relative.

### 8.2 Choice of boundary-layer thickness Δ, and why

τ ≡ Δ/c. Four Δ are evaluated; the reasoning is stated for each because this is
exactly the step where an F3 check can be gamed.

| Δ | value | justification | status |
|---|---|---|---|
| **gap s** | 0.7 nm | the vacuum region is the layer that *contains* the negative energy; s/c is the light-crossing time of the region an observer would traverse. **This is the primary, defensible choice.** | primary |
| **N8 period Λ = s + t** | 1.2201 nm | the volumetric convention's own cell: u\* ≡ E_add/(s+t). If you quote a density per cell, the cell length is the honest Δ. | primary |
| **Thomas–Fermi length λ_TF** | 0.0588 nm | the *metal*-side boundary layer over which the screening charge responds. Derived from the frozen ω_p = 1.36301e16 rad/s (n = 5.84e28 m⁻³, E_F = 5.49 eV). Shorter Δ ⇒ shorter τ ⇒ *weaker* constraint, so this is the permissive choice and is reported for completeness, not leaned on. | secondary |
| **retardation length c/ω_p** | 21.99 nm | **NOT a boundary-layer thickness.** It is the vdW→retarded crossover scale. Included deliberately as a **bug demo** (§8.4). | MISAPPLIED |

### 8.3 Results

| row | Δ (nm) | τ (s) | \|ρ_config\| (J/m³) | \|ρ_QI\| (J/m³) | ratio | verdict |
|---|---:|---:|---:|---:|---:|---|
| R1 u\* @ τ = s/c | 0.7000 | 2.3349e-18 | 1.4559e7 | 1.2508e9 | **1.164e-2** | WITHIN |
| R2 u\* @ τ = Λ/c | 1.2201 | 4.0698e-18 | 1.4559e7 | 1.3551e8 | **1.074e-1** | WITHIN |
| R3 pair ρ̄ @ τ = s/c | 0.7000 | 2.3349e-18 | 3.9679e7 | 1.2508e9 | 3.172e-2 | WITHIN |
| R4 pair \|p_z\| @ τ = s/c | 0.7000 | 2.3349e-18 | 8.1290e7 | 1.2508e9 | 6.499e-2 | WITHIN |
| R5 u\* @ τ = λ_TF/c | 0.0588 | 1.9630e-19 | 1.4559e7 | 2.5039e13 | 5.815e-7 | WITHIN |
| R6 **ideal PEC** @ τ = s/c | 0.7000 | 2.3349e-18 | 1.8051e9 | 1.2508e9 | **1.4432** | NEAR-SATURATION |
| R7 u\* @ τ = (c/ω_p)/c | 21.995 | 7.3367e-17 | 1.4559e7 | 1.2832e3 | 1.135e4 | **EXCEEDS — MISAPPLIED τ** |

**Headline: the proposed configuration sits at 1.16 % of the Ford–Roman bound at
its own gap-crossing time. It PASSES. There is no F3 exposure.**

### 8.4 Reading the two non-trivial rows honestly

**R6 — the ideal-PEC near-saturation is a statement about the convention, not
about our configuration.** The ratio is a *pure number, independent of gap*:

```
ratio_PEC = (pi^2/720) / (3/(32 pi^2)) = 32 pi^4 / 2160 = 1.44310
```

(gate G18; measured 1.44323, dev 9 × 10⁻⁵). An ideal Casimir cavity exceeds the
*naive Minkowski-vacuum* Ford–Roman bound by exactly 44 % at τ = d/c, at every
separation. This is the textbook reason the correct statement for a Casimir
configuration is Ford & Roman's **difference inequality** — the QI constrains the
difference between the field state and the *Casimir vacuum*, not the difference
from the Minkowski vacuum. **R6 is not a violation and it is not a discovery; it
is the known O(1) near-saturation, and it is quoted here so nobody re-derives it
as news.** Real Ir at 0.7 nm is 2.198 % of PEC and therefore sits a factor 86
further inside.

**R7 — a deliberately misapplied τ manufactures a factor-11 346 "violation".**
Feeding Δ = 22 nm (the retardation length) into a τ⁻⁴ bound gives a ratio of
1.13 × 10⁴. **This is a BUG DEMO, not a result (F3).** It is on the record for
one reason: it shows exactly how an F3 check gets gamed — pick a large Δ, get a
"violation", call it a discovery. The gate `G14 only MISAPPLIED-TAU exceeds`
asserts that R7 is the *only* row that exceeds; if any physically-defended row
ever joins it, that is a bug in the calculation, not a breakthrough.

### 8.5 Gate list (18/18 PASS)

| gate | asserts |
|---|---|
| G1 | A recomputed from CODATA = 3.717796e-62 (frozen) |
| G2 | PEC density via \|E_PEC\|/s = π²ħc/(720 s⁴), two routes agree to 9e-5 |
| G3 | E_flat/E_PEC = 0.02198 (frozen 2.198 %) |
| G4 | u\* × Λ = 1.7763e-2 J/m² = the record-path E_add — the volumetric convention is self-consistent |
| G5 | p_z = η·ρ̄ with η = 2.0487 (not 2, not 3) |
| G6 | the 0.7 nm and 5 nm records are 67× apart — brief-artefact guard |
| G7–G13 | each F3 row's computed verdict equals its pre-stated expectation |
| G14 | **only** the MISAPPLIED-τ row exceeds the bound |
| G15 | the bound is strictly monotone decreasing in τ |
| G16 | λ_TF ∈ [0.04, 0.10] nm from the frozen ω_p |
| G17 | c/ω_p ∈ [20, 30] nm — 0.7 nm is deep in the vdW limit |
| G18 | PEC ratio = 32π⁴/2160 exactly (gap-independent) |

### 8.6 Firewall

- **F1** (vacuum energy extraction): clean. The observable is a *difference* of
  interaction energies referenced to infinite separation. Nothing is extracted;
  approaching the surfaces costs work to reverse.
- **F2** (reactionless thrust): clean. Not applicable.
- **F3** (QI-violating results): clean. No physically-defended row violates. The
  one exceeding row is a labelled bug demo with its own gate.
- **F4** (capability timelines): clean. No date is attached to any capability.
  §7's timelines are project schedules for a *measurement*, not a portal.
- **Invariants untouched:** 12.6356 / ±0.1411 / 15.24 / u\* = 1.4559003e7 J/m³.
  No frozen document edited. No solver run. No new floor number produced.

---

## §9 Pre-registration checklist — what must be frozen before hardware

Nothing below may be decided after seeing data.

**Theory side.** (1) Freeze the prediction curve E_Lifshitz(d) for Ir/vac/Ir on
the record ε path over 0.4–30 nm, committed as a gated artifact with the
±0.1411 envelope explicit. (2) Freeze the exponent prediction
η(d) = −d·dln|E|/dln d with η(0.7 nm) = 2.0487 pinned — this is the RT-1
observable. (3) Freeze the beyond-PFA model, or declare PFA and carry a 1 % term.
(4) Freeze the d = 0 convention: d is measured from the topmost ion-core plane,
and the +0.003385 nm reflection-plane shift is already inside the frozen band.
(5) Freeze the nonlocal/tunnelling term's status as UNQUANTIFIED so it cannot
become a post-hoc fudge factor.

**Experiment side.** (6) Fit protocol: (A, d₀) are the only free parameters; fit
range 0.5–3 nm; weighting and goodness-of-fit acceptance stated in advance.
(7) Tip acceptance: R from electrostatic calibration with stated tolerance;
atomic-resolution image before and after every curve; explicit rejection rule if
pre/post images differ. (8) Terrace acceptance: ≥ 50 nm wide, ≥ 10 nm from any
step, imaged. (9) Blind analysis: fit d₀ with the theory amplitude hidden;
unblind once. (10) N ≥ 3 independent tips, N ≥ 2 crystals — one tip is not a
result. (11) Stopping rule pre-declared; no stopping when the answer looks good.
(12) Failure declaration pre-written, e.g. *"if fitted η(0.7 nm) differs from
2.0487 by > 0.15, local Lifshitz for Ir at sub-nm gaps is falsified"* — and that
this would be reported. (13) Cross-checks logged regardless of outcome: log I(z)
slope → apparent barrier height; G₀ approach on a sacrificial tip; V₀(z)
flatness. (14) Claim scope written before the run: this certifies the flat-pair
kernel; it does **not** move 12.6356, does **not** validate the N8 stack, does
**not** test Q-31's film systematic (§1.1, §2.4).

---

## §10 Provenance

| # | number | value | source |
|---|---|---|---|
| 1 | E_flat @ 0.7 nm | −2.77750e-2 J/m² | STATE.md; `theorist/2026-08-29-p1-test1-tmuv.md` §2.1 [FROZEN] |
| 2 | E_PEC @ 0.7 nm | −1.2636 J/m² | same §2.1 [FROZEN] |
| 3 | fraction of PEC | 2.198 % | same §2.1; gate G3 |
| 4 | ρ̄ (gap-attributed) | −3.9679e7 J/m³ | same §2.1 [FROZEN] |
| 5 | p_z (exact T_zz) | −8.1290e7 J/m³ = 81.29 MPa | same §2.1 [FROZEN] |
| 6 | η = p_z/ρ̄ | 2.0487 | same §2.1 [FROZEN]; gate G5 |
| 7 | E_flat @ 5 nm (the *other* record) | −4.129250e-4 J/m² | Q-90 gate list; gate G6 |
| 8 | u\* | 1.4559003e7 J/m³ | `theorist/2026-09-03-p2-feibelman.md`; §2.2 of P1-Test-1 [FROZEN] |
| 9 | N8 period Λ | 1.2201 nm (s 0.7 + t 0.5201) | P1-Test-1 §2.2 [FROZEN] |
| 10 | E_add, record path | −1.7762e-2 J/m² | P1-Test-1 §2.2; gate G4 reproduces 1.7763e-2 |
| 11 | certified floor / band | 12.6356 orders / ±0.1411 | STATE.md [FROZEN] |
| 12 | band as a percentage | +38.4 % / −27.7 % | this run (10^±0.1411) |
| 13 | finite-T bracket @ 0.7 nm | 2.777452e-2 → 2.780095e-2 → 2.788080e-2 J/m² | STATE.md line 56; `theorist/2026-08-31-finite-t-floor.md` (Q-88) [FROZEN] |
| 14 | Ir Drude ω_p, γ | 1.36301e16, 3.39944e14 rad/s | `scripts/lifshitz_ref.py:63` [FROZEN] |
| 15 | retardation length c/ω_p | 21.99 nm | this run; gate G17 |
| 16 | Thomas–Fermi length | 0.0588 nm (n = 5.84e28 m⁻³, E_F = 5.49 eV) | this run; gate G16 |
| 17 | Ford–Roman prefactor A | 3.717796e-62 J s⁴ m⁻³ | `docs/qi-analysis.md` §1.2 [FROZEN]; gate G1 |
| 18 | F3 primary ratio (u\*, τ = s/c) | 1.164e-2 | this run, `data/artifacts/q116/f3_check.json` |
| 19 | PEC / naive-FR ratio | 1.44310 = 32π⁴/2160 | this run; gate G18 |
| 20–33 | all metrology arithmetic — PFA forces 1.745/17.45/174.5/1745 nN; gradients 5.11/51.08/510.8/5108 N/m; PFA footprint 11.83 nm; qPlus noise 5.03 fN/√Hz and Δf = −354.7 Hz, SNR 3.5e6; electrostatics 903 Pa @10 mV and V(1 %) = 300 mV; roughness 1.593 % @σ = 0.05 nm; Ir(111) step 0.2216 nm; corrugation damping 7.5e-9; gap sensitivity 2.93 %/10 pm and 34.2 pm for the gate; tunnelling G/G₀ = 5.63e-5, 43.6 pA @10 mV, 21.7 %/10 pm (φ = 5.7 eV, order-of-magnitude); 1 cm² pair 8129 N / 0.0342 nm | this run, `data/artifacts/q116/f3_check.json` keys `metrology.*` |
| 34 | quadrature totals S-A/S-B/S-C/S-D | 16.34 / 9.78 / 8.74 / 7.86 % | this run, `budget.scenarios` |
| 35 | reflection-plane shift δ_eq @ 0.7 nm | +0.003385 nm | `theorist/2026-09-03-p2-feibelman.md` (Q-24 pin P12) [FROZEN] |
| 36 | Q-31 discontinuity bracket | +0.337 … +0.520 orders | STATE.md L2214–2258 [FROZEN] |
| 37 | Ir film density series | 18–38 % @1.6–2.0 nm, 80 % @4.0 nm, 89 % @5.7 nm | STATE.md line 16 (Q-111) [FROZEN]; Schmitt, *Coatings* 11, 173 (2021) |
| 38 | transducer noise figures (MEMS 23 fN, soft cantilever 0.30 fN) | as quoted | POC §7 [FROZEN] |
| 39 | Intravaia environmental spec (2.6e-5 Pa, <10 pm, δD 0.25 nm) | as quoted | POC §8.3 / §11 [FROZEN] |
| 40 | Decca precision 0.19 % @ 160 nm | as quoted | POC §11 [FROZEN] |
| 41 | Ederth 20–100 nm record | as quoted | POC §11 [FROZEN] |
| 42 | cost figures §7 | all | **ESTIMATE — not a citation. Replace with quotations before any decision.** |
| 43 | commercial LT-STM specs §4 | mixed | Createc drift/pressure-range **verified** (createc.de); other catalogue figures **UNVERIFIED** |

---

## §11 One-paragraph summary for relay

A 10 % absolute measurement of the Ir/vacuum/Ir interaction energy at a 0.7 nm
gap is **not feasible** (LOW), for two reasons that money does not fix: the
absolute separation zero would have to be known to 34 picometres (nobody defines
d = 0 between two metals better than ~50 pm, and the definition itself is
model-dependent at that level), and the frozen prediction it would be compared
against is only specified to +38 %/−28 %. Everything else is fine — the vacuum,
temperature, vibration and drift specs are all met by commercial 2026 4 K LT-STM/
AFM systems, patch potentials are a thousand times less important at 0.7 nm than
at 100 nm, the signal-to-noise on a qPlus sensor is 3.5 × 10⁶ in one second, and
the gap is mechanically stable against jump-to-contact for k = 1800 N/m up to a
1 µm tip radius. Cryo-torsion balances are ruled out outright (a 1 cm² pair at
0.7 nm would carry 8129 N and need 0.034 nm flatness). The right experiment is
a **shape test**: sweep 0.5–3 nm on one Ir(111) terrace with one characterised
Ir tip, fit the frozen Lifshitz curve with the distance offset free, and test
the predicted exponent η = 2.0487 — or, if an absolute number is wanted, do it
at 2–3 nm where the budget closes at 8.7 %/7.9 %. Either way, this is a
**certification** instrument like M-03: it can collapse the ±0.1411-order band,
and it cannot move the 12.6356-order gap. The Ford–Roman check passes with
enormous margin (1.16 % of the bound at τ = gap/c); the only row that "violates"
is a deliberately misapplied τ kept in the script as a bug demo.
