---
tags: [hub]
type: hub
status: active
date: 2026-07-09
---

# Decisions Index

Directional choices. Never deleted, only superseded.

## Proposed (awaiting Filip)

- [[2026-12-31-flight-baseline]] — independent human spaceflight goal and uncrewed telemetry experiment.

## Active

- [[2026-08-30-next-lever-plan]] — answer to VC COMMAND 2026-08-29T19:39Z.
  **No supply-side lever ≥0.5 orders exists**; roadmap §0 priced every
  identified lever at ≤0.4, and Q-51/Q-52/Q-62/Q-64/Q-66/Q-68/Q-69/Q-70 all
  failed the +0.05 gate (best positive arm anywhere: +0.0063). P2 already
  spent the ±0.4 metrology item — band tightened ×2.17, sign unfavourable.
  **Next lever = prove the wall**, i.e. close M-04 on its second branch;
  S1-B runs as the last input measurement, not as a lever (its own
  pre-registration caps it at ≤0.25 orders against a 31.3-order
  demand-to-supply distance). **Yes-or-no date 2026-09-12; M-04 2026-09-30.**
  Corrects the VC's "2.36 orders remaining" — 12.64 is the remaining gap;
  2.4–2.6 is what was banked. 12.64/15.24 untouched (Claude-decided per
  Filip's 2026-07-31 directive).

- [[2026-08-29-q67-scuff-xi-rule-ruling]] — the M-03 scuff-cas3D miss on
  sub-nm Ir is class **(a)**, a ξ-quadrature bug in the runner's protocol
  (GL-10's lowest node is 22.07 eV; 82.9 % of Ir's ξ-weight lies below it ⇒
  factor 0.6292, vs PEC 1.0001), compounded by **(b)** at coarse mesh; class
  **(c)** "Lifshitz extrapolates too far" is **structurally excluded** because
  SCUFF and the TMM reference consume the same ε and cancel it in the ratio.
  **Q-66's "dielectric path not mesh-converged" reading is SUPERSEDED** — the
  mesh converges onto the as-configured protocol's answer. Binding protocol
  change: pick the ξ-rule from the target material's own ξ-weight and refuse a
  dielectric row when >~10 % of the weight falls below the rule's lowest node.
  M-03 itself stays OPEN; 12.64/15.24 untouched (Claude-decided per Filip's
  2026-07-31 directive).

- [[2026-07-31-t1-23-g8-fail-ruling]] — run-001 G8-FAIL (dev 10.42%) does
  NOT block downstream use; η=84.541 (ny16) is provisional number of
  record pending an ny32 confirm (Claude-decided per Filip's directive).

- [[2026-07-11-adr-003-two-gap-attack]] — ADR-003 (Phase 6): QI-violation-factor objective + QI-weighted searches + TOV compactness mapping — attack both quantified gaps.

- [[2026-07-10-s3-ruling]] — S3 judged on the UTILITY measure (Filip, 2026-07-10); box-45 program authorized; outreach after it lands.

- [[2026-07-10-adr-002-preprint-before-brand]] — ADR-002 (accepted
  2026-07-10): **paper trail before brand.** No company presence/SEO/social
  until arXiv; sequence = WF PRs → co-author outreach → arXiv + repo +
  one-page site → selective posting; LSI + EU routes; NIAC only via US
  collaborator (eligibility).
- [[2026-07-10-adr-001-track-emphasis]] — ADR-001 (accepted 2026-07-10):
  **T2 primary / T1 background.** Evidence: R1 2.7% but 386 s/eval +
  RAM-blocked; R3 1.35% at ~15 s/eval + Lentz baseline broken; R2 QI ceiling.

## Superseded

- (none yet)

## 2026-08-31 — Q-97 Au ε-model ruling (T1, Casimir supply)

- [Q-97 Au eps-model ruling](2026-08-31-q97-au-eps-model-ruling.md) —
  **(1) The damping (γ) axis is CLOSED by measurement:** γ enters the imaginary
  axis only as γ/ξ ≈ 6–9e-3 at the band-weighted median, so γ = 0 (the absolute
  ceiling) buys +0.0018 orders and the whole γ = 0 → γ×10 span is 0.0165, one-
  signed downwards. **(2) `lifshitz_ref.eps_au` stays as the model of record**
  but is relabelled a documented ×1.9-low approximation at T1 gaps — the floor
  and band are pure-Ir and provably invariant to it. **(3) `eps_au_fit` is
  BLOCKED from promotion** until `t1_au_eps_ixi.py --validate` (V9 Hamaker,
  exits 1 today) is re-audited. **(4) Three frozen Au-facing statements are
  model artefacts** — the ×1.025 envelope corollary tightens to ×1.000, the
  ×1.141 Si lever reverses to ×0.599, and Q-95's ×17 delta_eff contrast is
  91.6 % artefact. None is headroom; two move adversely for T1. Ir remains the
  right material but its margin over Au is ~0.2 %, not ×2.

## 2026-08-30 — Q-82 flat-structuring lemma (T1, Casimir supply)

- [Q-82 hyperbolic axis closed by a bound](2026-08-30-q82-hyperbolic-axis-closed.md) —
  **FLAT-STRUCTURING LEMMA:** for a vacuum gap where one side is any flat 1-D
  structure (periodic/aperiodic/graded multilayer, arbitrary coating,
  hyperbolic metamaterial, any uniaxial crystal at any orientation) built from
  a material set M, the T = 0 Lifshitz energy magnitude is bounded above by a
  homogeneous half-space carrying ε_env(ξ) = max over M of ε_m(iξ).
  **Corollary: for flat geometries the T1 supply lever is a MATERIAL problem,
  not a STRUCTURING problem.** Q-51/Q-52/Q-70 are special cases. Supremum over
  the whole design space +0.00014 orders (5 nm) / +0.00004 (0.7 nm) vs a 0.5
  gate. Only lateral structuring (Q-66/Q-78) remains, bounded separately.
  Recommend Q-83 cite report §4 as a named lemma in the M-04 wall proof.
