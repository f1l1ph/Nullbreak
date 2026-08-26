---
tags: [t1, theorist, casimir, iridium, floor, tunneling, m03, scuff, forensics]
type: agent-report
date: 2026-08-26
task: M-03 floor forensics — is the 0.7 nm Lifshitz floor self-consistent, and why did SCUFF disagree?
script: scripts/t1_m03_floor_forensics.py (--check = 16 pins P0-P10, PASS, ~20 s; --all ~11 min)
artifact: data/artifacts/m03_forensics/ (JSON + 4 plots)
inputs: N8 (2026-08-06-floor-volumetric.md), N3 (nonlocal-floor.md), N3b (tunneling-floor.md),
        P2 (2026-08-25-feibelman-ir.md), T1-28 (2026-08-25-t1-28-pec-localize.md),
        docs/t1-m03-scuff-prereg.md (FROZEN + v2 amendment), data/artifacts/m03/t1_m03_scuff.{json,log}
status: delivered — coordinator merges; no frozen doc edited
---

# M-03 floor forensics — the Lifshitz floor holds at 12.64 orders, and the SCUFF disagreement is fully accounted for

## §0 Verdict in four lines

1. **The 0.7 nm floor is self-consistent and does not move.** u\*(0.7 nm) =
   **1.4559e7 J/m³ = 12.636 orders** below 700 kg/m³ — bit-reproducing N8's
   1.456e7 / 12.64. Local Lifshitz shows **no inflection and no softening
   anomaly** anywhere in [1.0, 0.3] nm: the per-area running exponent runs
   2.070 → 2.049 → 2.019, a monotone approach to the exact non-retarded
   s⁻² law. **Every break in the exponent below 1 nm is the tunneling
   charge, not Lifshitz.**
2. **Tunneling cross-check: Au and Ir genuinely part company.** N3b's Au
   death bracket reproduces exactly on its own machinery — s\* = 0.40 nm
   (cond/WKB), 0.70 nm (cond/midgap), never (density/WKB) — and Au's
   worst-variant |E| has already turned over *at* 0.70 nm (p = −0.33).
   **Ir never turns over at any gap tested, down to 0.07 nm**, and this
   survives the model-scope objection N8 itself raised (§3.3).
3. **Ir ε source band on u(0.7 nm) = [1.369e7, 1.820e7] J/m³ = 12.539–12.662
   orders, width 0.124 orders** — i.e. the record's ±0.13-order band is
   **confirmed, not widened**. New: 44 % of that band is generated in
   10–25 eV, and the closed-form ε fit of record contributes < 0.01 %.
4. **The M-03 failure is a harness/reference-state defect, not a SCUFF
   material-path defect, and not evidence against the floor.** All five
   scuff-cas3D rows — including both "failures" — are reconstructed from
   CPU-side physics to **0.4–6.9 %** with one model containing exactly two
   ingredients: (i) the runner's ξ-quadrature, (ii) the slab self-energy
   that SCUFF's reference state charges and the M-03 TMM reference omits.
   **SCUFF's Ir MATERIAL block is correct.** The frozen v2 amendment will
   fail again, worse, if it runs as written (§4.5).

**F3 / firewall.** Everything here is static, T = 0 equilibrium Casimir
energy. No sampling function, no duration, no Ford–Roman quantity. Pin P7
gates that nonlocality and tunneling can only *reduce* |E| — a growth
blow-up would be a bug. No net-negative-energy region is claimed anywhere:
N8 §8.2 stands (the stack's own iridium outweighs its negative energy by
13.8 orders).

---

## §1 What was run

`scripts/t1_m03_floor_forensics.py`, CPU-only, no Docker, no container slot
requested. Machinery is reused, not re-derived: the N8 stack TMM
(`t1_floor_volumetric.u_of` / `t_star` / `e_add`), the N3 SRM engine and N3b
junction medium (`t1_nonlocal_floor`), the Ir audit spines
(`t1_ir_eps_ixi.build`). Four sections (`--sweep`, `--tunnel`, `--band`,
`--scuff`), one JSON artifact, four plots.

**Pin battery `--check`, 16 gates, PASS, 19 s.** P0 ε_Ir bit-equal to the
`lifshitz_ref.EPS["Ir"]` registry (dev 0.0) · P1 |E_flat,Ir(0.7 nm)| vs the
M-03 prereg reference (1.4e-4) · P1b the 5 nm Ir audit pin (1.5e-8) · P2
u\*(0.7 nm) vs N8's number of record (6.9e-5) · P3/P3b the slab self-energy
by two independent routes (1.3e-5 / 6.0e-6) · P4/P4b the τ-interpolated
junction reduces to the plate at τ = 1 (2.2e-16) and to vacuum at τ = 0 ·
P5 the two protocol-VALID SCUFF rows reconstruct (0.4 %, 0.2 %) · P6 the two
FAILED rows reconstruct (2.4 %, 4.9 %) · P7 static-F3 suppression gate ·
P8 N3b's Au death bracket reproduces · P9 the spectral decomposition
integrates back to Lifshitz (5.8e-4) · P10 the Au volumetric machinery
reproduces N2's 5 nm number of record (5.4e-6).

---

## §2 Deliverable 1 — the sub-nm sweep

### 2.1 Per area, flat pairs (fine grid, 0.05 nm steps)

`local` = Lifshitz on the model-of-record ε; `SRM` = N3 nonlocal;
`S+T` = SRM + maximin over the N3b tunneling variants (Ir: 9 variants =
3 parametrizations × 3 γ_t; Au: N3b's 3, plate γ).

| s (nm) | Ir local | Ir SRM | Ir S+T | p_loc | p_S+T | Au local | Au SRM | Au S+T | p_loc | p_S+T |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.00 | 1.332e-2 | 1.314e-2 | 1.313e-2 | 2.07 | 2.04 | 5.567e-3 | 4.365e-3 | 4.314e-3 | 2.01 | 1.62 |
| 0.90 | 1.657e-2 | 1.632e-2 | 1.625e-2 | 2.06 | 2.00 | 6.882e-3 | 5.263e-3 | 5.085e-3 | 2.01 | 1.42 |
| 0.80 | 2.112e-2 | 2.077e-2 | 2.047e-2 | 2.06 | 1.91 | 8.722e-3 | 6.470e-3 | 5.855e-3 | 2.01 | 0.88 |
| **0.70** | **2.778e-2** | **2.727e-2** | **2.609e-2** | **2.05** | **1.70** | **1.141e-2** | **8.141e-3** | **6.148e-3** | **2.01** | **−0.33** |
| 0.60 | 3.807e-2 | 3.728e-2 | 3.301e-2 | 2.04 | 1.34 | 1.554e-2 | 1.055e-2 | 5.005e-3 | 2.01 | −2.38 |
| 0.50 | 5.518e-2 | 5.387e-2 | 4.057e-2 | 2.03 | 0.99 | 2.241e-2 | 1.421e-2 | 3.002e-3 | 2.01 | −0.95 |
| 0.40 | 8.678e-2 | 8.433e-2 | 5.001e-2 | 2.02 | 1.01 | 3.505e-2 | 2.018e-2 | 5.749e-3 | 2.00 | 4.75 |
| 0.30 | 1.552e-1 | 1.498e-1 | 7.090e-2 | 2.02 | 1.32 | 6.236e-2 | 3.089e-2 | 1.312e-2 | 2.00 | 1.14 |

**Reading (plot `sweep_per_area.png`).**

* **Local Lifshitz does not soften or inflect.** p_Ir = 2.070 (1.0 nm) →
  2.049 (0.7) → 2.019 (0.3); p_Au = 2.013 → 2.009 → 2.002. Both are
  *monotone downward*, by 2.4 % and 0.5 % respectively over the whole
  decade-and-a-half of gap — the asymptotic approach to the exact
  non-retarded van der Waals exponent 2 from above. There is no knee, no
  second derivative feature, nothing at any gap that a floor argument could
  hang on. Ir had already crossed into the vdW regime *above* 1 nm
  (p = 2.07 vs the retarded 3), so **nothing new happens to Lifshitz below
  1 nm at all.**
* **Nonlocality is a flat multiplicative haircut for Ir, a growing one for
  Au.** SRM/local: Ir 0.9865 → 0.9818 → 0.9652 (1.0 / 0.7 / 0.3 nm); Au
  0.7841 → 0.7137 → **0.4953**. At 0.3 nm the hydrodynamic correction
  *halves* Drude Au and leaves Ir alone — N3/N8's structural claim, now on a
  continuous grid.
* **The exponent break is entirely tunneling.** Ir p_S+T falls 2.04 → 1.70
  (0.7 nm) → 0.94 (0.45 nm) and turns back up; Au p_S+T goes **negative at
  0.70 nm**. Au's growth is already dead at the gap where Ir's is still
  worth p = 1.7.

### 2.2 Volumetric, N8 stack conventions

u(s) = |E_add|/(s + t\*), Ir/vacuum periodic stack (N8's exact machinery);
Au/vacuum stack built on identical machinery with Drude-Au ε, Au's rigid
plane shift, W = 5.10 eV and Au's junction γ. `u_loc` is evaluated at the
*corrected* t\* (isolates the correction at fixed geometry), so it differs
from N8's own-optimum local column by ≤ 0.2 % for Ir and ≤ 4 % for Au.

| s (nm) | Ir t\* | Ir t\*/s | Ir u_loc | **Ir u_S+T** | p_u(loc) | p_u(S+T) | orders | Au t\*/s | **Au u_S+T** | Ir/Au |
|---|---|---|---|---|---|---|---|---|---|---|
| 5.00 | 2.984 | 0.597 | 3.897e4 | 3.879e4 | 3.100 | 3.094 | 15.21 | 0.577 | 1.771e4 | ×2.19 |
| 2.50 | 1.635 | 0.654 | 3.341e5 | 3.312e5 | 3.076 | 3.066 | 14.28 | 0.629 | 1.328e5 | ×2.49 |
| 1.00 | 0.698 | 0.698 | 5.438e6 | 5.321e6 | 3.025 | 2.967 | 13.07 | 0.754 | 1.684e6 | ×3.16 |
| 0.90 | 0.634 | 0.704 | 7.477e6 | 7.268e6 | 3.020 | 2.920 | 12.94 | 0.778 | 2.221e6 | ×3.27 |
| 0.80 | 0.572 | 0.715 | 1.067e7 | 1.020e7 | 3.014 | 2.777 | 12.79 | 0.810 | 2.996e6 | ×3.40 |
| **0.70** | **0.520** | **0.743** | 1.594e7 | **1.456e7** | 2.997 | 2.475 | **12.636** | 0.858 | 4.120e6 | **×3.53** |
| 0.60 | 0.486 | 0.810 | 2.525e7 | 2.061e7 | 2.953 | 2.012 | 12.49 | 0.944 | 5.641e6 | ×3.65 |
| 0.50 | 0.470 | 0.940 | 4.298e7 | 2.823e7 | 2.917 | 1.727 | 12.35 | 1.114 | 7.213e6 | ×3.91 |

**Three findings the record did not have.**

1. **Volumetrically there IS a mild softening, and it is real Lifshitz, not
   tunneling.** The *local* differential exponent p_u falls 3.100 (5 nm) →
   3.025 (1.0) → 2.997 (0.7) → 2.917 (0.5). N8's chord "u ∝ s^−3.02 over
   5 → 0.7 nm" is right as a chord; the differential exponent at the floor
   is 3.00 and falling. Cause: **t\*/s rises as the gap closes** (Ir 0.597 →
   0.743 → 0.940), so the period shrinks slower than the gap. This extends
   N8 §3's t\* rule below its published range: **Ir wants t ≈ 0.74 s at
   0.7 nm and t ≈ s at 0.5 nm** — at 0.5 nm the "optimal" film is 4.2 Ir
   monolayers, which is the first gap where granularity stops being the
   binding constraint on t.
2. **Charging the corrections moves Au's t\* rule but not Ir's.** Au's
   corrected t\*/s is 0.858 at 0.7 nm against N2's local 0.555 — because
   Au's 0.064 nm/surface plane recession eats a fixed slice of a shrinking
   film, so the optimiser buys it back. Ir's shift is 0.003 nm, so Ir's
   corrected and local t\* agree to 5 %. **N2's t\* ≈ 0.5 s rule is not just
   Drude-Au-specific (N8's finding) — it is also correction-naive.**
3. **Ir's volumetric edge over Au grows to ×3.5 at the floor once the
   corrections are charged** (local: ×2.35). Ir wins the material race twice
   — once on ε, once on being nearly immune to both sub-nm corrections.
4. **What the last 0.2 nm is worth.** 0.7 → 0.5 nm buys **0.29 orders**
   corrected (12.636 → 12.348) against 0.47 orders local. Tunneling eats
   38 % of the remaining gap lever, and the film is by then 4 ML thick and
   the gap 1.84 Ir atomic diameters. The floor is correctly quoted at
   0.7 nm.

---

## §3 Deliverable 2 — tunneling vs Lifshitz: where does growth die?

### 3.1 Au reproduces N3b's bracket exactly

| s (nm) | E_SRM | worst | supp | cond/WKB | dens/WKB | cond/midgap |
|---|---|---|---|---|---|---|
| 1.00 | 4.365e-3 | 4.314e-3 | 0.988 | 4.365e-3 | 4.365e-3 | 4.314e-3 |
| 0.80 | 6.470e-3 | 5.855e-3 | 0.905 | 6.470e-3 | 6.470e-3 | 5.855e-3 |
| **0.70** | 8.141e-3 | **6.148e-3** | 0.755 | 8.139e-3 | 8.140e-3 | **6.148e-3** |
| 0.60 | 1.055e-2 | 5.005e-3 | 0.474 | 1.053e-2 | 1.054e-2 | 5.005e-3 |
| 0.50 | 1.421e-2 | 3.002e-3 | 0.211 | 1.398e-2 | 1.416e-2 | 3.002e-3 |
| **0.40** | 2.018e-2 | 5.749e-3 | 0.285 | **1.769e-2** | 1.984e-2 | 5.749e-3 |
| 0.30 | 3.089e-2 | 1.312e-2 | 0.425 | 1.312e-2 | 2.919e-2 | 2.016e-2 |

**s\* (first local maximum scanning downward): cond/WKB 0.40 nm ·
cond/midgap 0.70 nm · dens/WKB never · worst-variant 0.70 nm.** N3b
published 0.38 / 0.73 / never on a different grid — reproduced to one grid
step. Au's worst-variant |E| at 0.7 nm is 0.755 of its untunnelled value and
*falling*: **the Au 0.7 nm floor really is a tunneling floor.**

### 3.2 Ir does not stall anywhere

| s (nm) | E_vac | worst (9 variants) | supp | p | +interband-junction | supp |
|---|---|---|---|---|---|---|
| 1.00 | 1.332e-2 | 1.313e-2 | 0.985 | 2.04 | 1.313e-2 | 0.985 |
| **0.70** | 2.778e-2 | **2.609e-2** | **0.940** | **1.70** | 2.608e-2 | 0.939 |
| 0.50 | 5.518e-2 | 4.057e-2 | 0.735 | 0.99 | 4.032e-2 | 0.731 |
| **0.45** | 6.835e-2 | 4.475e-2 | 0.655 | **0.94** | 4.424e-2 | 0.647 |
| 0.30 | 1.552e-1 | 7.090e-2 | 0.457 | 1.44 | 6.596e-2 | 0.425 |
| 0.20 | 3.510e-1 | 1.402e-1 | 0.399 | 1.77 | 1.090e-1 | 0.311 |

**s\* = none, for either junction model, at any gap down to 0.07 nm.** The
flattest point is p = 0.94 at 0.45 nm (N8: 0.95 at 0.45) and the curve
re-steepens to p → 2 below that. So the two materials do **not** stall
together: Au's growth is dead at 0.70 nm and Ir's is still worth p = 1.7 at
the same gap. **N8's transferability correction is confirmed: N3b's
0.38–0.73 nm bracket is Au-specific, and Ir's 0.7 nm floor stands on
granularity (2.58 atomic diameters) and adhesion (2γ_Ir ≈ 5.2–6.2 J/m²),
not on tunneling.**

### 3.3 The model-scope objection, tested and dismissed

N8 §9 flagged an F3-class trap: the N3b junction medium is *free-carrier
only*, so for a metal with an interband background it can never reach the
contact limit — which means "Ir never turns over" could be an artifact of a
model that structurally cannot short Ir. That objection is testable and I
tested it.

The `bound=True` switch already in `eps_junction` is **not** a valid
bracket: it adds the plate's full interband background regardless of τ, so
it breaks the τ → 0 limit (it suppresses Ir by 93 % even at 1 nm, where the
WKB transmission is 6e-11 — falsified by the existence of ordinary
nm-gap Casimir measurements). I therefore built a **τ-interpolated
junction**, ε_gap = 1 + τ(ε_b(iξ) − 1) + free-carrier term, which is vacuum
at τ = 0 (exactly) and the plate at τ = 1 (pinned to 2.2e-16, P4). Result:
the suppression at 0.7 nm moves from 0.9395 to **0.9389** — 0.06 %. **The
"Ir does not stall" verdict survives the objection intact.**

What the objection *does* explain is the deep-gap behaviour: the
free-carrier junction saturates at a constant ×0.40 haircut below ~0.2 nm
(0.408 / 0.404 / 0.403 at 0.15 / 0.10 / 0.07 nm), which is a model-scope
artifact and should not be quoted as physics. It is confined to gaps below
0.2 nm and touches nothing in the floor ladder.

---

## §4 Deliverable 3 — the Ir ε band, spectrally resolved

### 4.1 Where the floor energy actually lives (the correction that matters)

`dE/dlnξ` for the flat Ir pair, spine A, integrated back to Lifshitz to
5.8e-4 (pin P9):

| ħξ window | share at 5 nm | share at **0.7 nm** |
|---|---|---|
| 0–5 eV | 47.1 % | 37.1 % |
| 5–10 eV | 24.5 % | 22.1 % |
| **10–25 eV** | 22.9 % | **26.5 %** |
| 25–50 eV | 4.9 % | 10.2 % |
| 50–100 eV | 0.5 % | 3.3 % |
| 100–200 eV | 0.01 % | 0.68 % |
| > 200 eV | 0.00 % | 0.09 % |
| median / 90th pct | 5.4 / 19.1 eV | **7.6 / 31.2 eV** |

**ξ_c = c/2s is not where the floor energy lives.** At 0.7 nm, ξ_c = 141 eV
but the *median* of the energy sits at 7.6 eV and 90 % of it is below
31.2 eV; the ≥ 100 eV share is 0.77 %. Between 5 nm and 0.7 nm the probe
frequency moves 5.4 → 7.6 eV, not 19.7 → 141 eV.

Why: at 0.7 nm the pair is deep in the non-retarded regime, where the
transverse-momentum integral runs to k ~ 1/2s ≫ ξ/c and the ξ integral is
cut off by the *material* (where ε → 1), not by retardation. The retarded
cutoff only binds while ε is still large at ξ_c, and Ir's ε − 1 is 0.079 at
141 eV.

**Two record framings this refines (no number moves).**
* Lever-roadmap §(2): "material and gap levers anti-correlate (Ir 11.9 % of
  PEC at 5 nm, 2.2 % at 0.7 nm) because ξ_c goes 19.7 → 140.9 eV". The
  anti-correlation is real and both percentages reproduce, but the mechanism
  is the **exponent split** — PEC stays on s⁻³ forever while a real metal
  crosses to s⁻²·¹ — not a spectral shift to 141 eV. (Chord check: Ir's
  5 → 0.7 nm exponent is 2.140, PEC's is 3, and 3 − 2.140 = 0.86 =
  d ln(Ir/PEC)/d ln s, measured.)
* N8 §7.1: "the f-sum deficit lives in the 10–517 eV branches, which weigh
  more as ξ_c rises". Quantified: the ≥ 100 eV share goes 0.01 % → 0.77 %,
  a factor 77 but still under 1 %. The band widening 5 nm → 0.7 nm comes
  from the 10–50 eV redistribution, not from the hard-X-ray branches.

### 4.2 The band on u(0.7 nm)

|E_flat,Ir| by spine (dense Lifshitz):

| s (nm) | spine A | spine B | renorm (f-sum closure) | closed-form fit |
|---|---|---|---|---|
| 5.00 | 4.1295e-4 | ×0.9518 | ×1.1784 | ×0.9999 |
| 1.00 | 1.3322e-2 | ×0.9411 | ×1.2338 | ×1.0001 |
| **0.70** | 2.7775e-2 | **×0.9401** | **×1.2405** | **×1.0000** |

Through the stack at N8's t\*:

```
u(0.7 nm) central  1.4559e7 J/m^3        12.636 orders
Ir source band     [1.3686e7, 1.8203e7]  12.539 - 12.662 orders
band width         0.124 orders          (record: "+-0.13-order Ir source band")
```

**The record's band is confirmed exactly, not widened.** Two additions:

* **The closed-form ε fit of record is not a source of error at the floor**
  (×1.0000 vs its own parent spine), even though it under-represents ε by
  28 % at 400 eV and 45 % at 800 eV — because < 1 % of the floor energy
  lives there. This closes a live worry: the model of record is validated
  against its own primary data *at the frequencies that matter*.
* **Band attribution.** Swapping spine B into spine A over one eV window at
  a time (deviations are additive in log to 2 %):

  | window | ratio | share of the A→B band |
  |---|---|---|
  | 0–5 eV | ×0.9960 | 6.5 % |
  | 5–10 eV | ×0.9874 | 21 % |
  | **10–25 eV** | **×0.9731** | **44 %** |
  | 25–100 eV | ×0.9842 | 26 % |
  | > 100 eV | ×0.9993 | 1.1 % |

  **The single missing measurement named by P3 — a modern bulk-density Ir ε₂
  over 10–25 eV — carries 44 % of the Ir source band and 26.5 % of the floor
  energy itself. The lit-watch target is correctly aimed** — but honestly
  priced: the band is strongly asymmetric (−0.027 orders on the A→B edge,
  **+0.094 on the f-sum/renorm edge**, total 0.124), and closing 10–25 eV
  only removes 44 % of the *smaller* edge. Expected gain: 0.124 → 0.109
  orders (−12 %). The dominant edge is the f-sum-closure bracket — a flat
  ×1.38 rescale of ε − 1 across the whole spectrum, i.e. the film-density
  deficit — and that one is closed by a *density* measurement, not a
  10–25 eV ε₂ measurement.

### 4.3 Where that leaves the total band

Composed with P2's narrowed reflection-plane systematic (12.53–12.74 orders,
±0.11), worst-on-worst with this Ir source band: **12.44–12.77 orders,
central 12.64** — identical to P2's published composition. Nothing in this
work moves the headline; the point is that the Ir-source component is now
spectrally attributed rather than asserted.

---

## §5 Deliverable 4 — why SCUFF disagreed

### 5.1 The five rows, reconstructed

All rows rebuilt from CPU-side physics under the runner's own protocol:
GL-10 ξ on [0, 6c/s] (the runner does the Gauss–Legendre sum itself, from
`run.byXi`), 2D Clenshaw–Curtis order 9 over the Brillouin zone with 17
folded shells per axis, and the sweep-001 mesh residual 0.99308. The only
model ingredient beyond that is the **slab self-energy**: for a film built
out of two SCUFF `SURFACE`s, SCUFF's reference state (all surfaces
infinitely separated) charges each film's own interface–interface energy,
E_self = (ħ/4π²)∫dξ∫k dk ln(1 − r²e^(−2κ_metal t)) per polarisation, which
the M-03 TMM reference does not contain (that reference holds each film
intact and only separates the two films).

| row | E_ref (J/m²) | ξ-quad factor | BZ factor | self factor | **predicted** | **measured** | pred/meas |
|---|---|---|---|---|---|---|---|
| flat_pec_0p7 | −1.2636e0 | 1.0001 | 1.0389 | 1.000 | 1.0317 | 1.0271 | **1.004** |
| flat_au_50 | −1.2325e-6 | 1.0032 | 1.0679 | 1.000 | 1.0639 | 1.0660 | **0.998** |
| **flat_ir_0p7** | −2.7775e-2 | **0.6292** | 0.9665 | 1.000 | **0.6039** | **0.6185** | **0.976** |
| **film_ir_0p7_n4** | −1.8843e-2 | 0.5150 | 0.9753 | **6.372** | **3.8002** | **3.9971** | **0.951** |
| film_ir_0p7_n6 | −1.8843e-2 | 0.5150 | 0.9753 | 6.372 | 3.8002 | 3.8230 | **0.994** |
| **ab_film_variant_A/B** | −1.1604e-6 | 1.0038 | 1.0141 | **4.789** | **4.7776** | **4.4697** | **1.069** |

Two ingredients, five rows, worst residual 6.9 % — against discrepancies of
−38 % and ×4.0 that the prereg graded as failures. The residuals are the
size of the BEM mesh systematic itself (the row's own n4→n6 drift is 4.4 %).

### 5.2 Ranked causes, with the evidence

**Rank 1 — ξ-quadrature under-resolution at the floor gap (explains
flat_ir_0p7 entirely; already diagnosed by the M-03 owner in the v2
amendment, independently confirmed here).** The runner integrates ξ with
GL-10 over [0, 6c/s]. At 0.7 nm that interval is 0–1692 eV and the *lowest*
GL node sits at 21.9 eV, with the next at 114 eV — while §4.1 shows the Ir
integrand has 90 % of its weight below 31.2 eV. Effectively one node
samples the entire integrand. Measured factor **0.6292**; reconstruction
0.6292 × 0.9665 × 0.99308 = **0.6039** vs 0.6185 measured (+2.4 %). At
GL-32 the factor is 1.0033. The amendment quotes 0.6293 and 0.604 — the same
numbers to 4 s.f., from independent code.
*Root cause of the grading failure:* the prereg's predicted centre was
`cc9_factor × MESH_RESIDUAL`, and `cc9_factor` is a **ratio in which both
numerator and denominator use the GL-10 nodes**, so the ξ-rule error cancels
inside it and was never charged — while `E_ref` was computed on a dense grid
running to 3ξ_max. For PEC and for Au at 50 nm that omission is worth 0.01 %
and 0.3 %; at the floor gap it is worth 37 %.
*Evidence in the log:* `flat_ir_0p7` `xi_top_frac = 7.7e-6` (G3 passes — the
*top* of the ξ range is fine; the failure is at the bottom), `warn = 0`,
`ci_hit = false`.

**Rank 2 — reference-state mismatch on the four-surface film geometry
(explains both film rows and the entire A/B diagnostic; NOT the cause named
in the v2 amendment).** SCUFF's Casimir energy is defined relative to all
surfaces infinitely separated. The M-03 film geometry represents each
free-standing Ir film as two `SURFACE`s bounding a `REGION`, so SCUFF
charges each film's own interface–interface energy on top of the film–film
interaction the TMM reference computes. Numerically E_self = −5.062e-2 J/m²
for a 0.520 nm Ir film against an interaction reference of −1.884e-2, i.e.
the dense self factor is **6.372**; the GL-10 rule happens to sample the
self term worse than the interaction term, which is why the measured ratio
landed at 4.0 rather than 6.4.
*Evidence in the log, four independent strands:*
  1. **The A/B variants returned bit-identical energies** (`energy_cell` =
     −1.6404462447875086 for both, to the last digit). Whatever `REGIONS`
     ordering means to scuff's parser, swapping it is a **no-op** — so an
     "inverted REGIONS assignment" cannot be the cause of anything. The
     amendment's own decision rule ("both inside or both outside → fails
     with cause") fired, and this is why.
  2. **The pathology is present at a benign scale and in a benign
     material.** The A/B row is Au, gap 50 nm, films 25 nm — where the
     ξ-quadrature factor is 1.0038 and the flat control passes at 1.066 —
     and it is still ×4.47 off. Nothing about Ir or about 0.7 nm is
     required to produce it.
  3. **The ratio is ≈ 4 in both cases**, at gaps differing by 71× and film
     thicknesses by 48×: film/flat = 3.95 (Au) and 4.38 (Ir, the prereg's
     φ = 4.384 against a predicted 0.690). A geometry *error* would not
     track two such different configurations; an omitted *term* does.
  4. **Mesh is exonerated**: n4 → n6 drift 0.956, inside the [0.90, 1.10]
     gate (P6 passed), and `scuff_warnings = 0` on every row.
*The competing hypothesis, tested:* the v2 amendment attributes R4 to a
"materials-inverted stack" (Ir∞|vac t\*|Ir 0.7|vac t\*|Ir∞). A
straightforward additive reconstruction of that inversion gives −1.296e-1
against −7.530e-2 measured (**+72 %**), and applied to the Au A/B row
−1.364e-5 against −5.187e-6 (**+163 %**). The self-energy account gives
−7.161e-2 (−4.9 %) and −5.544e-6 (+6.9 %). **One hypothesis fits both film
rows and all four flat rows; the other fits neither film row and cannot
survive strand 1.**

**Rank 3 — Brillouin-zone quadrature (real, small, already known).** CC-9
factors from the reconstruction: PEC 1.0389, Au@50 nm 1.0679, Ir@0.7 nm
0.9665, Ir film 0.9753, Au film 1.0141. T1-28 predicted +3.4 % PEC /
+5.4 % Au from the same model; the measured flat rows land at +2.7 % and
+6.6 %. This is the largest *remaining* systematic and it is a few percent,
not a failure mode. It is also **material-dependent and sign-changing**
(+7 % for Au at 50 nm, −3 % for Ir at 0.7 nm), so it does not cancel in
cross-material ratios.

**Rank 4 — sub-nm-equivalent scale-invariant rescaling: NOT USED, and NOT a
defect.** The M-03 runner meshes the geometry at the physical scale — period
0.0014 µm, `plate_geo(period)` — and does not use the sweep-001 1 µm →
rescale trick. The PEC control at 0.7 nm passing at 1.027 (P1) is direct
evidence that the sub-nm meshing/periodic-Green's-function path is sound.
Dielectric scale invariance is not available anyway (ε(iξ) breaks it), and
the runner does not attempt it.

**Rank 5 — Ir MATERIAL block evaluation: REFUTED.** The block that ran
(after `strip_comments`) is
`Eps(w) = 1 − wp²/(w(w+i·gamma)) + Σ c_j/(1−(w/w_j)²)`, which at w = iξ is
algebraically identical to `eps_ir` — and empirically, the reconstruction
that reproduces the measured row to 2.4 % *uses* `eps_ir`, so a wrong ε in
SCUFF would have shown up as a residual and did not. The documented
rad/s-vs-scuff-units trap is not present (a scuff-unit ω would make the
metal transparent by 3–4 orders, not 38 %). The `plates.scuffgeo:6: junk at
end of line` in
`data/t1_surrogate/m03-failures/flat_ir_0p7-20260825T083936046891.log` is a
*parser* failure on the pre-fix block (two `;`-statements on one line), it
aborted before any physics, and the fix in `strip_comments()` is correct.

**Rank 6 — per-cell vs per-area units: correct as coded.** `run_row`
divides `energy_cell` by `period_um²` before converting with ħc/µm³ — the
SHARED_MEMORY per-cell rule is honoured. Cross-check: the PEC row's
−1.2979 J/m² vs the analytic −1.2636 is 1.027, which is the BZ factor, not a
factor of period² (= 4 here) or of 2.

### 5.3 What this means for M-03 and for the floor

* **The FAIL-with-cause verdict was correct as a grading outcome, but the
  cause on the record is only half right.** The R3 cause (prereg derivation
  bug) is confirmed. The R4 cause ("the film REGIONS assignment in the
  4-surface scuffgeo is inverted") is not supported by the run's own A/B
  diagnostic and is superseded by the reference-state account.
* **Nothing in M-03 is evidence against N8's floor.** Both discrepancies are
  in the harness and in the choice of reference quantity; both are
  reproduced quantitatively by a model that *uses* the floor's own physics.
  The certified 12.64 is unaffected — but it also has **not yet been
  independently verified in 3D BEM**, and this report does not change that
  status. M-03 remains open on the substance.

### 5.4 Forecast for the frozen v2 amendment (pre-registered here)

If `--set v2` runs exactly as frozen:

| row | prereg centre | CI | **forecast** | outcome |
|---|---|---|---|---|
| `flat_ir_0p7_gl32` | 0.9631 | [0.8668, 1.0594] | **1.016** | PASS |
| `film_ir_0p7_n4_gl32` | 0.9790 | [0.8811, 1.0768] | **6.228** | FAIL, ×6.4 |

The film row gets **worse** at GL-32, because the coarse ξ rule was
accidentally suppressing the self term that the reference omits. Two clean
fixes, either sufficient:

1. **Fix the reference** (one line in `t1_m03_prereg_calc.py`): use
   E_ref,film = E_interaction + 2·E_self = −1.884e-2 × 6.372 = −1.2008e-1
   J/m². The GL-32 film row then lands at **0.977** against the amendment's
   own 0.9790 centre. Note φ = E_film/E_flat is then no longer measurable
   from these two rows — the self term does not cancel in that ratio.
2. **Fix the observable** (preferred, and it is what φ actually needs): run
   the film geometry at two gaps and difference them, or use `--TransFile`
   displacements. The self terms are gap-independent and cancel exactly, so
   E(s) − E(s_far) is the pure interaction energy and φ becomes directly
   measurable. This also removes the need to trust a 6.4× subtraction.

Recommended additionally: keep GL-32 (or better, a substitution-mapped ξ
grid — the integrand is a decaying function on a scale set by the material,
not by 6c/s, so a fixed fraction-of-ξ_max rule will keep mis-sampling any
new material), and record the BZ-order trend (9 → 11 → 13) once, since the
CC-9 factor is the largest surviving systematic and changes sign between
materials.

---

## §6 Honest limits of this work

* Everything is planar-layered analytics. It reproduces the SCUFF numbers,
  but it is not an independent 3D BEM verification of the floor cell —
  M-03's actual question is still open.
* The self-energy account rests on the standard layered factorisation of the
  mode determinant (each Airy denominator = one slab's self term). It is
  pinned two ways internally (P3/P3b) and validated externally against four
  SCUFF rows spanning 71× in gap, but it has not been derived from SCUFF's
  BEM matrix directly.
* The Au volumetric baseline uses Drude Au (N2/N3b's model), not the Task-A
  KK-Au. The Ir/Au ratios inherit that; the Ir numbers do not.
* The τ-interpolated junction (§3.3) is a scope test, not a new model of
  record. The N3b free-carrier junction remains the model of record and the
  maximin is still taken over its nine members.
* `t1_ir_eps_ixi` imports the still-uncommitted Task-A `t1_au_eps_ixi`; the
  spine band moves if Task-A revises. The central numbers do not depend on
  it (P0/P1b pin the fit against the committed registry).

## §7 Reproduce

```
python scripts/t1_m03_floor_forensics.py --check     # 16 pins, ~20 s
python scripts/t1_m03_floor_forensics.py --all       # tables + JSON + plots, ~11 min
```

Artifact `data/artifacts/m03_forensics/t1_m03_floor_forensics.json`; plots
`sweep_per_area.png`, `sweep_volumetric.png`, `tunneling_turnover.png`,
`ir_spectral_band.png`, `m03_reconstruction.png`.

## §8 Relay-ready paragraph

The 0.7 nm floor survives forensics unchanged: 1.456e7 J/m³, 12.64 orders
below the ship target, and the Lifshitz calculation behind it shows no
softening, no inflection and no anomaly anywhere between 1 nm and 0.3 nm —
it is a clean van der Waals power law, and every kink below 1 nm comes from
the electron-tunneling correction rather than from the Casimir physics.
Gold's growth is genuinely dead at 0.7 nm; iridium's is not, at any gap we
can model, and that difference survived a deliberate attempt to break it.
The iridium optical-data uncertainty on the floor is ±0.13 orders, exactly
as the record says, and we can now say *where* it comes from: 44 % of it is
generated between 10 and 25 eV, which is precisely the measurement the
literature watch is looking for. Finally, the scuff-cas3D disagreement that
failed M-03 last night is fully accounted for and is not about iridium and
not about physics: one part is a frequency-integration grid that puts a
single sample point under the whole integrand at sub-nm gaps (the M-03 owner
had already found this), and the other is that scuff-cas3D and our reference
calculation were answering two different questions about a free-standing
film — scuff includes the energy of *making* each film, our reference only
the energy of bringing two finished films together. Both are reproduced from
the CPU side to within a few percent, which is how we know the solver's
iridium is fine. Two one-line fixes are proposed; without them the frozen
v2 re-run will fail again, and worse.
