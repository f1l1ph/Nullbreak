---
tags: [research, t1, literature-miner, s2, access-assessment]
type: agent-report
date: 2026-08-03
supersedes_partially: data/research/agent_reports/literature_miner/2026-08-02_report.md §5a
---

# Rivista Review — Access Assessment (2026-08-03)

Question posed: is the *Rivista del Nuovo Cimento* review flagged in the
2026-08-02 report §7 worth **paid or ILL access**?

**Answer: no — because it is already free.** The cost question dissolves.
No purchase, no ILL, no spending. Nothing was purchased and no ILL
request was submitted in producing this assessment.

Separately, and independently of cost: **it would not have changed any
S2-relevant conclusion.** Both findings below are now verified from the
full text rather than inferred.

**No Docker. Only this file is committed.** `docs/t1-material-levers-plan.md`
and the other concurrently-owned files were not touched.

## 1. Retraction: the paper was never paywalled

`literature_miner/2026-08-02_report.md` §5a and `2026-07-23_report.md`
both state this review is paywalled and that no free version exists.
**Both are wrong. Retracted.**

It is a **hybrid open-access, CC-BY article hosted by the publisher**.
Verified three independent ways:

| Check | Result |
|---|---|
| Unpaywall (DOI 10.1007/s40766-026-00079-6) | `is_oa: true`, `oa_status: hybrid`, `license: cc-by`, `version: publishedVersion`, `host_type: publisher` |
| Direct download, standard user-agent | HTTP **200**, `content_type: application/pdf`, **4,138,047 bytes**, header `%PDF-1.4` |
| Document | **88 pages**, 317 references, matches the expected title/authors/date |

Free PDF URL:
`https://link.springer.com/content/pdf/10.1007/s40766-026-00079-6.pdf`

**Root cause of the error, and the reusable lesson.** The *landing* page
(`link.springer.com/article/...`) redirects through a Springer IdP
cookie-auth wall that renders as a login/paywall block to a plain fetch.
The `/content/pdf/...` path bypasses it and serves the file. Two
successive passes, run by two different agents, both fetched the landing
page, saw the auth wall, and concluded "paywalled" — without ever
querying an OA-status database.

> **Process fix: query Unpaywall or OpenAlex for OA status *before*
> declaring any DOI paywalled, and if it reports OA, try the direct
> publisher PDF path.** A landing-page auth wall is not evidence of a
> paywall. This is the cheapest possible check and it was skipped twice.

Note the asymmetry with the Hu 2023 EMT paper (2026-08-02 §1a): there,
Unpaywall *was* queried and returned `is_oa: false` / `oa_locations: []`,
so that "closed access" finding stands and is unaffected by this
retraction. The failure here was skipping the check, not the check being
unreliable.

## 2. What the review is

**Esquivel-Sirvent, Gusso, Castillo-López & Sánchez-Ochoa, "Casimir
forces: from Au to time crystals", *La Rivista del Nuovo Cimento*
49(4), 137–224 (2026).** DOI 10.1007/s40766-026-00079-6, published
2026-02-26, CC-BY. First author (UNAM) is an established Casimir
researcher — the same author as the mixing-rules paper cited in
2026-08-02 §1b.

Section structure (from the actual PDF): 1 Introduction · 2 Lifshitz
theory · 3 Beyond planar geometry (PFA, exact methods, surface
roughness) · 4 Optical properties of materials (Drude/plasma, molecular,
liquids, low-dimensional, nonlocal) · 5 Casimir force for different
materials (gold as standard, Drude-vs-plasma controversy, medium
effects) · 6 Dielectric response from *ab initio* DFT · 7 Casimir force
in MEMS/NEMS · 8 Nonequilibrium Casimir force · 9 Casimir effect in
time-varying media / photonic time crystals · 10 Conclusion.

**Genre: pedagogical synthesis, not primary results.** 317 references;
13 of 28 figures are explicitly "Reproduced from"/"Adapted from" prior
publications; heavy self-citation. The one exception is **§6 (ab initio
DFT dielectric response** — band structures and ε(iζ) for Al, Ag, Si,
Ge, Au), which reads as original calculation done for the review. That
is dielectric-function *methodology*, not geometric enhancement design.

## 3. Would it change any S2-relevant conclusion? No — verified

Four independent reasons, now backed by full-text evidence rather than
the secondhand snippet characterization in 2026-08-02 §5a:

**(a) It contains no negative-energy content at all.** The string
"negative energy" appears **0 times in 88 pages**. This is a review of
Casimir *forces* (attraction/repulsion, MEMS/NEMS, Drude-vs-plasma),
not of negative energy density as an exotic-matter resource. Our
mission framing simply is not its subject.

**(b) Its entire hyperbolic-metamaterial content is one sentence
pointing at a paper we already adjudicated.** "Hyperbolic" appears
**exactly twice**: once in an introductory sentence, once as a
reference-list entry. The sentence reads:

> "Studies have shown that hyperbolic metamaterials [38] can
> dramatically alter the spectral density of vacuum fluctuations,
> leading to non-monotonic and even sign-reversed Casimir forces [39]."

Reference **[38] is Song et al., *Phys. Rev. A* 95, 023814 (2017)** —
which is **row 1 of the 2026-08-02 §1b table**, already classified there
as *"wrong baseline — ordinary dielectrics."* There is no dedicated
section, no figure, and no quantitative treatment of hyperbolic
metamaterials anywhere in the review. **It adds zero new information on
the vs-bulk-Au question.**

**(c) No quantitative Au/SiO₂ enhancement figure exists in it.**
"Effective medium" (1 hit) and "Bruggeman" (1 hit) occur in §3.3 on
*surface-roughness* modelling, not enhancement design; "Maxwell-Garnett"
0 hits. All 13 SiO₂ mentions are finite-conductivity corrections, IR
phonon contributions, or a VO₂ radiative-heat-transfer example. The
2026-08-02 §1b conclusion — no such number exists anywhere — is
**unchanged and now better supported**, since the one review most likely
to contain it does not.

**(d) The internal ceiling is untouched.** No discussion of Casimir
force bounds, maximization, or enhancement limits appears anywhere
(searched "maximiz-", "upper limit", "ceiling"). The ≤×1.025 envelope
corollary over {Au, SiO₂} is neither challenged nor addressed.

Independently of all the above, `docs/s2-benchmark.md` §7 already places
metamaterial claims **explicitly outside S2's target scope**, and S2's
target row is defined on a *static, same-gap, flat-plate* basis — a
basis the review's novel material (time-varying media) does not share.

## 4. The one genuinely novel angle, and why it is not actionable now

§9 (photonic time crystals) is the review's real contribution — "time
crystal" appears 54 times. It is careful, honest physics: it explicitly
separates two scenarios that are often conflated —

1. **Casimir force in time-varying media**: boundaries fixed, ε(ω,t)
   modulated externally; force follows a Lifshitz kernel evaluated at
   the time-dependent dielectric function.
2. **Dynamical Casimir effect (DCE)**: photon-pair creation.

— and flags that a time-varying ε does **not** automatically satisfy
Kramers–Kronig, since those relations require time-invariance. It is
framed as an open-questions/outlook section, not a results section: **no
quantitative enhancement figures vs static baselines appear.** This
answers the question left open in 2026-08-02 §5a, which could not
determine whether such figures existed.

**Not actionable for T1 regardless**, for two reasons:
- **No tooling.** T1's solver is `scuff-cas3D`, a static equilibrium
  Casimir solver. Time-dependent boundaries/media are outside what it
  computes; there is no path from this section to a T1 batch.
- **Bounded by ground truth.** Sustained negative energy density from
  temporal modulation is capped by Ford–Roman quantum inequalities
  (|E| × duration ≲ ħ) — project ground truth, not re-litigated here.
  Time modulation cannot be a *magnitude* lever for what we are hunting.
  Worth noting the review itself never discusses QIs ("quantum
  inequal*": 0 hits; all 9 "Ford" hits are the word "Oxford"), which is
  a reminder that it is not written to our question.

## 5. Firewall

**Clean.** "Energy extraction": 0 hits. "Negative energy": 0 hits. "Gain":
0 hits. No vacuum-energy-harvesting or propulsion framing anywhere.
Standard condensed-matter/nanophotonics review with MEMS/NEMS
applications framing. No F1/F2/F3/F4 concerns.

## 6. Minor finding: an apparent mis-citation in the review

The intro sentence quoted in §3(b) attributes "non-monotonic and even
sign-reversed Casimir forces" to reference **[39]**, which the
reference list gives as **Yao, Potter, Potirniche & Vishwanath,
"Erratum: Discrete time crystals…", *PRL* 118, 269901 (2017)** — a
time-crystal erratum, not a Casimir sign-reversal paper. The adjacent
entries ([37] Yannopapas & Vitanov on metamaterial Casimir repulsion,
[38] Song et al.) parse cleanly, so this does not look like a text-
extraction artifact, but I did not verify against the typeset PDF
figure-by-figure — reporting it as **apparent, not confirmed**.

Logged because this project has now been bitten by garbled citations
three times (the "Xu et al."→Wang et al. incident, the "Eagleworks"
mis-attribution, the 2023→2024 year error). This instance is a useful
calibration: **citation garbling appears in peer-reviewed reviews too**,
not only in relayed briefs. Verify a citation before building on it,
regardless of the source's standing.

## 7. Verdict and recommendation

- **Do not purchase. Do not submit an ILL request.** The article is
  free, CC-BY, and downloadable from the publisher.
- **The access gap flagged in 2026-08-02 §7 is CLOSED**, and its
  resolution changes no downstream conclusion. S2 stands. The
  ≤×1.025 envelope corollary stands. The "no vs-bulk-Au HMM number
  exists" finding stands and is strengthened.
- **Recommended follow-up (not done here, single-file commit
  constraint):** the CC-BY licence permits redistribution with
  attribution, so the PDF can legitimately be archived in the repo for
  future passes. A scratchpad copy exists at
  `/tmp/claude-1000/.../scratchpad/esquivel-sirvent-2026.pdf` but that
  path is **ephemeral** — re-download from the URL in §1 when adding it
  properly.
- **Process change worth adopting repo-wide:** the Unpaywall/OpenAlex
  OA-status check in §1, before any "paywalled" verdict.

## 8. Confidence

- **"Free, CC-BY, publisher-hosted" — very high.** Three independent
  verifications including a byte-counted download I performed directly.
- **"No Au/SiO₂ HMM enhancement number vs bulk Au in it" — high, not
  absolute.** Based on targeted term-grep over a `pdftotext` extraction
  of 88 pages, plus reading the relevant passages — **not a
  cover-to-cover read.** Extraction can garble equations and cannot read
  figure axes. A number buried in an unlabelled figure axis would have
  been missed; I judge that unlikely given the review devotes no section
  to the geometry, but it is not excluded.
- **"Would not change an S2 conclusion" — very high.** Rests on scope
  (§3a, §3d and `s2-benchmark.md` §7), which does not depend on
  exhaustive extraction.
- **The apparent mis-citation (§6) — medium.** Reported as apparent;
  not checked against the typeset original.
