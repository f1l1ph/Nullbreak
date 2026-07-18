---
tags: [ignition, t2, s1, design, vdb]
type: design
status: draft (S1-B per ADR-004; NOT committed — orchestrator reviews)
date: 2026-07-18
---

# S1-B Design — Van Den Broeck Pocket Family + Total-Negative-Energy Demand Curve

**Mission (ADR-004, S1-B):** inverse design for MINIMUM TOTAL negative energy at
a fixed tiny transport spec, with the Van Den Broeck (VdB) pocket trick as a
search dimension, QI as a mandatory gate, and the supply-vs-demand crossing
chart as the deliverable. This document is implementation-grade: `families.py`
code, driver extensions, and tests should be writable from it alone. No solver
runs were performed for this document (one-container rule; the T1 CMA owns the
container).

Design decisions in this doc that need Filip/Mike sign-off before
implementation are marked **[DECISION]**.

---

## 1. The Van Den Broeck construction (1999)

### 1.1 Metric and mechanism

Van Den Broeck (Class. Quantum Grav. 16, 3973 (1999), gr-qc/9905084) modifies
Alcubierre by one conformal factor on the spatial slice:

$$
ds^2 = -c^2 dt^2 + B^2(r_s)\left[(dx - v\,f(r_s)\,c\,dt)^2 + dy^2 + dz^2\right]
$$

with `r_s` the co-moving radius from the bubble center, and two radial
profiles:

* `f(r_s)` — the standard Alcubierre shape function: 1 inside radius `R`
  (co-moving interior), → 0 across the **warp wall** of thickness `Δ`.
* `B(r_s)` — the **pocket factor**: `B = 1 + α` (constant, large) for
  `r_s < R̃`, decreasing to 1 across the **neck** of thickness `Δ̃`, and
  `B ≡ 1` for `r_s > R̃ + Δ̃`. The whole B-transition sits deep inside the
  `f = 1` region: `R̃ + Δ̃ < R`.

Five concentric regions:

| Region | Range | B | f | Local geometry |
|---|---|---|---|---|
| I (pocket interior) | `r < R̃` | `1+α` | 1 | **flat** (const conformal factor + const shift = coordinate re-scaling of Minkowski), co-moving. The payload lives here. |
| II (neck) | `R̃ ≤ r ≤ R̃+Δ̃` | `1+α → 1` | 1 | curved; carries its own stress-energy (both signs) |
| III (buffer) | `R̃+Δ̃ < r < R−Δ/2` | 1 | 1 | flat, co-moving |
| IV (warp wall) | `r ≈ R` | 1 | 1 → 0 | standard Alcubierre wall; the classic negative-energy shell |
| V (exterior) | `r > R+Δ/2` | 1 | 0 | Minkowski |

**The trick:** proper (physical) radial distance through the pocket is
`∫ B dr ≈ (1+α)·R̃`, so the interior proper volume is `(1+α)^3` times its
coordinate volume. VdB takes `α ~ 10^17` and a neck of coordinate radius
`~10^-15 m` ⇒ a **~100 m proper-radius payload bay behind a femtometre-scale
exterior surface**. The Alcubierre warp bubble (region IV) then only has to
enclose the femtometre neck, not the 100 m payload; the wall's negative energy
scales with the wall area/size, so it collapses from the Pfenning–Ford estimate
of ~`−6.2×10^62 kg` mass-equivalent for a 100 m bubble (Pfenning & Ford 1997)
to VdB's quoted total of **a few solar masses negative (~10^30–10^31 kg),
accompanied by a comparable positive amount — a ~32-order reduction** (this is
the "~30 orders" in the task statement). VdB chose his wall thicknesses so the
configuration satisfies the Ford–Roman QI as he applied it; Krasnikov's
follow-up (gr-qc/9909078) pushed a variant to ~kg-scale exotic totals with
classical scalar-field sourcing. Note carefully what is NOT claimed: the WEC/NEC
violation is not removed (confirmed generically by Santiago, Schuster & Visser
2021), only the total is reduced. That is exactly the S1-B "demand" quantity.

### 1.2 Exact 3+1 components for Warp Factory

Expand the line element (geometrized `c = 1` form as WF writes metrics):

* `g_tt = −1 + B² v² f²`
* `g_tx = −B² v f`, `g_ty = g_tz = 0`
* `g_ij = B² δ_ij` (spatial block)

ADM identification with `g_tt = −α_lapse² + γ^{ij}β_i β_j`:

* **Lapse:** `α_lapse = 1` exactly (the `B² v² f²` terms cancel — check:
  `γ^{xx}β_x β_x = (1/B²)(B²vf)² = B²v²f²`). This preserves the driver's
  "Eulerian energy density = `energy.tensor{1,1}`" convention (valid for
  `α_lapse = 1`, any spatial metric — same situation as `warp_shell`).
* **Spatial metric:** `γ_ij = B² δ_ij` (conformally flat).
* **Shift:** contravariant `β^x = −v f` (identical to Alcubierre), but WF's
  `threePlusOneBuilder` takes the **COVARIANT** shift `beta{i}` and writes
  `g_{1,i+1} = β_i` (documented repo convention). Therefore:

  ```
  beta{1} = γ_xx β^x = −B² v f     ← THE trap. −v·f alone is a wrong metric
  beta{2} = beta{3} = 0               (off by B² in g_tx; silently different
                                       spacetime, still runs fine).
  ```

* All quantities evaluated at the displaced radius
  `r_s = sqrt((x − x_c(t))² + y² + z²)` with `x_c(t) = v c t` in lab frame —
  the moving-bubble displacement per time slice, exactly the `gen_alcubierre`
  pattern (family is `time_dependent=True`; static `Nt=1` is the search
  configuration, `Nt=5` central-slice for the winner check).

### 1.3 Closed-form anchors available

1. **`amp = 0` ⇒ B ≡ 1 ⇒ stock Alcubierre.** Using WF's own
   `shapeFunction_Alcubierre(r, R, sigma)` for `f` (the `modified_time`
   pattern) makes this anchor **bit-identical** to `metricGet_Alcubierre`
   (target: max tensor dev 0.0, as achieved by `modified_time` at `A=1`).
2. **`v = 0`, `amp > 0` ⇒ static conformally-flat slice.** Time-symmetric
   (`K_ij = 0`), so the Hamiltonian constraint gives a closed form for the
   Eulerian density: with `γ_ij = ψ⁴δ_ij`, `ψ = B^{1/2}`,

   `ρ_E = −(c⁴ / 2πG) · ψ^{−5} ∇²ψ`   [SI J/m³, flat-space Laplacian]

   (geometrized `R_scal = −8ψ^{−5}∇²ψ = 16πρ`). This validates the B-sector
   (γ assembly + conformal curvature) completely independently of the shift —
   the analog of R3's Alcubierre closed-form check. Implementation note: the
   test should assert L2 relative error ≤ 5% on the interior, like R3, and
   *verify the prefactor numerically at one point before hard-coding the
   assert* (protects against a factor-2 slip in this derivation).
3. **Exact λ-scaling.** For a static slice with `v` fixed and all lengths
   scaled `x → λx` (same shape, bigger geometry), the Einstein tensor scales
   `G_μν → G_μν/λ²`, so densities scale `1/λ²` and **totals scale `∝ λ`**.
   This is an exact continuum identity and becomes both a CI anchor and the
   engine of the split-grid protocol (§4.4).

---

## 2. Family `vdb_pocket` — parameterization

### 2.1 Parameters (5 searched + grid keys)

| Param | Bounds | Meaning |
|---|---|---|
| `R_v` | (4.0, 10.0) m | warp bubble radius (region IV center) |
| `sig_v` | (0.3, 1.0) 1/m | warp wall sharpness; wall thickness `Δ ≈ 4/sig_v` |
| `amp_v` | (0.0, 9.0) | pocket amplitude; `B_max = 1 + amp_v`; **pocket ratio** (interior proper radius / exterior coordinate radius) `≈ 1 + amp_v`; `amp_v = 0` = anchor |
| `Rp_frac` | (0.15, 0.55) | pocket radius as a fraction of `R_v`: `Rp = Rp_frac · R_v` (scale-free ordering; avoids most infeasible boxes) |
| `sigp_v` | (0.4, 0.85) 1/m | neck sharpness; neck thickness `Δ̃ ≈ 4/sigp_v` |

Payload region is NOT a parameter: it is *measured* on the evaluated grid
(§3.2). `V_min` and `v` are the transport spec, fixed per run (sweep
protocol §3.4).

Bounds are derived for the reference grid and MUST be re-derived if the
reference changes: `sig_max = sigp_max = 0.8·(Ns−1)/L` (wall ≥ ~4–5 cells,
§4.1). At the recommended reference `{Ns: 33, domain: 30, v: 0.1}`
(dx = 0.9375 m) the stated bounds satisfy this.

**Validity constraint** (pocket + neck must fit inside `f = 1`, with a ≥ 2·dx
flat buffer, and the outer wall must close before the box face):

```
Rp_frac·R_v + 2/sigp_v + 2·dx  ≤  R_v − 2/sig_v          (nesting)
sig_v · (0.45·L − R_v)  ≥  4                              (face-clean tail)
```

**[DECISION] Infeasible handling:** v1 = raise an Octave `error()` in the
snippet → driver exception → CMA `PENALTY` (the proven T2 crash-region
pattern). If the failure rate in early runs exceeds ~30%, upgrade to
conditional-bounds squashing (the `t1_cmaes.py` pattern). Do not pre-optimize.

### 2.2 Octave snippet (drop-in for `_CUSTOM_TEMPLATE` conventions)

```octave
[alpha,beta,gamma]=setMinkowskiThreePlusOne(gridSize);
Rp = Rp_frac*R_v; L_box = (Ns-1)*gs;
if (Rp + 2/sigp_v + 2*gs) > (R_v - 2/sig_v)
  error('vdb_pocket: pocket+neck does not nest inside the f=1 interior');
end
if sig_v*(0.45*L_box - R_v) < 4
  error('vdb_pocket: outer wall tail not closed before the box face');
end
for i=1:gridSize(2)
 for j=1:gridSize(3)
  for k=1:gridSize(4)
   x=i*gsc(2)-wc(2); y=j*gsc(3)-wc(3); z=k*gsc(4)-wc(4);
   for t=1:gridSize(1)
    xp=(x-(t*gsc(1)-wc(1))*v*c);
    r=sqrt(xp^2+y^2+z^2);
    fs=shapeFunction_Alcubierre(r,R_v,sig_v);   % WF's own f: exact anchor
    gB=0.5*(1-tanh(sigp_v*(r-Rp)));             % pocket profile 1 -> 0
    B2=(1+amp_v*gB)^2;
    gamma{1,1}(t,i,j,k)=B2; gamma{2,2}(t,i,j,k)=B2; gamma{3,3}(t,i,j,k)=B2;
    beta{1}(t,i,j,k)=-B2*v*fs;                  % COVARIANT shift (Sec 1.2)
   end
  end
 end
end
metric=struct(); metric.type="metric"; metric.name="VdBPocket";
metric.scaling=gsc; metric.coords="cartesian"; metric.index="covariant"; metric.date=date;
metric.tensor=threePlusOneBuilder(alpha,beta,gamma);
```

Documented residual: `gB(0) = 1 − O(e^{−2·sigp·Rp})`, so `B(0)` undershoots
`1+amp_v` by < 0.3% whenever `sigp_v·Rp ≥ 3` (same class of note as
`gen_alcubierre`'s wall-normalization residual). The anchor at `amp_v = 0` is
unaffected (exactly `B ≡ 1`).

Registration: `time_dependent=True`; `anchor="amp_v=0 -> stock
metricGet_Alcubierre BIT-IDENTICAL (target tensor dev 0.0)"`; reference
`{"Ns": 33, "domain": 30.0, "v": 0.1}` **[DECISION** — departs from
`DEFAULT_REFERENCE`'s Ns=25; the two-scale geometry needs the extra
resolution, cost ~2.3× per eval**]**.

### 2.3 Tests (write from this doc)

1. **Anchor (container, slow):** `amp_v=0` vs `metricGet_Alcubierre(R,σ)` —
   max tensor dev 0.0 (bit-identical; `modified_time` precedent).
2. **B-sector closed form (container, slow):** `v=0`, `amp_v=3`, resolved
   neck — WF `T00` vs `ρ_E = −(c⁴/2πG)ψ^{−5}∇²ψ`, L2 ≤ 5% interior.
3. **λ-scaling (container, slow):** same shape at `λ ∈ {1, 2}` (box and all
   lengths doubled, same Ns) — `E_tot/λ` constant to ≤ 5%.
4. **Proper-volume plumbing (container):** measured payload proper volume vs
   analytic `(4π/3)((1+amp)Rp_eff)³` at a resolved configuration, ≤ 15%
   (coarse-grid tolerance; tightens on the ladder).
5. **Guards (fast, stubbed evaluator):** sub-resolution pocket → PENALTY;
   infeasible params → PENALTY; `V_min` cell floor enforced; objective
   plumbing (score monotone in `|E⁻_proper|`).

---

## 3. Objective: total negative energy at fixed transport spec

### 3.1 Integration measure — PROPER volume, and why

**Definition:** `E⁻ = Σ_{cells: T00<0} T00 · √(det γ) · dV_coord` on the
central slice, in Joules. `√(det γ) = B³` for this family, but the
implementation must compute `det` of the 3×3 spatial block of
`metric.tensor{2..4,2..4}` per cell (closed-form cofactors) so the same code
serves `warp_shell*` and future families.

Why proper and not coordinate volume (state of record):

1. **Physical meaning.** `T00` is the Eulerian density (J per *proper* m³);
   only the `√γ`-weighted integral is the energy Eulerian observers actually
   ascribe to the slice — the number comparable to VdB's "few solar masses",
   to Pfenning–Ford's total, and to the project's kg-scale supply targets.
2. **Anti-exploit.** Coordinate-volume integration undercounts any energy
   sitting where `B > 1` by `B³` — i.e. precisely in the neck, the region
   whose cost the optimizer must be charged for. A coordinate-measure
   objective would reward parking negative energy inside the pocket wall.
3. **Anchor consistency.** At `amp = 0` the two measures coincide, so the
   existing `neg_energy` output remains the anchor cross-check.

Both measures are logged (`neg_energy` stays; add `neg_energy_proper`,
`pos_energy_proper`, `total_energy_proper`); the objective uses proper.

### 3.2 Payload (transport) spec — measured, contravariant, quiet

Current driver counts `g01 ≤ −0.95 v`, which is wrong for `B ≠ 1`
(`g01 = −B²vf`: a neck cell at `f = 0.5`, `B² = 4` would pass). Definitions
for the S1 template:

* **Co-moving:** contravariant shift test. Compute `β^i = γ^{ij}β_j` per cell
  (for diagonal γ: `β^x = g01/g_xx`); cell is co-moving iff
  `β^x ≤ −0.95 v` and `|β^y|, |β^z| ≤ 0.05 v`. This is "the cell rides at
  ≥ 95% of bubble velocity" independent of B — reduces exactly to the current
  test at `γ = δ`.
* **Quiet:** `|T00| ≤ 10⁻³ · max|T00|` — payload must be a low-stress region;
  excludes the neck and wall interiors from counting as cargo space.
* **Payload:** co-moving ∧ quiet. Outputs: `payload_cells` (coordinate cell
  count), `payload_volume_proper = Σ √γ dV` over payload cells.

**Transport constraints (per eval):**
`payload_cells ≥ N_min = 27` (3³ coordinate cells — the resolvability guard,
in CELLS not metres, §5-F6) and `payload_volume_proper ≥ V_min` (the
transport spec, proper m³).

### 3.3 Score function (`demand` objective mode in `search.py`)

```
if eval failed, payload_cells < 27, or face gate (§5-F2) fails:  PENALTY (1e3)
else:
score = log10(1 + |E⁻_proper|)                       # ~40-order compression
      + 50 · max(0, log10(V_min / payload_volume_proper))   # graded barrier
```

The graded volume barrier (instead of a hard cliff) keeps the CMA landscape
informative near the constraint; 50/decade dominates any feasible score
(~40–47) so no optimum sits below `V_min`. `v` is fixed per run (the
optimizer must not win by not warping — unchanged project rule).

**QI placement:** per ADR-004 QI is a *hard constraint on claims, not a CMA
penalty*: every macroscopic candidate violates the flat-space QI by ~70
orders (docs/qi-analysis.md), so a QI eval-penalty would be a constant
offset with zero gradient information. Every demand-curve point instead
carries a mandatory QI-factor report (`qi_score` machinery, τ = Δ/(v c),
`ρ_QI = −3.718×10⁻⁶² τ⁻⁴ J/m³`) and the chart carries the QI-compliance
line. F3: any run reporting metre-scale QI *compliance* is a bug.

### 3.4 Demand-curve protocol

**One curve point** = one CMA-ES run (seeded, 60 evals, pop 8) minimizing
`score` at fixed `(V_min, v)`, followed by the falsifier ladder (§5) on the
winner. Only ladder-passing winners become curve points.

**Sweeps:**
* Primary: `v = 0.1`; `V_min ∈ {30, 100, 300, 1000}` proper m³. (Floor set by
  the cell guard: 27 cells × dx³ ≈ 22 m³ coordinate at the reference grid —
  `V_min` below the cell floor is unmeasurable at that dx; see §4.)
* `v ∈ {0.05, 0.2}` at one `V_min` (winner re-eval + short re-search — the
  v-universality precedent suggests this is cheap).
* **Paired baseline (the actual VdB lever measurement):** every `(V_min, v)`
  point re-run with `amp_v` frozen at 0 (pure Alcubierre at the same spec,
  same budget/seed). The reported lever is
  `E⁻_pocket(V_min) / E⁻_baseline(V_min)` — paired, same-grid, the project's
  established robust-quantity pattern (cf. the EOS 38–42% paired-ratio rule).

**Scaling honesty (pre-registered, prevents a fake discovery):** GR statics
are scale-invariant (§1.3), so any scale-closed family has
`E⁻_min(V) ∝ V^{1/3}` *identically* — a measured `V^{1/3}` baseline slope is
a consistency check, NOT a result. The demand curve only has nontrivial
content because the transport spec pins dimensionful floors: wall thickness
`Δ ≥ Δ_min` (grid floor now; a physical materials/QI floor in any real
extrapolation) and the neck floor. Pre-registered continuum expectations at
pinned `Δ`, to be tested not assumed:
* baseline (Alcubierre): `E⁻ ~ (c⁴/G)·v²·R²/Δ ∝ V^{2/3}/Δ`;
* pocket branch: wall term ~ constant in `V` (R pinned at its floor, growth
  absorbed by `amp`), neck term growing slowly (est. `∝ (1+amp)^{1/2} ∝
  V^{1/6}` at fixed neck geometry — estimate only, the solver measures it).
  The measurable VdB signature = **demand-curve slope break**, not a raw
  magnitude.

**Supply overlay (the crossing chart):** horizontal supply lines from the T1
ledger — e.g. champion density `u = −7346 J/m³` (Au, 10 nm, internal-only)
⇒ `|E⁻|_supply = 7346·V_device J` — plus the QI line and mass-equivalent
axis (`kg = J/c²`). Expected headline honesty: the gap will remain ~tens of
orders; the chart's value is making the gap and its trend measurable, which
does not exist in the literature (§6).

### 3.5 Driver extensions (S1 template — new template, legacy stays byte-identical)

Per the deliberate-duplication convention, add `_S1_TEMPLATE` (copy of
`_CUSTOM_TEMPLATE`) with, on the central slice:

1. `sqg(i,j,k) = sqrt(det γ)` from the spatial block (cofactor closed form).
2. `neg_energy_proper`, `pos_energy_proper`, `total_energy_proper`.
3. Contravariant payload test + `payload_cells`, `payload_volume_proper`
   (§3.2). Keep legacy `transport_*` outputs for cross-family comparability.
4. **Face gate outputs** (§5-F2): `face_shift_max = max |g01|/v` and
   `face_gamma_dev = max |g_ij − δ_ij|` over the 6 boundary faces.
5. `neck_cells`, `wall_cells`: cell counts with `|∂B| > 0` / `|∂f| > 0`
   support (threshold 10⁻³ of max gradient) — resolution bookkeeping for F3.

`search.py`: new `demand` entry in `_SCORE_FNS` (needs `V_min` — thread it
via the reference dict, mirroring how `v` travels).

---

## 4. Grid feasibility on this box (2 cores, 3.7 GB, Ns ≤ 81) — make or break

### 4.1 Resolvability constraints (uniform grid)

WF uses 4th-order finite differences (5-point stencils). Project experience
(R3 convergence, Lentz FD spikes, `sig ≤ 1.0` at dx = 1.25) supports a
**minimum resolvable transition width of k ≈ 4 cells**; thinner walls alias:
the grid sees a smoother, weaker wall and **undercounts its energy**. Hard
constraints on one grid of step `dx = L/(Ns−1)`:

```
neck:      4/sigp_v ≥ 4·dx          pocket:  Rp ≥ 3·dx
wall:      4/sig_v  ≥ 4·dx          buffer:  ≥ 2·dx between neck end & wall
payload:   r_pay,coord ≥ 3·dx (the 27-cell guard)
box:       R_v + 4/sig_v ≤ 0.45·L (face-clean)
```

Minimum pocket-bearing bubble: `R_min ≈ (3+4+2+2)·dx = 11·dx`. Largest
bubble: `R_max ≈ 0.45·L ≈ 0.45·(Ns−1)·dx`.

### 4.2 Resolvable-ratio formula and the honest single-grid cap

* **Max pocket ratio** at fixed proper payload radius `r_p`:
  `(1+amp)_max = r_p / (3·dx)` — the coordinate payload cannot shrink below
  3 cells. With `r_p ≤ r_p,max ≈ 0.45L − O(4dx)`:
  `(1+amp)_max ≈ 0.15·(Ns−1)`. Ns=33: ~4.8. Ns=51: ~7.5. **Ns=81: ~12.**
  Versus VdB's 10^17.
* **Max wall-energy lever** (the thing the pocket buys, `E_wall ∝ R²` at
  pinned Δ): `(R_max/R_min)² = (0.45(Ns−1)/11)²`:
  **Ns=33: ×1.9. Ns=51: ×4.2. Ns=81: ×10.7.**

**Plain statement, as required:** on a single uniform grid on this hardware,
the largest demand reduction the VdB mechanism can *demonstrate* is **about
one order of magnitude (×4–×11 at Ns=51–81), before neck cost is
subtracted** — nowhere near 30 orders. Partial demonstration is the
deliverable; the 30 orders live in the scale-ratio extrapolation (§4.4).

### 4.3 The neck cost at metre scale — expect the pocket NOT to pay on P1

Order estimate from the §1.3 closed form: neck density
`ρ ~ (c⁴/2πG)·ψ_max/Δ̃²` near the outer neck edge (`ψ_max = √(1+amp)`).
At `amp = 5`, `Δ̃ = 2.5 m`, `Rp = 3 m`: `ρ ~ O(10^43–10^44) J/m³` over
`~10² m³` ⇒ `E_neck ~ 10^45–10^46 J` — **3–4 orders MORE than the ~10^42–43 J
wall energy it saves** (measured project anchors: gen_alc `∫negE ≈ −2.8×10^42
J`, champion-family `≈ −1.2×10^43 J`). Total energy at fixed shape scales
`∝ λ` (§1.3), so the neck only pays when its coordinate scale shrinks to
`λ* ~ λ_ref · ΔE_wall/E_neck,ref ~ millimetres` — far below any uniform grid
we can afford.

**Pre-registered expectation for the P1 (single-grid) search: the optimizer
should drive `amp_v → 0`** (pocket loses at metre necks). That collapse is
itself a *measured demand-curve point* plus a measured `E_neck(amp, Δ̃, Rp, v)`
surface — the input the extrapolation needs. If instead the P1 optimizer
finds `amp > 0` winning at metre scale, treat it as a probable aliasing
exploit (§5-F3) before believing it.

### 4.4 Split-grid protocol P2 — the honest route to large ratios

The VdB geometry is a composition of **disjoint curved shells separated by
exactly flat buffers** (regions I, III, V are flat: constant B and constant f
are coordinate transforms of Minkowski). Therefore, in the continuum:

```
E_total(config) = E_neck(amp, Rp, Δ̃; v)  +  E_wall(R, Δ; v)     (exactly)
```

and each term can be evaluated on its **own grid at its own scale**:

* **Neck run:** box ~ `4(Rp+Δ̃)`, metric = `{B(r) transition, f ≡ 1}` (shift
  `β_1 = −B²v` — nonzero derivatives through the neck, so the v-dependence is
  captured); boundary cells flat by construction.
* **Wall run:** box ~ `3R`, metric = `{B ≡ 1, f(r) wall}` = plain Alcubierre.
* **Exact λ-scaling** (§1.3, CI-anchored by test 3): measure each shell once
  at a grid-friendly size and rescale totals `∝ λ` analytically to any target
  scale. This is how the demand curve reaches VdB-like scale separations
  (`Δ̃ → mm, µm, …`) with **zero extrapolation error in the GR part** — the
  only numerical assumptions are (a) shell-local convergence (ladder-gated)
  and (b) flatness of the buffers (exact analytically; FD leakage measured by
  F7).
* **Mandatory consistency falsifier (F7):** at a modest, affordable ratio
  (e.g. neck at 11·dx inside a Ns=65 uniform grid), the uniform-grid
  `E⁻_total` must match `E⁻_neck + E⁻_wall` from the split runs within the
  ladder tolerance. P2 curve points are invalid until F7 passes.

P2 is what turns "×4 on this box" into "the method, demonstrated, with
measured shell energies and an exact scaling law" — the deliverable ADR-004
actually wants. Its costs are small (shell boxes are small).

### 4.5 Compute budget

Measured: ~6 s/eval at Ns=25 static; EC observers dominate. Scaling ~Ns³:
Ns=33 ≈ 14–20 s, Ns=49 ≈ 45–70 s, Ns=65 ≈ 2–3 min, Ns=81 ≈ 4–6 min. RAM:
Ns=81 4D doubles ≈ 4 MB/array; WF working set fits (Ns=81 was run in the
continuum study). Program estimate: 4 `V_min` × (search 60 evals + paired
baseline 60 evals) at Ns=33 ≈ 4×2×60×20 s ≈ 5.5 h; ladders (Ns∈{49,65} on
~8 winners) ≈ 2–3 h; P2 shell runs + F7 ≈ 1–2 h. **Total ~8–11 h container
time**, schedulable in slices behind the T1 chain (one-container rule; ADR-004
sequencing at dispatch).

---

## 5. Falsifier ladder (pre-registered; a winner is a RESULT only after all pass)

| # | Falsifier | Gate |
|---|---|---|
| F1 | **Anchor integrity** (CI): `amp=0` bit-identical to stock Alcubierre; B-sector closed form ≤ 5%; λ-scaling ≤ 5%. | any fail = family bug, stop |
| F2 | **Domain-clipping audit** (the box-45 lesson, now IN-RUN): `face_shift_max ≤ 10⁻³` and `face_gamma_dev ≤ 10⁻³` on all 6 faces of every eval; violations → PENALTY during search, not post-hoc discovery. Winners additionally re-run at 1.5×L, matched dx: `|ΔE⁻_proper| ≤ 10%` (the integral is the objective here, and integrated negE is known to be domain-flavored — this gate is mandatory per winner). | fail ⇒ not a curve point |
| F3 | **Resolution ladder on BOTH scales**: winner re-run at Ns→Ns+16 (×2 rungs); require `|ΔE⁻_proper| ≤ 10%` AND separately `|ΔE⁻|` restricted to neck-support and wall-support cells ≤ 10% each (a global pass can hide neck aliasing cancelling against wall drift). `neck_cells`/`wall_cells` must grow ∝ Ns³ (structure actually resolved, not aliased). | fail ⇒ mark mesh-soft, exclude |
| F4 | **QI check** per docs/qi-analysis.md on every curve point: report violation factor F at τ = Δ/(vc) (and neck-crossing τ̃ = Δ̃/(vc)). Expected ~10^70; **a metre-scale compliance report is a bug (F3-firewall), not a discovery**. | report mandatory |
| F5 | **Sub-cell offset averaging** (existing driver hook) whenever a paired margin (pocket vs baseline) is < 3× the alignment-noise band measured at that Ns. | CI must exclude zero |
| F6 | **Payload-collapse guard** (the known optimizer exploit): `V_min` enforced in proper m³ *and* ≥ 27 coordinate cells; all constraint quantities (payload volume, pocket ratio) **measured from the evaluated grid, never from analytic formulas** — a sub-resolution pocket then simply fails the volume constraint instead of silently "winning". Post-hoc audit: winner's measured `payload_volume_proper` vs analytic `(1+amp)³` expectation within F3 tolerance (catches half-resolved pockets whose B is aliased low). | PENALTY / exclude |
| F7 | **Split-grid consistency** (P2 only): uniform-grid total = Σ shell totals within F3 tolerance at an overlap-feasible ratio, re-verified once per family-code change. | P2 invalid until pass |
| F8 | **Time-dependence**: final champions re-run Nt=5 central-slice; static↔live T00 consistency (constraint-equation identity — free correctness check per the validated recipe). | fail = solver bug hunt |

---

## 6. Literature check — has anyone published a systematic VdB-parameterized energy minimization?

Searched (2026-07-18): arXiv + web for VdB-family optimization, warp-drive
inverse design, demand-type energy curves. Findings:

* **Van Den Broeck 1999** ([gr-qc/9905084](https://arxiv.org/abs/gr-qc/9905084);
  [CQG 16, 3973](https://iopscience.iop.org/article/10.1088/0264-9381/16/12/314)) —
  a *single* configuration with hand-chosen profiles; explicitly not an
  optimization.
* **Krasnikov, gr-qc/9909078** — a VdB-variant with classical scalar-field
  sourcing reaching ~kg-scale exotic totals; again a constructed point, not a
  parameterized search.
* **Gauthier, Gravel & Melanson, "New lower bounds for warp drive energy",
  [IJMPA 17, 2761 (2002)](https://www.worldscientific.com/doi/10.1142/S0217751X02011886)** —
  analytic lower bounds varying previously-fixed parameters, incl. micro
  bubbles. Closest in *spirit* (bounding demand), but analytic, not a numerical
  family search, no pocket parameterization, no falsification protocol.
* **Loup, Waite & Halerewicz, [gr-qc/0107097](https://arxiv.org/pdf/gr-qc/0107097)**
  ("Reduced total energy requirements…") — lapse-modification variant;
  our own container-measured `modified_time` result (isolated lapse knob
  strictly worsens NEC) already bears on this class.
* **Bobrick & Martire 2021** ([2102.06824](https://arxiv.org/pdf/2102.06824)) —
  classify VdB as the "spatially modified" class and discuss volume tricks
  qualitatively; no numerical minimization.
* **Helmerich et al. 2024, Warp Factory**
  ([2404.10855](https://arxiv.org/pdf/2404.10855),
  [2404.03095](https://arxiv.org/pdf/2404.03095)) — provides an "optimizer"
  module (perturbative, local, demonstrated on simple metrics). No VdB pocket
  family, no total-|E⁻|-at-fixed-transport objective, no demand curve.
* **Santiago, Schuster & Visser 2021**
  ([2105.03079](https://arxiv.org/pdf/2105.03079)) — generic warp drives
  violate the NEC: fixes our objective as *minimize*, not *eliminate*.
* Recent 2026 formalism/verification papers
  ([2602.16495](https://arxiv.org/pdf/2602.16495),
  [2602.18023](https://arxiv.org/pdf/2602.18023)) — classification and
  observer-robust EC checking; no inverse design, no demand curve.

**Verdict:** no published systematic VdB-parameterized energy minimization, no
global (CMA-type) search over a pocket family, and no supply-vs-demand
crossing chart exists. **Our delta = the inverse-design machinery (seeded CMA
over an anchored family) + the pre-registered falsifier ladder (domain, dual-
scale resolution, payload-collapse, QI) + the paired pocket-vs-baseline lever
measurement + the demand curve itself.** ADR-004's "does not exist in the
literature" claim for the crossing chart checks out.

---

## 7. Implementation checklist (ordered)

1. `_S1_TEMPLATE` in `driver.py` (+ `evaluate_custom_metric_s1` or a
   template-selector arg): √γ outputs, contravariant payload, face gates,
   neck/wall cell counts. Fast tests with stubbed JSON.
2. `vdb_pocket` in `families.py` per §2 (+ registration, validate rules).
3. Slow container tests 1–4 (§2.3) — **these are the first container work,
   scheduled at the first free window per ADR-004.**
4. `demand` objective in `search.py` (V_min threading, graded barrier,
   PENALTY paths) + fast tests.
5. P1 pilot: one `(V_min=100, v=0.1)` CMA + paired baseline at Ns=33;
   verify the §4.3 amp→0 expectation or catch the aliasing exploit.
6. Ladder tooling (F2/F3 winner re-runs — reuse s3/continuum machinery).
7. P2 shell runners + F7; then the sweep of §3.4; then the crossing chart.

*Numbers quoted from project measurements trace to: qi-analysis.md (∫negE
anchors, QI machinery), STATE.md Phase-3/6/7 entries (timings, Ns history,
box-45), T1 ledger (supply densities). No new solver numbers in this doc.*
