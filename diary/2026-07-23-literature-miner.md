---
tags: [diary, literature-miner, t1, firewall]
type: diary
date: 2026-07-23
---

# Literature Miner mission

Mike relayed a "NULLBREAK Literature Miner" mission: sweep 2020-2025
Casimir literature for physics we can discover (not just cite), assess
a flagged claim ("White et al. 2021 Eagleworks, 'Casimir cavity in
modulated vacuum'"), re-verify Wang et al. 2021, re-check the S2 "has
anyone published a real enhancement" question, and scout numerically
hard problem classes for the T1 surrogate roadmap.

## What was done
- Delegated two parallel sub-agents: nullbreak-researcher for the broad
  literature sweep + hard-problem scan, nullbreak-physicist for the
  flagged Eagleworks claim (firewall-sensitive, needed default
  skepticism given that lab's EM Drive track record). Physicist agent's
  first launch hit a model quota error ("Fable 5 limit") and was
  relaunched with an explicit Sonnet override — worked fine.
- Did not re-research Wang et al. 2021 (item 3) — already fully
  resolved 2026-07-12 in `docs/s2-benchmark.md` §5; folded the existing
  verdict into the synthesis instead of burning a fresh agent call on
  it.
- Full synthesis: `data/research/agent_reports/literature_miner/2026-07-23_report.md`.

## Key finding: the citation was garbled, again
No paper titled "Casimir cavity in modulated vacuum" exists, and it's
not an Eagleworks paper. Real source: White, Vera, Han, Bruccoleri,
MacArthur (2021), *Eur. Phys. J. C* 81, 677 — DARPA-funded, author was
at Limitless Space Institute by then, not Eagleworks. This is the same
failure mode as the 2026-07-12 "Xu et al." → actually-Wang-et-al.
incident. Second time a relayed brief's citation didn't survive contact
with the primary source. Worth treating as a pattern, not a one-off:
**verify citations, not just conclusions**, before trusting a brief's
framing of a paper.

## Firewall check on White et al. 2021
Read in full (SCOAP3 open-access PDF). Actual claim: worldline numerics
on two *static* toy geometries (pillars in a cavity; sphere in a
cylinder) shows the shape of the vacuum energy density qualitatively
resembles the Alcubierre metric's required T₀₀ shape — still ~30+
orders of magnitude too small, same scale gap this project already
tracks. No time-varying boundaries (the "modulated vacuum" framing was
itself part of the garbling — likely conflated with White's separate,
lower-tier "dynamic vacuum model" papers, which are about static
spatial structure, not time modulation). **Cleared F1/F2/F3/F4** — no
extractable-energy claim, no macroscopic thrust claim (one
footnote-level speculation, explicitly hedged, about nanoscale transit
time — noted but not a violation), no QI-violating number, and the
paper itself doesn't do the "warp bubble by X" marketing (that's from
media coverage, disregarded). Filed as a low-priority tooling idea
(would need local-energy-density postprocessing SCUFF-EM doesn't
currently produce) — not actioned.

## S2 benchmark held; one new clean lead
No new peer-reviewed enhancement claim beats our sweep-002/006 internal
results. Two new "enhancement" claims surfaced, both firewall-flagged
(F1 vacuum-energy-extraction framing) and non-peer-reviewed — rejected.
One genuinely clean lead, not firewall-relevant: hyperbolic-metamaterial
Au/SiO₂ multilayer Casimir enhancement, where 2024 literature says
effective-medium theory breaks down at small periods — i.e. a full
SCUFF-EM BEM calc (our exact wheelhouse, our exact materials) could
settle something nobody's published. Not run yet — flagged as a
candidate sweep family for later, not a task.

## Other notes
- Six numerically-hard problem classes cataloged as T1 surrogate-
  roadmap candidates (full list in the report); most concrete is #3 —
  BEM's own near-singular-kernel scaling wall, which is *our own*
  solver's actual limit, already felt in the sweep-002→006 mesh-
  convergence gates.
- Noticed (not acted on): an unrelated open item surfaced in shared
  memory mid-task — a 2026-07-23 brief proposing an L1b Fourier search
  that conflicts with the frozen T1-15 "do not run" verdict, awaiting
  Filip's ruling. Not this mission's scope; flagging so it isn't
  missed.

## Files
- `data/research/agent_reports/literature_miner/2026-07-23_report.md` (new)
- `STATE.md` updated
- `diary/2026-07-23-literature-miner.md` (this file)
