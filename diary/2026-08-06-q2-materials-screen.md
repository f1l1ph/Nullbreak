---
tags: [diary, t1, materials, q-2]
date: 2026-08-06
---

# 2026-08-06 — Q-2 material screen: iridium beats corrected gold

Ran the Q-2 high-ω_p conductor screen (lit-scan §5.1 lead #1 / theorist
N1) with the Task-A KK pipeline: Be, Rh, TiN, ZrN, W, Ir, Pt, diamond,
Al, each assembled from primary optical data (refractiveindex.info CC0
tables + CXRO Henke .nff) → ε(iξ) → |E_flat(s)| on 5–50 nm vs corrected
Au. CPU-only, ~3 min, no Docker.

**Result: Ir beats corrected Au at every gap — ×1.044 at the 5 nm floor
(4.128e-4 J/m², ×1.99 the old Drude-Au record ceiling), ×1.09 at 25 nm.
Al overtakes Ir above ~30 nm (×1.135 at 50 nm, oxide-compromised as
always). Everything else loses**, including Be (the lead's named
element — its ω_p 18.4 eV primary-check PASSED and it still loses ×0.77:
free-electron strength below 2ξ_c can't match Au's 5d/5p interband
weight) and diamond (measured ε(iξ_c)−1 = 1.30 vs the N1 estimate 1.7).
ZrN has no primary wide-range optical data in existence — screened
[SCREEN-EST], loses.

Ir physics: densest strongly-bound 5d metal, oscillator strength across
10–60 eV — it wins Casimir at 5 nm for the same reason it's the standard
EUV mirror coating. No native oxide, standard sputter/ALD film. The two
known screen biases (f-sum deficit, Windt film density) both point UP
for Ir.

Status discipline: screen-grade only; the 4.4% margin at 5 nm is inside
the ±8–9% reflection-plane band, and the baseline (Task-A corrected Au)
is itself uncommitted by a concurrent session. Next: Task-A-grade
promotion audit for Ir, then a {Au, Ir} envelope evaluation, then
Filip's palette ruling.

Concurrency: left `.claude/TASK_QUEUE.md` and `lifshitz_ref.py`
untouched (Q-4 session owns both right now; its lifshitz_ref additions
are additive-only and don't affect the screen). Committed only Q-2
deliverables + STATE + this diary.
