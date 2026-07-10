---
tags: [funding, lsi, niac]
type: draft
status: draft
date: 2026-07-10
---

# An open, anchored pipeline for comparing and verifying warp-drive spacetimes
### A research proposal — Limitless Space Institute white-paper format

**Applicant:** Filip ______ (independent researcher, EU/Slovakia) — credentialed
co-author/collaborator to be named (see §5).
**Status:** draft for review. Every quantitative claim below regenerates from a
public repository with pinned solver commits, seeded searches, and JSONL run logs.

---

## 1. Problem

General relativity has admitted "warp-drive" spacetimes since Alcubierre (1994):
geometries that transport a co-moving interior at arbitrary coordinate speed, at
the price of a stress-energy source that violates the null and weak energy
conditions. Three decades of proposals have tried to reduce or remove that
exotic requirement — Natário's zero-expansion (2002) shift, Lentz's soliton
(2021), the Bobrick–Martire shell (2021) — and some claim positive-energy
subluminal transport. Helmerich et al. (2024) then built Warp Factory, the first
open numerical stress-energy solver, re-analyzed these proposals without their
simplifying assumptions, and found energy-condition violations throughout.

That numerical turn exposes the real gap. The field has a **comparison and
verification deficit**, not a shortage of constructions. When every concrete
metric evaluated to date violates the energy conditions, the binary question
("does metric X need exotic matter?") is settled and uninteresting; the
productive questions are comparative and mechanistic — *by how much*, *per unit
of useful transport*, *via which physical ingredient* — and the community lacked
the tooling to ask them uniformly, reproducibly, and with adversarial checks.
Contested positive-energy claims stood unresolved for exactly this reason.

Two quantities set the scale of the research target, and we state them as targets
rather than hide them as obstacles. (i) A **sourcing gap** of roughly 30 orders
of magnitude between laboratory negative-energy densities (Casimir-class,
~10⁻¹³ kg/m³ equivalent) and what metre-scale warp walls would demand. (ii) A
**quantum-inequality (QI) gap**: even granting the required density, Ford–Roman
inequalities forbid sustaining it over metre-scale wall-crossing durations. We
have now quantified the latter on our own optimized configurations — a factor of
~10⁷⁰ at subluminal speed (§3). These gaps *are* the research program; the honest
work is to attack them, and to distinguish configurations that shrink the exotic
requirement from those that merely relocate it.

## 2. Approach

We treat warp-metric families as an **optimization domain wrapped in verification
gates**. The pipeline is open and anchored end to end:

- **Solver.** Warp Factory (Helmerich et al. 2024), pinned commit, ported to run
  under GNU Octave via a small compatibility layer we wrote (no proprietary
  runtime). The Einstein solver itself required no changes.
- **Family search.** Six parameterized covariant-metric families (Alcubierre,
  smoothed-Lentz, warp shell with and without a self-consistent TOV
  pressure/lapse, isolated interior time dilation, Natário), each ≤4 parameters,
  optimized with seeded CMA-ES at a fixed transport spec so the optimizer cannot
  "win" by ceasing to warp.
- **Verification gates.** Every family must reproduce a known result at a stated
  parameter point (analytic Alcubierre density to ~1.4%; stock-metric regression
  anchors, several bit-identical). Verdicts are reported only on a common grid at
  two resolutions, with continuum extrapolation and grid-offset averaging, and a
  declared payload-normalization. A **falsifier discipline** is built in: each
  claim ships with the concrete test that would kill it. The methodology
  self-corrects — a late boundary-clipping audit partially fired one falsifier,
  the magnitude of a headline result was revised the same day rather than
  defended, and that episode is documented as evidence the gates work (§3, §4).
- **Laboratory side (T1).** In parallel, Casimir inverse design in SCUFF-EM,
  where each computed negative-energy density is cross-checked against an exact
  Lifshitz reference, feeding a differentiable JAX surrogate for fast geometry
  optimization with periodic ground-truth re-verification.

## 3. Results achieved (all verifiable in the repository)

- **S1 — pipeline complete.** >1,500 Einstein-solver evaluations, **zero
  failures**, on a 2-core / 3.7 GB commodity machine; the full study reproduces
  in about two days.
- **Measure dependence (C2).** Family rankings **invert** between a raw-violation
  measure and a payload-normalized ("utility": violation per m³ of co-moving
  cargo) measure in **4 of 5** cross-family comparisons (the fifth, Natário,
  loses under both). The comparative claim "metric A needs less exotic matter
  than metric B" is ill-posed until a normalization is declared. We adopt the
  utility measure for transport verdicts because a bubble that carries no payload
  is not a transport solution however "clean" its walls — cargo-normalized
  violation is the mission-relevant quantity.
- **Optimized-Lentz result (C3), honestly qualified.** Under the utility measure,
  a smoothed, transversely stretched variant of the Lentz soliton scores below
  the stock template (0.02607 vs 0.04118, ~1.6× per m³ of payload) on the
  reference domain, surviving seed convergence (5/5 seeds), two-resolution
  common-grid comparison, live time derivatives, a 4× velocity range, and
  grid-offset-averaged continuum extrapolation. A late boundary-clipping audit
  qualifies the magnitude: on an unclipped larger domain the **verdict direction
  survives** while the margin narrows to **+0.001 to +0.002 at the finest unclipped resolutions (continuum interval consistent with zero)**, with the rigorous
  unclipped refinement currently in progress. This is a statement about
  discretized metrics under a declared measure, not a continuum claim about
  Lentz's construction, and explicitly not a reduced-exotic-matter claim under
  the raw measure.
- **Bobrick–Martire mechanism decomposition (C4).** Isolating the ingredients
  across three families: a self-consistent TOV mass/pressure structure
  **monotonically reduces** NEC violation (−47% as shell mass runs 1e25→2e27 kg);
  bare shell mass without pressure makes it **worse**; interior time dilation in
  isolation is **convex with its minimum exactly at the unmodified point** — it
  strictly hurts. The BM intuition (ordinary matter structure reduces the exotic
  requirement) is supported; the popular "interior time dilation does the work"
  reading is falsified.
- **QI quantification at subluminal speed (C5).** Applying the Ford–Roman bound
  in the Pfenning–Ford manner to our two leading optima at v = 0.1c: both are
  forbidden as macroscopic semiclassical field configurations by **~10⁷⁰–10⁷³**
  (QI-compliant walls would be ~10⁻¹⁸ m against our metre scale). The penalty is
  **duration-dominated (τ⁴)**: thick, gentle walls — favored by peak-violation
  minimization — are *more* forbidden, so QI compliance and violation-score
  optimization pull in opposite directions. This is the expected Pfenning–Ford
  conclusion, quantified on optimized subluminal metrics for the first time, and
  it defines the objective the next search iteration must adopt.
- **Upstream contributions.** An Octave compatibility layer for Warp Factory and
  a bug report for its ModifiedTime constructor — returned to the community's own
  tool.
- **Laboratory side (T1).** A validated Casimir sweep (20 rows, every point vs
  exact Lifshitz/analytic references, **median 2.7%** agreement) and a JAX
  surrogate at ~1% interpolation error, with corrugated-plate and sphere–plate
  sweeps scaffolded.

## 4. Proposed two-year plan (research deliverables — no vehicle promises)

Milestones are solver capabilities, searches, bounds, and publications. No claim
of a working drive is made or implied.

**Year 1 — metric-side rigor and mechanism.**
1. Complete the **unclipped-domain** verification chain (re-search + offset +
   continuum) to settle the optimized-Lentz margin at continuum resolution.
2. Implement a **QI-weighted objective** that prices wall-crossing duration —
   the binding constraint identified in §3 — and re-run the searches.
3. **TOV compactness-limit search**: push the mass/pressure mechanism toward
   2GM/rc² → 1, where the −47% trend was still monotonic at the search bound.
4. **Equation-of-state parameterization** of shell profiles, replacing kinematic
   knobs, to search the physically load-bearing direction directly.
5. First preprint(s) submitted (gr-qc).

**Year 2 — laboratory side and positive-energy search.**
6. Drive the T1 differentiable surrogate to an **S2 attempt**: beat a published
   negative-energy figure for a manufacturable geometry by ≥1%, via
   corrugated/sphere–plate sweeps and adjoint optimization, every optimum
   re-verified in SCUFF-EM.
7. A **positive-energy-configuration search** informed by the TOV finding —
   targeting configurations that genuinely reduce, and ultimately eliminate, the
   exotic requirement (where QIs then constrain nothing).
8. Second publication.

**Budget sketch (single line, no invented figures):** modest — commodity/cloud
compute, part-time PI effort, and support for one credentialed collaborator; the
entire study to date ran on a two-core machine.

## 5. Team and partnering

Current status, stated plainly: an independent EU-based researcher operating an
AI-assisted but fully provenance-logged pipeline — pinned solver commits, seeded
searches, run-ID-traceable numbers, and a regression suite in which each family's
anchor is a permanent gate. Every result in §3 is reproducible from the public
repository on commodity hardware.

We are explicitly seeking **co-authorship and collaboration**, most naturally
with the Warp Factory / applied-GR group and the authors of the proposals we
analyze (Helmerich, Bobrick, Lentz orbit); the upstream contributions in §3 are
the first step of that outreach. LSI's international scope and physicist reviewer
base fit the project as it stands.

**NIAC (conditional).** A NIAC proposal is viable **only** with a US-affiliated
partner institution, since NIAC requires a US-affiliated principal investigator
and the applicant is Slovak. We therefore treat NIAC as a secondary route
contingent on a US collaboration materializing, and pursue LSI and EU/ESA
instruments as the primary and parallel tracks.

---

*Firewall note (project policy): this proposal makes no vehicle promise and no
"warp drive by year X" claim. Negative energy is real (Casimir, squeezed vacuum)
but capped by quantum inequalities; a run reporting QI violation is treated as a
bug, not a discovery. The deliverables above are research artifacts.*

## References

M. Alcubierre, *Class. Quantum Grav.* **11**, L73 (1994). ·
J. Natário, *Class. Quantum Grav.* **19**, 1157 (2002). ·
E. W. Lentz, *Class. Quantum Grav.* **38**, 075015 (2021). ·
A. Bobrick & G. Martire, *Class. Quantum Grav.* **38**, 105009 (2021). ·
C. Helmerich et al., *Class. Quantum Grav.* **41**, 095009 (2024), arXiv:2404.03095. ·
M. J. Pfenning & L. H. Ford, *Class. Quantum Grav.* **14**, 1743 (1997), gr-qc/9702026. ·
L. H. Ford & T. A. Roman, *Phys. Rev. D* **51**, 4277 (1995), gr-qc/9410043.
