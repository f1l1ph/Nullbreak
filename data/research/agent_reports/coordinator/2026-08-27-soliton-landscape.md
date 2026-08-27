---
tags: [coordinator, literature, t2, warp, soliton, demand-side, s1]
type: agent-report (literature scan)
date: 2026-08-27
task: literature scan — positive-energy warp / soliton publications 2024–2026,
      demand specs (rho_req, tau, wall thickness) per family, falsifier check
      against the N8 supply floor
inputs: simulationist/2026-08-26-s1a-continuation.md (Q-27),
        theorist/2026-08-26-lever-roadmap.md (§1, §7.4),
        coordinator/2026-08-25-literature-watch.md + litwatch-001/litwatch-4-warp.md,
        docs/qi-analysis.md, STATE.md
sources: arXiv API (`all:"warp drive"`, `all:"warp soliton"`, `all:"warp shell"`,
        `all:"warp bubble"`, `abs:"warp" AND abs:"energy conditions"`,
        `abs:"Casimir" AND abs:"warp"`), INSPIRE-HEP literature API.
        29 arXiv records with "warp drive" dated ≥2024-01-01; full corpus swept.
compute: CPU-only, no Docker, no solver runs. Every derived number is
         closed-form arithmetic reproduced in §6.
status: delivered — no frozen doc edited, no number of record changed
---

# Soliton landscape scan 2024–2026 — demand specs and falsifier check

## §0 FALSIFIER CHECK — **NOT TRIPPED. NO ESCALATION.**

**Trigger:** any new family whose demand lands **<20 orders** above the N8
supply floor u\*(0.7 nm) = 1.4559e7 J/m³, i.e. **below 1.456e27 J/m³**.

**Result: nothing comes close.** The lowest demand number derivable from any
2024–2026 publication is **7.70e35 J/m³ = 28.72 orders** above the floor
(Clough–Dietrich–Khan Alcubierre evolution at its own quoted km reference
scale, v = 0.1). Every other family is 33 ± 0.4 orders. The trigger level
1.456e27 J/m³ is **8.7 orders below the best thing in the literature.**

**And the one scaling knob that lowers ρ_req is self-closing.** Alcubierre-class
wall density goes as ρ ≈ (c⁴/8πG)(v²/4)/Δ², so a bigger bubble is cheaper per
unit volume. Driving ρ_req down to the 20-order trigger at v = 0.1 requires
bubble radius **R ≈ 2.30e7 m (3.6 Earth radii)** with a **2.88e6 m wall** — at
which point the wall-crossing sampling time is τ = 0.096 s and the Ford–Roman
ceiling A/τ⁴ = 4.39e-58 J/m³, so the **QI violation grows to 84.5 orders**
(vs 68–75 for the repo's metre-scale optima, `docs/qi-analysis.md`). The
demand-side "make it bigger" lever trades supply orders for QI orders at a
worse exchange rate than 1:1. Closed, quantitatively, here.

**Verdict line: nothing found alters the ~30-order portal gap or the
~15-order ship gap. Neither moves by any amount.**

---

## §1 What is genuinely new since the 2026-08-25 literature watch

The 08-25 scan (litwatch-001, scan 4) covered the Rodal / Le / Barzegar-Vigneron /
Garattini-de-Sitter / Celmaster cluster and ruled ALL CLEAR. This scan swept the
full 2024-01-01→2026-08-27 arXiv window (29 "warp drive" records) and found
**seven items the 08-25 scan did not touch**, plus the first **priced demand
triples** for the family the repo has actually been simulating.

**No new positive-energy *family* was found.** The positive-energy branch is
still exactly three constructions, all 2021–2024: Lentz 2021 (triply refuted),
Bobrick–Martire 2021, Fell–Heisenberg 2021 (arXiv:2104.06488, already queued as
S1-C3), plus their one descendant, Fuchs et al. 2024. What is new is
**quantification, criticism, and dynamics** — not new topologies.

---

## §2 Demand table

Supply floor of record: **u\*(0.7 nm) = 1.4559e7 J/m³** [N8]. All orders are
log₁₀(demand / that floor). "Δ" = wall / shell thickness. `[calc]` = derived
here from the paper's own quoted parameters (§6); `[paper]` = quoted directly.

| family / paper | arXiv | ρ_req (J/m³) | τ | Δ | orders vs N8 floor |
|---|---|---|---|---|---|
| **Fuchs et al., constant-velocity physical warp shell** (CQG 41, 095013) | 2405.02709 | **1.3763e40** mean shell energy density `[calc]` from R₁ = 10 m, R₂ = 20 m, M = 4.49e27 kg `[paper]` | δt = 7.6 ns `[paper]`; shell light-crossing 1.33e-7 s `[calc]` | **10 m** `[paper]` | **32.98** |
| **Clough, Dietrich & Khan, Alcubierre NR collapse** | 2406.02466 | **7.70e35** at R = 1 km, v = 0.1 `[calc]`; 3.08e36 at v = 0.2; scales as 1/R² | wall-crossing Δ/(vc) = 4.17e-6 s `[calc]`; sim time unit 3.33 µs at R = 1 km `[paper]` | **R/σ = 125 m** at R = 1 km (σ = 8 `[paper]`) | **28.72** (v = 0.1) |
| Le, source-consistent warp shells (600-config scan) | 2605.25417 | **not quoted** — paper reports energy-condition *margins*, dimensionless, not densities | not quoted | scanned over compactness & thickness, values not tabulated in abstract | n/a |
| Le, steering without exotic matter (Kinnersley photon-rocket exterior) | 2606.22531 | **not quoted** — existence/bounds paper (2m/R < 24/25, Tsiolkovsky constant 3) | not quoted | not quoted | n/a |
| Buchert & Frackowiak, novel realizations (Universe 12, 132) | 2605.03653 | **not quoted** — covariant framework + Szekeres class II; finds *generic instability* of the warp field | n/a | n/a | n/a |
| Barzegar & Buchert, restrictions & improvements (Universe 11, 293) | 2407.00720 | **not quoted** — critique of the restrictions (flow-orthogonality, flat spatial Ricci, 1-D velocity) | n/a | n/a | n/a |
| Garattini & Zatrimaylov, warp drive + Schwarzschild (PLB 856, 138910) | 2408.04495 | **not quoted as a density** — relief is *fractional*, conditional on v cos ψ < −½√(R_G/r), i.e. the drive must fall toward a black hole | n/a | n/a | no orders claimed |
| Lentz & Felton, emissions from positive-energy bubbles | 2405.19381 | **not quoted** — technosignature motivation paper, proposes a simulation programme | n/a | n/a | n/a |
| Fell & Loeb, radiative signatures (zero-ADM-mass drives) | 2608.10800 | **not quoted** — observational-constraint paper; >1 TW luminosity for aircraft-scale bubble at ≥0.1c | n/a | aircraft-scale (not tabulated) | n/a |

**Repo anchors for comparison:** S1-A PolyWarpShell floor 1.3638e40 J/m³ =
**32.97 orders** [Q-27]; `lentz_smoothed` champion 2.2105e40 J/m³ = **33.18
orders** [`docs/qi-analysis.md`]. Ship anchor 700 kg/m³ = 6.291e19 J/m³ =
12.64 orders.

---

## §3 The two findings that matter for S1

### 3.1 The literature independently confirms the S1-A floor to 0.9 %

The Fuchs shell's **own quoted parameters** give a mean shell energy density of
**1.3763e40 J/m³** `[calc]`. The S1-A campaign's best-of-seeds NEC-violation
floor over the entire mass axis is **1.3638e40 J/m³** [Q-27, `poly_mshell_ext/`].
Agreement **0.9 %**, from two completely independent routes (their published
R₁/R₂/M vs our CMA-ES search over the Warp Factory `PolyWarpShell` builder).

**This is a free, strong validation of the S1-A number of record.** It says the
S1-A floor is set by the *shell's own stress-energy scale*, not by a search
artefact, a grid choice, or a box edge — which is exactly what Q-27's "the mass
axis terminates at a physics wall" verdict claimed on internal evidence alone.
Recommend the S1-A owner record 1.3763e40 J/m³ (arXiv:2405.02709) as the
literature cross-anchor.

### 3.2 The compactness wall S1-A hit is the literature's wall, not our harness

Fuchs's shell mass density is **1.5313e23 kg/m³ = 6.66e5 × nuclear saturation**
(2.3e17 kg/m³) `[calc]`, with 2GM/c² = 6.67 m inside R₁ = 10 m (compactness
2GM/R₂c² = 0.333). Fuchs et al. say so themselves in their own words: *"the
amount of mass is limited by the shell radius and thickness so as not to produce
an event horizon within the shell (R_shell > 2GM_shell/c²), so only a limited
amount of energy density can be added"* (§5.2, arXiv:2405.02709).

That is a verbatim independent statement of Q-27's finding — the TOV `findK`
bracketing failures at 5.4–8e27 kg and the P4 Γ-migration (compactness–EOS
trade-off) are the **published family's own stated limit**, reached from the
other side. Q-27's "terminated by physics, not by the search box" verdict is
now literature-corroborated. No re-run needed.

### 3.3 Flag F-3 (08-25 scan) is now PARTIALLY RESOLVED — actionable, cheap

08-25 flag F-3 was the tension between our S1-A "still violates NEC/WEC" and
Fuchs's "satisfies all energy conditions". **Le, arXiv:2605.25417 resolves the
direction:** an independent frame-independent verification of the Fuchs shell
finds **interior compliance (0 of 13 interior probes violate)** but
**Hawking–Ellis Type IV violations in the smoothing tail beyond the nominal
shell**; the same boundary deficit appears in a shift-free S-shell and survives
the static v₀ = 0 limit, tying it to the *transition geometry*, not the shift.
A 600-configuration frame-independent scan over compactness and thickness
yields no fully admissible configuration.

**Action for the S1-A owner (CPU-only, no container):** the existing
`poly_mshell_ext/evals.jsonl` artifacts already carry the winning
configurations. Check **where** `nec_min` sits — bulk shell vs smoothing
boundary. If it is boundary-localized, our result and Fuchs's are the *same
result*, and S1-A's floor should be relabelled a **boundary-transition cost**,
not a bulk shell demand. That relabelling costs one script and changes the
physics interpretation of a number of record. Filed as this scan's only
recommended new work.

---

## §4 Does anything change S1 campaign priority?

**No — S1 priority is UNCHANGED, and the roadmap's P1 (demand-side alignment)
is reinforced, not redirected.**

| item | effect on S1 priority |
|---|---|
| Fuchs 2405.02709 demand triple | **none** — 32.98 orders, and it is the family S1-A already runs. Adds a cross-anchor (§3.1) and corroborates the wall (§3.2). |
| Clough 2406.02466 | **none for supply.** Relevant as a *demand hardening*: the Alcubierre bubble is dynamically unstable, collapses, and radiates. Supports the roadmap's skeptical posture. Also the only numerical-relativity warp evolution in the window. |
| Le 2605.25417 | **refinement, not reprioritization** — resolves F-3 (§3.3). One cheap CPU task. |
| Le 2606.22531 | **none** — a photon rocket with a Tsiolkovsky constraint is a reaction drive, not a transport metric; it buys no exotic-matter relief because it needs none and delivers no warp transport. |
| Buchert & Frackowiak 2605.03653; Barzegar & Buchert 2407.00720 | **none** — methodological critiques (missing vorticity, acceleration, spatial curvature). Buchert reports *generic instability* of the warp field, consistent with Clough. Reinforces skepticism; no new family, no demand number. |
| Garattini & Zatrimaylov 2408.04495 | **none, and it needs an explicit non-escalation note** — see §5. |
| Lentz & Felton 2405.19381; Fell & Loeb 2608.10800 | **none** — technosignature/observational papers. Note both *assume* the positive-energy branch works; neither supplies or tests a demand number. |

The roadmap's P1 (§8, demand-side alignment: full T_μν + demand-vs-QI plot for
the positive-energy families) remains the correct single priority. This scan
supplies **two of the three demand triples P1 Test 2 needs** (Fuchs and the
Alcubierre NR point) at zero compute cost.

---

## §5 The one T1-adjacent claim in the window — explicitly dispositioned

Garattini & Zatrimaylov (arXiv:2408.04495, PLB 856, 138910) close by suggesting
their black-hole relief *"may be instrumental for creating microscopic warp
drives within Casimir cavities, such as the one described in [28]"* — where
[28] is **White, Vera, Han, Bruccoleri & MacArthur, EPJ C 81, 677 (2021)**, the
"custom Casimir geometry intersects the Alcubierre metric" claim.

**This does not trip the falsifier and must not be relayed as if it might.**
Three reasons, in order of decisiveness:

1. **No density is claimed.** The relief is a *fractional* modification of an
   Alcubierre stress tensor, gated on v cos ψ < −½√(R_G/r) — the bubble must be
   falling toward a black hole fast enough. There is no orders-of-magnitude
   claim anywhere in the paper, and no laboratory realization of the gating
   condition.
2. **The mechanism is a coordinate/background effect, not a source.** It changes
   what an external field contributes to T_μν; it produces no negative energy.
3. **Precedent already exists in the repo.** Rodal, arXiv:2507.09724 ("On the
   Infeasibility of Low-Energy Warp Drive via Metamaterial Gravitational
   Coupling") is the published refutation of the structurally identical claim
   class, and the 08-25 scan already logged it as a cautionary precedent for
   T1-adjacent claims.

**F1/F3 statement:** the White-type "Casimir cavity is a warp bubble" claim is
a numerical-coincidence claim about ⟨T₀₀⟩ profile shape, not a transport
result, and this project does not adopt it. Nothing here proposes vacuum-energy
extraction.

---

## §6 Reproduce the arithmetic

```python
from math import pi, log10, sqrt
c=2.99792458e8; G=6.67430e-11; floor=1.4559e7      # N8 supply floor, J/m^3

# Fuchs 2405.02709: R1=10 m, R2=20 m, M=4.49e27 kg (paper, Sec. 3 & Table)
V   = 4/3*pi*(20**3-10**3)          # 2.9322e4 m^3
rho = 4.49e27/V                     # 1.5313e23 kg/m^3 = 6.66e5 x nuclear sat.
u   = rho*c**2                      # 1.3763e40 J/m^3
log10(u/floor)                      # 32.98 orders
2*G*4.49e27/c**2                    # 6.669 m  (< R1 = 10 m, no horizon)

# Clough 2406.02466: Alcubierre, sigma=8 -> Delta = R/8; ref scale R = 1 km
K = c**4/(8*pi*G)                   # 4.8155e42 Pa
rho_alc = lambda R,v: K*(v**2/4)/(R/8)**2
rho_alc(1e3, 0.1)                   # 7.7047e35 J/m^3 -> 28.72 orders
rho_alc(1e3, 0.2)                   # 3.0819e36 J/m^3 -> 29.33 orders

# Falsifier: R needed to reach the 20-order trigger, and its QI cost
tgt = floor*1e20                                    # 1.4559e27 J/m^3
R   = sqrt(K*(0.1**2/4)*64/tgt)                     # 2.300e7 m = 3.6 R_Earth
tau = (R/8)/(0.1*c)                                 # 9.59e-2 s
A   = 3.7178e-62                                    # Ford-Roman, Lorentzian
log10(tgt/(A/tau**4))                               # 84.5 orders QI violation
```

Anchors taken from logged runs, not recomputed: 1.4559e7 J/m³ [N8,
`data/artifacts/n8/t1_floor_volumetric.json`]; 1.3638e40 J/m³ [Q-27,
`data/t2_search/boundary/poly_mshell_ext/summary.json`]; 2.2105e40 J/m³ and the
68–75-order violation table [`docs/qi-analysis.md`].

---

## §7 Open-access status (checked, no paywall assumed)

Every paper cited is **green OA on arXiv** and was read from arXiv directly.
Journal versions where applicable: Fuchs — CQG 41, 095013 (2024); Buchert &
Frackowiak — *Universe* 12, 132 (2026), gold OA; Barzegar & Buchert —
*Universe* 11, 293 (2025), gold OA; Garattini & Zatrimaylov — PLB 856, 138910
(2024), SCOAP³ gold OA; Fell & Heisenberg — CQG 38, 155020 (2021). Clough,
Dietrich & Khan (2406.02466), Lentz & Felton (2405.19381), Fell & Loeb
(2608.10800) and the three Le preprints are arXiv-only as of this scan
(single-author preprints in Le's case — treat as preliminary, per the 08-25
convention). **No item in this scan was inaccessible.**

---

## §8 References (arXiv IDs)

2405.02709 Fuchs, Helmerich, Bobrick, Sellers, Melcher & Martire, *Constant
Velocity Physical Warp Drive Solution*, CQG 41, 095013 (2024) ·
2406.02466 Clough, Dietrich & Khan, *What no one has seen before: gravitational
waveforms from warp drive collapse* ·
2404.10855 Helmerich et al., *Warp Factory: A Numerical Toolkit…* ·
2404.03095 Helmerich et al., *Analyzing Warp Drive Spacetimes with Warp
Factory* ·
2405.19381 Lentz & Felton, *Motivating Emissions from Positive Energy Warp
Bubbles* ·
2407.00720 Barzegar & Buchert, *On restrictions of current warp drive
spacetimes…*, Universe 11, 293 (2025) ·
2408.04495 Garattini & Zatrimaylov, *Black Holes, Warp Drives, and Energy
Conditions*, PLB 856, 138910 (2024) ·
2605.03653 Buchert & Frackowiak, *Novel Realizations of Warp Drive Spacetimes…*,
Universe 12, 132 (2026) ·
2605.25417 Le, *On the boundary cost of source-consistent warp shells* ·
2606.22531 Le, *Steering a warp drive without exotic matter* ·
2602.18023 Le, *Observer-robust energy condition verification…* ·
2602.16495 Barzegar, Buchert & Vigneron, *General formalism, classification, and
demystification…* ·
2608.10800 Fell & Loeb, *Radiative Signatures from Warp Drives Traveling Through
the Earth's Atmosphere* ·
2608.08213 Sanches, *Exploring Particle Geodesics in a Warp Drive Spacetime* ·
2512.18008 Rodal, *A warp drive with predominantly positive invariant energy
density…* (superluminal → ground-truth reject) ·
2512.19837 Rodal, *A Closer Look at Natário's Zero-Expansion Warp Drive* ·
2512.20738 Rodal, *Visualization and analysis of the curvature invariants…* ·
2512.12541, 2510.11836, 2508.20348 Santos-Pereira et al. (Alcubierre analysis) ·
2511.18251 Celmaster & Rubin, *Violations of the Weak Energy Condition for Lentz
Warp Drives* ·
2507.09724 Rodal, *On the Infeasibility of Low-Energy Warp Drive via
Metamaterial Gravitational Coupling* ·
2502.13153 Garattini & Zatrimaylov, *Warp Drive in a De Sitter Universe* ·
2404.15948 Chowdhury et al., *Warp Drives and Martel–Poisson charts* ·
2407.18993 Sajeendran et al., *Looping back to the past…* ·
2401.15136 Garattini, *On the Wormhole–Warp Drive Correspondence* ·
2104.06488 Fell & Heisenberg, *Positive Energy Warp Drive from Hidden Geometric
Structures*, CQG 38, 155020 (2021) — out of window, already queued as S1-C3 ·
White, Vera, Han, Bruccoleri & MacArthur, EPJ C 81, 677 (2021) — out of window,
dispositioned in §5.

---

## §9 F1–F4 statement

No vacuum-energy extraction is proposed, computed, or adopted (F1); no
reactionless thrust — Le 2606.22531 is explicitly a *reaction* drive with a
Tsiolkovsky constraint and is filed as such (F2); no result in this scan
violates a quantum inequality, and §0 applies the Ford–Roman bound as a
constraint on the demand side, never as a target (F3); no timeline to any
capability is stated or implied (F4). Superluminal constructions found in the
window (Rodal 2512.18008, Santos-Pereira 2508.20348) are auto-rejected per
ground truth and are listed for completeness only.
