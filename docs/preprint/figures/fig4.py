"""
fig4 — Ford-Roman QI compliance plane.

Log-log plane of wall thickness Delta (m) vs peak Eulerian energy
density |T00| (J/m^3). The Ford-Roman compliance frontier is the locus
|T00| = A * (v c)^4 / Delta^4  (slope -4 in log-log), where the sampling
time is the wall-crossing time tau = Delta/(v c) and
A = 3.7178e-62 J m^-3 s^4 is the Lorentzian-sampled massless-scalar
constant. Configurations ON or BELOW the frontier are QI-compliant;
our two optima sit ~10^18 wall-thicknesses to the RIGHT of it.

DATA: hardcoded from docs/qi-analysis.md (v=0.1c).
  lentz champion : Delta=0.424 m, |T00|=2.2105e40 J/m^3, compliant wall 1.08e-18 m
  gen_alcubierre : Delta=4.20 m,  |T00|=2.2010e39 J/m^3, compliant wall 1.92e-18 m
  QI constant    : rho_QI = -3.7178e-62 / tau^4  (qi-analysis.md Sec 1.1)
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from _style import apply_style, save, OURS, OURS_DK, GRAY, GRAY_DK, ACCENT

A = 3.7178e-62          # J m^-3 s^4  (Lorentzian massless scalar, qi-analysis Sec 1.1)
c = 2.99792458e8
v = 0.1
vc = v * c

# frontier: |T00|_max(Delta) = A * (vc)^4 / Delta^4
Delta = np.logspace(-19, 1.0, 400)
T00_frontier = A * vc**4 / Delta**4

# our optima (qi-analysis.md Sec 3.1 / 3.2)
opt = [
    ("optimized Lentz", 0.424, 2.2105e40, 1.08e-18, OURS),
    ("gen_alcubierre", 4.20, 2.2010e39, 1.92e-18, OURS_DK),
]

apply_style()
fig, ax = plt.subplots(figsize=(7.4, 5.2))

ax.plot(Delta, T00_frontier, color=GRAY_DK, lw=1.8, zorder=3)
ax.text(2.5e-18, A * vc**4 / (2.5e-18)**4 * 3, "Ford-Roman compliance frontier\n|T00| = A (v c)$^4$ / $\\Delta^4$",
        color=GRAY_DK, fontsize=8.6, rotation=-38, rotation_mode="anchor",
        ha="left", va="bottom")

# compliant region hint
ax.text(3e-4, 1e6, "QI-COMPLIANT\n(below frontier)", color=GRAY, fontsize=9,
        ha="center", va="center")
ax.text(3e-2, 1e46, "QI-FORBIDDEN\n(above frontier)", color=ACCENT, fontsize=9,
        ha="center", va="center")

for name, d, t00, dcomp, col in opt:
    ax.scatter([d], [t00], s=90, color=col, zorder=6, edgecolor="white", linewidth=1.1)
    ax.text(d, t00 * 2.5, name, color=col, fontsize=9, ha="center", va="bottom",
            fontweight="bold")
    # compliant-wall marker on the frontier at same density
    ax.scatter([dcomp], [t00], s=42, facecolor="white", edgecolor=col,
               linewidth=1.4, zorder=6)
    # gap arrow (horizontal, at fixed density)
    ax.annotate("", xy=(d * 0.6, t00), xytext=(dcomp * 1.6, t00),
                arrowprops=dict(arrowstyle="<->", color=col, lw=1.0, alpha=0.7))

# annotate the ~1e18 gap
ax.text(3e-10, 2.2105e40 * 0.28,
        "wall too thick by\n~3.9x10$^{17}$ (Lentz)\n~2.2x10$^{18}$ (gen_alc)",
        color=ACCENT, fontsize=8.6, ha="center", va="top")

ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(1e-19, 1e1)
ax.set_ylim(1e-6, 1e50)
ax.set_xlabel("bubble-wall thickness  $\\Delta$  (m)")
ax.set_ylabel("peak Eulerian energy density  |T$^{00}$|  (J m$^{-3}$)")
ax.set_title("Every optimum is QI-forbidden by 10$^{70}$-10$^{73}$ at v=0.1c",
             loc="left", fontweight="bold")

save(fig, os.path.join(os.path.dirname(__file__), "fig4.png"))
