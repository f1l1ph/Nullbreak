"""Shared figure style for the NULLBREAK preprint figures.

Style rules (from the figure spec):
- one hue for our-family series: blue #2a78d6
- neutral gray for baselines / references
- direct labels over legends where <= 4 series
- no dual axes; every axis labeled with units; grid recessive
"""

import matplotlib as mpl
import matplotlib.pyplot as plt

OURS = "#2a78d6"      # our-family series
OURS_DK = "#17457f"   # darker shade for a second our-series
GRAY = "#8a8a8a"      # baselines / references
GRAY_DK = "#4d4d4d"
ACCENT = "#d1495b"    # sparingly, for falsifier / zero-line emphasis
GOOD = "#3a9d63"      # green, for "survives" annotations


def apply_style():
    mpl.rcParams.update({
        "figure.dpi": 130,
        "savefig.dpi": 160,
        "font.size": 10.5,
        "font.family": "DejaVu Sans",
        "axes.titlesize": 11.5,
        "axes.labelsize": 10.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": "#dddddd",
        "grid.linewidth": 0.6,
        "axes.axisbelow": True,
        "legend.frameon": False,
        "lines.linewidth": 1.8,
        "figure.autolayout": False,
    })


def save(fig, path):
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    print("wrote", path)
    # publication-quality vector sibling alongside every raster output
    import os
    svg = os.path.splitext(path)[0] + ".svg"
    fig.savefig(svg, bbox_inches="tight", facecolor="white")
    print("wrote", svg)
