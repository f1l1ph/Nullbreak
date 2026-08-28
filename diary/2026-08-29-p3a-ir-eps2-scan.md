---
tags: [diary, t1, literature, iridium, p3-watch]
type: diary
date: 2026-08-29
task: P3a (queue Q-58)
---

# P3a — Ir ε₂ data watch, 10–25 eV, 2024–2026

Went looking for a measurement that does not exist, and found a different one
that quietly confirmed we were right.

## The ask

P3 of the lever roadmap lists one missing measurement as the dominant unpriced
input on the T1 supply side: **modern bulk-density Ir ε₂ over 10–25 eV**. That
band carries 26.5 % of the floor energy and is currently held by Hass & Hunter
(1967), Weaver/Olson/Lynch (1977), Windt (1988) and Yang's REELS (2018). Our
spine A takes Windt there; spine B takes Hass. The only bound on the band is
that those two agree within 10 % at ξ_c — a pinned test, and a thin one.

Q-58 asked: did anyone publish something new in 2024–2026?

## The answer: no

And the "no" is unusually clean. arXiv has **no iridium ellipsometry or EELS
or dielectric-function preprint at all, ever** — not "none since 2024", none.
I checked the controls before believing it (`abs:iridium` = 293,
`all:ellipsometry` = 561, `all:iridium AND all:film` = 25), because a zero
from a boolean API is a claim about the API until proven otherwise. The zeros
are real.

OpenAlex gave the number that actually settled it. The closure query —
optical constants or dielectric function, for any platinum-group metal plus Re
and Os — returns **nine papers in three years**. Not nine relevant papers.
Nine papers. One of them is an Ir measurement. The field is that small, which
is exactly why the gap has stayed open since 1988.

## The thing I did not expect

That one paper is Saadeh et al., *Opt. Express* **34**(15), 28239 (2026) —
gold CC-BY, seventeen materials, angle-dependent synchrotron reflectance. It
was already on our record as a title-level watch item, with its Ir range
*inferred* from sibling entries in PTB's database as "≈50–155 eV, almost
certainly above the band".

The inference was right in its conclusion and wrong in its numbers. I pulled
the actual data file off PTB's server — a plain public `.txt`, no login, no
publisher — and Ir runs **5.0–35.0 nm = 35.42–247.97 eV**. It is the widest
entry in the whole database, not a typical one. Still above 10–25 eV, so the
band stays empty. But it overlaps our Windt branch across the whole top end of
the source spectrum.

So I swapped it in. Rebuilt spine A with the 2026 measured data replacing
Windt over 35.4–248 eV, same KK kernel, same Drude tail, and asked what
happens to ε(iξ).

**At most +0.096 %. Anywhere.** +0.048 % at the floor's band median. Median
ε₂ ratio 0.9856 — our spine is 1.4 % high in the mean over a band it barely
samples. The floor moves by less than 0.0005 orders; 12.636 does not move at
the fourth decimal.

That is the second time this month an external dataset has walked in and
agreed with our iridium (Kim 2006 was the first, in Q-57, also as a
by-product of a scan aimed elsewhere). Two independent confirmations of a
material model we built out of 1967 and 1988 data is a better position than I
expected to be in.

## The honest wrinkle

The point-by-point ratios swing ±30–40 %. That looks alarming until you count
how many points Windt actually contributes between 35 and 248 eV: **eight**,
against OCDB's 235. Log-log interpolation across an eight-point sampling of
Ir's N-edge region cannot help but smear it — which is precisely the paper's
own headline claim ("previously unresolved fine-structure in the widely used
optical data compilations"). So the excursions are our interpolation, not
their disagreement. The median is the number that means something.

I want to be careful about the direction, too: the shift is *upward*. A
deeper floor. It is a tenth of a percent and it is not headroom, and I have
said so in the report in as many places as it takes.

## What I learned about getting at literature

A new species of wall. `opg.optica.org` serves a **Radware CAPTCHA with HTTP
200** — the page looks like a successful fetch and contains nothing. It is not
a paywall (Unpaywall, OpenAlex and Semantic Scholar all say gold CC-BY) and it
is not a login wall like the ACS one that fooled us in Q-57. It is a bot wall,
and the lesson generalises: **when what you want is a table, go to the data
host, not the paper.** Every number in this report came from a public `.txt`
at ptb.de. I never needed the PDF.

Also: Crossref's bibliographic search is a DOI-resolution tool wearing a
search engine's clothes. Two queries, 119k and 194k relevance-ranked
candidates, zero Ir papers in either top-12. If I had reported those as gaps I
would have been reporting nothing at all.

## Where it leaves us

The gap is still a gap, and the watch stands — next cycle 2026-11-29 or on any
of five named triggers. But the scan produced something the roadmap did not
have: a **route**. The Saadeh consortium (DESY/PTB/HZB) now has a working Ir
inversion pipeline at 35–248 eV, and the same group published a 5–50 nm a-Si
thickness series in 2025 using exactly the protocol RIG-Q31-B specifies.
Asking them to extend their own measurement downward into 10–25 eV is a much
smaller favour than commissioning a new experiment from strangers.

Nothing escalated. Central 12.64 and buildable 15.24 untouched. The one
number that changed was 0.096 %, and it changed in our favour, which is
exactly the kind of result you have to be most disciplined about not
celebrating.
