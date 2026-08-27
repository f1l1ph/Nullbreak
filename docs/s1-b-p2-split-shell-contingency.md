---
tags: [ignition, t2, s1-b, vdb, p2, split-shell, design, prereg, contingency, f3, f7]
type: design + contingency pre-registration
status: PRE-REGISTERED — CONDITIONAL. Dispatch 2026-09-06 ONLY if the S1-B
        B3 trigger (§6.1) fires. Nothing launched; no container touched.
date: 2026-08-27
task: Q-47
basis: docs/s1-vdb-design.md §1.3, §2, §3.4, §4.1–4.5, §5 (F1–F8)
       .claude/TASK_QUEUE.md — Task S1-B (Q-29 frozen schedule), Task Q-47
       diary/2026-08-26-q29-s1-schedule.md (S1-B phase calendar + gates)
       STATE.md — Q-42 (NEC minimum is boundary-localized), Q-27 (S1-A actuals)
       ignition/metrics/families.py (vdb_pocket, registered 2026-07-19)
       ignition/driver.py, ignition/search.py (S1 template + logger, read 08-27)
---

# S1-B P2 Split-Shell Contingency — Pre-Registration

**One sentence:** if the S1-B main search (B3) measures a VdB pocket lever of
**≤ 0.1 orders** on F2/F3/F6-passing curve points, execute a **two-body
split-shell pilot** — neck body and wall body evaluated on separate grids at
separate constant scale factors `λ`, recombined by the exact GR scaling
identity of design §1.3 — at a budgeted **8–15 container-hours / 140 solver
runs**, with a **≥ 1.0-order** lever as the pre-registered escalation
falsifier.

This is a DESIGN + PRE-REGISTRATION document. **Nothing was launched. No
Docker, no Octave, no solver run, no number in this document comes from a
solver.** Every quantity is either quoted from a frozen doc (cited inline) or
an arithmetic estimate explicitly labelled `[est]`. CPU-only per the task spec.

---

## 0. Brief reconciliation (verify-briefs rule — read before grading)

The Q-47 dispatch prompt (`.claude/TASK_QUEUE.md` L503) contains four citations
that do not resolve against the frozen record. All four are corrected here and
none of them changes the task; they change what may be cited.

1. **"Q-29 §9 B3 criteria" — there is no §9, and no numbered sections at all.**
   The Q-29 record is `diary/2026-08-26-q29-s1-schedule.md`, whose sections are
   *What was done* / *Success gates + contingencies (frozen per-entry)* /
   *Notes*. Its B3 content is one line: "B3 2026-08-29→09-01: remaining curve —
   `V_min ∈ {30,300,1000}` × 120 evals + `v ∈ {0.05,0.2}` winner re-search ≈ 420
   evals — 14–24 h across 4 slices", and its gate line is generic to S1-B ("F1
   anchors pass; curve points valid only through F2/F3/F6"). **The actual
   numeric B3 falsifier used by this document is the one in the Q-47 queue entry
   itself** (`.claude/TASK_QUEUE.md` L502): *"if S1-B main search (B3 phase,
   08-29→09-01) shows best lever ≤ 0.1 orders across all V_min points, the
   split-shell branch becomes the priority next campaign; if B3 finds ≥ 0.3
   orders, close the protocol as second-order."* No §9 is fabricated.

2. **"F7 consistency gate per design" — cited correctly.** `docs/s1-vdb-design.md`
   §5 numbers the ladder F1–F8 and **F7 is** *"Split-grid consistency (P2 only):
   uniform-grid total = Σ shell totals within F3 tolerance at an
   overlap-feasible ratio, re-verified once per family-code change."* But F7 as
   written is an **energy-additivity** gate; it says nothing about where the NEC
   entry point sits. The inner-transition requirement in the brief is therefore
   introduced here as an **amendment, F7′** (§3.3), and is labelled as new — it
   is not read into §5.

3. **"constant λ (lapse/parameter)" — λ is not the lapse.** In
   `docs/s1-vdb-design.md` the lapse is `α_lapse = 1` **exactly** (§1.2: the
   `B²v²f²` terms cancel), and `λ` is the **length-scale factor** of the exact
   scaling identity in §1.3: `x → λx` at fixed shape ⇒ `G_μν → G_μν/λ²`,
   densities `∝ 1/λ²`, **totals `∝ λ`**. "Constant λ across each body" is used
   in that sense throughout this doc and nowhere as a lapse statement.

4. **"the full P2/P3 battery per §4.4" — §4.4 defines P2 only; there is no P3.**
   The design doc's protocol labels are **P1** (single uniform grid, §4.3) and
   **P2** (split-grid, §4.4). "P3" in this repo is the T1 literature-watch tier,
   an unrelated namespace. This document therefore **defines P3 explicitly**
   (§2.3: the λ scale-ratio ladder) and marks it as introduced here, so that
   later citations of "the P1/P2/P3 battery" resolve.

One further correction, to the brief's physics: **"flat buffer (no shift /
minimal shift)" is the wrong choice** — the correct buffer carries a *constant,
non-zero* shift `β^x = −v`. See §1.3.

---

## 1. The split-shell protocol

### 1.1 Why a split is exact here (design §4.4, restated)

The VdB geometry is a composition of curved shells separated by **exactly flat**
buffers. From `docs/s1-vdb-design.md` §1.1 (region table): regions I (pocket
interior, `B = 1+α`, `f = 1`), III (buffer, `B = 1`, `f = 1`) and V (exterior,
`B = 1`, `f = 0`) are each a *constant conformal factor plus a constant shift*,
i.e. a coordinate re-scaling and boost of Minkowski, so `T_μν ≡ 0` there
identically. Only region II (neck, `∂B ≠ 0`) and region IV (wall, `∂f ≠ 0`)
carry stress-energy, and their supports are disjoint. Hence, in the continuum,

```
E_total(config)  =  E_neck(amp, Rp, Δ̃; v)  +  E_wall(R, Δ; v)          (exact)
```

which is design §4.4's equation, unchanged. The split-shell protocol is the
operational form of that identity: evaluate each term on its own grid, at its
own scale, and recombine analytically.

### 1.2 The two bodies

| | **Inner body N — "neck"** | **Outer body W — "wall"** |
|---|---|---|
| Metric | `B(r): 1+amp → 1`, `f ≡ 1` | `B ≡ 1`, `f(r): 1 → 0` |
| Covariant shift (design §1.2 trap) | `beta{1} = −B(r)²·v` | `beta{1} = −v·f(r)` |
| Spatial metric | `γ_ij = B(r)²δ_ij` | `γ_ij = δ_ij` |
| Box | `L_N ≈ 4(Rp + Δ̃)` | `L_W ≈ 3R` |
| Scale factor | `λ_N` (constant over the body) | `λ_W` (constant over the body) |
| Scale role | **small V** — the fine scale | **large V** — the coarse scale |
| Carries | the pocket, the payload bay, the NEC entry point (§3) | the Alcubierre wall |
| Free anchor | `amp = 0` ⇒ `B ≡ 1` ⇒ `T_μν ≡ 0` exactly (F1′) | `≡` stock `metricGet_Alcubierre` (design §2.3 test 1) |

Both bodies use `template="s1"` and `time_dependent=True`, i.e. the *existing*
`_S1_TEMPLATE` and `evaluate_custom_metric_s1` path — proper-volume integrals,
contravariant payload test, support counts. Two **new** families are registered
(`vdb_neck_shell`, `vdb_wall_shell`); **`vdb_pocket` is not edited**, per the
repo's deliberate-duplication convention and because B3 depends on it byte-wise.

Registered bounds for the new families (`[est]`, to be ratified at dispatch):

```
vdb_neck_shell :  Rp     (0.5, 3.0) m        # body-local units, λ_N = 1
                  sigp_v (0.4, 4.0) 1/m      # neck Δ̃ ≈ 4/sigp_v
                  amp_v  (0.0, 200.0)        # SEE §2.4 — 9 is far too tight
vdb_wall_shell :  R_v    (2.0, 10.0) m
                  sig_v  (0.3, 4.0) 1/m
```

The `sigp_v`/`sig_v` upper bounds rise from `vdb_pocket`'s 0.85/1.0 because each
body's box is sized to *its own* feature, so design §4.1's `sig_max =
0.8(Ns−1)/L` is evaluated at the body's `L`, not at the uniform 30 m domain.
That is the entire mechanical content of the split.

### 1.3 The buffer — constant shift, not zero shift

**Ruling (corrects the brief).** The buffer between the bodies is design §1.1's
region III: `B = 1`, `f = 1`, therefore

```
γ_ij = δ_ij ,   β^x = −v  (constant) ,   α_lapse = 1   ⇒   T_μν ≡ 0 exactly.
```

The shift in the buffer is **not** zero and **not** "minimal" — it is the full
bubble velocity, constant. This matters, and getting it wrong is a silent
physics bug of the same class as the `−vf` vs `−B²vf` trap (design §1.2):

* A **constant** shift is pure gauge — Minkowski written in co-moving
  coordinates. Zero energy at any buffer thickness, so the buffer is free and
  its thickness is a numerical, not a physical, parameter.
* Setting `β = 0` in the buffer would force `f: 1 → 0 → 1` across it. That is a
  **second warp wall**, with its own `∂f` support and its own negative-energy
  cost — a different spacetime, and one that destroys the additivity identity
  the whole protocol rests on.

Consequence for the boundary conditions of each body run: **every face of both
boxes is a constant-`B`, constant-`f` slab**, hence flat, hence the split
introduces no artificial boundary stress-energy. The neck body's outer face sits
at `β^x = −v`; its inner region at `β^x = −v` too (with `beta{1} = −B²v`
covariant, `B = 1+amp` there); the wall body's outer face at `β^x = 0`. This is
design §4.4's "boundary cells flat by construction", made explicit.

**Implementation trap this creates (new, load-bearing).** The stock F2 face gate
is `face_shift_max = max|g01|/v ≤ 10⁻³` (design §5-F2; implemented at
`ignition/driver.py` L399). On the **neck body** every face has
`|g01| = B²v = v`, so `face_shift_max = 1.0` and **the stock gate would PENALTY
every neck-body eval**. F2 must be replaced for split bodies by a
**face-homogeneity** gate (F2′, §4).

### 1.4 Constant λ per body, and why it must be constant

Design §1.3 anchor 3: for a static slice at fixed `v`, scaling all lengths
`x → λx` gives `G_μν → G_μν/λ²`, so **totals scale `∝ λ` exactly**. This is a
continuum identity, not an approximation, and it is already CI-anchored (design
§2.3 test 3: `E_tot/λ` constant to ≤ 5% over `λ ∈ {1,2}`).

The identity holds **only for a rigid rescaling of a whole body**. A body with
an internal `λ` gradient is a *different shape*, not a rescaled one, and the
identity fails silently. Hence the protocol rule:

> **One `λ` per body, constant over that body. Two bodies ⇒ exactly two numbers,
> `λ_N` and `λ_W`. No `λ` field, no interpolation, no per-region blending.**

Each body is measured once, at its own grid-friendly reference size (`λ = 1` in
body-local units), producing a **per-unit-scale shell total**:

```
Ê_N(shape_N, amp; v)   [J per unit λ]        Ê_W(shape_W; v)   [J per unit λ]
```

and everything else is arithmetic:

```
E_total(λ_N, λ_W)      =  λ_N·Ê_N  +  λ_W·Ê_W                          (§1.3)
V_payload,proper       =  λ_N³ · V̂_payload(shape_N, amp)               (lengths ∝ λ)
nesting (must hold)    :  λ_W·(R̂ − Δ̂/2)  ≥  λ_N·(R̂p + Δ̂̃)  +  2·dx_buffer
```

The transport spec is then solved for, not searched: at fixed `V_min`,
`λ_N = (V_min / V̂_payload)^{1/3}`, and `λ_W` is set at the nesting bound (any
larger `λ_W` only adds wall energy).

---

## 2. What is extrapolated, and the honest claim vs the §4.2 cap

### 2.1 The extrapolated quantity is a scale ratio, not an energy

Define `ρ_λ ≡ λ_W / λ_N`. The split-shell protocol **measures** two functionals
(`Ê_N`, `Ê_W`) on convergent grids and then **dials `ρ_λ` analytically**. No
energy is extrapolated; a *scale separation* is. Design §4.4's phrasing —
"rescale totals `∝ λ` analytically to any target scale … with **zero
extrapolation error in the GR part**" — is exactly right, and the two named
numerical assumptions are the ones this document gates: (a) shell-local
convergence (F3, per body), (b) buffer flatness (exact analytically; FD leakage
measured by F2′ and F7).

### 2.2 The claim ladder (pre-registered wording)

| Tier | Claim | Evidence required |
|---|---|---|
| **A — DEMONSTRATED** | pocket ratio `≤ 4.8` (Ns 33) … `12` (Ns 81); wall-energy lever `×1.9` … `×10.7` | a single uniform grid, F1–F8 (design §4.2) |
| **B — MEASURED + EXACTLY SCALED** | `E_total(ρ_λ)` for any `ρ_λ`, from measured `Ê_N`, `Ê_W` | F1′, F2′, F3 per body, F6, **F7**, F7′, P3 λ-ladder |
| **C — NOT CLAIMED** | that any `ρ_λ` is *buildable*; that VdB's `α ~ 10¹⁷` is reachable; that the total stops being negative; anything about FTL | — |

**The single-grid cap of §4.2 is not beaten — it is side-stepped in one
specific coordinate.** §4.2's cap exists because on one uniform grid the cell
size `dx` is set by the *wall*-scale box while the pocket must still be `≥ 3`
cells; the split removes that coupling and nothing else. Every statement above
Tier A is conditional on F7, which is why F7 is a **hard precondition**, not a
report.

**Statics rider.** The `∝ λ` identity is stated in §1.3 for a *static slice at
fixed `v`*. Every split-shell curve point is therefore a static-slice statement,
and F8 (`Nt=5` central slice) must pass on champions before any extrapolated
point is quoted.

### 2.3 P3 — the λ scale-ratio ladder (defined here; see §0.4)

**P1** = uniform-grid search (design §4.3). **P2** = split-grid evaluation
(design §4.4). **P3 (new):** the scale-ratio ladder — re-measure `Ê_N` and `Ê_W`
at `λ ∈ {1, 2, 4}` in body-local units (same shape, same `Ns`, box and all
lengths scaled) and require `Ê/λ` invariant to **≤ 5%** across ≥ 2 rungs per
body (the tolerance and construction of design §2.3 test 3, applied per body).
P3 is what converts "we scaled analytically" from an assertion into a measured
invariance. A P3 failure invalidates every Tier-B claim while leaving Tier A
intact.

### 2.4 Pre-registered scaling of the lever — and why `amp_v ≤ 9` is too tight

Combining §1.4's arithmetic with design §4.3's neck-density estimate
`ρ_neck ~ (c⁴/2πG)·ψ_max/Δ̃²`, `ψ_max = √(1+amp)`:

```
V_min fixed  ⇒  λ_N ∝ V^{1/3}/(1+amp)
E_wall ∝ λ_W ∝ λ_N            ∝ V^{1/3}/(1+amp)
E_neck ∝ λ_N·√(1+amp)         ∝ V^{1/3}/(1+amp)^{1/2}      ← dominates at large amp
⇒  lever  ≡  E⁻_baseline / E⁻_split   →   O((1+amp)^{1/2})          [est]
```

This reproduces design §3.4's own pre-registered estimate ("neck term growing
slowly, est. `∝ (1+amp)^{1/2} ∝ V^{1/6}`") from the split-shell side — an
independent consistency check on the parameterization, not a new result. Its
consequences are pre-registered here because they set the pilot's reach:

* `lever_orders ≈ 0.5·log₁₀(1+amp)` once the neck term dominates.
* At `vdb_pocket`'s registered bound `amp_v ≤ 9`, the **ceiling is 0.5 orders**
  — *below the ≥ 1.0-order escalation bar*. Running the pilot at `amp ≤ 9`
  would make its own falsifier unfireable.
* `amp = 99` → 1.0 orders (bar exactly at the boundary — also unacceptable, an
  edge-of-box falsifier is not a falsifier). **`amp_v ∈ (0, 200)` is therefore
  registered for `vdb_neck_shell`, ceiling `≈ 1.15` orders, bar interior.**
* Pre-registered central expectation for the pilot: **0.3–0.7 orders.**

**Open reconciliation item, stated up front so it cannot be discovered
triumphantly later:** at `(1+amp)^{1/2}` scaling, VdB's `α ~ 10¹⁷` yields
`≈ 8.5` orders, whereas VdB 1999 quotes `~32` orders of total-exotic-mass
reduction (design §1.1). The gap is almost certainly bookkeeping — VdB pins his
wall thicknesses to the Ford–Roman QI, we do not pin `Δ` at all (§2.5) — but it
is **unresolved**, and no split-shell result may be presented as "reproducing
VdB's 30 orders" until it is resolved. Resolving it is an explicit deliverable
of the escalated battery, not of the pilot.

### 2.5 `Δ` pinning: the pilot must report the lever twice

Design §3.4's "scaling honesty" clause: GR statics are scale-invariant, so a
scale-closed family gives `E⁻ ∝ V^{1/3}` *identically*, and the demand curve only
has content because dimensionful floors are pinned. In the split-shell world with
no pinned `Δ`, **both** branches are `∝ V^{1/3}` and the lever is a pure
prefactor. B3's lever, by contrast, is measured at a grid-pinned `Δ`.

**Pre-registered rule:** the pilot reports the lever in **both** conventions —
(a) unpinned (pure scaling, prefactor lever) and (b) `Δ` and `Δ̃` pinned at the
values of the best B3 curve point — and **only (b) may be compared numerically
against the B3 trigger number**. Comparing (a) against B3 would be
apples-to-oranges and would inflate the lever.

**Anti-free-lunch note (F3 firewall, stated because it is the obvious next
question).** Shrinking `λ` reduces the total (`E ∝ λ`) *and* the QI violation
factor (`ρ ∝ λ⁻²`, `ρ_QI ∝ τ⁻⁴ ∝ λ⁻⁴`, so `F = ρ/ρ_QI ∝ λ²`). Nothing in
classical GR stops `λ → 0`; what stops it is that `V_min` must be held, which
forces `amp` up and the neck cost with it, plus the pinned floors of (b). Any
run in which the lever grows without bound as `λ → 0` **at fixed `V_min` and
pinned floors** is a bug (`F3`), not a discovery.

---

## 3. The NEC entry point — inner transition, not outer

### 3.1 Definition

**NEC entry point** `r_NEC` ≡ the innermost coordinate radius at which the
Eulerian NEC combination first drops below `−ε_tol` (`ε_tol` = the driver's
existing `ec_scale`-relative satisfaction threshold, `ignition/driver.py` L455).

**Requirement (pre-registered):** for a valid split-shell curve point,
`r_NEC` must lie **inside the neck body's support** — `|∂B| > 10⁻³·max|∂B|`,
i.e. `r ∈ [Rp − 2/sigp_v, Rp + 2/sigp_v]` — and the buffer must be NEC-clean to
tolerance.

### 3.2 Why the inner transition, and why this is not redundant with F7

Three independent reasons, in increasing order of weight:

1. **Support-leakage detection.** The split is exact only if the two supports are
   disjoint across an exactly flat buffer. `r_NEC` is the sharpest available
   probe of leakage: it is a *localization*, so it cannot be faked by
   cancellation. F7 compares **totals**, and design §5-F3 already records the
   failure mode — "a global pass can hide neck aliasing cancelling against wall
   drift". F7 and F7′ are therefore complementary, not duplicates.
2. **Q-42 precedent (STATE.md, 2026-08-27).** In the S1-A shell family the NEC
   minimum was found to be **boundary-localized at the OUTER surface R2**, in a
   half-depth layer that is *sub-cell* (`Δ/dx = 0.20 / 0.38`), with `|nec_min|`
   converging while `∫E_neg ∝ dx^0.94` — a distributional **surface** violation.
   The floor was relabelled a boundary-transition cost on that basis. In this
   family class the NEC extremum is a boundary object; localizing it is a
   first-class resolution diagnostic, not bookkeeping.
3. **It decides whether the lever is a VdB lever at all.** If `r_NEC` sits at the
   outer wall, the exotic cost lives in the Alcubierre wall and any measured
   reduction came from making the wall smaller — a real result, but *not* the
   pocket mechanism. That is a distinct, reportable outcome (§6.3, arm D), and
   without this gate it would be indistinguishable from a pocket win.

### 3.3 F7′ (amendment to design §5-F7 — new, see §0.2)

> **F7′ — NEC-support containment (P2 only).** On every split-shell curve point:
> (i) `r_NEC` lies within the neck body's `|∂B|` support; (ii) the buffer region
> is NEC-clean, `|nec| ≤ ε_tol`; (iii) the neck body's `nec_min` and the uniform
> cross-check run's inner-region `nec_min` agree within the F3 tolerance (10%).
> Fail ⇒ the point is not a split-shell curve point. A fail with (i) violated but
> F7 passing is reported as **outcome D** (wall-dominated), not as a bug.

### 3.4 Instrumentation prerequisite — a logger gap found in the S1 path

The measurement above needs the radius of the extremum to reach `evals.jsonl`.
**It currently does not.** Verified by reading the code on 2026-08-27:

* `ignition/driver.py` computes and returns `min_cell_radius` (L479, from the
  Octave `out.min_cell_radius = r(li)` at L123/235/332) and `t00_half_cells`
  (L480) at the **top level** of the result dict — all three templates emit them.
* `ignition/search.py` L314–323 builds the S1 extras block for `evals.jsonl` and
  logs `neg_energy_proper`, `payload_cells`, `payload_volume_proper`,
  `face_shift_max`, `face_gamma_dev`, `neck_cells`, `wall_cells` — **and drops
  `min_cell_radius` and `t00_half_cells`.**

This is the **same class of gap Q-42 found** in `scripts/t2_boundary_map.py`
(~L197), now confirmed present on the S1 path as well. Fixes, CPU-only, zero
solver cost:

* **2 lines, Python** — add `min_cell_radius=result["min_cell_radius"],
  t00_half_cells=result["t00_half_cells"]` to the `record.update(...)` at
  `ignition/search.py` L315.
* **~2 lines per template, Octave** — the templates currently localize the
  **`T00`** minimum only; `r_NEC` needs the same treatment for the NEC array
  (`[~,ln] = min(necarr(:)); out.nec_min_radius = r(ln);`) plus the matching
  pass-through in `driver.py`.

**Recommendation with a deadline attached:** the 2-line Python fix should land
**before B3 (2026-08-29)**. B3 is 420 evals of exactly this family; with the fix
it produces the T00 localization for free, and the split-shell trigger decision
(§6.1) gets a localization dataset it otherwise will not have. This is the
cheapest actionable item in this document.

---

## 4. Falsifier ladder for P2 (amendments to design §5)

Gates F1–F8 of `docs/s1-vdb-design.md` §5 apply unchanged except as amended.
**A split-shell winner is a RESULT only after all of these pass.**

| # | Status | Content |
|---|---|---|
| **F1** | unchanged + **F1′** | Design §5-F1 anchors, applied per body: `vdb_wall_shell` ≡ stock `metricGet_Alcubierre` bit-identically; `vdb_neck_shell` at `v = 0` vs the closed form `ρ_E = −(c⁴/2πG)ψ⁻⁵∇²ψ`, L2 ≤ 5%. **F1′ (new, cheap, 2 runs): the neck body at `amp_v = 0` must return `\|E⁻\| ≤` round-off** — `B ≡ 1` ⇒ `T_μν ≡ 0` exactly. This is also what licenses the ×1.0-cost baseline arm (§5.2). |
| **F2** | **replaced by F2′** | The stock `face_shift_max ≤ 10⁻³` gate is invalid for split bodies (§1.3): the neck body's faces sit at `\|g01\| = v`. **F2′ — face homogeneity:** on each of the 6 faces, `max\|g01 − ⟨g01⟩_face\| / max(\|⟨g01⟩_face\|, v) ≤ 10⁻³` **and** `max\|γ_ij − ⟨γ_ij⟩_face\| / ⟨γ_xx⟩_face ≤ 10⁻³`. Winners still re-run at 1.5×L, matched dx, `\|ΔE⁻_proper\| ≤ 10%`. |
| **F3** | **per body** | Resolution ladder run on each body separately, `Ns → Ns+16`, `\|ΔE⁻_proper\| ≤ 10%` per body. Support counts (`neck_cells`, `wall_cells`) must grow `∝ Ns³`. **Plus the amp-ladder (new):** `amp ∈ {9, 50, 200}` at fixed shape, each convergent over `Ns 33 → 49`. See §6.3 arm C. |
| **F4** | unchanged, mandatory | QI report per curve point at `τ = Δ/(vc)` **and** `τ̃ = Δ̃/(vc)`, per `docs/qi-analysis.md`. Expected `~10⁷⁰`. **A metre-scale compliance report is an F3-firewall bug, not a discovery.** Additionally report `F(λ)` so the `∝ λ²` trend of §2.5 is on the record. |
| **F5** | unchanged | Sub-cell offset averaging whenever the paired margin is < 3× the alignment-noise band at that `Ns`. Contingent budget line (§5.3). |
| **F6** | unchanged | Payload-collapse guard: `V_min` in proper m³ **and** ≥ 27 coordinate cells, all constraint quantities measured from the grid. Applies to the **neck body** (the payload lives there). |
| **F7** | unchanged, hard precondition | Design §5-F7 additivity, at design §4.4's overlap-feasible ratio ("neck at 11·dx inside a `Ns = 65` uniform grid"): uniform total = `E_neck + E_wall` within F3 tolerance. **P2 curve points are invalid until F7 passes.** |
| **F7′** | **new** | NEC-support containment, §3.3. |
| **F8** | unchanged | Champions re-run `Nt = 5`, static↔live `T00` consistency. Required before any Tier-B claim (§2.2 statics rider). |

---

## 5. Compute estimate

### 5.1 Per-eval cost basis (all traceable, all `[est]` where marked)

Numbers of record:

* `docs/s1-vdb-design.md` §4.5: **~6 s/eval at Ns = 25** measured, bare WF, EC
  observers dominant; `~Ns³` scaling ⇒ Ns 33 ≈ **14–20 s**, Ns 49 ≈ 45–70 s,
  Ns 65 ≈ 2–3 min, Ns 81 ≈ 4–6 min.
* `.claude/TASK_QUEUE.md` Task S1-B (Q-29, frozen 2026-08-26): planning number of
  record **2–3.5 min/eval wall** at the Ns = 33 S1-template class (= measured
  1.5–2.5 min S1-A eval × ~2.3 S1-template cost). Self-consistent with the frozen
  B3 line: 420 evals × 2–3.5 min = 14–24.5 h ≈ the booked "14–24 h".

Decomposing per-eval wall as `T_eval = T_over + T_solve` (container/Octave spawn,
WF init, EC observer sampling and JSON marshalling vs. the solve itself), with
`T_solve(33) ≈ 14–20 s × 2.3 = 32–46 s` `[est]`:

```
T_over  ≈  88–164 s   =  65–78 % of an eval        [est, by difference]
```

**Overhead dominates.** That single fact sets the ×-factor.

### 5.2 Cost of one split-shell CMA-ES pass

| Arm | Bodies per eval | Per-eval wall | × vs uniform |
|---|---|---|---|
| Uniform reference (P1, `vdb_pocket`, Ns 33) | 1 | **2.0–3.5 min** | ×1.00 |
| **Split pocket arm, v1** (two driver invocations — minimal code change) | 2 | `2 × (2.0–3.5)` + ~10% orchestration = **4.4–7.7 min** | **×2.2** |
| Split pocket arm, v2 (both bodies in ONE Octave process) | 2 | `T_over + 2·T_solve` = **2.5–4.3 min** | ×1.25 |
| **Paired `amp = 0` baseline arm** | 1 (wall only) | **2.0–3.5 min** | **×1.00** |

Two findings, both against the brief's expectation:

1. **The per-eval factor is ×2.2, at the LOW end of the brief's "expect ×2–3",
   and the upper end is not reachable.** The brief attributes the cost to
   "geometry overhead"; the actual driver is simply *two solves instead of one*.
   Crucially, **each shell body needs the same cell count as the uniform grid,
   not more** — the resolution gain in §4.4 comes from shrinking the *box*, not
   from adding cells. There is no `Ns³` penalty to pay. (v2 fusing the two
   bodies into one Octave process would bring it to ×1.25; it is recorded as an
   available optimization and is **not** assumed in the budget below.)
2. **The paired baseline arm costs ×1.0, not ×2.2** — at `amp = 0`, `B ≡ 1`
   makes the neck body exactly Minkowski, `E_neck ≡ 0` (F1′). The baseline needs
   the wall body only, and the neck body is run **twice, not 60 times**, as an
   F1′ null pin.

Consequently the **pass-level** factor is well below the per-eval factor:

```
Uniform equivalent pass : 120 evals × 2.0–3.5 min = 4.0–7.0 h  (+ ~1.2–1.8 h gates)
Split-shell pass        : 60 × 4.4–7.7 min = 4.4–7.7 h
                        + 60 × 2.0–3.5 min = 2.0–3.5 h   ⇒ 6.4–11.2 h
                                                    pass-level  ×1.5–1.7
```

### 5.3 Pilot budget (eval count × cost)

Pilot = **one** demand-curve point at the S1-B reference spec `V_min = 100 m³`,
`v = 0.1` (design §4.3's P1 pilot spec, so the comparison is paired against a
B3 point that already exists).

| Line | Runs | Wall |
|---|---|---|
| Arm A — split pocket CMA-ES (60 evals, pop 8, seeded) | 60 | 4.4–7.7 h |
| Arm B — paired `amp = 0` baseline, wall body only (60 evals) | 60 | 2.0–3.5 h |
| F1′ neck-body null pin (`amp = 0` ⇒ `\|E\|` ≤ round-off) | 2 | 0.1–0.2 h |
| F2′ winner re-run at 1.5×L, matched dx, per body | 2 | 0.1–0.2 h |
| F3 resolution ladder, `Ns 49/65`, per body | 4 | 0.3–0.5 h |
| F3 amp-ladder, `amp ∈ {9,50,200}` × 2 rungs | 6 | 0.4–0.7 h |
| **F7 + F7′** split-vs-uniform at `Ns = 65`, 3 configurations | 6 | 0.5–0.9 h |
| F8 `Nt = 5` champion, per body | 2 | 0.2–0.3 h |
| P3 λ-ladder (`λ ∈ {1,2,4}`, per body) | 4 | 0.3–0.5 h |
| F4 QI report, chart, λ-arithmetic | 0 (CPU) | — |
| **TOTAL** | **146 solver runs** | **8.3–14.5 h** |
| *contingent* F5 sub-cell offset averaging (only if margin < 3× noise) | +8 | +0.6–1.0 h |

**Budget of record: ~146 solver runs, 8–15 container-hours.**
**Hard cap: 18 container-hours**, in **≤ 3 daily slices of ≤ 9 h** (Q-27
precedent, Q-29 slicing rule), resumable per phase, one-container rule enforced
via the existing pidfile mechanism. **At the cap the pilot aborts and reports
what it has** — an over-cap run is not a result.

Cross-check against B3: the pilot is **~1/3 of B3's 420-eval / 14–24 h block**,
which is the intended size for a contingency pilot — decisive on one point, not
a second campaign.

---

## 6. Contingency pre-registration

### 6.1 Trigger rule

> **X = 0.1 orders.**
> Let `lever_orders(p) ≡ log₁₀( |E⁻_proper, baseline(p)| / |E⁻_proper, pocket(p)| )`
> for each B3 curve point `p` — the paired, same-grid, same-budget, same-seed
> quantity of design §3.4 — restricted to points that **pass F2, F3 and F6**
> (Q-29's S1-B gate; an ungated point is not a measurement).
>
> **IF `max_p lever_orders(p) ≤ 0.1` over all B3 points**
> (`V_min ∈ {30, 100, 300, 1000}` at `v = 0.1`, plus the `v ∈ {0.05, 0.2}`
> re-search points) **THEN execute the split-shell pilot on 2026-09-06.**

**Justification.** X is taken from the Q-47 queue entry's own falsifier
(`.claude/TASK_QUEUE.md` L502), not invented, and it is the right number for
four independent reasons. (i) It is *one order below* the ≥ 0.3-order arm that
same falsifier uses to close the protocol as second-order, so the two arms
cannot both fire. (ii) 0.1 orders is a 26% reduction — the same size as the
paired-margin noise this pipeline is known to carry (S1-A campaign-1 graded
0.28–0.32-order lever responses as BOUNDED; design §5-F5 exists precisely
because paired margins near this scale need offset averaging before they are
believed), so `≤ 0.1` means *the uniform grid measured nothing distinguishable
from zero*. (iii) It is 1 order below the pilot's own ≥ 1.0-order escalation
bar, so the trigger and the falsifier do not overlap. (iv) Most importantly,
design §4.3 **pre-registers the `amp_v → 0` collapse** as the expected P1/B3
outcome at metre necks ("the optimizer should drive `amp_v → 0`"), i.e.
`lever_orders ≈ 0` is the *predicted* B3 result. **The trigger is expected to
fire, and firing means "the uniform grid cannot see the mechanism", NOT "the VdB
mechanism failed."** Confusing those two would be the single most likely
misreading of B3 and is pre-empted here.

### 6.2 Trigger-adjacent rulings (so nothing is decided post hoc)

* **Ambiguous band `0.1 < lever ≤ 0.3`** — undefined in the queue entry. **Ruling:
  HOLD.** Do not dispatch on 2026-09-06; re-decide at S1-D (2026-09-12) using
  design §3.4's tie-breaker: if the demand curve shows the pre-registered
  **slope break** (`V^{2/3} → flat`), dispatch; if the curve is a clean
  `V^{1/3}` (scale closure = explicitly a non-result per §3.4), close as
  second-order.
* **`lever ≥ 0.3` from an `amp_v > 0` winner at metre scale** — design §4.3 says
  to treat this as a **probable aliasing exploit (F3)** before believing it. The
  "close as second-order" arm therefore **does not fire** until that point's F3
  per-support gates (neck-support and wall-support `ΔE⁻` each ≤ 10%) clear it.
  An unclear point defaults to HOLD, not to close.
* **B3 does not complete, or completes with < 2 F2/F3/F6-passing points** — the
  trigger is undefined; **HOLD**, and re-decide when B4 lands (2026-09-05,
  buffer 09-09).
* **One-container rule** — the pilot cannot start while any S1-B slice or
  pidfile is live. If S1-B overruns into its buffer, the pilot slips to the first
  free window after S1-B reports (≤ 2026-09-09; the Q-29 2×-overrun path lands
  ~09-16). The date is a *queue* date, not a promise.

### 6.3 Pilot outcome arms (pre-registered, exhaustive)

| Arm | Condition | Action |
|---|---|---|
| **A — ESCALATE** | `lever_orders ≥ 1.0` on the pinned-`Δ` convention (§2.5b), **all** of F1′/F2′/F3/F4/F6/F7/F7′/F8 and the P3 λ-ladder passing | Escalate to the **full P2/P3 battery** (§6.4). Notify Filip same day — this would be the first ≥ 1-order demand-side movement in the project. **Not** a claim of NEC or QI compliance. |
| **B — MEASURED, SECOND-ORDER** | `0.3 ≤ lever < 1.0`, gates pass | Record the split-shell branch as a measured curve on the S1-D chart; do **not** launch the full battery; fold into M-04 (09-30). |
| **C — INCONCLUSIVE BY RESOLUTION** | the amp-ladder (§4-F3) fails above some `A_max`, so the honest ceiling `0.5·log₁₀(1+A_max)` is below 1.0 | Report the ceiling explicitly; the ≥ 1-order bar **was not testable**. Do **not** escalate, do **not** close. Names the next grid requirement. |
| **D — WALL-DOMINATED** | F7 passes but F7′(i) fails: `r_NEC` sits at the outer wall | The lever, whatever its size, is **not a pocket lever**. Report as a wall-geometry result; the VdB branch is closed on this evidence. |
| **E — BUG** | `lever ≥ 1.0` **with F7 failing**; or any QI/NEC *compliance* report; or a lever growing without bound as `λ → 0` at fixed `V_min` and pinned floors | **F3 firewall: bug, not discovery.** Additivity is exact in the continuum; an F7 fail alongside a large lever means the split is leaking. Fix before any claim leaves the repo. |

### 6.4 Escalation content (arm A) — the full P2/P3 battery

1. All four `V_min` points `{30, 100, 300, 1000}` × paired baselines, split-shell.
2. The P3 λ-ladder pushed to the largest `ρ_λ` that keeps both bodies F3-convergent.
3. F7 re-verified at a second overlap-feasible ratio (design §5-F7 requires
   re-verification per family-code change).
4. F8 on all champions; F4 QI report per point, including the `F(λ) ∝ λ²` trend.
5. The §2.4 **VdB reconciliation**: resolve `(1+amp)^{1/2}` vs VdB's quoted
   ~32 orders, or state the discrepancy as an open defect of the parameterization.
6. S1-D crossing chart redrawn with the split-shell branch as a **separate,
   clearly-labelled Tier-B curve** (§2.2), never merged into the Tier-A curve.

### 6.5 Success gate (matches the uniform-grid battery)

A split-shell curve point is a RESULT iff:

* **P1 tier** — design §4.3 / §5 F1, F4, F5, F6, F8 pass, with **F1′** added and
  **F2 replaced by F2′** (§4);
* **P2 tier** — design §4.4 / §5 **F7** passes at the overlap-feasible ratio
  (`Ns = 65`, neck at 11·dx), **plus F7′** (§3.3);
* **P3 tier** — the λ-ladder of §2.3: `Ê/λ` invariant to ≤ 5% over ≥ 2 rungs per
  body;
* **F3** passes **per body**, plus the amp-ladder;
* the lever is quoted in **both** `Δ`-conventions of §2.5, with only the pinned
  convention compared to B3;
* the claim is filed at the correct tier of §2.2, with the statics rider.

### 6.6 Dispatch

**Queued for 2026-09-06**, conditional on §6.1 firing on S1-B B3/B4 data.
**Not executed now.** Prerequisites before dispatch, all CPU-only:
(a) the §3.4 logger fixes (2 lines Python — *ideally before B3 on 08-29*;
~2 lines Octave per template); (b) `vdb_neck_shell` / `vdb_wall_shell`
registered per §1.2 with fast tests; (c) F2′ implemented in `_S1_TEMPLATE`;
(d) F1′ null pin green.

---

## 7. Firewall

* **F3** — every gate here is one-directional: a QI-*compliant* or NEC-*clean*
  macroscopic result is a bug (§4-F4, §6.3 arm E). The split-shell protocol
  reduces a demand that stays negative; it does not remove a violation
  (Santiago, Schuster & Visser 2021, cited in design §6).
* **F4** — no timeline of any kind is stated or implied. "2026-09-06" is a queue
  slot for a ≤ 18-container-hour pilot, contingent on data that does not exist yet.
* **F2** — this is metric geometry, not propulsion. Subluminal soliton work only
  (`v = 0.1c`); no FTL claim appears anywhere in this protocol.
* **F1** — no energy is extracted from anything. `E⁻` here is a *requirement*
  being minimized, not a supply.

## 8. What this document does NOT claim

1. That the split-shell pilot will beat 0.1 orders. Central pre-registered
   expectation is **0.3–0.7 orders** (§2.4) — Tier B, arm B.
2. That any `ρ_λ` is buildable, or that VdB's `α ~ 10¹⁷` is reachable (§2.2 C).
3. That the ~30-order portal gap or the ~15-order ship gap moves. Even arm A
   (≥ 1 order) leaves both essentially where they are.
4. Any solver number. **There are none in this document.** The only measured
   inputs are the frozen per-eval timings of design §4.5 and Q-29; everything
   downstream of them is marked `[est]`.
