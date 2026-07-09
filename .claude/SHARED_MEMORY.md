# Shared Memory — NULLBREAK

This file is the shared brain between Mike (Hermes) and Claude Code.
Both agents READ and WRITE to this file. Last writer updates the timestamp.

## Server (mike-01-srv)
Ubuntu 24.04.4 LTS, 2 CPUs, 3.7 GB RAM, 38 GB disk (27 GB free), x86_64.
Python 3.11 (Hermes venv) + 3.12 (system). Docker 29.6.1.
uv 0.11.28 at ~/.local/bin/uv. Terminal backend: "local".
sudo is passwordless for filip (NOPASSWD: ALL).
Docker wrapper: `sudo docker` (via /usr/local/bin/docker wrapper).
Octave image: nullbreak/octave-warpfactory:latest (8.4.0, 2.62 GB)
SCUFF-EM image: nullbreak/scuffem:latest (scuff-cas3D, 2.52 GB)
venv: ~/nullbreak/.venv (QuTiP 5.3.0, JAX 0.10.2, CMA-ES, etc.)
Claude Code: v2.1.205, Opus 4.8 (1M ctx), Claude Max subscription.
tmux session "claude" — window 0 = Claude Code, window 1 = infra.

## Filip (the human)
Solo TS/Node full-stack dev, strong Python. Hetzner + MacBook Air M4.
Bratislava (Europe/Bratislava tz). Privacy-first, terse, no fluff.
Agent name = "Mike" (not "Mika"). NO university degree (not a physicist).
Self-taught, built NULLBREAK with AI. Core skill: bending AI to goals.
Ultimate goal = BUILD the spaceship. Product = stepping stone.
Wants honest odds. Asymmetric bet: bounded downside, unbounded upside.
Ships first (T2 soliton), portals after (T1 stretch).
Wants Claude Code to do ALL the work — Hermes is just the relay.
Cost-sensitive: pays for Hetzner + Hermes + Claude Max. Minimize Hermes tokens.

## Sprint 0 Status (auto-updated by whoever works)
- R1: ✅ GREEN. test_r1_scuff.py runs scuff-cas3D on PEC parallel plates in
  Docker, matches analytic Casimir density within 2.7% (<5%). Marked `slow`
  (~6.5 min). Analytic tests still 3/3.
- R2: ✅ 11/11 tests passed (QuTiP squeezed vacuum)
- R3: Octave image built ✅, Warp Factory repo not yet cloned
- ADR-001: pending after R1-R3

## Lessons Learned
- scuff-cas3D has capital D, not scuff-cas3d
- SCUFF-EM needs ldconfig after make install in Docker
- SCUFF-EM configure needs --without-hdf5 if HDF5 headers missing
- SCUFF-EM needs gfortran for Fortran 77 compilation
- QuTiP 5.x squeeze() takes z = r*exp(i*theta), not (r, theta) separately
- Large squeeze params (r>1.5) need large Fock space (sinh²(r) grows fast)
- docker socket: use `sudo docker` not `sg docker -c "docker ..."` (fork issues on low-RAM)
- R1/SCUFF Casimir specifics:
  - Analytic PEC formula needs PEC plates (OBJECT + MESHFILE only, no MATERIAL);
    the bundled SiliconSlabs example is dielectric and won't match.
  - scuff-cas3D reports energy PER UNIT CELL (ħc/µm) for a 2D-periodic slab —
    divide by cell area (period²) to get energy/area. Docs say "per area" but
    the number is per cell (pinned empirically: exact PEC = -0.0596 = 4×(-0.0149)).
  - PEC Casimir is scale-invariant (u·d⁴=const); run at d_sim=1µm (mesh-resolvable)
    and rescale to 10nm by 1/d⁴. A literal 10nm gap is not meshable on 2 cores.
  - Adaptive frequency integrator is SLOW (35 min). Use a fixed Gauss-Legendre
    quadrature over ξ (10 nodes on [0,6]) + own 1D integral → deterministic, ~6.5 min.
  - BZ convergence: order 9-11 CC is enough (order 7 inflates ~1.8%); N=4 mesh ~1%.
  - gmsh 4.x → use `-format msh2` (SCUFF needs v2.2). numpy 2.x: np.trapezoid.
  - Kill zombie containers (`docker kill $(docker ps -q)`) — timed-out fg runs keep eating CPU.

## Open Questions
- Warp Factory repo URL (need to find on GitHub)
- GitHub account for Filip (not yet created)

---
Last updated: 2026-07-09 by Claude Code (R1 SCUFF-EM numerical test GREEN)
