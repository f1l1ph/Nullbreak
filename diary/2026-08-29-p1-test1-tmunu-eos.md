---
tags: [diary, t1, t2, casimir, stress-tensor, warp, eos]
date: 2026-08-29
---

# 2026-08-29 — P1 Test 1: the Casimir stress tensor has the wrong SHAPE

CPU-only, no Docker, ~25 s of compute. The interesting part of today was not
a number, it was a tensor.

## What was actually asked vs what was new

The brief asked for ρ, p_∥, p_z for the flat Ir pair at 0.7 nm and the N8
stack — but that is **Q-18**, run 2026-08-25 and committed. So I made the
supply half a *reproduction* (gate G4 re-derives every committed 0.7 nm row
of `data/t2_demand/t1_stress_tensor.json` to **dev 0.00e+00**) and spent the
session on the half nobody had done: writing down what the *demand* side's
equation of state actually is, and putting the two next to each other.

Three brief corrections went into report §0: "Ir" is **iridium** (the Q-9
palette entry is the iridium registration, not an infrared dataset — checked
`data/materials/ir/`, the 5.27 eV Michaelson work function and the fcc
a = 3.839 Å in the model of record); **N8 is not corrugated** (it is a 1-D
planar Ir-film/vacuum-gap multilayer — the corrugated things are the 50 nm
SCUFF designs, nine orders shallower); and P1-T1's supply half was already
on disk.

## The new machinery

I wrote an independent numerical Einstein-tensor routine (4th-order central
FD on the analytic 4-metric → Γ, ∂Γ, Riemann, Ricci, G_{μν}) rather than
reaching for Warp Factory, because Docker was excluded. It reproduces the
closed-form Alcubierre energy density to **8 × 10⁻⁸** and its Minkowski
round-off floor is 2.8 × 10⁻⁸ of the signal. Cheap insurance that paid off.

## The finding

The **thin-wall Alcubierre EOS is exact and clean**: as σR → ∞ (checked at
σR = 10², 10³, 10⁴, converging as 4/(σR)),

    ρ_wall < 0,  (p₁,p₂,p₃) = (3ρ, ρ, −ρ),  T^μ_μ = 2ρ_wall,

with the +3 tension along the **direction of travel**, +1 along the other
wall tangent, and −1 (compression) along the **wall normal**.

The Casimir gap is the other way round: tension along the plate normal
(η = p_z/ρ̄ = **2.049** pair, **1.929** N8 record gap — not PEC's 3, because
0.7 nm iridium sits in the vdW→retarded crossover and tunneling flattens it
further), compression in-plane, and **exactly traceless**.

So there are three obstructions, and only one of them is the 32 orders:

1. **Trace.** Vacuum-gap Casimir is traceless by conformal invariance of the
   free Maxwell field — for any material, gap, geometry. The wall needs
   T^μ_μ = 2ρ. The only source of trace on offer is the plate matter, which
   is +13.8 orders of *positive* energy. The component-not-net rider again,
   now with a tensor reason attached.
2. **Sign pattern.** Best orientation is plate normal along the direction of
   travel; then 2 of 3 stress components sign-match and the third is wrong.
   In the ideal-PEC limit the residual is exactly (0, 2ρ, 0) — a pure
   uniaxial tension with zero energy density, i.e. the trace deficit again,
   and NEC-violating on its own. Two obstructions, one mechanism.
3. **Momentum.** Static Casimir has T^{0i} ≡ 0. Scanning the gen_alc wall
   gives |j|_max/|ρ|_max = **33.95** — which independently reproduces Warp
   Factory's ~37 (T^{0i} ∝ v vs T^{00} ∝ v² at v = 0.1). Two completely
   different codebases, same number. That is the strongest external check
   the new Einstein routine has.

Quantified honestly: the shapes are **not orthogonal** — best-case cosine
0.90 (N8 record cell vs an idealised thin wall), dropping to 0.42 against a
realistic wall carrying momentum. Least-squares residual after the best
Casimir subtraction: 44–55 % of ‖T_warp‖ (thin) / 86–92 % (realistic), and
**the residual is NEC-violating in all twelve pairings**. So Casimir does not
convert the exotic-matter problem into a non-exotic remainder.

## Judgment calls made

* Reported the per-cell w_z = 3.36–4.13 (> PEC's 3) **and immediately
  labelled it a convention artefact** (ρ_cell is diluted by film volume,
  p_z is not — it is continuous through the films). The physical anisotropy
  is the gap-attributed η, both < 3. Flagged in the report as caveat C2 so
  nobody reads it as an F3 event.
* Graded the Lentz/Bobrick–Martire comparison as **not a ratio test**: those
  families want ρ ≥ 0, so Casimir's ρ < 0 is the wrong resource, full stop.
  Did not try to manufacture a p/ρ comparison that would have been fake.
* Scoped the generality: obstructions (1) and (3) are generic to any warp
  source with T^μ_μ ≠ 0 or T^{0i} ≠ 0; obstruction (2) is Alcubierre-specific
  as stated and should be recomputed per family. Said so in C5 rather than
  over-claiming a theorem.

## Ledger

Central 12.64 / buildable 15.24 **untouched**; the Q-18 artifact reproduced,
not edited; the demand ledger (31.6–33.2 orders above the floor, 68.5–75.3
above the Ford–Roman ceiling) restated as-is. Fast suite 109 passed, 3
deselected. F1–F4 clean — no extraction, no thrust (the momentum result is a
*negative*), F3 exercised as gates, no timeline.

Report `data/research/agent_reports/theorist/2026-08-29-p1-test1-tmuv.md`;
script `scripts/t1_p1_tmunu_eos.py` (`--check` 11 gate groups PASS ~9 s);
artifact `data/artifacts/p1/tmunu_eos.json`.

`diary/_index.md` is dirty from another session — line added to the working
tree only, not staged (T1-26 precedent).
