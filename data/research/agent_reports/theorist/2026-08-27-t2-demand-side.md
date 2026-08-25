---
tags: [t2, demand, qi, stress-tensor, p1, vc, f3]
type: analysis
status: final
date: 2026-08-27
task: Q-18 (VC COMMAND 1 follow-up; scope data/vc/2026-08-26-t2-scope.md; roadmap §8-9)
scripts: scripts/t1_stress_tensor.py · scripts/t2_demand_vs_ceiling.py
artifacts: data/t2_demand/t1_stress_tensor.json · data/t2_demand/demand_vs_ceiling.{json,png}
---

# T2 demand-side alignment (P1) — full stress tensor + demand-vs-ceiling

## §0 Verdict — the VC's one question, answered

**T2 does not reopen the door for negative-energy transport. The wall is now
measured on both sides.** Every T2 family on disk demands its negative density
for durations at which the Ford–Roman ceiling sits **68.5–75.3 orders of
magnitude below** the demand, and **31.6–33.2 orders above** the certified N8
Casimir supply floor. Component alignment — the one factor never computed —
is now computed: it is worth at most a **factor 3.05–3.27 (0.48–0.51
orders)** in the best orientation, and turns **net negative** (−0.5 to −1.3
orders) once the binding NEC combination is priced like-for-like, because
T2's NEC deficit is momentum-flux-dominated and static Casimir supplies
exactly zero momentum flux. This is the scope page's plan-C branch: **supply
capped by theorem, demand tens of orders above it for every family we can
write down.** What survives is only the branch that asks for *zero* exotic
supply — the positive-energy soliton claims (Lentz 2021; Fell–Heisenberg
2021; Bobrick–Martire shells) — which this analysis cannot close and which
S1-A/B/C3 exist to test. Portals were already settled by theorem (negative
energy required; ~30-order gap): **closed.** Ship via negative-energy warp:
**closed on both supply and demand sides.** Ship via a genuinely
zero-violation soliton: **open, unresolved, and now the only funded question
left in T2.**

Roadmap falsifier check (stated in advance, §9): "a T2 family whose demand
triple lands within ~12 orders of the N8 supply floor at its own sampling
time" — nearest family measured at **31.6 orders**. Falsifier NOT triggered;
the lever roadmap stands.

---

## §1 P1-T1 — the full stress tensor (first time on the record)

No repo document had ever written down p_z and p_∥ — only energies (roadmap
§8). Computed by `scripts/t1_stress_tensor.py`: Lifshitz **pressure** by its
own direct integral (better-converged than the energy: finite-difference
cross-check agrees to 5×10⁻⁵), local audit-grade Ir ε of record. **Gate
battery 11/11 PASS** before the table is printed: PEC energy + pressure
analytic checks (≤0.2%), p_z vs −dE/ds at every gap, Ir audit pin
|E(5 nm)| = 4.12925e-4 J/m² (dev 1.5e-8), N8 pins u_local(0.7, 0.50) =
1.596e7 and u_local(5, 5) = 3.629e4 (dev ≤ 5.5e-5), stack→pair pressure
limit at t = 50 nm (dev 2.2e-4).

Conventions (stated, not hidden): ρ̄ = E/s is the gap-attributed mean
density (exact for PEC; for real mirrors part of the interaction energy
resides in the metal); p_z = T_zz in the gap = −dE/ds (exact, measurable);
p_∥ = (ρ̄ − p_z)/2 from tracelessness of the EM vacuum stress, gap-averaged.
Useful identity: **η ≡ p_z/ρ̄ = −d ln|E|/d ln s**, the local power law of
the energy — 3 for PEC (retarded), 2 in the pure van-der-Waals limit.

### Flat Ir pair (J/m³)

| s (nm) | E (J/m²) | ρ̄ | p_z | p_∥ | **η = p_z/ρ̄** | ρ+p_z | ρ+p_∥ |
|---|---|---|---|---|---|---|---|
| 5.0 | −4.129e-4 | −8.258e4 | −1.873e5 | +5.236e4 | **2.268** | −2.699e5 | −3.022e4 |
| 2.5 | −1.918e-3 | −7.674e5 | −1.663e6 | +4.477e5 | **2.167** | −2.430e6 | −3.197e5 |
| 1.0 | −1.332e-2 | −1.332e7 | −2.760e7 | +7.141e6 | **2.072** | −4.093e7 | −6.182e6 |
| 0.7 | −2.777e-2 | −3.968e7 | −8.129e7 | +2.081e7 | **2.049** | −1.210e8 | −1.887e7 |

### N8 stack (t\* per N8 §3; per-cell densities, per-gap stress, J/m³)

| s (nm) | t (nm) | ρ_cell | p_z(gap) | p_∥(cell) | η_gap | ρ_cell+p_z | ρ_cell+p_∥ |
|---|---|---|---|---|---|---|---|
| 5.0 | 2.984 | −3.897e4 | −1.542e5 | +2.878e4 | 2.477 | −1.931e5 | −1.019e4 |
| 5.0 | 5.0 (buildable) | −3.629e4 | −1.733e5 | +2.519e4 | 2.388 | −2.096e5 | −1.110e4 |
| 2.5 | 1.635 | −3.341e5 | −1.344e6 | +2.391e5 | 2.431 | −1.678e6 | −9.499e4 |
| 1.0 | 0.698 | −5.438e6 | −2.208e7 | +3.783e6 | 2.391 | −2.752e7 | −1.655e6 |
| 0.7 | 0.52 (floor) | −1.594e7 | −6.589e7 | +1.093e7 | 2.371 | −8.184e7 | −5.014e6 |

Stack rows use the local ε path (the SRM + tunneling corrections of record
rescale |E| by ≤ 7% at 0.7 nm and ≈ 0 at ≥ 1 nm, and largely cancel in the
ratios; the corrected floor density of record stays **u\* = 1.456e7**).
Stack gap pressure is −dE/dd of [new plate | gap d | frozen semi-infinite
stack] at d = s.

### What the table says

1. **Real Casimir is less pressure-rich than the ideal-plate story.** The
   scope page carried PEC's p_z = 3ρ; the measured anisotropy at our gaps is
   **η = 2.05–2.27 (pair), 2.37–2.48 (stack gaps)** — the vdW-to-retarded
   crossover, closer to the vdW exponent 2. The through-film coupling of the
   stack steepens the s-dependence, so stack gaps are systematically more
   anisotropic than the isolated pair at the same s.
2. **Best-aligned NEC supply.** The maximum violating combination is along
   the gap normal: |ρ+p_z| = (1+η)|ρ̄| = **1.21e8 J/m³** for the pair at
   0.7 nm, **8.18e7 J/m³** per cell for the floor stack — a factor 3.05
   (pair) / 5.1-vs-u\*-local (cell, because p_z lives in the gap while ρ is
   plate-diluted) over energy-only accounting. In orders: **+0.48 to +0.71.**
   Exactly the "factor, not orders" pre-registered in the scope page (≤ 4 ≈
   0.6 orders).
3. **In-plane is weakly violating, not marginal** — ρ+p_∥ =
   (3−η)ρ̄/2 ≈ −(0.37–0.48)|ρ̄| (PEC would give exactly 0). This is a
   convention-dependent statement (gap attribution of mirror-resident
   energy) and does not change any order-level conclusion.
4. **Two honest caveats that must travel with p_z.** (i) Any *static
   realization* needs supports; the supports' positive stress cancels the
   volume-averaged T_zz across any cross-section of a bounded static system,
   so the pressure entries are field-sector, local-in-the-gap quantities —
   the same currency in which ρ\* is quoted. (ii) The plate rest mass still
   sits on top of everything: +13.77 orders above |ρ\*| at the floor,
   +16.45 at buildable (N8 §8.2).

---

## §2 P1-T2 — demand triple vs Ford–Roman ceiling vs N8 supply

`scripts/t2_demand_vs_ceiling.py`; A = 3ħ/32π²c³ = 3.7176e-62 J·s⁴/m³
(qi-analysis §1.2 value 3.7178e-62 reproduced to 6e-5 — the 5th digit is the
ħ input precision). τ = Δ/(vc), v = 0.1c for every on-disk run; τ span
{τ₀/3, τ₀, 3τ₀} per qi-analysis §2.2. **Nothing new is optimized — every
density is an on-disk baseline of record restated on its own grid**; the
frozen anchors reproduce exactly (lentz +70.4 at τ₀ and 33.2 orders to
supply; gen_alcubierre +73.4; ship legal-τ 4.93e-21 s = roadmap §2).

| family | \|T00\| (J/m³) | \|NEC_min\| | Δ (m) | τ₀ (s) | orders above QI ceiling (τ₀/3 · τ₀ · 3τ₀) | orders above N8 floor supply |
|---|---|---|---|---|---|---|
| lentz_smoothed champion | 2.2105e40 | 5.990e41 | 0.424 | 1.41e-8 | 68.5 · **70.4** · 72.3 | **33.2** |
| gen_alcubierre best | 2.2010e39 | 8.128e40 | 4.20 | 1.40e-7 | 71.4 · **73.4** · 75.3 | 32.2 |
| gen_alcubierre util-opt | 2.4451e39 | — | 4.20 [est] | 1.40e-7 | 71.5 · **73.4** · 75.4 | 32.2 |
| warp_shell_tov best | 1.4628e39 | 8.898e40 | 5.386 | 1.80e-7 | 71.7 · **73.6** · 75.5 | 32.0 |
| warp_shell_poly eos-floor | 6.03e38 [est] | 3.669e40 | 5.0 | 1.67e-7 | 71.2 · **73.1** · 75.0 | 31.6 |
| warp_shell const-density D3 | 1.02e39 [est] | 6.2e40 | 5.0 | 1.67e-7 | 71.4 · **73.3** · 75.2 | 31.8 |

[est] rows: the polytrope/const-D3 runs logged only NEC_min; their T00 is
estimated with the TOV family's measured T00/NEC ratio (0.01644) and labeled
as such — the on-disk number for those rows is the NEC column, and no
verdict changes if T00 is off by ×10 either way. TOV Δ = Rthick (violation
sits at the shell walls; using dx = 0.94 m instead subtracts ~3 orders of
violation — still +68.7).

Two structural numbers (plot: `data/t2_demand/demand_vs_ceiling.png`):

* **The ceiling meets the N8 supply floor at τ = 7.1e-18 s (cτ = 2.13 nm ≈
  3× the gap).** The static Casimir floor lives exactly at its own
  light-crossing scale — consistent with the roadmap's "static PEC at 0.7 nm
  sits at ×1.44 of the QI ceiling for its own light-crossing time." Static
  supply is already as QI-saturated as nature allows.
* **There is no τ window.** The ship density is QI-legal only for
  τ ≤ 4.93e-21 s (cτ = 1.5 pm), while any metre-scale wall at v = 0.1c has
  τ₀ ≥ 1.4e-8 s. Those are ~13 orders apart in τ, hence ~52 orders in
  permitted density. The demand curve and the ceiling curve never approach
  each other anywhere in the physical parameter space we can occupy.

### Component alignment, closed out (the N7 question)

Which component does T2 actually starve for? The on-disk ratio
|NEC_min|/|T00_min| is **27.1 (lentz), 36.9 (gen_alcubierre), 60.8 (TOV)** —
the binding NEC deficit is dominated by the *momentum-flux* part T⁰ⁱ ∝ v
(qi-analysis §1.4 note), not by the energy density. Static Casimir supplies
**T⁰ⁱ = 0 identically.** So:

* Energy-only accounting: demand/supply = 33.2 orders (champion vs floor).
* Best-aligned density accounting (stack normal ∥ wall normal, supply
  credit (1+η)|ρ̄|): **32.5–32.7 orders** — the measured 0.48–0.71-order
  alignment gain.
* Like-for-like NEC accounting (NEC demand 5.99e41 vs NEC supply 1.21e8):
  **33.7 orders** — alignment *widens* the gap by ~0.5 orders, because
  demand grows ×27 while supply grows ×3.05.

Per roadmap §8(a)1: Casimir supplies *least* of the component T2 needs
*most*. That is the loud mission-level negative, now measured instead of
suspected. It is worth a factor, not orders, in every direction — exactly as
pre-registered.

---

## §3 What remains open (and what does not)

* **Closed by this report:** demand-side alignment as a lever (P1). The
  answer to "is T1's product even the right quantity?" is: T1's static ρ (and
  its p_z, now on record) is the *best* quantity Casimir can offer, and it is
  31.6+ orders short of the *easiest* family at that family's own sampling
  time, with alignment worth ≤ 0.71 orders and net-negative like-for-like.
  Dynamism buys nothing at mission level (the static number is the honest
  one) — the roadmap's §8(d) conditional is now the measured outcome.
* **Not closed (and not closable by this method):** the zero-violation
  positive-energy soliton branch. QI and supply walls constrain *negative*
  energy; a family whose violation is exactly zero at nonzero transport
  needs neither. On our grid/ladder every family so far shows a nonzero
  violation floor (best on record: polytrope −3.669e40, 38–42% below
  const-density — a percent-level EOS effect against a 70-order wall). The
  named tests remain S1-A (does any lever drive violation → 0), S1-B (VdB
  demand curve), S1-C3 (Fell–Heisenberg reproduction), Octave-gated behind
  T1 container work, decision at M-04 (09-30).
* **For the 09-02 memo (Q-14):** this is the "wall proven" branch of the
  scope page, entered with proof: supply capped (N8 + QI, static already
  ×1.44 of its own ceiling), demand measured 68.5–75.3 orders above the
  ceiling and 31.6–33.2 above supply for every family on disk, alignment a
  sub-order factor with adverse sign. Ship-as-date is dead; ship-as-physics-
  ceiling and the positive-energy floor program are what remain.

## §4 F3 / firewall

All QI statements use the Pfenning–Ford flat-space heuristic exactly as
scoped in docs/qi-analysis.md §1.3 (T00 here is a classical Einstein-tensor
source, not a quantum expectation value). No QI-violating configuration is
claimed to exist; the 68–75-order "violations" are statements that those
*classical demands cannot be met by any quantum field*, i.e. non-existence
results. Static Casimir numbers are static equilibrium densities, no
duration claim. No portal date, no propulsion claim (F4).

## §5 Reproduce

```
source .venv/bin/activate
python scripts/t1_stress_tensor.py      # 11-gate battery, then tables (~5 s)
python scripts/t2_demand_vs_ceiling.py  # table + plot (~2 s)
```

Inputs of record: `lifshitz_ref.eps_ir` (Q-9 registry), N8
`t1_floor_volumetric.e_add` (pins P0–P10), `docs/qi-analysis.md` (A, τ
conventions, champion/alcubierre triples), `data/t2_search/qi_winners_eval.json`
(Ns=33 T00s), `family-warp_shell_tov-util30-seed4/s3_vs_champion.json`
(TOV geometry + NEC), `docs/poly-gamma-rsf-sweep.md` (polytrope/const-D3
NEC floors), N8 §3 t\*(s), N8 §8.2 plate-mass ledger.
