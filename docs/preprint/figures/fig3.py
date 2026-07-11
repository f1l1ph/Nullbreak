"""
fig3 — Bobrick-Martire mechanism decomposition.

Left panel: NEC_min vs shell mass, TOV (self-consistent pressure+lapse)
vs no-TOV (bare mass). Opposite monotonicity -- the -47% reduction is a
property of the TOV matter structure, not of mass per se.

Right panel: NEC_min vs interior lapse parameter A (modified_time family).
Convex, global minimum EXACTLY at A=1 (the unmodified point): isolated
interior time dilation strictly increases the violation in either direction.

DATA: hardcoded from committed diary tables (real container measurements).
  TOV / no-TOV mass sweep: diary/2026-07-10-tov-warpshell.md
    (fixed geometry R1=5, R2=8, v=0.1, Ns=17; NEC_min in J/m^3)
  lapse sweep: diary/2026-07-10-bm-modified-time.md
    (Ns=17, confirmed Ns=21; NEC_min in J/m^3; min at A=1.0)
  Endpoint summary also in preprint.md v8 Sec 3.4.
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from _style import apply_style, save, OURS, OURS_DK, GRAY, GRAY_DK, ACCENT

# --- TOV native mass sweep (diary/2026-07-10-tov-warpshell.md) ---
tov_M = np.array([1e25, 1e26, 4.5e26, 1e27, 2e27])
tov_NEC = np.array([-1.56e41, -1.51e41, -1.34e41, -1.11e41, -0.83e41])

# --- no-TOV (bare mass) approximation, same diary table ---
noT_M = np.array([0.0, 2e26, 5e26, 1e27])
noT_NEC = np.array([-8.04e40, -2.19e41, -5.79e41, -8.80e41])

# --- modified_time lapse sweep (diary/2026-07-10-bm-modified-time.md) ---
A = np.array([0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 4.0])
A_NEC = np.array([-3.2e41, -1.9e41, -1.0e41, -2.8e40, -7.5e40, -1.1e41, -1.5e41])

apply_style()
fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.6, 4.5))

# plot NEC_min in units of 1e41 J/m^3 for readability
axL.plot(tov_M / 1e27, tov_NEC / 1e41, "o-", color=OURS, ms=6, zorder=5)
axL.plot(noT_M / 1e27, noT_NEC / 1e41, "s--", color=GRAY, ms=6, zorder=4,
         markerfacecolor="white", markeredgewidth=1.3)

axL.text(1.0, -0.72, "TOV (mass + self-consistent\npressure + lapse):\nmass HELPS, -47%",
         color=OURS_DK, fontsize=8.6, ha="left", va="top", fontweight="bold")
axL.text(0.55, -6.6, "bare shell mass\n(no pressure):\nmass HURTS",
         color=GRAY_DK, fontsize=8.6, ha="left", va="center")

axL.axhline(0, color="#999", lw=0.8)
axL.set_xlabel("shell mass  M  (10$^{27}$ kg)")
axL.set_ylabel("NEC minimum  (10$^{41}$ J m$^{-3}$;  more negative = worse)")
axL.set_title("(a)  mass mechanism: pressure structure flips the sign",
              loc="left", fontsize=10)
axL.set_ylim(-9.3, 0.4)

# --- right panel: lapse convexity ---
axR.plot(A, A_NEC / 1e41, "o-", color=OURS, ms=6, zorder=5)
# mark the minimum at A=1
imin = int(np.argmax(A_NEC))  # least negative = global max of NEC_min = the minimum-violation point
axR.scatter([A[imin]], [A_NEC[imin] / 1e41], s=150, facecolor="none",
            edgecolor=ACCENT, linewidth=2.0, zorder=6)
axR.annotate("minimum violation\nexactly at A=1\n(unmodified metric)",
             xy=(1.0, A_NEC[imin] / 1e41), xytext=(1.9, -0.55),
             color=ACCENT, fontsize=8.6, ha="left", va="center",
             arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.1))
axR.axhline(0, color="#999", lw=0.8)
axR.set_xlabel("interior lapse parameter  A   ($\\alpha_{int}=1/A$)")
axR.set_ylabel("NEC minimum  (10$^{41}$ J m$^{-3}$)")
axR.set_title("(b)  isolated time dilation: convex, strictly hurts",
              loc="left", fontsize=10)
axR.set_ylim(-3.6, 0.3)

save(fig, os.path.join(os.path.dirname(__file__), "fig3.png"))
