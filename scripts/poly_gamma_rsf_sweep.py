"""Task AB: Gamma x compactness ridge map for warp_shell_poly.

Grid: Gamma in {1.6, 1.7, 1.9, 2.2, 3.0} x rsf in {0.35, 0.5, 0.65, 0.8,
0.88} at fixed geometry R1=6 m, Rthick=5 m, transport spec v=0.1, box 30,
Ns=21 (the D3 / eos-floor convention grid). rsf = 2GM/(R1 c^2) at the inner
radius; masses use the SAME conversion constant as the D3 const-density
sweep (data/t2_search/compactness_sweep.json rows are exact multiples of
M_PER_RSF), so every grid row pairs exactly with a D3 baseline row where
one exists (rsf 0.35/0.5/0.65/0.8/0.88 all do).

Question: does the optimal (least-violating) Gamma shift with compactness?
Prior anchor: Gamma~1.7 optimal at rsf=0.8 (diary/2026-07-11-eos-floor.md).

Phase 2 (automatic after the grid): re-evaluate best + runner-up Gamma at
rsf in RECHECK_RSFS at Ns=25 — per the Task X convention, quote the paired
RATIO (ordering / relative gap), not absolute floors (which drift with Ns).

Phase 3 (automatic): if the Ns=21 and Ns=25 Gamma-orderings disagree at any
rechecked rsf, break the tie at Ns=33 on the same Gamma pair.

Evals run WORKERS(=2)-at-a-time (Filip directive 2026-07-11; box has 2
cores). Outputs (rows appended as they finish; a crash loses nothing):
  data/t2_search/poly_gamma_rsf/grid_ns21.json
  data/t2_search/poly_gamma_rsf/recheck_ns25.json
  data/t2_search/poly_gamma_rsf/tiebreak_ns33.json

Failed points are RECORDED with status="failed" + the error, never dropped
(near-Buchdahl rsf=0.88 TOV solves may be stiff). F3: every successful eval
is expected to violate NEC/WEC; a non-violating row would be a bug to
investigate, not a result.
"""

import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from ignition.driver import evaluate_custom_metric          # noqa: E402
from ignition.metrics.families import FAMILIES               # noqa: E402

OUTDIR = REPO / "data/t2_search/poly_gamma_rsf"
GRID_OUT = OUTDIR / "grid_ns21.json"
RECHECK_OUT = OUTDIR / "recheck_ns25.json"
TIEBREAK_OUT = OUTDIR / "tiebreak_ns33.json"

# Filip directive 2026-07-11: run evals 2-at-a-time (2 cores; Octave solves
# are CPU-bound; >2 thrashes; watch RAM — drop to 1 if swapping).
WORKERS = 2

# M(rsf) = rsf * R1 * c^2 / (2G) at R1=6 m, with the exact constant the D3
# sweep used (compactness_sweep.json rsf=0.1 row / 0.1).
M_PER_RSF = 4.0399760274485725e27

GAMMAS = (1.6, 1.7, 1.9, 2.2, 3.0)
RSFS = (0.35, 0.5, 0.65, 0.8, 0.88)
R1, RTHICK, V, DOMAIN = 6.0, 5.0, 0.1, 30.0
# low / mid / high / near-Buchdahl ridge points (0.8 added after the 0.88
# ordering flip — the 1.6-vs-1.7 call needed a second resolution there too)
RECHECK_RSFS = (0.35, 0.65, 0.8, 0.88)


def _load(path: Path) -> list:
    return json.loads(path.read_text()) if path.exists() else []


def _eval_point(gamma: float, rsf: float, ns: int) -> dict:
    fam = FAMILIES["warp_shell_poly"]
    m_kg = rsf * M_PER_RSF
    params = {"Ns": ns, "gridScale": DOMAIN / (ns - 1), "v": V,
              "Mshell_p": m_kg, "R1_p": R1, "Rthick_p": RTHICK,
              "Gamma_p": gamma}
    row = {"Gamma": gamma, "rsf": rsf, "Mshell_kg": m_kg, "Ns": ns,
           "R1": R1, "Rthick": RTHICK, "v": V, "domain": DOMAIN}
    t0 = time.monotonic()
    try:
        r = evaluate_custom_metric(fam.name, fam.code, params, timeout=1800)
        row.update({
            "status": "ok",
            "nec_min": r["energy_conditions"]["nec_min"],
            "wec_min": r["energy_conditions"]["wec_min"],
            "t00_min": r["energy_density"]["min"],
            "neg_energy": r["energy_density"]["negative"],
            "transport_volume": r["transport"]["volume"],
        })
    except Exception as exc:                       # noqa: BLE001 — record, don't drop
        row.update({"status": "failed", "error": f"{type(exc).__name__}: {exc}"})
    row["wall_s"] = round(time.monotonic() - t0, 1)
    return row


def _run_points(points: list, ns: int, out: Path) -> list:
    """Evaluate (gamma, rsf) points not already in `out`, WORKERS at a time.

    Only the main thread appends/writes (as_completed), so the JSON file
    never sees concurrent writers.
    """
    rows = _load(out)
    done = {(r["Gamma"], r["rsf"]) for r in rows}
    todo = [(g, rsf) for g, rsf in points if (g, rsf) not in done]
    if not todo:
        return rows
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futs = [pool.submit(_eval_point, g, rsf, ns) for g, rsf in todo]
        for fut in futs:
            row = fut.result()
            rows.append(row)
            out.write_text(json.dumps(rows, indent=2) + "\n")
            msg = (f"nec={row['nec_min']:.4e} negE={row['neg_energy']:.4e}"
                   if row["status"] == "ok" else f"FAILED {row['error']}")
            print(f"[Ns={ns}] G={row['Gamma']} rsf={row['rsf']}: {msg} "
                  f"({row['wall_s']} s)", flush=True)
    return rows


def run_grid() -> list:
    return _run_points([(g, rsf) for rsf in RSFS for g in GAMMAS],
                       ns=21, out=GRID_OUT)


def ridge(rows: list) -> dict:
    """Per rsf: Gammas sorted by nec_min descending (least violating first)."""
    out = {}
    for rsf in RSFS:
        ok = [r for r in rows if r["rsf"] == rsf and r["status"] == "ok"]
        out[rsf] = sorted(ok, key=lambda r: r["nec_min"], reverse=True)
    return out


def run_recheck(rows: list) -> list:
    by_rsf = ridge(rows)
    pts = [(r["Gamma"], rsf) for rsf in RECHECK_RSFS
           for r in by_rsf.get(rsf, [])[:2]]      # best + runner-up Gamma
    return _run_points(pts, ns=25, out=RECHECK_OUT)


def _ordering(nec_by_gamma: dict) -> list:
    """Gammas sorted least-violating first."""
    return sorted(nec_by_gamma, key=lambda g: nec_by_gamma[g], reverse=True)


def run_tiebreak(rows: list, re_rows: list) -> list:
    """Where the Ns=21 and Ns=25 Gamma-orderings disagree, break the tie at
    a third resolution (Ns=33) on the same two Gammas."""
    g21 = {(r["Gamma"], r["rsf"]): r["nec_min"]
           for r in rows if r["status"] == "ok"}
    g25 = {(r["Gamma"], r["rsf"]): r["nec_min"]
           for r in re_rows if r["status"] == "ok"}
    pts = []
    for rsf in RECHECK_RSFS:
        gammas = [k[0] for k in g25 if k[1] == rsf]
        if len(gammas) < 2:
            continue
        o21 = _ordering({g: g21[(g, rsf)] for g in gammas})
        o25 = _ordering({g: g25[(g, rsf)] for g in gammas})
        if o21 != o25:
            pts += [(g, rsf) for g in gammas]
    return _run_points(pts, ns=33, out=TIEBREAK_OUT) if pts else []


def report(rows: list, re_rows: list, tb_rows: list) -> None:
    by_rsf = ridge(rows)
    print("\n== Ridge (Ns=21): best Gamma per rsf ==", flush=True)
    for rsf in RSFS:
        ranked = by_rsf[rsf]
        if not ranked:
            print(f"rsf={rsf}: no successful rows", flush=True)
            continue
        b = ranked[0]
        ru = ranked[1] if len(ranked) > 1 else None
        gap = (1 - b["nec_min"] / ru["nec_min"]) if ru else float("nan")
        print(f"rsf={rsf}: best G={b['Gamma']} nec={b['nec_min']:.4e} "
              f"(runner-up G={ru['Gamma'] if ru else '-'}; gap {gap:.1%})",
              flush=True)

    g21 = {(r["Gamma"], r["rsf"]): r for r in rows if r["status"] == "ok"}
    g25 = {(r["Gamma"], r["rsf"]): r for r in re_rows if r["status"] == "ok"}
    g33 = {(r["Gamma"], r["rsf"]): r for r in tb_rows if r["status"] == "ok"}
    print("\n== Ns=25 stability (paired) ==", flush=True)
    for rsf in RECHECK_RSFS:
        gammas = sorted(k[0] for k in g25 if k[1] == rsf)
        for g in gammas:
            k = (g, rsf)
            drift = g25[k]["nec_min"] / g21[k]["nec_min"] - 1
            print(f"rsf={rsf} G={g}: nec21={g21[k]['nec_min']:.4e} "
                  f"nec25={g25[k]['nec_min']:.4e} drift {drift:+.1%}",
                  flush=True)
        if len(gammas) == 2:
            o21 = _ordering({g: g21[(g, rsf)]["nec_min"] for g in gammas})
            o25 = _ordering({g: g25[(g, rsf)]["nec_min"] for g in gammas})
            stable = o21 == o25
            line = (f"rsf={rsf}: Ns21 best G={o21[0]}, Ns25 best G={o25[0]} "
                    f"-> ordering {'STABLE' if stable else 'FLIPPED'}")
            if not stable and all((g, rsf) in g33 for g in gammas):
                o33 = _ordering({g: g33[(g, rsf)]["nec_min"] for g in gammas})
                line += f"; Ns33 tiebreak best G={o33[0]}"
            print(line, flush=True)


def main() -> int:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    rows = run_grid()
    re_rows = run_recheck(rows)
    tb_rows = run_tiebreak(rows, re_rows)
    report(rows, re_rows, tb_rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
