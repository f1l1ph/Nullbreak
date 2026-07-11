---
tags: [diary, ignition, phase6, qi]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11: D2 QI-weighted searches — the duration channel buys ~4 orders

3 families × 40 evals under the `qi` objective (log10 Ford-Roman violation
factor, τ⁴ duration channel). A wiring bug (qi missing from run_search's
baseline-key map) crashed the summary step; all 120 evals were logged, so
results were salvaged from evals.jsonl (regression test added; fix
committed).

| family | log10 F (qi best) | reference | geometry vs prior winner |
|---|---|---|---|
| lentz_smoothed | **66.40** | 70.4 (utility champ) | smoothing 0.42→0.13: SHARPENED ✓ |
| warp_shell_tov | 68.27 | — | mass →5e25 (QI doesn't pay for mass), compact |
| gen_alcubierre | 70.67 | 73.4 (raw best) | moderate σ, flat-top retained |

- Pre-registered predictions confirmed: walls sharpen under qi; the qi
  winner is geometrically inverted from the utility winner — third
  demonstration that objective choice is physics.
- **~4 orders of magnitude bought** in the champion family (70.4 → 66.4).
  ADR-003 kill trigger (<2 orders) decisively not tripped: the duration
  channel is a real lever. Everything remains ~66+ orders forbidden — this
  maps the wall, it does not breach it (F3).
- Caveats: single seed, 40 evals (sightings); log10F values use the crude
  V_half/(4πr²) thickness proxy — the qi-winners need the careful
  per-optimum QI re-derivation (qi-analysis.md method) before the paper
  addendum quotes them. Queued.

Phase 6 core (D1-D3) is now complete in one day. D4 synthesis pending the
proxy re-derivation; Phase 7 (Filip, mid-turn): S2 pivot — corrugated T1
sweep (dispatching), polytropic EOS (queued), compat-layer PR hardening.
