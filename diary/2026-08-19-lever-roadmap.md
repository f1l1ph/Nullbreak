---
tags: [diary, theorist, roadmap, levers, qi, vc]
type: diary
date: 2026-08-19
task: VC COMMAND 1 — ranked lever roadmap for the orders remaining after N8
---

# 2026-08-19 — the lever roadmap: pricing every door out of the static wall

CPU-only, no Docker, no solver runs. Synthesis + physics reasoning on top of
the N-series (N2/N3/N3b/N4/N5/N6/N8), the G-CA/envelope/μ≠1/lateral closures,
and `docs/qi-analysis.md`. Deliverable:
`data/research/agent_reports/theorist/2026-08-26-lever-roadmap.md`.

## What the task actually was

The VC asked, in writing, "where does the other ~14 orders come from?" and
explicitly gave permission for the answer to be "it doesn't." The brief I got
pressured toward optimism; the reports do not support optimism. So the job was
to price every candidate lever honestly, apply the Ford–Roman cap to
everything time-dependent, and produce one ranked list where each entry says
PURSUE with a concrete test or CLOSE with the theorem that closes it.

## What I found that was not already in a report

Four things, all closed-form arithmetic (§10 of the report reproduces them):

1. **The QI wall, priced at mission-relevant durations.** ρ = −700 kg/m³ is
   QI-legal for τ ≤ 4.93e-21 s (light-crossing 1.48 pm). At a transport
   duration τ = 1 m/c the QI ceiling is 3.0e-28 J/m³ — **47.3 orders below
   target**, versus static Casimir's 12.6. So dynamics is not a lever worth
   ~0 orders, it is a **penalty worth ~34.7 orders**. And the static PEC slab
   at 0.7 nm sits at ×1.44 of the QI ceiling for its own light-crossing time
   (1.80e9 vs 1.25e9 J/m³) — the coincidence the 2026-08-05 report noted at
   5 nm holds all the way down the floor ladder. There was never a hidden
   factor inside "make it dynamic"; the static ground state is already
   pressed against the ceiling.

2. **The material and gap levers anti-correlate, and the PEC headroom at the
   floor is closed by atomic physics.** Ir is 11.9 % of a perfect mirror at
   5 nm but only **2.2 % at 0.7 nm** (ξ_c rises from 19.7 to 140.9 eV — every
   real material gets more transparent as the gap closes; N8's ×403 is
   already net of this). Saturating PEC at the floor would be worth ×45.5 per
   area / ×71 volumetrically = 1.85 orders, the largest theorem-permitted
   number on the board — and it needs ω_p ≫ 141 eV, i.e. n_e ≳ 1.44e31 m⁻³ =
   **24× solid-state electron density**. That is not "no known material," it
   is closed by how many electrons a solid can have bound loosely enough to
   respond at 141 eV.

3. **N5's Theorem T2 is stronger than it was stated.** ⟨:T₀₀:⟩ is a quadratic
   form in the field operators, so it depends on the state only through its
   first and second moments; the first-moment piece is non-negative, and every
   admissible covariance matrix is realized by some Gaussian state. Hence the
   infimum over ALL states equals the infimum over Gaussian states, and time
   averaging (being linear) preserves the argument. So "prepare a cleverer,
   non-Gaussian, highly entangled state" is closed globally, not just in the
   Gaussian sector. Costs nothing and closes a door I would otherwise have had
   to leave ajar.

4. **"30 orders" finally has a traceable anchor — on the demand side.** N8
   flagged that CLAUDE.md's 30-order figure doesn't follow from its own
   anchors (which give 15.2). It does follow from the repo's own computed
   metric demand: the lentz_smoothed champion needs 2.2105e40 J/m³ at its
   wall (`docs/qi-analysis.md`), which is **33.2 orders** above N8's certified
   floor. Recommended to the ceiling-table owner as the re-sourcing, not
   edited.

## The verdict

No lever closes more than ~0.4 orders of certified headroom beyond N8's 12.64.
Ranked: P1 PURSUE demand-side alignment (N7's stress-tensor question + the
original N6 sampling question — two CPU sessions, the only unrun item that can
change the mission arithmetic rather than a prefactor); P2 PURSUE the
reflection-plane metrology (±0.4 orders on the headline — a systematic, not a
lever); P3 cheap literature watch; P4–P7 CLOSE (dynamic, metamaterials,
nonlocal/many-body, prepared states) each with its controlling theorem; P8
exotic = OPEN but UNFINANCED, with the four doors named (passivity → F1,
staticity → QI, locality → no material, demand → T2).

This is deliberately M-04's second branch: "an explicit proof the static wall
holds and the lever must be dynamic/exotic." I would rather hand that in on
2026-08-26 than hand in a lever list with a number I can't trace.

## Notes for whoever picks this up

- The VC's actual deliverable file, `data/vc/2026-08-26-roadmap.md` (one page,
  no jargon, business-plan numbering), is **still owed**. This report is its
  technical basis, not its replacement.
- Two numbers in `data/vc/2026-08-19-update.md` are superseded by N8 and
  should be corrected **upward**: "13.7 orders with all static levers stacked"
  → 12.64 certified; "remaining static headroom ~1.3 orders" → 2.6 orders
  already banked, ~0.4 realistic remaining against a 1.85-order theorem cap.
- `diary/_index.md` is dirty/owned by a concurrent session, so this entry is
  **not indexed** — same handling as the N8 diary. Whoever owns the index next
  should add both.
- Working tree had pre-existing dirty files from other sessions
  (SHARED_MEMORY, TASK_QUEUE, scripts/t1_*.py, foundry tests, data/materials).
  Nothing of theirs was staged; I committed only the report, this diary, and
  my single STATE.md hunk.
