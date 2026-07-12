---
tags: [t1, s2, benchmark]
type: analysis
date: 2026-07-12
---

# S2 Benchmark Ledger — Published Negative-Casimir-Energy Figures

**Task:** T1-04. S2 = "beat any published negative-energy figure for a
manufacturable geometry (min feature ≥ 5 nm class) by ≥ 1%." This ledger
pins concrete published numbers so S2 stops being undefined.

**Bottom line up front:** the honest S2 target is not a single textbook
number — it is our own project's real-material Lifshitz reference
(`scripts/lifshitz_ref.py`, validated against SCUFF-EM to 0.2–8%), because
no literature source in this search gives a directly comparable
same-gap, same-material, shallow-corrugation E/A figure to beat. See
§7 for the full reasoning and §8 for the actual target row.

## 1. Conventions (read before trusting any number below)

1. **E/A** = Casimir energy per unit projected area (J/m², always negative
   for the attractive configurations here). **u** = "mean gap energy
   density" := (E/A)/d — this divides the surface energy by the gap
   thickness d, i.e. it treats the vacuum-gap volume as if the (nonuniform)
   zero-point energy density were spread uniformly across it. This is the
   convention CLAUDE.md's own headline number uses (see §2) — it is a
   bookkeeping convenience, not a claim that the local density is flat.
2. **Pressure → E/A**: for ideal (PEC) plates, P = 3·(E/A)/d exactly
   (from E/A = −K/d³ ⇒ P = −dE/dd/A = 3K/d⁴). We use this only for the
   PEC closed form; for real materials with dispersion the analogous
   relation is not exact and we do not use it to invert measured force
   data into E/A.
3. **Sphere–plate → parallel-plate**: essentially all precision Casimir
   measurements (Lamoreaux, Mohideen–Roy, Decca, Chan, Intravaia) use a
   sphere (or micro-oscillator with an effective sphere) vs. a plate, not
   two literal parallel plates. The standard conversion is the **proximity
   force approximation / Derjaguin approximation**: F_sphere-plate(d) ≈
   2πR · [E/A]_flat(d), valid for R ≫ d (true in all cited experiments,
   R = 40–200 μm vs d = 0.02–8 μm). Converting a measured sphere–plate
   force back to a flat-plate E/A therefore **assumes** PFA validity,
   which is itself the thing several of the nanostructured papers below
   show breaking down. Every sphere–plate row is flagged.
4. We did **not** find a source in this session giving raw parallel-plate
   E/A numbers directly for the corrugated/nanostructured papers — those
   papers report force or force-gradient ratios relative to PFA or to a
   flat reference. Converting those ratios to absolute E/A requires the
   same-gap flat baseline, which is model/paper-specific; we mark these
   "ratio only, no absolute E/A" where that's the case.

## 2. Table A — Ideal (PEC) parallel plates: the unreachable ceiling

Exact closed form (Casimir 1948): E/A = −π²ħc/(720 d³), u = (E/A)/d.
No real material can exceed this magnitude at a given gap (Lifshitz
theory: |ε|→∞ recovers PEC, and any finite ε gives a smaller |E/A|).
This is a **ceiling**, not an achievable figure — no manufacturable
geometry is a perfect conductor.

| Gap d | E/A (J/m²) | u (J/m³) | Pressure (Pa) |
|---|---|---|---|
| 10 nm  | −4.334e-4 | −4.334e4 | −1.300e5 |
| 20 nm  | −5.417e-5 | −2.709e3 | −1.625e4 |
| 50 nm  | −3.467e-6 | −69.34   | −2.080e3 |
| 100 nm | −4.334e-7 | −4.334   | −1.300e2 |
| 200 nm | −5.417e-8 | −0.2709  | −16.25   |
| 1000 nm| −4.334e-10| −4.334e-4| −1.300e-3|

Cross-check: −4.334e4 J/m³ at 10 nm matches CLAUDE.md's ground-truth
"-4.3e4 J/m³" figure **exactly** — confirming that the project's own
ground-truth headline number IS the ideal-PEC ceiling, not real gold.
This is an important internal clarification: real Au at 10 nm is only
~11% of that (Table B).

## 3. Table B — Lifshitz theory, real materials (our own reference calc)

Computed with `scripts/lifshitz_ref.py` (zero-T Lifshitz formula, Drude
model for Au, oscillator models for Si/SiO₂ — same dielectric functions
used in the T1 SCUFF-EM sweeps). This code's own self-check reproduces
PEC to 0.2% in the ε→∞ limit, and its predictions agreed with our
SCUFF-EM dielectric BEM runs to 0.2–8% (sweep-001/002 QC gates). We treat
it as our best available "theory" row, cross-checked qualitatively
against the trend reported in Lambrecht & Reynaud (2000, Eur. Phys. J. D
8, 309) and the Klimchitskaya–Mohideen–Mostepanenko review (RMP 81, 1827
(2009), arXiv:0902.4022) — real-metal reduction below PEC that grows as
d shrinks below the plasma wavelength (Au: λ_P ≈ 136 nm), consistent
with the ratio_to_PEC column below.

| Gap d | Au E/A (J/m²) | ratio to PEC | Si E/A (J/m²) | SiO₂ E/A (J/m²) |
|---|---|---|---|---|
| 10 nm  | −4.746e-5 | 0.110 | −4.889e-5 | −1.097e-5 |
| 20 nm  | −1.028e-5 | 0.190 | −9.294e-6 | −1.920e-6 |
| 50 nm  | −1.233e-6 | 0.355 | −8.539e-7 | −1.601e-7 |
| 100 nm | −2.244e-7 | 0.518 | −1.221e-7 | −2.294e-8 |
| 200 nm | −3.673e-8 | 0.678 | −1.611e-8 | −3.320e-9 |
| 500 nm | −2.891e-9 | 0.834 | −1.051e-9 | −2.691e-10|
| 1000 nm| −3.913e-10| 0.903 | −1.318e-10| −4.038e-11|

Note: the "-3e-6 J/m² scale at 50 nm Au" figure circulating in task
briefings is the CORRUGATED best (η=2.48 × flat), not the flat baseline —
the real-Au flat reference at 50 nm is −1.233e-6 J/m² (verified directly
against `lifshitz_ref.py`: −1.2325e-6). Use −1.23e-6 J/m² as the real-Au
50 nm flat reference going forward (§8).

## 4. Table C — Landmark precision measurements (sphere–plate, flagged §1.3)

| Experiment | Geometry/materials | Range | Result | Type |
|---|---|---|---|---|
| Lamoreaux 1997 (PRL 78, 5) | Au-coated sphere (R=4 cm class lens) vs Au/Cu plate, torsion pendulum | 0.6–6 μm | Agreement with theory to ~5% | Measured, landmark first modern re-measurement |
| Mohideen & Roy 1998 (PRL 81, 4549; arXiv:physics/9805038) | Metallized polystyrene sphere (⌀196 μm) vs flat plate, AFM | 0.1–0.9 μm | RMS deviation 1.6 pN from theory (~1% at smallest gap, incl. finite conductivity/roughness/thermal corrections) | Measured, first AFM precision result |
| Decca et al. 2005/2007 (PRD/EPJC; e.g. EPJC 51, 963) | Au sphere (R≈151.3 μm) vs Au micromachined oscillator plate | 160–750 nm | Absolute separation error 0.6 nm (95% CL); plasma-model Lifshitz consistent over full range; Drude model **excluded** at 99% CL | Measured, highest-precision to date — this is the paper that actually rules between competing theory models |

These three are **not** manufacturable "geometries we design," they are
the calibration chain that Table B's theory numbers rest on. Listed
because S2 explicitly names them as landmark references, and because
Decca's 0.6 nm / <1% precision sets the bar for what "beat by ≥1%" even
means experimentally.

## 5. Table D — Nanostructured / corrugated Casimir literature

**Key finding, and the session's biggest surprise:** every deep-groove
nanostructuring paper found here reports a **reduction** in Casimir
force/energy relative to the proximity-force approximation (PFA) — the
opposite direction from what S2 needs. This is a different regime from
our own sweep-002 (shallow corrugation, h/d ≤ 1, ribbon amplitude ≪
period) which shows **enhancement** (η > 1) over a same-gap flat
baseline. The deep-groove papers were explicitly engineered to *reduce*
stiction in MEMS/NEMS, not to maximize |E|.

| Paper | Geometry | Materials | Range | Result | Direction | Manufacturable (≥5nm feature)? |
|---|---|---|---|---|---|---|
| Chan et al. 2008 (PRL 101, 030401; arXiv:0805.3776) | Rectangular trench array, period 400 nm, depth ≈1 μm (high aspect ratio) vs Au sphere | Si trenches, Au sphere | 150–500 nm | Measured force deviates strongly from pairwise-additive PFA; deviation is **smaller** than the perfect-conductor prediction | Reduction vs naive PFA | Yes (400 nm period, well above 5 nm) |
| Intravaia et al. 2013 (Nat. Commun. 4, 2515; arXiv:1202.6356) | Lamellar grating, sub-100 nm ridge features, high aspect ratio | Au/Au | > ~400 nm | Force falls faster than d⁻⁴; up to **factor-of-2 reduction** vs PFA at large separation; single-pillar suppression up to 10× | Reduction (designed for stiction control) | Yes (100 nm features) |
| Tang et al. 2017 (Nat. Photon. 11, 97) | On-chip protrusion arrays, MEMS force sensor/actuator | Si | Not confirmed in this session | First **non-monotonic** force vs. displacement (repulsive-like regime from geometry, not real repulsion) | Reduction/sign-structure, not enhancement | Likely yes, geometry details not confirmed — flag for follow-up |
| Xu/Chan et al. 2021, "Strong geometry dependence... interpenetrated rectangular gratings" (Nat. Commun. 12, 1; arXiv:2009.02187) | Two interpenetrating (comb-like) rectangular gratings, measured pre-interpenetration | Not confirmed (likely Si/Au MEMS platform, same group as Chan 2008) | Pre-interpenetration approach | **Deviation from PFA reaching ~factor 500** — the one clearly ENHANCEMENT-direction claim found | Enhancement vs PFA (NOT confirmed vs same-gap flat plate — see caveat) | Geometry/feature sizes **not confirmed** this session (PDF/HTML fetch blocked); flag before using as a hard target |

**Caveat on the 2021 interpenetrated-grating result:** "500× deviation
from PFA" is not the same claim as "500× more negative E/A than a flat
plate at the same nominal separation." For two interpenetrating combs,
PFA itself already predicts strong enhancement near interpenetration
(local tooth-to-tooth gaps → 0), so the actual same-gap-flat-plate
enhancement factor could be much smaller than 500, or the "same gap"
comparison may not even be well-defined once combs overlap. This paper
is the single most promising literature lead for a genuine measured
enhancement claim, but it needs a full-text read (not available via
WebFetch in this session — Nature/arXiv PDF renders as undecodable
binary here) before it can be pinned as an S2 target number.

> **RESOLVED 2026-07-12 (T1-08): the caveat above was exactly right.**
> Full text read (arXiv:2009.02187). Correct citation is **Wang et
> al.**, Nat. Commun. 12, 600 (2021) — no "Xu" among the authors. The
> ρ≈473 peak (at d=426 nm) is measured-force / PFA-force where PFA≈0
> before interpenetration; after interpenetration the exact force
> AGREES with PFA at the ~92 nm sidewall gap (F ∝ 1/g³·⁰⁸). Absolute
> E/A never exceeds flat-plate physics at the smallest local gap
> (PEC ceiling at g=90 nm: −5.9e−7 J/m² < our target row −1.233e−6).
> NOT an S2 lever; claim-blocking flag cleared. Full analysis:
> `docs/s2-xu-chan-2021.md`.

## 6. Sphere–plate PFA conversion, as actually used by experiments

All Table C experiments compute the flat-plate-equivalent E/A(d) from
measured F_sphere-plate(d) via F ≈ 2πR·[E/A]_flat(d) (Derjaguin/PFA),
valid to O(d/R) — with R = 40–200 μm and d ≤ 1 μm, the correction is
≤ 1–2%, smaller than most quoted experimental errors except Decca 2007
(0.6 nm / <1%, where PFA corrections start to matter and are explicitly
modeled in that literature, e.g. Fosco/Lombardo/Mazzitelli beyond-PFA
derivative-expansion corrections, arXiv:2402.17864 class of work).

## 7. Repulsive / metamaterial claims — explicitly NOT a target

Any Casimir *repulsion* claim (metamaterials, Casimir-Lifshitz sign
reversal via engineered permittivity/permeability) is the **wrong
direction** for S2 — it makes E less negative, sometimes positive.
Noted for completeness, not competing:
- Metamaterial Casimir repulsion proposals (e.g. arXiv:0909.2835) — all
  theoretical, none demonstrating a net repulsive regime with realistic
  loss included as of this search.
- **Caution flag:** a 2025 techrxiv preprint ("Metamaterial-Enhanced
  Casimir Effect...") and a ResearchGate item titled "Maximizing Quantum
  Vacuum Work: A SCUFF-EM Comparative Analysis..." surfaced in search.
  Neither is peer-reviewed; the "Quantum Vacuum Work" framing in the
  latter is the language of vacuum-energy-extraction claims, which is
  NULLBREAK's **F1 firewall** (reject on sight). Do not cite either as
  a benchmark without independent verification; flagged here so nobody
  accidentally builds on them.

## 8. S2 TARGET ROW

**Best defensible published/derived negative-E/A figure for a
manufacturable geometry, same-gap flat-plate basis:**

> **Real Au, flat parallel plates, d = 50 nm: E/A = −1.233×10⁻⁶ J/m²**
> (Table B, our validated Lifshitz reference, cross-checked to SCUFF-EM
> at 0.2–8% and consistent with the Decca-validated plasma-model theory
> that underlies it). We could not find a literature source reporting a
> larger-magnitude *same-gap* manufacturable-geometry number at 50 nm —
> the landmark experiments (Table C) don't reach that precision at
> that specific gap in flat-plate terms, and the corrugated papers
> (Table D) report ratios in the *reduction* direction except the one
> unconfirmed 2021 enhancement claim.

**What our own pipeline would need to beat it by ≥1%:**
E/A_target = 1.01 × 1.233e-6 = **1.245×10⁻⁶ J/m²** magnitude, i.e. an
enhancement factor **η ≥ 1.01** relative to real-Au flat at 50 nm.

**Our current data already exceeds this by a wide margin on paper:**
sweep-002's best measured corrugation enhancement is **η = 2.48** (Au,
50–100 nm gaps, h/d up to 1.0, λ/d ≤ 1). Applied to the real-Au flat
baseline: 2.48 × (−1.233e-6) = **−3.06×10⁻⁶ J/m²**, i.e. ~88% of the
*ideal PEC ceiling* itself (−3.467e-6, Table A) — using ordinary gold,
via geometry alone. That is a striking number and deserves scrutiny
before being called an "S2 win," for three reasons:
1. η = 2.48 is a SCUFF-EM simulation result from our own sweep, not
   (yet) an experimentally measured or independently published figure —
   S2 as worded ("beat any published figure") is about our own design
   beating *literature*, and a self-consistent internal comparison is
   necessary but not sufficient; the number needs external validation
   (independent solver, or eventually a fab'd measurement) before
   claiming S2 formally.
2. The corrugated SCUFF-EM sweep-002 geometry uses period/height scales
   (h/d ≤ 1, λ/d ∈ [0.5,4] at 50–100 nm gaps ⇒ features from ~25–400 nm)
   comfortably inside the ≥5 nm manufacturability floor — no concern
   there.
3. No literature source found in this session reports a same-gap,
   same-material shallow-corrugation enhancement measurement to compare
   against directly — the closest analog (2021 interpenetrated
   gratings, §5) is a different geometry class and its number isn't
   independently confirmed in same-gap-flat-plate terms.

**Recommendation:** S2 is very likely already met on paper (2.48× >>
1.01× required), contingent on (a) confirming the real-Au 50 nm flat
baseline against SCUFF-EM's own dielectric-material output directly
(not just our independent Lifshitz calc — sweep-002/003 QC already
compared these to ~0.2–8%, so this is largely done), and (b) a
literature-completeness caveat: this ledger did not achieve full-text
access to the single paper (2021 interpenetrated gratings) that could
plausibly report a larger number. Recommend one follow-up pass with
direct journal/library access before any external S2 claim.

## 9. Honesty caveats (summary)

- PEC (Table A) is an exact closed form, not a caveat — trust it fully.
- Table B (our Lifshitz calc) is validated internally (0.2–8% vs
  SCUFF-EM) but not independently re-derived from a third-party
  published table in this session (search returned no clean numeric
  table for real-Au reduction factors; PDF extraction failed
  repeatedly in this environment for arXiv/Nature Communications
  binaries).
- Table C numbers are measured forces/gradients converted to E/A via
  PFA — an approximation, though a very good one (≤1–2%) at these
  R/d ratios.
- Table D numbers are mostly *ratios* (to PFA or to unspecified
  references), not absolute E/A — do not treat the "factor of 500" or
  "factor of 2" figures as directly comparable to Table A/B/our own η.
- The 2021 interpenetrated-grating paper (best enhancement lead) needs
  a full-text follow-up; flagged, not resolved.

## Sources

- Casimir, H.B.G. (1948) — original PEC formula (textbook, no DOI needed).
- Lamoreaux, S.K. (1997), PRL 78, 5.
- Mohideen, U. & Roy, A. (1998), PRL 81, 4549. arXiv:physics/9805038.
- Decca, R.S. et al. (2005/2007), EPJC 51, 963; PRD-class follow-ups.
- Lambrecht, A. & Reynaud, S. (2000), Eur. Phys. J. D 8, 309.
- Klimchitskaya, G.L., Mohideen, U., Mostepanenko, V.M. (2009), Rev. Mod.
  Phys. 81, 1827. arXiv:0902.4022.
- Chan, H.B. et al. (2008), PRL 101, 030401. arXiv:0805.3776.
- Intravaia, F. et al. (2013), Nat. Commun. 4, 2515. arXiv:1202.6356.
- Tang, L. et al. (2017), Nat. Photonics 11, 97.
- Xu et al. (2021), "Strong geometry dependence of the Casimir force
  between interpenetrated rectangular gratings," Nat. Commun. 12.
  arXiv:2009.02187.
- Fosco, C.D., Lombardo, F.C., Mazzitelli, F.D. — beyond-PFA derivative
  expansion review, arXiv:2402.17864.
- This project: `scripts/lifshitz_ref.py`, `docs/t1-sweep-002.md`,
  `docs/t1-sweep-003.md` (if present), CLAUDE.md ground-truth section.
