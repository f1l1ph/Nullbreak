---
tags: [diary, t2, p1, qi]
date: 2026-08-29
---

# 2026-08-29 — P1 Test 2: demand vs Ford–Roman ceiling — dynamic path CLOSED

Dispatched @nullbreak-physicist (Opus, background) on the P1-T2 brief: for
every on-disk metric family, tabulate the demand triple (ρ_req, τ = Δ/(v·c),
Δ), the Ford–Roman QI ceiling A/τ⁴ at that family's own τ, and the ratio vs
the N8 supply floor; evaluate the pre-registered closure verdict. CPU-only,
no Docker. Inputs verified on disk before dispatch (P1-T1 report +
docs/qi-analysis.md §3–4).

## Result

**The pre-registered verdict FIRES on both disjuncts independently for all six
families.** Ceiling-test margins +40.4 to +45.8 orders (at each family's own
τ; ±1 decade in τ moves this only ±1.9); supply-test margins +17.0 to +19.3
orders (bars: ≥30 and ≥15). The least-demanding configuration anywhere on
disk — all 119 logged `t00_min` values scanned — is 31.40 orders above the
supply floor, still +16.4 over the bar. No supply-side lever; the dynamic
path is closed. Positive-energy solitons have no on-disk data (and ρ_req = 0
is not representable as a ratio) — reported as absent, not fabricated.

## Corrections found (all unfavourable — F3 held)

1. **The brief's "N8 supply floor (12.64 orders)" is not a demand/supply
   ratio.** 12.6356 = log₁₀(700c²/u*) — how far the supply floor sits below
   the SHIP target. The actual demand/supply ratios are Γ_ρ = 32.0–34.3.
2. **Two frozen Q-18 ledger rows were optimistic.** Polytrope and const-D3
   T₀₀ were `[est]` via a transferred |T₀₀|/|NEC| ratio, but both runs DID
   log `t00_min`; measured values are +2.706 / +2.184 orders MORE demanding.
   The ratio tracks compactness (0.058→2.465 on the D3 sweep) and was
   transferred from a diffuse shell to near-Buchdahl ones. New rule: a
   transfer constant must be shown constant along the axis it's transferred.
3. The one saturation-looking number (static floor meets ceiling at
   cτ = 2.13 nm) is structural coincidence, not a near-violation (caveat L4:
   FR bounds Minkowski-vacuum worldline samples, not static Casimir ground
   states).

## Artifacts

- Report: `data/research/agent_reports/theorist/2026-09-10-p1-test2-demand-ceiling.md`
- Script: `scripts/t2_p1_test2_demand_ceiling.py` (`--check`: 13 gates PASS,
  ~2 s; Q-18 ledger reproduced dev 0.00e+00; five `t00_min` pinned bit-exact;
  hard-refuses (rc 2) to overwrite the committed demand/T_μν artifacts)
- Artifact: `data/artifacts/p1/demand_ceiling_test2.json`
- Agent commit a33a2a1; this session committed STATE + diary separately.

## Ops note

`diary/_index.md` and `.claude/TASK_QUEUE.md` carry uncommitted lines from a
concurrent session (some pointing at still-untracked files); my index line is
added but left unstaged with them — staged only my own files.
