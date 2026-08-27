---
date: 2026-08-27
task: Q-38
author: theorist (Fable session)
tags: [t2, finite-temperature, lifshitz, qi, demand-side]
status: final
---

# Q-38 — Finite-temperature Lifshitz at T2 demand-side scales

**Verdict: the demand-vs-ceiling ratio shifts by exactly 0.0000 % at 300 K
for every T2 family on disk — the falsifier's "T = 0 proven universal"
branch fires for the demand/ceiling comparison.  The member of the T2
accounting that DOES move at 300 K is the supply at µm pocket scales:
the free energy shifts −9 % (0.5 µm) / −17 % (1 µm) / +46 % (5 µm), and
the T00-relevant INTERNAL energy shifts +0.7 % / −2.5 % / −92 %.  Any
future demand-vs-supply comparison quoting Casimir supply at µm pocket
gaps must use finite-T internal energy; the certified nm-scale T1 floor
is untouched (finite-temp report 2026-08-26).**

Script `scripts/t2_finite_temp.py` (`--check` 20 pins PASS ~2 min);
artifact `data/artifacts/q38/finite_temp_t2.json`.

## 1. Method

Extends the 2026-08-26 Matsubara machinery (`lifshitz_ref.lifshitz_E_per_A_T`,
`t1_finite_temp` stack TMM) with the missing piece: **pressure**. New
analytic-derivative kernels (flat: `_flat_P`; stack: `_stack_gap_kernel`
with `deriv=True`, frozen-deep-stack per Q-18's `stack_gap_pressure`
convention) give p_z = −dF/ds on the same Fresnel algebra, n = 0 handling
(Drude: r_TM = 1, r_TE = 0) and grids as the energy. Stress decomposition
is Q-18's exactly: ρ̄ = F/s (gap-attributed), p_∥ = (ρ̄ − p_z)/2 (EM
tracelessness), η = p_z/ρ̄. T = 0 baselines are Richardson limits
(sub = 1…16) of the same pipeline, per the frozen method note — an
independently-quadratured baseline measures quadrature, not temperature.
Internal energy U = F − T dF/dT is carried alongside F because **T00 — the
quantity T2 demand is stated in — is U-like, not F-like**.

Pins (all PASS): pressure kernel vs −dF/ds to 3e-6 at every row; T→0
pressure vs Q-18's independent direct integral (6.9e-6 flat, 2.4e-4 stack);
gap kernel at d = s bit-reproduces `stack_E_add_T` and `e_add` on GL nodes
(0.0e+00); classical 20 µm limits F = −ζ₃k_BT/16πd², p = −ζ₃k_BT/8πd³ to
2e-4; ξ-cutoff tail 0.0e+00 at every µm row; stack t-doubling moves the
ratio 1.8e-7 (thick-film regime confirmed); F and p_z negative everywhere.

## 2. Pocket-scale table (flat bulk-Au pair; [Ir(t)|vac(s)] stack, t/s = 0.597)

| s (µm) | kind | \|F(0)\| J/m² | \|F(300)\| | **F-ratio** | \|p_z(0)\| J/m³ | \|p_z(300)\| | **p_z-ratio** | U(300)/F(0) | η₀ → η₃₀₀ |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | Au pair | 2.864e-09 | 2.601e-09 | 0.9082 | 1.638e-02 | 1.540e-02 | 0.9399 | 1.0074 | 2.86 → 2.96 |
| 0.5 | Ir stack | 2.759e-09 | 2.545e-09 | 0.9223 | 1.586e-02 | 1.512e-02 | 0.9536 | 1.0110 | 2.87 → 2.97 |
| 1.0 | Au pair | 3.825e-10 | 3.174e-10 | 0.8298 | 1.126e-03 | 9.835e-04 | 0.8731 | 0.9751 | 2.95 → 3.10 |
| 1.0 | Ir stack | 3.680e-10 | 3.107e-10 | 0.8441 | 1.081e-03 | 9.595e-04 | 0.8874 | 0.9783 | 2.94 → 3.09 |
| 5.0 | Au pair | 2.729e-12 | 3.991e-12 | **1.4626** | 1.821e-06 | 1.641e-06 | 0.9009 | **0.0817** | 3.34 → 2.06 |
| 5.0 | Ir stack | 2.683e-12 | 3.991e-12 | **1.4877** | 1.780e-06 | 1.639e-06 | 0.9208 | **0.0807** | 3.32 → 2.05 |

p_∥ ratios track the table via p_∥ = (ρ̄ − p_z)/2 (in the artifact).
Physics of the three regimes (λ_T/2π = 1.215 µm at 300 K):

* **0.5–1 µm (below λ_T/2π):** |F| and |p_z| DROP at 300 K — the
  Bostrom–Sernelius Drude effect (the n = 0 TE mode does not reflect, and
  thermal discretization removes low-ξ TE weight). 9–17 % on F, 6–13 % on
  p_z. U stays within ±2.5 % of F(0): the energy content barely moves.
* **5 µm (above λ_T/2π):** |F(300)| is ENHANCED ×1.46 — the classical
  n = 0 TM term (−ζ₃k_BT/16πd², material-independent for Drude metals,
  which is why Au pair and Ir stack converge to the same |F(300)| =
  3.991e-12) — **but this gain is pure entropy: U(300) = 0.082·F(0)**.
  The classical free energy is TS-dominated; the internal energy — what
  gravitates — is 92 % gone. η relaxes toward the classical value 2.
* Stack ≈ pair throughout: at µm gaps t = 0.3–3 µm ≫ the Ir skin depth
  (~22 nm), so the stack sits in the thick-film limit (pin P6: t-doubling
  moves the ratio by 1.8e-7). Film-thickness structure is a nm-scale
  phenomenon; it does not survive to pocket scale.

## 3. Demand vs Ford–Roman ceiling at both temperatures

ρ_req is a classical GR solve of a metric ansatz (no T anywhere in the
pipeline) and the ceiling A/τ⁴ (A = 3ħ/32π²c³) is the vacuum worldline QI
— the bound as used on the record contains no temperature. Computed, not
asserted:

| family (frozen Q-18 row) | ρ_req (J/m³) | τ₀ (s) | ceiling A/τ₀⁴ | orders above | shift at 300 K |
|---|---|---|---|---|---|
| lentz_smoothed champion | 2.210e40 | 1.41e-08 | 9.29e-31 | +70.4 | **+0.0000 %** |
| gen_alcubierre best | 2.201e39 | 1.40e-07 | 9.65e-35 | +73.4 | **+0.0000 %** |
| warp_shell_tov best | 1.463e39 | 1.80e-07 | 3.57e-35 | +73.6 | **+0.0000 %** |

Anchors reproduce Q-18 exactly (+70.4 / +73.4). Scale check the dispatch
asked for: the thermal time ħ/k_BT = 2.55e-14 s at 300 K is 5.5e5–7.1e6×
shorter than every family τ₀, so the worldtubes sample deep in the
classical-thermal regime; the vacuum QI remains valid for thermal
(Hadamard) states, and the ambient blackbody density at 300 K is
6.13e-6 J/m³ — **45–46 orders below every ρ_req**; it cannot perturb the
demand side.

**The supply side is where T lives.** Gap-attributed ρ̄ for the flat pair:

| s (µm) | ρ̄_F(0) | ρ̄_F(300) | F-shift | U-shift | blackbody/\|ρ̄\| |
|---|---|---|---|---|---|
| 0.5 | −5.73e-03 | −5.20e-03 | −9.2 % | +0.7 % | 0.001× |
| 1.0 | −3.82e-04 | −3.17e-04 | −17.0 % | −2.5 % | 0.02× |
| 5.0 | −5.46e-07 | −7.98e-07 | +46.3 % | **−91.8 %** | **7.7×** |

At 5 µm the ambient 300 K blackbody bath (positive energy) is 7.7× larger
than the Casimir magnitude itself: a room-temperature µm-scale "pocket" is
net POSITIVE energy density before any demand accounting. µm-scale Casimir
supply requires cryogenics; irrelevant to the nm-scale floor of record.

## 4. Falsifier grading and rulings

* Queue falsifier: "all families < 0.1 % shift in demand-triple and
  QI-ceiling ratio → T = 0 proven universal" — **FIRES on the universal
  branch**: shift = 0 identically. No recalculation of the T2 ceiling
  analysis is triggered.
* Ruling (caveat on the record, judgment-call precedent): T = 0 is proven
  universal for **demand vs ceiling**; it is NOT universal for **demand vs
  supply if the supply is ever quoted at µm pocket scales** — there the
  F-shift is 9–46 % and the T00-relevant U-shift reaches −92 % at 5 µm.
  The standing wall numbers (12.64 / 15.24, nm-scale, shift ≤ 1.8e-5
  orders per the 2026-08-26 report) are unaffected.

## 5. F3 / dispatch-hygiene notes

* The one |F|-INCREASING number (×1.46 at 5 µm) was treated as a bug
  first: it is the textbook classical thermal-Casimir n = 0 term, is
  material-independent as the classical limit must be, is pinned against
  the exact ideal-metal closed form (same order, ×1.57 apart with TE off
  vs on — the Drude/ideal split), and the internal energy U removes it
  (0.082). Free energy stays negative and p_z stays attractive at every
  row. Static equilibrium throughout; no QI claim attaches (the T = 0
  Matsubara baseline is ground-state QFT; automatic compliance).
* ξ_n convergence ([FABLE] gate): tails 0.0e+00 at 2× cutoff; n_max at
  300 K is 55 (0.5 µm) / 28 (1 µm) / 6 (5 µm) — few-term sums are the
  semiclassical physics, not a breakdown. Richardson orders p ≈ 2 at
  0.5–1 µm; at 5 µm the T→0 ladder is steeper (few-node regime) and the
  baseline was cross-pinned against the committed integral routines (P2).
* Verify-briefs corrections to the dispatch: (1) **"vdb_pocket" has no
  on-disk ρ_req/τ** — S1-B runs 2026-08-28…09-05; the third family class
  actually on disk (warp_shell) was substituted from the frozen Q-18 JSON.
  Re-run part 2 for vdb_pocket when S1-B lands (one-line family addition).
  (2) On-disk worldtube durations are 1.4e-8–1.8e-7 s (Δ/0.1c), not
  "hour-scale". (3) The dispatch's "ξ_c ≈ 0.6 keV, 100× higher than nm"
  is inverted: ξ_c = c/2s FALLS with gap — ~0.1 eV at 1 µm vs ~141 eV at
  0.7 nm (and per m03-forensics ξ_c is not where the energy lives anyway).
