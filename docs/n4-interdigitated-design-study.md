---
tags: [t1, casimir, n4, q-34, bound, design-study]
type: design-study
date: 2026-08-26
task: Q-34 (N4 §2b interdigitated topology — price the formal void)
script: scripts/t1_interdigitated_ceiling.py (--check 6 pins PASS, ~4 s)
artifacts: data/artifacts/q34/interdigitated_ceiling.json
status: delivered — formal void CLOSED per the Q-34 decision rule
---

# N4 interdigitated design study: the 3-D interlocking void is priced and CLOSED

**TL;DR.** The N4 §2b sliver — a 3-D interlocking Ir/vacuum topology that
escapes the envelope corollary's separating-plane premise — is priced with a
worst-case Lifshitz ceiling built from three generosity-stacked factors
(facing-pair packing × bulk-opaque per-facet energy × beyond-planar
allowance), computed on the exact N8 record path (SRM + worst-variant
tunneling, record reproduced to 1.9e-7).

| ceiling variant | u [J/m³] | orders below ship | vs N8 floor |
|---|---|---|---|
| N8 planar floor (record) | 1.4559e7 | 12.636 | — |
| **realizable interlocking ceiling** | 1.674e7 | 12.575 | **+0.061** |
| 3-ML walls *granted bulk opacity* | 2.198e7 | 12.457 | +0.179 |
| zero-volume walls granted bulk opacity (self-contradictory) | 4.287e7 | 12.167 | +0.469 |
| same, uncorrected local Lifshitz (convention-mismatched) | 4.563e7 | 12.140 | +0.496 |
| sensitivity: allowance doubled to ×2.0 | 2.912e7 | 12.335 | +0.301 |

**No variant reaches the +0.5-order escalation bar — including the
doubly-unphysical idealizations. The realizable ceiling is +0.061 orders
(< 0.3), and the floor-scale cell is unmeshable on any hardware we could
fund (§5). Per the Q-34 decision rule (both closure branches fire), the
formal void is marked CLOSED.** No container run, no funding escalation.

## 0. Brief corrections on the record (verify-briefs)

1. The dispatch cites "N4 report §7 upside estimate." The N4 report
   (`theorist/2026-08-06-three-body.md`) ends at §6; **no §7 exists and no
   upside estimate for the §2b sliver exists anywhere in the repo** — the
   lever roadmap §4(b) explicitly recorded it "no test recommended" without
   a number, and the 2026-08-22 audit lists it as an open sliver, also
   without a number. This study supplies the missing estimate.
2. The dispatch's grading (">13.2 orders … ≤13.0") uses the VC's
   bigger-is-better score direction. Translated to the record's convention
   (orders **below** the 700 kg/m³ target, smaller = deeper): escalate iff
   the ceiling is ≥ 0.5 orders *deeper* than the N8 floor (u ≥ 4.60e7 J/m³,
   i.e. ≤ 12.14 orders below ship); closed iff ≤ +0.3 (queue-entry text).
   All numbers below are quoted in the record's convention.

## 1. What is actually open

N4 §2's grouping argument tiles the envelope-corollary ceiling per gap for
every **planar-separable** arrangement: split at any vacuum plane whose two
sides each confine one body's material to a half-space. §2b records the one
escape: a genuinely interdigitated 3-D arrangement where **no such plane
exists** (A's fingers threaded between B's). The escape is geometric — the
corollary's *premise* fails, not its physics — and it is the lever roadmap
§9 falsifier: "a meshable realization … would re-open the only formal void
in the static bound structure." Q-34 asks what that void could be worth.

## 2. Candidate geometries

* **(a) Alternating offset layers (brick-wall slats)** — *not in the void.*
  Every inter-layer vacuum plane separates the material into two half-space
  groups, so the N4 §2 grouping theorem applies verbatim; this candidate
  needs no study. (The dispatch suggested it; recorded here so nobody
  re-proposes it.)
* **(b) 2-D interdigitated comb** — A-fingers down, B-fingers up, width w,
  gap s, overlap height h. In the overlap region no separating plane
  exists. Facing-pair area density Σ = 1/(w+s).
* **(c) 3-D checkerboard pin lattice** (this study's representative) —
  square lattice of pitch w+s, A-pins on odd sites from above, B-pins on
  even sites from below. Fully 3-D interlock; 4 half sidewall pairs per
  cell ⇒ Σ = 2w/(w+s)², maximized at w = s: Σ = 1/(2s).
* **(d) Dendritic / bicontinuous (gyroid-class)** — Ir sheet of thickness t
  riding a triply-periodic surface, two vacuum labyrinths ≥ s wide. Along
  any surface normal the structure is locally periodic with period ≥ s+t;
  the stereology bound of §3.1 applies unchanged.
* **(e) Corner-phase optimization** — corners and edges are where
  beyond-PFA physics lives; priced inside the X_beyond allowance (§3.3),
  not as a separate geometry (a corner adds localized binding but consumes
  min-feature-violating volume; our own sweep data measures the net effect).

## 3. The worst-case ceiling: u ≤ Σ_pair · |E_pair^max(s)| · X_beyond

Not a theorem — a generosity ledger. Each factor is granted at a supremum
the geometry cannot actually reach, so the product is a defensible ceiling
on the class while the formal void stays formally open.

### 3.1 Packing: Σ_pair ≤ 1/(s + t_wall)

Along any line probe, chords alternate vacuum (≥ s across, by the gap
floor) and wall (≥ t_wall across); one facing pair per s + t_wall of
traversal, so the facing-pair area per volume is bounded by 1/(s+t_wall)
(stereology; exact for slab-like local structure, corners charged in §3.3).
The **planar stack saturates it**; every interlocking candidate comes out
at or below it — pin lattice optimum 1/(2s) = 0.714/nm vs planar
1/(s+t*) = 0.820/nm at the record point (pin P5). The key structural fact:
**interlocking walls are lateral features, films are vertical ones** — a
planar film can be t* = 0.52 nm thin while a self-supporting finger cannot,
so interdigitation *loses* packing at every buildable scale. Worst case
grants t_wall → 0 anyway (formal rows of §4).

### 3.2 Per-facet energy: |E_pair^max(s)| = bulk-Ir pair on the record path

Each unit of facing-pair area at gap s is granted the **bulk-Ir** pair
energy with the record's own corrections charged identically (SRM
reflection-plane recession + N3b worst-variant tunneling junction filling
the gap): E_bulk_corr(0.7 nm) = **2.6094e-2 J/m²** (variant
cond_mid/au_anchor; local uncorrected 2.7775e-2). A real wall of thickness
t is translucent — φ_film(t*) = 0.6808 on the same path (pins P4/P6: a
film never exceeds bulk at any t) — so granting bulk opacity to thin walls
is a strict gift. s ≥ 0.7 nm throughout: the granularity + jump-to-contact
floor is a property of two Ir surfaces at close approach, not of the
arrangement, and compliant interlocked fingers make adhesion collapse
*worse* (2γ_Ir ≈ 5.2–6.2 J/m², N8; a cantilevered 3-ML finger at 0.7 nm
has no restoring stiffness against snap-in — the realizable gap floor for
this topology is plausibly *above* 0.7 nm; not charged).

### 3.3 Beyond-planar allowance: X_beyond = 1.15 (sensitivity ×2.0)

Everything non-planar-additive, priced from measurement, not assumption:
our own SCUFF data measures beyond-PFA excess of **+7–14%** (λ/d ≤ 0.5,
h/d = 1.0, sweep-002/005) and the sphere–plate anchor **+12.4%** vs PFA;
the N4-measured irreducible three-body term is ≤ **+0.11%** on its only
attractive branch and 5–8% *against* binding (screening) everywhere else.
×1.15 covers the measured envelope with margin; the ×2.0 sensitivity row
would require a corner/topology enhancement 14× anything measured, at a
gap regime (non-retarded, s⁻² local law per M-03 forensics) with *less*
room for geometric interference than the measured 25–100 nm rows, not more.

## 4. Numbers

(Table in TL;DR; artifact `data/artifacts/q34/interdigitated_ceiling.json`;
orders_below = log10(700·c²/u), N8 convention.)

Readings:

* **Realizable ceiling = the planar optimum × X_beyond.** Once walls are
  priced with their own translucency, sup_t [Σ(s,t)·|E_wall(t)|] *is* the
  planar u(s,t*) — the interlocking topology adds nothing but the
  beyond-planar allowance: **+0.061 orders**. The void's entire worth is
  the non-additivity allowance on the geometry we already have.
* **The formal cap of the class is +0.469 orders** (zero-volume walls
  granted bulk opacity — mutually contradictory requirements: opacity needs
  thickness; the measured φ_film says a 2.35-ML wall pays ×0.68). Even
  this, and even its convention-mismatched local variant (+0.496), sits
  under the +0.5 escalation bar — by margin in the realizable case, by
  luck in the unphysical ones; the decision does not ride on the latter.
* **Fab scale: interdigitation is dominated, not merely capped.** With the
  5 nm lateral rule the interlocking ceiling is 4.73e4 J/m³ (s = w = 5 nm)
  vs the planar buildable 3.615e4 — a ×1.31 paper edge that (i) is inside
  the allowance granted, (ii) evaporates against planar stacks with thin
  films (t* ≪ 5 nm vertical), and (iii) buys 0.12 orders where the mission
  gap is 15. No funding case exists at any scale.

## 5. Meshability (the second closure branch)

A floor-scale representative cell (pin lattice, pitch 2.8 nm, overlap
~3 nm, 0.7 nm gaps) against the repo's measured SCUFF costs:

* **Panels.** A 2.5-D corrugated cell at ny16 measured **936 panels**
  (T1-26); a fully 3-D pin cell structures *both* lateral axes → ~×ny ≈
  **15k panels** at the same linear resolution. LU memory 16 B·N² ≈
  **3.6 GB = the whole box**; LU time O(N³) ≈ 4000× a corrugated-row
  factorization (itself hours). With 2-D BZ integration at CC-11…13
  (121–169 k-points, the Q-19/Q-33 requirement — the cell is
  non-separable, no 1-D reduction) × GL-8…32 ξ nodes, the row costs
  **O(10³–10⁴) container-hours** vs the M-03 budget of one ≤9 h slice.
* **Corners.** The cell is all corners (8 vertical edges + 4 tip edges per
  pin); T1-24 already recorded corner pathology at ny16 and ruled ny32
  INFEASIBLE for the much milder 2.5-D corrugation.
* **No rescale rescue.** The PEC scale-invariance trick (R1) is
  unavailable: Ir is dispersive, so a 0.7 nm dielectric cell must be
  meshed literally at sub-nm element sizes.

Verdict: **unmeshable** on this box and marginal at ×100 hardware —
confirming N4 §2b's "no meshable SCUFF row reaches it" with numbers.

## 6. Verdict per the Q-34 decision rule

* Worst-case realizable prediction **+0.061 orders < 0.3** → close.
* Meshability **fails** → close.
* Escalation branch (> 0.5 orders) not reached by any variant, including
  the self-contradictory idealizations.

**The N4 §2b formal void is marked CLOSED at design-study level.** The
lever-roadmap §9 falsifier stays on the books as written (frozen doc, not
edited): an actually *meshable realization* with a *measured* beating of
the stereology bound would re-open it — this study says no such realization
exists within the measured physics and the fundable instrument. The static
bound structure now has **zero** unpriced voids.

## 7. Caveats

1. **This is a priced ceiling, not a theorem.** §3.1 is stereological
   (exact for slab-like local structure), §3.2 grants per-facet bulk
   pairing without a proof that non-separable facets cannot exceed it —
   that excess is exactly what X_beyond charges, at 14× margin over
   anything measured. What would genuinely re-open the void: a measured
   beyond-PFA excess > ×2 at sub-nm gaps, or a topology with facing-pair
   packing beating 1/(s+t) — none is known to exist.
2. All absolute numbers are model-of-record Ir (audit-grade ε(iξ), ±0.13
   orders source band per M-03 forensics); the *ratios* vs N8 that carry
   the verdict share the model and are insensitive to it.
3. φ_film(t*) = 0.6808 here is the corrected-path film/bulk stack ratio —
   numerically near, but not the same observable as, M-03's gap-differenced
   φ_TMM = 0.6768; do not conflate them in relays.
4. The 0.7 nm gap floor is *granted* to the topology; mechanically it is
   optimistic for cantilevered fingers (§3.2). One-sided in our favor.

## 8. Repro

```
python scripts/t1_interdigitated_ceiling.py --check        # 6 pins, ~4 s
python scripts/t1_interdigitated_ceiling.py --all --json   # table + artifact
```

F1–F4 clean: static T = 0 Casimir; every number is an upper bound used to
*close* a lever, not a claimed achievable |E| (no F3 exposure); no solver
runs, no container.
