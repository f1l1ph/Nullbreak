---
tags: [foundry, t1, design, l2, two-plate, interpenetration, prereg]
type: design
date: 2026-07-24
pre-registrations: scripts/t1_compute_l2_prereg.py
literature-anchor: Wang et al. 2021 (Nat. Commun. 12, 600)
---

# T1-L2 — Two-plate track design (interpenetration-adjacent physics)

**Pre-registration:** predictions computed by
`scripts/t1_compute_l2_prereg.py`.  That script generates the PFA-reference
values AND the sidewall-PEC ceiling benchmarks for every row in this document.
The four rows targeting SCUFF evaluation store their pre-registered interval in
`data/t1_l2_prereg.json`.

This document specifies the sweep protocol for **L2 — two structured plates**
as scoped in [`t1-levelset-design.md`](t1-levelset-design.md) §L2.  It is a
*design-only deliverable*: CPU-only, no Docker, no SCUFF-EM runs.  The protocol
can be handed off to the solver pipeline (sweep-008 or later) when a container
slot opens.

---

## 0. Why two plates — the interpenetration lever

Every existing T1 row (sweeps 002–007) is a **single structured plate** facing
a **flat counter-plate**.  This family has two intrinsic limits:

1. **The min-gap ceiling.**  The minimum local gap is set by the feature-height
   constraint C1 (≥5 nm).  For a single plate against a flat, the closest
   approach is `d − h ≥ 5 nm`.  With two plates, the closest approach for
   *aligned* teeth is `d − 2h ≥ 5 nm` — but with *offset* teeth, the surfaces
   can interpenetrate: the minimum approach is set by the **lateral** gap
   between sidewalls, not the vertical gap.

2. **The PFA-projection blind spot.**  PFA integrates only z-wise surface
   separations.  Vertical sidewalls — which contribute nothing to z-projection —
   can produce the dominant Casimir interaction when teeth interpenetrate
   (Wang et al. 2021).  The corrugated family's η-vs-PFA metric is blind to
   this; the two-plate track switches to **absolute E/A** for the
   interpenetration regime.

The Wang 2021 anchor gives us a published, SCUFF-EM-validated case of
precisely this physics — a regression row that comes free with the
literature anchor.

---

## 1. Parameterization

### 1.1 Geometry

Two **identical** plates with period λ, extruded in x (2D-invariant,
SCUFF-EM-native).  Each plate's profile in y is a rectangular/trapezoidal
grating.

**Plate 1 (lower):** base plane at z = 0.  Teeth of height h extend
upward.  Surface height:

    z₁(y) = h · tooth(y)        where tooth(y) = 1 for y mod λ ∈ [0, fλ]
                                        and 0 elsewhere (ideal rectangle)

**Plate 2 (upper):** base plane at z = d.  Teeth of height h extend
downward.  Surface height:

    z₂(y) = d − h · tooth(y + δ)

**Lateral offset δ** (also written as fraction `δ/λ` modulo 1) is the
new parameter that did not exist in the single-plate family.

![L2 schematic not yet rendered — see docs/t1-l2-fig1.py when available]

### 1.2 Parameter vector

| Parameter | Symbol | Domain | Default | Notes |
|-----------|--------|--------|---------|-------|
| Mean gap | d | ≥ 5 nm | 50 nm | Between base planes |
| Tooth height | h | 0 ≤ h ≤ 3d | — | Constrained by C1 per offset |
| Duty cycle | f | [0.2, 0.8] | 0.5 | Ridge fraction |
| Period | λ | λ ≥ 2×5 nm | — | Lateral feature constraint |
| Lateral offset | δ/λ | [0, 1) | 0 | Phase shift: 0 = aligned, 0.5 = fully offset |
| Sidewall angle | α | [80°, 90°] | 90° | Reserved for trapezoid upgrade (L2b) |
| Corner radius | r | ≥ 5 nm | 5 nm | Reserved; same rule as L1 |

### 1.3 Constraints (carried from L1)

- **C1:** min local gap ≥ 5 nm.  For aligned plates: `d − 2h ≥ 5 nm`.
  For fully offset (δ/λ = 0.5, f = 0.5): the minimum gap is the
  *lateral* gap `g_lat = (1−f)λ` at one sidewall and `fλ` at the other.
  The z-projection gap is uniform `|d − h|` — which can be arbitrarily
  small as long as the lateral gap satisfies C1.
- **C2:** min lateral feature ≥ 10 nm: `fλ ≥ 10 nm`, `(1−f)λ ≥ 10 nm`,
  `r ≥ 5 nm`.
- **C3 (new):** Physical non-intersection.  For rectangular teeth at
  offset δ, surfaces intersect iff `h > d` AND the y-intervals of teeth
  from both plates overlap.  At δ/λ = 0.5 with f ≤ 0.5, teeth never
  occupy the same y-interval → surfaces do NOT intersect even when
  h > d.  This is the **interpenetration regime**.

---

## 2. The PFA reference for two plates — and when it breaks

### 2.1 Z-projection PFA (valid when h ≤ d)

For two surfaces with heights z₁(y), z₂(y), the PFA energy is:

    E_PFA_2plate = E_flat(d) · (1/λ) ∫₀^λ  [d / (d − z₁(y) − z₂(y+δ))]³  dy

Define η_PFA_z analogously to the single-plate η:

    η_PFA_z ≡  (1/λ) ∫₀^λ  [d / g_local(y)]³  dy

**Validity condition:** `g_local(y) > 0` for all y.  When h > d
and teeth are offset, PFA computes a z-gap that may be positive
(e.g., uniform `|d−h|` at δ/λ = 0.5, f = 0.5) while the *real*
dominant interaction is via the sidewalls at lateral gap g_lat.
In this regime η_PFA_z is the wrong reference — it describes a
geometry that does not physically exist.

### 2.2 Sidewall PEC ceiling (reference for interpenetration)

When teeth interpenetrate, the relevant energy scale is the
parallel-plate PEC energy at the lateral gap g_lat:

    E_sw = −π²ħc / (720 · g_lat³)     (per unit sidewall overlap area)

For rectangular teeth with duty f at δ/λ = 0.5:

| Sidewall | Lateral gap | Overlap height |
|----------|-------------|----------------|
| Right edge (y = fλ) | g₁ = (1−f)λ | min(h, d) |
| Left edge (y = 0)   | g₂ = fλ     | min(h, d) |

Per device footprint area (p × t_device):

    E/A_footprint = (2 · min(h,d) / p) · [E_sw(g₁) + E_sw(g₂)]/2

For f = 0.5: g₁ = g₂ = λ/2, giving a single plateau scale.

### 2.3 Dual-metric convention

1. **Sub-critical regime** (h ≤ d — no interpenetration):
   Report η as usual (vs z-projection PFA at the same d).
2. **Interpenetration regime** (h > d — teeth overlap in z):
   Report **absolute E/A** and **ratio to sidewall PEC ceiling**
   (E/E_sw).  Do NOT report η vs flat — the N×-vs-PFA metric is a
   denominator artifact here (see s2-xu-chan-2021.md §2).

---

## 3. Sweep protocol — four blocks

### 3.1 Block A — Aligned baseline (δ = 0)

**Purpose:** Establish the two-plate PFA reference for the aligned case
(sub-critical only since h/d ≥ 0.5 → surfaces intersect).

**Fixed:** Au, d = 50 nm, f = 0.5, λ = d, δ/λ = 0.

**Sweep:** h/d ∈ {0.1, 0.2, 0.3, 0.4} (4 rows — all sub-critical).

| Row | h/d | 2h/d | η_PFA_z (prereg) | |E/A|_PFA (J/m²) |
|-----|-----|------|-------------------|----------------|
| A1  | 0.1 | 0.2  | 1.48              | 5.12e-6 |
| A2  | 0.2 | 0.4  | 2.81              | 9.76e-6 |
| A3  | 0.3 | 0.6  | 8.31              | 2.88e-5 |
| A4  | 0.4 | 0.8  | 63.0              | 2.18e-4 |

**Pre-registered claims:**
- All four rows meet G1–G3, G5, G9 (mirror symmetry — δ = 0).
- SCUFF η should track η_PFA_z within the measured PFA-anchored band
  (0.90–1.14×) from sweeps 004–006.
- η should increase monotonically with h/d — no surprise reversal.

**Decision rule:** If A1–A4 all land within 1.3× of η_PFA_z, the
aligned two-plate baseline is validated and Block B proceeds.  If any
row exceeds 1.3× (suggesting sidewall sensitivity even at δ = 0 due
to the non-zero field gradient at the tooth corners), flag for G9
re-check before proceeding.

### 3.2 Block B — Phase sweep (shallow, h/d = 0.4)

**Purpose:** Measure the η(δ) curve at fixed geometry, from aligned
(δ = 0) through the intermediate region to fully offset (δ/λ = 0.5).

**Fixed:** Au, d = 50 nm, f = 0.5, λ = 50 nm, h/d = 0.4 (h = 20 nm).

**Sweep:** δ/λ ∈ {0.0, 0.125, 0.25, 0.375, 0.5} (5 rows).

| Row | δ/λ | η_PFA_z (prereg) | |E/A|_PFA (J/m²) | Min z-gap (nm) |
|-----|-----|-------------------|----------------|----------------|
| B1  | 0.000 | 63.0            | 2.18e-4        | 10 |
| B2  | 0.125 | 48.4            | 1.68e-4        | 10 |
| B3  | 0.250 | 33.8            | 1.17e-4        | 10 |
| B4  | 0.375 | 19.2            | 6.66e-5        | 10 |
| B5  | 0.500 | 4.63            | 1.61e-5        | 10 |

**Pre-registered claims:**
- η(δ) is a smooth, monotonic-decreasing function of δ (maximum at
  δ = 0 where tooth-tip-to-tooth-tip gives the smallest z-gap).
- The B1 value (δ = 0) equals the A4 value identically (same geometry;
  this is the reproducibility gate).
- η(δ) should be symmetric under δ → λ−δ (G9 mirror).

**Decision rule (from PFA intuition, to be tested):**
- Fraction η_scuff(δ) / η_PFA_z(δ) should be approximately constant
  across δ (same coefficient c ≈ 0.90–1.14 observed in sweeps 004–006).
- If the fraction varies by >15% across δ, it indicates that PFA even
  within its validity domain fails to capture the δ-modulation — a
  new physical effect worth investigating.
- If η_scuff(0.5) / η_PFA(0.5) sits significantly below the band
  while η_scuff(0) / η_PFA(0) sits in band, it may indicate the
  approach to the interpenetration transition zone (h/d = 0.4 is
  safely sub-critical, but the uniform-gap δ = 0.5 case is the
  gateway to interpenetration physics).

### 3.3 Block C — Wang 2021 anchor (literature regression)

**Purpose:** Reproduce the Wang et al. 2021 comb geometry in the T1
SCUFF-EM framework.  This is the strongest experiment-vs-SCUFF anchor
in the published literature (1% with FMM+ASR) — a direct validation
gate for the two-plate solver pipeline.

**Geometry (from Wang 2021, confirmed in docs/s2-xu-chan-2021.md):**

| Parameter | Value | Notes |
|-----------|-------|-------|
| Period λ | 2.00 μm | = p in Wang |
| Tooth width w | 908 nm | f = w/λ = 0.454 |
| Tooth height h | 1.50 μm | |
| Sidewall gap g_lat | 92 nm | = λ/2 − w |
| Device thickness t | 2.58 μm | Extrusion depth (x) |
| Material | p-doped Si | Lorentz–Drude given in Wang Methods |
| δ/λ | 0.5 | Fully offset (interpenetrated) |
| Temperature | 4 K | (SCUFF defaults to 0 K; correction negligible) |

**Caveat — not in this sweep:** The Wang reproducibility row requires
doped-silicon material parameters (Drude model with ω₀=6.6e15,
ω_p=2.37e14, Γ=6.45e13 rad/s, ε_∞=[1.035, 11.87]) and a larger
simulation box (λ = 2 μm).  This is ~80× the lateral cell size of our
standard corrugated rows — ny-equivalent cost unknown.  The anchor is
**designed and pre-registered here** but NOT scheduled for the first
three-box run.  Its role:

1. **Solver-validation gate:** Before any L2 interpenetration row is
   trusted, the Wang anchor must reproduce the published SCUFF-EM
   force-vs-distance curve within 15% (gate G-Wang).  Without this
   gate, every L2 result is un-anchored.
2. **Sidewall-plateau benchmark:** The sidewall-dominated regime has
   a known PEC ceiling (E_sw = −5.57e-7 J/m² at g_lat = 92 nm;
   the s2 document quotes −5.9e-7 from rounding).  The actual
   doped-Si conductivity reduces this — the pre-registered expectation
   is |E/A|_scuff at ~10–50% of the PEC ceiling, consistent with
   Wang's own Fig. 2.

**Pre-registered claims (C1–C3, Wang anchor):**

| Claim | Value | Basis |
|-------|-------|-------|
| C-wang-1 | SCUFF E/A reproduces Wang Fig. 2 to ≤15% | FMM+ASR cross-check was 1% |
| C-wang-2 | |E/A| is sidewall-plateau dominated (not z-PFA) | z-projection PFA is structurally invalid |
| C-wang-3 | |E/A| below PEC ceiling by doped-Si factor | PEC ceiling = −5.57e-7 J/m² |

**Gate G-Wang:** Container run of the Wang anchor must produce
`force_vs_distance` within 15% of Wang's published SCUFF curve.
Until G-Wang passes, NO L2 interpenetration row is a trusted result.

### 3.4 Block D — Interpenetration sweep (offset, h/d > 1)

**Purpose:** Characterize the sidewall-dominant regime systematically.
The z-projection PFA is invalid here, so the reference is the sidewall
PEC ceiling at the lateral gap.

**Fixed:** Au (for continuity with sweeps 002–007), d = 50 nm,
f = 0.5, δ/λ = 0.5.  λ = 2d = 100 nm (so lateral gap g_lat = 50 nm).

**Sweep:** h/d ∈ {1.2, 1.5, 2.0, 3.0} (4 rows).

| Row | h/d | g_lat (nm) | Sidewall PEC ceiling (J/m²) | z-gap (nm) | SCUFF expected |
|-----|-----|------------|----------------------------|-------------|----------------|
| D1  | 1.2 | 50 | −3.47e-6 | 10 | Sidewall-dominated; near PEC ceiling for Au |
| D2  | 1.5 | 50 | −3.47e-6 | 25 | Sidewall-dominated; reduced vs ceiling |
| D3  | 2.0 | 50 | −3.47e-6 | 50 | Sidewall-dominated; ceiling bound |
| D4  | 3.0 | 50 | −3.47e-6 | 100 | Sidewall-dominated; well below ceiling |

**Pre-registered claims:**

| Claim | Value | Basis |
|-------|-------|-------|
| D1-1 | Below interpenetration; partial sidewall coupling | h/d = 1.2 → 17% of tooth height interpenetrates |
| D2-1 | Clear sidewall plateau; |E/A| ~ 0.1–1× sidewall ceiling | 33% interpenetration |
| D3-1 | Well into sidewall regime; |E/A| approaches ceiling (Au) | 50% interpenetration |
| D4-1 | Deep interpenetration; |E/A| saturates at plateau | 67% interpenetration, increased overlap area |

**Cross-row predictions:**
- D1–D4 should exhibit **weak to no dependence on h** (once
  interpenetration is established, the energy is set by the lateral
  gap, not the tooth height — aside from increased overlap area).
- η_PFA_z is structurally wrong: at δ/λ = 0.5, f = 0.5, the
  z-projection gives a uniform gap |d−h| ranging from 10–100 nm.
  The *real* energy is determined by the sidewall gap g_lat = 50 nm
  — a different scale entirely.

**What success looks like:** D2 and D3 give |E/A| within 2–3× of the
sidewall PEC ceiling.  This would confirm that the two-plate track
accesses a qualitatively different physics regime from the
single-plate corrugated family.

**Wang gate caveat:** D1–D4 use Au, λ = 100 nm — NOT the Wang geometry
(which uses doped Si at λ = 2 μm).  The Wang anchor (Block C) validates
the solver; Block D explores our own parameter space.  G-Wang must pass
before any Block D result is called a finding.

---

## 4. Mesh and cost estimates

### 4.1 Sub-critical rows (Blocks A, B)

For rectangular profiles at λ/d = 1, the profile is a step function
with corner radius r = 5 nm.  Panel count at ny8 equivalent (the
sweep-005–006 standard): ~950 s per row.  The flat facets need no
refinement — one of the quiet advantages of rectangular over sinusoids
(noted in t1-levelset-design.md §2).

All 9 rows (A1–A4, B1–B5) fit in the ny8 budget: ≈ 2.4 h.

### 4.2 Interpenetration rows (Block D)

At d = 50 nm, λ = 100 nm (λ/d = 2), the rectangular profile with
r = 5 nm has slope π·h/λ ~ {1.9, 2.4, 3.1, 4.7} for h/d = {1.2, 1.5,
2.0, 3.0}.  These are within the ny8–ny16 range (sweep-007
established ny16 as trusted for slope ≤ 11).

Cost estimate: ~1–4 ks per row depending on h.  Total 4 rows: ≤ 4.4 h.

### 4.3 Wang anchor (Block C)

The Wang cell is λ = 2 μm — ~80× larger than our standard cell
(λ = 50 nm).  Mesh density: the sidewall gap g_lat = 92 nm sets the
finest scale (elements per corner radius ≥ 4), so the panel count
scales as t_device / r + h / r ≈ 2.58 μm / 5 nm + 1.5 μm / 5 nm
≈ 816 panels per sidewall per unit cell in z-y cross section.
Extruded in x with t_device / g_lat ≈ 28 ribbon elements.

Uncertain cost territory.  Timeout: 86400 s (24 h).  Not scheduled
for the first run.

### 4.4 Cost summary

| Block | Rows | Est. time | Notes |
|-------|------|-----------|-------|
| A (aligned baseline) | 4 | ~1.0 h | ny8, all sub-critical |
| B (phase sweep) | 5 | ~1.3 h | ny8, δ variation |
| C (Wang anchor) | 1 | ~24 h (?) | ny unknown; large cell |
| D (interpenetration) | 4 | ~4.4 h | ny8–ny16 |
| **Total** | **14** | **~7–31 h** | Wang dominates if included |

---

## 5. Protocol gates

**Reused from sweeps 002–007:**

| Gate | Description | Applies to |
|------|-------------|------------|
| G1 | PFA-anchored band: η_scuff ∈ [η_PFA/1.3, η_PFA×1.3] | A, B only |
| G2 | All E_cell < 0 | A, B, C, D |
| G3 | Material coverage | A, B, D (Au); C (doped Si) |
| G5 | Flat baselines — | A (need two-plate flat at d) |
| G8 | Mesh ladder on optimizer winners | C, D (at convergence) |
| G9 | Mirror symmetry: η[z(y)] = η[z(−y)] | A, B (δ = 0 is symmetric; B checks δ → λ−δ) |

**New L2-specific gates:**

| Gate | Description | Triggers |
|------|-------------|----------|
| G-lat | Sidewall consistency: For interpenetration rows, the |E/A| must lie within 1 order of magnitude of the sidewall PEC ceiling.  If |E/A| ≪ E_sw, the solver may be missing the sidewall contribution (mesh issue). | D1–D4 |
| G-Wang | Wang anchor reproduces published SCUFF curve ≤15%.  Pass before any other L2 row is trusted. | C |
| G-δ | Phase sweep monotonic: η(δ) decreases with δ, slope can be measured.  If η increases with δ (δ=0.5 > δ=0), flag — surfaces may be physically intersecting. | B1–B5 |

---

## 6. Decision rules — when L2 graduates

L2 is a second track that inherits the standing protocol (internal-only
until independently validated, QI/F3 per row).  From
t1-levelset-design.md:

> L2 — two structured plates: opens interpenetration-adjacent physics.
> We hold the strongest experiment-vs-SCUFF anchor in the literature
> for exactly this (Wang et al. 2021) — a literature-anchored regression
> row comes free.

**Escalate L2 → active search (L2-CMA-ES) when:**

1. **G-Wang passes** — the solver is validated for two-plate
   interpenetration within 15% of published experiment.
2. **At least two of D1–D4** show |E/A| ≥ 0.5× the sidewall PEC
   ceiling (confirming the regime is real in our framework).
3. **The best D-row |E/A| exceeds the sweep-007 champion**
   (|E/A| = 8.2e-5 J/m² at d = 10 nm) — which would require the
   sidewall plateau to beat the sub-10-nm flat reference, a
   high bar.

**Decision tree, pre-registered:**

```
  G-Wang pass?
  ├── No → L2 stays design-only; fix solver/mesh before any D-row
  └── Yes ──→ D1–D4 complete?
               ├── No → finish D-block
               └── Yes ──→ max(|E/A|_D) ≥ 0.5 × E_sw?
                            ├── No → interpenetration regime not confirmed
                            │        in Au; try Si or smaller g_lat
                            └── Yes ──→ max(|E/A|_D) > champion?
                                         ├── No → regime real but weaker
                                         │        than gap-reach rows
                                         └── Yes → LAUNCH L2 CMA-ES
                                                   (params: h, f, λ, δ/λ)
```

---

## 7. Pre-registration file

The pre-registered PFA predictions and sidewall-PEC ceilings for every
row are stored in two forms:

- **Human-readable:** this document (tables above) ±
  `scripts/t1_compute_l2_prereg.py` output (reproducible).
- **Machine-readable:** `data/t1_l2_prereg.json` (to be created when
  the first container run targets these rows).

Pre-registration frozen date: 2026-07-24 (this document).

**Note on frozen vs. regenerable:** The PFA integrals and sidewall
ceilings are analytic — they do not depend on solver state.  The
pre-registered values in this document and the script are
reproducible by any Python 3 with numpy.  They are frozen by git
commit.  A regenerated file that differs means the climate (constants)
changed, not the prediction.

---

## 8. What this does NOT cover

- No SCUFF-EM solver runs (CPU-only, no Docker per task scope).
- No trapezoid upgrade (L2b — α, r variable).  The rectangular profile
  is sufficient for Blocks A–D; trapezoid adds cost without changing
  the interpenetration physics at leading order.
- No L3 level-set topology (deferred per t1-levelset-design.md §1).
- No Fourier-profile parameterization (L1b) for two plates — that
  upgrade is gated on L1a showing the shape lever is real.
- No temperature corrections (4 K → 0 K SCUFF default is fine).
- No QI analysis per row (static-config, single-material; QI/F3
  statement applies identically to the whole L2 track: static → no
  QI concern).
