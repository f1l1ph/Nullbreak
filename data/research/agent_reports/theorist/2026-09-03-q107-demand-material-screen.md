---
tags: [t1, t2, theorist, casimir, iridium, alloys, demand-side, quantum-inequality, verify-briefs, q-107]
type: agent-report
date: 2026-09-02
task: Q-107 — Demand-side material screening
script: scripts/t1_q107_demand_material_screen.py (--check = 39 gates PASS, ~2 s;
        --json ≈ 2 s)
artifact: data/artifacts/q107/t1_q107_demand_material_screen.json
anchors: Ir |E_flat(5 nm)| = 4.129250e-4 J/m² (reproduced 4.1292499e-4);
         Ir |E_flat(0.7 nm)| = 2.777502e-2 J/m² local (reproduced 2.7775018e-2);
         0.7 nm band weight 1–35 eV = 83.0033 %, median ξ = 7.5761 eV (G3/G4);
         A_QI = 3ħ/(32π²c³) = 3.7176e-62 J s⁴ m⁻³ (qi-analysis §1.2: 3.7178e-62);
         lentz_smoothed ρ_QI(τ₀) = 9.2924e-31 (Q-104: 9.291909e-31, dev 5e-5);
         N8 floor u* = 1.456e7 J/m³; PEC/Ir @0.7 nm = 45.49 (roadmap §7.1: 45.5)
status: delivered — HYPOTHESIS FALSIFIED (falsifier holds for every candidate);
        the demand-side half of the brief is a category error, ruled and priced
compute: CPU-only, no Docker, no SCUFF, no Opus (Fable in-session ruling +
         2 s Lifshitz screen)
---

# Q-107 — Demand-side material screen: NEGATIVE, closed on a theorem plus a 2-second screen

## §0 Verdict

**The brief's falsifier — "net benefit ≤ 0.5 orders for all candidates" — HOLDS
for every candidate, so the hypothesis is falsified.** Best physical net
benefit is **+0.104 orders**, and that row is an unphysical f-sum ceiling
(Os) which, calibrated against the same ceiling applied to iridium itself
(+0.127), is **−0.022**. Every measured or like-for-like row is **≤ 0**. The
absolute theorem ceiling of *any* passive material — a perfect mirror at the
same 0.7 nm gap — is **+1.66 orders**, and even that is on the supply side only.

The reason is structural, not numerical, and it is why no Opus time was spent:

> **The demand side does not have an ε(iξ) argument.** The T2 demand triple
> (ρ_req, τ, Δ) of `docs/qi-analysis.md` §3 is a property of the metric, and
> the Ford–Roman ceiling ρ_QI(τ) = −3ħ/(32π²c³τ⁴) contains ħ, c and τ only. A
> material enters the ledger exactly once — through the Lifshitz supply integral
> — so the "demand-side QI compliance margin gain vs Ir" is **identically zero
> for every material**, and net benefit = 0 − (supply penalty) ≤ 0 whenever the
> candidate loses to Ir on supply, which all of them do (Q-2/08-06, Q-81, Q-99,
> Q-101 and now this screen).

This is the corollary the roadmap already states twice: P1 §1 ("a static
Casimir gap supplies a traceless, momentum-free, normally-compressive stress
tensor … no family on disk is within 32 orders of the magnitude anyway") and
P8 §8 ("supply lever = electron count; substitutional alloying subtracts
electrons"). Q-107 adds a numerical proof of the zero and a priced table for
the seven material classes the brief named. **12.6356 / ±0.1411 / 15.24 / u\*
untouched. F1–F4 clean, no F3.**

## §1 Brief-drift corrections (verify-briefs)

Four premises in the dispatch do not survive contact with the frozen record.
They are corrected here, not silently worked around.

1. **"The dominant T2 frequencies (1–40 eV band where the soliton stresses
   peak)."** No such band exists on the demand side. The T2 stress tensors are
   classical GR fields with metre-scale spatial extent and no optical spectrum.
   The only frequency scale a T2 demand carries is ħ/τ for the wall crossing:
   **4.65e-8 eV** (lentz_smoothed, τ₀ = 1.414e-8 s) and **4.70e-9 eV**
   (gen_alcubierre, τ₀ = 1.401e-7 s) — **eight to nine orders below 1 eV**
   (gates G10/G16). The "1–40 eV" band is the **supply** band: at s = 0.7 nm
   the Lifshitz integral draws 83.00 % of |E_flat| from ħξ ∈ [1, 35] eV with
   median 7.58 eV (Q-80/Q-103 forensics, re-derived here in G3/G4). The brief
   has relabelled the imaginary-frequency integration variable of the supply
   integral as a property of the metric.
2. **"ρ/p_∥ matching."** The Casimir ρ/p_∥ ratio is a *geometry* number, not a
   material one, at leading order: Q-103 found η = p_z/ρ = 2.0487 at 0.7 nm
   with η(ξ→0) = 2 exactly and the spectral anisotropy governed by ξ/ξ_c = 2sξ/c,
   i.e. by the gap, and the √3/2 alignment ceiling of P1 Test 1 is
   η-independent. A material cannot move p_∥/ρ in a way that changes the
   Alcubierre-wall mismatch (trace-carrying, momentum-dominated,
   tangentially-tensile vs traceless, T^{0i} ≡ 0, normally-compressive).
3. **"Demand-side QI compliance margin gain vs Ir."** Identically zero; see
   §2. Gates G8/G14 (spread of the violation ratio over 17 candidate ε(iξ)
   functions == 0.0 exactly) and G34 (all demand gains == 0).
4. **"Valence ≥ 9 e⁻/atom" as the alloy criterion.** The lever is n_val =
   valence electrons *per volume* (Q-101 §1.1), not per atom. Pt (10) and Au
   (11) have more electrons per atom than Ir yet **both lose to Ir at 0.7 nm**
   (−0.076 and −0.002 orders) because the spectral placement of that weight
   matters at fixed n_val; and W (6), Re (7), Os (8) have fewer electrons per
   atom *and* per volume (κ = n_val/n_val,Ir = 0.748 Re, 0.899 Os), so their
   like-for-like values are strictly below Ir's. Per-atom valence is neither
   necessary nor sufficient.

Also noted: W, Pt, Rh were already screened on 2026-08-06 (Q-2; the
`t1_material_screen` spines are reused here and reproduce that table's 5 nm
ratios vs corrected Au to ±0.001, G17–G19); dilute-doped and substituted Ir was
closed by Q-101 (Heusler dilution) on the same n_val argument. This dispatch is
therefore the **fifth** on the Ir supply axis (Q-2, Q-81, Q-99, Q-101, Q-107).

## §2 Part A — the demand side is material-independent

For each on-disk T2 family in `docs/qi-analysis.md` §3, with τ₀ = Δ/(0.1c)
(the document's rounded 1.41e-8 / 1.40e-7 s), the script evaluates ρ_QI(τ₀)
while passing every candidate's ε(iξ) function as an argument that the bound
cannot use:

| family | ρ_req (J/m³) | Δ (m) | τ₀ (s) | ρ_QI(τ₀) (J/m³) | violation (orders) | doc §3 | spread over 17 ε(iξ) | margin to u\* (orders) | ħ/τ₀ (eV) |
|---|---|---|---|---|---|---|---|---|---|
| lentz_smoothed | 2.2105e40 | 0.424 | 1.414e-8 | −9.2924e-31 | **70.38** | 70.4 | **0.0** | 33.18 | 4.65e-8 |
| gen_alcubierre | 2.2010e39 | 4.20 | 1.401e-7 | −9.6515e-35 | **73.36** | 73.4 | **0.0** | 32.18 | 4.70e-9 |

Both floor margins sit inside Q-77's frozen 32.0–34.3 band (G9/G15); the
lentz_smoothed ρ_QI reproduces Q-104's 9.291909e-31 to 5e-5 (G7). The
"demand gain vs Ir" column of the artifact is 0.0 for all 17 rows of both
families — not small, zero, because the function has no material input.

Consequently the brief's arithmetic collapses to
**net benefit = 0 − supply penalty**, and the whole question is the one the
supply axis has answered four times: does anything beat iridium's |E_flat|?

## §3 Part B — the supply side, priced

Local T = 0 Lifshitz on the frozen quadrature (`lifshitz_ref.lifshitz_E_per_A`,
400×400 log grid — the same call that produces the anchors). Δ = log₁₀(E/E_Ir);
penalty = −Δ(0.7 nm); net = 0 − penalty. Bound rows are labelled.

| candidate | e⁻/atom | evidence | Δ @5 nm | Δ @0.7 nm | penalty | **net** |
|---|---|---|---|---|---|---|
| Ir (anchor) | 9 | Task-A-grade KK fit | 0 | 0 | 0 | 0 |
| *Ir, f-sum CEILING (calibration)* | 9 | *same ceiling applied to Ir (Q-101 §1.4)* | *+0.1404* | *+0.1266* | — | — |
| W | 6 | screen-grade KK spine, on disk | −0.0769 | −0.0889 | +0.0889 | **−0.0889** |
| Re, like-for-like (Ir shape × κ = 0.748) | 7 | bound | −0.0669 | −0.0849 | +0.0849 | **−0.0849** |
| Re, f-sum CEILING | 7 | unphysical bound | +0.0908 | +0.0658 | −0.0658 | +0.0658 (calibrated −0.061) |
| Os, like-for-like (κ = 0.899) | 8 | bound | −0.0241 | −0.0309 | +0.0309 | **−0.0309** |
| Os, f-sum CEILING | 8 | unphysical bound | +0.1224 | +0.1044 | −0.1044 | +0.1044 (calibrated −0.022) |
| Pt | 10 | screen-grade KK spine, on disk | −0.0789 | −0.0761 | +0.0761 | **−0.0761** |
| Rh | 9 | screen-grade KK spine, on disk | −0.0551 | −0.0623 | +0.0623 | **−0.0623** |
| Au (Task-A corrected) | 11 | reference KK fit | −0.0190 | −0.0016 | +0.0016 | **−0.0016** |
| Ir₀.₉Re₀.₁, dopant at its CEILING | 8.8 | VCA bound | +0.0162 | +0.0123 | −0.0123 | +0.0123 (bound) |
| Ir₀.₉Os₀.₁, dopant at its CEILING | 8.9 | VCA bound | +0.0229 | +0.0195 | −0.0195 | +0.0195 (bound) |
| Ir₀.₉W₀.₁, measured W | 8.7 | VCA of spines | −0.0062 | −0.0074 | +0.0074 | **−0.0074** |
| Ir₀.₅Pt₀.₅ | 9.5 | VCA of spines | −0.0326 | −0.0320 | +0.0320 | **−0.0320** |
| Ir₀.₅Au₀.₅ | 10 | VCA of spines | −0.0081 | +0.0002 | −0.0002 | +0.0002 |
| Ir/Pt/Rh ternary, ⅓ each | 9.33 | VCA of spines | −0.0399 | −0.0418 | +0.0418 | **−0.0418** |
| ENVELOPE max{Ir, Pt, Rh, Au, W} | — | pointwise max; bounds every VCA alloy of these | +0.0094 | +0.0216 | −0.0216 | +0.0216 (bound) |
| PEC, perfect mirror | — | theorem ceiling of any passive material | +0.9241 | +1.6579 | — | +1.6579 (ceiling) |

**Reading the table.**

* Every *measured* candidate (W, Pt, Rh, Au) and every *like-for-like* bound
  (Re, Os) is below iridium at both gaps. This is the 2026-08-06 map again at
  the 0.7 nm floor: W/Pt/Rh reproduce that day's 5 nm ratios vs corrected Au
  (0.875 / 0.871 / 0.920) to ±0.001.
* Every VCA alloy of measured spines (Ir–Pt, Ir–Au, Ir–Pt–Rh, Ir–W) is
  between its endpoints and below the pointwise-max envelope (G26–G29). The
  envelope itself — the most any solid-solution mixing of the five screened
  spines can reach, by monotonicity of E in ε(iξ) — is **+0.022 orders**.
  Ir₀.₅Au₀.₅ at +0.0002 is the same statement to four decimals: corrected Au
  and Ir are degenerate at 0.7 nm to 0.4 %, well inside the ±0.1411 P2 band.
* The two dilute-doped rows that show a plus sign (+0.012, +0.020) put the
  dopant at its *undamped free-gas ceiling* — the same construction that
  overstates iridium itself by +0.1266 at 0.7 nm (calibration row, G38–G39,
  reproducing Q-101 §1.4). Calibrated, both are negative. The physical
  statement is Q-101's: a substituent with fewer electrons per volume than Ir
  (κ < 1 for W, Re, Os) can only lower ε(iξ) on average, and Re/Os have no
  wide-band optical data on disk or, per the Q-81/Q-99/Q-101 literature
  record, in the open literature at the needed grade.
* The largest *net* of any physical row is Os at its f-sum ceiling, **+0.104**,
  four-fifths of the ceiling's own miscalibration and **≤ 0.5 by a factor
  4.8**. Nothing in the table, bound or measured, reaches a tenth of the
  brief's gate once calibrated.

**Size check.** The perfect mirror — an infinite-n_e solid, 24× solid-state
electron density per roadmap §7.1 — is +1.66 orders at 0.7 nm (G22 reproduces
×45.5). The demand-to-floor gap is 32.2–33.2 orders (§2). Even a fictitious
material at the theorem ceiling closes 5 % of it, on the supply side only,
with the demand side unmoved.

## §4 What the bound can and cannot resolve — stated openly

* The like-for-like and CEILING rows for Re and Os are **bounds**, not
  measurements: no wide-band n,k for Re or Os is on disk (`data/materials/`
  holds Al, Au, Be, Ce, diamond, Er, Eu, Fe, Ho, Ir, Lu, MoS₂, Pr, Pt, Rh,
  Si, SiO₂, TiN, Tm, W, Yb, ZrN). The CEILING is generous by construction
  (Q-101 §1.2: it overshoots Ir by +0.127 at 0.7 nm) and still leaves both
  elements below the brief's gate by ≥ 0.4 orders. A measured Re/Os spine would
  move the rows *down* toward the like-for-like values, not up.
* VCA (linear mixing of ε − 1 by site fraction) is the standard leading-order
  model for a metallic solid solution; ordered intermetallics can differ in
  band structure, but the f-sum constraint that prices them (n_val) is
  composition-only, and Q-101 has already shown the Ir-intermetallic class
  cannot fire a 0.05-order gate. A 0.5-order gate is ten times further away.
* Screen-grade spines (W, Pt, Rh) carry the 2026-08-06 caveats (single spine,
  seam bridges). The screen-grade Ir spine reproduces the Task-A-grade fit to
  0.04 % at 0.7 nm (G20), which is the cross-grade error scale; none of the
  differences above is within ×100 of it.
* Nothing here is a QI claim about any Casimir configuration (F3): Part A
  evaluates the Ford–Roman bound *for the T2 demand rows only*, as
  `docs/qi-analysis.md` already does, and shows it does not depend on the
  plate material.

## §5 Falsifier status and what it means for the queue

**Falsifier (brief): net benefit ≤ 0.5 orders for all candidates — HOLDS.
Hypothesis "supply-side independence can be dropped" — FALSIFIED.** Max
physical net +0.104 (bound), max measured/like-for-like net +0.0002, theorem
ceiling of any material +1.66 on supply with demand gain ≡ 0.

For future briefs on this axis, the rule that makes them decidable in one line:

> A material can only appear in the ledger through |E_flat(s)| (supply). The
> T2 demand (ρ_req, τ, Δ) and the Ford–Roman ceiling A/τ⁴ have no material
> argument. Any brief that asks a material to "improve demand matching" is
> asking for ∂(demand)/∂ε(iξ), which is zero.

The Ir supply axis has now returned NEGATIVE five times (Q-2 elements, Q-81
lanthanides, Q-99 surface states, Q-101 Heuslers, Q-107 refractory/alloy
demand-matching). The next material-side dispatch should either fund a measured
Re/Os/thin-film spine under the P3 watch (Q-109, the standing monitor for
2–4 ML film ε(iξ) and bulk Ir ε₂ over 10–25 eV) or not be a material screen.

## §6 Reproduction

```
source .venv/bin/activate
python scripts/t1_q107_demand_material_screen.py --check   # 39/39 gates PASS, ~2 s
python scripts/t1_q107_demand_material_screen.py --json    # table + artifact
```

Gate summary: G1–G2 Ir anchors to 1e-5; G3–G4 band weight 83.00 % / median
7.58 eV; G5 A_QI; G6–G16 both T2 families (τ₀, ρ_QI vs doc and vs Q-104,
violation orders, spread == 0, floor margin in 32.0–34.3, ħ/τ < 1e-6 eV);
G17–G19 W/Pt/Rh 5 nm ratios vs the 2026-08-06 table; G20 screen-grade vs fit
Ir; G21 κ = 1 identity; G22 PEC/Ir = 45.5; G23–G24 κ_Re, κ_Os < 1; G25 CEILING
dominates like-for-like; G26–G29 alloys ≤ envelope; G30 envelope ≤ PEC; G34
demand gains == 0; G35–G36 falsifier; G37 Os CEILING < Ir CEILING; G38–G39 Ir
own-ceiling calibration +0.1266 / +0.1404 (Q-101 §1.4).

## Sources

* `docs/qi-analysis.md` §1.2 (A_QI), §3 (demand triples, τ₀, ρ_QI rows).
* `data/research/agent_reports/theorist/2026-09-05-next-lever-roadmap.md` §1
  (P1 closing theorem), §8 (P8, ×45.5 perfect-mirror cap, 24× n_e).
* `data/research/agent_reports/theorist/2026-09-03-p1-stress-tensor.md` (Q-103:
  η(ξ), 83.00 % / 7.58 eV band forensics, "141 eV" artefact).
* `data/research/agent_reports/theorist/2026-09-03-soliton-demand-audit.md`
  (Q-104: ρ_QI = 9.291909e-31, u\* = 1.456e7).
* `data/research/agent_reports/literature_miner/2026-08-06-materials-screen.md`
  (Q-2: W/Pt/Rh/Ir/Al spines and 5 nm table) and `scripts/t1_material_screen.py`.
* `data/research/agent_reports/theorist/2026-09-01-q101-heusler-ir.md` §1
  (n_val pricing, f-sum ceiling, core surcharge, Ir self-calibration) and
  `scripts/t1_q101_heusler_ir.py` (imported: `eps_ceiling`, `eps_scaled_ir`,
  `band_forensics`, `Gates`).
* Ford & Roman 1995; Pfenning & Ford 1997 (Lorentzian QI coefficient).
