---
tags: [research, t1, materials, screen, lifshitz, kk, casimir, q-2]
type: agent-report
date: 2026-08-06
task: Q-2 / theorist N1
anchor: scripts/t1_material_screen.py, data/artifacts/t1_material_screen.json
---

# Q-2 — high-ω_p conductor screen at ξ_c (2026-08-06)

Mission (`.claude/TASK_QUEUE.md` Q-2, from lit-scan §5.1 + theorist §N1):
screen Be, Rh, TiN, ZrN, W, Ir, Pt, diamond, Al against **corrected Au**
(Task-A KK model, `t1_au_eps_ixi.eps_au_fit`) with the Task-A KK pipeline.
CPU-only, no Docker. Runtime ~3 min. Committed:
`scripts/t1_material_screen.py` (the screen, gated),
`data/materials/{al,be,diamond,ir,pt,rh,tin,w,zrn}/` (primary data +
`_index.md` provenance each), `data/artifacts/t1_material_screen.json`.

**Evidence class: SCREEN-GRADE** — one spine per material, coarser gates
than Task-A, bridges declared per material. No number below may enter a
ceiling table without a Task-A-style promotion audit (independent second
spine, closed-form fit, full battery). All rows also inherit Task-A's own
status: corrected Au is itself uncommitted/in-flight this morning.

## 0. Headline

**Iridium beats corrected Au at every gap in [5, 50] nm — the first
in-any-palette material found that beats gold at the closest-approach
point.** ×1.044 at 5 nm, rising to ×1.094 at 25 nm. Aluminium (known, but
now on primary data) overtakes Ir above ~30 nm: ×1.135 at 50 nm.
Everything else **loses** to corrected Au everywhere: W (−7%), Pt (−12%),
Rh (−6%), Be (−23% at 5 nm), TiN (−25%), diamond (−35%), ZrN (−35%,
screen-est), Si (−40%).

| candidate ceiling at s = 5 nm | J/m² | vs Drude-Au record 2.073e-4 | vs PEC |
|---|---|---|---|
| corrected Au (Task-A, in flight) | 3.952e-4 | ×1.91 | 11.4% |
| **Ir (this screen)** | **4.128e-4** | **×1.99** | **11.9%** |
| PEC | 3.467e-3 | ×16.7 | 1 |

The mundane part of the headline is as important: after screening the
best remaining EUV-band candidates on the periodic table, the win is
**+4–9%**, exactly the "tens of percent, not integer factors" the
theorist's N1 honest-ceiling predicted. The 16.7× gap to PEC does not
close by materials; it moves to ~8.4× (PEC/Ir at 5 nm).

## 1. Method (one paragraph)

Per material: ε₂(ω) assembled from an analytic Drude tail (fitted to the
material's own far-IR branch) + measured branches + Henke .nff atomic
scattering factors to 30 keV, all log-log interpolated; ε(iξ) by the KK
integral (`t1_kk_core.eps_ixi`); |E_flat(s)| by the validated
`lifshitz_ref.lifshitz_E_per_A` quadrature through a 600-point log-log
interpolant (G0 gate: interpolant vs direct KK at ξ_c, dev ≤0.001%).
Gates per material: G1 f-sum rule (n_eff(30 keV)+tail vs Z, ±15%), G2
ε(i·1e20)→1, G3 branch-seam ratios ∈ [0.4, 2.5], G4 diamond static-ε
closure (5.58 vs 5.70), G5 the Be ω_p primary check. **All gates pass for
all nine materials** (two seams are SKIP-by-declared-bridge, one is
WARN-accepted with a printed justification — see §4).

## 2. Deliverable tables

**ε(iξ)** (fit-interpolated KK; full table in the script output/artifact):

| ħξ (eV) | Al | W | Pt | Rh | **Ir** | Be | TiN | diamond | ZrN† | **Au corr** | Si |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6.58 | 6.10 | 5.86 | 5.42 | 6.10 | 7.83 | 5.35 | 4.66 | 4.45 | 3.62 | 6.33 | 4.36 |
| **19.73 (ξ_c@5nm)** | 1.630 | 2.130 | 2.273 | 2.248 | **2.483** | 1.705 | 1.904 | 2.304 | 1.761 | **2.605** | 1.609 |
| 32.91 | 1.248 | 1.557 | 1.658 | 1.630 | **1.719** | 1.281 | 1.446 | 1.625 | 1.405 | 1.833 | 1.248 |

**|E_flat(s)| / |E_flat,Au-corrected(s)|** (>1 beats corrected Au):

| s (nm) | Al | W | Pt | Rh | **Ir** | Be | TiN | diamond | ZrN† | Si |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0.824 | 0.875 | 0.871 | 0.920 | **1.044** | 0.767 | 0.752 | 0.654 | 0.650 | 0.599 |
| 10 | 0.920 | 0.908 | 0.885 | 0.949 | **1.070** | 0.835 | 0.794 | 0.625 | 0.697 | 0.641 |
| 20 | 1.031 | 0.933 | 0.891 | 0.974 | **1.091** | 0.896 | 0.830 | 0.560 | 0.748 | 0.661 |
| 25 | 1.064 | 0.937 | 0.890 | 0.979 | **1.094** | 0.909 | 0.838 | 0.532 | 0.764 | 0.657 |
| 35 | **1.106** | 0.938 | 0.885 | 0.982 | 1.092 | 0.922 | 0.845 | 0.484 | 0.785 | 0.639 |
| 50 | **1.135** | 0.932 | 0.877 | 0.977 | 1.082 | 0.925 | 0.848 | 0.431 | 0.804 | 0.606 |

† ZrN is [SCREEN-EST], not primary-sourced (§4).

**Best-material-vs-gap map:** **Ir on 5–25 nm** (the G-CA-relevant end —
the ceiling lives at s_min), **Al on ~30–50 nm**; the Ir/Al crossover sits
between 25 and 35 nm. Note Ir beats corrected Au at *all* nine gaps — Al
only overtakes *Ir*, never makes Ir sub-Au. Both interesting regimes in
one sentence: **the closest-approach ceiling material is Ir; the
mean-gap-50-nm flat-baseline material is Al.**

Why Ir wins, physically: it is the densest strongly-bound-5d metal
(22.56 g/cm³, ~7.1e28 atoms/m³ × 9 valence electrons) with its 5d/5p
oscillator strength sitting right across 10–60 eV — the same reason Ir is
*the* standard broadband EUV mirror coating. The screen's FOM (ε(iξ) at
20 eV = KK-weighted absorption at and below ~40 eV) is exactly EUV mirror
merit. Al's free-electron ω_p = 15.8 eV lies below ξ_c(5 nm), so Al loses
at 5 nm but dominates once ξ_c drops to ~2 eV at 50 nm — the
material-vs-gap crossover the theorist predicted (N1).

## 3. The Be primary-source check (queue requirement)

**PASS, three ways:** free-electron 2 e⁻/atom from measured density
(1.848 g/cm³) gives **ħω_p = 18.45 eV** (computed in-script, gate G5);
measured EELS bulk plasmon **18.8 ± 0.1 eV** (plasmon-dispersion EELS
literature); Rakić 1998's Be Drude fit ω_p = 18.51 eV. The queue's
"ω_p ≈ 18.4 eV" is confirmed. **And it doesn't help:** Be still loses
(×0.767 at 5 nm) because a free-electron ω_p *below* ~2×ξ_c buys only
ε−1 ≈ (ω_p/ξ_c)²·(1/(1+…)) ≈ 0.7 at 19.7 eV against corrected Au's 1.61 —
Au's advantage is *interband/core* strength (5d/5p/4f), which Be (Z=4)
simply does not own. The lit-scan §5.1 lead closes **negative for Be
specifically** — the screen's winner is the material class the lead
pointed at, not the element it named.

## 4. Caveats, honesty, and gate notes

1. **The Ir margin (4.4% at 5 nm) is inside every systematic band we
   carry**: the ±8–9% reflection-plane band, the Task-A source spread on
   Au (2.2% at ξ_c), and this screen's own grade. The claim to carry is
   "**Ir ≥ corrected Au at the floor, plausibly +4–9%**" — a lead to
   promote, not a certified beat. Two of the three identified error
   directions favor Ir: its G1 f-sum deficit (0.867, i.e. 13% of
   oscillator strength unaccounted) and Windt-1988's e-beam film density
   (below bulk) both bias the screen *low* for Ir.
2. **Everything is relative to in-flight Task-A corrected Au** (×1.91
   over the Drude-Au record at 5 nm; reproduced here as ×1.905 on the
   `lifshitz_ref` grid). If Task-A's audit moves, every ratio here moves
   with it; the *cross-material ordering* would survive small Au shifts.
3. **Gate dispositions:** Be's rakic/svechnikov seam and ZrN's
   drude/henke seam are SKIP (declared log-log bridges, 5–20.4 eV and
   4–12 eV respectively — flagged in `_index.md` and printed by the
   script). TiN's pfluger/henke seam (ratio 0.148) is WARN-accepted: the
   Ti 3p giant resonance onsets at ~40 eV exactly where Pflüger ends, and
   Henke is atomic there; the error direction *overstates* TiN and TiN
   loses anyway, so the negative verdict is robust.
4. **Be's 5–20.4 eV bridge** spans its interband/plasmon region — the
   widest data gap in the screen. G1 lands at 0.984 of Z, so the missing
   strength is small, but the Be row is the least-constrained metal row.
   (Its verdict has ~23% of slack; safe.)
5. **ZrN has no primary wide-range optical data anywhere in the open
   databases** — Pflüger 1984 measured TiN/VN, never ZrN, and nothing
   digitized since covers the VUV. Its row is a literature-class
   Drude + atomic-Henke construction, ±20% class, and it loses by 35%.
   Documented data gap; only worth revisiting if someone digitizes
   ZrN EELS. (TiN, its measured sibling, loses by 25% — a real ZrN row
   very likely loses too.)
6. **Diamond closes negative and closes a theorist estimate:** measured
   ε_diamond(iξ_c) − 1 = 1.304 vs the N1 single-oscillator guess ≈1.7
   (30% high) — and it competes against corrected Au's measured 1.61, not
   the stale Drude 0.21. Diamond loses ~35% at 5 nm and gets *worse* with
   gap (×0.43 at 50 nm; no free carriers below the gap). Dead end for
   magnitude; its only surviving niche would be Drude-ambiguity-free
   physics, not energy.
7. Fab reality (screen-level only): **Ir is a standard sputter/ALD film
   with no native-oxide problem** — the exact failure mode that kills
   Al's larger 50 nm win (standing §6c verdict: 2 nm oxide/side inside a
   5 nm gap leaves 1 nm vacuum). A noble 5d metal winning at the floor is
   fab-plausible in a way Al never was. Cost is real but irrelevant at
   nm-film scale. Toxicity (Be) and hardness (diamond patterning at 5 nm)
   are moot — both lose.
8. Not covered: alloys/intermetallics (Ir-Re, Os excluded — Os toxic
   oxide; Re untabulated), oxides beyond SiO₂, temperature. Screen is
   T=0, local, bulk-density, oxide-free on all rows.

## 5. What this changes and recommended next steps

- **The palette question is now empirical:** {Au, Si, SiO₂} is provably
  not the optimum at the closest-approach point — Ir sits above Au by
  more than the Si lever (×1.14 on stale Au ≈ ×0.60 on corrected) ever
  did. The envelope-corollary machinery extends unchanged to any enlarged
  palette: a {Au, Ir} envelope ceiling is one `eps_env` evaluation away
  once Ir is audit-grade.
- **Promotion audit for Ir** (Task-A grade: second independent spine —
  Weaver 1977 Ir data exists in Palik; closed-form fit; Hamaker/reduction
  anchors) is the obvious next CPU task. Al's promotion needs the oxide
  bilayer model attached (the §6c condition), or it stays a paper number.
- **Palette policy is Filip's call** (same class as the pending Al
  amendment): adding Ir to `MATERIAL_BLOCKS` is a one-block change once
  audited (`scuff_material_block()` pattern from Task-A applies as-is).
- **Numbers that must NOT be quoted yet as ceilings:** 4.128e-4 J/m²
  (Ir, screen-grade, vs in-flight Au baseline). The certified record
  ceiling remains 2.073e-4 (Drude-Au of record) until Task-A lands and
  Ir is promoted.

## Firewall

Static equilibrium Lifshitz numbers only; every value is a ceiling on
stored interaction energy, no extraction, no thrust, no timeline. All
results respect |r| ≤ 1/PEC (max ρ_PEC here: 0.119). F1–F4 clean.
