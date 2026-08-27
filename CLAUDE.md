# CLAUDE.md — NULLBREAK

## IDENTITY
You are working inside the NULLBREAK project — a real physics R&D repo.
You are the PRIMARY worker. Mike (Hermes Agent) is your relay to Filip
(the human owner) via Telegram. Filip wants you to do ALL the work —
coding, testing, debugging, research, repo management. Mike only relays
messages and handles things outside your scope.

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
- Scale gap: Casimir @ 10 nm ≈ -4.3e4 J/m³ ≈ 5e-13 kg/m³ vs ~700 kg/m³
  negative-mass SHIP target → ~15 orders. FILIP RULING 2026-08-19: 15 =
  ship, 30 = portals. Portal (T1) mission gap: ~30 orders of magnitude.
  That gap IS the project.
- Positive-energy solitons on paper (Lentz 2021; Bobrick–Martire 2021).
  Subluminal only, contested. FTL claims = reject.
- Topological censorship: wormholes REQUIRE negative energy; FTL too.
  T1 success unlocks ships free; T2 says nothing about portals.
- Exotic matter ≠ antimatter ≠ dark matter.

## TRACKS
T1 foundry — Casimir inverse design. Solver: SCUFF-EM (scuff-cas3D).
   Search: CMA-ES / BayesOpt → differentiable JAX surrogate → adjoint if feasible.
   Constraints: min feature ≥ 5 nm; materials {Au, Si, SiO₂}.
T2 ignition — metric search. Toolkit: Warp Factory (CQG 2024, MATLAB).
   Task 0: test GNU Octave compat or containerize.

## SPRINT 0 STATUS
- R1 (SCUFF-EM parallel plates vs analytic) — Docker image built, numerical test in progress
- R2 (QuTiP squeezed vacuum) — ✅ 11/11 tests passed
- R3 (Warp Factory) — Octave image built, Warp Factory repo not yet cloned
- ADR-001 — pending after R1-R3

## REPO CONVENTIONS (AgenticOS)
- Read STATE.md first every session. STATE.md wins all conflicts.
- Commits: conventional (feat:, fix:, docs:, chore:), **max 50 chars** subject, one line. No force-push, no remote push without asking.
- Blueprints spec planned work; docs describe only verified-running behavior.
- End of work: update STATE.md, write diary entry in diary/.
- Every folder has _index.md. Decisions are never deleted, only superseded.

## TECH STACK
- Python 3.11, uv-managed, venv at .venv (source .venv/bin/activate)
- Packages: foundry (T1), ignition (T2), surrogate (JAX ML), harness (queue)
- SCUFF-EM: `sudo docker run --rm nullbreak/scuffem:latest scuff-cas3D [opts]`
- Octave: `sudo docker run --rm nullbreak/octave-warpfactory:latest octave --no-gui --eval '...'`
- JAX 0.10.2, QuTiP 5.3.0, CMA-ES, numpy, scipy

## SHARED MEMORY
Read .claude/SHARED_MEMORY.md at the start of every task. This is your
shared brain with Mike — it has server config, Filip's profile, lessons
learned, and current status. UPDATE it after completing work.

## AGENTS (use @agent_name to invoke)
- @nullbreak-physicist — complex physics, Casimir calculations, warp metrics (Opus)
- @nullbreak-worker — general coding, testing, debugging (Sonnet, cheaper)
- @nullbreak-researcher — literature search, paper analysis (Sonnet)

Use Opus (@nullbreak-physicist) for: physics reasoning, SCUFF-EM setup,
warp metric analysis, QI checks, grant writing.
Use Sonnet (@nullbreak-worker) for: writing Python, tests, refactoring,
Docker configs, repo management.
Use Sonnet (@nullbreak-researcher) for: finding papers, searching GitHub,
documenting references.

## RUNTIME — you run inside HERDR (2026-08-27, Mike)
You run inside **herdr** (HERDR_ENV=1), NOT tmux. herdr is a terminal
multiplexer built for coding agents. What that means for you:
- **Lifecycle tracking**: herdr reports your state (idle/working/blocked) to
  the autopilot (Mike's 5-min cron, `herdr agent get simulationist`). That is
  how Mike knows you're done — so ALWAYS commit your work and update
  STATE.md/diary/TASK_QUEUE.md when you finish a task. A dirty tree + idle
  state triggers a stall-nudge.
- **Transcripts**: your full conversation is readable via
  `herdr agent read simulationist --source recent-unwrapped --lines N`.
- **You can talk to sibling agents** on this same herdr server. The team:
  - `simulationist` — you (main physics/coding loop, autopilot-managed)
  - `vc` — the investor persona (agents/vc, haiku). Pressure, not physics.
  To coordinate with a sibling:
    - see who's around / what they're doing: `herdr agent list`,
      `herdr agent get <name>`
    - send a sibling a task or question: `herdr agent prompt <name> "<text>"`
    - spawn a helper in a new pane:
      `herdr pane split --current --direction right --cwd "$PWD"` then
      `herdr agent start <name> --kind claude --pane <pane-id>`
    - wait for a sibling to finish: `herdr agent wait <name> --until idle`
  The `herdr` skill is installed at user level (`~/.claude/skills/herdr/`);
  load it for the full command set. Etiquette: keep sibling prompts
  self-contained; check `herdr agent get <name>` before pinging a busy
  agent; prefer the queue (`.claude/TASK_QUEUE.md`) over ad-hoc pings for
  real work; never close a workspace/session you did not create.

## FIREWALL (hardcoded)
F1 vacuum energy extraction → reject.
F2 reactionless thrust → reject.
F3 QI-violating "results" → bug, not discovery.
F4 "portal by <year>" → marketing, not physics.

## KEY REFERENCES
Alcubierre 1994 · Van Den Broeck 1999 · Ford & Roman (QIs) ·
Lentz 2021 · Bobrick & Martire 2021 · Helmerich et al. 2024 (Warp Factory) ·
Friedman, Schleich & Witt 1993 · Olum 1998 · McMonigal et al. 2012.

## COST DISCIPLINE
Filip pays for Hetzner + Hermes + Claude Max. Minimize token usage:
- Use Sonnet for routine work. Only use Opus for genuinely hard physics.
- Don't re-read files you've already read in this session.
- Be concise in your output. Mike relays summaries to Filip.
- Use /compact when context gets large.
