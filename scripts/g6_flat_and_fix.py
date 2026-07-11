#!/usr/bin/env python3
"""Compute Au-50nm-lod4-hod0.0-w3 flat baseline for G6 width probe."""
import json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "foundry" / "src"))
sys.path.insert(0, str(REPO / "scripts"))
from run_t1_sweep2 import run_one, scuffgeo, geo  # noqa

OUT = REPO / "data" / "t1_surrogate" / "sweep-002.jsonl"

# Run JUST the flat baseline at nwave=3
print("Computing Au-50nm-lod4-hod0.0-w3 flat baseline...")
r = run_one("Au", 50, 4, 0.0, nwave=3)
result = r  # shallow copy fine, don't mutate

print(f"Flat baseline done: E_cell={result['energy_cell']:.5e}, xi_top={result['xi_top_frac']:.2e}, {result['wall_s']}s")

# Now read the BUG row, compute eta, fix it
lines = OUT.read_text().splitlines()
fixed = False
for i, l in enumerate(lines):
    d = json.loads(l)
    if d["run_id"] == "Au-50nm-lod4-hod0.5-w3":
        # Compute eta using the flat baseline
        flat_e = r["energy_cell"]
        eta = d["energy_cell_scuff"] / flat_e
        d["status"] = "ok"
        d["eta"] = round(eta, 6)
        d.pop("bug", None)
        d["energy_per_area_J_m2_est"] = None
        d["wall_s"] = d["wall_s"]  # keep original
        print(f"Fixing BUG row: eta={eta:.6f}")
        lines[i] = json.dumps(d)
        fixed = True
        break

if not fixed:
    print("WARNING: BUG row not found in JSONL!")

OUT.write_text("\n".join(lines) + "\n")
print("Done")

# QC: verify no BUG rows remain
bugs = [json.loads(l) for l in OUT.read_text().splitlines() if json.loads(l).get("status") == "BUG"]
print(f"BUG rows remaining: {len(bugs)}")

# G6: compare eta(w=3) vs eta(w=2)
eta_w2 = None
for l in lines:
    d = json.loads(l)
    if d["run_id"] == "Au-50nm-lod4-hod0.5-w2":
        eta_w2 = d["eta"]
        break
eta_w3 = eta
print(f"G6 width convergence: eta(w=2)={eta_w2:.4f}, eta(w=3)={eta_w3:.4f}, "
      f"delta={abs(eta_w3 - eta_w2)/eta_w2*100:.2f}% vs 5% threshold")