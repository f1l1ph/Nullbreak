---
tags: [diary, t1, t2, stress-tensor, q103]
date: 2026-09-01
---

# 2026-09-01 — Q-103: P1 Test 1, fourth time, and what the fourth pass added

The brief asked for the full Casimir T_μν of the Ir/vacuum pair at four gaps
with a "ξ_c ≈ 141 eV transport window" and a falsifier "p_z ≥ ρ → halt". Before
dispatching I checked the record: P1 Test 1 has been run three times (Q-18
`t1_stress_tensor.py`, P1 08-29, Q-76 08-30), η = p_z/ρ is frozen at
2.05–2.27 for 0.7–5 nm, and 141 eV is the sixth recurrence of the Q-80
artefact (it is simply c/2s at 0.7 nm; 0.24 % of the integrand). So the
dispatch to the physicist was framed as an extension — the 50 nm row and the
frequency-resolved anisotropy — with the Q-76 rows as gates.

Result (`data/research/agent_reports/theorist/2026-09-03-p1-stress-tensor.md`,
`scripts/t1_q103_stress_tensor.py`, 37/37 gates, 7 s, re-run by me): Q-76
reproduced to ≤ 1.9e-5; 50 nm gives η = 2.589, E/E_PEC 0.435, still
mid-crossover at 0.36 λ_p. The spectral result is the genuinely new bit:
η(ξ) → 1 + ξ/ξ_c at high ξ (50 nm @141 eV: 72.5, predicted 72.6), and
η(ξ→0) = 2.0000 — the non-retarded exponent. The integrated "3" is a
retarded-limit property only.

Falsifier: under the repo sign convention p_z < ρ everywhere, so it never
fires; under the magnitude reading it fires everywhere, but also for
Brown–Maclay PEC plates, so it is textbook. "Stress architecture differs from
metric-design assumptions" was established on 08-29. No halt. P1 stays SPENT.

One corollary worth writing down: shifting η means moving weight *below* the
crossover — the opposite direction from every 141 eV brief since Q-80 — and
it is not a lever anyway, because the √3/2 shape ceiling is η-independent.

Frozen 12.6356 / ±0.1411 / 15.24 untouched. Deliverables committed by the
agent (b71ff37); bookkeeping in a separate commit.
