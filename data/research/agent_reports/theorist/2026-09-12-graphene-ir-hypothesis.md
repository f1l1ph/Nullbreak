---
tags: [t1, casimir, graphene, ir, hypothesis, q51]
type: agent-report
task: Q-51
date: 2026-09-12        # brief-specified filename date; work date 2026-08-28
status: done
---

# Q-51 — Graphene monolayer on the Ir floor plates: hypothesis CLOSED (negative)

**Work date 2026-08-28** (the queue brief specified this filename; precedent:
the Ir ultrathin-film audit, same convention). CPU-only, no Docker.
Script `scripts/t1_graphene_ir.py` (`--check` 11 pins PASS, incl. bit-level
record reproduction; `--all --json` ≈ 25 min); artifact
`data/artifacts/q51/graphene_ir.json`.

## 0. Verdict

**The hypothesis is FALSE on its physics, and it fails before fabrication is
even reached.** Graphene has *less* susceptibility than iridium at every
imaginary frequency that matters to the T1 floor, and a monolayer placed
anywhere it can physically sit makes the floor **shallower**:

- ε(iξ) − 1: **Ir beats graphene at every ξ in the floor's 1–35 eV source
  band** (narrowest margin ×1.29 at 15 eV, widening in both directions).
- At the queue's ξ_c = 141 eV: Ir ×2.29 above the graphene model of record —
  and **×1.65 above graphene's rigorous f-sum ceiling**, i.e. no causal,
  passive graphene sheet of any doping or gap can reach Ir there.
- Every physically placeable geometry LOSES floor density: slab coating
  −0.169 orders; sheet at its measured 0.338 nm graphene/Ir(111)
  physisorption height −0.280 orders; re-optimising the Ir core under the
  coat recovers only to −0.134. Buildable 5 nm cell: −0.03 to −0.12 orders.
- The only |E|-increasing arms require a **zero-volume, zero-standoff** sheet
  (+0.159; +0.285 with ceiling-ε) — the same impossible-by-construction class
  as Q-34's zero-volume walls. Graded conditional ceiling, both below the
  0.5-order escalation bar. **Not headroom.**

**Falsifier grading (queue Q-51 named three branches):** branch 1 —
"literature + closed-form calculation shows graphene ε(ξ_c) ≤ Ir's" —
**FIRES**, at 141 eV and across the entire source band, and it fires against
the *ceiling*, not just the model. Branch 2 (coupling negligible/absorbed)
fires in its corrected form: coupling is not negligible, it is **negative**
under the period accounting. Branch 3 (fabrication infeasible) does NOT fire
— see §6 — which is worth recording: this is the rare T1 hypothesis that dies
on physics while its fabrication would actually have been fine.

**Central 12.64 / buildable 15.24 UNTOUCHED. No escalation. VC reopening
falsifier "ε(iξ) ≫ Ir above 100 eV" does NOT fire — graphene is the
strongest 2D candidate and its ceiling sits below Ir there.**

## 1. Corrections of record (verify-briefs)

1. The dispatch's "calculate ε(iξ_c = 141 eV)" repeats the framing Q-36
   already corrected: per m03-floor-forensics the 141 eV point carries
   **0.77 %** of the floor energy (source band 1–35 eV, median 7.6 eV, 90 %
   below 31.2 eV). Priced over the real band; 141 eV retained ONLY to grade
   the VC verdict's pre-registered reopening falsifier.
2. The dispatch's Drude parameters ("ω_p,graphene ≈ 5–10 eV, broadening
   ~1 eV") describe a 3D metal graphene is not. Undoped graphene has **no
   Drude pole** (point Fermi surface); the honest low-energy object is the
   universal 2D conductivity σ₀ = e²/4ħ. Both a σ₀-extrapolation (Model A)
   and an f-sum-anchored spectral model (Model B, model of record) were
   built instead; Model A is shown to violate its own sum rule above 70 eV —
   the hypothesis's "anomalous UV polarization" premise is exactly that
   violation.
3. `docs/t1-weyl-casimir-literature.md` §4a had already graded graphene
   stacks "no vs bulk Au" at 10–200 nm gaps; this report extends that record
   to the Ir substrate-coupling question at the 0.7 nm floor cell, which §4a
   did not price.

## 2. Literature (2020–2026 sweep + canon anchors)

| Ref | What it gives us | Access |
|---|---|---|
| Klimchitskaya & Mostepanenko, arXiv:2311.00363 (2023); Physics 5, 1013 (2023), doi:10.3390/physics5040066 | Polarization-tensor Casimir canon, graphene 2D Fresnel coefficients; graphene reflectivity < metal at all iξ unless heavily doped | green OA (arXiv) / gold OA (MDPI) |
| Klimchitskaya, Korikov, Mostepanenko, PRA 111, 012812 (2025), arXiv:2502.13598 | Current form of the graphene polarization tensor (Dirac model, thermal QFT); confirms Dirac-model scope ≲ few eV | green OA |
| arXiv:2410.16628 (2024) | Review of the polarization-tensor approach; graphene-coated-substrate Casimir results 2014–2024: coating *perturbs* a substrate, never out-reflects a good metal | green OA |
| Kravets et al., PRB 81, 155413 (2010) | Measured graphene ellipsometry: exciton-shifted saddle-point peak at **4.6 eV**, ~4–5 σ₀ | canon anchor (pinned P3) |
| Mak, Shan, Heinz, PRL 106, 046401 (2011) | Same peak in absorption; universal 2.3 % plateau below ~3 eV | canon anchor |
| Graphite/graphene optical sum rule (Kuzmenko lineage; corroborated by 2020s STEM-EELS conductivity-model work, e.g. Sci. Direct S030439912030022X) | π sum rule saturates ≈ 1 e/atom near 8 eV; σ→σ* transitions ~14–15 eV; response converged by ~50 eV | abstract-level |
| Busse et al., PRL 107, 036101 (2011); Hämäläinen et al., PRB 88, 201406(R) (2013) | Graphene/Ir(111) physisorption height **3.38 Å**, moiré corrugation 0.04–0.06 nm — Ir(111) is the canonical epitaxial graphene substrate | canon anchors |
| Wafer-scale transfer quality 2022–2025: Nat. Commun. 13, 5410 (2022) s41467-022-33135-w; ACS AMI acsami.2c16505 (2022); defect taxonomy, Appl. Surf. Sci. (2025, S0169433225020896) | Damage-free ultra-flat wafer-scale transfer demonstrated (~6 % sheet-R deviation); transferred-film wrinkle coverage ~1.66 % of area; I_D/I_G ≈ 0.08 achievable | gold OA / abstract-level |

No 2020–2026 paper measures graphene ε(iξ) *as such* above ~50 eV (nobody
needs it: by 50 eV the response is f-sum-tail); the sum-rule construction
below covers that range rigorously.

## 3. Graphene ε(iξ): three models, one ceiling

All through the standard thin-slab map (lit. §4a of the Weyl doc):
ε_gr(iξ) = 1 + χ_A(iξ)/t, t = 0.335 nm, with χ_A the areal susceptibility.

- **Model A** — universal σ₀ at all frequencies: χ_A = σ₀/(ε₀ξ). Correct
  below ~3 eV, deliberately generous extrapolation above. **Violates its own
  f-sum ceiling above 70.3 eV** (by ×2.02 at 141 eV) — quoted only to show
  where the hypothesis's premise breaks.
- **Model B (of record)** — KK transform of an explicit Re σ(ω): measured
  universal plateau (≲3 eV), excitonic π→π* peak at 4.6 eV (height 4.61 σ₀,
  pinned to the measured 4–5 σ₀), σ→σ* band at 14 eV, C 1s core at 290 eV;
  oscillator strengths fixed **by construction** to 1/3/2 electrons per C
  atom (pin P2: total = 6 × 18.279 eV exactly; pin P5: high-ξ asymptote
  n₂D e²/ε₀mξ² to 0.6 %).
- **f-sum ceiling** — all valence+core spectral weight moved to ω → 0:
  χ_A ≤ 2W_tot/(πε₀ξ²). No causal passive sheet with carbon's electron
  count can exceed this at any ξ. Model B ≤ ceiling everywhere (pin P4,
  max ratio 0.967).

**Result** (volumetric, slab map; `--eps` table in the artifact):

| ξ [eV] | ε_Ir−1 | ε_grB−1 | ceiling−1 | Ir/grB | Ir/ceiling |
|---|---|---|---|---|---|
| 1.0 | 100.8 | 27.1 | 942.6 | 3.7 | 0.11 |
| 7.6 (band median) | 5.56 | 4.05 | 16.3 | 1.37 | 0.34 |
| 15.0 (narrowest) | 2.18 | 1.69 | 4.19 | 1.29 | 0.52 |
| 31.2 (band p90) | 0.77 | 0.53 | 0.97 | 1.44 | 0.79 |
| **141.0 (VC point)** | **0.0781** | **0.0341** | **0.0474** | **2.29** | **1.65** |

Below ~35 eV the *ceiling* exceeds Ir — but the ceiling is not a material
(it requires carbon's entire 6-electron spectral weight, K-shell included,
moved to zero frequency); Model B, which respects where the weight actually
sits, loses to Ir everywhere. Above ~50 eV even the ceiling drops below Ir:
**Ir simply has more electrons per unit volume than a carbon monolayer has
per slab-map volume.** That closes the VC reopening falsifier for the entire
2D-material class this candidate leads.

## 4. Coupling on the Ir plates

Same-gap TM reflection at the Lifshitz-dominant wavevector k = 1/s
(s = 0.7 nm): a free sheet added *into* the gap does raise r_TM (+7.4 % at
7.6 eV, +22 % at 31.2 eV — the non-retarded sheet identity
ε_s → ε_s + kχ_A, pinned P9), but a slab *replacing* vacuum next to Ir
lowers it (−5.3 % at 7.6 eV): with Ir's bound background ε_b(0) ≈ 76, the
tunneling-verify mechanism ("iridium is hard to short") works in reverse —
anything weaker than Ir near the surface only dilutes it.

The floor is volumetric, so the same-gap gains never survive the period
accounting. The record's own t\* logic makes this a theorem-shaped argument:
t\* is defined by du/dt = 0 — one more nm of Ir exactly pays for the nm of
period it occupies. At the band median a graphene monolayer carries
χ_A = 1.36 nm, which **0.244 nm of Ir supplies**: graphene is ×1.37 weaker
per nm of occupied thickness than the material already there, so any
placement that costs geometry must lose. Measured arms on the record path
(local baseline u₀ = 1.594e7 J/m³; transfer ratios applied to the corrected
12.636-order record):

| arm | u/u₀ | Δ orders | class |
|---|---|---|---|
| P1 slab 0.335 nm each face, gap 0.7 nm | 0.678 | −0.169 | physical |
| P2 sheet at 0.338 nm physisorption height | 0.524 | −0.280 | physical |
| re-optimised Ir core under coat (best t_Ir = 0.1 nm) | 0.734 | −0.134 | physical |
| C1 zero-thickness, zero-standoff sheet | 1.441 | +0.159 | **ceiling** |
| C1b same + f-sum-ceiling ε | 1.926 | +0.285 | **ceiling** |

C1/C1b demand a sheet with zero volume sitting at zero distance while still
counting no period — the Q-34 zero-volume-wall class, physically
self-contradicting. They are conditional ceilings under the 0.5-order bar,
**never to be relayed as headroom** (they were F3-audited: the increase is
the free-sheet r_TM gain with its geometric cost deleted by hand, not a
physics anomaly). Buildable cell (s = t = 5 nm): slab −0.033, physisorbed
sheet −0.115, zero-volume ceiling +0.024 — k = 1/s is ×7 smaller so kχ_A
shrinks with it; the overlayer is even more dominated at buildable scale.

## 5. Why the hypothesis looked plausible and isn't

The queue entry's premise — "massless-Dirac anomalous polarization at
10–100 eV not available in bulk metals" — is Model A: the universal σ₀
plateau extrapolated to all frequencies gives χ_A ∝ 1/ξ, which *would*
overtake any Drude tail (∝ 1/ξ²) at high ξ. But the Dirac cone is an
approximation valid to ~1–3 eV; carbon's f-sum rule caps the integrated
weight, and the real spectral function (measured: plateau + 4.6 eV peak +
14 eV band, saturating ~1 e/atom by 8 eV) hands the high-ξ behaviour the
same 1/ξ² tail as everything else — with 2D-sheet-sized oscillator strength.
Dirac physics is a statement about *where* graphene's small weight sits,
not a source of extra weight. F1-adjacent readings (getting response
without electrons) are excluded by the sum rule itself.

## 6. Feasibility (graded, though moot)

The one part of Q-51 that survives: **fabrication would have been fine.**
Sub-1-nm is not a target for graphene, it's the definition (0.335 nm);
graphene on Ir(111) is *the* canonical epitaxial system (measured
physisorption 3.38 Å, moiré corrugation 0.4–0.6 Å); 2D covalent crystals
have no percolation threshold in the metal-film sense — the Q-31 ladders do
not transfer. What transfers is transfer damage: current wafer-scale
processes reach damage-free ultra-flat films with ~1.66 % wrinkle area
coverage and I_D/I_G ≈ 0.08. Grade: **feasible at the buildable 5 nm cell;
inapplicable at the 0.7 nm floor cell** (the floor cell is already graded
not-buildable — 2.35 ML Ir, sub-percolation — before any coating question;
a 0.335 nm coat in a 0.7 nm gap also halves the vacuum gap, colliding with
the Q-37 granularity ruling). Recorded per the dispatch: defects/folding =
structural cap, not a new principle.

## 7. F1–F4

Static T = 0 equilibrium Casimir throughout; no solver runs, no Docker.
F1: no energy extraction anywhere; the sum-rule ceiling is a *bound*, not a
source. F2: n/a. F3: exercised twice — pin P8 (every physical arm reduces
|u|) and the C1/C1b audit (§4; increase traced to a deleted geometric cost,
graded ceiling-only). F4: no timelines stated. Every number that increases
|E| is labelled ceiling and excluded from relay as headroom.

## 8. Record actions

- Q-51 → DONE (falsifier branch 1 fired); queue edit left uncommitted
  (TASK_QUEUE.md carries concurrent sessions' edits, T1-26 precedent).
- Central 12.64 / buildable 15.24 unchanged; no frozen doc edited.
- VC reopening falsifier "ε(iξ) ≫ Ir above 100 eV": graded NOT FIRED for
  the 2D/graphene class, with the f-sum ceiling as the class-wide argument.
- 2D-materials lever: this closes the strongest 2D candidate on sum-rule
  grounds; any future 2D proposal must first show more areal spectral
  weight per nm than Ir's bulk value in 1–35 eV — the ε-table gives the
  bar to beat.
