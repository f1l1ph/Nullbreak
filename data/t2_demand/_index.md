# data/t2_demand — T2 demand-side alignment deliverables (Q-18 / P1)

Artifacts of the P1 demand-side computation (scope:
`data/vc/2026-08-26-t2-scope.md`; report:
`data/research/agent_reports/theorist/2026-08-27-t2-demand-side.md`).

- `t1_stress_tensor.json` — P1-T1: full Casimir stress tensor (ρ, p_∥, p_z,
  anisotropy η, NEC combinations) for the flat Ir pair and the N8 stack at
  s ∈ {5, 2.5, 1, 0.7} nm. Producer: `scripts/t1_stress_tensor.py`
  (11-gate battery must pass before the table is emitted).
- `demand_vs_ceiling.json` / `.png` — P1-T2: demand triple (density,
  duration, wall thickness) for every T2 family on disk vs the Ford–Roman
  ceiling A/τ⁴ vs the N8 supply floor/buildable lines. Producer:
  `scripts/t2_demand_vs_ceiling.py`.
