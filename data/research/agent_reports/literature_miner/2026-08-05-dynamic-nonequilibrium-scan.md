---
tags: [research, t1, literature-miner, dynamical-casimir, nonequilibrium, many-body, materials, qi]
type: agent-report
date: 2026-08-05
---

# Literature Miner Report — 2026-08-05 — dynamic / non-equilibrium / ceiling-breaking scan

Mission: scan 2020–2026 literature for anything that breaks — or bounds
tighter — the team's proven static ceilings (G-CA closest-approach bound,
≤1.99× shape headroom, Au 16.7× below PEC at the 5 nm floor; μ≠1, vertical
and lateral hatches all closed). Six areas: dynamical Casimir,
non-equilibrium/driven, negative-energy-density claims, many-body,
material levers, contradictions/replications.

Method: five parallel `nullbreak-researcher` scans (one per area, the
sixth folded into each), synthesized here against the team's prior
literature ledger (`docs/t1-weyl-casimir-literature.md`, the 2026-07-23 /
2026-08-02 miner reports, the 2026-08-03 Rivista assessment) so that only
genuinely new material is flagged NEW. Every lead was
citation-verified against arXiv/OpenAlex by the scanning agent; OA status
checked via Unpaywall/OpenAlex before any "paywalled" statement (standing
process fix from the Rivista incident). One load-bearing repo citation
re-verified directly by the coordinator (§6.6). **No Docker. No files
edited outside this report.** No FTL, no extraction, no thrust content
developed; firewall flags in §7.

---

## 0. Headline and top-5 ranked leads

**Nothing in the 2020–2026 literature breaks the static ceilings — and the
team invariant survives its hardest stress-test yet: no published paper
reports geometry-enhanced Casimir negative energy density above the
flat-plate closest-approach baseline.** But the scan found something more
useful than a null: **three of the team's ceiling hypotheses (time
dependence, non-equilibrium, many-body) are formally OPEN in the
literature — nobody has extended the static bounds to those sectors, and
nobody has constructed a counterexample either.** Plus one concretely
actionable material lane nobody has ever computed.

Ranked by novelty × relevance × actionability:

| # | Lead | What it is | Action class |
|---|---|---|---|
| 1 | **High-ω_p conductors at the 5 nm floor: Be, Rh, TiN/ZrN** (§5.1) | No Casimir calculation or measurement exists for these at sub-10 nm gaps vs Au. Be ω_p ≈ 18.4 eV vs Au 9 eV — closest known passive approach to ξ_c ≈ 20 eV. An evidence *gap*, not a negative result. | CPU-only Lifshitz run on tabulated optical constants, same method as the Si ε(iξ) work. Days, no container. |
| 2 | **The time-dependent sector is provably unclaimed** (§1) | No paper extends Kenneth–Klich/G-CA-type bounds to time-dependent problems, and no paper computes a QI-compliant transient negative-energy burst vs static Casimir at nm gaps. The team hypothesis "G-CA does not apply to time-dependent configs" is *confirmed formally open* — neither supported nor refuted. Scout arithmetic (§1.4) says the QI budget at the gap-crossing timescale is ~10× the static density — a narrow but nonzero window. | Derive-it-yourself theorist task (Opus). Building blocks identified: Fewster–Thompson QEIs + Ganfornina-Andrades temporal-modulation formalism. |
| 3 | **Non-equilibrium can exceed the equilibrium magnitude — proven, wrong sign** (§2.1) | Photon-chemical-potential bias (biased semiconductors) produces a non-equilibrium term that *dominates* the equilibrium force — repulsively. Structural existence proof that the equilibrium ceiling is breakable out of equilibrium; no attractive analogue exists in print, and no non-equilibrium ceiling theorem exists either. | Theorist question: is there a pumping scheme with the opposite sign? Literature is exhausted; this is original-work territory. |
| 4 | **Drude-vs-plasma is live exactly in our regime** (§6.1) | The 2023–2025 Klimchitskaya–Mostepanenko line localizes the Casimir puzzle to TE evanescent waves at short range — precisely the 5–50 nm sector every T1 number lives in. Unresolved; a decisive experiment is "in preparation". | Not a lever — a systematic. Fold into the existing reflection-plane band; add a one-line caveat wherever Drude-Au numbers go external. |
| 5 | **The three-body energy test is unpublished** (§4) | Best 2020s many-body experiment (Xu 2022) found non-additivity *negligible* — but no numerical study anywhere compares a three-body arrangement's total energy against pairwise closest-approach bounds at fixed minimum gap. The team owns the exact solver for this. | Optional SCUFF-EM batch (container-gated); low expected yield given the experimental null, but it would be a first. |

Everything else scanned is a verified dead end or an already-closed item —
details below, dead ends included deliberately so they are never re-opened.

---

## 1. Dynamical / time-dependent Casimir

**Verdict on the team hypothesis ("the static G-CA ceiling does not apply
to time-dependent configurations"): formally TRUE and constructively
EMPTY.** No paper extends the static T-operator/monotonicity bounds to
time-dependent problems (searched 2006–2026, nothing found either way);
no paper claims time modulation makes the time-averaged or peak energy
density more negative than static at the same geometry. The most
authoritative source — the 2026 Rivista review, §9, full text already
archived in-repo — separates time-varying-ε Casimir from DCE photon
production, gives **zero** quantitative enhancement figures vs static
baselines, and contains zero occurrences of "negative energy" in 88 pages.
The literature's two threads (DCE photon generation; QEI bound theory)
have never been quantitatively connected at nm scale.

1. **DCE experiments: solid but frozen.** Wilson et al., *Nature* 479, 376
   (2011) (superconducting circuit) and Lähteenmäki et al., *PNAS* 110,
   4234 (2013) (Josephson metamaterial) remain the accepted observations;
   **no successor DCE-photon experiment surfaced 2020–2026** — only theory
   extensions (e.g. arXiv:2508.00353, circuit-optomechanics "Casimir
   phonons", 2025, unrealized). Status: reproduced (2011/2013 lineage). OA:
   arXiv:1105.4714 green. Implication: photon *counts*, not energy density
   — evidence the modulation hardware is real, nothing to update the
   density priors with. NEW-to-ledger only in the "no successor" negative.
2. **Photonic time crystals: real amplification, wrong observable.**
   Lyubarov et al., *Science* 377, 425 (2022) (amplified emission/lasing
   in PTCs) — core mechanism accepted, but the atom-decay-rate sub-claim
   is formally disputed (Comment: arXiv:2211.14832, unresolved). First
   experimental time-reflection: Moussa et al., *Nat. Phys.* 2023
   (microwave, solid). 2026 brings a *Nature* plasmonic-metamaterial time
   crystal — **THz, not optical**, despite press framing (§6.4). Status:
   mixed. Implication: classical-field amplification, not vacuum energy
   density; dead end as a lever, live as hardware precedent.
3. **QEI machinery is active but never instantiated on a nm cavity.**
   Fewster & Thompson, *CQG* 2023 (arXiv:2301.01698): closed-form QEI
   bounds for stationary worldlines. Kontou, *Universe* 10, 291 (2024)
   (arXiv:2405.05963): QEI wormhole restrictions incl. a new doubled
   smeared null energy condition — all aimed at macroscopic GR, nothing
   transferable to 5 nm without new work. Quantum interest conjecture:
   contested in 1+1D (Solomon, arXiv:1007.3258), no 2020–2026 update; this
   does not touch the QI ground truth itself. *Honesty note carried from
   the scout:* a snippet-recalled pairing of a Casimir-plate closed form
   ("C₀ = π²/720") with the Fewster–Thompson paper could NOT be verified
   against primary text — do not cite that pairing; the likelier home is
   Fewster's lecture notes (arXiv:1208.5399), unchecked.
4. **Scout arithmetic on the transient window** — order-of-magnitude only,
   scratchpad class, NOT a result. Static density at the 5 nm floor:
   |E/A|/s ≈ 2.07e-4 / 5e-9 ≈ 4e4 J/m³. Ford–Roman-type sampled bound at
   the gap-crossing time τ = s/c ≈ 1.7e-17 s: (3/32π²)·ħc/(cτ)⁴ ≈ 5e5
   J/m³ — **roughly 10× the static density, for no longer than ~one
   crossing time**; at 10τ the budget collapses ~10⁴× to far below static.
   So a QI-compliant transient burst above the static ceiling is not
   forbidden — it is confined to a window of order one light-crossing of
   the gap. Whether any physical modulation protocol reaches it is exactly
   the unclaimed calculation of lead #2. (F3 discipline: any concrete
   protocol result must pass the QI CI check before being called anything
   but a bug candidate.)
5. **Analog-Hawking time gratings** — Horsley & Pendry, *PNAS* 120 (2023),
   arXiv:2302.04066: photon-pair generation framing, no density numbers,
   physics clean; F4 hygiene flag only (the Hawking framing invites
   wormhole rhetoric downstream).

---

## 2. Non-equilibrium / driven Casimir

**Verdict: no non-equilibrium configuration in print is more attractive
than equilibrium at the same gap — and no theorem says one can't be.**

1. **NEW, the structural headline: photon chemical potential can dominate
   the equilibrium force — repulsively.** Krüger/Emig lineage, *PRL* 117,
   267401 (2016), extended by Spreng, Shelden, Gong & Munday,
   arXiv:2403.09007 (2024): voltage bias across a semiconductor gap
   creates a non-equilibrium contribution that *exceeds* the equilibrium
   term at modest bias. Status: consistent theory across two groups, not
   yet measured. OA: green. Implication: **existence proof that the
   equilibrium magnitude bound is breakable out of equilibrium** — just
   not, so far, in the attractive direction. No paper constructs the
   attractive analogue; no paper forbids it. Feed to theorist with lead #3.
2. **Thermal gradients are dead at the floor.** Ingold, Klimchitskaya &
   Mostepanenko, *PRA* 101, 032506 (2020): non-equilibrium correction ≤
   ~4% and only at 0.5–2 μm. Independent confirmation: Castillo-López et
   al., *Sci. Rep.* 12, 2905 (2022): near field is zero-point-dominated
   even across a superconducting transition. Physics: thermal scales
   (~25 meV) sit 3 orders below ξ_c ≈ 20 eV. Status: reproduced. **Closes
   the thermal-gradient hatch at 5 nm** — tighter bound, dead end.
3. **Driven/gated/current-carrying systems modulate, never enhance.**
   Graphene drift currents reduce attraction (Ke, Le & Woods,
   arXiv:2601.00489, Jan 2026, preprint, single group); three-temperature
   graphene flips sign but never beats equilibrium magnitude attractively
   (Jeyar et al., *PRB* 108, 115412 (2023)); TCO gating and photo-excited
   mirrors switch/modulate only (Gong et al. *Nanophotonics* 2021 review;
   arXiv:2207.02305). All wrong direction or magnitude-neutral. Dead ends.
4. **No non-equilibrium ceiling theorem exists.** Searches across the
   Antezza/Krüger/Klimchitskaya lineages found scattering formalisms that
   compute cases, never a general bound. Open — same class as lead #2's
   time-dependent gap. This is the second sector where the team could
   prove something the literature hasn't.
5. **F3 item: a published claim that squeezed-light data violate QIs.**
   Maclay & Davis, *Found. Phys.* 49, 797 (2019), arXiv:1806.01269 —
   reanalysis of OPA homodyne data claiming Ford–Roman violation "by much
   or all of the measured data". No replication; conflicts with the
   analytically solid free-field QI derivations (Fewster–Teo). Status:
   contested/implausible. Per the F3 convention this is presumptively a
   misapplication, not a discovery; worth a skeptical read only as a
   stress-test of the team's own QI sampling-function conventions.
   Blacklisted as a lever.

---

## 3. Negative-energy-density and enhancement claims

**The team invariant HOLDS through 2026-08: zero verified sources report
geometry-enhanced Casimir negative energy density above the same-material
flat-plate baseline at the same minimum gap.** The two strongest
candidates both fail on reading:

1. **Wang et al., *Nat. Commun.* 12, 600 (2021)** (interpenetrated
   gratings, "500× PFA deviation") — already closed internally (T1-08):
   the ratio's denominator →0 is the artifact; absolute values sit below
   the team's own S2 row. Re-confirmed, no reopening.
2. **White, Vera, Han et al., *EPJC* 81, 677 (2021)** (DARPA/Limitless
   Space; worldline numerics; "unanticipated intersection with Alcubierre
   metric") — a *shape-resemblance* claim only: no magnitude above flat
   baseline, no QI content, static geometry. Peer-reviewed, gold OA, and
   the single most likely paper to be relayed to the team as "NASA already
   found warp-compatible Casimir geometry". **Standing rebuttal line for
   outreach: shape match ≠ magnitude result; the G-CA ceiling controls
   regardless.** F4-adjacent, logged (already in the 2026-07-23 ledger;
   status unchanged).
3. **Deep-groove/grating experiments** (Intravaia–Decca lineage) still
   show force *reduction* vs flat at comparable conditions; no 2020–2026
   successor reverses this under a closest-approach comparison.
4. **Sharp geometry (wedges/cones/knife-edges):** corner divergences are
   regularization artifacts of zero-radius idealizations (Milton *PRD* 81,
   061701 (2010); Weber & Gies *PNAS* 2011); real tips give finite forces.
   No exploitable-divergence claim exists. Consistent with the team's own
   ny32 corner-pathology experience: corners are a numerical hazard, not a
   resource. Dead end, now with citations.
5. **MEMS/anti-stiction:** nothing measured above-baseline; the TechRxiv
   "10–100×" item remains the only large-enhancement figure in the space
   and remains F1-rejected and unpublished (§7).

---

## 4. Three-body / many-body

The G-CA theorem assumes two-body interaction — this sector is formally
outside it. The literature neither exploits nor closes that:

1. **NEW: first direct three-body Casimir experiment.** Xu, Ju, Gao, Shen,
   Jacob & Li, *Nat. Commun.* 13, 6148 (2022), arXiv:2202.12484
   (sphere–plate–sphere, ~50 nm separations). Full text: *"the
   contribution from the nonadditivity is negligible compared to the sum
   of the pair potential."* The title's "amplifying" means tuning coupling
   sign via the third body's position, not exceeding pairwise sums.
   Status: verified, gold OA (PMC9579181). **An empirical null that
   supports the two-body ceiling** — the best possible outcome short of a
   theorem.
2. **Theory anchors:** non-monotonic three-body *force* effects
   (Rodriguez-López, Rahi & Emig, *PRA* 80, 022519 (2009)) and
   irreducible many-body energies at ~10–30% in intersecting geometries
   (Reid et al., arXiv:1011.2475) are all pre-2020 and none claims total
   negative energy exceeding pairwise closest-approach bounds. 2020–2024
   Bimonte–Emig scattering papers are formalism only.
3. **The gap (lead #5):** no numerical study anywhere frames the question
   as "does an N-body arrangement's total energy at fixed s_min exceed
   the two-body G-CA cap?" Absence of evidence, not evidence of absence.
   The team's BEM stack could run this as a first — expected yield low
   (the experiment says additivity holds), priority behind T1-26/Si rows.

---

## 5. Material levers

**No 2020–2026 materials route closes any of the 16.7× Au→PEC gap — the
gap is a frequency-mismatch problem (need large ε(iξ) at ~20 eV; every
enhancement mechanism in print lives at meV–eV), and the passive ceiling
is a theorem** (|r| ≤ 1 for passive mirrors ⇒ PEC bound; the operative
early statement is Jaekel & Reynaud, arXiv:quant-ph/9801055 — a cleaner
anchor for the ledger than the RMP review currently cited). Sector by
sector:

1. **NEW, the one open lane: high-ω_p conductors have never been
   computed.** Targeted search found **no Casimir literature at all** for
   Be (ω_p ≈ 18.4 eV — scout figure, needs primary-source check), Rh,
   TiN/ZrN, borides, or MXenes at sub-10 nm gaps vs Au. This is the only
   place in the whole scan where "nothing found" means *unexplored* rather
   than *closed*. Actionable exactly like the Si ε(iξ) job: pull
   Palik/CXRO optical constants, KK-transform, run the committed Lifshitz
   quadrature at 5 nm, gate against the f-sum rule. Al's known +54%
   (oxide-killed) sets the scale of what a better ω_p buys; Be's
   fab/toxicity reality is Filip's call *only if* the number is
   interesting. Caveat: any winner is outside the frozen {Au,Si,SiO₂}
   palette — same policy class as the Al amendment, which is pending.
2. **ENZ: closed, wrong direction.** Gong, Liberal, Spreng, Camacho,
   Engheta & Munday, *PRL* 130, 196901 (2023), arXiv:2205.02969: ENZ modes
   in ultrathin films contribute *repulsively*; plus no real ENZ point
   anywhere near 20 eV. Reproduced, green OA. Dead end — matches the
   team's a-priori call.
3. **Superconductors: closed, and the scaling is backwards.** Bimonte's
   fractional effect ~4.4e-4·(T_c/K)·(d/μm) *shrinks* at small gaps
   (~1e-6·T_c at 5 nm); SC gap ~meV vs 20 eV. NEW experimental anchor:
   first measured Casimir force between superconductors (Aalto,
   arXiv:2501.13759, 2025) — ordinary magnitude, no transition
   enhancement. ARCHIMEDES is still a pathfinder, no result paper. Dead
   end for T1 (the 2504.10579/2502.04950 proposals already in the ledger
   stay watch-list only).
4. **Chiral/magnetoelectric/topological/Weyl: sign control at O(α), no
   magnitude.** 2020–2026 additions (arXiv:2301.12870 chiral-PEMC;
   arXiv:2403.00740 repulsion survey) change nothing vs the frozen
   `t1-weyl-casimir-literature.md` verdict. Dead end, re-confirmed.
5. **Graphene/2D: weaker, wrong regime.** The measured 2021 thermal
   anomaly (Liu et al., *PRL* 126, 206802) is a μm-scale effect;
   universal-conductance response is far below bulk-Au reflectivity at
   high ξ. No 2D-beats-bulk-Au claim exists. Dead end.
6. **Beats-PEC claims: none found.** Nothing in 2020–2026 claims a passive
   material above the PEC ceiling — consistent with the team's
   Proposition M1 and the passivity theorem. The only formal exceptions
   are gain (F1-rejected) and genuine non-equilibrium (§2).

---

## 6. Contradictions, replications, load-bearing map

1. **Drude vs plasma: STILL OPEN, and it moved into our regime.** The
   2023–2025 Klimchitskaya–Mostepanenko line (arXiv:2310.14026 *Physics*
   5, 62 (2023); *PRA* 105, 012805 (2022); *PRB* 111, 245404 (2025);
   arXiv:2506.14955 "awaits its experimental confirmation") localizes the
   puzzle to **TE evanescent waves at short separations** and proposes
   nonlocal response as the fix — the same physics family as the team's
   reflection-plane systematic. A dedicated magnetic-dipole test is "in
   preparation," not performed. Implication: T1's Drude-Au numbers carry a
   model-selection ambiguity concentrated exactly at 5–50 nm; keep the
   ±8–9% systematic band attached and caveat any external quote.
2. **Precision measurements vs Lifshitz: no other live discrepancy.**
   Decca et al., *Universe* 7, 93 (2021): agreement at stated precision
   with careful electrostatic calibration. The framework is sound; only
   the ε-model choice is contested.
3. **NEW cautionary tale: the re-entrant-cavity "mystery force."**
   Bimonte, arXiv:2502.04237 (2025) + *Nat. Phys.* comment/reply (2025):
   a measured attractive force orders of magnitude above any Casimir
   prediction in a μm-gap re-entrant cavity — cause unresolved (patch
   potentials suspected). Not our geometry; the lesson is the team's
   existing discipline (gate absolute magnitudes against bounds before
   attributing to Casimir) demonstrated failing in print elsewhere.
4. **Time-varying-media claims: split by band.** Microwave time-reflection
   solid (Moussa 2023); *Science* 2022 PTC amplification core accepted,
   decay-rate sub-claim disputed (arXiv:2211.14832, no resolution); 2026
   THz "plasmonic time crystal" and optical time-refraction preprints
   (arXiv:2605.15632, arXiv:2601.05566) single-lab, unreplicated. **Do not
   relay THz results as optical.**
5. **Retractions: none.** No retracted Casimir precision result 2020–2026
   (Retraction Watch + literature sweep). DCE 2011/2013 uncontested.
6. **Repo-citation verification note.** The contradictions scout could not
   find "Zhang & Ding, PRL 134, 146901 (2025)" and flagged it as possibly
   garbled. **Coordinator re-verified it directly against arXiv:2403.11849
   — the citation is CORRECT** (Hewan Zhang & Kun Ding, "Nanoscale Casimir
   Force Softening Originated from Quantum Surface Responses", PRL 134,
   146901 (2025)). STATE.md and `docs/t1-material-levers-plan.md` §5 stand
   as written; the scout's miss was a search failure, recorded here so the
   flag doesn't propagate.

---

## 7. Firewall log (status only, nothing developed)

- **F1:** TechRxiv "Metamaterial-Enhanced Casimir" (Choueiri) — still
  unpublished, still the only 10–100× figure in the space, still rejected.
  NEW blacklist entry: **"Casimir Inc." vacuum-battery media claims**
  (H. White spin-off; podcast-only, no peer review, May 2025) — if it
  surfaces under "Casimir chip"/"MicroSparc", it is not citable physics.
- **F3:** Maclay & Davis QI-violation claim (§2.5) — presumptive
  misapplication, blacklisted as a lever.
- **F4:** White et al. EPJC 2021 shape-match framing (§3.2) — standing
  rebuttal line recorded. Horsley–Pendry Hawking framing (§1.5) — hygiene
  note only, source itself clean.
- **Recurring false lead:** the 2017 "negative-mass fluid" BEC story is
  negative *effective* mass (dispersion property), zero bearing on exotic
  matter — discard on sight.

---

## 8. What this changes

1. **Nothing dents the static ceilings; three sectors outside them are
   formally open** (time-dependent, non-equilibrium, many-body) — all
  three are derive-it-yourself problems, not find-it-in-the-literature
   problems. The literature is exhausted on all three as of this pass.
2. **One cheap concrete experiment exists that no one has done:** the
   high-ω_p conductor Lifshitz run (§5.1) — CPU-only, method already
   proven on Si, answers "how much of the 16.7× is reachable by any real
   passive conductor" with primary-source numbers. Palette policy remains
   Filip's; the number is computable without a ruling.
3. **One theorist question with real upside:** the QI transient window
   (§1.4) is ~10× static for ~one gap-crossing time — bounding what a
   modulation protocol could actually extract from that window would be
   the first quantitative connection of the DCE and QEI threads anywhere.
4. **One caveat to carry:** Drude-vs-plasma is unresolved precisely at our
   gaps (§6.1); keep the systematic band attached to all external quotes.

Coordinator note to Mike: §0's table is the relay summary; §7's two new
blacklist entries and §6.6's citation-verification note are worth
propagating to SHARED_MEMORY.md when it is next owned.

---

## Provenance and confidence

- Five parallel `nullbreak-researcher` scans, 2026-08-05; findings
  synthesized and deduplicated against the repo ledger by the
  coordinator. Subagent-verified citations (arXiv/OpenAlex) throughout;
  OA checked via Unpaywall/OpenAlex per lead.
- §1.4's transient-window arithmetic is coordinator scratchpad
  order-of-magnitude work ([CPU-A]-class, uncommitted, sampled-bound
  convention not pinned to a specific QEI kernel) — a motivation for lead
  #2, not a citable number.
- Two self-flagged verification gaps carried honestly: the
  Fewster–Thompson/Casimir-closed-form pairing (§1.3, unverified — do not
  cite), and Be's ω_p ≈ 18.4 eV (§5.1, scout figure, primary-source check
  required before any Lifshitz run).
- Negative findings ("no paper exists") are search-exhaustion claims,
  bounded by 2026-08 indexing; the three open sectors should be re-swept
  if pursued more than a quarter from now.
