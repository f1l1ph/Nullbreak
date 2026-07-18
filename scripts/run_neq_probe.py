#!/usr/bin/env python3
"""T1-NEQ: non-equilibrium Casimir bring-up (sprint track 2) — STAGED.

SCUFF-EM ships scuff-neq: fluctuation electrodynamics between bodies at
DIFFERENT temperatures (thermal non-equilibrium): radiative heat
transfer + non-equilibrium Casimir forces. That is the part of "driven
Casimir" our stack can actually compute. NOT supported by SCUFF and NOT
claimed here: time-modulated boundaries (dynamic Casimir), parametric
drive, gain media.

PHYSICS FRAMING (read before adding rows — honesty rules):
- Non-equilibrium changes FORCES and heat flux; mapping to the T1
  objective (negative energy density) is NOT automatic. A neq force
  enhancement is not a negative-energy enhancement until the
  stress-tensor accounting says so. Rows here measure forces/flux and
  report them as such; no E/A extrapolation without a derivation note.
- QI/F3: thermal-gradient systems are stationary (not driven); the
  static-configuration statement still applies. Any claimed
  "amplification" that scales with input heat flux is a heat engine
  question, not free negative energy (F1 firewall).

STAGES (each gated on the previous; no stage skips):
  --check-binary   is scuff-neq in nullbreak/scuffem:latest? (needs the
                   container free — one-container rule)
  --validate       R-NEQ-1: two Au plates, T = {300 K, 0 K} + {300, 300}
                   + {0, 0}: the equilibrium limits must reproduce the
                   scuff-cas3D force to tolerance, and the 300/0 flux
                   must be positive toward the cold body. Only after
                   this gate is green does a search row exist.
  --probe          first physics row: neq force vs equilibrium force at
                   the champion coordinate (Au, 50 nm), dT = 300 K.

Current status: SCAFFOLD. --check-binary and the stage plumbing are
implemented; --validate/--probe intentionally refuse until the binary
check has recorded a positive result (data/t1_neq/binary-check.json),
because their CLI flags depend on the installed scuff-neq version.
"""
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from run_feasibility_batch import container_busy            # noqa: E402
import run_t1_sweep2 as s2                                  # noqa: E402

OUTDIR = REPO / "data" / "t1_neq"
BINCHECK = OUTDIR / "binary-check.json"


def check_binary() -> int:
    busy = container_busy()
    if busy:
        print(f"container busy (pid {busy[0]}, {busy[1]}) — the binary "
              "check is a 2-second container; run when free (one-container "
              "rule is absolute during batches)")
        return 2
    r = subprocess.run(
        ["docker", "run", "--rm", s2.SCUFF_IMAGE, "bash", "-lc",
         "command -v scuff-neq && scuff-neq --version 2>&1 | head -2 || "
         "echo NOT-FOUND"],
        capture_output=True, text=True, timeout=120)
    out = r.stdout.strip()
    found = "NOT-FOUND" not in out and "scuff-neq" in out
    OUTDIR.mkdir(parents=True, exist_ok=True)
    BINCHECK.write_text(json.dumps({
        "found": found, "output": out,
        "image": s2.SCUFF_IMAGE,
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }, indent=1) + "\n")
    print(f"scuff-neq: {'FOUND' if found else 'NOT FOUND'}\n{out}")
    if not found:
        print("→ next step would be rebuilding the image with the full "
              "SCUFF-EM suite (Dockerfile change, Filip's call — image "
              "rebuild ≈ 30 min).")
    return 0 if found else 1


def _require_binary():
    if not BINCHECK.exists() or not json.loads(BINCHECK.read_text())["found"]:
        raise SystemExit(
            "REFUSING: scuff-neq presence not yet verified — run "
            "--check-binary first (stage gate; the validation protocol "
            "depends on the installed version's CLI)")


def main() -> int:
    if "--check-binary" in sys.argv:
        return check_binary()
    if "--validate" in sys.argv or "--probe" in sys.argv:
        _require_binary()
        raise SystemExit(
            "stage not implemented yet BY DESIGN: implement --validate "
            "against the verified binary's CLI (R-NEQ-1 equilibrium-limit "
            "gate) before any physics row. See module docstring.")
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
