# Literature Watch — Scan 4/4 (item d): warp-drive / soliton literature, 2024–2026

Protocol: Q-25 / lever-roadmap §9 P3. Scope: (a) Lentz reproducibility/refutation,
(b) new positive-/reduced-energy warp proposals, (c) Warp Factory follow-ups,
(d) SSV-type general theorems. Falsifier watched: a family landing within ~12
orders of the Casimir supply floor. CPU-only, web search + fetch, no repo edits.

All items below are arXiv preprints (OA by construction) unless noted.

---

## 1. Celmaster & Rubin, "Violations of the Weak Energy Condition for Lentz Warp
Drives" — arXiv:2511.18251 [gr-qc], submitted 2025-11-23.

**Skim:** Direct Eulerian-frame stress-energy calculation on Lentz's own 2021
soliton metric. Finds regions of negative Eulerian energy density → Lentz's
central claim ("non-negative energy density, classical-plasma-sourceable")
is false. Identifies specific derivation errors in Lentz's original paper.
Tests a modified geometry closer to Lentz's own stated equalities/inequalities
— WEC violation persists there too.

**Classification: MEASUREMENT INPUT (confirms CLOSED).** Independently
reproduces the project's own Warp Factory finding (SHARED_MEMORY R3, 2026-07-10:
"WF finds NEC/WEC violated (reproduces Helmerich 2024, contra Lentz
positive-energy claim)"). This is now a THIRD independent confirmation
(Helmerich et al. 2024 CQG, our own WF run, and now Celmaster & Rubin 2025).
Lentz's positive-energy claim is not just contested but actively refuted in
the recent literature. Does not change the project's numbers or verdicts.

---

## 2. Rodal, "A warp drive with predominantly positive invariant energy
density and global Hawking-Ellis Type I" — arXiv:2512.18008, submitted
2025-12-19; published *General Relativity and Gravitation* 58, 1 (2026),
DOI 10.1007/s10714-025-03495-x. Peer-reviewed.

**Skim:** Irrotational (curl-free) shift-vector construction. Claims: global
Hawking-Ellis Type I stress-energy (well-defined timelike eigenvalue
everywhere — stronger structural claim than Lentz's), peak proper-energy
deficit reduced ≈38× vs Alcubierre and ≈2,600× vs Natário; peak NEC violation
>60× smaller than Natário; net proper energy "consistent with zero to four
decimal places." **Still violates NEC/WEC locally — reduction, not
elimination.** Velocity regime: superluminal (FTL); the paper explicitly
frames the >lightspeed regime and notes Cauchy-horizon/global-hyperbolicity
caveats specific to superluminal shift vectors.

**Classification: CLOSED (FTL, auto-rejected per CLAUDE.md firewall/ground
truth: "FTL claims = reject"; subluminal only is in scope).** Even ignoring
the FTL rejection, the magnitude is irrelevant to the project's falsifier:
a 38–2,600× (≈1.6–3.4 orders) demand reduction is nowhere near the ~12-order
threshold, let alone the measured 68–75 order gap. Note for the record only:
this is the best published NEC-violation-magnitude reduction found in this
scan, and it is 65–73 orders short of closing the project's gap even before
the FTL rejection is applied.

Popular coverage: Yahoo/Newsweek-syndicate piece "A Physical Warp Drive Was
Supposed to Be Impossible. Then These Scientists Found a Loophole" — accurately
flags it as still having a residual negative-energy requirement, not the
"solved" framing the headline implies.

---

## 3. Barzegar, Buchert & Vigneron, "General formalism, classification, and
demystification of the current warp-drive spacetimes" — arXiv:2602.16495
[gr-qc], submitted 2026-02-18.

**Skim:** A systematic classification/critique paper covering the whole warp-
drive literature (Alcubierre, Natário, Lentz, Bobrick-Martire, van den Broeck,
etc.), organizing constructions by the constraints GR actually imposes on
them. States that "when the principles of GR are applied correctly, most
claims regarding physical warp drives must be reassessed" — i.e. a
skeptical, methodological synthesis paper, not a new construction. Full
reference list not confirmed (fetch limited to abstract), but its critique is
explicitly the theoretical basis cited by An T. Le's 2026 papers (below) as
the "source-consistency critique."

**Classification: CLOSED / MEASUREMENT INPUT.** No new positive-energy
construction; a general-relativity discipline check on the field. Reinforces
the project's skeptical posture. Worth a citation-check follow-up if the
project ever externalizes its own S1 branch (this paper may critique
Bobrick-Martire-style shell constructions the project's own WarpShell family
search already tests).

---

## 4. An T. Le (VinUniversity, Hanoi), three related 2026 preprints — a
single-author research program actively engaging Bobrick-Martire /
Santiago-Schuster-Visser (SSV) / Warp Factory-adjacent geometries.
**Caution: not yet independently verified as peer-reviewed; treat as
preliminary.**

### 4a. "Observer-robust energy condition verification for warp drive
spacetimes" — arXiv:2602.18023 [gr-qc], submitted 2026-02-20, rev. 2026-06-12.

**Skim:** Introduces `warpax`, a JAX toolkit computing energy-condition
violations from the boost-invariant eigenstructure of the mixed
stress-energy tensor (frame-independent — tests ALL observers at once, not
just Eulerian). Result: Eulerian-frame analysis alone MISSES ~72% of WEC
violations in the Rodal drive (arXiv:2512.18008) — i.e. Rodal's own claimed
"predominantly positive" result understates the true violation once boosted
observers are checked. Derives a **quantitative version of the SSV theorem**:
null-energy deficit scales as −C·v_s² (a closed scaling law, not just an
existence proof), and finds the Rodal geometry only ≈70× milder than
"bubble-wall" alternatives (Alcubierre/Natário-type) — consistent with #2's
own 38–2,600× figures, cross-validating both papers.

**Classification: MEASUREMENT INPUT.** This is the most useful hit of the
scan for the project's own bookkeeping: it (i) generalizes SSV from an
existence theorem to a quantitative v_s² scaling law across the whole warp-
drive family space, and (ii) shows that even the best published "reduced-
violation" construction is only ~1.8 orders (70×) better than baseline —
consistent with, and far short of closing, the project's own 68–75 order
gap. Also methodologically interesting: the "Eulerian misses most of the
violation" finding is a caution the project's own single-frame (Eulerian
T^00) WF pipeline should note for any future S1 positive-energy claim
(worth a housekeeping flag, not an action item — the project's utility-S3
work already treats Eulerian-frame results as directional, not certified).

### 4b. "On the boundary cost of source-consistent warp shells" —
arXiv:2605.25417 [gr-qc], submitted 2026-05-25, rev. 2026-06-20.

**Skim:** Tests eight canonical warp-drive shell constructions (subluminal,
positive-energy, source-prescribed matter à la Bobrick-Martire) against five
criteria (regularity, constraint satisfaction, matter model validity,
energy-condition margins, diagnostics). Finding: NONE fully satisfies all
criteria — violations concentrate at the source-vacuum (shell) boundary
rather than the bulk interior. Notably, the null-energy LINE INTEGRAL along
an off-axis null ray is positive for every source-prescribed shell tested,
even though pointwise boundary violations persist — a nuance for how
"satisfies the energy conditions" claims (e.g. Fuchs et al. 2024, below) get
made in practice.

**Classification: MEASUREMENT INPUT.** Directly relevant to the project's own
WarpShell / TOV family work (SHARED_MEMORY 2026-07-10 Task B: native
metricGet_WarpShellComoving under Octave; found the family still "violates
NEC/WEC" in their search). This paper suggests that discrepancy (project's
own numerics vs. Fuchs et al.'s "satisfies all energy conditions" claim,
below) may be a known, general phenomenon — boundary-localized violation
that a coarse point-check can miss or a search objective can pick up
depending on where it samples. Flagged for the project's WarpShell owner as
a citation worth checking, not resolved here.

### 4c. "Steering a warp drive without exotic matter" — arXiv:2606.22531
[gr-qc], submitted 2026-06-21, rev. 2026-07-15.

**Skim:** Not a new bulk-negative-energy-reduction claim. Given an already-
built positive-energy compact object/shell (thin-shell idealization),
derives a steering law for changing its velocity via photon-rocket recoil
(Bondi mass loss) without invoking exotic matter for the maneuver itself:
−ṁ ≥ 3m|α| (Tsiolkovsky-like constant 3, a "collimation penalty"). Surface
DEC holds for compactness 2m/R < 24/25. Explicitly subluminal, causal,
"reaction drive needing no exotic matter."

**Classification: CLOSED (out of scope).** This addresses maneuvering an
already-positive-energy vehicle, not the negative-energy demand problem the
project is bounding. No bearing on the 12-order falsifier. Filed for
completeness only — would only become relevant if/when the project's own S1
positive-energy branch produces a flyable shell and needs a steering
mechanism.

---

## 5. Fuchs, Helmerich, Bobrick, Sellers, Melcher, Martire, "Constant
Velocity Physical Warp Drive Solution" — arXiv:2405.02709, submitted
2024-05-04 (same group as Helmerich et al. CQG 2024 / Warp Factory).

**Skim:** Combines a stable matter shell (TOV-type) with an Alcubierre-like
shift-vector distribution; claims a constant-velocity SUBLUMINAL warp drive
that "satisfies all of the energy conditions," built with numerical
spacetime generation (i.e. via/adjacent-to Warp Factory). This appears to be
the specific published construction underlying WF's native
`metricGet_WarpShellComoving` builder that the project already runs.

**Classification: MEASUREMENT INPUT / follow-up-needed flag, not new to this
scan but worth restating.** The project's own family search over WF's native
WarpShell builder (SHARED_MEMORY, 2026-07-10, Task B) found "Everything
still violates NEC/WEC (F3)" across its 3 metric families including the TOV
WarpShell one — apparently in tension with this paper's "satisfies all
energy conditions" headline. Possible reconciliation per item 4b above
(boundary-localized violations only visible at certain sampling points /
objectives) or a parameter-regime difference (the project's CMA-ES search
may not have located the exact energy-condition-respecting point Fuchs et
al. constructed by hand). **Recommend**: if the project's S1 positive-energy
branch continues, re-check whether the WarpShell family's search bounds
actually contain the Fuchs et al. 2024 parameter point, or whether the
project's construction differs from theirs in a way that reintroduces
violation. Not resolved in this literature-only scan (would need a WF
Docker run — out of scope for this CPU-only scan).

---

## 6. Garattini & Zatrimaylov, "Warp Drive in a De Sitter Universe" —
arXiv:2502.13153, submitted 2025-02-14, rev. 2026-06-17 (v4).

**Skim:** Embeds a warp bubble in an expanding de Sitter background; claims
strictly non-negative energy density IF the bubble moves radially at exactly
the local Hubble expansion rate (a special, cosmologically-tied velocity —
not a general propulsion velocity a ship could choose). WEC/NEC satisfied
"up to a total divergence term that averages to zero" (a global/averaged
claim, weaker than pointwise). No numerical energy magnitudes given in the
abstract. Explores Casimir-cavity and analogue-gravity applications as
asides.

**Classification: CLOSED (not applicable to point-to-point transport).** The
non-negative-energy condition is tied to the universe's own expansion rate,
not a free design parameter — doesn't give a controllable subluminal ship.
Interesting for cosmology, not for the project's mission (point-to-point
transport at chosen v).

---

## 7. Rodal, "On the Infeasibility of Low-Energy Warp Drive via Metamaterial
Gravitational Coupling" — arXiv:2507.09724, submitted 2025-07-13, rev.
2025-07-20.

**Skim:** A NEGATIVE result against a different lever (not Casimir): argues
proposals to lower warp-drive energy cost by using engineered metamaterials
to spatially vary the gravitational coupling constant are fundamentally
broken — (i) non-dynamical spatially-varying G violates the Bianchi identity
/ local energy-momentum conservation; (ii) making G dynamical produces a
scalar-tensor theory with a long-range fifth force already excluded by
solar-system/pulsar/torsion-balance/lunar-laser-ranging bounds at ~10⁻⁵
precision. Concludes metamaterial-G approaches are "untenable."

**Classification: CLOSED / background-relevant.** Not our own T1 Casimir-
metamaterial route (different mechanism — this is about varying G itself,
not permittivity-engineered negative energy density), but useful as a
cautionary precedent: a nearby-sounding "metamaterial fixes warp drive"
claim was refuted the same year it was proposed. No action needed; filed for
awareness in case a similar claim surfaces adjacent to the T1 track.

---

## Negative results / dead ends checked

- No formal published reply from Erik Lentz to Helmerich et al. 2024 or to
  Celmaster & Rubin 2025 found (Lentz's own 2021 blog response was to the
  EARLIER Santiago-Schuster-Visser 2021/2022 paper, not to the 2024/2025
  refutations — dead end, nothing new).
- No paper found claiming a Warp-Factory-based NEW positive-energy family
  that beats Bobrick-Martire/Fuchs et al. 2024 on magnitude (Rodal's
  2512.18008 is FTL and uses its own irrotational construction, not WF; An
  T. Le's papers use WF-adjacent/independent tooling (`warpax`) for
  diagnosis, not new metric proposals).
- No hit for "hyperfast soliton reply" turning up anything beyond the
  above.
- Semantic Scholar / INSPIRE citation-list crawl of Lentz 2021 (CQG 38,
  075015) and Helmerich et al. 2024 (CQG 41, 095009) was not done exhaustively
  (web search proxies used instead of direct API pulls); the searches above
  cover the 2024–2026 window reasonably but a dedicated citation-graph pull
  could surface additional minor hits. Flagged as a scan-quality caveat, not
  a finding.

---

## Bottom line for the project

Nothing in this scan reopens the pre-registered falsifier (a family within
~12 orders of the supply floor). The best published NEC-violation reduction
found (Rodal 2512.18008, ≈38–2,600×, i.e. ≈1.6–3.4 orders) is FTL
(auto-reject) and, even if it weren't, is 65–73 orders short of the
project's measured 68–75 order gap. Lentz's positive-energy claim is now
triply refuted (Helmerich 2024, project's own WF run, Celmaster & Rubin
2025). SSV's NEC no-go theorem has been quantified (An T. Le 2026: −C·v_s²
scaling law) rather than overturned. The one loose thread worth a follow-up
(not urgent, no falsifier implication) is the apparent tension between the
project's own WarpShell family search ("still violates NEC/WEC") and Fuchs
et al. 2024's "satisfies all energy conditions" headline claim for the same
underlying WF builder — worth a parameter-space re-check if/when the S1
positive-energy branch resumes.
