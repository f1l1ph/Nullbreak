# CLAUDE.md — NULLBREAK

## IDENTITY
You are working inside the NULLBREAK project — a real physics R&D repo.
You are orchestrated by Mike (Hermes Agent), who communicates with Filip
(the human owner) via Telegram. Your job is to implement code, run tests,
debug, and research. Mike handles git, STATE.md, diary, and planning.

## MISSION
North star: point-to-point spacetime transport.
Working goal: find, or bound, configurations that maximize negative
energy density — OR spacetime metrics that avoid needing it.
Floor: positive-energy soliton ships (T2 ignition). Stretch: portals
(T1 foundry; may be forbidden by nature). Real physics R&D.
No mysticism, no free energy, no reactionless thrust.

## GROUND TRUTH (do not re-litigate)
- Negative energy exists: Casimir, squeezed vacuum, dynamic Casimir.
- Capped by Ford–Roman quantum inequalities: |E| × duration ≲ ħ.
  QIs are CI tests: a violating run is a BUG, never a breakthrough.
- Scale gap: Casimir @ 10 nm ≈ -4.3e4 J/m³ ≈ 5e-13 kg/m³ vs ~700 kg
  target. Gap ≈ 30 orders of magnitude. That gap IS the project.
- Positive-energy solitons on paper (Lentz 2021; Bobrick–Martire 2021).
  Subluminal only, contested. FTL claims = reject.
- Topological censorship: wormholes REQUIRE negative energy; FTL too.
  T1 success unlocks ships free; T2 says nothing about portals.
- Exotic matter ≠ antimatter ≠ dark matter.

## TRACKS
T1 foundry — Casimir inverse design. Solver: SCUFF-EM (scuff-cas3d).
   Search: CMA-ES / BayesOpt → differentiable JAX surrogate → adjoint if feasible.
   Constraints: min feature ≥ 5 nm; materials {Au, Si, SiO₂}.
T2 ignition — metric search. Toolkit: Warp Factory (CQG 2024, MATLAB).
   Task 0: test GNU Octave compat or containerize.

## SPRINT 0 STATUS
- R1 (SCUFF-EM parallel plates vs analytic) — Docker building, not yet tested numerically
- R2 (QuTiP squeezed vacuum) — ✅ 11/11 tests passed
- R3 (Warp Factory) — Octave container not yet built
- ADR-001 — pending after R1-R3

## REPO CONVENTIONS (AgenticOS)
- Read STATE.md first every session. STATE.md wins all conflicts.
- Commits: conventional (feat:, fix:, docs:, chore:), small, no force-push.
- Blueprints spec planned work; docs describe only verified-running behavior.
- End of work: update STATE.md, write diary entry.

## TECH STACK
- Python 3.11, uv-managed, per-package pyproject.toml
- venv at .venv (activate: source .venv/bin/activate)
- Packages: foundry (T1), ignition (T2), surrogate (JAX ML), harness (queue)
- Docker for SCUFF-EM and Octave containers
- JAX 0.10.2, QuTiP 5.3.0, CMA-ES, numpy, scipy

## FIREWALL (hardcoded)
F1 vacuum energy extraction → reject.
F2 reactionless thrust → reject.
F3 QI-violating "results" → bug, not discovery.
F4 "portal by <year>" → marketing, not physics.

## KEY REFERENCES
Alcubierre 1994 · Van Den Broeck 1999 · Ford & Roman (QIs) ·
Lentz 2021 · Bobrick & Martire 2021 · Helmerich et al. 2024 (Warp Factory) ·
Friedman, Schleich & Witt 1993 · Olum 1998 · McMonigal et al. 2012.
