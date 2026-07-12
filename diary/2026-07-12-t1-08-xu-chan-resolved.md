# 2026-07-12 — T1-08: the "Xu/Chan 2021 ~500×" lead, resolved

The S2 benchmark's one enhancement-direction literature lead is closed
today, and the previous session's caveat turned out to be exactly
right — which is satisfying in the way only a correctly pre-registered
suspicion can be.

First surprise: there is no Xu. The paper is Wang et al., Nat. Commun.
12, 600 (2021) — Mingkang Wang, L. Tang, ... C.T. Chan, H.B. Chan
(HKUST) with the Antezza scattering-theory group. The "Xu/Chan" label
was a citation ghost from the fetch-blocked first pass. The Nature site
still blocks WebFetch (redirect wall), but the arXiv PDF (2009.02187)
downloaded fine and pypdf extracted clean text — the previous session's
"undecodable binary" was just a missing extraction step, worth
remembering.

The physics: two interpenetrating Si combs (p=2 μm, w=908 nm, teeth
1.5 μm long, sidewall gap g≈92 nm, doped SOI, 4 K, on-chip comb
actuator + 1.02 MHz beam sensor). The famous ~500× (measured ρ=473 at
d=426 nm) is force/PFA measured *just before* interpenetration — where
PFA sees only surfaces 1.5 μm apart and predicts ≈0. Tiny denominator,
not big numerator. After interpenetration the exact force *agrees with
PFA* at the sidewall gap: F∝1/g³·⁰⁸ in their own supplementary sweep.
Absolute energy never beats flat-plate physics at the smallest local
gap. PEC ceiling at g=90 nm is −5.9e-7 J/m² — under our S2 target row
(−1.233e-6, real Au flat @ 50 nm) and ~5× under sweep-002.

So: not a lever, flag cleared, and our sweep-002 η=2.48 remains
unchallenged by anything published (still internal-only until
independently validated). The consolation prize is real, though — this
is the best experiment-vs-SCUFF-EM validation in the literature, on a
digitized 2D-invariant unit cell cross-checked against FMM+ASR
scattering theory. Their doped-Si Lorentz–Drude ε(iξ) parameters are
now in docs/s2-xu-chan-2021.md if we ever want a literature-anchored
regression row.

Standing lesson for S2 hygiene: any "N× vs PFA" claim is presumed a
denominator artifact until the absolute number is checked. Our η
(absolute E/A vs same-gap flat plate) is the honest metric; keep it.

No Docker touched — sweep-005 still grinding under PID 529930, log
silent, which is exactly what the Au ny32 corner row is supposed to
look like.
