---
date: 2026-08-27
task: Q-37 (Adhesion-Limited Sub-0.7 nm Ceiling)
type: analysis
tags: [t1, n8, floor, adhesion, granularity, f3]
status: done
---

# Q-37 — Adhesion-limited sub-0.7 nm ceiling: +0.29 orders on paper, blocked by granularity, floor stays 0.7 nm / 12.64

**Verdict in one line.** A 0.5 nm gap would deepen the volumetric ceiling by
**+0.288 orders** (u(0.5)/u(0.7) = 1.939), and that gain is remarkably
systematic-immune (≥ +0.21 orders under every standing bracket) — **but the
lever is closed on its premise, not its ratio**: at 0.5 nm the gap is 1.84 Ir
atomic diameters and the optimal film is 2.12 ML, so the binding constraints
are granularity and film continuity, which adhesion control does not address.
Casimir adhesion contribution is 0.53 % of 2γ_Ir — adhesion is contact
chemistry, and any termination layer that would reduce it is itself ~0.2–0.3 nm
thick, i.e. half the gap. **Number of record unchanged: u\*(0.7, 0.5203) =
1.4559e7 J/m³ = 12.64 orders.** No escalation (conditional ceiling +0.29 <
0.5-order bar; and it is conditional on a gap that cannot exist as a
continuum).

Script `scripts/t1_adhesion_ceiling.py` (`--check` 15 pins PASS ~1 min, incl.
bit-exact record reproduction and bit-exact cross-pins against the
m03-forensics sub-nm sweep); artifact `data/artifacts/q37/adhesion_ceiling.json`.

## §0 Verify-briefs corrections (frozen-doc cross-check)

1. **"via lifshitz_ref.py"** — `lifshitz_ref.py` is the Fresnel/quadrature
   core; the Ir/vacuum stack with SRM + tunneling per N8 lives in
   `scripts/t1_floor_volumetric.py` (`u_of(s, t, tun="worst", srm=True)`, the
   exact Q-31/Q-36 record path, itself built on lifshitz_ref). Computed there.
2. **Queue numbering collision:** `.claude/TASK_QUEUE.md` carries TWO "Task
   Q-37" entries — the S1-D crossing chart (BLOCKED on S1-B, correct) and this
   adhesion task (DISPATCHED). This report answers the adhesion entry only;
   the S1-D entry is untouched. Flag for the queue owner to renumber.
3. **Prior art:** the m03-forensics report (2026-08-26) already swept
   u(s, t\*) over [1.0, 0.3] nm on the same path ("0.7 → 0.5 nm buys only
   0.29 orders corrected"). This task reproduces that curve bit-exactly
   (pins P2), then adds what the forensics sweep did not have: the ε-band /
   image-force / percolation brackets ON THE RATIO, the τ-model validation at
   0.5 nm, the T_μν audit, and the adhesion-premise grading.

## §1 The curve (record path, SRM + worst-variant tunneling, t\* re-optimized)

| s (nm) | t\* (nm) | t\*/s | u\* (J/m³) | supp_tun | orders to 700 | gain vs 0.7 |
|---|---|---|---|---|---|---|
| 0.50 | 0.4700 | 0.940 | 2.8231e7 | 0.678 | 12.348 | **+0.288** |
| 0.60 | 0.4860 | 0.810 | 2.0605e7 | 0.840 | 12.485 | +0.151 |
| 0.70 | 0.5203 | 0.743 | 1.4559e7 | 0.937 | 12.636 | 0 (record) |
| 0.80 | 0.5724 | 0.715 | 1.0197e7 | 0.979 | 12.790 | −0.155 |
| 1.00 | 0.6979 | 0.698 | 5.3209e6 | 0.998 | 13.073 | −0.437 |

**u(0.5)/u(0.7) = 1.9391 = +0.2876 orders.** Report-blocking gates all PASS:
t\*(s) re-optimizes strictly monotonically (R1), u\*(s) strictly decreasing
(R2), tunneling suppression deepens monotonically toward small s (R3:
0.678 → 0.998). Running exponent over 0.7 → 0.5 nm is s^−1.97 — the corrected
curve is already deep in the softened (vdW + tunneling) regime; a naive s^−3
extrapolation would have promised +0.44 orders. Diminishing returns per nm are
themselves part of the finding.

## §2 The gain survives every standing systematic (correlated brackets)

The dominant floor systematics are gap-correlated and largely **cancel in the
ratio** — charged identically on both sides:

| bracket | u(0.5) | u(0.7) | gain (orders) |
|---|---|---|---|
| central (worst-variant tunneling) | 2.823e7 | 1.456e7 | **+0.288** |
| Ir ε source band, per spine (A/B/renorm) | — | — | +0.2874…+0.2881 |
| image-force branch, gap-scaled W_eff (§3) | 1.278e7 | 7.874e6 | +0.210 |
| percolation-constrained t = 1.0 nm (Q-31 rung 1) | 2.358e7 | 1.296e7 | +0.260 |
| percolation-constrained t = 3.1 nm (Ir ALD onset) | 1.108e7 | 6.703e6 | +0.218 |
| 3 ML continuity floor t = 0.665 nm | 2.712e7 | 1.432e7 | +0.277 |

- **ε band:** width at 0.5 nm is 0.125 orders vs 0.124 at 0.7 nm (the ±0.13 of
  record is unchanged by gap), and the per-spine spread of the GAIN is
  ±0.0004 orders — the ε systematic is fully correlated across gap. **The
  +0.288 gain exceeds the ±0.13 band ×2.2** → the queue falsifier ("≤0.15
  orders → close as engineering-limited") does **NOT** fire.
- **Work function bracket** (Michaelson 5.00/5.27/5.76 eV): −3.8 %/+6.5 % on
  u(0.5) — slightly wider than at 0.7 (−1.4 %/+1.9 %) but second-order.

## §3 Image force — quantifying N8's "bites much harder at 0.5 nm"

N8 §4c's illustrative anchor (W_eff = 2 eV, gap-independent) charges −46.0 %
at 0.5 nm vs −45.9 % at 0.7 nm — i.e. at FIXED effective barrier the fraction
is gap-flat, and N8's qualitative warning is not reproduced. The gap-dependence
enters because barrier lowering itself scales with gap: a Simmons-type
ΔW ∝ 1/s calibrated to N3b §3's 2 eV at 0.7 nm gives W_eff(0.5) = 0.69 eV
[calc], under which u(0.5) → 1.278e7 (−54.7 %). Even so the branch-consistent
gain is **+0.21 orders** (both gaps charged). Scope caveat: at W_eff ≈ 0.7 eV,
τ_midgap ≈ 0.12 — the QCM junction is stretched beyond its τ ≪ 1 regime (the
same model-scope zone forensics flagged below 0.2 nm at bulk W), so this is a
one-sided illustrative bracket, not a certified band. Either way the
image-force risk **reduces, and does not erase,** the sub-0.7 gain.

## §4 Tunneling validation at 0.5 nm (dispatch requirement)

- τ-model regular: τ_wkb(s_eff) = 6.80e-6, τ_midgap = 2.61e-3, both in (0,1);
  all 9 variant × γ_t junction ε(iξ) finite and ≥ 1 over ξ ∈ [1e11, 1e19]
  rad/s — **no new singularities** (pin P3).
- F3 direction gate: all 9 variants SUPPRESS at 0.5 nm (pin P4); worst variant
  is unchanged across the whole grid (cond_mid/au_anchor — no variant
  crossover, the maximin surface is smooth).
- The charge grows from −6.3 % (0.7 nm) to −32.2 % (0.5 nm), monotonically —
  consistent with forensics' finding that Ir's per-area growth never turns
  over down to 0.07 nm; 0.5 nm is comfortably above the < 0.2 nm model-scope
  artifact zone.

## §5 T_μν audit at 0.5 nm (Q-18 machinery; pins P5 PASS)

Flat Ir pair at s = 0.5 nm: E = −5.518e-2 J/m², ρ̄ = −1.104e8 J/m³,
p_z = −2.243e8 J/m³ (direct integral vs −dE/ds: dev 5e-5), p_∥ = +5.699e7,
**η = p_z/ρ̄ = 2.033** — the exact −dln|E|/dln s identity holds to 2e-7, below
PEC's 3, continuing Q-18's vdW-crossover trend (η = 2.05–2.27 at 0.7–5 nm).
N8 stack (0.5, t\* = 0.470): ρ_cell = −4.298e7, p_z(gap) = −1.928e8,
η_gap = 2.312, p_∥,cell = +2.819e7; NEC combos ρ+p_z = −2.358e8,
ρ+p_∥ = −1.479e7 J/m³ — same structure as the 0.7 nm record row, nothing
anomalous. **QI/F3: static T = 0 equilibrium — no sampling-time bound
applies; structural envelopes clean:** u_worst(0.5)/u_PEC-envelope(0.5) =
4.07e-3 ≪ 1, |E_add| ≤ 1.02 |E_flat,bulk| at every t, η < 3, all tunneling
variants suppress. **No worldline-QI anomaly; no F3 bug.**

## §6 Ruling — why the lever closes anyway

The falsifier tested the wrong failure mode. The gain is real and
systematic-immune on paper, but the task's premise — "adhesion control unlocks
s = 0.5 nm" — fails on three counts independent of adhesion energy:

1. **Granularity:** 0.5 nm = 1.84 Ir atomic diameters (0.7 nm = 2.58, already
   flagged "not a continuum gap" in N8 §6). A gap under two atoms wide is not
   a vacuum gap in the Lifshitz sense; the continuum model is being quoted
   outside its own validity.
2. **Film continuity:** t\*(0.5) = 0.470 nm = 2.12 ML — thinner than the
   record's 2.35 ML film, moving DEEPER below every measured percolation
   threshold (Q-31: thinnest measured continuous film of any metal ≈ 1 nm
   sputtered Pt analogue). The film side of the premise degrades as the gap
   side "improves".
3. **Adhesion is not the Casimir energy:** |E_add(0.5, t\*)| = 2.74e-2 J/m² =
   **0.53 % of 2γ_Ir** (5.2–6.2 J/m²). Jump-to-contact is driven by contact
   chemistry, and every known route to reducing it (adsorbed terminations,
   SAMs, oxide interlayers) adds ≥ 0.2–0.3 nm of matter per surface — which
   consumes the gap it was meant to protect. Adhesion engineering at 0.5 nm is
   self-defeating in the same way Q-34's zero-volume walls were.

**Ruling (judgment-call precedent 2026-07-31):** the assumption "gap
engineering cannot improve the floor" is **replaced, not dropped**: a sub-0.7
gap is worth +0.21…+0.29 orders *conditional on existing*, and the floor stays
at 0.7 nm because granularity + continuity bind there — **the 0.7 nm floor is
granularity-limited, not adhesion-limited.** Recorded as a conditional ceiling
(like Q-34's +0.469), not available headroom. Central 12.64 unchanged;
buildable 15.24 untouched; no funding escalation (+0.29 < 0.5-order bar even
if granted).

## §7 F1–F4

Static T = 0 Casimir throughout; no extraction, no thrust, no timeline. F3
exercised twice by construction (P4 direction gate; §5 audit) — every
tunneling variant suppresses, no QI-adjacent anomaly. The one |E|-increasing
lever in this report (+0.29 orders at 0.5 nm) is explicitly graded
NOT-buildable and NOT-achievable; do not relay as headroom.
