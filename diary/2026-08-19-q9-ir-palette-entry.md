---
tags: [diary, t1, materials, q-9, iridium]
date: 2026-08-19
---

# 2026-08-19 — Q-9: Ir registered in the palette (MATERIAL_BLOCKS + EPS)

Executed Filip's palette ruling (the one the 2026-08-06 Ir promotion
audit §5.1 left pending): iridium is now first-class alongside
Au/Si/SiO₂ in every material registry of the Lifshitz/SCUFF stack.
CPU-only, no Docker, ~15 min.

**What was already done vs what was left.** The brief asked to "land
the Ir ε(iξ) table as data/materials/ir" — cross-checked against the
audit report and git log per standing practice: `data/materials/ir/`
(8 files), `scripts/t1_ir_eps_ixi.py`, and
`foundry/tests/test_ir_dielectric.py` were all committed 2026-08-06
(9e8a986). The genuinely open work was the registration itself:

1. **`run_t1_sweep.py` `MATERIAL_BLOCKS["Ir"]`** — the verbatim output
   of `t1_ir_eps_ixi.scuff_material_block()` (Drude wp = 1.36301e16,
   γ = 3.39944e14 rad/s + 4 oscillators at 0.68/2.7/14/73 eV), plus
   `MATERIAL_NAMES["Ir"] = "Iridium"` and a docstring row.
2. **`lifshitz_ref.py` `EPS["Ir"]`** — new `eps_ir()` with the same
   6 s.f. block constants (house convention: EPS mirrors
   MATERIAL_BLOCKS so SCUFF-vs-Lifshitz comparisons use the identical
   model). Reproduces the audit's headline |E_flat,Ir(5 nm)| =
   4.129e-4 J/m² to 4 s.f.
3. **`run_t1_sphereplate.py` `EPS_IXI["Ir"]`** — sync hazard found and
   closed: that script gates `mat` against `MATERIAL_BLOCKS` but then
   indexes its own `EPS_IXI` dict, so registering Ir in one without
   the other would have left a `--mat Ir` KeyError trap.

**Pins.** 3 new tests in `foundry/tests/test_ir_dielectric.py`:
`MATERIAL_BLOCKS["Ir"] == scuff_material_block()` (exact string — a
future `--fit` refresh cannot silently diverge from the registered
block), and both `EPS_IXI["Ir"]` and `EPS["Ir"]` within 1e-4 relative
of `eps_ir_fit` over ξ ∈ [1e13, 1e18]. Ir test file now 9 passing.

**Scope guards.** `MATERIALS` (the sweep's default run list) is
unchanged — registration ≠ scheduling; no SCUFF row is queued (the
audit's §5.4 `champion_Ir`/`flat_Ir` rows stay container-gated behind
run-002). The Au entries everywhere remain the old Drude model on
purpose: Task-A (`t1_au_eps_ixi.py`, `t1_kk_core.py`) is still
uncommitted/in-flight by its owning session 13 days on, and the
certified record ceiling remains Drude-Au 2.073e-4 until it lands —
swapping `MATERIAL_BLOCKS["Au"]` is that session's (or a follow-up
task's) call, not Q-9's. Also NOT done here (per the audit §5.3, they
belong to the ceiling-table owner after Task-A commits): the stale
§6b Si-batch premise and ×1.304 envelope-cap cleanups.

Fast suite green (see STATE for the count). Commit: single, this
work only — AGENTS.md and the untracked Task-A files left untouched.
