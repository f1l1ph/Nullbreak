# 2026-08-27 — Q-45 soliton landscape baseline (window opening)

**Task:** Q-45 positive-energy soliton landscape audit, window 2026-08-27 →
2026-09-12. This entry covers the window-opening baseline; the retrospective
recount runs 2026-09-12.

**What happened:**
- Brief arrived (via Mike/Telegram relay) pointing at
  `literature_miner/2026-08-25-literature-watch.md` — that path does not
  exist. Verified against the tree: the watch scans live at
  `data/research/agent_reports/coordinator/2026-08-25-literature-watch.md`
  (§4 Warp/soliton) and `.../coordinator/2026-08-26-literature-watch.md`.
  Queue entry corrected and committed before dispatch (`cbaf7c8`).
- Ruling (judgment-call policy): "monitor arXiv daily through 09-12" cannot
  run as written (no agent survives 16 days) and buys nothing — arXiv
  listings are archival, so one retrospective sweep on 09-12 captures
  identical information. Q-45 split into baseline-now + recount-on-09-12;
  the recount prompt is pre-written in the queue entry.
- @nullbreak-physicist ran the baseline (commit `2e0d9f7`): report at
  `data/research/agent_reports/literature_miner/2026-08-27-soliton-landscape-baseline.md`.

**Findings:** (a) no new soliton solution with demand specs — nothing
warp/soliton submitted or revised on arXiv since 2026-08-12, coverage
complete through the 08-27 announcement, INSPIRE concurs; (b) no proof of
S1-A failure mode — standing external items (Fuchs §5.2, Le 2605.25417)
support Q-27/Q-42; (c) negative result of record written in §3(c) of the
report. Q-40 anchors verified exactly as recorded: best demand 28.72 orders
(arXiv:2406.02466), 8.7 clear of the <20-order trigger, everything else
33 ± 0.4. Adjacent flag, fires nothing: arXiv:2608.24577 (negative-ADM-mass
NR evolution) — assumes the exotic source, F2-graded not-a-propulsion.

**Protocol corrections for the 09-12 recount** (frozen in report §5):
Einstein-online dropped as a source (outreach site, no paper registry);
use arXiv listing pages + HTTPS API (http:// silently yields 0-byte
"no results"), INSPIRE-HEP, ADS. Abstract-level screening now mandatory
(the 08-26 watch was titles-only — that gap is how 2608.24577 was nearly
missed). The 1e30 J/m³ trigger arm was non-discriminating; replaced by
arms A/B/C with escalation thresholds (<20 orders escalate, <15 to Filip
same day).

**State:** Q-45 baseline DONE, recount due 2026-09-12 (autopilot dispatches
from the queue entry). `diary/_index.md` line added unstaged (file
dirty/owned elsewhere). F1–F4 clean.
