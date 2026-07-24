---
tags: [research, synthesis, t1]
type: synthesis
date: 2026-07-24
---

# Research Synthesis — 2026-07-23 Agent Reports

Note: only two of the three expected 2026-07-23 reports exist.
`data/research/agent_reports/simulationist/` has no report file — the
Theorist's report (§5) references handing the Simulationist a BZI-timeout
lead via STATE.md rather than a formal report, but no simulationist
report was ever produced. This synthesis covers Theorist + Literature
Miner only; the Simulationist gap should be closed (or explicitly
written off) before treating this synthesis as complete.

## Theorist — headline findings

- **η ≲ (d/s_floor)³**: the fab-floor-driven PFA ceiling is 1000× at a
  50 nm mean gap but only 8× at 10 nm — explains from first principles
  why every T1 win lives at 50 nm and why 10 nm is structurally starved.
- Resolved the brief's "beats PEC" flag: run-001's champion is 14.77×
  the *mean-gap* PEC ceiling (not "beats PEC" — a mean-gap-vs-min-gap
  category error) but only 2.31% of the *true-min-gap* (s_min=5.80 nm)
  PEC ceiling. No F3 concern.
- QI quotient R=14-21 for champions is scale-degenerate with η itself
  (flat PEC alone gives R=1.44) and Ford-Roman doesn't bound static
  configs anyway — F3 clean, reinforces standing convention.
- Measured PFA breakdown g=η/η_pfa spans **0.35-1.16** (not "0.35-29" as
  the original brief stated — flagged and corrected, consistent with
  the project's verify-briefs-against-frozen-docs rule).
- Four falsifiable design rules for the next sweep (short period
  lod≲0.5, intermediate depth not maximal, aspect ratio depth/width≲1,
  and an unexplored "both-worlds" corner: lod≈0.3, hod≈1.0, tuned f —
  predicted to give large η_pfa *and* ratio≳1.05 simultaneously).

## Literature Miner — headline findings

- Eagleworks claim resolved: no such paper exists under that title/lab.
  Real source is White et al. 2021 (EPJC 81, 677, DARPA/Limitless Space
  Institute, not Eagleworks) — same citation-garbling pattern as the
  prior Xu/Wang mixup. **Firewall verdict: not a violation** (shape
  resemblance only, no energy/thrust claim); filed as a low-priority
  tooling idea (local-density extraction), not actioned.
- S2 conclusion re-confirmed: no external paper has ever reported
  geometry-enhanced negative Casimir energy density above flat-plate
  baseline. Two new enhancement claims found this pass, both
  F1-firewall-flagged (non-peer-reviewed vacuum-energy-extraction
  framing) and rejected.
- One clean new physics lead: hyperbolic-metamaterial Au/SiO₂ multilayer
  Casimir enhancement — EMT breaks down at small periods per a 2024
  paper, meaning a full SCUFF-EM BEM calc (our exact approach) could
  fill a real gap. Not yet run.
- Six numerically-hard problem classes flagged as T1 surrogate-roadmap
  candidates, most notably BEM's own near-singular-kernel scaling wall
  (our actual solver's limit, already felt in sweep-002→006 mesh
  convergence).

## Contradictions between agents

None. Both reports independently reinforce the same standing
conclusions (F1/F3 clean, no external enhancement beats our own
results) and neither challenges the other's claims. The two "brief was
wrong" corrections (Theorist's g_pfa_ratio range, Literature Miner's
Eagleworks citation) are consistent instances of the same known
brief-relay failure mode, not a disagreement between the agents.

## Action items

**CPU-possible now:**
- Cross-check g>1 sinusoid rows (short period, shallow) against the
  Emig et al. 2001/2003 kd-branch prediction — pure analysis of
  existing `canonical-rows.json` data, no new SCUFF-EM runs needed.
- Add the Emig et al. 2001/2003 beyond-PFA enhancement-direction papers
  to `docs/s2-benchmark.md` (currently only reduction-direction papers
  are on record).
- Decompose measured g=η/η_pfa into diffraction vs. real-material
  dispersion — needs a PEC-limit re-run of the champion profile, which
  may or may not require the container (check if PEC limit can be
  computed analytically from existing mesh data before queuing it).

**Container-gated (queue behind current CMA-ES run):**
- Both-worlds probe design rule #4 (lod≈0.3, hod≈1.0, tuned f) —
  unexplored corner, needs new SCUFF-EM evals.
- Hyperbolic-metamaterial Au/SiO₂ multilayer sweep — new SCUFF-EM
  family, not yet run.
- Local ⟨T00⟩ / near-tip curved-boundary QI bound — would need custom
  postprocessing SCUFF-EM doesn't currently expose (open tooling gap,
  not just compute-gated).

**Unresolved / needs Filip's attention:**
- Simulationist report missing (see note above) — the BZI-timeout lead
  (mid-range f/alpha clustering, likely near-resonant quadrature) is
  only in STATE.md, not a standalone report. Confirm whether one is
  still expected.
