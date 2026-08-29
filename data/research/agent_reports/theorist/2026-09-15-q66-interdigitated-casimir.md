---
tags: [t1, casimir, q-66, interdigitated, n4, scuff-em, null-result]
type: report
task: Q-66 (interdigitated-topology Casimir gap — first measured SCUFF-EM number)
date: 2026-08-29
filename_date: 2026-09-15
script: scripts/t1_q66_interdigitated.py (--check pins, ~30 s)
artifact: data/artifacts/q66/interdigitated.json
geometry: data/artifacts/q66/geo/
status: delivered — falsifier FIRES, void physics-closed
container_wall_s: 18399.3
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

All rows: `nullbreak/scuffem:latest`, one container at a time, `--rm`.
Energies are per unit **footprint** (cell area Λ_x Λ_y = 1.96 nm²).

| row | panels | unknowns | E/A_footprint (J/m²) | wall (s) | panel-int. warn |
|---|---|---|---|---|---|
| `flat_ir_0p7_coarse` (panel 0.70 nm) | 16 | 48 | **−2.716032e−02** | 158.2 | 0 |
| `flat_ir_0p7` (panel 0.35 nm) | 64 | 192 | **−1.839667e−02** | 945.3 | 0 |
| `flat_pec_0p7` (panel 0.35 nm) | 64 | 96 | **−1.368375e+00** | 638.0 | 0 |
| `comb_d07_coarse` (d_ov = 0.7 nm) | 32 | 96 | **−2.255021e−02** | 1174.8 | 9 |
| `comb_d21_coarse` (panel 0.70 nm) | 48 | 144 | **−4.153330e−02** | 2284.0 | 23 |
| `comb_d21` (panel 0.35 nm) | 192 | 576 | **−2.647917e−02** | 13199.0 | 135 |

Container wall time for the measured set: **18 399 s ≈ 5.1 h** (peak RSS
< 50 MB — this is a table-construction-bound problem, not a memory-bound
one). ξ-tail fractions 7e−06 … 5e−05 (G3-class check: the ξ grid is not
truncating the integral).

### 3.1 The headline ratio

Local additivity for this comb predicts **2.0165 × the flat pair per unit
footprint** (§2.4). Measured:

| mesh | E_comb / E_flat | E_localadd / E_flat | **X** | **gain = log10 X** | verdict |
|---|---|---|---|---|---|
| panel 0.70 nm | 1.5292 | 2.0165 | **0.7583** | **−0.1201** | null |
| panel 0.35 nm | 1.4393 | 2.0165 | **0.7138** | **−0.1464** | null |

**Mesh drift on the observable that carries the verdict: X changes by
6.2 % between the two meshes** (0.7583 → 0.7138), against a verdict margin
of 0.196 orders. The absolute flat energy moves by −32 % over the same
refinement (§6.2) — the ratio is 5× more stable than either number in it,
which is the whole reason the protocol was built as a ratio.

### 3.1a Depth trend and the marginal deep-sidewall efficiency

A second comb at half the tooth height (d_ov = 0.7 nm = s instead of 3s)
isolates the *incremental* interlocked sidewall: tips, footprint, cell and
protocol are identical, only 2.8 nm of extra sidewall per period is added.
(Coarse mesh; both rows share it, so the mesh systematic cancels.)

| row | d_ov | E/A_footprint | X (bulk ref) | X (film-corrected ref) |
|---|---|---|---|---|
| `comb_d07_coarse` | 0.7 nm | −2.255021e−02 | 0.7905 | 0.8714 |
| `comb_d21_coarse` | 2.1 nm | −4.153330e−02 | 0.7583 | **0.8870** |
| **increment** | +1.4 nm | −1.898308e−02 | **0.7233** | **0.8985** |

Two readings, both load-bearing:

* **|E| grows monotonically with interlock depth** (−0.0226 → −0.0415).
  Nothing anywhere in the family changes sign — the empirical companion to
  the no-cancellation argument in §5.
* **The marginal deep-sidewall runs at 0.8985 of its own (film-corrected)
  additive value**, and the whole-structure film-corrected factor *rises*
  toward it with depth (0.8714 → 0.8870). So the deep-slot channel is
  **not** an efficient region that the tips are dragging down: it is itself
  ~10 % suppressed, and it is the asymptote. **Extrapolating the depth axis
  to d_ov → ∞ saturates the topology factor at ≈ 0.90 — still 0.22 orders
  short of the 1.122 the gate needs.** Making the teeth deeper cannot
  rescue the hypothesis; it converges to a value below one.

**Caveat, stated because it cuts the right way and could have been hidden:**
the depth trend is **coarse-mesh only**. At the fine mesh the same
whole-structure film-corrected factor is **0.8349**, i.e. 5.9 % below its
coarse-mesh value (0.8870). If that mesh shift carries to the marginal
number, the fine-mesh asymptote is ≈ 0.85, not 0.90 — **lower, i.e. worse
for the hypothesis**. The ≈ 0.90 figure quoted above is therefore the
*optimistic* end of the depth extrapolation, and it is already 0.22 orders
short of the gate.

### 3.2 The same result in the record's currency

Volumetric density, all from the same machinery: `u_comb = |E_comb per
footprint| / z_repeat` with z_repeat = H + 2t\* = 4.5406 nm (the comb pair
plus a record-thin Ir backing on each side — generous), versus
`u_planar = |E_flat| · φ_film / (t\* + s)`:

| φ_film convention | u_comb / u_planar | orders |
|---|---|---|
| record 0.6808 (isolated Ir(t\*) film pair, Q-34 §3.2) | 0.5682 | **−0.2455** |
| stack 0.7295 (infinite Ir(t\*)/vac alternation) | 0.5303 | −0.2755 |

**The interdigitated comb is a quarter of an order WORSE per unit volume
than the planar stack it was supposed to beat**, and the decomposition is
exactly the one Q-34 §3.1 predicted from stereology:

| channel | comb | planar record | ratio |
|---|---|---|---|
| energy per unit facing area at 0.7 nm | 1.3240e−02 J/m² | 1.2524e−02 J/m² | **1.057** |
| facing area per unit volume Σ | 0.4405 nm⁻¹ | 0.8195 nm⁻¹ | **0.5375** |
| product (volumetric density) | — | — | **0.568** |

So the comb **wins +5.7 % on per-facet energy** — its 0.7 nm teeth are
thicker, hence less translucent, than the record's optimal t\* = 0.52 nm
film — and **loses 46 % on packing**, because a self-supporting finger is a
*lateral* feature while a film is a *vertical* one. Q-34 wrote that
sentence from a stereological bound; this is the measurement.

## 4. Verdict

**Pre-registered falsifier: "no gain > +0.05 orders closes this formal
void." It fires, on every reference, with margin.**

| reference | measured gain | gate | fired? |
|---|---|---|---|
| bulk-opaque local additivity (the brief's flat-pair-at-same-gap) | **−0.1464** | +0.05 | no |
| translucency-corrected local additivity (= Q-34's `X_beyond`) | **−0.0784** | +0.05 | no |
| the record's volumetric floor (12.6356 planar) | **−0.2455** | +0.05 | no |

To clear the gate the comb would have had to deliver **X ≥ 1.122**; it
delivered **0.714**, i.e. it would need to be **57 % stronger**.

**Q-34's granted allowance is measured to be wrong in the unfavourable
direction.** Q-34 granted `X_beyond = 1.15` (+0.061 orders) and called the
realizable interlocking ceiling +0.061. The like-for-like measured value is
**0.835 (−0.078 orders)** — over-generous by a factor 1.38, i.e. **0.139
orders**. The void's worth is not merely capped below the escalation bar;
**it is negative**. Both Q-34 closure branches (prediction < +0.3 orders;
unmeshable at the brief's scale) are now joined by a third: *measured, at
the one scale where the effect could be large, the topology loses.*

**The N4 §2b interdigitated void is physics-closed, not merely
computationally infeasible.** That is the pre-registered wording and it is
what the data support. `12.6356` and `15.2407` are untouched — nothing here
moves the floor; it removes the last reason to think the floor could be
beaten by rearranging matter rather than by changing its optics.

## 5. Why: geometric suppression, not cancellation

The brief asks which. **It is suppression, and cancellation is excluded on
principle, not just empirically.**

* **Cancellation is not available.** At imaginary frequency the A–B
  interaction is `E = (ħ/2π)∫dξ ∫_BZ d²k log det(1 − 𝕄_A 𝕄_B)`, and for
  two passive dispersive bodies every eigenvalue of the round-trip
  operator is real and in [0,1). Each mode contributes a log of a number
  ≤ 1, i.e. a **strictly non-positive** contribution. There is no phase,
  no interference channel, and therefore no facing pair whose contribution
  can subtract from another's. A geometry can only fail to *collect* the
  additive estimate; it cannot cancel against it. (This is also why every
  row here is negative and monotone.)
* **Channel 1 — planar wall translucency: −0.0681 orders (46.5 % of the
  shortfall).** Deep inside the interlock, along x, the structure reads
  `… Ir(0.7) | vac(0.7) | Ir(0.7) | vac(0.7) …`. **That is the N8 planar
  multilayer stack rotated 90°.** A sidewall pair therefore does *not* see
  two half-spaces; it sees one gap of an alternating stack, worth
  `φ_slot = 0.8050` of the bulk pair (computed by TMM on the model of
  record; the same helper reproduces the frozen record's
  φ_film(t\*) = 0.6808 as 0.6784, pin P18). Granting bulk opacity to
  0.7 nm walls — which Q-34 §3.2 flagged as "a strict gift" — is worth
  0.85497 of the whole additive estimate. **This channel is not topology
  at all; it is planar physics the N8 record already charges itself.**
* **Channel 2 — edge/fringe deficit: −0.0784 orders (53.5 %), and this is
  the topology-specific part.** After translucency is charged, the comb
  still delivers only **0.835** of local additivity. Every facing patch in
  this structure is 0.7–2.1 nm wide, i.e. **1–3 gap widths**; none of them
  is in the plane-parallel limit. The leading correction to PFA for a
  facing patch of transverse extent L at gap s is negative and O(s/L)
  (field lines spread at the patch edge, so the outermost ~s of every
  facet is worth less than the interior). With L/s = 1 at the tooth tips
  and L/s = 3 on the sidewalls, a 17 % deficit is precisely the expected
  size. **The only new thing an interdigitated topology brings at this
  scale is edges, and edges cost energy — they do not deliver it.**
* **Why no parameter choice rescues it — and one axis is now measured, not
  argued.** The deficit is a *boundary* effect: X → 1 from below as every
  feature grows large compared with s (the PFA limit, which is exactly the
  brief's 1 µm-period regime, §1.3), and X < 1 whenever features are
  comparable to s. The family's supremum is therefore **1, approached from
  below**, while the hypothesis needs X > 1.122. On the **tooth-depth**
  axis this is no longer an argument: §3.1a measures the marginal
  deep-sidewall efficiency at **0.8985**, and the whole-structure factor
  climbing toward it (0.8714 → 0.8870) identifies that as the d_ov → ∞
  asymptote. **Deeper teeth converge to ≈ 0.90, not past 1.122.** The
  remaining axes (w/s, offset fraction, aspect) were not scanned — the
  brief gated the sweep on a gain, and there is none — so the family-wide
  claim still rests on the sign of the leading correction plus two measured
  points. §6.1 says so.

## 6. Known limits

1. **Two depths, one aspect ratio — not a sweep.** w = s = g_t = 0.7 nm,
   one offset (half-period, the maximal-interlock choice), d_ov ∈ {0.7,
   2.1} nm. The depth axis is measured and asymptotes at ≈ 0.90 (§3.1a);
   the **w/s ratio, the offset fraction and the tip-gap-to-sidewall-gap
   ratio were not scanned**. The brief's sweep branch was gated on a gain
   and there is none, so this was a deliberate stop, not an oversight. The
   depth trend is coarse-mesh only (the fine `comb_d07` row costs ~1.9 h
   and would not change a 0.20-order verdict).
2. **SCUFF's dielectric absolute number is NOT mesh-converged at 0.7 nm,
   and this is a finding in its own right (hand it to Q-67).** The flat Ir
   pair moves −32 % under one mesh halving (−2.716e−02 at panel = gap →
   −1.840e−02 at panel = gap/2), i.e. **away** from the TMM reference
   −2.7775e−02, ending at 0.662 of it. Meanwhile the **PEC** flat at the
   same panel size is +8.3 % of the *exact* analytic answer, and M-03's PEC
   at a square cell was +2.7 %. So the geometry/mesh/BZ machinery is sound
   at the few-percent level and **the large M-03 Ir miss (ratio 0.6185) is
   specific to the dielectric two-current REGIONS path**, where it is
   strongly mesh-dependent and refines the *wrong* way. Nothing in Q-66's
   verdict depends on the absolute number (everything is a matched-mesh
   ratio, and the two meshes agree on X to 6.2 %), but Q-67 should not
   treat the M-03 Ir miss as evidence about Lifshitz until this is
   understood.
3. **Rectangular unit cell costs accuracy.** The pre-registered G1 band
   (±5 % vs M-03's square-cell flat) **MISSED at +7.1 %**; the PEC control
   shows the same cell is +8.3 % on an exactly known answer versus +2.7 %
   for a square cell. Same sign, same size, applies to comb and flat
   alike, cancels in the ratio. Recorded as a miss, not re-banded.
4. **Numerical warnings.** The fine comb logged 135 "panel integration
   irregularities" (flat rows: 0; coarse combs: 9 and 23) and 19 359 Ewald
   "loss of precision" notices at panel-pair separations r ≈ 1e−4 µm —
   catastrophic cancellations shedding ~6 of 16 digits in
   `GLongRealSpace` (the flat PEC row logs 2 430 of the same class, so it
   is a small-unit-cell property, not a comb pathology). Uncontrolled in
   the sense that no per-warning error bound exists; bounded in practice by
   the 6.2 % coarse-vs-fine agreement on X.
5. **BZ quadrature.** CC-9, as in M-03. SCUFF's own error estimate on the
   first ξ node is 7.5 % (comb) and 2.9 % (PEC flat) — but its estimator is
   very conservative: on the R1 PEC precedent it reported ~21 % where the
   true error versus the analytic answer was 2.7 %. Not independently
   converged here; a CC-11/13 trend row was not affordable.
6. **The base↔base term** (H = 3.5 nm facing, ~2 % of the additive
   reference) is the measured 0.7 nm flat row rescaled by the TMM gap
   ratio 0.03306, not its own SCUFF row (`flat_ir_3p5` is implemented and
   queued but was not needed for the verdict). A 30 % error there moves X
   by 0.6 %.
7. **T = 0, static, no SRM/tunneling.** The N2/N3/N3b reflection-plane and
   tunneling corrections of the record are planar-path theory layers; they
   apply on both sides of the ratio and are not modelled here.
8. **Min feature waived laterally.** 0.7 nm teeth are ~3 monolayers. This
   is a physics probe of the bound, not a fab proposal (§0.5).
9. **Mechanics not charged, and it is one-sided in the hypothesis's
   favour.** A cantilevered 0.7 nm finger at a 0.7 nm gap has essentially
   no restoring stiffness against jump-to-contact (2γ_Ir ≈ 5.2–6.2 J/m²,
   N8/Q-34 §3.2). The realizable gap floor for this topology is plausibly
   *above* 0.7 nm, which would make the measured result worse, not better.

## 7. F1–F4

* **F1** — nothing is extracted. Every number is the static T = 0
  ground-state interaction energy of a fixed configuration; no cycle, no
  work output, no energy source is claimed.
* **F2** — no thrust of any kind is computed or implied.
* **F3** — **no quantum-inequality claim attaches, and the structural bound
  was checked rather than assumed.** These are static Casimir
  configurations: Ford–Roman worldline sampling does not apply (same
  standing verdict as T1-02/Q-34). The one hard bound that *does* apply —
  a real material cannot beat a perfect reflector at the same
  geometry — was measured with the same machinery: the comb delivers
  **−1.3240e−02 J/m² per unit facing area against the PEC flat pair's
  −1.368e+00 J/m²**, i.e. **2.01 orders below the perfect-reflector
  ceiling** (pin P14, PASS on both meshes). Nothing in this task produced
  a number that exceeds a bound; every correction found — the G1 miss, the
  translucency charge, the edge deficit, the packing loss — went **against**
  the hypothesis, which is the direction F3 discipline predicts and the
  opposite of what a bug usually looks like.
* **F4** — no dates, no milestones, no "portal by" anything. The output is
  a closed lever.

## 8. Repro

```
python scripts/t1_q66_interdigitated.py --check     # pins P1-P21, ~30 s, no Docker
python scripts/t1_q66_interdigitated.py --dry-run   # writes data/artifacts/q66/geo/
python scripts/t1_q66_interdigitated.py --go        # SCUFF rows (one container)
python scripts/t1_q66_interdigitated.py --reanalyse # recompute from the artifact
```

Artifact `data/artifacts/q66/interdigitated.json` carries every protocol
field, per-row wall time, warning counts, BZ error estimates and the full
facing-pair ledger with a `src` tag on each term.
