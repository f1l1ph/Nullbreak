---
tags: [diary, docs, summary]
type: diary
status: active
date: 2026-07-11
---

# Diary — 2026-07-11: expert-review scientific summary PDF

Filip requested a precise, no-hype PDF summarizing everything NULLBREAK has
verified to date, written for an expert (GR/QFT) reviewer.

**Deliverables** (committed in a new git repo at `/home/filip/nullbreak-docs/`,
commit adc8d0e):

- `nullbreak_scientific_summary.md` — the editable source (~5,500 words,
  12 sections).
- `nullbreak_scientific_summary.pdf` — 14 pages, A4, DejaVu Serif/Sans,
  numbered sections, 6 results tables, footnotes, page numbers, title page
  with abstract.

**Coverage:** mission/firewall framing; R1/R2/R3 reproductions with
tolerances; ADR-001 cost table; all 8 T2 families + 3 objectives + full
leaderboard; the complete S3 chain INCLUDING the box-45 falsification
(framed as the methodology's teeth, per option (b)); BM mechanism
decomposition; D3 compactness bound; EOS 38–42% floor move with the Ns=41
ladder; Γ×rsf ridge; anisotropy trade; QI quantification (~1e70) + the D2
withdrawal reported as withdrawn; T1 sweep-001/002 + the 42.79% holdout
verbatim; explicit novelty-vs-reproduction section; standing limitations.

**Toolchain (headless):** python-markdown (tables+footnotes) → styled HTML →
Electron 40 `printToPDF` under xvfb-run (`--no-sandbox`). Gotcha logged:
Electron keeps its own switches in `process.argv`, so positional argv
slicing off by one — first run overwrote the input HTML with the PDF;
fixed by filtering args by extension. Verification: rasterized sample
pages via ephemeral `uv run --with pymupdf`.

No new physics; no numbers invented — everything traces to STATE.md,
LEADERBOARD.md, diaries, and decision records as of today.
