---
tags: [t1, l1a, experiment, casimir, metrology, diary]
type: diary
date: 2026-08-28
---

# 2026-08-28 — PoC Casimir measurement cell for the L1a corrugation enhancement

CPU-only, no Docker, no SCUFF run. Report (brief-specified filename, work date
today): `data/research/agent_reports/coordinator/2026-08-29-poc-measurement-design.md`.
Script `scripts/t1_poc_cell_design.py`, artifact `data/artifacts/poc_cell/design.json`.

## What I did

Designed — and then largely killed — the experiment the dispatch asked for.
Six of the dispatch's factual premises needed correcting first (§0 of the
report), the worst being a period/depth spec wrong by 4–5 orders of magnitude
(the structure is 50 nm pitch and 89.7 nm deep, not 1 mm and 10 µm) and the
belief that there is a certified L1a champion (there is not: G8 dev 10.42 %
FAIL, adjudicated non-blocking by T1-23, and the mandated ny32 confirm is
INFEASIBLE per T1-24).

## What surprised me

**The enhancement dies almost instantly in the mean gap.** η_E falls 49.7 → 1.88
between d = 50 and d = 100 nm at fixed structure, and by 300 nm the corrugated
and flat surfaces agree to 3 % — with the effective-medium limit saying the true
residual is a few percent *below* unity. So the dispatch's "measure at
100 nm–1 µm and extrapolate down" would have measured a small *reduction* and
learned nothing about a claimed ×84.5 enhancement. The axis to move along is
geometric *scale*, not gap.

**The right observable is not the one I expected.** Sphere-plate *static force*
returns η_E (the energy ratio, what SCUFF reports) exactly, while the
*frequency shift* returns η_F (the pressure ratio) — which at the design point
is 399, eight times larger. Two different numbers for the same experiment,
routinely conflated.

**Intravaia et al. 2013 is both the template and the biggest risk.** Their Au
lamellar-grating-vs-Au-sphere measurement is our system class exactly, and at
large separations their data falls >2× below an *exact* scattering calculation
for reasons nobody understands. A disagreement between our cell and SCUFF would
be ambiguous. Fix: put the measurement at d/period ≈ 0.10 (7× shorter than
their shortest point, in the regime where they *did* confirm theory) and carry
large-period control fields on the same die so the anomaly is measured, not
inherited.

**The fillet is a hard geometric wall with a fab consequence.** `_fillet_chain`
refuses r ≳ 0.15 gap units at the champion's (hod, f, α). Intravaia's conformal
Au-on-HSQ recipe would round the ridge tops to ~130 nm at the ×8 scale — a
profile this family cannot even represent. So the cell must be moulded and
electroplated, not conformally deposited. I did not see that coming from the
physics side at all.

**Silicon is probably the better first article.** Three of the four fab risks
are gold problems. Chan et al. 2008 already etched a 400 nm-period, ~1 µm-deep
trench array in Si — the same pitch and within 1.4× the depth of the cell I'm
recommending — and our Si ε(iξ) is the best-audited model in the repo while
`eps_au` is explicitly un-audited.

## What it costs us to know

The report's headline recommendation is internal, not experimental: **the
prediction is not yet worth testing.** Testing a ±10 % theory number with a
±10 % experiment is a waste of a collaboration. Before hardware, L1a should be
re-run at a *meshable* neighbour of the champion (larger fillet, α relaxed
1–2°), driven through a real ny8→ny16→ny32 ladder, with Au upgraded to a
KK-transformed measured-data ε. The ny32 mesh pathology lives in gap units, so
it is scale-invariant and will reappear at any scale — scaling the geometry does
not rescue the solver.

## Bookkeeping

- `--check` reproduces four frozen numbers bit-close: η_pfa_PEC = 271.92002 vs
  `summary.json` (dev 0.00e+00), dispersion 0.18285 vs STATE's 0.183,
  diffraction 1.70028 vs 1.700, η_max 158.3473 vs 158.35, plus the two frozen
  flat-Au anchors 2.073e−4 and 1.233e−6 J/m².
- F1–F4 clean: static T = 0 ratio, no extraction, no thrust, no QI claim, no
  timeline. Reported explicitly that the champion's own |u| = 10^3.32 J/m³ is
  9.32 orders shallower than the N8 floor — η is not a supply lever.
- STATE.md and `.claude/TASK_QUEUE.md` NOT touched (parent session owns them).
  `diary/_index.md` is dirty from a concurrent session — line added to the
  working tree, not staged (T1-26 precedent).
