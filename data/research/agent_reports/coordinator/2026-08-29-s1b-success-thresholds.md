---
tags: [coordinator, s1, s1b, t2, vdb, demand-side, pre-registration, decision-framework, vc]
type: agent-report (pre-registered decision framework)
date: 2026-08-29
task: pre-register S1-B success / null / decision thresholds BEFORE results exist;
      compute demand-to-supply ratios at the four V_min points against the frozen
      12.64-order supply floor; run the published-geometry falsifier check;
      name the fallback roadmap. Feeds Q1 (S1 kill date) and Q2 (backup plan) of
      the VC accountability command `data/vc/commands/2026-08-28T16:22Z.md`.
inputs: STATE.md (frozen floor + demand ledger), docs/s1-vdb-design.md (§1.3, §3.4,
        §4.1–4.5, §5, §6), docs/qi-analysis.md, .claude/TASK_QUEUE.md (Q-29 frozen
        schedule, S1-B/S1-D entries), coordinator/2026-08-27-soliton-landscape.md,
        theorist/2026-08-29-p1-test1-tmuv.md (O1–O3 ruling), data/vc/commands/
        2026-08-27T22:13Z-s1b-verdict.md, 2026-08-28T16:22Z.md
sources: arXiv API (gr-qc/9905084 v5, gr-qc/0207057 v3 full text via pypdf,
        gr-qc/9909078 identity check), one confirmatory WebSearch
compute: CPU-only, no Docker, no solver runs. Every number below is closed-form
         arithmetic reproduced verbatim in §8, or read from a committed repo file.
status: PRE-REGISTERED — written before any S1-B result exists. No frozen doc
        edited. No number of record changed.
---

# S1-B pre-registered success thresholds and decision framework

## §0 VERDICT BOX

**Literature falsifier (task 2): CLEAN. NO ESCALATION.** No published S1-class
geometry reaches a demand-to-supply ratio below 15 orders against the frozen
12.64-order supply floor **when supply and demand are compared at the same
place**. The obvious candidate — Krasnikov's sub-milligram exotic totals
(PRD 67, 104013; gr-qc/0207057) — prices at **106.6 orders** in the governing
density currency, because his exotic layer sits at Planck density
(ρ/ρ_Planck = 1.28, which is his own stated construction: `l₁ ∼ 1` in Planck
units). It reads "< 15 orders" only under a totals-only comparison with the
device volume left free, which is a denominator artifact of exactly the species
already burned in T1-08.

**Pre-registered S1-B forecast (task 1): Γ_ρ = 31.3 – 31.7 orders** across
V_min ∈ {30, 100, 300, 1000} proper m³ at v = 0.1 on the baseline branch, and
**+2.3 to +2.6 orders WORSE on the pocket branch** at metre-scale necks. The
grid-demonstrable lever on this box is ≤ 1 order (design doc §4.2). **S1-B
cannot land below 15 orders and is not being run in the hope that it will.**

**One structural result that decides the whole family (§5.2).** From the design
doc's own exact λ-scaling identity (§1.3): under uniform rescaling of the
exterior geometry, total demand scales `∝ λ` while demand *density* scales
`∝ λ⁻²`. **Every order of total-energy reduction bought by shrinking the
exterior costs exactly two orders of demand density.** Since our supply is a
fixed *bulk* density (u\* = 1.4559e7 J/m³), the density ratio is the binding
metric, and the entire VdB/Krasnikov shrink-the-exterior family makes the
binding number strictly worse. This is not an estimate; it is the repo's own
frozen scaling law read in the currency that matters.

**S1 kill date (VC Q1): 2026-09-12.** Container work completes 2026-09-05
(buffer 09-09; 2× overrun backstop 09-16); written verdict + S1-D crossing
chart by 09-12 = the VC deadline; M-04 (09-30) folds it. **Backup plan
(VC Q2): exactly one branch with non-zero probability survives (FB-3,
zero-violation positive-energy solitons); every other named fallback is closed
with numbers in §7. If FB-3 fails at M-04, no backup closes the gap and the
honest deliverable is the bound itself.**

---

## §0b Verify-briefs corrections (checked against the frozen record first)

**C1 — `gr-qc/9909078` is NOT Krasnikov.** `docs/s1-vdb-design.md` §6 cites
"Krasnikov, gr-qc/9909078 — a VdB-variant with classical scalar-field sourcing
reaching ~kg-scale exotic totals". The arXiv API returns that ID as *"Spikes in
Cosmic Crystallography II: Topological Signature of Compact Flat Universes"* —
a cosmology paper, wrong author, wrong subject. The intended reference is
**S. Krasnikov, "The quantum inequalities do not forbid spacetime shortcuts",
arXiv:gr-qc/0207057, Phys. Rev. D 67, 104013 (2003)**, §V.B.2 "Van Den Broeck's
trick". Design-doc §6 should be corrected by its owner; this report uses the
correct paper.

**C2 — "~kg-scale" is wrong by ~6 orders, and in the *favourable* direction.**
Krasnikov's actual figures (read from the PDF, §V.B.2): **∼ −10⁻³ g** to sustain
the pocket **+ ∼ −10⁻⁴ g** for the portal ≈ **1.1 × 10⁻⁶ kg total**. The
falsifier is therefore *harder* than the brief assumed, and it still fails —
see §5.

**C3 — "classical scalar-field sourcing" is not what the paper does.**
Krasnikov's argument is not that a classical scalar field supplies the exotic
matter; it is that `E_tot` computed via semiclassical gravity is *physically
meaningless* for these spacetimes (his §IV, the electrostatics analogy). His
own footnote 8 records that VdB's original profile "leads to a much (by ∼ 10³⁶)
greater amount of exotic matter and ... violates the quantum inequality".
Treat the paper as a **contested criticism of the E_tot criterion**, not as a
constructed source.

**C4 — S1-B container budget.** The dispatch says "≤ 9 h container time"; the
frozen queue entry (Q-29, `.claude/TASK_QUEUE.md` S1-B) says **28–48 container-h
in daily ≤ 9 h slices**, re-baselined ×3–4 from the design doc's 8–11 h after
Q-27 ran 8.1 h against a 2.5–3 h estimate. "≤ 9 h" is the *slice*, not the
campaign. All schedule arithmetic below uses the frozen queue numbers.

**C5 — "the ~30 orders" of VdB is not a reduction below *our* baseline.** VdB's
32-order reduction runs from Pfenning–Ford's ~−6.2e62 kg (a 100 m, v ≈ 1
bubble) down to ~10³⁰–10³¹ kg. Our own measured subluminal anchor
(`gen_alc ∫negE ≈ −2.8e42 J = 3.1e25 kg`) is **already ~5 orders below VdB's
post-trick total**. The VdB headline cannot be added to our ledger.

---

## §1 Normalizations — stated explicitly, nothing inferred

Three different objects in this repo are quoted in "orders". They are not
interchangeable and the decision boundary depends on which one is meant.

| Symbol | Definition | Value | Frozen? |
|---|---|---|---|
| **u\*** | certified supply *density*: N8 Ir/vacuum stack, per-cell \|ρ\|, s = 0.7 nm | **1.4559003e7 J/m³** | YES |
| **u_b** | buildable supply density (5 nm Ir stack) | **3.6144e4 J/m³** | YES |
| **SHIP** | negative-mass ship benchmark, 700 kg/m³ × c² | **6.29129e19 J/m³** | YES (CLAUDE.md) |
| **G_supply** | `log10(SHIP/u*)` = orders the certified supply sits *below* the ship benchmark | **12.6356** ("12.64") | YES, ±0.4 |
| **G_build** | `log10(SHIP/u_b)` | **15.2407** ("15.24") | YES |
| **Γ_ρ** | **demand-to-supply ratio, densities**: `log10(ρ̄_demand / u*)` | computed here | NEW |
| **Γ_E** | demand-to-supply ratio, totals: `log10(\|E⁻\| / (u*·V_device))` | computed here | NEW |

Pins reproduced live (§8): `log10(SHIP/u*) = 12.6356` ✓, `log10(SHIP/u_b) =
15.2407` ✓, S1-A record `log10(1.3638e40/u*) = 32.972` ✓ (STATE.md "≈ 33.0").

**Which is governing, and why.** Γ_E depends on a free parameter (V_device) and
can be driven to any value by making the device bigger. Γ_ρ does not. The
supply is a *bulk material* of fixed density; the demand is a *density* that
must be present in a specific region. **Γ_E = Γ_ρ identically when
V_device = V_support**, the volume the exotic matter actually has to occupy.
Any V_device > V_support asserts that energy can be moved from where it is
made to where it is needed at no cost — which is a free-lunch assumption, not a
result. **Γ_ρ is the governing metric of this decision framework. Γ_E is
reported at three device-volume assumptions for transparency only.**

**Relation to Filip's 2026-08-19 ruling.** Γ_ρ = G_supply = 12.64 is exactly
the point at which the warp demand *density* has been reduced to the 700 kg/m³
ship benchmark, leaving the frozen (and physics-capped) T1 supply gap as the
only residual. So "Γ_ρ < 15" means S1 has removed ≥ 16.3 orders of demand and
landed within 2.4 orders of the ship spec — which puts T2 into the band Filip
ruled a positive outcome. It does **not** mean the gap is closed.

**Demand density convention.** ρ̄ = |E⁻| / V_wall with V_wall = 4πR²Δ (shell
mean). Under the continuum law of §2, `ρ_peak / ρ̄ = 4.5` exactly. Every Γ_ρ
below is the *shell mean*, i.e. the conservative (smaller) number; using peak
adds +0.65 orders uniformly.

---

## §2 Demand law and its calibration against measured project anchors

Alcubierre Eulerian density (repo convention, SHARED_MEMORY R3 entry):
`ρ = −(c⁴/8πG)·(v²(y²+z²)/(4r²))·(f′(r))²`. Integrating over a thin tanh wall
of radius R and full width Δ = 4/σ, using ⟨sin²θ⟩ = 2/3 and
`∫(f′)²dr = σ/3`:

```
|E⁻|  = (1/9)·(c⁴/G)·v²·R²/Δ            [J]        (exact for a tanh wall)
ρ̄     = |E⁻|/(4πR²Δ) = (c⁴/G)·v²/(36π·Δ²)  [J/m³]
ρ_peak = (c⁴/G)·v²/(8π·Δ²)                          (= 4.5 ρ̄)
```

This is the design doc's pre-registered `E⁻ ~ (c⁴/G)·v²·R²/Δ ∝ V^{2/3}/Δ`
baseline with the shape constant computed rather than assumed. **Two
independent validations against measured, logged project numbers:**

| check | prediction | measured | ratio |
|---|---|---|---|
| `gen_alc` total (R = 9.46 m, σ = 0.953, v = 0.1) | 2.867e42 J | **−2.8e42 J** (design doc §4.3 anchor) | **0.977** |
| `gen_alc` peak density, same params | 2.733e39 J/m³ | **−2.2010e39 J/m³** (`docs/qi-analysis.md` §1.4, one authorized container run) | **0.805** |

A 2.3 % agreement on the total and 20 % on the peak, from a closed form with no
fitted parameter. The second measured anchor, the champion family
(`lentz_smoothed`, ∫negE ≈ −1.2e43 J), is **×4.29 the gen_alc total** and is a
different family (Lentz, Δ = 0.424 m); it is carried below as the family-spread
bracket, not as a calibration point.

**Geometry mapping V_min → (R, Δ).** Payload proper volume V (baseline branch,
B ≡ 1 ⇒ proper = coordinate) gives `R_pay = (3V/4π)^{1/3}`; the wall centre sits
at `R = R_pay + κΔ` with κ = 0.5 (headline) or κ = 0.368 (the f = 0.95 contour of
a tanh wall — shifts every |E⁻| by −0.09 to −0.13 orders, reported per row).
Grid constraints at the reference `{Ns = 33, L = 30, dx = 0.9375 m}`:
`Δ ≥ 4dx = 3.75 m` (§4.1), `R + Δ ≤ 0.45L` (face-clean), `Δ ≤ 4/0.3 = 13.33 m`
(bound on sig_v).

**A result worth recording: minimising `(R_pay + Δ/2)²/Δ` over Δ gives
Δ\* = 2R_pay, R\* = 2R_pay, hence |E⁻|_min = (2/9)(c⁴/G)v²R_pay ∝ V^{1/3}.**
The unconstrained optimum reproduces the design doc's §3.4 scale-invariance
statement exactly — `V^{1/3}` is forced, not measured. The `V^{2/3}/Δ` slope
only appears once a dimensionful floor binds, which on this box is the box face,
not physics. **Pre-registered: the baseline demand-curve slope
`d log|E⁻| / d log V` will be 1/3 at V_min = 30 and 100 (Δ\* interior) and rise
toward 2/3 at 300 and 1000 (face-clean cap binds). Measuring 1/3 is a
consistency check, NOT a result.**

---

## §3 TASK 1 — demand-to-supply ratios at the four S1-B V_min points

Baseline branch (`amp_v = 0`, pure Alcubierre at the same transport spec — the
paired baseline of design-doc §3.4), v = 0.1, reference grid.

| V_min (proper m³) | R_pay (m) | Δ\* (m) | R (m) | \|E⁻\| (J) | V_wall (m³) | ρ̄ (J/m³) |
|---|---|---|---|---|---|---|
| 30 | 1.928 | 3.855 (interior opt) | 3.855 | 5.184e41 | 7.200e2 | 7.200e38 |
| 100 | 2.879 | 5.759 (interior opt) | 5.759 | 7.744e41 | 2.400e3 | 3.227e38 |
| 300 | 4.153 | 6.231 (face cap) | 7.269 | 1.140e42 | 4.137e3 | 2.756e38 |
| 1000 | 6.204 | 4.864 (face cap) | 8.636 | 2.062e42 | 4.559e3 | 4.523e38 |

**Demand-to-supply ratios, in orders:**

| V_min | **Γ_ρ vs u\* (GOVERNING)** | Γ_ρ vs u_b | Γ_E @ V_dev = V_wall | Γ_E @ V_dev = V_min | Γ_E @ V_dev = 1 m³ | mass-equiv (kg) |
|---|---|---|---|---|---|---|
| 30 | **31.69** | 34.30 | 31.69 | 33.07 | 34.55 | 5.77e24 |
| 100 | **31.35** | 33.95 | 31.35 | 32.73 | 34.73 | 8.62e24 |
| 300 | **31.28** | 33.88 | 31.28 | 32.42 | 34.89 | 1.27e25 |
| 1000 | **31.49** | 34.10 | 31.49 | 32.15 | 35.15 | 2.29e25 |

**Headline: Γ_ρ = 31.3 – 31.7 orders, flat in V_min to ±0.21 orders.**

Ranges, and what they depend on:
* **κ (wall-centre offset) 0.368 → 0.5:** shifts |E⁻| by −0.09 to −0.13 orders.
  Γ_ρ moves by less (ρ̄ depends on Δ only).
* **Δ floor:** ρ̄ ∝ Δ⁻², so this is the dominant sensitivity. Over the
  *admissible* Δ range on the reference grid — Δ ∈ [4dx, 4/0.3] = [3.75, 13.33] m
  — Γ_ρ runs **31.72 (Δ = 3.75) → 30.62 (Δ = 13.33)**. **Pre-registered
  admissible envelope: Γ_ρ ∈ [30.62, 31.72].** If a *physical* Δ floor below
  the grid floor were ever imposed (materials / QI), Δ = 1 m would give
  Γ_ρ = 32.87 — i.e. tightening the wall makes the demand ratio strictly worse,
  which is the same 2:1 sign as §5.2.
* **Family spread:** the champion family is ×4.29 the gen_alc total at
  comparable spec (+0.63 orders).
* **Peak vs shell mean:** +0.65 orders if peak is used.
* **Supply row:** using the buildable floor u_b instead of the certified u\*
  adds +2.605 orders uniformly (= G_build − G_supply).

Consistency with the frozen ledger: the S1-A record (1.3638e40 J/m³ = 32.97
orders) is the *shell-of-matter* density of a TOV warp shell, a different and
denser object than an Alcubierre vacuum wall; the 31.3–31.7 forecast sits
inside the frozen "31.6–33.2 orders above the N8 floor" band from Q-18/P1-T1.
**Nothing here moves the demand ledger.**

**Scale intuition (Γ_E is not free).** Supplying the V_min = 100 baseline
(7.74e41 J) from certified N8 stack at u\* needs a device of **5.32e34 m³ =
4.9e13 Earth volumes**; at the buildable u_b it needs 2.14e37 m³. This is what
the "device volume" degree of freedom actually costs, and it is why Γ_E is not
the governing number.

**Mandatory QI report (design doc §5-F4, firewall F3).** At τ = Δ/(vc), the
Ford–Roman ceiling ρ_QI = 3.7178e-62/τ⁴:

| V_min | τ (s) | ρ_QI (J/m³) | **QI violation (orders)** |
|---|---|---|---|
| 30 | 1.286e-07 | 1.360e-34 | **72.72** |
| 100 | 1.921e-07 | 2.731e-35 | **73.07** |
| 300 | 2.079e-07 | 1.992e-35 | **73.14** |
| 1000 | 1.623e-07 | 5.364e-35 | **72.93** |

Every S1-B point violates the flat-space QI by ~73 orders. **This is the
expected and required result** (`docs/qi-analysis.md`: 68.5–75.3 orders for
every family on disk). It is Pfenning–Ford 1997 quantified, not a finding. A
metre-scale QI-*compliance* report from any S1-B run is a **bug (F3)**.

---

## §4 The pocket branch, and a grid-feasibility finding that changes the null

### 4.1 Pocket demand at metre-scale necks (pre-registered, one-sided)

Neck cost from the design doc's own §1.3 closed form,
`ρ_neck ~ (c⁴/2πG)·ψ_max/Δ̃²` over `~4πR_p²Δ̃`, evaluated at the *grid-minimum*
geometry (R_p = 3dx, Δ̃ = 4dx, R = 11dx, Δ = 4dx, Ns = 33):

| amp_v | E_wall (J) | E_neck (J) | neck/wall | orders |
|---|---|---|---|---|
| 1 | 3.81e42 | 7.22e44 | 189 | **+2.28** |
| 3 | 3.81e42 | 1.02e45 | 268 | **+2.43** |
| 5 | 3.81e42 | 1.25e45 | 328 | **+2.52** |
| 9 | 3.81e42 | 1.62e45 | 423 | **+2.63** |

The design doc's §4.3 estimate (+3 to +4 orders) used a larger neck geometry;
at the grid minimum the penalty is +2.3 to +2.6 orders. **Either way the sign
is the same and it is one-sided: at metre-scale necks the pocket costs more
than it saves, by 2.3–4.0 orders.** The §4.3 pre-registration (`amp_v → 0`)
stands and is re-affirmed here with tighter numbers.

### 4.2 NEW FINDING — the pocket is geometrically infeasible at the reference grid

Design doc §4.1: the minimum pocket-bearing bubble is
`R_min = (3 + 4 + 2 + 2)·dx = 11·dx`. At the registered reference
(Ns = 33, L = 30, dx = 0.9375 m):

* `R_min = 10.312 m`
* face-clean cap at the minimum wall: `R_max = 0.45L − 2dx = 11.625 m`
* **the family's own registered upper bound is `R_v ≤ 10.0 m` (§2.1 table)**

⇒ **the feasible pocket window at Ns = 33 is EMPTY under the §4.1 accounting
(10.312 > 10.0), and at most ~1.3 m wide under §2.1's half-width nesting
formula (`R_min = 9dx = 8.438 m`).** The two constraint statements in the
design doc disagree (§4.1 counts the full neck width Δ̃ = 4/sigp, §2.1 counts the
half-width 2/sigp); under the conservative reading the pocket cannot be
instantiated at all on the reference grid.

At **Ns = 51** (dx = 0.6 m): `R_min = 6.60 m`, `R_max = 12.30 m` — a comfortable
5.7 m window, `(1+amp)_max = 7.5`, wall-energy lever `(R_max/R_min)² = ×4.18`
(vs ×1.71 at Ns = 33).

**Consequence for the decision framework, pre-registered here:** an
`amp_v → 0` collapse observed at Ns = 33 is **confounded with grid
infeasibility** and does not by itself confirm the §4.3 physics
pre-registration. It counts as a null **only if reproduced at Ns ≥ 51 on at
least one V_min point** (threshold N-1c, §6.2).

**Recommendation to the S1-B runner (not a decision — the owner's call):** with
28–48 container-h frozen and Ns = 51 costing ~3× Ns = 33 per eval (§4.5:
45–70 s vs 14–20 s), running **2 V_min points at Ns = 51 buys an interpretable
null**, whereas 4 points at Ns = 33 buys four uninterpretable ones. Also note
V_min = 30 is only ×1.35 the 27-cell coordinate floor (22.25 m³ at dx = 0.9375),
i.e. a payload of ~3.3 cells radius — the least trustworthy row in the sweep.

---

## §5 TASK 2 — literature falsifier check. **VERDICT: CLEAN, NO ESCALATION.**

**Test.** Does any published S1-class geometry reach Γ_ρ < 15 against the frozen
supply floor u\* = 1.4559e7 J/m³, under a normalization in which supply and
demand are compared at the same place?

### 5.1 The candidates, priced

| geometry | published exotic total | support volume (from the paper's own construction) | ρ̄ (J/m³) | **Γ_ρ** | Γ_E @ 1 m³ |
|---|---|---|---|---|---|
| **Krasnikov 2003**, pocket + portal (gr-qc/0207057 §V.B.2) | −10⁻³ g + −10⁻⁴ g = **1.1e-6 kg** = 9.89e10 J | `V_Ξ ~ 4π²l₁³` with **l₁ ∼ 1 Planck length** (his own choice, forced by his eq. 7) = 1.67e-103 m³ | 5.93e113 | **106.61** | 3.83 |
| **Krasnikov 2003**, human-sized wormhole (§V.B.1) | 10⁻² M⊙ = 1.79e45 J | hoop, ρ₀-scale | — | ≫ 15 | 38.09 |
| **Van Den Broeck 1999** (gr-qc/9905084 v5, abstract) | "a few solar masses" = 1e30–1e31 kg | wall around a neck of R ≈ 3e-15 m; Δ ≤ R ⇒ **lower bound** ρ ≥ (c⁴/G)v²/(8πR²) | ≥ 5.35e71 (v = 1) | **≥ 64.57** | 39.8–40.8 |
| **"gram-scale, 65 orders" VdB variant** (secondary sources; *not* in the gr-qc/9905084 abstract) | 1e-3 kg = 8.99e13 J | same 3e-15 m neck | 2.65e56 | **49.26** | 6.79 |
| **Fuchs et al. 2024** (2405.02709) | shell, priced 2026-08-27 | R1 = 10, R2 = 20 m | 1.3763e40 | **32.98** | — |
| **Clough–Dietrich–Khan 2024** (2406.02466), best in literature | Alcubierre, R = 1 km, σ = 8, v = 0.1 | wall | 7.7047e35 | **28.72** | — |
| **Gauthier, Gravel & Melanson 2002** (IJMPA 17, 2761) | *lower bounds* on warp energy, incl. micro bubbles | — | — | **cannot be a falsifier by construction** — the paper raises the demand floor, it does not lower demand | — |
| **Bobrick–Martire 2021 / Lentz 2021 / Helmerich 2024** | positive-energy families | — | — | **not a ratio test** (P1 Test 1 ruling: these want ρ ≥ 0; ρ < 0 supply is the wrong resource; Helmerich 2024 finds Lentz violates NEC/WEC anyway) | — |

**Sanity check on the Krasnikov row that proves the normalization is right:**
ρ̄ / ρ_Planck = **1.28**. His construction *is* a Planck-density layer — he says
so (`l₁ ∼ 1`, and "if (7) holds, we must" take it). Getting 1.28 out of an
independent J/m³ calculation confirms the pricing rather than assuming it.

### 5.2 Why the "< 15 orders" reading is a denominator artifact

Krasnikov's total (9.89e10 J) is matched by a certified N8 device of
**6.79e3 m³ — an 18.9 m cube**. That is the whole of the "< 15 orders" reading:
Γ_E @ 1 m³ = 3.83, Γ_E @ 1000 m³ = 0.83. But the energy has to be *in a
1.7e-103 m³ layer at Planck density*. Asserting that an 18.9 m cube of Casimir
stack can be delivered there is not a physics claim; it is the free-lunch
assumption the firewall exists to block. Same failure mode as T1-08 ("treat
N× vs PFA claims as denominator artifacts until absolute numbers are checked")
and as the design doc's own §3.1 anti-exploit argument for proper-volume
integration.

**The general statement (§0, restated with its derivation).** The design doc's
§1.3 identity is exact: rescale all lengths `x → λx` at fixed shape and fixed
v, and `G_μν → G_μν/λ²`, so densities scale `λ⁻²` and totals scale `λ`. Hence

```
Δ(orders of total)   = +log10 λ
Δ(orders of density) = −2·log10 λ
```

**Shrinking the exterior by 10⁻¹⁵ (VdB's actual move) buys 15 orders of total
and costs 30 orders of density.** Against a fixed-bulk-density supply, the VdB
family is not a lever in the right direction — it is a lever in the wrong
direction, at a 2:1 exchange rate, and that is provable from the repo's own CI
anchor (design-doc test 3).

### 5.3 Recency

The 2024–2026 window was swept exhaustively on 2026-08-27
(`coordinator/2026-08-27-soliton-landscape.md`: 29 arXiv "warp drive" records,
INSPIRE-HEP, falsifier trigger < 20 orders not tripped, best in literature
28.72 orders). One confirmatory WebSearch this session surfaced nothing new
(hits: 2404.10855, 2404.03095, 2602.18023, 2102.06824, 2201.00652, 2302.13826,
2311.07193 — all already in the frozen corpus or classification/verification
formalism). The next scheduled recount is **2026-09-12**
(`literature_miner/2026-09-12-soliton-landscape-recount.md`).

**Escalation status: NOT TRIGGERED. Nothing published lands < 15 orders under
the governing normalization.**

---

## §6 PRE-REGISTERED THRESHOLDS

Frozen 2026-08-29, before any S1-B result exists. Every threshold is named so
post-hoc goalpost-moving is identifiable. A winner is a RESULT only after the
design-doc §5 falsifier ladder F1–F8 passes; nothing below overrides that.

### 6.1 SUCCESS

| ID | Name | Metric | Threshold | Pre-registered probability |
|---|---|---|---|---|
| **S-1** | **Paired pocket lever** | `L(V_min) = \|E⁻\|_pocket / \|E⁻\|_baseline`, same (V_min, v), same grid, same seed budget, both ladder-passing (design doc §3.4) | **L ≤ 0.25 at ≥ 1 V_min point** (= the grid-demonstrable ×4 floor of §4.2 at Ns ≥ 51) | LOW — §4.1 prices the pocket at +2.3 to +2.6 orders WORSE |
| **S-2** | **Demand-curve slope break** | `s = d log10\|E⁻\| / d log10 V` fitted over ≥ 3 ladder-passing points per branch | **s_pocket ≤ s_baseline − 0.15** AND the 95 % CI on `(s_pocket − s_baseline)` excludes 0 | LOW |
| **S-3** | **Method success (P2)** | split-grid `E_neck + E_wall` reproduces the uniform-grid total, F7 passes, and an exact-λ-scaled demand curve is produced spanning ≥ 6 orders of scale ratio | **F7 within F3 tolerance (10 %)** | MODERATE — this is the deliverable ADR-004 actually wants |
| **S-4** | **MISSION-RELEVANT** | **Γ_ρ** (§1, governing) at any ladder-passing point | **Γ_ρ < 15.00** | **≈ 0.** Requires removing ≥ 16.3 orders; grid-demonstrable cap is ~1 order (§4.2), and §5.2 says the family's own mechanism moves Γ_ρ the *wrong way* at 2:1 |

**S-1/S-2/S-3 are METHOD successes.** They are publishable and they satisfy the
ADR-004 deliverable. **They do not move the roadmap.** Only **S-4** does, and
S-4 is pre-registered as expected-not-to-fire. Saying so now is the entire
point of pre-registration.

### 6.2 NULL RESULT

| ID | Name | Metric | Threshold |
|---|---|---|---|
| **N-1a** | **amp collapse** (the §4.3 pre-registration) | winning `amp_v*` | `amp_v* < 0.45` (= 5 % of the 9.0 upper bound) in ≥ 3 of 4 V_min searches |
| **N-1b** | **no lever** | `L(V_min)` | `L > 0.25` at every V_min (lever below the grid-demonstrable floor) |
| **N-1c** | **CONFOUND GUARD (mandatory)** | grid | **N-1a counts as a physics null ONLY if reproduced at Ns ≥ 51 on ≥ 1 V_min point.** At Ns = 33 the pocket window is empty-to-1.3 m wide (§4.2), so an Ns = 33 collapse is a geometry artefact, not evidence |
| **N-2** | **no slope break** | `s_pocket − s_baseline` | `\|s_pocket − s_baseline\| < 0.15` OR the 95 % CI includes 0 |
| **N-3** | **baseline-only consistency** | `s_baseline` | `s_baseline ∈ [0.28, 0.72]`, consistent with the forced 1/3 → 2/3 range (§2). Measuring 1/3 is a CHECK, not a result — it must not be reported as a finding |
| **N-4** | **ladder attrition** | F1–F8 | fewer than 3 of 8 curve points survive the ladder ⇒ the campaign yields a method note, not a demand curve |

**A null is a real deliverable.** N-1a+N-1c together = "the VdB pocket does not
pay at metre-scale necks, measured, on a grid where it could have paid" — that
is the first quantitative statement of its kind in the literature (§6 of the
design doc: no published VdB-parameterized minimization exists).

### 6.3 DECISION BOUNDARY — the ≥ 15 / < 15 branch

**Metric: Γ_ρ** at the best ladder-passing S1-B point, computed exactly as §1/§3.
Reported alongside Γ_E at all three device-volume assumptions, with V_device =
V_wall marked as the only self-consistent one.

**BRANCH A — Γ_ρ < 15.00 (pre-registered probability ≈ 0).**
1. **FREEZE.** Halt further S1-B evals. No number leaves the repo.
2. **ESCALATE to Filip within 24 h**, via Mike, flagged as an F3-class event
   until cleared — a 16-order demand reduction from a 5-parameter family on a
   2-core box is far more likely a bug than a discovery.
3. Independent verification required *before it counts*, all four:
   (a) design-doc **F2** (1.5×L domain, matched dx) and **F3** (Ns → Ns+16 on
   both scales separately) pass; (b) **F6** payload-collapse audit — measured
   `payload_volume_proper` vs the analytic `(1+amp)³` expectation (an aliased
   pocket "wins" by not existing); (c) the result is reproduced by the
   independent Einstein-tensor routine of `scripts/t1_p1_tmunu_eos.py` (which
   reproduces the closed-form Alcubierre density to 8.3e-8), not only by Warp
   Factory; (d) **the QI report still shows ~70 orders of violation** — if it
   shows compliance, it is a bug per F3 and the run is void.
4. Only after all four: update the demand ledger, re-run S1-D, notify the VC.

**BRANCH B — Γ_ρ ≥ 15.00 (the expected branch).**
1. S1-B is delivered as **method + bound**, not as a lever. Headline sentence
   pre-registered now: *"The VdB pocket mechanism was implemented, anchored
   bit-exactly to stock Alcubierre, searched, and measured; it does not reduce
   demand at metre scale, and its own exact scaling law shows it trades 1 order
   of total energy for 2 orders of density — the wrong direction against a
   fixed-density supply."*
2. **S1-D crossing chart by 2026-09-12** (Q-37, currently BLOCKED on S1-B),
   superseding — not deleting — the 2026-08-25 version.
3. **Answer both open VC commands by 2026-09-12**: the S1-B results verdict
   (`2026-08-27T22:13Z-s1b-verdict.md`, which demands a yes/no on "> 24
   orders") — the answer is **NO**, with §3's numbers; and Q1/Q2 of
   `2026-08-28T16:22Z.md` — answered in §0 and §7.
4. **Fallbacks fire in the §7 order.** FB-1 must complete before "failure" is
   declared.
5. **M-04 (2026-09-30)** folds supply wall + S1 demand results into the single
   lever verdict.

**S1 KILL DATE (VC Q1), frozen against the Q-29 schedule:**

| date | gate |
|---|---|
| **2026-09-05** | S1-B container work complete (frozen Q-29; buffer 09-09) |
| **2026-09-12** | **KILL DATE — yes/no verdict on whether solitons close the demand gap.** S1-D chart + written verdict + both VC command answers delivered. This is the VC's own deadline |
| **2026-09-16** | hard backstop if B3/B4 overrun ×2 again (Q-27 precedent). Slipping past 09-16 is itself a reportable event |
| **2026-09-30** | M-04 folds supply wall + S1 demand into the lever verdict |

**Pre-registered answer to the VC's binary ("is S1-B a path to > 24 orders?"):
NO, and the framework above says so before the run rather than after.** The
best number in the entire published literature is 28.72 orders (§5.1) and
S1-B's own forecast is 31.3–31.7.

---

## §7 TASK 3 — fallback roadmap if S1-B returns Γ_ρ ≥ 15

Ordered by when they fire. Each carries a feasibility estimate and the number
that decides it. **No mysticism, no free energy; the QI stays a hard cap on
claims, and every entry below is a macroscopic configuration that violates the
flat-space QI by ~70 orders — that is expected and is reported as such (F3).**

| # | Approach | Fires when | Feasibility | The number that decides it |
|---|---|---|---|---|
| **FB-1** | **Complete the P2 split-grid extrapolation before declaring failure** (design doc §4.4; disjoint shells + exact λ-scaling + falsifier F7) | immediately, inside the 09-02→09-05 window; ~1–2 container-h | **HIGH as a measurement, ZERO as a lever** | F7 within 10 %. But §5.2 pre-prices the answer: λ-scaling moves totals `∝λ` and density `∝λ⁻²`, so P2 can reach VdB-like scale ratios and *still* cannot lower Γ_ρ. FB-1 is the honest completion of the method, not a rescue |
| **FB-2** | **Krasnikov-style S1-C candidate family** (pocket + portal, Planck-scale exotic layer) | only if FB-1 shows an unexpected shell decomposition | **CLOSED, ~0** | Γ_ρ = 106.61 (§5.1). And Krasnikov's own thesis is that E_tot is the wrong criterion — which is our point in reverse: he is right that totals are meaningless here, and the meaningful quantity (density) is 106 orders off |
| **FB-3** | **Bobrick–Martire positive-energy subluminal solitons — the T2 floor** | on Branch B, immediately | **THE ONLY BRANCH WITH NON-ZERO PROBABILITY** | Not a supply/demand ratio test at all (P1 Test 1 ruling: these families want ρ ≥ 0, so a ρ < 0 supply is the wrong resource). Success metric: **NEC and WEC minima ≥ 0 at ladder-passing resolution** on a family that actually transports. Current status: Lentz refuted (Helmerich 2024 + our own R3); Fell–Heisenberg scrutinized as S1-C3 (ran 08-27); BM 2021's benefit is TOV mass/pressure, not time dilation (our own `modified_time` decomposition). **If a genuinely zero-violation transporting solution exists, it needs no supply lever and the 30-order gap becomes irrelevant to the ship track.** That is the whole T2 floor thesis and it is unresolved |
| **FB-4** | **Supply-side levers (dynamic Casimir, squeezed vacuum, metamaterials, PEC limit)** | never — already bounded | **CLOSED, ~0** | `theorist/2026-08-26-lever-roadmap.md` §0/§9: every lever priced ≤ 0.1–0.11 orders or closed by theorem; PEC cap 1.85 orders requires 24× solid electron density; the dynamic route is **−34.7 orders** at transport durations under Ford–Roman. Squeezed vacuum and dynamic Casimir are QI-capped by construction (F1 territory if quoted as extraction) |
| **FB-5** | **Demand-side "make the bubble bigger"** | never — self-closing | **CLOSED, ~0** | Reaching Γ_ρ = 15 at v = 0.1 needs `R = 7.27e9 m` (0.049 AU) with a 9.1e8 m wall, and the QI violation *grows* from ~73 to **89.5 orders** (τ = 30.3 s). Reaching Γ_ρ = 0 needs R = 2.3e17 m and 104.5 orders of QI violation. The lever trades supply orders for QI orders at worse than 1:1 |
| **FB-6** | **Shape-matching the Casimir stress tensor to the warp demand** | never — proven saturated | **CLOSED by theorem** | P1/N8: a vacuum-gap Casimir tensor is exactly traceless ⇒ `cos θ_max = √3/2` exactly, residual floor exactly 1/2; the N8 record cell is at **99.66 % of that ceiling**. Total remaining prize on the shape axis is 0.34 % of a cosine against a 32-order magnitude gap. Against a realistic momentum-carrying wall the ceiling collapses to cos 0.4007 and the record is at 97.4 % of *that* |
| **FB-7** | **The honest deliverable: the bound itself** | if FB-3 also fails at M-04 | **CERTAIN, and it is real output** | A two-sided, pre-registered, quantitative closure: supply physics-capped at 12.64 ± 0.4 orders (certified) / 15.24 (buildable) below the ship benchmark; demand 31.3–33.2 orders above the supply floor; QI 68.5–75.3 orders above the ceiling; the first supply-vs-demand crossing chart in the literature (§6 of the design doc confirms none exists). **Stating that clearly is a publishable negative result and it is what the project owes Filip if the physics says no** |

**Honest summary for VC Q2: one backup, not a menu.** FB-1 completes the
method. FB-3 is the only branch that can still succeed, and it succeeds by
*not needing* negative energy rather than by finding more of it. FB-2, FB-4,
FB-5 and FB-6 are closed with numbers, not with opinions. If FB-3 fails at
M-04, **no backup closes the gap and the honest deliverable is FB-7.**

---

## §8 Reproduce the arithmetic

```python
from math import pi, log10, sqrt
c=2.99792458e8; G=6.67430e-11; K=c**4/G
u=1.4559003e7          # N8 certified supply floor, J/m^3   [frozen]
ub=36144.269           # buildable (5 nm) supply floor       [frozen]
SHIP=700*c**2          # 6.29129e19 J/m^3
A=3.7178e-62           # Ford-Roman Lorentzian prefactor     [docs/qi-analysis.md]

log10(SHIP/u)          # 12.6356  -> the frozen "12.64"      PIN
log10(SHIP/ub)         # 15.2407  -> the frozen "15.24"      PIN
log10(1.3638e40/u)     # 32.972   -> STATE.md "~33.0"        PIN

# demand law, calibrated (sec 2)
Etot  = lambda R,D,v=0.1: (1/9)*K*v*v*R*R/D
rmean = lambda D,v=0.1:   K*v*v/(36*pi*D*D)
Etot(9.46, 4/0.953)              # 2.8671e42 vs measured 2.8e42   (ratio 0.977)
K*0.01/(8*pi*(4/0.953)**2)       # 2.7334e39 vs measured 2.2010e39 (ratio 0.805)

# S1-B points, Ns=33 L=30 dx=0.9375 ; R=Rp+D/2 ; D=clip(2*Rp, 4dx, (0.45L-Rp)/1.5)
for V in (30,100,300,1000):
    Rp=(3*V/(4*pi))**(1/3)
    D=min(max(2*Rp,3.75),(13.5-Rp)/1.5); R=Rp+D/2
    E=Etot(R,D); Vw=4*pi*R*R*D
    print(V, log10(E/Vw/u), log10(E/(u*Vw)), log10(E/(u*V)), log10(E/u))
# 30   31.694 31.694 33.074 34.552
# 100  31.346 31.346 32.726 34.726
# 300  31.277 31.277 32.417 34.894
# 1000 31.492 31.492 32.151 35.151

# QI (mandatory, F3): tau = Delta/(v c)
for V,D in ((30,3.855),(100,5.759),(300,6.231),(1000,4.864)):
    tau=D/(0.1*c); print(V, log10(rmean(D)/(A/tau**4)))   # 72.72 73.07 73.14 72.93

# Krasnikov gr-qc/0207057 sec V.B.2 : 1e-3 g pocket + 1e-4 g portal, l1 ~ l_Planck
hbar=1.054571817e-34; lP=sqrt(hbar*G/c**3); rhoP=c**7/(hbar*G*G)
E=1.1e-6*c**2; VX=4*pi**2*lP**3; rho=E/VX
log10(rho/u)      # 106.61  <- governing
rho/rhoP          # 1.28    <- it IS a Planck-density layer (his own l1 ~ 1)
log10(E/u)        # 3.83    <- totals-only artifact, V_device left free
E/u               # 6.79e3 m^3 = an 18.9 m cube

# VdB-class wall density LOWER bound (Delta <= R, neck R ~ 3e-15 m, v=1)
log10(K*1.0/(8*pi*(3e-15)**2)/u)     # 64.57

# FB-5: bubble radius to reach Gamma_rho = 15, and its QI cost (Delta=R/8, v=0.1)
tgt=u*1e15; R=sqrt((c**4/(8*pi*G))*(0.01/4)*64/tgt); tau=(R/8)/(0.1*c)
R, log10(tgt/(A/tau**4))             # 7.2747e9 m , 89.52 orders

# lambda-scaling exchange rate (design doc sec 1.3, exact)
# totals ∝ λ , densities ∝ λ^-2  =>  1 order of total costs 2 orders of density
```

Anchors taken from logged runs / frozen files, not recomputed: `u* =
1.4559003e7` [`data/artifacts/n8/t1_floor_volumetric.json`]; `1.3638e40`
[Q-27, `data/t2_search/boundary/poly_mshell_ext/summary.json`]; `−2.8e42 J`,
`−1.2e43 J` [`docs/s1-vdb-design.md` §4.3]; `−2.2010e39 J/m³`, `A = 3.7178e-62`
[`docs/qi-analysis.md` §1.2, §1.4]; grid constants [`docs/s1-vdb-design.md`
§2.1, §4.1–4.2]; schedule [`.claude/TASK_QUEUE.md` Q-29].

---

## §9 Compliance

**F1–F4 CLEAN.** No vacuum-energy extraction is proposed or implied — every
supply number is a static (T = 0) bulk density and FB-4 explicitly closes the
extraction-flavoured levers (F1). No reactionless thrust: the only momentum
result invoked is P1's O3, which is a *negative* (static Casimir has
T⁰ⁱ ≡ 0) (F2). Every S1-B configuration priced here violates the flat-space
Ford–Roman QI by ~72.7–73.1 orders and is reported as such; no QI compliance
is claimed at any macroscopic scale, and Branch A's clearance criteria state
explicitly that a metre-scale compliance report is a bug, not a discovery
(F3). No portal or capability date appears anywhere in this report — the dates
in §6.3 are internal decision gates for a physics campaign, not delivery
timelines (F4).
