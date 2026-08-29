# Q-67 protocol fix — material-weighted ξ quadrature, pre-flight guard, two-gap film reference

**Date** 2026-08-30 · **Track** T1 · **Author** physicist (Opus) · **CPU-only, no Docker**
**Implements** `data/research/agent_reports/theorist/2026-09-12-q67-m03-diagnostics.md` §4b/§4e/§6
and `…/2026-08-26-m03-floor-forensics.md` §5.4 (FIX 1 + FIX 2)
**New module** `scripts/t1_xi_rule.py` (`--check` 13 pins PASS ~9 s; `--preflight` ~4 s)
**New prereg calc** `scripts/t1_m03_v4_calc.py` (`--check` 7 pins ~3 s; `--all` ~9 s)
**Runner** `scripts/t1_m03_scuff.py` — new row set `v4`, new `--preflight` mode
**Tests** `foundry/tests/test_xi_rule.py` (12 tests, 4.3 s, no Docker)
**Artifact** `data/artifacts/m03_scuff_v4/prereg_calc.json`

---

## 1. Verdict

The three fixes are implemented, pinned and pre-registered. Nothing has been
run in a container; this is preparation for the **2026-09-06 M-03 window**.

| | before | after |
|---|---|---|
| **PEC control** `flat_pec_0p7` | 1.0271 (measured) | **1.0271 — bit-identical grid, no numerical change** |
| **flat Ir** `flat_ir_0p7` | **0.6185** (measured, the M-03 miss) | **1.0374 predicted / 1.0624 projected** |
| **film Ir n4** vs corrected ref | 0.6271 | **0.9836 predicted / 1.0344 projected** |
| ξ rule on the CC-9 Ir integrand | 0.5815 (legacy GL-10), 0.9785 (frozen v3 GL-32) | **0.9988** (material GL-10) |
| ξ nodes per row | 32 (v3 plan) | **10** → whole set at **0.31×** the container time |

"Predicted" = the CPU reconstruction model (ξ rule × CC-9 BZ × mesh residual)
against the frozen TMM reference. "Projected" = that prediction times the
row's *own* measured/predicted residual from the 2026-08-25 run (a mesh/BEM
property of the geometry, not of the ξ rule). **Both are projections. Only
the container window measures them.**

The Ir miss moves from 0.6185 to ≈1.03–1.06, i.e. past the ≥0.95 bar. §5
investigates the overshoot: it is the CC-9 Brillouin-zone factor, it is
present with the *same sign and size* in the PEC control whose ξ rule is
exact, and the CC-11/CC-13 trend rows predict it converges to 1.0011.

**12.6356 / 15.24 are untouched.** Nothing in this work changes a floor
number; it changes how a solver row is sampled and graded.

---

## 2. What was wrong (one paragraph, from Q-67)

The runner integrated ξ with **GL-10 on [0, 6c/s]**, inherited from the PEC
validation. At s = 0.7 nm the lowest node sits at **22.07 eV** while **82.9 %
of iridium's ξ-weight lies below it** (PEC: 8.6 %, because a PEC pair's
integrand is retardation-dominated and scale-free). The rule was validated on
the one material for which it is exact and then applied to one for which it
is not. Measured quadrature factors, reproduced here from the material's own
spectral weight: **Ir 0.6291, PEC 0.9999** — and the frozen v3 amendment's
GL-32 still leaves **19.3 %** of the Ir weight below its lowest node.

---

## 3. Fix (a) — material-weighted node placement

`t1_xi_rule.material_grid`. Let g(ξ) = |dE/dξ| of the **planar (Lifshitz/TMM)
reference for this row's own material, gap, film thickness and reference
state**, and u(ξ) = W(ξ)/W(∞) its normalised cumulative weight. Substituting
u for ξ,

```
  ∫ f(ξ) dξ  =  ∫₀¹ [ f(ξ(u)) · W_tot / g(ξ(u)) ] du
```

and GL-n is applied **in u**. The transformed integrand is
`f/g × W_tot` — i.e. the ratio (what SCUFF returns)/(what the planar model
says), which is slowly varying because it is only the BZ-discretisation and
mesh response. If f ∝ g the rule is exact for any n.

Nodes for the floor cell (Ir, 0.7 nm, GL-10), in eV:
`0.146 · 0.764 · 1.886 · 3.575 · 5.996 · 9.489 · 14.68 · 23.05 · 39.06 · 81.55`
— against the legacy rule's `22.07 … 1669`, which starts *above* iridium's
7.6 eV energy median.

**Accuracy, honestly measured.** Grading the rule against the integrand it
was built from is circular, so `bz_quad_factor` grades it against the
**2D-periodic CC-9 BZ integrand** — the actual SCUFF quantity — using a dense
ξ reference:

| rule | PEC 0.7 nm | Ir 0.7 nm flat | Ir 0.7 nm film (self-term state) |
|---|---|---|---|
| legacy GL-10 (as run) | 0.99250 | **0.58152** | 0.60594 |
| legacy GL-32 (frozen v3) | 0.99911 | 0.97850 | 0.99279 |
| material GL-8 | 0.99820 | 0.99807 | 0.99915 |
| **material GL-10** | **0.99880** | **0.99880** | **0.99943** |
| material GL-16 | 0.99947 | 0.99947 | 0.99975 |

(All at the same 800-point dense ξ reference. The ~0.0012 residual at n = 10
is *identical* for PEC and Ir, i.e. it is the dense reference's own trapezoid
error, not the rule's — the material rule's true error is smaller than the
table can resolve. `t1_xi_rule --check` P7 uses a 200-point reference for
speed and reads ~0.001 lower.)

Two consequences worth keeping:

1. **Accuracy is nearly flat in n** for the material rule (0.998 at n = 8),
   because the error is no longer "did we sample where the energy is". So the
   corrected set uses **n = 10, not 32** — better ξ accuracy at 0.31× the
   container cost of the frozen v3 plan.
2. **v3's GL-32 prediction 1.0163 looked good for the wrong reason.** It
   under-integrates ξ by 2.1 % against a CC-9 BZ factor that over-integrates
   by 4.6 %. That is Q-67 lesson 2 (two errors that cancel are worse than one
   that does not) reappearing inside the fix for Q-67 lesson 1.

Limit of the method: the map is only as good as the CPU-side ε and planar
model. That degrades *efficiency*, never correctness — a wrong weight gives a
badly-placed but still valid quadrature, and the guard measures how badly.

---

## 4. Fix (b) — the pre-flight weight guard

`t1_xi_rule.guard`, wired into the runner as `t1_m03_scuff.py --preflight`
and called automatically before any `--go`. Cost ≈ 0.5 s per row, zero
Docker. It reports and, on failure, **refuses**:

- fraction of the material's ξ-weight **below** the lowest node (> 0.10 → refuse);
- fraction **above** the highest node (> 0.02 → refuse);
- the rule's **quadrature factor** against a dense planar reference (|·−1| > 0.02 → refuse);
- the lowest node in scuff frequency units (< 0.05 → refuse; < 0.5 → caution).

The 10 % threshold is the Q-67 recommendation verbatim. The quadrature-factor
test is the direct companion; refusal is on **either**, because a false
refusal costs one CPU second and a false pass cost 5 h of container time.

Run against the M-03 protocol **as it was actually executed**:

```
flat_pec_0p7    legacy   below=0.0861  quad=0.99992   PASS
flat_au_50      legacy   below=0.1489  quad=1.00302   REFUSE  (14.9 % below lowest node)
flat_ir_0p7     legacy   below=0.8295  quad=0.62912   REFUSE  (83.0 % below; factor 0.629)
film_ir_0p7_n4  legacy   below=0.8297  quad=0.61561   REFUSE
film_ir_0p7_n6  legacy   below=0.8297  quad=0.61561   REFUSE
```

and against the **frozen v3 GL-32 set**: all six rows REFUSE at 19–20 % below
the lowest node. So the guard does what it was asked to do: it would have
stopped the 2026-08-25 run before the container started, and it stops the v3
plan too (`--force` overrides and records the refusal).

Two honest caveats:

- **`flat_au_50` is a conservative refusal.** Its legacy rule was accurate
  (factor 1.003) despite 14.9 % of the weight below the lowest node. The
  cheap metric is not a perfect proxy for the error; refusing it costs one
  CPU second and moves it onto the material rule (0.9998).
- **For the material rule the below/above metrics are trivial by
  construction**: the first and last GL nodes are the 1.3 % and 98.7 %
  weight quantiles at n = 10, so they always read 0.0130. For that rule the
  load-bearing number is the quadrature factor.

**Knock-on the run must not trip over:** the runner's `g3_ok` diagnostic
(`xi_top_frac < 1e-3`) is a *legacy-rule* gate — it asks whether the top of a
[0, 6c/s] grid is deep in the tail. Under the material rule the top node is
the 98.7 % quantile and the diagnostic sits at ~5e-3 **by design**.
`grade()` is now rule-aware (1e-3 legacy / 2e-2 material, plus the guard's
CPU-side weight-above metric) and the expected values are pre-registered in
the artifact (`P7_xi_top_frac`: PEC 7.9e-5, flat Ir 4.8e-3, film 4.2e-3).

---

## 5. Fix (c) — two-gap difference for the film rows

The forensics account (Q-28 §5.2, rank 2) is unchanged: SCUFF's energy is
referenced to *all surfaces infinitely separated*, so a free-standing film
built from two `SURFACE`s is charged its own interface–interface energy,
E_self = −5.0618e-2 J/m² per film against an interaction reference of
−1.8840e-2 (factor 6.372) — the term the M-03 TMM reference omits. v3 already
implemented both remedies; v4 keeps them and makes the second one *safe under
the new rule*:

- **FIX 1** — the raw film row is graded against
  `E_int + 2·E_self = −1.2007471e-1 J/m²`.
- **FIX 2** — the observable is `Δ = E(0.7 nm) − E(7.0 nm)` at fixed period
  (L = 1.4 nm) and **fixed ξ grid**, so the gap-independent self terms cancel
  exactly and φ becomes directly measurable.

The new requirement is that FIX 2 is only exact if the two rows share the
grid **node-for-node and weight-for-weight**. With a material-weighted rule
that is no longer automatic, so:

- `t1_xi_rule.shared()` / the row option `weight_gap_nm=0.7` pin the far
  row's nodes to the *near* row's weight;
- `--preflight` asserts the pair's grids are bit-identical before launch;
- `grade()` records `grids_identical` next to every `delta_*` value;
- pins: cancellation to 1e-9 in the model (`t1_m03_v4_calc --check` V3),
  and the differenced (self-free) energy is integrated to **0.99984** by the
  shared material GL-10 grid — against **1.00233** for legacy GL-32.

---

## 6. Validation

### 6.1 PEC — exact match, yes

Required: the new node placement must reproduce the existing GL-10 PEC result
with **no numerical change**. It does, and structurally rather than
coincidentally: `rule="auto"` tests the legacy grid against the guard first
and keeps it when it passes. PEC at 0.7 nm passes (8.61 % below the lowest
node, factor 0.99992), so the PEC control row keeps the **legacy arithmetic
in scuff units**, unchanged line for line.

Checked at three levels — node array, weight array, and the literal `xi.dat`
text handed to the container (`f"{x:.10e}"`): identical. Consequences:
`P0 = 1.0317` = the frozen v1 PEC prediction to 4 d.p., and the projected
measured value is the recorded **1.0271**, exactly. The v4 PEC row is
therefore a *free* regression check — same bytes in, same number expected out.

*(Threshold sensitivity, stated up front: PEC passes the 10 % rule with 1.4
points of margin. If the guard were tightened below 8.6 % the PEC row would
move onto the material rule and this bit-exactness property would be lost. It
is a deliberate design choice, pinned by two tests.)*

### 6.2 Ir — 0.6185 → 1.03–1.06

From on-disk data only (`data/artifacts/m03/t1_m03_scuff.json`) plus the CPU
reconstruction model; no solver run:

| row | measured (old rule) | pred old | **pred new** | residual | **projected** |
|---|---|---|---|---|---|
| `flat_pec_0p7` | 1.0271 | 1.0317 | 1.0317 | 0.9956 | **1.0271** (bit-identical) |
| `flat_ir_0p7` | **0.6185** | 0.6040 | 1.0374 | 1.0241 | **1.0624** |
| `film_ir_0p7_n4` (vs corrected ref) | 0.6271 | 0.5964 | 0.9836 | 1.0516 | **1.0344** |

The model reproduces the old rule's numbers to 2.4 %/5.2 % — the same
reconstruction quality Q-28 achieved — so the *change* it predicts is
trustworthy at that level.

### 6.3 The overshoot is not a bug (F3 discipline)

The brief flags "if the corrected Ir miss overshoots > 1.0 significantly,
treat as a bug". The overshoot is +3.7 % predicted (+6.2 % projected), and it
is accounted for:

1. **Decomposition of P1 = 1.0374**: ξ-quadrature −0.02 %, CC-9 BZ factor
   **+4.6 %**, mesh residual −0.7 %. The ξ channel is now null by
   construction; what remains is the Brillouin-zone rule.
2. **The PEC control shows the same thing at the same cell, mesh and rule**,
   with a ξ rule that is exact to 1e-4: predicted 1.0317, measured 1.0271.
   A material-specific or dielectric-path pathology cannot do that.
3. **The BZ trend rows converge onto 1.00**: predicted flat-Ir ratio
   1.0374 (CC-9) → 1.0108 (CC-11) → **1.0011** (CC-13). That is the Q-19/Q-28
   rank-3 systematic behaving exactly as a quadrature order should.
4. **Direction of the claim**: the corrected result says SCUFF ≈ the Lifshitz
   reference. It does not deepen any energy density; it *supports* the
   reference the floor already uses. There is no new negative-energy claim
   here to violate anything.
5. **F1–F4 clean.** Static, T = 0, equilibrium Casimir energy; no sampling
   time, no cycle, no thrust, no date. Ford–Roman does not bind a static
   configuration and none is claimed.

### 6.4 Tests

- `foundry/tests/test_xi_rule.py` — 12 new tests, **4.3 s**, no Docker
  (bit-exactness ×3, guard fires on the M-03 rows and on v3's GL-32, guard
  passes PEC, material rule passes its own guard, two-gap grid identity ×2,
  differenced-energy accuracy, prereg-vs-artifact consistency, rule-aware G3).
- `scripts/t1_xi_rule.py --check` — 13 pins PASS (~9 s), including the Q-67
  §4b numbers (0.829/0.086, 0.6292/1.0001) reproduced from scratch.
- `scripts/t1_m03_v4_calc.py --check` — 7 pins PASS (~3 s). **V1a is the
  important one**: fed the legacy GL-32 nodes, the v4 machinery reproduces
  `t1_m03_corrected_calc.E_scuff_model_g` to 1e-12 and the frozen v3
  prediction 1.0163 to 4 d.p. — so v4 differs from v3 *only* in node
  placement.
- `pytest foundry/tests/ -q -m "not slow"` → **121 passed, 3 deselected**.
- Repo fast suite (`pytest -q -m "not slow" --ignore=ignition`) → **178
  passed**.
- `foundry/tests/test_ir_dielectric.py` carries another session's
  uncommitted additions; read but **not touched, not committed**.

---

## 7. The v4 row set (pre-registered, not run)

`python scripts/t1_m03_scuff.py --set v4 --preflight` (seconds) then
`--set v4 --go` inside the 2026-09-06 window. Grading is automatic.

| row | rule | pred | CI |
|---|---|---|---|
| `flat_pec_0p7_v4` (aborting) | legacy GL-10, bit-identical | 1.0317 | [0.9286, 1.1349] |
| `flat_ir_0p7_v4` (aborting) | material GL-10 | **1.0374** | [0.9337, 1.1411] |
| `film_ir_far7_n4_v4` | shared grid | 0.9966 | [0.8969, 1.0963] |
| `film_ir_0p7_n4_v4` | material GL-10 | 0.9836 | [0.8853, 1.0820] |
| `film_ir_0p7_n6_v4` | material GL-10 | 0.9836 | — |
| `flat_ir_0p7_v4_cc11` / `_cc13` | material GL-10 | 1.0108 / 1.0011 | informational |
| `delta_v4` = E(0.7) − E(7.0) | vs −1.8795415e-2 | 0.9138 | [0.8224, 1.0052] |
| `phi_v4` | Δ / flat | 0.5962 (φ_TMM 0.6768) | [0.5365, 0.6558] |

Estimated cost ≈ 0.31× the frozen v3 plan at equal or better ξ accuracy.

---

## 8. What this does and does not license

- It does **not** verify the floor. M-03's actual purpose — 3-D BEM
  verification of the floor *cell* — is still **OPEN** and stays open until
  the September window produces rows.
- It does **not** move 12.6356 or 15.24, and no frozen document was edited.
  `docs/t1-m03-scuff-prereg.md` and the v3 corrected design remain frozen;
  v4 is an additive row set with its own pre-registration.
- It **does** mean the September re-run has a ξ rule matched to iridium, a
  guard that refuses a mis-sampled row for one CPU second, a film observable
  whose self terms cancel exactly, and a PEC control that is byte-identical
  to the one already on record.

## 9. Reproduce

```
source .venv/bin/activate
python scripts/t1_xi_rule.py --check            # 13 pins, ~9 s
python scripts/t1_xi_rule.py --preflight        # guard table, ~4 s
python scripts/t1_m03_v4_calc.py --all          # prereg + projection, ~9 s
python scripts/t1_m03_scuff.py --set v4 --preflight
python -m pytest foundry/tests/test_xi_rule.py -q
```
