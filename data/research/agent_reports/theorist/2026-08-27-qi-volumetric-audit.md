---
date: 2026-08-27
task: Volumetric NEC/WEC/DEC grid audit of the N8 floor-cell artifact
type: audit
tags: [t1, n8, casimir, nec, wec, dec, energy-conditions, f3, stress-tensor]
status: done
---

# Volumetric NEC/WEC/DEC grid audit of the N8 floor cell — F3-CLEAN

**Verdict in one line.** All **87 audited grid points** of
`data/artifacts/n8/t1_floor_volumetric.json` violate **every** pointwise
energy condition computable from the artifact (WEC, NEC-z, NEC-∥, the strong
combination ρ+p_∥+p_z, and DEC), which is **exactly what a Casimir stack is
required to do**; the **NET (matter + field)** energy density is **positive at
every point by 13.63–17.39 orders**; and the **anomaly battery A1–A11 is
entirely clean** — 18/18 pins bit-exact (`dev 0.00e+00`), including **9
independent cross-pins against the committed Q-18 stress-tensor artifact**.
**No number of record moves. F3: CLEAN — no bug, no QI violation, nothing to
escalate.**

Script `scripts/t1_qi_volumetric_audit.py` (CPU-only, no Docker, ~40 s);
artifact `data/artifacts/n8_qi_audit/qi_volumetric_audit.json` (192 KB, all 87
points with full T_μν and every combination).

---

## §0 Verify-briefs corrections (dispatch vs. the artifact on disk)

Per the standing rule (cross-check relayed instructions against the frozen
record before executing), three statements in the dispatch are wrong about
this artifact and are corrected here. **They do not change the task, only its
description.**

1. **"volumetric stress-energy (T_μν) data on a radial grid" — NO.** The
   artifact contains **no stress tensor and no radial grid**. Its
   `table.rows` is a **72-point 2-D design grid in (s, t)** — gap × film
   thickness — for the Ir/vacuum periodic stack, storing only **scalar energy
   densities**. There is **no `p_z`, no `p_par`, and no T_μν component
   anywhere in the file** (verified against the full key list, §1). The
   pressures in this audit had to be **computed fresh**; the audit therefore
   grades the artifact's ρ against an independently reconstructed p_z.
   *(If a genuinely radial NEC grid was wanted, the object that exists is the
   T2 one: `data/t2_search/boundary/poly_mshell_ext/nec_boundary_vs_bulk.json`
   from Q-42 — a different track and a different question.)*

2. **"at s=0.7 nm, t*=0.52 nm"** describes only **one row** of the artifact
   (`record.c_physics_floor`). The grid spans **s ∈ {0.7, 1.0, 2.5, 5.0} nm ×
   18 t-values ∈ [0.25, 50] nm**. The audit covers the whole grid, not just
   the floor row.

3. **"the N8 record u(0.7, 0.5203) ≈ 1.4559003e7 J/m³ in magnitude at 12.636
   orders" — CONFIRMED, bit-exact**, and it is worth being explicit that
   **"in magnitude" is load-bearing**: the artifact stores ρ as a **positive**
   number. See §2.

---

## §1 Artifact schema (as found, not as assumed)

```
spec       : "TASK_QUEUE N8 — volumetric number of record at the tunneling
              floor (Ir/vacuum periodic stack)"
run_date   : 2026-08-19        check_pass : true
top keys   : model, table, knee, record, proximity, spec, run_date, check_pass
```

| block | shape | fields |
|---|---|---|
| `table.rows` | **72** = 4 s × 18 t | `s_nm, t_nm, E_local, phi, u_local, u_srm, u_tun, supp_tun, srm_ratio, delta_nm, tun_variant, tau, rho_kg_m3` |
| `table.t_star` | 4 (one per s) | `t_star_local_nm, u_local, t_star_corrected_nm, u_corrected, ratio_local, ratio_corr, t_star_in_monolayers` |
| `record` | 3 + anchors | `a_buildable, b_litho, c_physics_floor`, each with `s_nm, t_nm, E_add, phi, u_J_m3, rho_kg_m3, orders_to_700, ir_band, reflection_plane_band, …` |
| `knee.rows` | 13 | `s_nm, E_vac, E_worst, supp, variant, p` |
| `proximity` | 8 | `s_nm, t_nm, E_periodic, E_isolated, ratio, phi` |

Grid axes: `s_nm ∈ {0.7, 1.0, 2.5, 5.0}`; at each s, 18 `t_nm` from 0.25 to
50 nm. **No pressure component is stored.**

**Field semantics reverse-engineered and pinned** (all bit-exact, §5):

* `E_local` = `t1_floor_volumetric.e_add(s, t)` — signed per-period
  interaction energy per area (J/m², **negative**), local Ir ε of record.
* `phi` = `E_local / e_flat_bulk(s)` — film translucency factor (< 1).
* `u_local` = `|E_local| / ((s+t)·nm)`; `u_srm` = `u_local · srm_ratio`;
  `u_tun` = `u_srm · supp_tun` — the **fully corrected** magnitude.
* `rho_kg_m3` = `u_tun / c²`.
* `orders_to_700` = `log10(700 / rho_kg_m3)`.

Audit points = 72 `table` + 4 `t_star` + 3 `record` + 8 `proximity` = **87**.

---

## §2 Sign conventions (stated explicitly, because the artifact flips one)

Metric signature **−+++**, ρ = T₀₀, pᵢ = T_ii.

| quantity | convention | sign at the floor |
|---|---|---|
| artifact `u_*`, `rho_kg_m3` | **POSITIVE MAGNITUDES** | ρ = **−u** < 0 |
| artifact `E_local`, `E_add` | signed energy/area | **negative** (attractive) |
| `p_z` = T_zz in the gap | **−dE/dd**, deep stack frozen (Q-18 machinery) | **negative** = tension |
| `p_∥` = T_xx = T_yy | (ρ − p_z)/2, from EM tracelessness in the vacuum gap | **positive** |
| η = p_z/ρ | = −dln\|E\|/dln s | 2 (vdW) … 3 (PEC) |

**The single most important convention point:** the artifact's headline number
1.4559003e7 J/m³ is a **magnitude**. The physical energy density of the floor
cell is **ρ = −1.4559003e7 J/m³**. A naive reader who takes the stored number
at face value gets the sign of the entire project backwards.

**p_∥ is not stored and not independently computed** — it follows from
tracelessness of the free-field EM stress in the vacuum gap
(T^μ_μ = 0 ⇒ ρ − 2p_∥ − p_z = 0). This is Q-18's choice, kept for
comparability. Consequence: the combination **ρ + 2p_∥ + p_z ≡ 2ρ is an
identity, not a measurement** — it is reported (`SECtr_*`) purely as a
numerical check on the algebra, and it holds to **3.6e-16** (A7).

**Two attribution conventions**, both reported (Q-18 precedent):

* `rho_gap = E/s` — gap-attributed. Exact only for PEC; part of the
  interaction energy physically sits inside the mirrors.
* `rho_cell = E/(s+t)` — period-cell-averaged. **This is the artifact's `u`
  convention and the one the 12.64-order record is quoted in.**
  `p_∥_cell = p_∥_gap · s/(s+t)`.

**Documented mixed-convention caveat.** ρ is taken from the artifact's
**fully corrected** u (local ε → +SRM → +tunneling) while p_z is a
**local-ε** quantity — Q-18 made the same choice on the grounds that the
corrections rescale |E| by ≤ 8 % at 0.7 nm and largely cancel in ratios. So
the mixed η is **inflated by exactly the correction factor**
(0.878–1.000 across the grid). The script therefore reports **both** η and a
self-consistent all-local **η_local**, and **gates on η_local**. The
resulting spread on the headline combination ρ+p_z is **0.00–3.58 %** — far
below every systematic already carried on the floor (±0.11 plane, ±0.13 ε).

---

## §3 F3 framing — what would and would not be a bug

**Local negative energy density is the physics of T1, not an error.** A
Casimir gap is *required* to have ρ < 0 and ρ + p_z < 0; an audit that found
zero violations would **falsify** the N8 floor, not confirm it. The Ford–Roman
QIs bound |E| × duration, i.e. **integrated, sampled** quantities — they say
nothing that forbids a pointwise negative ρ in a static boundary-modified
vacuum.

So the deliverable below is a **map**, and the pass/fail battery targets
**anomaly** instead:

| gate | what it catches | result |
|---|---|---|
| A1 | non-finite (NaN/inf) in any component or combination | clean |
| A2 | stored vs. recomputed u / E_local / orders | **18/18 bit-exact** |
| A2b | p_z vs. the **committed Q-18 artifact** | **9/9 bit-exact** |
| A3 | p_z ≥ 0 (repulsive) anywhere | clean |
| A4 | p_∥ ≤ 0 anywhere (breaks the Q-18/Q-37 record) | clean |
| A5 | η_local outside [1.5, 3.05] | clean |
| A6 | \|ρ\| **beating the PEC envelope** — real mirrors out-performing perfect ones | clean |
| A7 | tracelessness residual > 1e-12 | 3.6e-16 |
| A8 | **NET** (matter + field) ρ < 0 anywhere | clean |
| A9 | artifact internal ratio self-consistency | 0.00e+00 |
| A10 | correction chain **increasing** \|E\| (`u_local ≥ u_srm ≥ u_tun`, `supp_tun ≤ 1`) | clean |
| A11 | `phi > 1` — a finite film out-performing bulk | clean |

**The battery was validated by fault injection** — five mutated copies of the
artifact (inflated `supp_tun`; `phi = 1.2`; record u shifted by 1e-3; ρ scaled
×200 to beat PEC; corrupted `srm_ratio`) each fire the intended gate and exit
1. A gate battery that cannot fail is worthless; these can.

---

## §4 Results — the violation map

**Every one of the 87 points violates every field-only combination.** That is
the expected and correct answer.

### 4.1 Global summary (J/m³)

| combination | violating | deepest value | at |
|---|---|---|---|
| `WEC_rho_gap` (ρ ≥ 0) | **87/87** | −3.9371e+07 | s=0.7, t=5 |
| `NEC_z_gap` (ρ+p_z) | **87/87** | −1.2053e+08 | s=0.7, t=5 |
| `NEC_par_gap` (ρ+p_∥) | **87/87** | −1.8477e+07 | s=0.7, t=5 |
| `STRONG_gap` (ρ+p_∥+p_z) | **87/87** | −9.9635e+07 | s=0.7, t=5 |
| `DEC_z_gap` (ρ−\|p_z\|) | **87/87** | −1.2053e+08 | s=0.7, t=5 |
| `DEC_par_gap` (ρ−\|p_∥\|) | **87/87** | −6.0264e+07 | s=0.7, t=5 |
| `WEC_rho_cell` | **87/87** | −1.5945e+07 | s=0.7, t=0.52 |
| `NEC_z_cell` | **87/87** | −8.9417e+07 | s=0.7, t=1.5 |
| `NEC_par_cell` | **87/87** | −5.0139e+06 | s=0.7, t=0.52 |
| `STRONG_cell` (brief's (a)) | **87/87** | −8.3427e+07 | s=0.7, t=5 |
| `SECtr_*` (≡ 2ρ, identity) | 87/87 | −8.1214e+07 | s=0.7, t=50 |
| **`NET_WEC_cell`** (matter incl.) | **0/87** | **+9.6557e+19** | s=5, t=0.25 |
| **`NET_NEC_z_cell`** | **0/87** | **+9.6557e+19** | s=5, t=0.25 |

Note `DEC_z ≡ NEC_z` identically: ρ < 0 and p_z < 0 ⇒ ρ − |p_z| = ρ + p_z.

### 4.2 By gap (cell attribution, deepest point at each s)

| s (nm) | n | min ρ | min ρ+p_z | min ρ+p_∥ | min ρ+p_∥+p_z | η_local range |
|---|---|---|---|---|---|---|
| 0.7 | 22 | −1.5945e+07 | −8.9417e+07 | −5.0139e+06 | −8.3427e+07 | [2.049, 2.528] |
| 1.0 | 21 | −5.4379e+06 | −3.0622e+07 | −1.6953e+06 | −2.8518e+07 | [2.072, 2.588] |
| 2.5 | 22 | −3.3410e+05 | −1.8628e+06 | −1.0102e+05 | −1.7219e+06 | [2.167, 2.664] |
| 5.0 | 22 | −3.8974e+04 | −2.1267e+05 | −1.1096e+04 | −1.9391e+05 | [2.269, 2.672] |

Monotone in s, as required. **η_local ∈ [2.049, 2.672]** across the entire
grid — bracketed below by the non-retarded vdW limit (2) and above by the PEC
retarded limit (3), and **rising with s** exactly as retardation switches on.
This independently reproduces the m03-forensics finding that Ir at 0.7 nm has
already crossed into the vdW regime.

### 4.3 The three record points

| record | s | t | ρ_cell | p_z | p_∥_cell | η | ρ+p_z |
|---|---|---|---|---|---|---|---|
| `a_buildable` | 5 | 5.0000 | −3.6147e+04 | −1.7334e+05 | +2.5263e+04 | 2.398 | −2.0949e+05 |
| `b_litho` | 2.5 | 1.6345 | −3.3122e+05 | −1.3434e+06 | +2.4056e+05 | 2.453 | −1.6747e+06 |
| **`c_physics_floor`** | **0.7** | **0.5203** | **−1.4559e+07** | −6.5901e+07 | +1.1622e+07 | 2.597 | −8.0460e+07 |

Full floor-cell tensor: ρ_cell = −1.455900e7, ρ_gap = −2.538018e7,
p_z = −6.590112e7, p_∥_gap = +2.026047e7 J/m³; η = 2.5966,
η_local = 2.3710, correction factor 0.9131.

### 4.4 One number that must not be misread

The **deepest ρ_cell on the whole grid is −1.5945e7 J/m³** at (0.7, 0.52) —
**9.52 % larger in magnitude than the 1.4559e7 record.** This is **not** a
deeper floor. That point comes from the `proximity` block, whose `E_periodic`
is a **local-ε, correction-naive** energy: 1/0.9131 = 1.0952 is precisely the
SRM + tunneling charge that the record applies and the proximity block does
not. **The record is right and the record does not move.** Flagged here
because it is the one number in this audit that could be mistaken for an
improvement.

---

## §5 Consistency checks against the N8 record — all bit-exact

All 18 pins return **dev = 0.00e+00**.

| pin | recomputed | artifact |
|---|---|---|
| `record/c_physics_floor` u | **1.455900327e+07** | 1.455900327e+07 |
| `record/c` orders_to_700 | **1.263562965e+01** | 1.263562965e+01 |
| `record/b_litho` u | 3.312185285e+05 | 3.312185285e+05 |
| `E_local`, **worst of all 72 rows** | dev **0.00e+00** | — |
| `u_local` sampled ×5 | dev 0.00e+00 | — |
| **Q-18 `p_z_gap`** (0.7, 0.52) | **−6.589059292e+07** | −6.589059292e+07 |
| Q-18 `p_z_gap` (1.0, 0.698) / (2.5, 1.635) / (5, 2.984) / (5, 5) | dev 0.00e+00 | ✓ |
| Q-18 pair `p_z` at 0.7 / 1 / 2.5 / 5 nm | dev 0.00e+00 | ✓ |

So the **record `u(0.7, 0.5203) = 1.4559003e7 J/m³ at 12.6356 orders is
confirmed to machine precision**, and the pressure reconstruction used for
every NEC combination above is **bit-identical to the committed Q-18
stress-tensor artifact** — the audit is not introducing a second, divergent
pressure model.

Other cross-checks:

* **Component-not-net rider reproduced independently.** At the floor cell the
  Ir film's rest energy is `(t/(s+t))·ρ_Ir·c² = +8.645340e20 J/m³`, i.e.
  **5.9381e13 = 13.77 orders** above the field magnitude — reproducing the
  record's "13.8 orders of plate rest mass" rider from scratch. **NET ρ_cell
  = +8.645340e20 J/m³ > 0.** The negative energy is a *component* of a
  massively positive total, at every point on the grid.
* **PEC envelope.** |ρ_gap| / u_PEC(s) ∈ **[9.48e-03, 1.19e-01]** — every
  point is 8×–105× *below* the perfect-mirror bound. No point beats PEC (A6).
* **Q-18 / Q-37 sign statements hold grid-wide.** p_z < 0 and p_∥ > 0 at all
  87 points, extending Q-37's spot check at 0.5 nm to the whole grid.

---

## §6 The Ford–Roman diagnostic, and why it is not a gate

Reported for completeness: at the light-crossing sampling time τ = 2s/c, the
4-D inertial Lorentzian-sampled Minkowski bound is
ρ̂ ≥ −3ħ/(32π²c³τ⁴). The measured ratio is
|ρ_gap| / |ρ_FR(2s/c)| ∈ **[0.219, 2.741]** — i.e. **it exceeds 1 at the
larger gaps.**

**This is not an F3 hit, and nothing in the battery gates on it.** The
calibration is computed in the script: **a PEC cavity exceeds the same bound
by 512π⁴/2160 = 23.09 at every gap, independent of s.** The reason is
standard: the Ford–Roman inequality in that form is a statement about the
**Minkowski vacuum**; a *static* boundary-modified (Casimir) vacuum is not
constrained by it — taken at face value with τ → ∞ it would forbid **any**
static negative energy, which every Casimir cavity refutes. Static Casimir
energy is bounded instead by the boundary-distance/difference-inequality
family, whose operative form here is the **PEC envelope of §5**, which every
point obeys with 1–2 orders to spare.

The measured ratios rise with s because Ir at 0.7 nm sits in the non-retarded
regime (ρ ∝ s⁻³) while the FR bound scales s⁻⁴; by 5 nm retardation is
switching on and the two scalings converge — consistent with the η_local
trend in §4.2 and with m03-forensics. **No QI is violated anywhere in this
artifact, and no integrated QI claim is made or implied.**

---

## §7 Supply-side component note (do not read as a lever)

At the floor cell the component combinations are **larger in magnitude than ρ
alone**: |ρ+p_z| / |ρ| = **5.53 (0.742 orders)**, |ρ+p_∥+p_z| / |ρ| = 4.73,
while |ρ+p_∥| / |ρ| = 0.202. So a metric whose demand is stated in ρ+p_z
rather than ρ sees a 0.74-order deeper *supply*.

**This is not headroom.** Q-18 measured the *net* effect of component
alignment on the demand-vs-supply gap and found it **WIDENS the gap by ~0.5
orders** — the demand side gains more from the same substitution than the
supply side does. The 0.74 orders above is one half of a ratio whose other
half is larger; it is recorded for traceability, not as a T1 lever, and the
**central 12.64 / buildable 15.24 figures are untouched.**

---

## §8 Firewall

* **F1** — no vacuum-energy extraction: static T = 0 equilibrium
  configuration throughout, no cycle, no work extracted.
* **F2** — no thrust claim of any kind.
* **F3** — **exercised as the point of the exercise.** Local negative energy
  is expected and found; the deliberately dangerous quantities (a ratio > 1
  vs. a naive QI, §6; a ρ 9.5 % deeper than the record, §4.4) were each run
  down to a mundane cause rather than reported as findings. Every |E| that
  came out larger than a record value is attributed and graded
  **not-a-result**. No integrated QI violation exists here.
* **F4** — no timeline stated or implied.

## §9 Conclusion

The N8 floor-cell artifact is **internally self-consistent, sign-consistent,
sub-PEC, traceless, and bit-exactly reproducible**, and it is **F3-clean to
the resolution of its own grid** (87 points; 4 gaps × 18 films + records +
proximity). All energy-condition violations found are the expected Casimir
local negative energy. **The 12.636-order floor is confirmed to machine
precision and does not move.** No anomaly, no escalation, no follow-up
required.

The one substantive gap this audit **cannot** close: the artifact stores no
stress tensor, so `p_z` is a *reconstruction* (validated against Q-18, which
uses the same Lifshitz machinery — a consistency check, not an independent
verification). **3-D BEM verification of the floor cell remains OPEN** and is
unaffected by this audit, exactly as m03-forensics recorded.

---

## §10 How to re-run

```bash
source /home/filip/nullbreak/.venv/bin/activate
cd /home/filip/nullbreak

# full audit on the N8 default artifact (~40 s, CPU-only, no Docker)
python scripts/t1_qi_volumetric_audit.py

# with the JSON artifact re-emitted
python scripts/t1_qi_volumetric_audit.py \
    --json data/artifacts/n8_qi_audit/qi_volumetric_audit.json

# any other t1_floor_volumetric-style artifact
python scripts/t1_qi_volumetric_audit.py path/to/artifact.json

# skip the recompute pin battery (fast map only, ~25 s)
python scripts/t1_qi_volumetric_audit.py --quick
```

**Exit codes:** `0` = grid consistent / F3-clean · `1` = anomaly found
(A1–A11) · `2` = artifact missing or wrong schema. The script is safe to wire
into CI as a regression gate on the floor artifact: it is deterministic,
needs no container, and every pin is bit-exact.
