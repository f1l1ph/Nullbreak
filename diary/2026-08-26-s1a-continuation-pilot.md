---
tags: [diary, t2, s1-a, boundary]
date: 2026-08-26
session: Q-27 S1-A continuation pilot launch + analysis
---

# 2026-08-26 — S1-A continuation pilot: mass axis bounded at the wall

Ran the pre-registered Q-26 pilot (`docs/s1-a-continuation-pilot.md`):
`Mshell_p` walk in `warp_shell_poly`, 3.6e27→8e27 kg, 5 pts × 2 seeds ×
20 evals, prereg command byte-exact (the dispatch brief's paraphrased CLI
was corrected per the verify-briefs rule; escalation rule likewise —
F3 ladder before Filip, not "immediately").

- Container gate checked clean (no T1 Docker/pidfiles); ~8.1 h wall
  (timeouts at high compactness; estimate was 2.5–3 h — noted).
- **Result: floors rise monotonically past the registered bound**
  (1.36e40 at the bound → 1.87e41 at 6.55e27) and the TOV structure
  solver fails outright at 8e27 (`findK: no bracket`, both seeds) —
  inside the pre-computed Buchdahl/causal-Γ window. The mass curve now
  ends at physics, not at a search box. Extension gain: zero orders.
- Verdict of record BOUNDED (fitter INCONCLUSIVE, raw magnitudes
  primary per F-A3). No falsifier fired: F-A1 min floor ~21 orders above
  the 1.5e19 line, F-A2 `verify_required` false everywhere, F-A4
  domain-40 re-eval −0.39% PASS.
- Finding (P4 miss): winner Γ migrates 2.26→3.43 with mass — TOV-mass
  and EOS-softening levers trade off, not stack.
- Report `data/research/agent_reports/simulationist/2026-08-26-s1a-continuation.md`;
  Q-27 → DONE; STATE.md updated. Raw run data local (gitignored per
  t2_search convention), F-A4 artifact `fa4_domain40.json` alongside.
- `diary/_index.md` dirty/owned by a concurrent session — entry not
  indexed.
