---
tags: [diary, t1, q51, graphene]
date: 2026-08-28
---

# 2026-08-28 — Q-51 graphene-on-Ir hypothesis closed (negative)

Picked up Q-51 after two background-agent interruptions (session teardowns;
the agent's script survived on disk, its transcript work was lost). Finished
it in-session: fixed an OOM in the KK transform (900×300k array → blocked;
this box has 3.7 GB), fixed a miswritten pin (P6 compared the transparent-
overlayer stack against the bare stack at the wrong gap — the machinery was
right, the pin's expectation wasn't; verified both reductions numerically to
2e-5 / 7e-6), ran the full battery (11 pins PASS, record bit-reproduced at
dev 1.8e-8), did the 2020–2026 lit sweep, wrote the report.

Verdict: the hypothesis dies on the f-sum rule. Ir beats graphene's ε(iξ)
at every frequency in the floor's 1–35 eV source band (narrowest ×1.29 at
15 eV), and at the VC falsifier point 141 eV Ir even beats graphene's
rigorous f-sum *ceiling* ×1.65 — so the "ε ≫ Ir above 100 eV" reopening
falsifier is closed for the whole 2D class, not just graphene. Every
physically placeable coating makes the floor shallower (−0.13…−0.28
orders); the only |E|-increasing arms are Q-34-class zero-volume ceilings
(+0.16/+0.28, under the escalation bar, not headroom). The queue premise
("anomalous Dirac polarization at 10–100 eV") turns out to be exactly the
regime where the constant-σ₀ model violates its own sum rule (above 70 eV).

Ironic footnote: fabrication — the branch the falsifier expected to fire —
is the one part that would have worked (graphene/Ir(111) is the canonical
epitaxial system). Physics said no first.

Central 12.64 / buildable 15.24 untouched. F1–F4 clean. Report
`data/research/agent_reports/theorist/2026-09-12-graphene-ir-hypothesis.md`
(brief-specified filename, work date today); script
`scripts/t1_graphene_ir.py`; artifact `data/artifacts/q51/graphene_ir.json`.

Ops lesson for the record: background physicist agents were killed twice by
session teardown before committing anything — for multi-hour agent tasks,
have the agent commit incrementally (script first, then report), or run
in-session. The queue's own dispatch loop already knows this pattern
(T1-02/T1-06 incidents); it now applies to Agent-tool subagents too.
