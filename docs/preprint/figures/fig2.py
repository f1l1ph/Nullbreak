"""
fig2 — Verdict crossings: measure dependence.

Five candidate/reference comparisons plotted on a
(raw-violation margin) x (utility margin) plane. A point in an
off-diagonal quadrant is a *crossing*: the two measures disagree on
which metric is better. 4 of 5 pairs cross; the Natario pair does not
(loses under both -> lower-left quadrant).

Sign convention: margin > 0 means the CANDIDATE beats the REFERENCE
under that measure (candidate has LOWER score). We plot the candidate's
advantage, so a crossing sits where one axis is + and the other -.

DATA: hardcoded from preprint.md v8 Section 3.2 table (Ns=25/33). Each
comparison's raw-violation verdict and utility verdict are quoted below;
we plot the Ns=25 margins as the representative point and annotate the
Ns=33 value where the sign is what matters.

  preprint.md v8 Sec 3.2:
   optimized Lentz vs stock Lentz : raw loses at Ns=33 (-0.23); util wins (+0.0151/+0.0135)
   gen_alcubierre  vs stock Lentz : raw wins (+2.41/+2.06);      util loses (-0.012/-0.015)
   modified_time   vs stock Lentz : raw wins (+2.47/+2.11);      util loses (-0.010/-0.013)
   warp_shell_tov  vs opt. Lentz  : raw wins (+1.35/+1.14);      util loses (-0.021/-0.015)
   natario         vs stock Lentz : raw loses (-0.60/-1.05);     util loses (-0.031/-0.034)  [no crossing]
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from _style import apply_style, save, OURS, OURS_DK, GRAY, ACCENT

# (label, raw-violation margin (candidate advantage), utility margin, crossing?,
#  label x-offset, label y-offset, ha, va)  -- offsets hand-placed to avoid overlap
# raw margins: positive = candidate wins raw violation.
# For "optimized Lentz vs stock" raw margin is negative (loses at Ns=33: -0.23).
PAIRS = [
    ("optimized Lentz\nvs stock Lentz", -0.23, 0.0151, True, 0.14, -0.0002, "left", "center"),
    ("gen_alcubierre\nvs stock Lentz", +2.41, -0.012, True, -0.16, -0.0018, "right", "top"),
    ("modified_time\nvs stock Lentz", +2.47, -0.010, True, -0.16, 0.0028, "right", "bottom"),
    ("warp_shell_tov\nvs opt. Lentz", +1.35, -0.021, True, 0.0, -0.0018, "center", "top"),
    ("natario\nvs stock Lentz", -0.60, -0.031, False, 0.14, 0.0010, "left", "bottom"),
]

apply_style()
fig, ax = plt.subplots(figsize=(7.4, 5.6))

# quadrant shading (very light)
ax.axhline(0, color="#555", lw=1.0, zorder=1)
ax.axvline(0, color="#555", lw=1.0, zorder=1)

# quadrant labels (pushed to plot corners, away from the data points)
ax.text(2.95, 0.0225, "candidate wins BOTH\n(no ambiguity)", color=GRAY,
        fontsize=8.0, ha="right", va="top")
ax.text(-1.05, 0.0225, "raw prefers reference,\nutility prefers candidate\n= CROSSING",
        color=ACCENT, fontsize=8.0, ha="left", va="top")
ax.text(2.95, -0.044, "raw prefers candidate,\nutility prefers reference\n= CROSSING",
        color=ACCENT, fontsize=8.0, ha="right", va="bottom")
ax.text(-1.05, -0.041, "candidate loses BOTH\n(no crossing)", color=GRAY,
        fontsize=8.0, ha="left", va="bottom")

for label, raw, util, cross, dx, dy, ha, va in PAIRS:
    col = OURS if cross else GRAY
    mk = "o" if cross else "s"
    ax.scatter([raw], [util], s=95, color=col, marker=mk, zorder=5,
               edgecolor="white", linewidth=1.1)
    ax.annotate(label, (raw, util), (raw + dx, util + dy),
                fontsize=8.4, color=OURS_DK if cross else "#4d4d4d",
                ha=ha, va=va)

ax.set_xlim(-1.15, 3.05)
ax.set_ylim(-0.046, 0.026)
ax.set_xlabel("raw-violation margin  (candidate advantage, log-violation units)")
ax.set_ylabel("utility margin  (candidate advantage, log-violation / m$^3$)")
ax.set_title("Rankings invert between measures: 4 of 5 pairs cross quadrants",
             loc="left", fontweight="bold")

save(fig, os.path.join(os.path.dirname(__file__), "fig2.png"))
