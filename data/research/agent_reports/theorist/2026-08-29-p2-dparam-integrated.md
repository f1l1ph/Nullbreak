---
tags: [t1, theorist, casimir, feibelman, d-parameters, iridium, floor, systematic, p2, q39, n8]
type: agent-report
date: 2026-08-29
task: P2 — integrate the measured/computed Ir d-parameters into the 0.7 nm volumetric floor, replacing the rigid ±0.1 nm reflection-plane proxy
script: scripts/t1_floor_volumetric.py (`--check` = 14 pins P0–P14 PASS ~23 s; `--dparam --json` ~90 s; `--record --rp-mode rigid` = legacy)
artifact: data/artifacts/p2-dparam/floor_dparam.json (NEW; data/artifacts/n8/t1_floor_volumetric.json byte-untouched)
inputs: data/research/agent_reports/theorist/2026-08-29-p2-ir-dparam.md,
        data/artifacts/q39/ir_dperp_per_xi.json, data/artifacts/q39/d_parameter_palette.json,
        scripts/t1_q39_dparam_palette.py, scripts/t1_feibelman_ir.py, scripts/lifshitz_ref.py
status: delivered — CPU-only, no Docker, no SCUFF-EM; no frozen doc edited; no number of record moved
---

# P2 — the 0.7 nm floor with a material-aware reflection plane

## §0 Verdict, up front

**NO ESCALATION. Both pre-registered falsifiers PASS with margin.** The central
value does **not** move (0.0000 orders in the band convention, +0.0790 in the
signed convention, against a ±0.2 bar) and the band **narrows by ×2.17**
(0.2823 orders full width against a 0.8-order bar; the rigid proxy it replaces
was 0.6129). Central **12.6356** and buildable **15.2407** untouched.

**One F3 flag is raised and it is a bookkeeping flag, not a sign risk.** The
brief's `±0.11` gate fires under an *orders* reading (governing half-width
±0.1411 > 0.11) and is comfortably clear under the *shift* reading in which
the palette is actually stated (max |δ_eq| = 0.04574 nm, inside the Q-39 Ir
palette bound 0.08423 nm and inside the old ±0.1 nm proxy). **Nothing widened:
every material-aware displacement is smaller than the number it replaces.**
Verify-briefs note in §5: there is no `±0.11` anywhere in the frozen record.

**The genuine sign risk is separate and is flagged explicitly (F3):** the
unscreened Persson–Zaremba jellium row M5 is the only model that makes |E| go
**up** (12.5052, −0.1304 orders). It is carried visibly as a band edge and is
**never headroom**.

**The new physics content is the signed statement, which the rigid proxy could
not make.** All four screened, material-informed models put the iridium
reflection plane **further into the metal** than the record path does. The
record's plane sits at the N3 SRM shift (+0.00313 nm), and the SRM-extracted
d-parameter row M4 lands on it (+0.00338 nm, +8.3 %) — i.e. **the floor of
record is already sitting on the *lower bound* of the d-parameter family.** The
better-founded models say the plane recedes 8–15× further, which moves the
floor **+0.079 to +0.140 orders deeper (worse)**. That is a one-sided,
small, and now-quantified debit; it is not headroom and it does not reach any
escalation bar.

---

## §1 What changed in the model

`scripts/t1_floor_volumetric.py` charged the "where exactly is the mirror
surface" systematic as a **material-blind rigid ±0.1 nm/surface displacement**
(N8 §7.2), chosen before any iridium surface-response number existed. It now
charges it from **iridium's own optical data**, frequency by frequency.

### 1.1 The currency

The per-ξ curves d⊥,Ir(iξ) of the P2/Q-39 extension are reduced to a
**per-surface equivalent rigid shift**

    δ_eq(model, s)  such that  |E_flat,Ir^rigid(s, δ_eq)| = |E_flat,Ir^dpar(s, d⊥(iξ))|

(`t1_feibelman_ir.equiv_rigid_shift` on `E_flat_dpar`). This is an
**energy-matched exact reduction** of the per-ξ physics for the flat Ir pair,
not an approximation of it; the only transfer assumption is that the flat-pair
δ_eq carries to the periodic stack, which is the *same* assumption the repo
already makes for the N3 nonlocal correction (`srm_shift_nm`, validated by pin
P10). Sign convention is the repo's throughout: **shift > 0 = plane recedes
into the bulk = s_eff larger = |E| DOWN = floor worse**; δ_eq = −⟨w⟩·d⊥ with
⟨w⟩ ≈ 0.825 the TM weight (Q-39 pin Q2).

δ_eq is computed **live** in the floor script (not read from a table) and
pinned **bit-for-bit** against the committed Q-39 artifact — new pin P12,
worst deviation **0.0e+00 nm** over all five models.

### 1.2 Two readings, both carried

A rigid ±0.1 nm proxy is an *error bar*; a d-parameter is an *absolute plane
location*. The script now reports both, and says which is which:

* **ABSOLUTE** — δ_eq *is* the total plane displacement, bulk nonlocality
  included, so it **replaces** the N3 SRM shift instead of adding to it. That
  this is legitimate is measured, not assumed: M4 (the row extracted from the
  repo's own SRM r_TM on tabulated ε) reproduces `srm_shift_nm(0.7)` to +8.3 %,
  so **the record already charges the M4 row and nothing is double-counted.**
  This reading gives the *signed best estimate*.
* **CENTRED** — δ_SRM ± δ_eq, i.e. δ_eq read as an error bar about the record
  plane. This is P2's `n8_regression` convention and the one the theorist
  report's band table uses. This reading gives the *band*. It reproduces the
  report's rigid row exactly (12.3745–12.9874 vs the report's 12.374–12.988)
  and its M2 row exactly (12.5531–12.7250 vs 12.553–12.725).

### 1.3 API and flags

| element | what it does |
|---|---|
| `--rp-mode dparam` | **DEFAULT.** Material-aware Ir d-parameters. |
| `--rp-mode rigid` | Legacy ±0.1 nm proxy as the governing band, for comparison. |
| `--dparam [--json]` | The P2 pathway: 0.7 nm record path end-to-end → `data/artifacts/p2-dparam/floor_dparam.json`. |
| `u_at_shift(s,t,δ,tun,…)` | u at an **arbitrary** per-surface plane displacement, period-preserving, tunneling maximin re-evaluated at s_eff. |
| `t_star_at_shift(...)` | t\* re-optimised at a fixed plane (envelope check). |
| `dperp_equiv_shifts_nm(s, source=…)` | δ_eq per model, `live` / `artifact` / `auto`. |
| `reflection_plane_systematic(...)` | The whole block; always emits the rigid rows too. |
| `orders_below_700(u)` | log₁₀ gap to the 700 kg/m³ ship target. |

Backward compatibility: the legacy `reflection_plane_band` key in the record
payload is **unchanged** (rigid ±0.1 nm, absolute convention, film-γ tunneling
minimum), so `data/artifacts/n8/t1_floor_volumetric.json` stays a superset. The
new material-aware block is a separate key, `reflection_plane`.

### 1.4 Two accounting fixes made along the way

1. **The old band under-charged its own tunneling.** The `record()` band rows
   minimised over the 3 tunneling variants at the **film** γ_t only, while
   `u_of` takes the full maximin over 3 variants × 3 γ_t rungs. At the record
   plane that was a 5.5 % inconsistency (the band's shift-0 point did not equal
   u\*). `u_at_shift` uses the full maximin, and **pin P11 asserts
   `u_at_shift(s, t, δ_SRM) == u_of(s, t, srm=True)` bit-exactly (dev 0.00e+00)** —
   the band is now provably the same model as the record, evaluated at a
   different plane.
2. **A repeat of the Q-39 argparse trap was caught and structurally blocked.**
   A bare `--json` with `const=<committed N8 path>` clobbered
   `data/artifacts/n8/t1_floor_volumetric.json` from the `--dparam` pathway on
   the first run. Caught by `git status`, restored with `git checkout`. The
   const is now a sentinel resolved per pathway, **plus a hard refusal**: the
   script exits rc 2 rather than write the N8 artifact from a pathway that did
   not recompute it.

### 1.5 New pins (all PASS; battery is now 14 gates, ~23 s)

| pin | statement | result |
|---|---|---|
| P11 | `u_at_shift(δ_SRM)` ≡ `u_of(srm=True)` on the record path | **dev 0.00e+00** |
| P12 | live δ_eq ≡ committed Q-39 artifact, 5 models | **0.0e+00 nm** |
| P13 | **F3**: every *screened* model is spill-IN (δ_eq > 0 ⟹ u ≤ u\*); the one spill-OUT row is the jellium sign-risk marker | ok, 5/5 |
| P14 | max\|δ_eq\| < Q-39 Ir palette bound < legacy rigid proxy | 0.04574 < 0.08423 < 0.1 nm |

Repo fast suite alongside: **109 passed, 3 deselected** (no Docker).

---

## §2 The re-run — 0.7 nm record path, SRM + worst tunneling

`python scripts/t1_floor_volumetric.py --dparam --json`

**Record path reproduced exactly first:** s = 0.7 nm, t\* = 0.5202843 nm
(golden-section, unconstrained), SRM shift +0.0031266 nm/surface, worst
tunneling variant `cond_mid/au_anchor` (τ = 2.472e-04),

> **u\* = 1.4559003e7 J/m³ = 1.6198e-10 kg/m³ = 12.6356 orders below 700 kg/m³**

bit-identical to the number of record (P11 dev 0.00e+00).

### 2.1 Per-model plane locations and the floor they imply (ABSOLUTE reading)

| model | what it is | δ_eq (nm/surface) | u (J/m³) | orders | Δ vs record |
|---|---|---:|---:|---:|---:|
| *record path* | N3 SRM shift only | *+0.003127* | *1.4559e7* | *12.6356* | *—* |
| M4 SRM tab-ε | extracted from the repo's own nonlocal r_TM; **lower bound** | +0.003385 | 1.4532e7 | 12.6364 | **+0.0008** |
| M2 LRA + ε_b,Ir | Mortensen Eq. (16a) with Ir's measured interband background | +0.027763 | 1.2138e7 | 12.7146 | **+0.0790** |
| M1 LRA-jellium | P2 dispersive row on record | +0.028748 | 1.2047e7 | 12.7179 | +0.0822 |
| M3 HDM native | Ir's own β = √(3/5)v_F, **no free amplitude** | +0.045737 | 1.0556e7 | 12.7753 | **+0.1397** |
| **M5 PZ unscreened** | jellium r_s = 3 asymptote — **SIGN RISK, spill-OUT** | −0.042091 | 1.9659e7 | 12.5052 | **−0.1304** |

Screened-model range: **12.6364 – 12.7753**, i.e. **entirely on the worse side
of the record**. M4's near-coincidence with the record row is the no-double-count
proof from §1.2.

### 2.2 Revised central and band

**Central: 12.6356 orders (u\* = 1.4559003e7 J/m³) — UNCHANGED.**
Following the theorist report's prescription, the material-aware correction is
charged as a *band* about the record plane; the number of record does not move
and no frozen doc was edited.

**Band (governing, "envelope"): 12.5038 – 12.7861 orders, half-width ±0.1411.**
Amplitude ±0.045737 nm = max |δ_eq| over the screened material-informed set,
driven by **M3 HDM native** — the model with no free amplitude, i.e. the
conservative choice among the material-informed rows. In energy:
**u ∈ [1.0296e7, 1.9721e7] J/m³** (−29.3 % / +35.5 % about u\*).

**Band (best estimate, the report's recommended dispersive width):
12.5531 – 12.7250, half-width ±0.0859**, amplitude ±0.027763 nm (M2, the row
that carries Ir's own measured ε_b(iξ)). u ∈ [1.1852e7, 1.7606e7] J/m³
(−18.6 % / +20.9 %).

**Signed best estimate (ABSOLUTE reading, reported as a diagnostic, not as the
new central): 12.7146 orders (M2), range 12.6364 – 12.7753 over the screened
set.** The floor is, on the best material evidence, **0.079–0.140 orders
deeper than the record**, one-sided.

### 2.3 t\* re-optimisation (envelope check)

The band holds t at the record t\* and preserves the physical period. A
receding plane thins the *optical* film (t_eff = t − 2δ), so t\* should drift
up; if it drifted far, the band rows would be evaluated off the optimum. Both
checked by full golden-section re-optimisation at fixed plane:

| model | δ_eq (nm) | t\* (nm) | u at record t\* | u re-optimised | recovery |
|---|---:|---:|---:|---:|---:|
| M2 | +0.027763 | 0.5203 → **0.5934** | 1.2138e7 | 1.2206e7 | **0.0024 orders** |
| M3 | +0.045737 | 0.5203 → **0.6490** | 1.0556e7 | 1.0744e7 | **0.0077 orders** |

The band is robust: re-optimising t\* recovers ≤ 0.008 orders, so the band's
worse edge is at most 12.7784 rather than 12.7861. Side observation worth
recording: the material-aware shift pushes t\* from 2.35 to 2.68–2.93 Ir(111)
monolayers, i.e. **closer to, but still below, the 3 ML (0.665 nm) continuity
floor** — it does not by itself repair the buildability flag that makes the
buildable number 15.24 rather than 12.64.

### 2.4 The other two record points (same run, `--record`)

| point | central (orders) | rigid ±0.1 half-width | d-param envelope half-width | tightening |
|---|---:|---:|---:|---:|
| a_buildable, s = 5 nm | **15.2407** | ±0.0457 | **±0.0230** | ×1.99 |
| b_litho, s = 2.5 nm | **14.2786** | ±0.1068 | **±0.0518** | ×2.06 |
| c_physics_floor, s = 0.7 nm | **12.6356** | ±0.3064 | **±0.1411** | ×2.17 |

Centrals untouched at every gap. The tightening grows as the gap shrinks,
because a fixed plane error costs more at small s — which is exactly why this
systematic mattered most at 0.7 nm and why replacing the proxy was worth doing.

---

## §3 Comparison table — rigid ±0.1 nm vs material-aware

All rows: s = 0.7 nm, t = t\* = 0.5202843 nm, SRM + worst-variant tunneling
maximin, period-preserving, same TMM, same quadrature (n = 64, M = 24).

| band charged | amplitude (nm/surface) | u low (J/m³) | u high (J/m³) | orders band | half-width | vs rigid |
|---|---:|---:|---:|---|---:|---:|
| **rigid ±0.1 nm (PREVIOUS)** | 0.100000 | 6.4769e6 | 2.6562e7 | **12.3745 – 12.9874** | **±0.3064** | ×1 |
| palette const 1 Å (Q-39 bound) | 0.082429 | — | — | *(bound row, Q-39)* | *±0.253* | ×1.21 |
| **d-param envelope (NEW DEFAULT)** | 0.045737 (M3) | 1.0296e7 | 1.9721e7 | **12.5038 – 12.7861** | **±0.1411** | **×2.17** |
| d-param best estimate (M2) | 0.027763 | 1.1852e7 | 1.7606e7 | 12.5531 – 12.7250 | ±0.0859 | ×3.57 |
| d-param lower bound (M4) | 0.003385 | — | — | 12.6252 – 12.6462 | ±0.0105 | ×29.2 |

Deltas against the previous rigid-shift band:

* **central: 0.0000 orders** (band convention) — the record is untouched;
  **+0.0790 orders** if the signed absolute reading is adopted instead.
* **band lower edge (better floor): 12.3745 → 12.5038, +0.1293 orders** — the
  optimistic edge retreats; the "it might be 12.37" tail is gone.
* **band upper edge (worse floor): 12.9874 → 12.7861, −0.2013 orders** — the
  pessimistic edge also retreats.
* **full width: 0.6129 → 0.2823 orders, a ×2.17 tightening.**

The three P2-report rows this reproduces bit-for-bit as a cross-check:
rigid 12.374–12.988 (±0.307), M1 12.550–12.728 (±0.089), M2 12.553–12.725
(±0.086). The script's numbers are 12.3745–12.9874 (±0.3064) and
12.5531–12.7250 (±0.0859) — agreement to the last quoted digit, from a
different code path (`t1_floor_volumetric.u_at_shift` vs
`t1_feibelman_ir.u_n8`).

---

## §4 Falsifier verdicts — stated plainly

### F-1 — central move > ±0.2 orders ⇒ ESCALATE

> **PASS. No escalation.**

* Band convention (the theorist prescription, and what is implemented as
  default): central move = **0.0000 orders**. The record is not re-priced.
* Signed absolute convention (diagnostic): **+0.0790 orders** (M2), worst
  material-informed row **+0.1397** (M3). Both inside ±0.2.
* Every reading passes; the criterion does not fire under any of them.

### F-2 — band wider than 0.8 orders ⇒ ESCALATE

> **PASS. No escalation. The band NARROWED.**

Governing full width **0.2823 orders** (±0.1411) against a 0.8 bar. The band it
replaces was 0.6129 orders wide. Even the full span including the sign-risk row
in the absolute reading (12.5052 → 12.7753) is **0.2701 orders**.

### F-3 — widening past the conservative palette ±0.11 ⇒ sign-risk flag

> **FLAG RAISED, and it is a units flag, not a physics one. Reported, not
> softened.**

* **Shift reading (the currency the palette is stated in): CLEAR.**
  max |δ_eq| = **0.04574 nm** < Q-39's Ir palette bound **0.08423 nm** <
  the legacy proxy **0.1 nm**. Pin P14. **Nothing widened** — every
  material-aware displacement is *smaller* than the number it replaces, at
  every gap, for every model including the sign-risk one.
* **Orders reading: FIRES.** Governing half-width **±0.1411 > 0.11**. But the
  quantity it exceeds is not a palette number in that unit (see §5), and the
  comparison it invites — 0.1411 against the previous 0.3064 — is a ×2.17
  *narrowing*. Under the report's recommended dispersive row (M2) the
  half-width is ±0.0859 and this reading is clear as well; the row that pushes
  it over is **M3 HDM native**, the *no-free-amplitude* model, i.e. the flag is
  raised by being conservative, not by being optimistic.
* **The real sign risk, flagged separately and explicitly (F3):** the
  unscreened Persson–Zaremba jellium row **M5** is the only model in the family
  that puts the plane *into the gap* (δ_eq = −0.04209 nm) and therefore raises
  |E|, to 12.5052 orders (−0.1304). Iridium's fitted conduction gas is
  r_s = 3.02 — exactly the row those constants belong to — so it cannot be
  dismissed as irrelevant; it is contradicted by every *screened* estimate,
  by both published Ag facets, and by the Optica-2021 bound-screening
  mechanism. **It is carried as a band edge and is NOT headroom.** Pin P13
  asserts it is the only |E|-increasing row and that all four screened models
  strictly reduce |E|.

### QI / firewall

Everything here is a **static T = 0 equilibrium Casimir energy**. There is no
sampling function, no Ford–Roman quantity, and **no QI claim attaches** — a
static energy density is not a QI-constrained observable, and any apparent QI
violation would be a bug, never a result (F3). F1/F2/F4 are not touched: no
extraction, no thrust, no date. The one |E|-increasing number in this report
(M5) is a documented model risk and is explicitly excluded from any
headroom claim.

---

## §5 Verify-briefs corrections and honest limits

* **"the conservative palette ±0.11" does not exist in the frozen record.**
  The nearby numbers of record are: the rigid proxy **±0.1 nm** (N8 §7.2), the
  Q-39 palette bound for Ir at |d⊥| = 1 Å, **0.08423 nm** (max over the palette
  0.08896 nm, Au), the Q-39 falsifier's "material-specific bounds" trigger at
  **±0.15 nm**, and the theorist report's rigid half-width **±0.307 orders** /
  palette half-width **±0.253 orders**. None is 0.11 in any unit. Both plausible
  readings are evaluated above rather than silently picking the flattering one.
* **The previous band the comparison is against is 12.3745–12.9874, not
  12.374–12.988 in a different convention.** There were two rigid ±0.1 nm
  conventions live in the repo: `record()` used an *absolute* shift with
  film-γ tunneling (12.2519–12.9713 at full maximin, 12.3676–12.9750), while
  P2's `n8_regression` centred the band on δ_SRM with the full maximin
  (12.3745–12.9874, the published one). The centred/full-maximin convention is
  what the theorist report quotes and is what the new code uses for every band,
  so the comparison is apples-to-apples; the legacy absolute rows are still
  emitted under the old key.
* **C1 — the amplitude for Ir is still not measured.** M1/M2 carry the assumed
  z0 = −1 Å; only M3, M4 and M5 predict their own amplitude and they disagree
  by ×13. That spread *is* the error bar, and it is why the envelope (not the
  best estimate) governs.
* **C2 — the flat-pair → stack transfer of δ_eq is an assumption**, the same
  one the repo already makes for the N3 SRM shift (pin P10 bounds the
  factorisation error at 0.96 % on the half-space). A genuinely per-ξ,
  per-interface d-parameter Fresnel boundary condition inside the multilayer
  Airy recursion was **not** implemented; it is the obvious next tightening and
  would change the stack rows, not the flat-pair reduction (which is exact).
* **C3 — M4 is a lower bound, not "the" answer** (no surface density profile;
  bulk longitudinal nonlocality only). Its value is that it validates the chain.
* **C4 — d∥ = 0 throughout** (charge neutrality), so TE does not respond. A
  nonzero d∥ would widen the band back toward the rigid proxy. No Ir(111) d∥
  is tabulated; unchanged open hole.
* **C5 — M4's k-window is a choice** (k\* = 1/(2s) fixed at the 0.7 nm gap,
  including for the 1.0/2.5/5.0 nm rows, to stay bit-consistent with the Q-39
  artifact). Halving/doubling k\* moves M4 by ≤ 1.2 % above 8 eV, 11.9 % at
  1 eV. M4 is ×13 inside the envelope, so this is not load-bearing.
* **No Feibelman d-parameter has ever been measured or computed for iridium,
  or for any 5d metal.** Everything above is a transfer from first-principles
  models driven by Ir's measured ε(iξ), not a measurement. RIG-P2 (a measured
  Ir d⊥) remains the metrology ask that would collapse this band to a number.

## §6 What this does NOT change

* **Central 12.64 / buildable 15.24 untouched.** No frozen doc edited, no
  committed artifact rewritten (`data/artifacts/n8/t1_floor_volumetric.json`
  verified unchanged by `git status` after the clobber incident of §1.4).
* Q-39's falsifier verdict, its palette bound, and its pre-registered Au
  reopening condition are unchanged.
* The record path itself is unchanged: the N3 SRM shift is still what `u_of`
  applies. The d-parameter work re-prices the *error bar* on that choice and
  says, with numbers, which side of it the truth is on.

## §7 Reproduce

```
source .venv/bin/activate
python scripts/t1_floor_volumetric.py --check                  # 14 pins, ~23 s
python scripts/t1_floor_volumetric.py --dparam --json          # P2 pathway, ~90 s
python scripts/t1_floor_volumetric.py --record                 # all 3 points, d-param default
python scripts/t1_floor_volumetric.py --record --rp-mode rigid # legacy proxy
```

Artifact: `data/artifacts/p2-dparam/floor_dparam.json`.

## §8 One-paragraph summary (relay-ready)

We used to charge our biggest remaining "how well do we know where the mirror
surface is" uncertainty as a blunt ±1 Å guess, chosen before anyone had a
number for iridium. We've now replaced it with iridium's own answer, computed
four independent ways from its measured optical data, frequency by frequency
across the band that carries 83 % of the floor's energy. The headline number
does not move: still 12.64 orders short of a ship's negative-mass density. The
uncertainty band around it shrinks by a factor of 2.2 — from ±0.31 to ±0.14
orders. Two useful things came out of it. First, we can now say which way the
error points: all four models built on iridium's real screening agree the
surface pulls *in*, which makes the floor very slightly worse, by 0.08–0.14
orders — a real but small debit, and one we could only guess the sign of
before. Second, we found the correction the floor already charges for
short-range quantum effects sits right at the *bottom* of that range, so we've
been carrying the most optimistic member of the family without knowing it.
Nothing escalates: both pre-registered failure conditions pass with room, and
the one model that would make the floor look *better* is an unscreened
free-electron idealisation that every other line of evidence contradicts —
it is on the record as a risk, not as headroom.
