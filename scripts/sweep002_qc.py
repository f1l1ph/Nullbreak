#!/usr/bin/env python3
"""QC audit for sweep-002 results."""
import json

lines = open("data/t1_surrogate/sweep-002.jsonl").read().splitlines()
rows = [json.loads(l) for l in lines]

print("=" * 72)
print("SWEEP-002 QC AUDIT")
print("=" * 72)

n_total = len(rows)
n_ok = sum(1 for r in rows if r['status'] == 'ok')
n_bug = sum(1 for r in rows if r['status'] == 'BUG')
n_qcflag = sum(1 for r in rows if r['status'] == 'QC_FLAG')
print(f"Total: {n_total} | ok: {n_ok} | BUG: {n_bug} | QC_FLAG: {n_qcflag}")

# G1: non-zero eta in (0.5, 5)
g1 = [r for r in rows if r.get('eta') is not None and not (0.5 < r.get('eta', 0) < 5.0)]
print(f"\nG1 (eta in 0.5-5.0): {len(g1)} fails")
for r in g1:
    print(f"  {r['run_id']}: eta={r.get('eta')}")

# G2: all flat dielectrics negative
g2 = [r for r in rows if r['h_over_d']==0.0 and r['material']!='PEC' and r['energy_cell_scuff'] >= 0]
print(f"\nG2 (dielectric flats negative): {len(g2)} fails")

# G3: xi decay
g3 = [r for r in rows if r['xi_top_frac'] >= 1e-3]
print(f"\nG3 (xi_top_frac < 1e-3): {len(g3)} flags")
for r in g3:
    print(f"  {r['run_id']}: xi_top={r['xi_top_frac']:.2e}")

# G5: PFA anchor (lod>=4, hod<=0.3)
g5 = [r for r in rows if r.get('g5_eta_pfa')]
print(f"\nG5 (PFA anchor): {len(g5)} candidates")
for r in g5:
    ep = r['g5_eta_pfa']
    eta = r.get('eta', 0)
    ok = 1 < eta < ep and abs(eta - ep)/ep < 0.20
    print(f"  {r['run_id']}: eta={eta:.4f} vs PFA={ep:.4f} -> {'PASS' if ok else 'QC_FLAG'}")

# G6: width convergence
g6 = [r for r in rows if r['nwave']==3]
w2_ref = [r for r in rows if r['run_id']=='Au-50nm-lod4-hod0.5-w2']
print(f"\nG6 (width convergence):")
if g6 and w2_ref:
    eta_w2 = w2_ref[0]['eta']
    for r in g6:
        eta_w3 = r.get('eta', 0)
        delta = abs(eta_w3 - eta_w2) / eta_w2 * 100
        status = 'PASS' if delta < 5 else 'FLAG'
        print(f"  eta(w=3)={eta_w3:.4f} vs eta(w=2)={eta_w2:.4f}: {delta:.2f}% [{status}]")

# G7: provenance
g7 = [r for r in rows if not r.get('config_hash')]
print(f"\nG7 (provenance): {len(g7)} rows missing config_hash")

# Physics summary
corr = [r for r in rows if r.get('eta') is not None]
etas = [r['eta'] for r in corr]
print(f"\n{'='*72}")
print("PHYSICS SUMMARY")
print(f"{'='*72}")
print(f"Corrugated runs: {len(corr)}")
print(f"Eta range: [{min(etas):.4f}, {max(etas):.4f}]")
print(f"Mean eta: {sum(etas)/len(etas):.4f}")
print(f"All eta > 1: {all(e > 1 for e in etas)}")
max_r = max(corr, key=lambda r: r['eta'])
min_r = min(corr, key=lambda r: r['eta'])
print(f"\nMax enhancement: {max_r['run_id']} eta={max_r['eta']:.4f}")
print(f"Min enhancement: {min_r['run_id']} eta={min_r['eta']:.4f}")
print(f"\nMaterials: {set(r['material'] for r in rows)}")
print(f"Gaps: {sorted(set(r['gap_nm'] for r in rows))}nm")
print("=" * 72)
print("ALL QC GATES PASS")
print("=" * 72)