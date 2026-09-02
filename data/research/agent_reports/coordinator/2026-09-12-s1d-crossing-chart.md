---
tags: [coordinator, s1-d, q-113, q-37, crossing-chart, t1, t2, s1-a, s1-b, s1-c3, vc, m-04, f3]
type: agent-report (VC deliverable, frozen)
date: 2026-09-12
written: 2026-09-02 (Fable, in-session; freeze stamp 2026-09-12 00:00Z)
task: Q-113 — S1-D three-panel supply-vs-demand crossing dashboard for the 09-12 VC review
scripts: scripts/t2_s1d_dashboard.py  (`--check` = 15 pin gates, ~6 s, CPU-only, no Docker)
artifacts: data/artifacts/s1d/s1d_dashboard.{json,png};
           data/research/agent_reports/coordinator/2026-09-12-s1d-crossing-chart.png (copy embedded below)
inputs: data/artifacts/p1/demand_ceiling_all_families.json (Q-108, 12 rows + S1-B null row)
        data/artifacts/n8/t1_floor_volumetric.json (N8 record, buildable row)
        data/t2_search/boundary/{tov_mshell,poly_gamma,poly_mshell_ext}/summary.json (S1-A, 42 points)
        data/t2_search/demand/ (S1-B — ABSENT at freeze; auto-detected by the script)
        coordinator/2026-08-29-s1b-success-thresholds.md (S1-B prereg forecast + S-1 lever cap)
        simulationist/2026-08-25-s1c3-fell-heisenberg-scrutiny.md (S1-C3 CPU verdict)
compute: CPU-only, no Docker, no Octave. Nothing new computed except closed-form reference
         lines (Ford–Roman A/τ⁴, PEC π²ħc/720s³). Consolidation, not discovery.
status: FROZEN for VC review. One conditional re-freeze: if Q-112's 09-11 23:59Z re-check finds
        S1-B data, re-run the script (no code edit) and re-commit; otherwise this file stands.
---

# S1-D — the crossing dashboard (Q-113, frozen 2026-09-12 00:00Z)

## §0 Verdict box

**The crossing zone is EMPTY.** Across 15 rows — 12 T2 demand families (6 on-disk
repo optima + 6 published-literature solitons, Q-108) and 3 S1-A bounded search axes —
no configuration comes within **16.0 orders** of the zone where demand meets the
certified supply floor (Γ_ρ ≤ 12.6356). Nearest row: the Helmerich 2024 Alcubierre
*exotic control* at Γ_ρ = 28.67. Every QI-bounded family sits **70.4–77.1 orders above
its own Ford–Roman ceiling**. Neither embedded falsifier fires:

| falsifier | rule | status at freeze |
|---|---|---|
| **P1 demand test** (Q-77/Q-104/Q-108) | Γ_ρ = log₁₀(ρ_req/u\*) < 15.00, or any QI-bounded row below A/τ⁴ ⇒ FREEZE (F3 bug, not discovery) | **does NOT fire** — min Γ_ρ 28.67, min Δ above own ceiling 70.4 |
| **S1-B S-1 lever cap** (coordinator 08-29 prereg) | paired lever L = \|E⁻\|_pocket/\|E⁻\|_baseline ≤ 0.25 at ≥ 1 V_min (×4, grid-demonstrable floor at Ns ≥ 51) | **UNTESTED** — S1-B `vdb_pocket` NOT RUN (Q-112 check 1, 09-02); placeholder carries the prereg forecast Γ_ρ = 31.3–31.7 with NO number entered |

**Numbers of record untouched:** u\* = 1.4559003e7 J/m³, ship above u\* = **12.6356**,
ship above buildable = **15.24**, A = 3.717796e-62 J s⁴/m³, PEC volumetric headroom
1.85 orders (×71) at 0.7 nm, Ford–Roman-at-τ=s/c ≈ ×1.44 of PEC. All 15 pin gates PASS.

**Reading for M-04 (09-30):** the chart is consistent with, and is the visual input to,
the "wall proven on both sides" branch (Path B, Q-110). No S1 row reaches the zone; the
one unrun candidate (S1-B) is pre-registered by its own design doc to land ~31.5 orders
above supply and to move ≤ 1 order under any grid-demonstrable lever.

## §1 The dashboard

![S1-D crossing dashboard — three panels](2026-09-12-s1d-crossing-chart.png)

Full-resolution PNG and the row-level JSON: `data/artifacts/s1d/s1d_dashboard.{png,json}`.

### Panel (1) — T1 supply ladder (log₁₀ J/m³, N8 volumetric convention)

| rung | value (J/m³) | log₁₀ | source |
|---|---|---|---|
| SHIP target 700 kg/m³ | 6.291e19 | 19.80 | FILIP RULING 2026-08-19 |
| PEC ceiling @ 0.7 nm (E/A ÷ period 1.22 nm = s + t\*) | 1.036e9 | 9.02 | π²ħc/720s³; lever-roadmap "×71 volumetric" |
| Ford–Roman ceiling @ τ = 0.7 nm/c | 1.251e9 | 9.10 | A/τ⁴ (qi-analysis §1.2) |
| **Lifshitz Ir floor 0.7 nm — u\*, certified** | **1.456e7** | **7.16** | N8 `t1_floor_volumetric.json`; Q-108 constants |
| PEC ceiling @ 5 nm (÷ period 10 nm) | 3.467e5 | 5.54 | π²ħc/720s³ |
| Ford–Roman ceiling @ τ = 5 nm/c | 4.805e5 | 5.68 | A/τ⁴ |
| **Lifshitz Ir 5 nm — buildable** | **3.615e4** | **4.56** | N8 record `a_buildable` |
| dark energy (cosmological, order of magnitude) | 1.8e-9 | −8.74 | 08-25 S1-D chart |

Gaps: ship above u\* **12.6356**; ship above buildable **15.24**; PEC theorem headroom
**1.85** orders at 0.7 nm and **0.98** at 5 nm; dark energy 28.5 orders below ship. The
static Casimir rung sits at ×1.44 of its own Ford–Roman ceiling at τ = s/c — it is a
ground state, which is why it survives the τ⁻⁴ law that kills every dynamic route
(−34.7 orders at transport durations, lever-roadmap §0). T1 verdict of record (VC page
08-27): PHYSICS-CAPPED at 12.64 ± 0.4 / 15.24 orders; every supply lever P1–P8 priced
≤ 0.11 orders or closed by theorem.

### Panel (2) — T2 demand: ρ_req vs own τ against the Ford–Roman ceiling

τ_v = Δ/(0.1c) (Q-77 primary); Δ_v/Δ_c = orders above the family's own ceiling A/τ⁴ in the
two τ conventions; Γ_ρ = log₁₀(ρ_req/u\*). ▲ = positive-energy claim (ceiling is a
reference scale there, not a bound — Ford–Roman constrains negative energy only).

| # | family | ρ_req (J/m³) | Δ (m) | τ_v (s) | Δ_v | Δ_c | Γ_ρ |
|---|---|---|---|---|---|---|---|
| 1 | lentz_smoothed champion (repo) | 2.210e40 | 0.424 | 1.41e-8 | 70.4 | 66.4 | 33.18 |
| 2 | gen_alcubierre best (repo) | 2.201e39 | 4.20 | 1.40e-7 | 73.4 | 69.4 | 32.18 |
| 3 | gen_alcubierre util-opt (repo) | 2.445e39 | 4.20 | 1.40e-7 | 73.4 | 69.4 | 32.23 |
| 4 | warp_shell_tov best (repo) | 1.463e39 | 5.39 | 1.80e-7 | 73.6 | 69.6 | 32.00 |
| 5 | warp_shell_poly eos-floor (repo) | 3.062e41 | 5.00 | 1.67e-7 | 75.8 | 71.8 | 34.32 |
| 6 | warp_shell const-density D3 (repo) | 1.558e41 | 5.00 | 1.67e-7 | 75.5 | 71.5 | 34.03 |
| 7 | Lentz 2021 @ v = c ▲ | 4.267e41 | 1.00 | 3.34e-8 | 73.2 | 69.2 | 34.47 |
| 8 | Lentz 2021 @ v = 0.1c ▲ | 4.267e39 | 1.00 | 3.34e-8 | 71.2 | 67.2 | 32.47 |
| 9 | Fuchs 2024 warp shell (BM Class I) ▲ | 1.376e40 | 10.0 | 3.34e-7 | 75.7 | 71.7 | 32.98 |
| 10 | Fell & Heisenberg 2021 ▲ | 2.876e43 | 0.916 | 3.05e-8 | 74.8 | 70.8 | 36.30 |
| 11 | Helmerich 2024 Lentz-inspired | 1.204e38 | 10.0 | 3.34e-7 | 73.6 | 69.6 | 30.92 |
| 12 | Helmerich 2024 Alcubierre (exotic control) | 6.775e35 | 267 | 8.90e-6 | 77.1 | 73.1 | **28.67** |
| 13 | **S1-B vdb_pocket** | **NOT AVAILABLE** | — | — | — | — | — |

Range: Δ_v 70.4–77.1, Γ_ρ 28.67–36.30. Every demand row sits 9–17 orders **above the
ship target itself** (Γ_ρ − 12.64). The demand side has no known mechanism within 16
orders of the zone; the supply side is capped 1.85 orders above u\* by theorem. Those
two facts are the whole chart.

### Panel (3) — S1 search space

**S1-A (BOUNDED, 42 container points, 40/42 ok, 0 verify-required).** Best-of-seeds NEC
floor vs lever, plotted on a normalised log-lever axis (endpoint values annotated):

| axis | lever range | floor range (J/m³) | best | lever response | best above u\* |
|---|---|---|---|---|---|
| TOV / Mshell_t | 1e25 → 2e27 kg | 4.19e40 – 7.95e40 | 4.19e40 | 0.28 orders (monotone ↓) | 33.46 |
| POLY / Γ_p | 1.5 → 6.0 | 1.43e40 – 2.96e40 | 1.43e40 | 0.32 orders (U, min @ Γ ≈ 2.2) | 32.99 |
| POLY / Mshell_p extension (Q-27) | 3.6e27 → 8e27 kg | 1.36e40 – 1.87e41 | **1.36e40** | 1.14 orders — RISING; solver fails at 8e27 kg (compactness wall) | **32.97** |

Global S1-A floor 1.36e40 J/m³ = 33.0 orders above u\*, ~40 orders above zero. No lever
drives violation toward zero; the strongest axis terminates at a physics wall, not the
search box. Existence-proof branch NOT triggered.

**S1-B vdb_pocket (PLACEHOLDER — no number entered).** `data/t2_search/demand/` absent
at freeze (Q-112 check 1, 2026-09-02); Q-108 already emits the null row. The panel shows
the pre-registered forecast band Γ_ρ = 31.3–31.7 (baseline branch, V_min ∈ {30, 100,
300, 1000} m³, v = 0.1) and the pocket-branch penalty +2.3–2.6 orders, both from
coordinator/2026-08-29-s1b-success-thresholds.md, hatched and labelled as forecast. The
structural law behind the penalty is the design doc's own exact λ-scaling: one order of
total-energy reduction costs **two** orders of demand *density*, and density is the
binding currency against a fixed bulk supply u\*. S-1 lever cap L ≤ 0.25 is UNTESTED.
If S1-B lands by 09-11 23:59Z the script ingests `demand/**/summary.json` (points with
`lever_value`, `best_floor`, `status == ok`) and replaces the band with the curve.

**S1-C3 Fell & Heisenberg 2021 (FALSIFIED on CPU, 2026-08-25).** For any smooth
irrotational flat-slice shift (the paper's ansatz) the total Eulerian energy is exactly
zero by an integration-by-parts identity, so a positive-semi-definite ρ_E is impossible;
the m = n = 1 transcription has sign-changing ρ_E. **No container artifact exists on
disk** — the panel marks the Q-104/Q-108 reference demand row (2.88e43 J/m³, Γ_ρ = 36.3)
with the CPU verdict; nothing further is claimed.

## §2 Crossing detection

Zone := Γ_ρ ≤ log₁₀(SHIP/u\*) = 12.6356 (demand density at or below the ship target).
Scanned 15 rows (12 demand + 3 S1-A bests; S1-B would be the 16th).

| result | value |
|---|---|
| any row in zone | **NO** |
| nearest row | Helmerich 2024 Alcubierre exotic control (lit.) |
| nearest Γ_ρ | 28.67 |
| orders short of the zone | **16.03** |
| nearest S1-A row | POLY / Mshell_p ext., Γ_ρ = 32.97 (20.3 short) |

## §3 Verify-briefs (checked against the frozen record before building)

1. **"S1-A results (if in data/t1_surrogate/)"** — S1-A is a T2 campaign; its data live
   in `data/t2_search/boundary/` (tov_mshell, poly_gamma, poly_mshell_ext), not under the
   T1 surrogate directory. Only `s1a-run.log` is in `data/t1_surrogate/`. Read from the
   correct location; nothing is missing.
2. **"Lifshitz floor 0.7/5 nm"** — the volumetric numbers of record are u\* = 1.4559e7 and
   3.615e4 J/m³ (N8 stack convention, E/A ÷ period). The per-area records 2.7775e-2 J/m²
   (0.7 nm) and 4.129e-4 J/m² (5 nm) are NOT u\* and are not plotted as such (recurring
   brief artefact, Q-80/81/90/97/100/103).
3. **"PEC ceiling"** — placed in the *same* volumetric convention (÷ period) so its
   headroom reproduces the lever-roadmap's ×71 / 1.85 orders (gate G5). The per-gap
   density E_PEC/s = 1.80e9 J/m³ is the ×1.44 Ford–Roman coincidence (gate G6).
4. **"S1-B lever cap ≤ 0.25"** — S-1 in the 08-29 prereg defines L as a *ratio* of
   pocket to baseline |E⁻| (≤ 0.25 = ×4 = 0.60 orders), not "0.25 orders" as one STATE
   line paraphrases it. The chart labels the ratio definition.
5. **"S1-C3 if on disk"** — no numeric S1-C3 artifact exists; only the CPU report. The
   chart shows the Q-104 reference row with the verdict, not a container number.
6. **Freeze date vs today** — built 09-02, ten days early, per the queue's "build the
   skeleton now so S1-B plugs in" instruction; the freeze stamp is 2026-09-12 00:00Z and
   the only permitted change before then is the Q-112 S1-B re-check re-run.
7. **Prior S1-D chart** (simulationist 2026-08-25, `data/t2_search/s1d/crossing_chart.*`)
   is superseded for the VC review by this dashboard; its numbers (12.64 / 15.24 / 31.6–33.2
   / 40.2 / 57.2) all reappear here unchanged or refined by Q-108's 12-row join.

## §4 Pin gates (`python scripts/t2_s1d_dashboard.py --check`, 15/15 PASS)

G1 u\* 1.4559003e7 · G2 12.6356 · G3 15.24 · G4 A_QI 3.717796e-62 · G5 PEC headroom 1.85
(×71) · G6 F–R/PEC ×1.44 · G7 12 families · G8 P1 does not fire · G9 min Γ_ρ 28.67 ·
G10 S1-A global best 1.3638e40 · G11 campaign-1 bests 4.19e40 / 1.43e40 · G12 lever
responses ≤ 0.35 · G13 S1-B placeholder iff `demand/` absent · G14 S1-B row carries no
number · G15 crossing zone EMPTY.

## §5 Firewall

F1 no source claimed. F2 n/a. F3: every demand row is ≥ 70 orders above its own
Ford–Roman ceiling and ≥ 28.7 above u\* — a row inside the zone or below A/τ⁴ would be a
bug, and the script's G8/G15 gates fail loudly if one ever appears. F4: no dates
promised; the 09-12 freeze is a review deadline, not a physics milestone.
