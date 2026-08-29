---
tags: [t1, theorist, casimir, iridium, floor, lifshitz, tunneling, scuff, m03, q67]
type: agent-report
date: 2026-08-29
filename-date: 2026-09-12 (dispatcher-specified path; work performed 2026-08-29)
task: Q-67 / M-03 diagnostics — sub-nm Ir Lifshitz curve, tunneling threshold, eps uncertainty at xi_c, and the class of the SCUFF failure
script: scripts/t1_q67_m03_diag.py (--check = 8 pins P1-P8, PASS, ~60 s; --all ~5 min, no Docker)
artifact: data/artifacts/m03/q67_m03_diagnostics.json, data/artifacts/m03/q67_eflat_ir_sub_nm.png
inputs: N8 (2026-08-06-floor-volumetric.md), N3 (nonlocal-floor.md), N3b (tunneling-floor.md),
        M-03 forensics (2026-08-26-m03-floor-forensics.md), Q-36 film-eps gap,
        Q-37 tunneling verify, Q-66 interdigitated (2026-09-15-q66-interdigitated-casimir.md),
        P3a Ir eps2 scan (2026-08-29), data/artifacts/m03/t1_m03_scuff.json,
        data/artifacts/q66/interdigitated.json
status: delivered — no frozen doc edited, no number of record moved
firewall: F3 — every quantity here is a static, T = 0 equilibrium Casimir energy.
          No sampling time, no Ford-Roman quantity, no QI claim attaches to any
          line of this report. Nonlocality and tunneling only reduce |E| (pin P3).
---

# Q-67 / M-03 diagnostics — the SCUFF miss is a quadrature bug in the runner's ξ-rule, not a statement about Lifshitz

## §0 Verdict in five lines

1. **(4) The SCUFF failure is (a): a solver-configuration bug on the material
   path — specifically the ξ-quadrature rule — with (b) a coarse-mesh error
   that was masking it. It is not (c).** Once the runner's GL-10 ξ-rule is
   charged, the two *fine-mesh* flat-Ir rows on record agree with the exact
   Lifshitz/TMM answer to **−1.7 % and +5.3 %** (mean +1.8 %), i.e. inside the
   PEC control's own **+8.3 %** mesh residual at the identical cell and mesh.
2. **The reason is measurable and one-sided.** For iridium at 0.7 nm,
   **82.9 %** of the ξ-integrand's weight lies *below* the lowest GL-10 node
   (22.07 eV, on [0, 1691 eV]); for PEC in the same cell only **8.6 %** does.
   Same rule, same mesh: PEC quadrature factor **1.0001**, Ir **0.6292**.
3. **(1) The Lifshitz curve does NOT soften below 0.7 nm.** Over
   s ∈ [0.5, 1.0] nm the local running exponent moves **2.072 → 2.033**
   (−1.9 %), monotone, curvature of one sign, zero inflection points. The
   strong softening in the *corrected* curve (p 2.043 → 0.975) is **entirely
   the N3b tunneling charge**, which SCUFF does not model at all.
4. **(2) The thresholds do not align, and Lifshitz keeps growing.** N3b's Au
   stall reproduces at s\* = 0.40 / none / 0.70 nm; **Ir has no stall anywhere
   above 0.20 nm** on any of the 9 rungs. |E_Ir| grows monotonically through
   and below the entire Au 0.4–0.7 nm window.
5. **(3) u\*(0.7 nm) band from ε input error alone: 1.365e7 – 1.845e7 J/m³ =
   12.533 – 12.664 orders (width 0.131 orders).** The record's 12.636 sits
   inside it, 0.028 orders from the pessimistic edge. **Nothing moves.**

---

## §1 Deliverable 1 — E_flat,Ir(s), s = 0.5 … 1.0 nm, SRM + tunneling on

Computed on the `lifshitz_ref` / `t1_floor_volumetric` code path of record:
local Lifshitz (`lifshitz_E_per_A(s, eps_ir)`), the N3 spatially-resolved-model
(SRM) nonlocal correction as a rigid reflection-plane shift, and the N3b
tunneling charge as the **maximin over 9 rungs** (3 junction
parametrizations × 3 γ_t brackets) — i.e. the worst variant is charged at
every gap, exactly as the floor of record does.

`p(s) = −d ln|E| / d ln s` and `dp/d ln s` are evaluated on a **0.025 nm
auxiliary grid (0.450 … 1.100 nm, 27 points)**, not by differencing the six
answer points, so the slope is resolved rather than inferred.

| s (nm) | \|E\|_local | \|E\|_SRM | \|E\|_SRM+tun | SRM/loc | tun/SRM | p_local | p_S+T | dp/dln s |
|---|---|---|---|---|---|---|---|---|
| 1.00 | 1.3323e-02 | 1.3143e-02 | 1.3125e-02 | 0.9865 | 0.9987 | 2.072 | 2.043 | +0.267 |
| 0.90 | 1.6566e-02 | 1.6322e-02 | 1.6249e-02 | 0.9852 | 0.9955 | 2.064 | 2.003 | +0.537 |
| 0.80 | 2.1116e-02 | 2.0773e-02 | 2.0474e-02 | 0.9837 | 0.9856 | 2.057 | 1.909 | +1.118 |
| 0.70 | 2.7775e-02 | 2.7270e-02 | 2.6094e-02 | 0.9818 | 0.9569 | 2.049 | 1.700 | +2.016 |
| 0.60 | 3.8066e-02 | 3.7282e-02 | 3.3010e-02 | 0.9794 | 0.8854 | 2.041 | 1.336 | +2.477 |
| 0.50 | 5.5182e-02 | 5.3869e-02 | 4.0574e-02 | 0.9762 | 0.7532 | 2.033 | 0.975 | +1.142 |

Units J/m²; worst rung is `cond_mid/au_anchor` at every point in the window.

**Inflection test.** Two independent criteria, both on the [0.5, 1.0] nm window:

- `|E|` monotone growing as s falls: **TRUE** on the SRM+tunneling curve (and
  trivially on the local one). No turnover, no plateau.
- Sign changes of `dp/d ln s` (= curvature of ln|E| in ln s): **0** on the
  local curve and **0** on the SRM+tunneling curve. Curvature is strictly
  positive throughout; there is no inflection point in the window.

**Local Lifshitz p ∈ [2.033, 2.072], `dp/dln s` ∈ [+0.040, +0.075].** That is
the textbook monotone approach to the non-retarded van-der-Waals `s^-2` law
from above — a **1.9 % drift in the exponent over a factor-2 gap change**.
There is nothing here for a solver to "fail to reproduce": on the scale of the
M-03 discrepancy (a factor 0.62), the sub-nm Lifshitz curve is a straight line
on log-log paper.

**The corrected curve does soften, hard — and that is the point.** p_S+T falls
2.043 → 0.975 over the same window, with `dp/dln s` peaking at +2.49 near
0.6 nm. But that softening is the N3b tunneling charge (tun/SRM 0.9987 →
0.7532), and **SCUFF has neither tunneling nor SRM in it**: `scuff-cas3D` was
fed `MATERIAL_BLOCKS['Ir']`, a local, sharp-interface, dispersive ε(iξ). The
object SCUFF is trying to reproduce is the **grey curve**, not the red one.
Comparing the SCUFF miss against the corrected curve would be a category
error; the M-03 ratio of record (0.6185) is correctly quoted against the local
TMM value (2.777e-2 J/m²), and that is what §4 uses.

Plot: `data/artifacts/m03/q67_eflat_ir_sub_nm.png` (three panels: the curves,
the running exponent, the curvature; the N3b Au stall window is shaded).

---

## §2 Deliverable 2 — tunneling threshold vs the Lifshitz curve

**They do not align. Lifshitz predicts continued growth well below the
tunneling threshold, and the tunneling model itself does not stall on Ir.**

N3b's Au brackets reproduce exactly on N3b's own machinery (pin P5):

| Au variant | s\* (first local max, scanning inward) |
|---|---|
| `cond_wkb` | 0.40 nm |
| `dens_wkb` | none above 0.20 nm |
| `cond_mid` | 0.70 nm |
| worst-of-3 | 0.70 nm |

Iridium, all 9 rungs (3 variants × γ_t ∈ {film, bulk, au_anchor}):

| rung | s\* |
|---|---|
| all 9 | **none above 0.20 nm** |

Suppression F(s) = \|E_SRM+tun\| / \|E_SRM\| on the worst rung: 1.0001 (1.5 nm),
0.9987 (1.0), 0.9569 (0.7), 0.8854 (0.6), **0.7532 (0.5)**, 0.5931 (0.4),
0.4734 (0.3), 0.4185 (0.2). Monotone, always ≤ 1 (F3 gate, pin P3).

Reading:

- At the **top** of N3b's Au stall window (0.7 nm) iridium has surrendered
  only **4.3 %** of its Lifshitz energy to tunneling, and \|E\| is still
  growing at p = 1.70.
- At the **bottom** (0.4 nm) it has surrendered 40.7 % — and \|E\| is *still*
  growing (5.00e-2 vs 2.61e-2 J/m² at 0.7 nm).
- The gap where Ir's growth would die is below 0.20 nm, i.e. **below the
  continuum limit** (0.7 nm ≈ 2.6 Ir atomic diameters; 0.2 nm is less than
  one), so the honest statement is *"no stall inside the model's domain of
  validity"*, not *"no stall"*.

This is the ε_b effect established in Q-37 and re-confirmed here: F rises
monotonically with the plate's bound background ε_b(0) (Drude-Au 1 → KK-Au
8.16 → **Ir 76.0**), because a large surface admittance means the junction
barely perturbs r_TM. **Iridium is hard to short.** N3b §3's
"baseline-independent knee" remains withdrawn (Q-37).

**Consequence for the SCUFF question: none.** The 0.4–0.7 nm stall window is a
property of the *tunneling model*, which lives outside SCUFF entirely. A stall
that the solver does not model cannot be a thing the solver failed to
reproduce.

---

## §3 Deliverable 3 — Ir ε(iξ) uncertainty at ξ_c = 141 eV → u\*(0.7 nm)

ξ_c = c/2s at 0.7 nm = 2.1414e17 rad/s = **140.95 eV** (pin P2).

Every dataset in the repo that has a say at that frequency was rebuilt through
the *same* KK chain (`_custom_spine` reproduces `t1_ir_eps_ixi.build('A')` to
**0.00e+00**, pin P6), then pushed through the **record path**
`u_of(0.7, t\*, eps_plate=variant, tun='worst', srm=True)` with t\* re-optimised
per variant.

### 3a Measurement-uncertainty class

| variant | ε(iξ_c) | /fit | t\* (nm) | u\* (J/m³) | orders | Δ |
|---|---|---|---|---|---|---|
| `fit_of_record` (Drude+4-osc, what SCUFF is fed) | 1.07811 | 1.0000 | 0.5203 | 1.4559e7 | 12.636 | −0.000 |
| `spineA_Windt` (Schmitt-MS + Hass-300C + Windt) | 1.07953 | 1.0013 | 0.5202 | 1.4560e7 | 12.636 | −0.000 |
| `spineB_Windt` (Schmitt-ALD + Hass-40C + Windt) | 1.07576 | 0.9978 | 0.5188 | 1.3648e7 | 12.664 | **+0.028** |
| `spineA_fsum_renorm` (f-sum closure, upper bracket) | 1.10974 | 1.0293 | 0.5133 | 1.8454e7 | 12.533 | **−0.103** |
| `spineA_OCDB_at_xic` (PTB OCDB 2026 over 35.4–248 eV) | 1.08076 | 1.0025 | 0.5204 | 1.4581e7 | 12.635 | −0.001 |
| `spineA_Henke_above_100` (Henke f1,f2 from 100 eV) | 1.08737 | 1.0086 | 0.5218 | 1.4696e7 | 12.632 | −0.004 |

**Band: u\* ∈ [1.3648e7, 1.8454e7] J/m³ = 12.533 … 12.664 orders,
width 0.131 orders.** Worst edge `spineB`, best edge `fsum_renorm`.

Three things this shows that the record did not have:

- **ξ_c is not where the uncertainty lives, and it is not where the energy
  lives.** All six ε variants agree at ξ_c to within **±2.9 %**, and the three
  genuinely independent EUV/soft-X-ray datasets (Windt 1988 e-beam film /
  PTB OCDB 2026 43 nm film / Henke 1993 atomic scattering factors) agree to
  **0.9 %**. Meanwhile only **0.24 %** of the 0.7 nm energy sits above ξ_c at
  all (median 7.6 eV, 90 % below 31.2 eV; the 100–200 eV window carries
  0.67 %). The 0.131-order band is driven by the **low-ξ / f-sum** end, not by
  the closest-approach frequency. Anyone auditing ξ_c is auditing the wrong
  decade — a useful correction to the intuition that ξ_c = c/2s is "the"
  relevant frequency for a sub-nm gap. (Consistent with the M-03 forensics
  spectral result, now re-derived at 0.7 nm on an independent variant set.)
- **The spine-A/spine-B "two-spine" band is blind at ξ_c**: both spines take
  Windt over 100–517 eV, so their difference at 141 eV (0.35 %) is a KK
  echo from lower branches, not an independent measurement. The OCDB and
  Henke swaps are the first genuinely independent probes of that band in the
  floor's error budget, and they cost **−0.001 and −0.004 orders**.
- **The band is asymmetric and centred essentially on the record.** 12.636
  sits 0.028 from the pessimistic edge and 0.103 from the optimistic one.

### 3b Film-quality class (a different question, carried separately)

Density-deficit proxy χ = ε − 1 scaled by f, on the Q-36 rungs:

| variant | ε(iξ_c) | u\* (J/m³) | orders | Δ |
|---|---|---|---|---|
| `film_chi_x0.891` (Schmitt-ALD 5.7 nm) | 1.06959 | 1.3363e7 | 12.673 | +0.037 |
| `film_chi_x0.680` (Paul XPS 0.9 nm) | 1.05311 | 1.0903e7 | 12.761 | +0.125 |
| `film_chi_x0.377` (Schmitt-ALD 1.6 nm) | 1.02945 | 6.894e6 | 12.960 | +0.324 |
| `film_chi_x0.182` (Schmitt-ALD 2.0 nm) | 1.01422 | 3.785e6 | 13.221 | +0.585 |

**Band 12.673 … 13.221 orders (width 0.548).** This is *not* measurement
uncertainty — it is the physical question "is a 0.52 nm Ir film bulk-like?",
which Q-36 already answered ("nobody has measured it") and which Q-31's
percolation bracket already charges. **Do not add these two bands.** Reported
separately so the two systematics are not conflated, and so the honest answer
to the brief's question ("the band of u\* that would survive if the Lifshitz
machinery is sound but the input ε is off") is unambiguous:

> **u\*(0.7 nm) ∈ [1.365e7, 1.845e7] J/m³ = 12.533–12.664 orders** from ε
> measurement error, widening to **12.533–13.221 orders** if the film-density
> axis is opened as well (already carried elsewhere; double-counting risk).

---

## §4 Deliverable 4 — what kind of failure is the SCUFF miss?

### 4a The structural argument (why (c) is excluded a priori)

For a **flat, parallel, semi-infinite pair** there is no modelling gap between
`scuff-cas3D` and the Lifshitz/TMM reference. Both solve the *identical*
mathematical problem: macroscopic Maxwell at imaginary frequency, sharp
interfaces, local isotropic ε(iξ), zero temperature. The TMM expression is the
**exact closed-form solution** of that boundary-value problem, and
`scuff-cas3D` is a discretisation of it. Moreover both consume the *same* ε:
SCUFF is handed `MATERIAL_BLOCKS['Ir']`, which is pinned to `lifshitz_ref.EPS['Ir']`
and to `eps_ir_fit` to **< 1e-4** by `foundry/tests/test_ir_dielectric.py`.

Therefore a SCUFF-vs-TMM *ratio* on a flat pair **cannot** carry information
about whether the Lifshitz model extrapolates correctly to sub-nm gaps, film
quality, nonlocality, or tunneling. Any such error moves **both** numbers
together and cancels in the ratio. The ratio can only report a
discretisation, quadrature, formulation or reference-state error. **Hypothesis
(c) is not merely unsupported here — it is unfalsifiable by this measurement.**

Sizing it anyway, as a sanity counterfactual: to fake the M-03 ratio 0.6185 by
an ε deficit alone would require **χ × 0.493**, i.e. an iridium film at roughly
half its bulk polarisability. That is inside the measured ALD range
(χ × 0.182 … 0.891) — so it is not *absurd* — but it would also drag the TMM
reference down by the same factor and produce **no ratio at all**.

### 4b The positive account: the runner's ξ-rule

The runner's protocol is **GL-10 Gauss–Legendre in ξ on [0, 6c/s]**, inherited
unchanged from the PEC validation work. At s = 0.7 nm that interval is
[0, 1691 eV] and the **lowest node sits at 22.07 eV**.

| | fraction of ξ-weight *below* 22.07 eV | GL-10 / exact |
|---|---|---|
| **PEC**, 0.7 nm | **8.6 %** | **1.0001** |
| **Ir**, 0.7 nm | **82.9 %** | **0.6292** |
| Ir, 0.7 nm, GL-32 | — | 1.0033 |

That is the whole story. A PEC pair's ξ-integrand is broad and retardation-
dominated (weight concentrated near ξ_c), so GL-10 on [0, 6c/s] integrates it
to 5 significant figures. A dispersive metal's integrand is **not** — Ir's
energy median sits at 7.6 eV, a factor 3 *below* the rule's lowest node — so
GL-10 simply never samples where the energy is. The rule was validated on the
one material for which it happens to be exact and then applied to the one for
which it is not.

### 4c The three flat-Ir rows on record, reconciled

All ratios vs the same exact TMM value (−2.7775e-2 J/m²):

| row | cell | panel | E/E_TMM | / GL-10 prediction (0.6292) |
|---|---|---|---|---|
| M-03 | square 1.4 nm | 0.35 nm | 0.6185 | **0.983** |
| Q-66 | rect 2.8 × 0.7 nm | 0.70 nm | 0.9779 | 1.554 |
| Q-66 | rect 2.8 × 0.7 nm | 0.35 nm | 0.6623 | **1.053** |
| PEC control (Q-66) | rect 2.8 × 0.7 nm | 0.35 nm | 1.0830 | 1.083 (vs PEC prediction 1.0001) |

- The two **fine-mesh** rows, from two different sessions and two different
  unit-cell shapes, land at **0.983 and 1.053** of the quadrature prediction —
  mean **+1.8 %**, spread **7.1 %**, which is precisely the cell-shape
  systematic Q-66 recorded as its G1 miss and which the PEC control shows with
  the same sign and size.
- The **coarse-mesh** row is the outlier at **+55 %**. Its apparent agreement
  with TMM (0.978) was **two errors cancelling**: a coarse mesh that
  over-predicts by ~1.55× against a ξ-rule that under-predicts by 0.63×.

**This revises the Q-66 side finding, and the revision should travel.** Q-66
recorded "SCUFF's dielectric two-current REGIONS path is not mesh-converged at
0.7 nm — the flat Ir pair moves −32 % under one mesh halving, *away* from
TMM". The −32 % is real, but it is **not** drift away from the right answer: it
is the mesh converging *onto* the correct answer **of the protocol as
configured**, whose ξ-rule was already 0.63× low. Corrected reading:

> The dielectric path is converging normally. It converges to the wrong
> number because the ξ-quadrature rule is wrong for a dispersive material.
> Nobody should read the M-03 ratio 0.6185 as evidence about the dielectric
> BEM formulation either.

### 4d Verdict

**(a) — a solver-configuration bug on the material path, compounded by (b) at
coarse mesh. Not (c).**

Attribution of the M-03 factor 0.6185, in order of size:

1. **ξ-quadrature (GL-10 vs the Ir integrand): ×0.629** — ~98 % of the miss.
   This is the bug. It is in the *runner's protocol*, not in SCUFF's physics,
   not in the Ir material block, and not in Lifshitz.
2. **Mesh: +8.3 %** at panel = gap/2, established independently by the PEC
   control at the identical cell and mesh, so it is a geometry-side residual,
   not a dielectric-path pathology. Real, bounded, and of the wrong sign and
   size to matter here.
3. **Unit-cell shape: 7.1 %**, the Q-66 G1 miss; cancels in like-for-like
   ratios.
4. **Reference-state (self-energy): factor ~6.37 on the *film* rows only**
   (M-03 forensics) — irrelevant to the flat rows, decisive for the film rows.
5. **Lifshitz-model extrapolation: 0 %** — structurally unmeasurable by this
   comparison (§4a).

The M-03 forensics report reached the same place from the opposite direction
(reconstructing all five rows to 0.4–6.9 %) and pre-registered the fix. Its
forecast is now confirmed a second way: **GL-32 brings the flat-Ir factor to
1.0033**, i.e. a re-run at GL-32 should land the flat-Ir row within a few
percent of TMM, as forecast (1.016).

### 4e What this does and does not license

- It does **not** verify the floor. M-03's actual purpose — a 3-D BEM
  verification of the floor *cell* — remains **OPEN**. What is now closed is
  the question "does the SCUFF disagreement mean iridium/Lifshitz is wrong
  below 1 nm?" Answer: no, and it could not have.
- It does **not** move 12.64 or 15.24. Nothing in this report touches the
  numbers of record.
- It **does** mean the next SCUFF re-run must fix the ξ rule (GL-32, or better
  a log-spaced rule matched to the material's own ξ-weight) **and** add the
  self-energy term to the film reference, or difference two gaps. Running the
  frozen v2 amendment unchanged would fail again, worse (M-03 forensics
  forecast, unchanged by this work).

**Recommendation (protocol, for the coordinator):** the ξ-rule should be
selected per material from the measured ξ-weight of the target, not inherited
from the PEC validation. A cheap, general guard: before any dielectric row,
compute the fraction of the CPU-side ξ-weight below the rule's lowest node and
refuse the run if it exceeds ~10 %. That check costs seconds and would have
caught M-03 before 5 hours of container time.

---

## §5 Reproduction

```
source .venv/bin/activate
python scripts/t1_q67_m03_diag.py --check      # 8 pins, ~60 s
python scripts/t1_q67_m03_diag.py --all        # ~5 min, JSON + plot
```

Pins: P1 floor of record reproduces (1.455900e7 J/m³, 12.6356 orders);
P2 ξ_c convention; P3 F3 gate (max SRM/tun ratio 0.998668 ≤ 1);
P4 monotone growth 1.0 → 0.5 nm; P5 N3b Au stall reproduces in [0.40, 0.70] nm;
P6 custom-branch spine builder ≡ `t1_ir_eps_ixi.build('A')` (dev 0.00e+00);
P7 GL-10 quadrature factor = 0.6292 (M-03 forensics); P8 TMM flat-Ir 0.7 nm
reference matches the M-03 prereg to 1.4e-4 (quadrature-grid difference).

## §6 Lessons

- **A quadrature rule validated on PEC is not validated.** PEC is the one
  material whose ξ-integrand is scale-free; every dispersive material puts its
  weight somewhere else. Validate the rule against the *target's own*
  spectral weight, not against the easiest case.
- **Two errors that cancel are worse than one that does not.** The coarse-mesh
  flat-Ir row agreed with TMM to 2 % and was wrong for two reasons at once;
  the "failing" fine-mesh row was the honest one. A refinement that moves
  *away* from the reference is evidence about the protocol, not about nature —
  check what the protocol's own converged answer should be before concluding
  the solver is broken.
- **When two calculations share an input, that input cannot explain their
  ratio.** Worth making a standing check: before attributing a solver
  discrepancy to physics, ask whether the physics in question is upstream of
  the difference or common to both sides.
