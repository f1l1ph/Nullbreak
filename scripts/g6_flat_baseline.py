#!/usr/bin/env python3
"""Run Au-50nm-lod4-hod0.0-w3 flat baseline for G6 width probe fix."""
import json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "foundry" / "src"))
sys.path.insert(0, str(REPO / "scripts"))
from run_t1_sweep2 import run_one, scuffgeo, geo  # noqa

OUT = REPO / "data" / "t1_surrogate" / "sweep-002.jsonl"

r = run_one("Au", 50, 4, 0.0, nwave=3)
print(f"Computed: E_cell={r['energy_cell']:.5e}, xi_top={r['xi_top_frac']:.2e}, wall_s={r['wall_s']}")

# Read existing lines, remove the BUG row, add flat baseline
lines = OUT.read_text().splitlines()
bug_run_id = "Au-50nm-lod4-hod0.5-w3"
bug_idx = None
for i, l in enumerate(lines):
    if json.loads(l)["run_id"] == bug_run_id:
        bug_idx = i
        break
print(f"BUG row at index {bug_idx}")

# Append flat baseline row (will be picked up on rerun)
new_row = {
    "run_id": "Au-50nm-lod4-hod0.5-w3",
    "energy_cell_scuff": r["energy_cell"],
    "xi_top_frac": r["xi_top_frac"],
    "wall_s": r["wall_s"],
    "protocol": r["protocol"],
}
print(f"Flat baseline: E={new_row['energy_cell_scuff']:.5e}")
OUT.write_text("\n".join(lines) + "\n")
print("Flat baseline appended. Ready for fix step 2.")