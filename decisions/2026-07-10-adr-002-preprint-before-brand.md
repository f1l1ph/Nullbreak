---
tags: [decision, adr, strategy, outreach]
aliases: [ADR-002]
type: decision
status: active
date: 2026-07-10
---

# ADR-002 — Paper trail before brand: no research-company presence pre-preprint

**Status: ACTIVE (accepted by Filip 2026-07-10).**
**Decision:** No landing-page-as-brand, no SEO, no "research company"
positioning, no social posting until the preprint is on arXiv. Credibility
capital goes into the paper trail: preprint → upstream contributions →
co-author outreach → minimal web presence → selective technical posting.

## Core argument

1. **Grant money doesn't read landing pages.** NIAC/LSI/journal reviewers
   judge proposals, papers, and people. What they must find on Googling the
   PI: a preprint, a serious repo, a sober one-page site. SEO is noise;
   nobody funds physics via search traffic.
2. **Brand presence actively backfires here.** Warp drive is a
   crackpot-magnet field; every serious reviewer runs a fast sober-vs-noise
   heuristic, and "warp startup with marketing site" pattern-matches to the
   wrong side. Our own F4 firewall ("portal by year = marketing, not
   physics") encodes this. The less we look like we're selling, the more
   fundable we are — the most valuable brand in this field is appearing not
   to have one.
3. **The hidden eligibility fact dominates:** NIAC requires a US-affiliated
   PI — a solo Slovak dev is effectively ineligible as prime. The
   credentialed co-author is therefore not one item on a list; it is the
   critical path (simultaneously: NIAC eligibility, arXiv gr-qc endorsement,
   journal credibility, LSI proximity). Every outreach action is judged by
   whether it advances that.
4. **Highest-leverage "marketing" available:** the Warp Factory upstream
   contributions (Octave compat layer, ModifiedTime bug report). A merged PR
   into *their* tool puts competence and tone directly in front of the
   Applied Physics/Helmerich group — the most natural co-authors, who are
   LSI-adjacent. Code they use beats any brand.
5. **EU route is an unpriced asset:** Filip's Slovak/EU eligibility (ESA/EU
   instruments) is something a US solo dev doesn't have; pursue alongside
   LSI. Legal entity: paperwork for when money moves, not a signal — defer.

## Sequence (in order; each unlocks the next)

1. Finish preprint compute slots + Filip's S3-measure ruling.
2. Submit WF upstream PRs with technically excellent cover notes.
3. Co-author outreach (Helmerich/Bobrick/Lentz orbit): merged PRs + draft
   + explicit co-authorship offer.
4. arXiv posting (endorsement via co-author) + public repo + one-page site
   (papers, code, contact — one day of effort, nothing more) in the same week.
5. Selective technical posting AFTER arXiv: plots, methods, negative
   results, always linked to the paper. Never: timelines, renders,
   "we're building X."
6. Grants: LSI first; NIAC only via US collaboration; ESA/EU in parallel.

## Anti-actions (explicitly rejected)

- Research-company brand site, SEO, keyword content — zero grant leverage,
  negative credibility signal.
- Pre-preprint social posting — the S3 result is measure-dependent and
  grid-level; it cannot survive 280 characters honestly, and one overhyped
  screenshot is unrecoverable in this field.
- Incorporation as signaling — defer until a funder requires an entity.

## Revisit triggers

Preprint live on arXiv (unlocks steps 4–5); a co-author materializes
(reopens NIAC calculus); a funder or partner explicitly requires an entity
or web presence; or six months pass with no co-author traction (then the
outreach strategy itself, not the branding decision, gets revisited).
