---
tags: [literature, film-eps, ir, t1, metrology, rig]
type: diary
date: 2026-08-28
---

# 2026-08-28 — ultrathin-film ε literature audit (roadmap §9 P3)

CPU-only, no Docker, no solver runs, no number recomputed. Literature and
public APIs only.

## What was asked

Roadmap §9 P3 calls the missing sub-2 nm metal-film dielectric data "the
biggest un-modelled systematic at the floor, one-sided down" and "the one
measurement that would tighten our band". Two axes: (1) any 2022–2026
measurement of ε on a metal film < 2 nm by STEM-EELS / valence-EELS /
in-situ SE / XRR-based extraction; (2) Ir ε₂ over 10–25 eV, ultrathin and
bulk.

## What was found

22 records assessed, 15 new to the record. **Neither gap closes.**

- **Axis 1 stays empty.** The thinnest PVD-metal film with any extracted
  optical constant published 2022–26 is an Ag 1–9 nm series (Inorganics 10,
  235) reporting *n* only over the visible. The thinnest palette metal is
  Au at 3 nm (Akolzina 2023, 0.73–5.17 eV). **Every thickness-resolved
  optical dataset for every metal still stops below ~6.6 eV** — under the
  floor's 7.6 eV median. Above 10 eV, where ≥ 40.7 % of the floor's energy
  sits, there is no thickness-resolved measurement for any metal at any
  thickness. This re-confirms Q-36 on a much wider net.
- **Axis 2 is not empty, just old.** Ir ε₂ at 10–25 eV rests on Hass &
  Hunter 1967 (6.2–24.8 eV), Weaver/Olson/Lynch 1977 (0.2–40 eV), Windt 1988
  (10.2–517 eV) and Yang REELS 2018 (2–200 eV). Their spread *is* the
  record's ±0.13-order Ir band, and m03-forensics already prices closing
  that band at ~0.015 orders.

## Four new items worth carrying

1. **Saadeh et al., Opt. Express 34, 28239 (2026)** — `10.1364/OE.595748`,
   gold CC-BY. First modern synchrotron optical constants for 16 transition
   metals incl. Ir, and they state existing compilations show "significant
   scale deviation". But the band is EUV: inferred ≈ 50–155 eV from the OCDB
   peers I read out of the shipped `ocdb` package (Pt 68.9–124 eV, Ru
   52.2–155 eV). That is where ≤ 4 % of floor energy sits. Free data.
2. **Vargas et al. 2022**, `10.21926/rpm.2204019`, CC-BY — a published
   extended Drude–Lorentz ε for bulk Ir over 0.2–40 eV, fitted to Weaver.
   We have our own 4-oscillator spine over the same band. Differencing them
   is a $0, one-day check on exactly the 10–25 eV region this audit was
   pointed at.
3. **arXiv:2606.14527 (2026)** — mono/bilayer MoS₂ XUV response, 25–90 eV,
   extracted as a **2D sheet conductivity**, with the effective index derived
   only afterwards "by introducing a thickness". The monolayer is reproduced
   by halving *either* σ_2D *or* the thickness. That is an independent,
   experimental, 2026 statement that (ε, t) is degenerate at ML thickness —
   which is precisely the assumption the N8 floor cell makes by fiat.
4. **Nature 2025 vdW-squeezed 2D metals** (Bi 6.3 Å … Ga 9.2 Å) — sub-1 nm
   continuous metal now exists as a materials platform, with **no optical
   constants reported** and none of our palette metals. Watch item.

## Counter-evidence recorded honestly

PRResearch 2, 023096 (2020) finds classical local-dielectric theory reproduces
EELS of Ag and Au down to a few atomic layers — the strongest published
argument against our one-sided-down framing. It survives as a caveat rather
than a refutation: it is theory, on continuous epitaxial films, for
Drude-dominated sp metals, and the corrections it requires (spill-out,
quantum-well subbands) are exactly the ones we do not apply. Direction
unchanged; confidence in the framing slightly reduced; band unchanged.

## Rulings / changes

- **No number of record moved.** Central 12.64, buildable 15.24, all frozen
  brackets untouched. Nothing was recomputed — every physics number quoted is
  cited from a frozen artifact.
- **RIG-Q31-B stands as the one measurement**, and I re-costed it at package
  level: $12–27k / 3–5 months commercial, $5–10k / 8–14 months via a national
  user facility. Consistent with the existing "$2–8k/sample, 4–8 wk" filing.
- **One design change to RIG-Q31-B (mine, per item 3 above): the ask must
  deliver σ_2D(ω) plus the raw single-scattering loss function, not only a
  slab-ε fit.** Otherwise the measurement inherits the exact (ε, t)
  degeneracy it is bought to remove.
- **New gap raised: Gap C**, the observable itself. Nobody has priced what the
  slab-ε assumption costs the floor. Zero dollars, 1–2 days CPU to bound.
- **Do not commission VUV beamtime for the Ir 10–25 eV axis standalone** — the
  return is ~0.015 orders, ~40× less than Gap A. Do Z1/Z2 ($0) first.

## Method notes for the next sweep

- **OpenAlex `title_and_abstract.search` silently returns 0** for boolean
  expressions with ≳ 4 conjuncts plus parenthesised disjunctions. Two of my
  queries returned 0 while a strictly broader one returned 7. Cap at 3
  conjuncts; cross-check every zero on arXiv and WebSearch. Both zeros here
  were re-tested before being reported as gaps.
- OA status was Unpaywall-verified for all 16 DOIs before any "closed" label
  (standing rule). Note the access asymmetry on Windt 1988: **paper closed,
  numeric n,k freely redistributed** via refractiveindex.info / CXRO.
- The `ocdb` PyPI sdist ships its data files; reading Pt.txt / Ru.txt directly
  was the cheapest way to bound a paper's energy range without touching the
  full text.

## Files

- Report `data/research/agent_reports/literature_miner/2026-09-12-thin-film-epsilon-audit.md`
  (roadmap-assigned filename; work date 2026-08-28).
- `_index.md` in that directory updated.
- `STATE.md` and `.claude/TASK_QUEUE.md` NOT touched (owned by concurrent
  sessions, T1-26 precedent). `diary/_index.md` is dirty/owned elsewhere —
  line added to the working tree, not staged.

F1–F4 clean. F3 not exercised: nothing was computed, so nothing could violate.
