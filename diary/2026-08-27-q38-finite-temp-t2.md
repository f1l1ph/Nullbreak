---
date: 2026-08-27
tags: [diary, q38, t2, finite-temperature]
---

# Q-38 — finite-temperature Lifshitz at T2 demand-side scales

Extended the 2026-08-26 Matsubara machinery to µm pocket gaps and added
the missing pressure kernels (flat `_flat_P`, stack frozen-deep-stack
derivative — Q-18 conventions). 20 pins PASS, including bit-reproduction
of `e_add` on GL nodes and cross-pins against Q-18's independent pressure
integrals.

Result: the demand-vs-ceiling ratio shift at 300 K is identically 0 for
all three on-disk families (ρ_req classical GR, ceiling A/τ⁴ vacuum QI —
no T in either). Falsifier fires on the "T = 0 proven universal" branch.
The supply at pocket scale is what moves: F −9 %/−17 %/+46 % at
0.5/1/5 µm — but the +46 % at 5 µm is pure entropy (classical n = 0 TM
term); internal energy U, the T00-like quantity, is −92 % there, and the
ambient blackbody bath is 7.7× the Casimir magnitude. µm-scale supply
needs cryogenics; nm-scale floor untouched.

Verify-briefs: dispatch's "vdb_pocket" has no on-disk demand triple
(S1-B not yet run) — warp_shell substituted; "hour-scale τ" and the
"ξ_c ≈ 0.6 keV" claims corrected on the record.

Deliverables: `scripts/t2_finite_temp.py`,
`data/artifacts/q38/finite_temp_t2.json`,
`data/research/agent_reports/theorist/2026-08-27-q38-finite-temp-t2.md`.
