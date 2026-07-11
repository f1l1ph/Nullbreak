"""
fig1 — Case-study centerpiece: per-payload margin vs resolution Ns.

Shows the full arc of the C3 case study:
  - box-30 single-alignment margins (one grid alignment per Ns)
  - box-30 offset-averaged means +/- SE (paired sub-cell offset averaging)
  - box-30 continuum fit (inv2 = a/Ns^2 + c) with residual-scaled 95% CI band
  - box-45 offset-averaged means +/- SE (the unclipped falsifier domain)
  - box-45 continuum fit with 95% CI band (consistent with zero)
  - zero reference line

INPUT ARTIFACTS (committed):
  data/t2_search/continuum/s3_champion_combined.json   (single-alignment box-30)
  data/t2_search/continuum/offset_averaged.json        (offset means box-30)
  data/t2_search/continuum/offset_averaged_fit.json    (box-30 continuum fit)
  data/t2_search/box45/offset_averaged.json            (offset means box-45)
  data/t2_search/box45/offset_averaged_fit.json        (box-45 continuum fit)
"""
import json
import os
import numpy as np
import matplotlib.pyplot as plt
from _style import apply_style, save, OURS, OURS_DK, GRAY, ACCENT, GOOD

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DATA = os.path.join(ROOT, "data", "t2_search")


def load(p):
    with open(os.path.join(DATA, p)) as f:
        return json.load(f)


single = load("continuum/s3_champion_combined.json")
off30 = load("continuum/offset_averaged.json")
fit30 = load("continuum/offset_averaged_fit.json")
off45 = load("box45/offset_averaged.json")
fit45 = load("box45/offset_averaged_fit.json")

apply_style()
fig, ax = plt.subplots(figsize=(7.4, 5.0))

# --- zero reference line ---
ax.axhline(0.0, color=ACCENT, lw=1.1, ls="--", zorder=1)
ax.text(83.5, 0.0002, "zero margin", color=ACCENT, fontsize=8.5, va="bottom", ha="right")

# --- box-30 single-alignment points ---
ns_s = [r["Ns"] for r in single["resolutions"]]
m_s = [r["margin_utility"] for r in single["resolutions"]]
ax.scatter(ns_s, m_s, s=26, facecolor="white", edgecolor=GRAY, linewidth=1.2,
           zorder=3, label="_")
ax.text(ns_s[0] - 0.5, m_s[0] + 0.0006, "box-30 single-alignment",
        color=GRAY, fontsize=8.5, ha="left", va="bottom")

# --- box-30 offset-averaged means +/- SE ---
ns30 = np.array([r["Ns"] for r in off30["resolutions"]], float)
m30 = np.array([r["margin_utility"] for r in off30["resolutions"]])
se30 = np.array([r["margin_std"] / np.sqrt(r["n_offsets"]) for r in off30["resolutions"]])
ax.errorbar(ns30, m30, yerr=se30, fmt="o", color=OURS, ms=5.5, capsize=2.5,
            lw=1.4, zorder=5)

# --- box-30 continuum fit (inv2: a/Ns^2 + c) with CI band ---
a30 = fit30["fits"]["inv2"]["params"][0]
c30 = fit30["fits"]["inv2"]["c"]
ci30 = fit30["ci95"]  # residual-scaled reported interval
xx = np.linspace(24, 90, 200)
y30 = a30 / xx**2 + c30
ax.plot(xx, y30, color=OURS, lw=1.8, zorder=4)
ax.fill_between([82, 90], ci30[0], ci30[1], color=OURS, alpha=0.16, zorder=2)
ax.plot([82, 90], [c30, c30], color=OURS, lw=1.6, zorder=4)
ax.text(90.3, c30, f"box-30 c=+{c30:.4f}\n95% CI [+{ci30[0]:.4f}, +{ci30[1]:.4f}]",
        color=OURS_DK, fontsize=8.3, va="center", ha="left")

# --- box-45 offset-averaged means +/- SE ---
ns45 = np.array([r["Ns"] for r in off45["resolutions"]], float)
m45 = np.array([r["margin_utility"] for r in off45["resolutions"]])
se45 = np.array([r["margin_std"] / np.sqrt(r["n_offsets"]) for r in off45["resolutions"]])
ax.errorbar(ns45, m45, yerr=se45, fmt="s", color=GRAY, ms=5.5, capsize=2.5,
            lw=1.4, zorder=5, markerfacecolor="white", markeredgewidth=1.4)

# --- box-45 continuum fit with CI band (consistent with zero) ---
a45 = fit45["fits"]["inv2"]["params"][0]
c45 = fit45["fits"]["inv2"]["c"]
ci45 = fit45["ci95"]
y45 = a45 / xx**2 + c45
ax.plot(xx, y45, color=GRAY, lw=1.8, ls=(0, (5, 2)), zorder=4)
ax.fill_between([82, 90], ci45[0], ci45[1], color=GRAY, alpha=0.20, zorder=2)
ax.plot([82, 90], [c45, c45], color=GRAY, lw=1.6, zorder=4)
ax.text(90.3, c45 - 0.0016,
        f"box-45 c=+{c45:.4f}\n95% CI [{ci45[0]:.4f}, +{ci45[1]:.4f}]",
        color="#4d4d4d", fontsize=8.3, va="center", ha="left")

# direct labels for the two offset series
ax.text(41, 0.0125, "box-30 offset-averaged", color=OURS_DK, fontsize=9,
        ha="left", va="bottom", fontweight="bold")
ax.text(61, -0.0028, "box-45 offset-averaged\n(unclipped falsifier domain)",
        color="#4d4d4d", fontsize=9, ha="center", va="top")

# highlight the surviving Ns=73 box-45 point
ax.annotate("Ns=73: +0.0019 +/- 0.0003\n(small positive trend survives)",
            xy=(73, m45[-1]), xytext=(66, 0.0075),
            color=GOOD, fontsize=8.2, ha="center",
            arrowprops=dict(arrowstyle="->", color=GOOD, lw=1.1))

ax.set_xlim(23, 105)
ax.set_ylim(-0.006, 0.021)
ax.set_xlabel("grid resolution  Ns  (points per axis)")
ax.set_ylabel("utility margin  (stock - candidate),  dimensionless log-violation / m$^3$")
ax.set_title("Case study: the per-payload margin under domain unclipping",
             loc="left", fontweight="bold")

save(fig, os.path.join(os.path.dirname(__file__), "fig1.png"))
