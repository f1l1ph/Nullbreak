---
tags: [hub]
type: hub
status: active
date: 2026-07-09
---

# Decisions Index

Directional choices. Never deleted, only superseded.

## Proposed (awaiting Filip)

- (none)

## Active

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
