"""
fig5 — Pipeline / verification-gates diagram (pure matplotlib, no data).

Boxes-and-arrows of the optimization loop:
  family constructor -> WF Einstein solve -> EC maps + payload volume
  -> objective -> CMA-ES  (loop back to constructor)
with the five verification gates (anchors, common-grid, continuum,
domain, QI) drawn as gates the loop's output must pass.
"""
import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from _style import apply_style, save, OURS, OURS_DK, GRAY, GRAY_DK, ACCENT, GOOD

apply_style()
fig, ax = plt.subplots(figsize=(9.6, 5.4))
ax.set_xlim(0, 100)
ax.set_ylim(0, 60)
ax.axis("off")
ax.grid(False)


def box(x, y, w, h, text, fc, ec, tc="white", fs=9.2, weight="bold"):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.6",
                       linewidth=1.4, edgecolor=ec, facecolor=fc, zorder=3)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color=tc, fontsize=fs, fontweight=weight, zorder=4)
    return (x, y, w, h)


def arrow(x1, y1, x2, y2, color=GRAY_DK, style="-|>", lw=1.6, rad=0.0):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                        mutation_scale=14, color=color, lw=lw,
                        connectionstyle=f"arc3,rad={rad}", zorder=2)
    ax.add_patch(a)


# --- main loop (top row) ---
y0 = 40
b1 = box(2, y0, 17, 11, "metric-family\nconstructor\n(<=4 params)", OURS, OURS_DK)
b2 = box(23, y0, 15, 11, "Warp Factory\nEinstein solve\n(Octave)", OURS, OURS_DK)
b3 = box(42, y0, 17, 11, "EC maps +\npayload volume V", OURS, OURS_DK)
b4 = box(63, y0, 15, 11, "objective\n(util / intensity)", OURS, OURS_DK)
b5 = box(82, y0, 15, 11, "CMA-ES\n(seeded)", OURS, OURS_DK)

arrow(19, y0 + 5.5, 23, y0 + 5.5)
arrow(38, y0 + 5.5, 42, y0 + 5.5)
arrow(59, y0 + 5.5, 63, y0 + 5.5)
arrow(78, y0 + 5.5, 82, y0 + 5.5)
# feedback loop CMA-ES -> constructor
arrow(89.5, y0, 10.5, y0, color=OURS_DK, rad=-0.32, lw=1.6)
ax.text(50, y0 - 5.5, "seeded search loop  (>1,500 solver evals, 0 failures, 2-core hardware)",
        ha="center", va="center", color=OURS_DK, fontsize=8.8, style="italic")

# --- candidate output feeds the gates ---
arrow(70.5, y0, 70.5, 27, color=GRAY_DK, lw=1.6)
ax.text(72, 30, "candidate optimum", ha="left", va="center",
        color=GRAY_DK, fontsize=8.6, style="italic")

# --- verification gates (bottom row) ---
yg = 12
gates = [
    ("anchor\n(stock / analytic)", "reproduces known\nresult bit-level"),
    ("common-grid\n+ continuum", "strict at 2 res;\nNs->inf CI"),
    ("time-dependence", "live derivs leave\nmargin invariant"),
    ("DOMAIN\nfalsifier", "unclipped box:\nFIRED at full\nmagnitude"),
    ("QI gate\n(Ford-Roman)", "semiclassical\nrealizability"),
]
gx = 3
gw = 17
gap = 2.5
for i, (title, sub) in enumerate(gates):
    x = gx + i * (gw + gap)
    fc = ACCENT if "DOMAIN" in title else GOOD
    box(x, yg, gw, 9, title, fc, fc, fs=8.8)
    ax.text(x + gw / 2, yg - 3.2, sub, ha="center", va="top",
            color="#444", fontsize=7.6, weight="normal")
    if i > 0:
        arrow(gx + (i - 1) * (gw + gap) + gw, yg + 4.5, x, yg + 4.5,
              color=GRAY, lw=1.2)

# funnel candidate into first gate
arrow(70.5, 27, 12, yg + 9, color=GRAY_DK, lw=1.4, rad=0.15)

ax.text(50, 57, "NULLBREAK T2 optimization pipeline with verification gates",
        ha="center", va="center", fontsize=12, fontweight="bold", color="#222")
ax.text(50, 2.5,
        "A claim is reported only if it clears every gate; the domain falsifier "
        "fired at full magnitude on the case-study result.",
        ha="center", va="center", fontsize=8.4, style="italic", color=ACCENT)

save(fig, os.path.join(os.path.dirname(__file__), "fig5.png"))
