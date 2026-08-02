---
tags: [t1, prereg, casimir, pfa]
type: prereg
date: 2026-08-02
status: FROZEN — not yet run (gated behind run-002)
---

# PEC-limit rerun of the run-001 champion — pre-registration

**Frozen 2026-08-02. Do not edit the predictions below after the run.**
Runner: `scripts/t1_pec_limit.py` (written, dry-run verified, NOT executed).
Closes the "open calc" flagged in the 2026-07-23 Theorist report §6.

## 1. Question

Our reported beyond-PFA factor for the champion is `g = eta/eta_pfa =
84.541/271.921 = 0.311`. This number is **not** a clean measurement of
diffraction, because the numerator and denominator use different material
physics: `eta` is measured on real Au, while `eta_pfa`
(`Profile.eta_pfa()`) integrates the **PEC** `d³/(d−z)³` kernel. So `g`
silently multiplies two unrelated effects together.

Introduce the **material-aware PFA**, the same local-additivity
approximation but with the correct Lifshitz kernel:

```
eta_pfa,mat = (1/λ) ∫ |E_flat,mat(d − z(y))| dy  /  |E_flat,mat(d)|
```

which factors `g` exactly:

```
g  =  [ eta_pfa,mat / eta_pfa ]  ×  [ eta / eta_pfa,mat ]
      \______ dispersion ______/    \_____ diffraction _____/
```

For the champion (Au, d = 50 nm, s_min = 5.146 nm), computed CPU-only:

| quantity | value |
|---|---|
| `eta_pfa` (PEC scaling) | 271.921 |
| `eta_pfa,mat` (Au, material-aware PFA) | 49.722 |
| `eta` measured (ny16, `winner_g8.json`) | 84.541 |
| **dispersion factor** `eta_pfa,mat/eta_pfa` | **0.183** |
| **diffraction factor** `eta/eta_pfa,mat` | **1.700** |

**This inverts the 2026-07-23 report's §4 attribution.** That report read
`g = 0.31` as diffraction/waveguide screening *suppressing* the energy
below PFA. The decomposition says the opposite: real-material dispersion
suppresses by 5.5×, while the genuine beyond-PFA electromagnetic
correction is an **enhancement of 1.70×**. Across all 22 canonical
sinusoid rows with a populated `eta_pfa`, the diffraction factor exceeds 1
in **19/22** rows (median 1.55, max 2.47) — and it is *largest* for the
deep grooves the old reading claimed were most screened.

The decomposition above is arithmetic on an approximation
(`eta_pfa,mat` is still local/additive). The PEC rerun is the
**experimental** test: running the same profile in the PEC limit sets the
dispersion factor to exactly 1 by construction, so the measured `g_PEC`
*is* the diffraction factor.

## 2. Frozen predictions

| # | prediction | value | falsifier |
|---|---|---|---|
| P1 | `g_PEC = eta_PEC / eta_pfa` | **1.70**, CI **[1.3, 2.2]** | outside CI → decomposition mis-estimates the diffraction factor |
| P2 | direction: `g_PEC > 1` | the champion **beats PFA** in the PEC limit | `g_PEC < 1.0` **refutes** the dispersion-dominates reading and restores the 2026-07-23 screening attribution |
| P3 | `eta_PEC` | **462**, CI **[354, 598]** | — |
| P4 | QC: `E_flat,PEC / E_flat,Au` at ny16 | **2.813** ±10% (= 1/ρ_Au(50 nm), ρ = 0.3555) | outside → PEC material path is wrong, discard P1–P3 |

P2 is the load-bearing one: it is a **sign** prediction, and the two
competing physical readings differ by ~5× in `g_PEC`, so the run cannot
come back ambiguous on direction.

P4 is free insurance: it validates SCUFF-EM's PEC path against an
independently known number (`lifshitz_ref.py`) using the *already
measured* Au flat (`flat16_energy = −0.3710409790605803`, `winner_g8.json`)
before any claim rests on the corrugated PEC row.

## 3. Exact configuration

Geometry — the run-001 champion, `config_hash db34a8f080b2850f`, verbatim
from `data/t1_cmaes/run-001/winner_g8.json`:

```python
hod       = 1.79415427644803
f         = 0.4073392126256632
alpha_deg = 88.7254760043042
r_nm      = 5.371571770592348
```

Coordinate and mesh tier — **identical to the ny16 verify row** so the
only changed variable is the material:

| knob | value | source |
|---|---|---|
| material | **PEC** (was Au) | `run_t1_sweep2.scuffgeo()` PEC branch |
| gap_nm (mean) | 50.0 | `run_feasibility_batch.GAP_NM` |
| lod (λ/d) | 1.0 | `LOD` |
| nwave | 2 | `NWAVE` |
| ny | **16** | verify tier (`EPR_VERIFY` companion) |
| elems_per_r | **4** | verify tier |
| BZI | CC, order `s2.BZI_ORDER` | unchanged |
| xi | GL-8, `xi_max = 6/(d − max_z)` | MIN-GAP rule, unchanged |
| mesher | `profile_mesh-v1` | unchanged |

Derived: `s_min = 50·(1 − hod/2) = 5.146143 nm`, `eta_pfa = 271.921`.

Two rows, in this order (the flat first, so a P4 failure aborts before the
expensive row):

1. `flat_pec` — `sinusoid(0.0, lod=1.0)`, PEC, ny16/epr4 → 384 panels,
   `cost_est_s = 3800`, timeout 21600 s
2. `champion_pec` — the trapezoid above, PEC, ny16/epr4 → 684 panels
   (cap 720), `cost_est_s = 12057`, timeout 36170 s

`eta_PEC = E(champion_pec) / E(flat_pec)`.

## 4. Dispatch

**Gate: `data/t1_cmaes/run-002/summary.json` must exist** (one-container
rule; run-002 launched 2026-08-01, est. 4.7–5.0 days → ~2026-08-05/06).
The runner enforces this itself and additionally refuses to start while
any `*.pid` sweep/CMA-ES runner owns the container.

```bash
cd /home/filip/nullbreak && source .venv/bin/activate

# 0. verify the gate is open (no Docker)
python scripts/t1_pec_limit.py --dry-run

# 1. dispatch (≈2–4 h expected; PEC halves the unknown count vs the
#    dielectric run, so below the 4.4 h dielectric-equivalent estimate)
setsid python scripts/t1_pec_limit.py --go \
    > data/t1_cmaes/run-001/pec_limit.log 2>&1 &
```

Output: `data/t1_cmaes/run-001/pec_limit.json` (written incrementally
after each row, so a timeout on row 2 still preserves row 1) with
`eta_pec`, `g_pec`, `qc_flat_ratio`, `prereg_hit`, `prereg_direction_hit`.

## 5. Risks

- **PEC path on a `profile_mesh` mesh is untested.** sweep-001 ran PEC
  controls, but through the legacy flat-plate template, not
  `profile_geo`. `scuffgeo()`'s PEC branch emits `OBJECT`/`MESHFILE`
  blocks instead of `SURFACE`/`REGIONS`; the mesh files themselves are
  identical. P4 is the detector — if the flat PEC row does not land at
  2.813× the Au flat, stop.
- **Corner-mesh pathology.** T1-24 found the champion at **ny32** is
  infeasible (sliver panels at α=88.7°, r=5.37 nm → 262 "panel integration
  irregularities", stuck in the first BEM block). This run is **ny16**,
  the tier that already completed cleanly in Au, so the pathology is not
  expected — but `scuff_warnings` is recorded per row and a large count
  should be treated as a red flag on the result even if it completes.
- Not a G8 ladder: a single mesh tier, so `eta_PEC` inherits the same
  provisional status as `eta_ny16 = 84.541`. The *ratio* `g_PEC` is the
  deliverable, and mesh bias largely cancels in it.

## 6. What each outcome buys

- **P2 holds (`g_PEC > 1`)**: the champion genuinely beats PFA; the
  project's headline "our best geometries fall below PFA" is a
  material-dispersion artifact of the PEC-scaled `eta_pfa` reference, and
  `eta_pfa` should be replaced by `eta_pfa,mat` in the G-PFA QC gate
  (`profile_mesh.g_pfa_check`, currently "suspect above 1.3×" — which
  would be systematically mis-calibrated for every dielectric row).
- **P2 fails (`g_PEC < 1`)**: diffractive screening is real and the
  material-aware PFA overcorrects; the 2026-07-23 reading stands, and the
  1.70 factor is an artifact of applying a flat-plate Lifshitz kernel at
  5 nm local gaps where it is not valid.

Either way the G-PFA gate's calibration is settled, which is the reusable
result.
