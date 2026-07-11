#!/usr/bin/env python3
"""Fix BUG rows from sweep-002: two have valid data but flat_cache missed on restart."""
import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "t1_surrogate" / "sweep-002.jsonl"
lines = OUT.read_text().splitlines()

flat_50_e = json.loads(lines[0])["energy_cell_scuff"]  # Au-50nm-lod0.5-hod0.0-w2

fixes = [2, 3]  # 0-indexed lines to fix
for idx in fixes:
    d = json.loads(lines[idx])
    eta = d["energy_cell_scuff"] / flat_50_e
    d["status"] = "ok"
    d["eta"] = round(eta, 6)
    d.pop("bug", None)
    d["energy_per_area_J_m2_est"] = None
    d["config_hash"] = hashlib.sha256(json.dumps(
        {k: d[k] for k in ("material", "gap_nm", "lam_over_d", "h_over_d", "nwave", "protocol")},
        sort_keys=True).encode()).hexdigest()[:16]
    d["timestamp"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    lines[idx] = json.dumps(d)
    print(f"Fixed {d['run_id']}: eta={eta:.4f}")

OUT.write_text("\n".join(lines) + "\n")
remaining = [json.loads(l) for l in OUT.read_text().splitlines() if json.loads(l).get("status") == "BUG"]
print(f"BUG rows remaining: {len(remaining)}")
for r in remaining:
    print(f"  {r['run_id']}: {r.get('bug', '')}")