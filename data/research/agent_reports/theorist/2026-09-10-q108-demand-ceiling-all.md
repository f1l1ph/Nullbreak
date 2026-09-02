---
tags: [theorist, t2, demand, qi, ford-roman, p1, q108, consolidation, f3]
type: analysis
status: complete
date: 2026-09-02
task: Q-108 — P1 Test 2 demand-ceiling audit, ALL T2 families (repo + literature)
scripts: scripts/t2_demand_ceiling_all_families.py
artifacts:
  - data/artifacts/p1/demand_ceiling_all_families.json
  - data/artifacts/p1/demand_ceiling_all_families.png
inputs:
  - data/artifacts/p1/demand_ceiling_test2.json   # Q-77, six repo families
  - data/artifacts/p1/soliton_demand_audit.json   # Q-104, six literature rows
  - docs/qi-analysis.md §1.2                      # A = 3.717796e-62 (FROZEN)
  - data/t2_search/**/*.json                      # 119 logged |t00_min|
---

# Q-108 — demand vs the Ford–Roman ceiling, all T2 families on one axis

## §0 Verdict

**One line.** Twelve T2 configurations — the six on-disk repo optima and the
six published-literature soliton rows — now sit on a single axis in a single
sampling convention: every one demands **28.7 – 36.3 orders** more energy
density than the certified supply floor u\*, and every QI-bounded one sits
**70.4 – 77.1 orders above its own Ford–Roman ceiling**. The thirteenth row,
S1-B `vdb_pocket`, is **NOT AVAILABLE — campaign not run as of 2026-09-02**;
no number is invented for it.

**This is consolidation, not discovery.** Every density in the table already
existed in a committed artifact. What is new is only the *join*: Q-77's six
repo rows and Q-104's six literature rows re-expressed in the same two τ
conventions, so the margins are directly comparable for the first time.
No solver ran, no Docker, no GPU. 25 gates PASS in 2.6 s.

## §1 Verify-briefs

**1.1 — Q-77 precedent honoured, not re-litigated.** The dispatch asks for a
"demand-ceiling audit"; that audit exists for the repo families as
**Q-77 / P1 Test 2 (2026-08-29)**, `scripts/t2_p1_test2_demand_ceiling.py`
→ `data/artifacts/p1/demand_ceiling_test2.json`. Q-108 does **not** recompute
those densities: it *reads* them and gates on reproducing the frozen table to
≤ 0.05 orders (G3a–G3e, measured max deviation **0.0432** orders against the
brief's rounded quotes and **0.00e+00** against the artifact's own stored
margins). Q-104's six literature rows are read the same way from
`data/artifacts/p1/soliton_demand_audit.json` and reproduced to
**0.00e+00 / 7.9e-9 orders** in Q-104's own τ = Δ/c convention (G5a/G5b).
The robustness-floor scan is **imported verbatim** from the Q-77 script
(`scan_all_t00`) rather than re-implemented.

**1.2 — brief correction (path).** The dispatch guessed the "roadmap §2
(Ford–Roman wall)" was `2026-09-05-next-lever-roadmap.md` or something under
`docs/`. It is neither. The only file in the repo containing the heading
**"§2 The Ford–Roman wall, quantified — the load-bearing new arithmetic"** is
`data/research/agent_reports/theorist/2026-08-26-lever-roadmap.md`, line 112.
That is the citation of record; `2026-09-05-next-lever-roadmap.md` discusses
the wall in its P1 section but does not carry that heading.

**1.3 — brief nuance (Alcubierre control band).** The dispatch quotes Q-104's
Alcubierre-control ratio as "73.1–73.3". That band belongs specifically to
Q-104's **τ_R = R/c** column (`log10_gap_QI_tau_R` = **73.2618**). Q-104's
τ_Δ = Δ/c column for the same row is **73.0572**, just outside the quoted band,
and the Q-108 primary convention τ = Δ/(0.1 c) gives **77.06**. Gate G6 is
written against the τ_R value the band actually describes, and prints the
other two so the convention cannot be silently swapped. All three are inside
Q-77's frozen 70.4–75.8 band except the τ = Δ/(0.1c) reading, which is *above*
it — because this row's Δ = 266.67 m is far larger than any repo wall, which
pushes τ up and the ceiling down. Noted, not a discrepancy.

**1.4 — S1-B confirmed absent, not assumed.** `data/t2_search/demand/` does
not exist (checked at runtime, gate G10); there is no `family-*vdb*`
directory under `data/t2_search/`; the only on-disk `vdb_pocket` code is the
unexecuted driver (`scripts/s1b_debug_dump.py`, `ignition/tests/test_s1_vdb.py`).
`data/t2_search/qi_winners_eval.json` holds Q-77-era t00_min, **not** S1-B
output. Row emitted with nulls; the script still exits 0.

**1.6 — brief nuance (sensitivity slope).** The dispatch restates Q-77 as
"ceiling margins shift only ±1.9 orders per ±1 decade in τ". The ±1.908 figure
is Q-77's **τ₀/3 … 3τ₀** bracket, i.e. ±log₁₀(3⁴). Per **decade** the τ⁻⁴ law
gives exactly **±4.00** orders — as the τ = Δ/c column of §3 demonstrates
directly (every margin falls by exactly 4.00). Same law, different bracket;
the decade figure is the one quoted here because Q-108 spans Δ = 0.42 m to
267 m.

**1.5 — frozen invariants untouched.** 12.6356 / ±0.1411 / 15.24 / u\* /
A = 3.717796e-62 are read, gated, and not edited. `docs/qi-analysis.md`,
`STATE.md` and both roadmaps were opened read-only.

## §2 Method

For every family with a published or measured wall thickness Δ and peak
required density ρ_req:

| quantity | definition | source |
|---|---|---|
| primary τ | τ_v = Δ / (0.1 c) | Q-77 convention (wall transit at the repo's uniform search speed v = 0.1 c) |
| secondary τ | τ_c = Δ / c | Q-104 convention (light-crossing of the wall) |
| ceiling | \|ρ_QI(τ)\| = A/τ⁴, A = 3ħ/(32π²c³) = 3.717796e-62 J s⁴/m³ | `docs/qi-analysis.md` §1.2, FROZEN |
| margin_ceiling | log₁₀( ρ_req / (A/τ⁴) ) | "orders above ceiling" |
| margin_supply | Γ_ρ = log₁₀( ρ_req / u\* ), u\* = 1.4559003e7 J/m³ | N8 certified supply floor |

**Currency rule carried from Q-77 §0 and Q-104.** Γ_ρ = log₁₀(ρ_req/u\*) is a
*demand/supply* ratio. The frozen **12.6356** is log₁₀(700 c²/u\*), a
*supply-vs-ship-target* distance. They are different quantities and are never
added.

**QI-boundedness rule carried from Q-104.** Ford–Roman constrains **negative**
energy. The four rows whose papers claim a purely positive stress-energy
(Lentz 2021 ×2, Fuchs 2024, Fell–Heisenberg 2021) are flagged
`qi_bounded: false`; for them the A/τ⁴ column is a **reference scale, not a
violation ratio** (gate G7a). The six repo rows and the two Helmerich 2024
rows carry a measured/derived negative T₀₀ and are QI-bounded.

## §3 Results — all families, primary convention τ = Δ/(0.1 c)

Sorted by Γ_ρ descending. Full precision in the artifact.

| family | group | ρ_req (J/m³) | Δ (m) | τ (s) | \|ρ_QI(τ)\| (J/m³) | orders above ceiling | Γ_ρ | QI-bounded |
|---|---|---|---|---|---|---|---|---|
| Fell–Heisenberg 2021 | lit | 2.8760e43 | 0.916 | 3.054e-08 | 4.271e-32 | 74.83 | **36.30** | no (+E claim) |
| Lentz 2021 @ v=c | lit | 4.2675e41 | 1.000 | 3.336e-08 | 3.003e-32 | 73.15 | **34.47** | no (+E claim) |
| warp_shell_poly eos-floor | repo | 3.0619e41 | 5.000 | 1.668e-07 | 4.805e-35 | 75.80 | **34.32** | yes |
| warp_shell const-density D3 | repo | 1.5580e41 | 5.000 | 1.668e-07 | 4.805e-35 | 75.51 | **34.03** | yes |
| lentz_smoothed champion | repo | 2.2105e40 | 0.424 | 1.414e-08 | 9.292e-31 | 70.38 | **33.18** | yes |
| Fuchs 2024 warp shell | lit | 1.3763e40 | 10.000 | 3.336e-07 | 3.003e-36 | 75.66 | **32.98** | no (+E claim) |
| Lentz 2021 @ v=0.1c | lit | 4.2675e39 | 1.000 | 3.336e-08 | 3.003e-32 | 71.15 | **32.47** | no (+E claim) |
| gen_alcubierre util-opt | repo | 2.4451e39 | 4.197 | 1.400e-07 | 9.679e-35 | 73.40 | **32.23** | yes |
| gen_alcubierre best | repo | 2.2010e39 | 4.197 | 1.400e-07 | 9.679e-35 | 73.36 | **32.18** | yes |
| warp_shell_tov best | repo | 1.4628e39 | 5.386 | 1.797e-07 | 3.569e-35 | 73.61 | **32.00** | yes |
| Helmerich 2024 Lentz-inspired | lit | 1.2039e38 | 10.000 | 3.336e-07 | 3.003e-36 | 73.60 | **30.92** | yes |
| Helmerich 2024 Alcubierre control | lit | 6.7751e35 | 266.667 | 8.895e-06 | 5.939e-42 | 77.06 | **28.67** | yes |
| **S1-B `vdb_pocket`** | repo | **NOT AVAILABLE** | — | — | — | — | — | — |

**Secondary convention τ = Δ/c** (Q-104's; reproduces Q-104 exactly). Margins
drop by exactly 4·log₁₀(10) = 4.00 orders relative to τ = Δ/(0.1 c), since the
ceiling goes as τ⁻⁴: range **66.38 – 73.06** orders above ceiling
(lentz_smoothed champion lowest, Alcubierre control highest). Γ_ρ is
τ-independent and unchanged.

**Ranges.** margin_ceiling(τ_v) **70.38 – 77.06** orders; Γ_ρ **28.67 – 36.30**
orders. Least demanding row on the supply axis: the Helmerich 2024 Alcubierre
control, still **28.67** orders above u\*.

**Robustness floor (independent of the twelve rows).** Scanning all
**119** logged `t00_min` entries under `data/t2_search/`, the single
least-demanding negative energy density anywhere on disk is
**3.6560e38 J/m³** (`data/t2_search/boundary/poly_mshell_ext/nec_boundary_vs_bulk.json`
`/tests/A_direct_positional/rows[2]`), Γ_ρ = **31.40** — reproducing Q-77's
frozen floor exactly.

**Sensitivity.** Because the ceiling is A/τ⁴, every margin_ceiling moves by
exactly **±4.00 orders per ±1 decade in τ**. (Q-77's quoted "±1.9 orders per
decade" is its narrower τ₀/3 … 3τ₀ bracket, ±log₁₀(3⁴) = ±1.908; both are the
same τ⁻⁴ law, quoted over different brackets. The wider decade figure is
stated here because Q-108 spans Δ from 0.42 m to 267 m.)

## §4 S1-B — not available

`vdb_pocket` (S1-B, split-shell pocket family) **has never run**.
`data/t2_search/demand/` does not exist as of 2026-09-02; there is no
`vdb_pocket` result directory anywhere under `data/t2_search/`. Its row is
emitted with `rho_req: null` and
`status: "NOT AVAILABLE -- campaign not run as of 2026-09-02"`. Per its own
pre-registration (`data/research/agent_reports/coordinator/2026-08-29-s1b-success-thresholds.md`)
it lands on the S1-D chart 2026-09-12 and is labelled "not run" if the
container is incomplete — a labelled result, not a slip — with
prob(Γ_ρ < 12.6) ≈ 0. **No number is entered here.** The graceful halt is
scoped to this row only; the script exits 0.

## §5 Plot

`data/artifacts/p1/demand_ceiling_all_families.png` — left panel log–log
ρ_req vs τ = Δ/(0.1 c): the black A/τ⁴ ceiling line, the green u\* supply
floor, the olive 700 kg/m³ ship target, and the twelve families as numbered
markers (filled = QI-bounded, **hollow = published positive-energy claim, not
QI-bounded**; squares = repo, circles = literature), with a numbered key
carrying both margins. Right panel: paired horizontal bars, orders-above-
ceiling and Γ_ρ per family, with the Γ_ρ = 15 freeze bar marked. The visual
content of the left panel is that all twelve points sit in a single tight
cluster ~70 orders *above* a ceiling line that is itself ~40 orders *below*
the supply floor.

## §6 Gates — 25/25 PASS (2.6 s, CPU-only)

| gate | asserts | result |
|---|---|---|
| G1a/G1b | A_QI bit-identical to the Q-77 and Q-104 artifact constants | exact |
| G1c/G1d | A vs qi-analysis §1.2 printed 3.717796e-62; coefficient 3/(32π²) | 6.3e-8 / <1e-12 |
| G2a/G2b | u\* = 1.4559003e7 to 1e-4; consistent with Q-104's u_star_N8 | PASS |
| G2c | log₁₀(700c²/u\*) = 12.6356 UNTOUCHED | 12.6356 |
| G3a–G3d | six frozen Q-77 rows: ρ_req, τ₀, orders-above-ceiling ≤ 0.05, Γ_ρ ≤ 0.05 | 2.3e-5 / 2.4e-4 / **0.0432** / 0.0048 |
| G3e | Q-77 artifact's own stored margins reproduced bit-close | 0.00e+00 |
| G4 | \|ρ_QI\| lentz champion = 9.291909e-31 to 1e-5 | 9.2919094e-31, dev 4.7e-8 |
| G5a/G5b | six Q-104 rows: τ=Δ/c gaps and log10_gap_N8 reproduced ≤ 0.05 | 0.00e+00 / 7.9e-9 |
| G6 | Q-104 Alcubierre control in 73.1–73.3 (τ_R convention) | 73.2618 |
| G7a/G7b | 4 positive-energy rows flagged `qi_bounded: false`; 6/6 repo rows QI-bounded | PASS |
| G8a | **F3 direction**: every QI-bounded row ABOVE its ceiling | min 70.38 orders |
| G8b | **F3 freeze bar**: every row Γ_ρ ≥ 15.00 | min 28.67 orders |
| G8c | ceiling scales exactly as τ⁻⁴ | ratio 81.000000000 |
| G9a/G9b | 119 logged t00_min, least-demanding Γ_ρ = 31.40, ≥ 15 | PASS |
| G10 | S1-B NOT AVAILABLE, `data/t2_search/demand/` absent, no number, exit 0 | PASS |

## §7 Firewall

**F1** — no energy source is claimed anywhere; the Ford–Roman relation is used
only as an upper **bound** on how much negative energy a sampled worldline may
see. **F2** — no thrust claim; this report contains no dynamics. **F3** — the
~70–77-order **excess** over the ceiling is the **EXPECTED, frozen** result
(Q-18 → Q-77 → Q-104) and is reported as such, not as a violation-discovery.
The trip conditions are the inverse: a metre-scale QI **compliance** report, or
any Γ_ρ **< 15.00**, would be a **bug and a freeze condition** (gates G8a/G8b,
armed, never fired). For the four positive-energy literature rows the ceiling
column is a reference scale only — testing a positive peak against a
negative-energy bound would itself be F3-adjacent. **F4** — no date is
promised for anything; the only dates here are scheduled internal reviews.

## §8 Status

Consolidated table **frozen 2026-09-09 for S1-D**. The one open cell is S1-B
`vdb_pocket`, due on the S1-D chart 2026-09-12; when it lands it is a one-line
addition to `FAMILIES` in the script and a re-run. Nothing in this report
supersedes Q-77 or Q-104; both stand, and this is their join.

No new physics claim is made. Every number above traces to
`data/artifacts/p1/demand_ceiling_all_families.json` and, through it, to a
committed Q-77/Q-104 artifact or a live scan of `data/t2_search/`.
