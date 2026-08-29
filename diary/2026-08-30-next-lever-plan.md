# 2026-08-30 — Next-lever decision memo (VC command 2026-08-29T19:39Z)

**Task**: Q-71 — the VC's Friday-EOB demand, in writing: *"what is your
next lever, and when do you have a yes-or-no answer on whether it closes
the gap?"* One page, three sections, one choice, one committed date.
No new physics run; this is a synthesis of the frozen record.

**Verdict: PROVE THE WALL.** Close M-04 (2026-09-30) on its second
branch — "an explicit proof the static wall holds" (roadmap §0). Branch
one ("≥1 candidate mechanism with ≥1 order of certified headroom") is
empirically dead. **S1-B is demoted from lever to last input
measurement**, runs to completion, keeps its pre-registered 2026-09-12
kill date. Yes-or-no date committed: **2026-09-12**. Memo at
`decisions/2026-08-30-next-lever-plan.md`, commit `ead3018`.

## The three answers

**(1) No supply-side lever ≥0.5 orders exists.** Roadmap §0 had already
priced every identified lever at ≤0.4, with metamaterials, nonlocality,
driven/dynamic schemes and vacuum-state preparation closed by theorem.
Seven hypotheses have run against the +0.05 gate since, and not one
passed: Q-51/Q-52 (2D metal, semiconductor), Q-62 (FM proximity,
**−0.131**), Q-64 (superconductors), Q-66 (interdigitated — the *only*
formal void roadmap §9 left open, now measured at **−0.146**), Q-68
(cryogenic ε, **+0.0037**), Q-69 (2D coating/doping,
**+0.0002…+0.0063**), Q-70 (oxide/nitride, **−0.49…−1.19**, model-free
Ir-coat ceiling −0.28). **The largest positive arm anywhere in that set
is +0.0063 orders** — two orders of magnitude under a 0.5 bar. Q-67
closed the opposite worry: the M-03 SCUFF miss was a ξ-quadrature bug in
our runner, not evidence against the floor.

**The finding I nearly missed:** roadmap §9's **P2 item — the
±0.4-order reflection-plane metrology — has already been spent**
(2026-08-29 d-parameter integration). It tightened the band ×2.17
(±0.3064 → ±0.1411) and the **sign came back against us**: all four
screened models put the floor 0.079–0.140 orders *deeper*. It bought
error bar, not headroom. So of the roadmap's two supply-side PURSUE
rows, one is spent and adverse; the survivor is the sub-0.7 nm bracket
(+0.4 orders, uncertified, below two Ir atomic diameters, −46 %
image-force risk). Theorem ceiling above the floor stays 1.85 orders
(perfect mirror) and needs 24× Ir's electron density.

**(2) S1-B demand curve.** Γ_ρ at V_min {30, 100, 300, 1000 m³} =
**{31.69, 31.35, 31.28, 31.49}** orders (envelope 30.62–31.72). Q-65
generalises it: all six on-disk families sit **+17.0…+19.3 above the
supply floor** and **+40.4…+45.8 above their own Ford–Roman ceiling at
their own τ**; the least-demanding configuration anywhere on disk is
still 31.40 above the floor. S1-B's own pre-registration caps success at
a paired lever **L ≤ 0.25 orders** and rates the mission-relevant
threshold at **probability ≈ 0**, and its exact λ-scaling loses 2:1 —
one order of total-energy reduction costs two orders of demand density.
That is a measurement, not a lever, and the memo says so in those words.

**(3) Timeline.** 09-05 S1-B container complete (buffer 09-09, backstop
09-16) · 09-06→09-15 M-03 corrected 3-D SCUFF re-run with the Q-67
protocol fix (the floor is not "certified in 3-D BEM" until it lands) ·
**09-12 the yes-or-no date** (S1-B report + S1-D crossing chart + S1-B's
own kill date) · 09-30 M-04 closed on branch two.

## The correction that matters most for the relay

The VC brief states "remaining gap: 2.36 orders" three times (lines 12,
43, 66). **That is inverted. 12.64 IS the remaining gap** — it is the
certified floor's distance *below* the ship target
(12.6356 = log₁₀(700·c²/u\*), Q-65's load-bearing brief correction,
reproduced by that run's gate G3). The 2.4–2.6 orders are what was
already **banked** moving from buildable 15.24 to floor 12.64. Two
riders travel with it: the floor is not buildable (roadmap §1.2 caveat
2), and the same stack's iridium rest-mass exceeds the negative Casimir
density by 13.8 orders (caveat 1) — a component, not a net. Any plan
sized against "2.36" is ~5× too small, and I would rather lose the
argument about progress than let a wrong denominator into the cash
runway.

## Schedule risk, surfaced rather than discovered

S1-B phases B1/B2 were committed for 2026-08-28 and
`data/t2_search/demand/` **does not exist on disk** — no container
output yet. On top of that the pre-registered **N-1c confound** stands:
the Ns=33 reference grid resolves R_min = 10.31 m against a family
radius ≤10.0 m, so an amplitude collapse there is confounded and only
counts as a null at **Ns ≥ 51** — more container time than budgeted.
Memo's commitment: the 09-12 answer is delivered on the data in hand and
labelled as such; **the date does not move.**

## What I'd tell a sceptic

The uncomfortable, honest read is that T1's static supply side is a
measured wall, and the project's remaining value on that track is the
**bound itself** — pre-registered, falsifiable, with numbers of record
attached and three named falsifiers that would re-open it (a material
with ε(iξ) far above Ir above 100 eV; a QEI result that changes the τ⁻⁴
duration scaling; a T2 family landing within ~12 orders of the floor at
its own sampling time). That is a publishable negative result and it is
worth writing. It is also the input Filip needs for the Path A/B/C memo
due 2026-09-02.

Central **12.64** / buildable **15.24** untouched. F1–F4 clean: no
extraction framing, no reactionless claim, no QI-violating result
asserted anywhere (the Ford–Roman inequality is used as the hard
constraint it is), and no date attached to a portal. CPU-only, no
Docker, no solver run — every number here traces to a logged run
already in the record.
