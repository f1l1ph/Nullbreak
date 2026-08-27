---
tags: [coordinator, literature, ir, film-eps, casimir, t1, systematics]
type: agent-report
date: 2026-08-27
task: film-ε literature survey (lever-roadmap P3) — published optical data on
      Ir/Au/Cu/Pt films at 0.5–2.5 nm; δu floor impact; measurement scoping
inputs: lever-roadmap §7.1/§9-P3, N8 §7.5, m03-floor-forensics §3 (spectral
        weights), Q-31 percolation crosscheck, litwatch-001 (1, 2);
        2 researcher subagent sweeps (Ir/Pt; Au/Cu + metrology scoping)
compute: CPU-only, no Docker. scripts/t1_film_eps_floor_sensitivity.py
         (--check 5 pins PASS; --all ~2 min) →
         data/artifacts/film_eps_gap/sensitivity.json
status: delivered — task closes "data gap documented, systematic priced"
---

# Film-ε gap — what is measured, what it costs the floor, what to measure

**Verdict in one line: no measured ε anywhere near the floor's film thickness
or its energy band exists for any metal; the transfer function from film-ε
weakening to the floor is SHALLOW (10 % weaker ε → −0.034 orders), the
worst measured deposition anchor maps to −0.16…−0.32 orders one-sided down,
and that entire band is DOMINATED by the Q-31 ALD percolation bracket
(−0.33…−0.52) already on the record — central 12.64 unchanged, no
escalation.**

## Brief correction carried (verify-briefs)

The dispatch asked for the ε shift "at ξ_c = 140.9 eV (Ir floor)". The M-03
floor forensics (2026-08-26, frozen) measured the floor's spectral weights:
**median 7.6 eV, 90 % below 31.2 eV, ≥100 eV carries 0.77 %** — ξ_c is not
where the floor energy lives. Everything below is priced over the real
source band (~1–35 eV) via the full record path, not at 141 eV.

## (i) Data status: PARTIAL — one new dataset found, none where it matters

| material | best data at 0.5–2.5 nm | energy range | class |
|---|---|---|---|
| **Ir** | **Schmitt et al. 2023, Coatings 13, 787 (OA CC-BY) — NEW to repo**: ALD Ir, 1.6–24.7 nm, SE n,k + XRR density. Density **38 ± 9 % of bulk at 1.6 nm, 62 ± 9 % at 2.0 nm**; n,k visibly suppressed ~50–80 % at ≤2 nm | 0.56–6.53 eV | B (partial ω) |
| Ir (bulk) | Yang 2018 REELS ε(ω) 2–200 eV — right band, **bulk only, no thickness series** | 2–200 eV | — |
| Pt | Altunin 2025 (Q-31's HIT): percolation 1.0 nm, coverage θ = 0.50·t^0.82 — **no optical constants at any sub-2.5 nm thickness** | — | C (qualitative) |
| Au (class anchor) | Hövel 2010, Yakubovsky 2017, Akolzina 2024 (all OA): thinnest continuous film ~3–4 nm; **γ ×3–7 vs bulk at 3–4 nm**; ω_p bulk-flat (continuity-engineered) vs −28 % (island-dominated) — morphology, not thickness, sets the size | ≤5.2 eV | A in-range |
| Cu | unusable — native oxide makes sub-5 nm Cu a core–shell, wrong material class | — | — |

**The gap, stated exactly:** every thickness-resolved dataset for every metal
stops below 6.6 eV — under the floor's 7.6 eV median and nowhere near the
10–25 eV band carrying 26.5 % of the floor energy — and the thinnest
measured film of any metal (1.6 nm Ir / ~3 nm continuous Au) is 3–6× the
floor's t\* = 0.52 nm (2.35 ML). **A KK-buildable film ε(iξ) at the floor
point exists for no material.** (Schmitt 2023 was missed by litwatch-2 on
date-window grounds — logged here as the Ir-specific companion to its
Altunin HIT.)

## (ii) δu impact — measured transfer function, not a recalc from data

No film ε(iξ) exists to recalc u with, so the honest object is the ladder:
`u_of(0.7, t, tun="worst", srm=True)` (exact Q-31 record path; record
reproduced to 1.9e-7) with the film ε weakened along three physical
channels (`scripts/t1_film_eps_floor_sensitivity.py`, artifact
`data/artifacts/film_eps_gap/sensitivity.json`; t\* re-optimized where
marked — it moves ≤0.03 nm and recovers nothing):

| channel (anchor) | δ orders on 12.64 |
|---|---|
| γ → γ + v_F/t\* = 8.9× bulk (Fuchs–Sondheimer; Au measures ×3–7) | **−0.021** |
| ω_p² × 0.58 (carrier-deficit only, interband intact) | −0.031 |
| χ × 0.9 (the falsifier's ">10 % weaker" branch) | **−0.034** |
| χ × 0.62 (Schmitt density at 2.0 nm) | −0.156 |
| χ × 0.38 (Schmitt density at 1.6 nm) | −0.322 |
| χ × 1.1 (film stronger — disfavoured direction) | +0.031 |

Reading. The floor is interband-dominated in its source band, so the two
channels with measured Au support (γ inflation, ω_p deficit) cost only
−0.01…−0.03 orders: the **sputter/physics-limit bracket is 12.65–12.67**.
The deep rungs require scaling the *whole* susceptibility by the measured
ALD *density* deficit — a linear-EMA proxy, extrapolated across the full ξ
spectrum from ≤6.5 eV data, for a film 3× thinner than the measurement —
giving an **ALD-analogue bracket 12.80–12.96**. Two riders make this
one-sided-down band a re-statement, not a new charge: (1) below ~2 nm the
ALD film is sub-percolation islands and "film ε" is not a well-defined
single quantity (Hövel: EMT fails there; measured, class-level) — which is
exactly the regime **Q-31 already priced on the same record path as
+0.33…+0.52 orders (12.97–13.16)** by forcing a measured-continuous film.
Density deficit and percolation are the *same* physical systematic
(discontinuity) priced two ways; they are **not additive**, and Q-31's
pricing strictly dominates this one. (2) Direction is everywhere DOWN
(F3-clean: every weakened-ε u is smaller than the record; the ladder can
only shallow the floor, never deepen it).

**Ruling (precedent P2/Q-31 — bands move, centrals don't): 12.64 stands.**
The N8 §7.5 film-ε caveat is re-priced from "biggest un-modelled
systematic" to a quantified band: **≤0.03 orders on measured
sputter-class physics; −0.16…−0.32 on the ALD density analogue; the whole
axis capped by Q-31's percolation bracket, which already carries more.**
Falsifier grading: no data at the source band → the "<5 % spread" robust
branch cannot be certified from literature; the ">10 % weaker" branch fires
on the ALD anchor and is re-priced above — **within Q-31's standing band,
no flag beyond it**.

**Q-32 / M-03 context flag (owed by the dispatch):** the M-03 corrected
re-run feeds scuff-cas3D the same bulk-Ir MATERIAL block the TMM reference
uses, so M-03 verifies the *numerics* of the floor cell, not the bulk-ε
assumption; this film-ε band rides on top of any M-03 verdict and should be
quoted alongside it, not folded into it.

## (iii) Measurement feasibility + recommendation

| route | gives | band | time | cost |
|---|---|---|---|---|
| **XRR (table-top, commercial)** | film **density** + thickness + roughness | — | **2 wk** | **€183–271/sample + €97** (Measurlabs quote) |
| STEM-EELS (low-loss, contract facility) | loss fn → KK → ε(ω), **the only single-shot 1–35 eV route** | ~0–50 eV | 4–8 wk | ~$2–8k/sample |
| lab VUV-VASE | n,k to 9.5 eV (bottom quarter of the band) | 0.7–9.5 eV | 1–3 wk | ~$100–300/h |
| synchrotron VUV/EUV ellipsometry (PTB/BESSY-II) | KK-clean ε over most of the band | to EUV | 6–12 mo (proposal) | beamtime free |

**Recommendation: fold into RIG-Q31 as one PVD-Ir metrology package** —
sputtered Ir on amorphous SiO₂, 0.2–6 nm series, **XRR density + 4-point
R(t) + AFM coverage** (days of standard metrology, ~€1–2k total). The
forensics already identified *density* as the dominant edge of this
systematic ("needs a density measurement, not ε₂"), Q-31 identified the
same series as the single datum collapsing its ladder, and the transfer
function above shows ε-spectroscopy is second-order until density is known
(0.3 orders needs a >60 % deficit). STEM-EELS on the same samples is the
credible follow-up if the XRR density comes back <70 % bulk; synchrotron
ellipsometry is a background-track item only. A meaningful ε measurement
below ~2 nm additionally requires the continuity gate first — sub-percolation
"film ε" is position-dependent and model-ill-defined (measured, Hövel 2010).

**F1–F4:** static T = 0 Casimir throughout; every recomputed |E| is smaller
than the record (F3 exercised in the pin battery, P4); nothing relayed as
achievable |E|; no solver runs, no timelines to capability.

**Sources (all OA-checked):** Schmitt 2023 Coatings 13, 787 (CC-BY) ·
Altunin 2025 Molecules 30, 4794 (CC-BY) · Hövel 2010 PRB 81, 035402
(arXiv:0904.4335) · Yakubovsky 2017 Opt. Express 25, 25574 (CC-BY) ·
Akolzina 2024 Adv. Photonics Res. 5, 2300238 (CC-BY) · Mendoza-Herrera 2022
PCCP 24, 28019 (arXiv:2207.13580) · Yang 2018 Appl. Surf. Sci. 456, 999
(bulk REELS) · Pfiester 2020 OME 10, 1120 (bulk-reference sputtered Ir) ·
Graessle 2004 SPIE 5538 (Ir 50 eV–12 keV, bulk-representative) · Kossoy
2015 (arXiv:1409.7338) · raw sweeps: two researcher-subagent reports,
2026-08-27 session.
