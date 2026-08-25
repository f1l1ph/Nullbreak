---
tags: [diary, t2, qi, stress-tensor, q18]
date: 2026-08-25
---

# Q-18 — T2 demand-side P1: full stress tensor + demand-vs-ceiling

Ran the P1 pair from the scope page (`data/vc/2026-08-26-t2-scope.md`) and
roadmap §8–9, two days ahead of the 08-27 landing date. CPU-only, ~7 s of
actual compute once written; the work was in the gates and conventions.

**P1-T1** (`scripts/t1_stress_tensor.py`): wrote the Lifshitz *pressure* as
its own direct integral (differentiating the log1p integrand analytically)
instead of finite-differencing the energy — cross-checks against −dE/ds to
5e-5 and against the PEC analytic π²ħc/240s⁴ to 0.2%. Stack gap pressure =
−dE/dd of [new plate | gap d | frozen semi-infinite stack] reusing N8's
two-sided TMM. 11-gate battery (PEC energy+pressure, FD cross-checks at all
four gaps, Ir audit pin, two N8 u-pins, stack→pair t→50 nm limit) all PASS
before any table is printed. Headline: **η = p_z/ρ̄ = 2.05–2.27 for the
pair, 2.37–2.48 in the stack** — the scope carried PEC's 3; real Ir at our
gaps sits in the vdW–retarded crossover (η = −dln|E|/dln s). Neat side
result: through-film coupling makes stack gaps *more* anisotropic than the
isolated pair.

**P1-T2** (`scripts/t2_demand_vs_ceiling.py`): demand triple for all six
on-disk family entries vs A/τ⁴ vs N8 supply. Every frozen anchor reproduced
exactly before adding anything (lentz +70.4 QI / 33.2 supply, alc +73.4,
ship legal-τ 4.93e-21 s, A to 6e-5). New structural numbers: ceiling meets
the N8 floor at τ = 7.1e-18 s = cτ 2.13 nm (static supply is already
QI-saturated at its own light-crossing scale), and the binding NEC demand is
momentum-flux-dominated (27–61× T00) — the component static Casimir supplies
exactly zero of. Alignment: +0.48–0.71 orders best case, −0.5 like-for-like.

**Verdict relayed:** negative-energy warp is closed on both supply and
demand sides; roadmap falsifier untripped (31.6 orders vs ~12 trigger);
positive-energy zero-violation solitons (S1-A/B/C3) are the only open T2
branch. Report: `data/research/agent_reports/theorist/2026-08-27-t2-demand-side.md`.

Repo notes: concurrent session landed Q-19/T1-28 mid-task (queue changed
under me — re-read before editing, per the shared-files rule); committed
only my own hunks. Added `!data/t2_demand/` to .gitignore (report-cited
artifacts, 148 KB total). `diary/_index.md` dirty/owned elsewhere → this
entry not indexed.
