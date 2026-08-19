# AGENTS.md — NULLBREAK

## MISSION
North star: point-to-point spacetime transport.
Working goal: find, or bound, configurations that maximize negative
energy density — OR spacetime metrics that avoid needing it.
Floor: positive-energy soliton ships (T2 ignition). Stretch: portals
(T1 foundry; may be forbidden by nature). Real physics R&D.
No mysticism, no free energy, no reactionless thrust.

## OPERATING SYSTEM
This repo follows AgenticOS conventions:
- Read STATE.md first, every session. STATE.md beats everything else.
- _index.md files are the navigation maps. diary/ holds session logs.
- Directional choices -> dated decision notes (never deleted, only
  superseded). Blueprints spec planned work; docs describe only
  verified-running behavior.
- End of session: update STATE.md (done items -> STATE.done.md),
  write diary entry, write decision note if anything directional.
- Commits: conventional, small, no force-push, no pushing to remotes
  without explicit approval.

## GROUND TRUTH (do not re-litigate)
- Negative energy exists: Casimir, squeezed vacuum, dynamic Casimir.
- Capped by Ford–Roman quantum inequalities: |E| x duration ~ hbar,
  repaid with quantum interest. QIs are CI tests: a violating run is
  a BUG, never a breakthrough.
- Scale gap: Casimir @ 10 nm ~ -4.3e4 J/m3 ~ 5e-13 kg/m3 vs ~700 kg
  negative-mass SHIP target -> ~15 orders. FILIP RULING 2026-08-19: 15 =
  ship, 30 = portals. Portal (T1) mission gap ~ 30 orders = the project.
- Positive-energy solitons on paper (Lentz 2021; Bobrick–Martire
  2021). Subluminal only, contested. FTL claims = reject.
- Topological censorship (Friedman–Schleich–Witt 1993): traversable
  wormholes REQUIRE negative energy; Olum 1998: any FTL does too.
  T1 success unlocks ships free; T2 success says nothing about
  portals. QIs proven absolute => kill T1, T2 lives.
- Exotic matter is NOT antimatter and NOT dark matter.

## TRACKS
**PRIORITY TRACK (per ADR-003):**
T1 foundry — Casimir inverse design. Solver: SCUFF-EM (scuff-cas3d).
   Objective: minimize E(geometry) over manufacturable geometries.
   Search: CMA-ES / BayesOpt -> differentiable JAX surrogate on
   solver outputs -> adjoint if feasible. Constraints: min feature
   >= 5 nm; materials {Au, Si, SiO2}; report E-density AND total E
   per unit area. Every optimum re-verified in SCUFF-EM.

**PARKED (ADR-003):**
T2 ignition — metric search. Toolkit: Warp Factory (CQG 2024,
   MATLAB). Task 0: Octave compat or containerize. Objective:
   metric families below Lentz / Bobrick–Martire baselines on
   energy-condition violations and total energy.
   Result: all configs violate NEC/WEC; QI forbids human-scale
   Alcubierre-class metrics by ~1e70. F3 intact. Infrastructure
   stays in repo; no active development.

## HARNESS
Python + Docker on Hetzner. Queue: redis/rq. Every run logs config
hash, git SHA, seed, artifact, result JSON, wall-time. SQLite index.
Not reproducible => it didn't happen. CI gates: QI check, energy-
condition sanity, R1–R3 regressions.

## SPRINT 0 — DEFINITION OF DONE
R1 SCUFF-EM parallel plates vs analytic (tol <= 5%).
R2 QuTiP squeezed vacuum, <T00> < 0 windows vs r, textbook match.
R3 Warp Factory: Alcubierre + Lentz energy-condition maps reproduced.
ADR-001 after R1–R3: pick T1 or T2. Filip decides. Log in /decisions.

## SUCCESS METRICS
S1 Sprint 0 green. S2 beat any published negative-energy figure for
a manufacturable geometry by >= 1%. S3 any metric family strictly
below the Lentz baseline. S2 or S3 => preprint + NIAC/LSI application.

## KILL CRITERIA
6 months, no S1->S2 progress, no novel solver capability => archive,
keep the solver. Any branch requiring QI violation => kill now.

## FIREWALL (hardcoded)
F1 vacuum energy extraction => reject. F2 reactionless thrust =>
reject. F3 QI-violating "results" => bug, not discovery.
F4 "portal by <year>" => marketing, not physics.

## GLOSSARY
QI = quantum inequalities (Ford–Roman). EC = energy conditions
(NEC/WEC/SEC/DEC). T00 = energy-density component of stress-energy
tensor. SCUFF-EM = open-source BEM solver w/ Casimir module.
Warp Factory = numerical GR toolkit: metric in -> energy conditions out.

## KEY REFERENCES
Alcubierre 1994 · Van Den Broeck 1999 · Ford & Roman (QIs / quantum
interest) · White et al. 2021 (Casimir cavity, contested) · Lentz
2021 · Bobrick & Martire 2021 · Helmerich et al. 2024 (Warp Factory,
CQG) · Friedman, Schleich & Witt 1993 · Olum 1998 · McMonigal,
Lewis & O'Byrne 2012 (warp-bubble dust).

## VC REPORTING (investor protocol)
- The project's investor ("the VC", a Claude Haiku agent, persona in
  agents/vc/CLAUDE.md) funded this. He knows NO physics and demands
  results. Every session report committed to data/research/agent_reports/
  IS the report to the VC — keep them honest, orders of magnitude,
  no bare η, no spin.
- VC briefs/demands land in data/vc/. Read them; treat as investor
  pressure, never as physics input.
- If the VC asks "how far along are we": answer with log10 position
  vs the ~30-order mission gap, not raw numbers.
