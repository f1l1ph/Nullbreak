---
tags: [diary, t1, q-100, casimir, substrate, phonon]
type: diary
date: 2026-09-01
---

# 2026-09-01 — Q-100 cryogenic phonon substrate: NEGATIVE, CLOSED

**Task.** Q-100 (roadmap P8): can the acoustic phonons of a 4 K He/Ne/Ar
matrix around the 0.7 nm Ir stack couple into the Casimir integrand?
Falsifier |Δ| > 0.05 orders at 0.7 nm.

**Done.**
- `scripts/lifshitz_multilayer.py` extended (backward-compatible): `eps_gap`
  kwarg (non-vacuum gap medium; `None` is bit-identical to before) and a
  `DebyeSubstrate` class — Clausius–Mossotti electronic term + Debye-DOS
  acoustic-phonon term with effective charge Z*, linewidth Γ(T), plus both
  readings of κ(T) (thermal conductivity — no Lifshitz channel — and optical
  extinction). `RARE_GAS_SOLIDS` table for He_liq/He_sol/Ne/Ar.
- `scripts/t1_q100_phonon_substrate.py`: 46 gates PASS (7.2 s), full run 26 s.
  Frozen anchors reproduced (4.129282e-4 @5 nm, 2.777518e-2 @0.7 nm);
  PEC|ε_m|PEC closed form to 2.6e-5; Herglotz on all 32 substrate variants.
- 5 tests added to `foundry/tests/test_multilayer.py` (20 pass).
- Report `data/research/agent_reports/theorist/2026-09-01-q100-phonon-substrate.md`;
  artifact `data/artifacts/q100/`.

**Result.** Phonon channel is **exactly zero** for the physical case (Z* = 0 by
the acoustic sum rule for monatomic centrosymmetric lattices — one-phonon IR
activity forbidden). Granting Z* = 1: +5.9e-6 orders, Θ_D-independent
(26–120 K) and T-independent (4 vs 300 K: 2e-8). Whole-substrate effect
(electronic CM polarisability under the t* = 0.52 nm film): He +0.003, Ne
+0.009, Ar +0.015 (f-sum bracket up to +0.034) — all under the gate and all
−0.06…−0.10 orders *below* the Ir substrate the frozen comparator assumes
(Δ/Δ_baseline = 2–32 %). Literal "embedded" (gap filled): adverse −0.014
(liquid He) … −0.094 (Ar). Mechanism: Ω_p,ion²/ω_p,e² = Z*² m_e/M and
spectral weight at meV vs the 7.58 eV band median — intrinsic to "acoustic
phonon", not tunable.

**Brief corrections.** 4.129e-4 is the 5 nm record (0.7 nm = 2.7775e-2) —
fifth repetition; Θ_D(He) ≈ 26 K, Ne 75 K, Ar 92 K (not 90–120); solid He
needs ≥ 25 bar; "L&L Fluid Mechanics §72" unverifiable (Debye is Stat. Phys.
§64–66).

**Ops.** One perf bug caught: `leggauss(2000)` re-run per scalar call made a
64-node Lifshitz sweep take 60 s — nodes now cached in `__init__`
(0.01 s). No Docker, CPU-only. 12.6356 / ±0.1411 / 15.24 / u* untouched;
F1–F4 clean. Next in queue: Q-101 (Ir Heusler), Q-102 (M-03 preflight).
