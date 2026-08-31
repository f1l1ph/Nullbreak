---
tags: [theorist, roadmap, lever, t1, t2, m04, vc, bound, synthesis, p1, p2, p3, p8]
type: agent-report
date: 2026-08-31
status: complete
task: VC command 2026-08-31T05:01Z (Q-92, deadline 2026-09-05 EOD Zulu) — next-lever
      synthesis: one section per candidate axis P1–P8, BOUNDED/OPEN verdict + ceiling
      source; if OPEN give cost / timeline / falsifier, if BOUNDED give the proof cite
      and the closing theorem in one sentence.
inputs: theorist/2026-08-26-lever-roadmap.md (§0, §1-2, §7.1, §7.4, §9, §10, §11.2) ·
        decisions/2026-08-30-next-lever-plan.md · decisions/2026-08-30-q82-hyperbolic-axis-closed.md ·
        STATE.md digests Q-90 / Q-89 / finite-T / Q-87 / Q-86 / Q-85 / Q-82 ·
        theorist/: 2026-08-29-p1-test1-tmuv, 2026-09-10-p1-test2-demand-ceiling,
        2026-08-29-p2-dparam-integrated, 2026-08-29-p2-subnm-floor, 2026-08-30-q80-feibelman,
        2026-08-30-q81-lanthanide-palette, 2026-08-30-q82-hyperbolic-casimir,
        2026-08-31-engineered-multilayer, 2026-08-31-finite-t-floor, 2026-08-30-q78-3d-topology,
        2026-09-15-q66-interdigitated-casimir, 2026-08-29-strained-ir-heterofilm,
        2026-08-29-q62-fm-proximity-hypothesis, 2026-08-29-q68-cryogenic-ir,
        2026-08-29-q69-2d-coating, 2026-08-29-q70-oxide-passivation, 2026-09-10-p3-qei-watch ·
        coordinator/2026-08-31-p3-watch-baseline-upgrade, coordinator/2026-08-29-s1b-success-thresholds ·
        physicist/2026-08-30-q86-m03-gate-check · docs/p3-literature-watch-protocol.md §6.2
compute: CPU-only, no Docker, no solver run. Synthesis of the frozen record only.
---

# Next-lever synthesis — P1…P8, bounded or open, 2026-08-31

## §0 What this document is, and the two corrections it carries

Every candidate axis, named, with a **BOUNDED** or **OPEN** verdict, the source
of its ceiling, and — where open — cost, timeline and falsifier. No number here
is new; each is read from a committed file cited beside it.

**Correction 1 — the gap is 12.6356, not 2.36.** The certified physics floor
sits **12.6356 orders below** the 700 kg/m³ ship anchor; that IS the remaining
gap. The ~2.4–2.6 orders sometimes quoted are what has already been *banked*
moving from the buildable stack (**15.24**) to the floor
(`decisions/2026-08-30-next-lever-plan.md` §0). Two riders travel with it: the
floor is **not buildable** (roadmap §1.2 caveat 2), and the same stack's
iridium rest-mass exceeds the negative Casimir density by **13.8 orders**
(roadmap §1.2 caveat 1) — this is a component, not a net.

**Correction 2 — P1 and P2 are spent, not planned.** The dispatch brief
described the demand-side audit and the reflection-plane metrology as future
work; the frozen record says both were executed and both returned. They are
reported below as **done, with verdicts**.

Numbering follows roadmap **§9** (§0's table orders the same eight differently;
§9 wins here). This synthesis is **subordinate to**
`decisions/2026-08-30-next-lever-plan.md` — the next unit of work is not a lever
but the bound, M-04 closed on branch 2 — and nothing found while writing it
conflicts with that decision or with STATE.md.

---

## §1 P1 — Demand-side alignment (T2 sampling + full T_μν)

**(i) Axis.** Audit what the metric *demands* — the full stress tensor, not just
|ρ| — and whether any T2 family can be brought within reach of supply. Roadmap
§9 ranked this the single priority and the only axis with orders-scale room.

**(ii) Verdict: BOUNDED (spent, both tests fired negative); one OPEN sliver
remains, closing 2026-09-12.**

Ceiling source — two executed tests:

* **Test 1 (Q-76)**, `theorist/2026-08-29-p1-test1-tmuv.md` §verdict. The two
  stress tensors are *not* orthogonal — best-case alignment **cos = 0.90** — but
  the match is capped by **three structural obstructions no Casimir engineering
  removes**: the vacuum-gap stress is exactly **traceless** while the wall needs
  T^μ_μ = 2ρ_wall ≠ 0; the wall needs tension tangentially and compression
  normally, the **opposite sign pattern** to a plate gap; and static Casimir has
  **T^{0i} ≡ 0** while the wall's momentum density peaks at **34× its peak
  energy density**. Residual after the best possible subtraction: **44–55 %** of
  ‖T_warp‖ (idealised wall), **86–92 %** (realistic), itself NEC-violating in
  every case.
* **Test 2 (Q-77)**, `theorist/2026-09-10-p1-test2-demand-ceiling.md` §verdict.
  Every metric family with data on disk sits **70.4–75.8 orders above its own
  Ford–Roman ceiling at its own τ** (bar ≥30) and **32.0–34.3 orders above the
  N8 supply floor** (bar ≥15). Nearest miss: 40.4 orders of ceiling margin,
  17.0 orders of supply margin. The roadmap §9 falsifier — "a T2 family whose
  demand lands within ~12 orders of the supply floor" — **did not fire.**

**(iii) Open sliver — cost, timeline, falsifier.**

* *What is open:* one unrun candidate, the S1-B `vdb_pocket` demand curve.
* *Cost:* container time already allocated under the Q-29 frozen schedule, no
  incremental cash; the analysis afterwards is CPU-only.
* *Timeline:* container work complete **2026-09-05** (buffer 09-09, 2× overrun
  backstop 09-16); charted on the S1-D crossing chart (Q-37) **2026-09-12**,
  which is also S1-B's pre-registered kill date
  (`decisions/2026-08-30-next-lever-plan.md` §3). If the container is
  incomplete, the answer is delivered on data in hand and labelled as such; the
  date does not move.
* *Falsifier:* a family whose demand lands **within ~12 orders of the supply
  floor at its own sampling time** re-opens P1 as a supply-side lever
  (roadmap §9). S1-B's own pre-registration
  (`coordinator/2026-08-29-s1b-success-thresholds.md` §0) caps the paired
  lever at **L ≤ 0.25 orders** and rates prob(demand-to-supply < 12.6) ≈ **0**.
* *Honest expectation:* zero orders of supply. P1 bought the answer to whether
  T1's product is the right *quantity*: right in magnitude bookkeeping, **wrong
  in shape** by three independent obstructions.

**Closing theorem (one sentence).** A static Casimir gap supplies a traceless,
momentum-free, normally-compressive stress tensor, while an Alcubierre-class
wall demands a trace-carrying, momentum-dominated, tangentially-tensile one —
so even at perfect magnitude the alignment residual cannot fall below ~44 %,
and no family on disk is within 32 orders of the magnitude anyway.

---

## §2 P2 — Reflection-plane metrology + the sub-0.7 nm bracket

**(i) Axis.** Retire the material-blind ±0.1 nm/surface reflection-plane proxy
that dominated the floor's error bar; separately, push the gap below 0.7 nm.

**(ii) Verdict: BOUNDED and ADVERSE on the metrology leg; the sub-nm leg is
OPEN-but-uncertified and carries a negative-sign risk.**

Ceiling source — `theorist/2026-08-29-p2-dparam-integrated.md` §0:

* The rigid ±0.1 nm proxy is replaced by material-aware **d-parameters**; the
  band **narrows ×2.17** to **±0.1411 orders** half-width (0.2823 full width;
  the proxy it replaces was 0.6129).
* Central **12.6356** unmoved in the band convention, **+0.079 DEEPER** in the
  signed one; **all four screened, material-informed models put the floor
  0.079–0.140 orders deeper**, and the record's plane already sits on the
  *lower bound* of the d-parameter family. Buildable **15.2407** untouched.
  **This bought error bar, not headroom, and the sign came back against us.**

**The brief's proposed continuation does not exist.** Q-80 ("tighten the
±0.1411 via Feibelman d-parameters for Ir") was **REFUSED**
(`theorist/2026-08-30-q80-feibelman.md`): its anchor citation
("C.J. Feibelman, PRB 3, 220 (1971)") **is fabricated** — the formalism is
P. J. Feibelman, *Prog. Surf. Sci.* **12**, 287 (1982); **no d-parameters exist
for Ir or any 5d transition metal**; the ±0.1411 band *is already the
post-Feibelman-formalism band*; and its "ξ_c ≈ 140 eV" premise contradicts the
frozen band weighting (1–35 eV carries 83.00 %, median ξ = **7.58 eV**).

**(iii) The two remainders, priced honestly.**

*Remainder A — RIG-P2 (TD-DFT d⊥(iξ) for Ir). **OPEN, but not a lever.***
* *Cost:* none of record — an off-box TD-DFT rig with explicit 5d electrons,
  not CPU-only on this hardware, no committed hour/cash estimate on file
  (`STATE.md` L136); the cheap partial upgrade named there is the Optica
  figshare numeric d-parameter dataset, currently 403 from this host.
* *Timeline:* unscheduled; nothing in the 09-05 / 09-12 / 09-30 chain needs it.
* *Falsifier:* a computed Ir d⊥(iξ) putting the floor **outside** ±0.1411 —
  and note the direction: every model so far moves it *deeper*, so the
  realistic outcome is a tighter bar around a slightly worse number.
* **An error-bar job, not headroom. Do not fund it as a lever.**

*Remainder B — sub-0.7 nm gap bracket. **OPEN, uncertified, sign risk.***
* *Upside of record:* **+0.4 orders [calc], uncertified**, against a **−46 %
  image-force risk** (roadmap §11.2).
* *Why uncertified:* `theorist/2026-08-29-p2-subnm-floor.md` §0 — the 0.7 nm
  floor is **granularity-limited, not adhesion-limited**; every sub-0.7 row is
  a **conditional ceiling** ("nothing on the extended axis is achievable");
  u\*(0.7 nm) = **1.4559003e7 J/m³ = 12.636 orders, dev 0.00e+00**; and the
  volumetric exponent has an interior minimum p_u,min = **1.504 at
  s = 0.469 nm** that is **100 % tunneling drag** — the sub-nm gain is being
  eaten as you approach it.
* *Cost / timeline:* a fab programme (M-06/M-07), not a calculation; no
  schedule of record.
* *Falsifier:* a sub-5-nm **measurement** (not calculation) of the Casimir
  force at metal surfaces, or a demonstration that Ir survives below two atomic
  diameters without jump-to-contact.

**Not headroom — listed to prevent double-counting: M-03.** The corrected 3-D
SCUFF certification of the floor geometry runs **2026-09-06 → 09-15**
(`physicist/2026-08-30-q86-m03-gate-check.md`, `--set v4`; the runner
self-refuses before 09-06). It **certifies** the floor in 3-D BEM; it cannot
raise it.

**Closing theorem (one sentence).** Charging the reflection plane from
iridium's own optical response instead of a rigid displacement halves the
systematic band to ±0.1411 orders and moves every material-informed central
value **deeper** by 0.079–0.140, so P2 is a completed, one-sided debit, and the
only physics left below it (sub-0.7 nm) is a conditional ceiling, not an
achievable gap.

---

## §3 P3 — Standing literature watch (incl. materials beyond Ir)

**(i) Axis.** ~1 h/month episodic scan of four areas that could re-open a closed
verdict from outside; carries the "materials beyond Ir" question, which roadmap
§0 closed as a lever and kept as a watch.

**(ii) Verdict: OPEN — standing, cheap, running. Zero reopens to date.**

Ceiling source: the axis is not bounded by a theorem, it is bounded by
*surveillance*. Protocol frozen at `docs/p3-literature-watch-protocol.md` +
`scripts/p3_watch_arxiv.py` (Q-73). Two scans since:

* **Q-87**, `theorist/2026-09-10-p3-qei-watch.md`: window 2023-01-01→2026-08-30,
  32 annotated entries, **0 REOPENS LEVER**, 2 measurement-input (demand side),
  area-(c) carry-forward empty. One near-miss ruled CLOSED with a note:
  **Fewster & Thompson, CQG 40, 175008 (2023)** — stationary non-inertial
  worldlines add λ⁻² and λ⁰ terms, so the long-τ bound plateaus at
  11ħa⁴/(480π²c⁷); sustaining u\* that way needs a = **6.0e25 m/s²**
  (c²/a = 1.50 nm — the same nanometre as the static floor).
* **Q-89**, `coordinator/2026-08-31-p3-watch-baseline-upgrade.md`: baseline
  `--newest` 5 → 12; **0 reopens**; 1 new control-only id; 16 CLOSED / 1
  measurement input among the 17 newly visible. Areas (a)/(b)/(d) re-take at 12
  on the 09-25 run.

Materials leg, measured and negative: **Q-81**
(`theorist/2026-08-30-q81-lanthanide-palette.md` §0) screened **all eight**
lanthanide metals with machine-readable primary optical data — best **Tm at
0.583× Ir** (5 nm), **0.555×** at the floor; the kill-bound envelope (every
candidate granted its whole f-sum residual as a 1 eV delta oscillator) still
loses everywhere, max **0.970×**. Closed by a bound, kept under watch.

**(iii) Cost, timeline, falsifiers.**
* *Cost:* ~1 h/month, CPU-only, no container, no cash.
* *Timeline:* standing. **Next run 2026-09-25** (Q-25M cadence), which also
  re-takes the (a)/(b)/(d) baselines at `--newest 12`.
* *Falsifiers — the four the protocol owns*
  (`docs/p3-literature-watch-protocol.md` §6.2):

| area | REOPENS-LEVER trigger |
|---|---|
| (a) Ir optical data | measured ε(iξ) of any material exceeding Ir's above 100 eV → re-price the floor; a candidate that cannot clear ~24× Ir electron density is CLOSED on sight |
| (b) thin film / small gap | measured ε(ω) or ε(iξ) of a metal film ≤2.5 nm, especially above 6.6 eV (every dataset on record stops at ≤6.6 eV and ≥1.6 nm); escalate if it moves the film systematic **>0.3 orders**; also any sub-5-nm Casimir *measurement* |
| (c) QEI | a bound on T₀₀ smeared on a **timelike worldline in 4D** with τ-power **< 4** (or a proof none exists) → re-opens the whole dynamic class; escalate to Filip same day |
| (d) warp / soliton | a T2 family within **~12 orders** of the supply floor at its own τ, graded on the ladder of record |

**No closing theorem — deliberately left open.** It is the cheapest insurance
the project has, and the only mechanism by which any BOUNDED verdict here can
be overturned from outside.

---

## §4 P4 — Driven / dynamic Casimir (DCE, Floquet, modulated boundaries)

**(i) Axis.** Modulate the boundary in time; harvest the dynamic Casimir effect.

**(ii) Verdict: BOUNDED — closed, and the sign is strongly against us.**

Ceiling source: roadmap **§2** (the load-bearing arithmetic) and §9 P4, with
N5 §4.2 (600–2400× weaker than static) and N6 §0 (t_hold ~1e-18 s at nm gaps).
The governing inequality is Ford–Roman, 4-D massless scalar, Lorentzian
sampling:
`ρ_sampled(τ) ≥ −3ħ/(32π²c³τ⁴) = −A/τ⁴`, **A = 3.718e-62 J·s⁴/m³** (STATE
carries 3.717796e-62). Three consequences:

* Holding ρ = −700 kg/m³ is QI-legal for **τ ≤ 4.93e-21 s** (cτ = 1.48 pm).
* At a transport-relevant τ = 1 m/c = 3.34e-9 s the QI-legal density is
  **3.00e-28 J/m³ → 47.3 orders below target**.
* The **static** slab already sits at the QI scale for its own light-crossing
  time (PEC at 0.7 nm: 1.80e9 J/m³ vs QI ceiling 1.25e9 J/m³ = **×1.44**).

So the static programme is not dodging the QI — it is pressed against it.
Against the static configuration's 12.6, going dynamic is a **penalty of
−34.7 orders**. Quantum interest (Ford & Roman, PRD 60, 104018 (1999)) forbids
netting a pulsed scheme out over a cycle. Verified un-fired twice since by the
P3 (c) scans (§3).

**Closing theorem (one sentence).** Because the Ford–Roman bound falls as τ⁻⁴
and the static Casimir slab already saturates it at its own light-crossing
time, any modulation that extends the hold to a transport-relevant duration
loses ~34.7 orders, so dynamics is a debit and not a lever.

---

## §5 P5 — Metamaterial / structured stacks (vertical, lateral, μ≠1, N-body)

**(i) Axis.** Beat bulk by structuring — multilayers, HMMs, gratings,
interlocking 3-D topologies, magnetic response.

**(ii) Verdict: BOUNDED — closed twice over, once by a class-level bound and
once by exhaustive enumeration.**

Ceiling source, in order of strength:

* **Q-82 admittance/Riccati lemma**,
  `theorist/2026-08-30-q82-hyperbolic-casimir.md` **§4** +
  `decisions/2026-08-30-q82-hyperbolic-axis-closed.md`. Hyperbolicity does not
  exist on the imaginary axis: every passive ε(iξ) is Herglotz (real, ≥1,
  monotone decreasing). Anisotropy enters through
  Y_TM = √(ε_o ε_e)/√(ε_e ξ²/c² + k²), increasing in **both** components, so at
  a fixed component ceiling the admittance is maximised when the material is
  **isotropic** — anisotropy is a strict loss. The multilayer surface
  admittance then obeys a Riccati/transmission-line recursion that always
  returns a value between the two it combines, hence **|E_stack| ≤ |E| of the
  pointwise-best constituent**, retardation included. **Supremum over the entire
  in-scope design space: +0.00014 orders at 5 nm, +0.00004 at 0.7 nm — gate was
  0.5, missed by ×3600.** Class-level for **ALL flat 1-D structuring** of the
  gap-facing surface; Q-51/Q-52/Q-70 are special cases.
* **Q-90 enumeration**, `theorist/2026-08-31-engineered-multilayer.md`. 1440
  periodic 3/4/5-layer A/B stacks × 2 gaps = **2880 evaluations, zero positive
  rows**, measured maximum *under* Q-82's supremum as the bound requires; best
  anywhere −6.6e-6 orders at 0.7 nm. Mechanism: admixing any lower-ε layer can
  only lower ε_eff(iξ) at every ξ in the 1–35 eV band (Herglotz), so
  "synthesise a higher ω_p by mixing" has no imaginary-axis realisation.
* **Lateral structuring**, bounded separately and now measured:
  **Q-66 = −0.146 orders** (`theorist/2026-09-15-q66-interdigitated-casimir.md`)
  — this was the *only formal void* roadmap §9 left open, and it came back
  negative; **Q-78** (`theorist/2026-08-30-q78-3d-topology.md`) prices eight
  plane-unseparable 3-D designs and finds **no design beats +0.1 orders**,
  recovering a topology-free volumetric ceiling for the class.
* Prior legs: T1-28 (supremum = bulk), the 2026-08-05 lateral closure,
  2026-08-03 μ≠1 (constituents, not effective medium), N4 §2 grouping.
* Adjacent negatives on the same "structure or treat the surface" theme, all
  from `decisions/2026-08-30-next-lever-plan.md` §1 against a pre-registered
  +0.05-order gate: **Q-62 −0.131**, **Q-64 superconductors (null)**, **Q-69
  +0.0002…+0.0063**, **Q-70 −0.49…−1.19** (model-free ceiling −0.28 even for a
  coat of iridium itself), **Q-75 strain supremum +0.0362**. Largest positive
  number in the whole set: **+0.0063 orders.**

**Closing theorem (one sentence).** The Lifshitz surface admittance of any
layered stack is squeezed by a Riccati recursion between its best and worst
constituent, so no flat 1-D structuring can exceed the pointwise-best material
(supremum +0.00014 orders), and the lateral/3-D complement is measured negative
(−0.146) or capped below +0.1.

---

## §6 P6 — Nonlocal / resonant / many-body response

**(i) Axis.** Spatial dispersion, surface-plasmon resonances, N-body correlations.

**(ii) Verdict: BOUNDED — and the sign is against us.**

Ceiling source: roadmap §9 P6 — N3 (recession ⇒ penalty, and the penalty
*shrinks* with realistic ε), the G-CA theorem (Kenneth–Klich Lemma B.1 +
Weyl monotonicity), N4 §3 (screening-type; the helpful term is **≤0.11 %**).
Roadmap §0 prices the whole axis at **≤0: nonlocality is a −0.4…−2.6 %
penalty** [N3/N8]. It is already inside the floor of record, not outside it.

**Closing theorem (one sentence).** Nonlocality displaces the effective mirror
surface *outward* (into the gap) and therefore weakens the Casimir energy
monotonically, so the axis contributes a bounded penalty of −0.4…−2.6 %, never
headroom.

---

## §7 P7 — Vacuum-engineered states (squeezed, prepared, gain, thermal)

**(i) Axis.** Prepare the field in a non-vacuum state — squeezed, thermal,
gain-dressed — to deepen the negative energy.

**(ii) Verdict: BOUNDED — closed by theorem, upside exactly 0.**

Ceiling source: roadmap §9 P7 — **N5 Theorem T1** (any state, static) and
**N5 Theorem T2**, upgraded to *global* optimality by the covariance corollary
§6.1; thermal population suppressed by e^(−760); gain media are not a ground
state and hit the **F1 wall** directly.

Independent temperature confirmation since:
`theorist/2026-08-31-finite-t-floor.md` derives γ(T) from published Ir
transport data and brackets the floor from 4 K to 300 K at **≤0.0017 orders**
— 83× under the ±0.1411 systematic band. **Temperature is neither a lever nor
a threat**; cryogenics is cost-only (Q-68 reconfirmed, best arm **+0.0037**,
`theorist/2026-08-29-q68-cryogenic-ir.md`).

**Closing theorem (one sentence).** The static ground state already minimises
the energy over all field states at fixed boundaries (N5 T1/T2 + covariance
corollary), so state preparation cannot go below it, and the residual thermal
and damping channels are bounded at ≤0.0017 orders.

---

## §8 P8 — Exotic / unknown physics

**(i) Axis.** Whatever breaks an assumption the certified wall is a supremum
over: **static, T = 0, passive, local, μ = 1, linear**, palette-best Ir, gap
bounded below by granularity/adhesion.

**(ii) Verdict: OPEN, UNFINANCED.** No theorem closes it; no mechanism inhabits
it. Ceiling source: roadmap **§7.4**, the four named doors — anything closing
~12 orders must break exactly one of:
1. **Passivity** → gain media → not a ground state → **F1 wall**.
2. **Staticity** → dynamics → **QI wall, −34.7 orders** (§4 above).
3. **Linearity / locality of the medium** → no known material; the nonlocal
   channel we can compute has the **wrong sign** and is shrinking (§6 above).
4. **The demand side** → the only door with orders-scale room → and it has now
   been audited and returned 32.0–34.3 orders (§1 above).

The theorem-permitted ceiling above the floor is the **perfect-mirror limit at
the same gap: ×45.5 per area / ×71 volumetrically = ~1.85 orders** (roadmap
§7.1, §10), reachable only by a solid with **n_e ≳ 1.44e31 m⁻³ = 24× solid-state
electron density** — no such material is known or proposed. Even taken in full
it leaves ~10.7–12.2 orders with **no identified mechanism**.

**(iii) Cost, timeline, falsifier.**
* *Cost:* **zero — deliberately.** Recommended posture is the P3 standing watch
  (§3), not a workstream. Roadmap §7.4 states the prior: low single-digit
  percent on a supply-side mechanism worth ≥1 order from doors 1–3 within a
  year, and it would not be funded against.
* *Timeline:* none — a monitored residual, not a schedule item.
* *Falsifier:* a **named fifth door**, i.e. a mechanism closing ≥1 order without
  breaking passivity, staticity, locality or the demand-side ledger. Nobody has
  named one; failing that, the P3 (a)/(c)/(d) triggers are the operational
  falsifiers and the material bar is the 24× electron-density arithmetic.
* **F4 discipline:** an unidentified door is not a roadmap item and no date
  attaches to it. A roadmap that promises orders from an unidentified door is
  marketing, not physics.

---

## §9 Honest headroom

Orders are quoted **relative to the certified floor at 12.6356 orders below the
700 kg/m³ ship anchor**. Positive = would close part of the gap.

| axis | verdict | headroom (orders) | sign | source |
|---|---|---|---|---|
| **P1** demand-side | BOUNDED (sliver open to 09-12) | **0** on supply | none | Q-76 §verdict; Q-77 §verdict (32.0–34.3 above floor) |
| **P2** reflection plane | BOUNDED, adverse | **−0.079…−0.140** (band ±0.1411) | **negative** | p2-dparam-integrated §0 |
| **P2b** sub-0.7 nm | OPEN, uncertified | **+0.4 [calc]** | +, at −46 % risk | roadmap §11.2; p2-subnm-floor §0 |
| **P2c** RIG-P2 TD-DFT | OPEN, not a lever | **0** (error bar only) | none | q80-feibelman ruling; STATE L136 |
| **P3** literature watch | OPEN, standing | **0 to date** | none | Q-87, Q-89; Q-81 best 0.583×, kill-bound 0.970× |
| **P4** driven / dynamic | BOUNDED | **−34.7** at transport τ | **negative** | roadmap §2 |
| **P5** structured stacks | BOUNDED ×2 | **≤+0.00014** (flat); **−0.146** (lateral); ≤+0.1 (3-D) | ~0 / negative | Q-82 §4; Q-90; Q-66; Q-78 |
| **P6** nonlocal | BOUNDED | **−0.4…−2.6 %** | **negative** | roadmap §9 P6 (N3/N4 §3/N8) |
| **P7** vacuum states | BOUNDED | **0**; finite-T ≤0.0017 | none | N5 T1/T2 + §6.1; finite-t-floor |
| **P8** exotic | OPEN, UNFINANCED | **≤+1.85** theorem cap, **unidentified** | unknown | roadmap §7.1/§7.4/§10 |
| | **combined, honest** | **< 0.5 orders** | most likely ~0 | next-lever-plan §2 |

Adjacent screens (§5), same ledger, +0.05-order gate: Q-62 −0.131, Q-64 null,
Q-68 +0.0037, Q-69 +0.0002…+0.0063, Q-70 −0.49…−1.19, Q-75 +0.0362 sup —
largest positive number in the whole post-roadmap set: **+0.0063 orders**.

Reference invariants, untouched by this report: floor **12.6356** orders,
band **±0.1411**, buildable **15.24**, **u\* = 1.455974e7 J/m³** (300 K film),
Ford–Roman **A = 3.718e-62 J·s⁴/m³**.

---

## §10 Bottom line

Six of the eight axes are **BOUNDED**: five by a theorem or class-level bound
(P4 by Ford–Roman τ⁻⁴, P5 by the Q-82 admittance/Riccati lemma plus a
2880-point enumeration that never once exceeded it, P6 by the nonlocal-recession
sign, P7 by N5's global state-optimality, P1 by three structural stress-tensor
obstructions on top of a 32.0–34.3-order magnitude ledger) and P2 by a
measurement that came back **adverse**, narrowing the band ×2.17 to ±0.1411
while moving every material-informed central value 0.079–0.140 orders
**deeper**. Two remain **OPEN**: P3, the ~1 h/month literature watch, run twice
with **zero reopens**, next run 2026-09-25; and P8, the exotic residual, whose
four named doors are individually walled by F1, by −34.7 orders of Ford–Roman,
by a wrong-signed nonlocal channel and by an audited demand side, with a theorem
cap of only ~1.85 orders needing a solid at 24× electron density nobody has
proposed. Summed generously the whole remaining supply-side board is worth
**under 0.5 orders against a 12.6356-order gap**, most likely ~0 with a small
negative sign risk. That is why the standing decision does not name a next
lever: **the next unit of work is the bound itself** — M-04 on branch 2, with
the error bar, the falsifiers and the numbers of record attached, gated on
S1-B/S1-D (09-12) and the M-03 3-D certification (09-15). A publishable,
pre-registered negative result is the honest product of this track, and it is
worth writing.

**F1–F4 clean.** No energy extraction, no reactionless claim, no QI-violating
number asserted (the Ford–Roman bound is used only as a ceiling and as a CI
test), no date attached to a portal, and no "% of the way" anywhere in this
document. **12.6356 / ±0.1411 / 15.24 / u\* untouched.**

---

## Sources

Full path list is in the frontmatter `inputs`; every claim above carries its
own inline cite. Primary anchors: roadmap
`data/research/agent_reports/theorist/2026-08-26-lever-roadmap.md`
§0/§1-2/§7.1/§7.4/§9/§10/§11.2 · `decisions/2026-08-30-next-lever-plan.md` §0-§3 ·
`decisions/2026-08-30-q82-hyperbolic-axis-closed.md` · `STATE.md` (Q-90, Q-89,
finite-T, Q-87, Q-86, Q-85, Q-82 digests; L136 RIG-P2) ·
`docs/p3-literature-watch-protocol.md` §6.2 · `docs/qi-analysis.md` §3-4 ·
Ford & Roman PRD 51, 4277 (1995) and PRD 60, 104018 (1999) · Fewster &
Thompson CQG 40, 175008 (2023) · P. J. Feibelman, Prog. Surf. Sci. 12, 287 (1982).
