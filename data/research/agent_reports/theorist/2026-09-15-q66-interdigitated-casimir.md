---
tags: [t1, casimir, q-66, interdigitated, n4, scuff-em, null-result]
type: report
task: Q-66 (interdigitated-topology Casimir gap — first measured SCUFF-EM number)
date: 2026-08-29
filename_date: 2026-09-15
script: scripts/t1_q66_interdigitated.py (--check pins, ~30 s)
artifact: data/artifacts/q66/interdigitated.json
geometry: data/artifacts/q66/geo/
status: DRAFT — fine-mesh row in flight
---

# Q-66: the interdigitated void, measured

**Filename note.** The brief specifies `2026-09-15-…`; the work was done on
**2026-08-29**. The filename is kept as specified (it is a scheduled-milestone
name); the frontmatter carries both dates.

## 0. Brief corrections on the record (verify-briefs)

1. **Q-34 already did the design study — this is not a re-derivation.**
   `docs/n4-interdigitated-design-study.md` (DONE 2026-08-26) priced the
   N4 §2b interlocking void with a generosity ledger: **realizable
   interlocking ceiling +0.061 orders** over the 12.6356 planar floor,
   3-ML-walls-granted-bulk-opacity +0.179, zero-volume-walls +0.469, and
   found the brief-scale cell unmeshable (~15k panels = whole box,
   O(10³–10⁴) container-hours). Q-66's distinct contribution is the one
   thing Q-34 had to *grant*: a **measured** value for the beyond-planar
   non-additivity factor `X_beyond`, which Q-34 set to 1.15 from our own
   +7–14 % beyond-PFA sweep excesses and the +12.4 % sphere–plate anchor.

2. **State the gate-vs-ceiling tension up front.** Q-66's pre-registered
   gate is **+0.05 orders** (X > 1.122). Q-34's *realizable* ceiling for
   the entire class is **+0.061 orders** (X_beyond = 1.15 applied to the
   planar optimum). So even a perfect measurement that saturated Q-34's
   granted allowance would clear the gate by only 0.011 orders. The
   informative outcomes are therefore (a) X near or below 1 → the void is
   physics-closed, and the granted 1.15 was itself generous, or (b) X
   materially above 1.15 → Q-34's ledger was wrong in our favour and the
   escalation question re-opens. This report measures (a).

3. **The finest-mesh precedent is the M-03 SCUFF run, not sweep-001's
   literal settings.** `data/artifacts/m03/t1_m03_scuff.json` (2026-08-25,
   untracked, another session's artifact — read, not modified): flat Ir
   pair at gap 0.7 nm, `period_um = 0.0014` (= 2 × gap), `mesh_n = 4`
   (panel edge 0.35 nm = gap/2), BZI CC-9, GL-10 ξ on [0, 6/gap_um], 2D
   lattice, image `nullbreak/scuffem:latest`, 581.9 s wall,
   `energy_per_area = −1.717774753845075e−02 J/m²`. Every Q-66 row uses
   that protocol; only the unit-cell *shape* differs (§2.3).

4. **"Same mean gap" needs restating for an interpenetrating geometry.**
   The brief says "compare vs the flat Ir pair baseline at the same mean
   gap". An interlocked comb has **no well-defined mean vertical
   separation** — the bodies overlap in z, so the mean surface-to-surface
   distance along ẑ is negative over part of the cell. The physically
   meaningful same-gap comparison, and the one Q-34's ledger is written
   in, is at the same **local** gap: every facing pair in the comb is at
   0.7 nm, and the reference is the flat Ir pair at 0.7 nm tiled over the
   comb's own facing-area inventory (§2.4). That is what is measured here.

5. **Min-feature waiver.** The 5 nm minimum-feature constraint is waived on
   the gap axis by the standing 0.7 nm floor-path precedent (N8/M-03), and
   here also on the *lateral* axis (tooth width w = 0.7 nm ≈ 3 ML). Noted,
   not hidden: this comb is a physics probe of the bound, not a fab
   proposal. Q-34 §4 already showed that at the 5 nm lateral rule the
   interlocking ceiling buys ×1.31 (0.12 orders) against a mission gap of
   15 — no funding case exists at any scale.

## 1. Tractability (deliverable 1)

### 1.1 The precedent's cost law

M-03's flat Ir cell: 32 triangles/surface × 2 = **64 panels**; a doubly
periodic triangulated sheet has 3T/2 edges, and a dielectric (REGIONS)
surface carries 2 currents per edge, so **unknowns = 3 × panels** = 192.
Dense complex BEM matrix at 16 B/entry = 0.59 MB; 581.9 s wall for
10 ξ × CC-9 BZ.

Measured on this box during Q-66 (2 cores, 3.73 GiB total / ~2.7 GiB free):

| geometry | unknowns | wall (s) |
|---|---|---|
| flat Ir, panel 0.70 nm | 48 | 158.2 |
| flat Ir, panel 0.35 nm | 192 | 945.3 |
| flat PEC, panel 0.35 nm | 96 | 638.0 |
| comb (d_ov = 2.1 nm), panel 0.70 nm | 144 | 2284.0 |

Fitting `T = a + b·N²` to the two flat rows gives **a = 105 s, b = 0.0228
s** and, transferring b to the comb rows, a comb-specific fixed cost
**a_comb ≈ 1.8 × 10³ s** — the periodic-Green's-function interpolation
tables, which for a comb must span the structure's full 3-D extent
(logged as `Creating interpolation grid with (19x6x22)…`) instead of the
flat pair's two z-offsets. This 17× overhead, not the matrix algebra, is
what makes 3-D corrugated cells expensive at this scale.

### 1.2 The brief's nominal cell is not merely expensive — it is impossible

Brief nominal: period ~1 µm, tooth depth ~100 nm, local gap 0.7 nm. The
panel edge must resolve the local gap at precedent quality (panel = gap/2
= 0.35 nm).

* Full 2-D-structured cell: (1000/0.35)² = 8.16 × 10⁶ quads per surface →
  **3.27 × 10⁷ panels**, 9.80 × 10⁷ unknowns, dense matrix
  16 × N² = **1.54 × 10¹⁷ B = 154 PB**. The box has 2.7 GiB ⇒ short by
  **7.8 orders of magnitude in RAM alone**. LU at N³/3 per (ξ, k) × 810
  points ≈ 2.5 × 10²⁶ flops ≈ 8 × 10⁸ years at 10 GFLOP/s.
* Even the *y-invariant* reduction (1-D corrugation, Λ_y = 0.7 nm) —
  which is the cheapest faithful version — needs a developed profile of
  1000 + 2×100 = 1200 nm → 3429 divisions × 2 in y → **2.74 × 10⁴
  panels**, 8.23 × 10⁴ unknowns, **108 GB** matrix (40× the box) and
  ≈ 1.5 × 10¹⁷ flops of LU ≈ 175 days.

This reproduces and sharpens Q-34 §5 with the brief's own numbers.
(Pins P10/P11.)

### 1.3 Ruling: the honest test is a NANOSCALE comb

Recorded as a judgment call (memory precedent: rule directly, write it
down). Two reasons, one practical and one physical:

* **Practical**: the nanoscale comb (period 2.8 nm, tooth 0.7 nm wide,
  depth 2.8 nm, local gap 0.7 nm, half-period offset) meshes at 192
  panels / 576 unknowns / **5.3 MB** matrix — the same machinery, the same
  panel size, the same ξ grid and the same BZ order as M-03.
* **Physical, and this is the load-bearing reason**: at period 1 µm with a
  0.7 nm gap the aspect ratio is Λ/s = 1429. Non-additivity lives within
  ~one gap of an edge or corner, so at the brief's scale it is confined to
  a fraction ~s/Λ ≈ 7 × 10⁻⁴ of the facing area — **the brief's nominal
  geometry cannot deviate from flat-plate additivity by more than ~0.1 %
  even in principle**; it is proximity-force-approximation territory where
  the planar answer trivially dominates. At Λ = 4s every point of the
  structure is within ~1.5 gaps of a corner, so the nanoscale comb is where
  the hypothesised effect is *maximal*. Measuring the bound where it can
  break is the test; measuring it at 1 µm would be a null by construction.

## 2. Geometry and protocol

### 2.1 The comb

1-D square-wave comb, invariant along y, on a rectangular 2-D Bloch
lattice (Λ_x, Λ_y). Lower body: teeth of width w rising to z = h from a
base plane at z = 0. Upper body: teeth of width w descending to z = H − h
from a base plane at z = H, **offset by Λ_x/2 so the teeth interlock**.

```
  Λ_x = 2 (w + s)        s   = sidewall gap
  H   = h + g_t          g_t = tip-to-floor gap
  d_ov= h − g_t          vertical interpenetration
```

Values: **s = g_t = 0.7 nm, w = 0.7 nm (Q-34's pin-lattice optimum w = s),
h = 2.8 nm ⇒ Λ_x = 2.8 nm, H = 3.5 nm, d_ov = 2.1 nm = 3s**, Λ_y = 0.7 nm.
A shallower control (h = 1.4 nm, d_ov = 0.7 nm) shares the same cell.

**It is genuinely inside the N4 §2b void.** d_ov > 0 means every horizontal
plane at 0.7 nm < z < 2.8 nm cuts material of *both* bodies, and both
bodies are Λ_x-periodic in x with the same period, so no separating plane
of any orientation exists. The envelope corollary's premise fails, which
is the entire content of the void (pins P1–P4).

Λ_y is set to 0.7 nm rather than Λ_x because the structure is y-invariant:
the energy per area is independent of the y-period, so shrinking it is a
free 4× reduction in panels. The flat baselines use the **same rectangular
lattice**, so any cell-shape systematic cancels in the ratio (§2.3).

### 2.2 SCUFF protocol (identical for comb and flat)

2-D lattice (T1-28 verdict); `MATERIAL IRIDIUM` verbatim from
`run_t1_sweep.MATERIAL_BLOCKS['Ir']` with comments stripped (T1-ML root
cause), pinned by `foundry/tests/test_ir_dielectric.py` — **not refit**;
`REGIONS` half-space pattern copied from M-03; panel edge 0.35 nm (fine)
and 0.70 nm (coarse repeat); BZI **CC, order 9**; **GL-10 ξ** on
[0, 6/0.0007] = [0, 8571.43] scuff units; `scuff-cas3D --Energy --XiFile`;
image `nullbreak/scuffem:latest`; one container at a time, `--rm`,
`--cidfile` kill-on-failure, 16200 s timeout on comb rows.

Meshes are structured extrusions of the profile polyline (gmsh
`Transfinite` + `Extrude … Layers`, `-format msh2`), traversed in +x so
that the lower body's normals point **out** of its material and the upper
body's point **in** — bit-for-bit the orientation convention of M-03's
shared `plate.msh` (used for both `LowerSurface` and `UpperSurface`).
M-03's A/B `REGIONS`-order diagnostic returned bit-identical energies, so
this convention is not load-bearing, but it is matched anyway.

**Each body is ONE surface**, so SCUFF's block-off-diagonal normalisation
(which drops each object's self-energy) returns the pure body-A ↔ body-B
interaction. Unlike M-03's film rows there is no intra-body surface pair
to subtract, so no far-separation reference row is needed.

### 2.3 The cell-shape systematic, measured on a case with an exact answer

The rectangular cell is not free. Two controls quantify it:

| control | measured | reference | ratio |
|---|---|---|---|
| flat Ir, 0.7 nm, panel 0.35 nm | −1.839667e−02 J/m² | M-03 square cell −1.717775e−02 | **1.0710** |
| flat PEC, 0.7 nm, panel 0.35 nm | −1.368375e+00 J/m² | exact −π²ħc/720d³ = −1.2635503 | **1.0830** |

The pre-registered G1 band (±5 % vs M-03) **MISSED at +7.1 %**. The PEC
row explains it: on a geometry whose answer is known exactly, the same
rectangular cell at the same panel size is **+8.3 %** high, versus M-03's
square cell at +2.7 %. So the +7.1 % is a **unit-cell-shape / BZ-quadrature
systematic of the same sign and size, not a material or mesh effect** —
and it applies identically to comb and flat rows at this lattice, so it
cancels in the ratio that carries the verdict. Recorded as a miss, not
re-banded.

### 2.4 The observable

```
X = |E_comb(cell)| / |E_localadd(cell)|          gain = log10(X)
E_localadd = Σ_facing-pairs  area × E_flat(local gap)
```

Facing inventory per unit cell (P9/P9b), Λ_x Λ_y = 1.96 nm²:

| facing pair | gap | area |
|---|---|---|
| lower tips ↔ upper base, upper tips ↔ lower base | 0.7 nm | 2w Λ_y = 0.98 nm² |
| interlocked sidewall pairs | 0.7 nm | 2 d_ov Λ_y = 2.94 nm² |
| base ↔ base across the open slot | H = 3.5 nm | 2s Λ_y = 0.98 nm² |

Total facing area at the local gap = 3.92 nm² = **2.0 × the footprint** —
i.e. local additivity predicts the interlocked comb should deliver
**2.0165 × the flat pair per unit footprint**, and the whole question is
what fraction of that it actually delivers.

Both numerator and denominator are SCUFF numbers at the same mesh, lattice,
ξ grid, BZ order, material block and image. The known M-03 SCUFF-vs-TMM
discrepancy therefore cancels; no SCUFF-vs-TMM comparison enters the
verdict. The only non-SCUFF input is the weak base↔base term (~2 % of the
additive total), taken as the measured flat 0.7 nm row rescaled by the
model-of-record TMM gap ratio E(3.5)/E(0.7) = 0.03306, tagged in the
artifact's `src` field.

## 3. Results

*(pending — fine-mesh comb in flight)*

## 4. Verdict

*(pending)*

## 5. Why (cancellation vs geometric suppression)

*(pending)*

## 6. Known limits

*(pending)*

## 7. F1–F4

*(pending)*
