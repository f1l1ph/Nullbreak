---
tags: [diary, t2, qi, ford-roman, q77, f3]
type: diary
date: 2026-08-30
task: Q-77 — T2 demand triple vs Ford–Roman crossing ceiling
---

# 2026-08-30 — Q-77: the T2 demand triple, and the branch that had no number

## What ran

CPU-only, no Docker, no solver, no network.
`scripts/t2_demand_audit.py --check` → **18 gates PASS, ~2 s**;
`--all` writes `data/artifacts/q77/t2_demand_audit.json`.
Report: `data/research/agent_reports/theorist/2026-08-30-q77-demand-crossing-audit.md`.

## What was already there, and what wasn't

The T00-currency demand table is not new — Q-18 built it, P1 Test 2 re-verified
it with two corrections. Gate **G2 reproduces all six frozen rows to 7.93e-9
orders** before anything is touched. What *was* missing:

1. **Three families never tabulated** — `warp_shell_aniso` (λ sweep, Ns=17) and
   the two Ns=41 rows in `eos_ns41_check.json`, which are the
   highest-resolution T₀₀ on disk. All three land **inside** the frozen
   32.00–34.32 band (33.15 / 34.07 / 34.17), which is the point: the frozen
   verdict was not an artifact of which six families got picked.
2. **The positive-energy-soliton branch had no demand number at all.** P1 Test 2
   §0.4 said "no such family on disk" — correct for a ρ_req = 0 soliton, but it
   left S1-A's *measured* bounded floor off the ledger entirely. That floor is
   the branch's demand number, and it now has a wall and a duration attached:
   **1.4312e40 J/m³ over Δ = 6.945 m for τ = 2.317e-7 s = 32.07 orders above
   the NEC-currency Casimir supply.**

## The rule I had to write down before I could add those rows

The S1-A floors are `nec_min` — the **null** contraction. Ford–Roman bounds a
**timelike**-worldline sample. And there is no non-trivial null-contracted QEI
in four dimensions (Fewster & Roman, PRD 67, 044003 (2003)). So a NEC number
cannot be divided by A/τ⁴ and called a violation ratio.

The tempting move — convert via |T₀₀|/|NEC| — is the exact move P1 Test 2
corrected: that ratio spans ×42 on the D3 compactness sweep alone and 0.0135–6.01
repo-wide. So Table B gets a triple and a *supply* comparison and no QI ratio,
gate **G5d** enforces it structurally, and §3.1 gives a bracket whose honest
content is its width (73.2–76.0 orders), not any point inside it.

A related thing I found and did *not* use, because it cuts the permissive way:
`wec_min == nec_min` to the last digit in every on-disk run, i.e. Warp Factory's
worst-case timelike observer saturates the null limit at the top of its boost
range. For a boosted observer the density grows as γ² but the bound loosens as
γ⁴ — so the maximally-boosted observer is *less* constraining than the static
one. Pfenning–Ford's Eulerian observer is both the standard choice and the
stricter one.

## The thing worth remembering

I went looking for how sensitive the answer is to τ and found something better.
The demand density in an Alcubierre-class wall is ρ ≈ (c⁴/8πG)(v²/4)/Δ² —
**mass-independent**. You cannot lower it by shrinking the ship. So the project's
700 kg/m³ figure and a metre-scale wall are not two views of the same
configuration; they are incompatible. Pin ρ_req = 700 kg/m³ at v = 0.1 and the
wall has to be **1.383e10 m — 0.092 AU** — with τ = 461 s and a **91.9-order**
QI gap. Twenty-one orders *worse*, because the QI punishes duration as τ⁴.

Which reframes the whole ledger. Every on-disk family demands 19.4–21.7 orders
*more* than 700 kg/m³ (the champion wants 2.46e23 kg/m³). The 12.64/15.24
numbers measure a supply floor against a nominal target that no metric on disk
actually asks for. The metric-derived gap is **32–34 orders** — Filip's
2026-08-19 ruling puts that in the portal band, not the ship band. Thin walls
are forbidden by ~70 orders, thick walls by ~92, and the ship figure only exists
at the thick end.

## Discipline notes

- **τ convention**: τ₀ = Δ/(vc) per qi-analysis §2.1, not the brief's Δ/(γvc) —
  which is −0.0087 orders anyway (G7), and with unit lapse the Eulerian
  observer's proper time *is* coordinate time, so no γ belongs there at v = 0.1.
- **Nothing invented for S1-B.** `vdb_pocket` is implemented but has never run;
  no ρ_req, no τ, no row. Same for a genuine zero-violation soliton: the ratio
  would be undefined, not small.
- Every movement found this session went the unfavourable way: the Ns=41 rows
  raise demand +0.40/+0.25 orders over their Ns=21 counterparts.
- 12.6356 / 15.2407 / u\* untouched. F1–F4 clean.
