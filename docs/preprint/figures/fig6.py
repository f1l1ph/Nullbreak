"""
fig6 — Family leaderboard heatmap: the C2 rank-inversion at a glance.

Six families x two measures. Rows sorted by the utility measure; the raw-
violation column is then visibly non-monotone -- sorting by one measure
scrambles the other, which is contribution C2 in a single image.

Per-column min-max normalization (the two measures have different units);
REAL values annotated in each cell; lighter = better (lower). Single blue
sequential ramp per the figure style rules.

DATA (hardcoded with provenance -- numbers from paper.md Table 2 / §3.2,
regenerable via `python -m ignition.leaderboard` + the per-family
s3_common_grid.json artifacts):
  utility = best per-family utility score (violation / m^3 payload)
  raw     = the same best candidate's common-grid violation score at Ns=25
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from _style import apply_style, save

ROWS = [  # (label, utility, raw@Ns25) -- paper Table 2
    ("optimized Lentz*", 0.02607, 126.10),
    ("stock Lentz (baseline)", 0.04118, 126.69),
    ("warp_shell_tov", 0.04730, 125.28),
    ("modified_time", 0.05141, 124.21),
    ("gen_alcubierre", 0.05338, 124.27),
    ("natario", 0.07265, 127.29),
]
COLS = ["utility\n(violation / m³ payload)", "raw violation\n(log-units, Ns=25)"]

apply_style()
labels = [r[0] for r in ROWS]
M = np.array([[r[1] for r in ROWS], [r[2] for r in ROWS]]).T  # rows x 2
# per-column min-max normalization (different units)
N = (M - M.min(axis=0)) / (M.max(axis=0) - M.min(axis=0))

cmap = LinearSegmentedColormap.from_list(
    "blues", ["#e8f0fb", "#9ec5f4", "#3987e5", "#184f95"])
fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.imshow(N, cmap=cmap, aspect="auto", vmin=0, vmax=1)

for i in range(len(ROWS)):
    for j in range(2):
        val = f"{M[i, j]:.5f}" if j == 0 else f"{M[i, j]:.2f}"
        best = M[:, j].argmin() == i
        color = "white" if N[i, j] > 0.55 else "#0b0b0b"
        ax.text(j, i, val + (" ◀ best" if best else ""), ha="center",
                va="center", fontsize=9,
                fontweight="bold" if best else "normal", color=color)

ax.set_xticks(range(2), COLS, fontsize=9)
ax.set_yticks(range(len(ROWS)), labels, fontsize=9)
ax.set_title("Two measures, two different winners (rows sorted by utility)",
             fontsize=10)
ax.text(0.5, -0.14,
        "*domain-qualified: box-30 protocol value; see the case study (§4)",
        transform=ax.transAxes, ha="center", fontsize=8, color="#52514e")
for spine in ax.spines.values():
    spine.set_visible(False)
save(fig, "fig6.png")
