---
tags: [diary, q120, t1, strain, ir, sapphire, physicist]
date: 2026-09-03
---

# 2026-09-03 — Q-120 strained-Ir ε tensor on sapphire

**Done, closed.** `data/research/agent_reports/theorist/2026-09-03-q120-strain-ir-tensor.md`
(520 lines), `scripts/t1_q120_strain_tensor.py` (56/56 pins, 25 s full run),
`foundry/tests/test_q120_strain_tensor.py` (20 fast), `data/artifacts/q120/`.
Opus physicist built and committed (b037fe3); Fable dispatched, re-ran the pin
battery and both test files (32 passed), and verified §0 against STATE. CPU-only,
no Docker, no solver run, no new floor number.

## Verdict
- Q-120 is a **tensor corollary of Q-75** (2026-08-29), which already closed the
  scalar strain lever. New here: the sapphire epitaxy, a real uniaxial ε_t/ε_z,
  anisotropic Lifshitz coefficients, and the tighter +0.05 P5 gate.
- **Gate does not fire.** Corner sup over the f-sum-consistent tensor box:
  +0.00893 (coherent-misfit bracket), +0.01489 (2 %), +0.03911 (5 %). All under
  +0.05 and inside the ±0.1411 band. Nominal Δ at the misfit is −0.00148
  (adverse).
- **Falsifier does not fire.** ε_aniso at 7.58 eV = 0.0308 at the +1.2145 %
  coherent misfit; 0.10 needs +4.06 % / −3.74 %.
- Ir(111) on Al₂O₃(0001) is in **tension**, not the brief's "2–3 %", and Vo-Van
  et al. 2011 measure it **fully relaxed** — residual is thermal, ≤ 0.26 %.
- Sapphire template under the 0.52 nm film costs −0.0567 orders (−0.105 by the
  Q-70 bound), ×810 the ε gain.

## Why anisotropy cannot rescue the axis
At 0.7 nm the energy is 99.71 % TM and non-retarded, and r_TM sees the tensor
only through √(ε_t ε_z). The bond model is trace-locked, so the geometric mean is
conserved to first order; anisotropy inflates the Q-75 sup by ×1.08 only.

## Correction to Q-75's narrative (verdict unchanged)
The f-sum near-cancellation at γ ≈ 1.73 is specific to isotropic dilation. Under
(111) biaxial strain the crossing moves to γ ≈ 2.33; the nominal response is
5–8× larger and compression helps. Still ~1e-3 orders.

## Reusable
- Flat-plate→floor transfer factor measured: T = 1.1066 (two channels, 6.8e-4).
- The √(ε_t ε_z) rule pre-screens Q-118 (anisotropic materials) in one line.

## Not verified
arXiv API unreachable from this box (literature = WebSearch + Q-75 audit).
Grüneisen exponents stay CONSTRUCTED, bracket [2/3, 3]; no measured piezo-optical
coefficient exists for any elemental 5d metal.

F1–F4 clean; the only arm above +0.05 (+0.0853) violates TRK and is bug-class.
