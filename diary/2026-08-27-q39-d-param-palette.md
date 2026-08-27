---
date: 2026-08-27
task: Q-39 — Feibelman d-parameter reflection-plane palette {Au, Si, SiO₂}
type: diary
---

# Q-39: the reflection-plane systematic, palette-wide

Extended P2's Ir-only d-parameter analysis to the fab palette by reusing the
P2 machinery byte-unchanged (`E_flat_dpar` takes ε as an argument — the whole
job was widening the material axis and doing the literature honestly).

**Verdict: falsifier fired on its UNIFORM branch.** For |d⊥| = 1 Å, d∥ = 0,
the strict dispersion-free equivalent rigid shift is Au 0.089 / Ir 0.084 /
Si 0.082 / SiO₂ 0.064 nm — all inside the rigid ±0.1 nm proxy, none near the
±0.15 trigger. Better: it is a theorem, pinned pointwise (Q2) — δ_TM/d⊥ ∈
(0,1) for ANY local ε — so the proxy is a rigorous upper bound
material-independently, conditional only on the amplitude class.

Things I did not expect going in:

* **Au is the widest member, not Ir** (TM weight 0.874 vs 0.825), and KK
  dispersion barely helps it (×0.68 vs Ir's ×0.43) — pure-Drude Au carries
  its Casimir energy at low ξ/ω_p where d⊥(iξ) hasn't decayed. P2's
  dispersive-band tightening is genuinely Ir-flavoured; the rigid proxy is
  what transfers.
* **Si predicts its own amplitude**: hydrodynamic z0 = −β/ω_p = −0.64 Å
  [calc], with ω_p(valence) = 16.6 eV landing exactly on the measured EELS
  plasmon. δ_eq = +0.047 nm, one-sided down, gap-flat.
* **SiO₂'s local limit — the field-wide unexamined default (roadmap has zero
  occurrences of "insulator" in its Feibelman sections) — is now priced**:
  smallest coupling weight on the palette (0.635), < 0.1 nm even at 1.5 Å.
* **The Au amplitude condition is the weak link**: ALP-RPA says sub-Å below
  3 eV (direct, published calc), but Zhu 2025's measurement reaches −10 to
  −15 Å near resonance with σ ≈ 5 Å and a text-vs-figure sign tension the
  researcher sweep caught. Pre-registered reopening condition recorded: a
  confirmed multi-Å Au d⊥(iξ) flips the metals to material-specific bounds.
  Figshare 13772371 is STILL 403 (3 ways) — the cheapest closure remains a
  blocked download.

Deliverables: `scripts/t1_q39_dparam_palette.py` (10 pins PASS ~19 s, incl.
bit-exact Ir cross-pin vs the committed P2 artifact),
`data/artifacts/q39/d_parameter_palette.json`, report
`data/research/agent_reports/theorist/2026-08-27-q39-d-param-palette.md`.
Fast suite 237 passed. No number of record moved; no frozen doc edited.
Queue Q-39 → DONE (edit left uncommitted, T1-26 precedent). `diary/_index.md`
dirty/owned elsewhere — not indexed.
