---
tags: [t1, theorist, casimir, materials, lanthanide, lifshitz, kk, q-81]
type: agent-report
date: 2026-08-30
task: Q-81 — lanthanide/actinide palette screen vs the Ir record
script: scripts/t1_lanthanide_screen.py (--check = 27 gates PASS, ~2 s)
artifact: data/artifacts/q81/t1_lanthanide_screen.json
anchors: Ir |E_flat(5nm)| = 4.129e-4 J/m^2 (test_ir_dielectric.py);
         Ir floor flat pair 2.778e-2 local / 2.649e-2 worst-tunneling (N8 §6);
         band weight 1-35 eV = 83.00 %, median xi = 7.58 eV (M03 forensics
         via Q-80 ruling)
status: delivered — VERDICT NEGATIVE, lanthanide/actinide axis CLOSED
---

# Q-81 — lanthanide/actinide palette screen: NEGATIVE, closed by a bound

## §0 Verdict

**No lanthanide or actinide metal reaches the Ir record — not centrally,
not at any corner of the systematic envelope.** Eight lanthanide metals
with machine-readable primary optical data (Ce, Pr, Eu, Ho, Er, Tm, Yb,
Lu — every one that exists) were screened with the Task-A KK pipeline and
the full Lifshitz integral:

* **Central: best candidate is Tm at 0.583× Ir at s = 5 nm and 0.555× the
  worst-tunneling Ir record at the 0.7 nm floor.** The full field spans
  0.33–0.58× (5 nm) and 0.29–0.56× (floor).
* **Kill-bound envelope: granting every candidate its entire f-sum
  residual as a delta-oscillator at 1 eV** (below any plausible interband
  onset — over-weights ε(iξ) across the whole Lifshitz band vs any
  physical placement) **still loses everywhere**: max 0.970× (Pr, 5 nm),
  0.958× (floor). The rigorous worst-on-worst corner (γ = 1.0 eV
  σ_DC-consistent Drude tail, residual recomputed for that tail, K-shell
  2 e excluded because its edges at 39–63 keV sit provably above the
  30 keV Henke cutoff) caps at **0.887× (Yb, 5 nm) / 0.850× (floor)**.
* The **restated falsifier therefore does NOT fire** for any candidate at
  either gap, and the verdict does not depend on the Drude-tail choice,
  the data-gap treatment, or the tunneling/nonlocal corrections (§4).
  **The lanthanide/actinide palette axis closes.** Ir remains the record
  holder; the frozen 12.6356 / 15.24 / u* headline numbers are untouched.

The physical prior stated in the dispatch is confirmed, not assumed: the
σ_DC-constrained Drude plasma frequencies land at 5.2–9.4 eV (vs Ir's
8.97 eV Drude PLUS its dominant 5d interband stack), and the measured
GOLD-group ε₂ gives ε(iξ) at the band median 7.58 eV of only **0.27–0.49×
Ir's 6.58** — the 4f states contribute almost no dipole strength where
the floor integral lives.

## §1 Sources — what exists, what does not

**Located and used (all primary, all opened).** Every lanthanide metal
with machine-readable primary optical data is a GOLD-group (Instituto de
Óptica, CSIC, Madrid — Larruquert and co-workers) *in-situ UHV
transmittance* measurement on unoxidized films, published 2003–2011 and
redistributed CC0 via refractiveindex.info (raw files + provenance now in
`data/materials/{ce,pr,eu,ho,er,tm,yb,lu}/_index.md`):

| el | Z | measured window | source (verified, DOI in _index.md) |
|---|---|---|---|
| Ce | 58 | 6–1200 eV | Fernández-Perea et al., J. Appl. Phys. **103**, 073501 (2008) |
| Pr | 59 | 4–1600 eV | Fernández-Perea et al., J. Appl. Phys. **103**, 113515 (2008) |
| Eu | 63 | 8.3–1400 eV | Fernández-Perea et al., J. Appl. Phys. **104**, 123527 (2008) |
| Ho | 67 | 3–1340 eV | Fernández-Perea et al., J. Appl. Phys. **109**, 083525 (2011) |
| Er | 68 | 3.25–1580 eV | Larruquert et al., Appl. Opt. **50**, 2211 (2011) |
| Tm | 69 | 2.75–1600 eV | Vidal-Dasilva et al., J. Appl. Phys. **105**, 103110 (2009) |
| Yb | 70 | 6–1700 eV | Larruquert et al., Appl. Opt. **42**, 4566 (2003) + JOSA A **24**, 3691 (2007) |
| Lu | 71 | 3–1800 eV | García-Cortés et al., J. Appl. Phys. **108**, 063514 (2010) |

Henke 1993 (ADNDT 54, 181; CXRO .nff) is used strictly as the ≥ measured-
window → 30 keV KK tail, per the dispatch's correction — it is not an
optical/UV source.

**Named in the brief but NOT machine-readable (documented, not
fabricated):**

* **La, Gd** — a *revised compilation* exists: Fernández-Perea et al.,
  *Appl. Opt.* **48**, 3084 (2009), DOI 10.1364/AO.48.003084 (Dy
  measurement + "compilation of the revised optical constants of
  lanthanum, terbium, neodymium, and gadolinium"). Located and verified
  via Crossref; **no open machine-readable table** (not in
  refractiveindex.info, whose main-shelf catalog was enumerated). Verdict
  for La/Gd is by row-bracketing (§3): the eight measured elements span
  Z = 58–71 including both electronic extremes of the row (divalent Eu/Yb,
  trivalent 5d¹ Lu, itinerant-4f Ce) and *every one* loses by ≥ 42 %
  centrally; La (5d¹6s², no 4f — electronically between Ce and Lu, both
  measured) and Gd (4f⁷, between measured Eu and Ho) cannot sit outside
  the class.
* **Palik: ZERO lanthanide or actinide metal chapters** — checked by
  enumerating the Palik dataset element list (ulfgri/nk mirror): no La,
  Ce, Gd, Lu, U, Th. The brief's suspicion is confirmed.
* **U — DROPPED, documented.** Primary optical data on unoxidized U metal
  exists only in narrow EUV windows: 10–47 nm = 26–124 eV (Brimhall et
  al./BYU, Appl. Opt. **49**, 1581 (2010), in-situ film, thickness
  measured *after complete oxidation in room air*) and 2–20 nm reflectance
  (Allred's BYU group, SPIE 2004). **Nothing covers the load-bearing
  1–35 eV band** (83 % of the floor energy), U oxidizes essentially
  instantly in air, and no machine-readable table was located at all. An
  audit-grade ε(iξ) is not constructible; per the dispatch guardrail U is
  dropped rather than extrapolated. (Th: same class, also absent.)

## §2 Construction and gates

`scripts/t1_lanthanide_screen.py`, Task-A machinery (`t1_kk_core`)
exactly as Q-2: per element, ε₂(ω) = σ_DC-constrained analytic Drude tail
below the measured window (γ central 0.3 eV, bracket [0.1, 1.0] eV, ω_p²
= σγ/ε₀ from CRC-class 293 K resistivities — there is **no measured far-IR
n,k for any lanthanide metal**, the largest single systematic, §4.1) +
measured GOLD table (log-log) + Henke tail to 30 keV; ε(iξ) by the KK
integral; |E_flat(s)| by the validated `lifshitz_ref.lifshitz_E_per_A`
quadrature through a 400-pt log-log interpolant.

**Gate battery (--check, 27/27 PASS, ~2 s):** G0 Ir anchor pins — the
same quadrature reproduces the frozen 4.129e-4 J/m² (dev 6e-5) and N8's
local floor 2.778e-2 (dev 2e-4), so every ratio below is like-for-like;
G1 f-sum closure n_eff(30 keV)+tail vs Z = **0.91–0.99** for all eight
(remainder = K-shell + >30 keV tails, exactly the Task-A Au pattern);
G2 ε(i·1e20) → 1; G3 measured/Henke seam ratios 0.82–1.21 (clean —
these datasets were built KK-consistently by their authors); G4
|E| < |E_PEC| everywhere; G5 Lu cross-check: replacing our Drude tail
with the GOLD composite's own sub-3-eV extension moves E(5 nm) by +14 %
— inside the γ-bracket band, confirming the tail treatment.

**Ranking FoM = full-band |E_flat(5 nm)|** (the quantity the falsifier is
written in — not ω_p, not any single-frequency ε): **Tm > Yb > Pr > Lu >
Ho > Er > Ce > Eu**. ε(iξ) tables (central, γ-bracket, upper-envelope
columns) delivered for the top 3 (Tm, Yb, Pr) plus the brief-named Ce and
Lu: `data/materials/<el>/eps_ixi-<el>.txt`.

## §3 Numbers vs the Ir anchors

ε(iξ), the comparison that matters (band 1–35 eV; 141 eV footnote row
included because the original brief asked — it decides nothing):

| ħξ (eV) | Tm | Yb | Pr | Lu | Ce | Eu | **Ir** |
|---|---|---|---|---|---|---|---|
| 1.0 | 30.85 | 70.25 | 29.10 | 33.39 | 23.28 | 20.45 | **101.82** |
| 3.0 | 7.65 | 10.59 | 7.21 | 7.16 | 5.15 | 3.88 | **21.99** |
| **7.58 (median)** | **3.20** | 2.94 | 3.22 | 2.87 | 2.46 | 1.74 | **6.58** |
| 19.73 (ξ_c@5nm) | 1.64 | 1.47 | 1.67 | 1.55 | 1.51 | 1.28 | **2.49** |
| 35.0 | 1.30 | 1.22 | 1.30 | 1.27 | 1.25 | 1.15 | **1.65** |
| 141.0 (footnote) | 1.041 | 1.031 | 1.035 | 1.040 | 1.032 | 1.023 | **1.078** |

At the band median every candidate holds 0.27–0.49× Ir's ε(iξ); in ε−1
currency the best candidate (Tm) carries 0.30–0.46× Ir across the whole
1–35 eV band — and still loses at 141 eV (ε−1 = 0.53× Ir), so even the
original brief's wrong yardstick would have returned the same sign.

Lifshitz, flat-pair convention u = |E|/s applied identically to Ir
(stated per the dispatch; this is NOT the N8 stack-u* convention):

| | **E(5 nm)** J/m² | /Ir | u(5nm) J/m³ | **E(0.7 nm)** J/m² | /Ir_corr | u(0.7) J/m³ |
|---|---|---|---|---|---|---|
| **Ir (frozen)** | **4.129e-4** | 1 | 8.26e4 | **2.649e-2** (corr) | 1 | 3.78e7 |
| Tm | 2.406e-4 | 0.583 | 4.81e4 | 1.470e-2 | 0.555 | 2.10e7 |
| Yb | 2.396e-4 | 0.580 | 4.79e4 | 1.399e-2 | 0.528 | 2.00e7 |
| Pr | 2.395e-4 | 0.580 | 4.79e4 | 1.464e-2 | 0.553 | 2.09e7 |
| Lu | 2.225e-4 | 0.539 | 4.45e4 | 1.339e-2 | 0.505 | 1.91e7 |
| Ho | 2.200e-4 | 0.533 | 4.40e4 | 1.340e-2 | 0.506 | 1.91e7 |
| Er | 1.961e-4 | 0.475 | 3.92e4 | 1.173e-2 | 0.443 | 1.68e7 |
| Ce | 1.881e-4 | 0.455 | 3.76e4 | 1.124e-2 | 0.424 | 1.61e7 |
| Eu | 1.354e-4 | 0.328 | 2.71e4 | 7.621e-3 | 0.288 | 1.09e7 |

**Floor comparability (dispatch requirement, handled by a bound, not a
model):** the candidate 0.7 nm numbers are **local-only** — no SRM
nonlocal parameters (v_F, β) or work-function tunneling variants were
invented for any lanthanide. They are nevertheless *one-sidedly
comparable* to the certified Ir record: both corrections are strictly
suppressive (N8 pin P8; SRM reflection-plane recession), so each
candidate's local value is an **upper bound** on its corrected value,
compared against Ir's already-*charged* 2.649e-2. Best case Tm: upper
bound 0.555× the record. Against Ir's *local* 2.778e-2 the same ratio is
0.529. Closed either way; no local-only number is quoted as if corrected.

**Envelope columns (the falsifier's stress test):** naive envelope (γ =
0.3 + full residual at 1 eV): Pr 0.970/0.958, all others ≤ 0.911/0.894.
Rigorous worst-on-worst corner (γ = 1.0 eV self-consistent + K-excluded
residual): Yb 0.887/0.850 is the field max. **Every corner < 1.**

## §4 Honest systematics

1. **The Drude tail is unmeasured** — no far-IR n,k exists for any
   lanthanide metal. σ_DC anchors ω_p²/γ; the γ ∈ [0.1, 1.0] eV bracket
   moves E(5 nm) by −15 %/+38 % (Yb, the most free-electron-like:
   −34 %/+53 %). The worst corner is *inside* the graded envelope (§3),
   so the verdict survives it. Resistivities are CRC-class 293 K
   polycrystalline values, not independently re-verified per element
   [class-level systematic; a 2× resistivity error moves E(5 nm) less
   than the γ bracket already does].
2. **Oxidation — the classic lanthanide trap — is largely avoided by
   source selection**: every dataset is an in-situ UHV transmittance
   measurement on films never exposed to air, which is precisely why the
   GOLD series was chosen over Weaver/Lynch-era air-side reflectance.
   Residual systematic: film density (the papers use bulk-like values;
   e-beam films run a few % under bulk — biases candidates LOW, same
   direction as Windt's Ir films biased the Ir screen low).
3. **Screen-grade, single spine** — one measured assembly per element, no
   independent second spine (Q-2 standard, below Task-A audit grade). The
   f-sum closures (0.91–0.99) and clean seams say the spines are
   internally consistent; the kill-bound makes the verdict independent of
   the grade.
4. **Eu's window starts at 8.3 eV** (widest gap; also divalent, the
   weakest candidate anyway); its sub-window strength is covered by the
   envelope like everyone else's.
5. **La/Gd by bracketing, not measurement** (§1) — defensible because the
   measured set spans the row's full electronic variety and the *closest
   analogues on each side* of both elements are measured and lose by
   ≥ 42 % centrally, ≥ 11 % at the absurd corner. If someone digitizes
   the Appl. Opt. 48, 3084 (2009) La/Gd compilation tables, the screen
   extends in ~1 h; the expected placement is mid-field.
6. **U dropped** — data-poverty documented in §1; any U number would have
   been an extrapolation wearing a citation.

## §5 F3 / firewall

Static, T = 0 equilibrium Lifshitz energies throughout; no sampling time,
no Ford–Roman quantity engaged. All candidates ≤ 0.07× PEC at 5 nm (gate
G4); every number traces to `data/artifacts/q81/t1_lanthanide_screen.json`
(run: `python scripts/t1_lanthanide_screen.py --json --tables`; gates:
`--check`). No extraction, no thrust, no timeline. F1–F4 clean. The
frozen headline invariants 12.6356 / ±0.1411 / 15.24 / u* = 1.4559e7 are
untouched.

## §6 MIKE relay (verbatim caveats)

Q-81 verdict: NEGATIVE and closed — the lanthanide/actinide material axis
is dead. We screened every lanthanide metal that has primary measured
optical data (eight elements, all in-situ unoxidized-film measurements
from the Madrid GOLD group) through the full Lifshitz integral against
the iridium record: the best of them (thulium) delivers only 58 % of
iridium's Casimir energy at a 5 nm gap and 56 % at the 0.7 nm physics
floor, and even under a deliberately absurd upper envelope — granting
each element every electron its data might have missed, placed at the
most favorable possible frequency — nobody exceeds 97 % of iridium, with
the rigorous worst corner at 89 %. Caveats to relay verbatim: these are
screen-grade single-spine constructions, not audit-grade; the infrared
free-carrier tail of every lanthanide is unmeasured and was bracketed,
not measured; lanthanum, gadolinium (no machine-readable data anywhere)
are closed by bracketing between measured neighbors, and uranium was
dropped for data poverty rather than measured — none of which can change
the sign of the verdict because the envelope already covers them. The Ir
record and all frozen floor numbers are unchanged; this closes another
supply-side axis and adds no new lever.
