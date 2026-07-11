"""Task X: third-resolution (Ns=41) insurance on the EOS floor-mobility claim.

The 2026-07-11 EOS headline — "causal polytrope Gamma=1.7 at rsf=0.8 lowers
the TOV peak-NEC floor 38-42% below constant density" — rests on Ns=21/25
(diary/2026-07-11-eos-floor.md). This script re-evaluates the EXACT paired
comparison at three resolutions on the same box-30 grid:

  * poly  : warp_shell_poly  (metricGet_PolyWarpShell, Gamma=1.7)
  * const : warp_shell_tov   (native metricGet_WarpShellComoving, const rho)

with identical shell (M, R1, R2) = (3.231980821958858e27 kg, 6 m, 11 m) — the
D3 rsf=0.8 compactness point (data/t2_search/compactness_sweep.json) — and
identical smoothing (500) / shift (Rbuff=0.2, sigma=0.5) / v=0.1. Ns=21 is a
convention anchor (must reproduce the diary numbers); Ns=41 is new.

Output: data/t2_search/eos_ns41_check.json (rows appended as they finish, so
a crash loses nothing). Cost: Ns=41 solves are ~(41/25)^3 ~ 4.4x an Ns=25
TOV eval (~40 s uncontended) each; run in background and poll.
"""

import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from ignition.driver import evaluate_custom_metric          # noqa: E402
from ignition.metrics.families import FAMILIES               # noqa: E402

OUT = REPO / "data/t2_search/eos_ns41_check.json"

# D3 rsf=0.8 shell (compactness_sweep.json): 2GM/(R1 c^2) = 0.7997 at R1=6.
M_KG = 3.231980821958858e27
R1, RTHICK, V, DOMAIN = 6.0, 5.0, 0.1, 30.0

CONFIGS = (
    ("poly_g1.7", "warp_shell_poly",
     {"Mshell_p": M_KG, "R1_p": R1, "Rthick_p": RTHICK, "Gamma_p": 1.7}),
    ("const", "warp_shell_tov",
     {"Mshell_t": M_KG, "R1_t": R1, "Rthick_t": RTHICK, "smoothF_t": 500.0}),
)


def main() -> int:
    rows = json.loads(OUT.read_text()) if OUT.exists() else []
    done = {(r["label"], r["Ns"]) for r in rows}
    for ns in (21, 25, 41):
        gs = DOMAIN / (ns - 1)
        for label, fam_name, phys in CONFIGS:
            if (label, ns) in done:
                continue
            fam = FAMILIES[fam_name]
            params = {"Ns": ns, "gridScale": gs, "v": V, **phys}
            t0 = time.monotonic()
            r = evaluate_custom_metric(fam.name, fam.code, params,
                                       timeout=3600)
            rows.append({
                "label": label,
                "family": fam_name,
                "Ns": ns,
                "gridScale": gs,
                "params": phys,
                "nec_min": r["energy_conditions"]["nec_min"],
                "wec_min": r["energy_conditions"]["wec_min"],
                "t00_min": r["energy_density"]["min"],
                "neg_energy": r["energy_density"]["negative"],
                "transport_volume": r["transport"]["volume"],
                "wall_s": round(time.monotonic() - t0, 1),
            })
            OUT.write_text(json.dumps(rows, indent=2) + "\n")
            print(f"{label} Ns={ns}: nec={rows[-1]['nec_min']:.4e} "
                  f"negE={rows[-1]['neg_energy']:.4e} "
                  f"({rows[-1]['wall_s']} s)", flush=True)

    # paired reductions per resolution
    by = {(r["label"], r["Ns"]): r for r in rows}
    for ns in (21, 25, 41):
        p, c = by.get(("poly_g1.7", ns)), by.get(("const", ns))
        if p and c:
            red_nec = 1.0 - p["nec_min"] / c["nec_min"]
            red_neg = 1.0 - p["neg_energy"] / c["neg_energy"]
            print(f"Ns={ns}: peak-NEC reduction {red_nec:.1%}, "
                  f"neg-energy reduction {red_neg:.1%}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
