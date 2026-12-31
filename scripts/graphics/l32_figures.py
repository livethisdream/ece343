#!/usr/bin/env python3
"""L32 figures: the Magnetostatics Lab's pre-brief.

    L32-sum.svg      a straight wire split into pieces: one piece's current
                     element at its center, R from it to the field point, and
                     the field there
    L32-hall.svg     a Hall slab: the bias current along it, B through its
                     face, the charge piled up on its edges, and the Hall
                     voltage across its width
    L32-setup.svg    side view of the bench: the coil wound on its tube with
                     its leads, the Hall sensor on the coil's axis at distance
                     z, and the ruler it slides on
    L32-prelab.svg   the pre-lab: the coil edge-on and three points on its axis

Module 3's convention, as in l28_figures.py to l30_figures.py: the field H or
B is teal, and the current element, the loop, or the one thing a frame points
at is purple. A current is navy, with a dot for out of the page and a cross
for into it.

Labels are minimal and plain Unicode (see CLAUDE.md); vectors are bold and
upright, scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l32_figures.py   ->   book/extras/viz/img/L32-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, save  # noqa: E402
from l28_figures import into  # noqa: E402
from l29_figures import frame, wire  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the current element, the coil, or the Hall voltage
TEAL = "#0b6b7d"      # H or B
FADE = "#b9c2cc"
FILL = "#e3edf6"      # the tube, the slab
LILAC = "#ead7e6"     # the winding's fill
RULE = "#c7d2e0"


def dim(ax, p0, p1, color=GRAY, lw=1.1):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="<->", color=color, lw=lw, shrinkA=0, shrinkB=0))


# ---------------------------------------------------------------------------
def pieces():
    """The Biot-Savart law as a sum: M pieces, the k-th in purple."""
    fig, ax = frame((6.0, 5.6), (-1.9, 4.3), (-2.9, 2.95))
    Lh, M, k = 2.4, 8, 5
    edges = np.linspace(-Lh, Lh, M + 1)
    mids = 0.5 * (edges[:-1] + edges[1:])
    obs = np.array([3.4, -0.5])
    ax.plot([0, 0], [-Lh, Lh], color=NAVY, lw=4.0, solid_capstyle="butt", alpha=0.55, zorder=2)
    for z in edges:
        ax.plot([-0.16, 0.16], [z, z], color=NAVY, lw=1.6, zorder=3)
    for j, z in enumerate(mids):
        if j == k:
            continue
        ax.plot([0, obs[0]], [z, obs[1]], color=FADE, lw=1.0, zorder=1)
        ax.add_patch(Circle((0, z), 0.065, fc=NAVY, ec="none", zorder=4))
    # the k-th piece and its current element
    ax.plot([0, 0], [edges[k], edges[k + 1]], color=PURPLE, lw=7.0, solid_capstyle="butt", zorder=4)
    arrow(ax, (-0.5, edges[k] + 0.02), (-0.5, edges[k + 1] + 0.12), color=PURPLE, lw=2.4, ms=18, z=5)
    vec(ax, -0.9, mids[k] + 0.06, "I Δl", "k", size=18, color=PURPLE, ha="right")
    src = np.array([0, mids[k]])
    ax.add_patch(Circle(tuple(src), 0.085, fc="white", ec=PURPLE, lw=1.6, zorder=6))
    u = (obs - src) / np.linalg.norm(obs - src)
    arrow(ax, src + 0.1 * u, obs - 0.27 * u, color=INK, lw=2.0, ms=16, z=5)
    vec(ax, 1.9, 0.72, "R", "k", size=18, color=INK, ha="left")
    into(ax, *obs, r=0.23, lw=2.2)
    vec(ax, obs[0] + 0.36, obs[1] + 0.03, "H", size=19, color=TEAL, ha="left")
    ax.text(obs[0] + 0.1, obs[1] - 0.52, "field point", fontsize=13, color=GRAY, ha="center", va="center")
    # the current, and the count
    arrow(ax, (0, Lh + 0.02), (0, Lh + 0.5), color=NAVY, lw=2.0, ms=16)
    lab(ax, 0.22, Lh + 0.3, "I", size=17, color=NAVY, ha="left")
    ax.text(-0.5, -Lh + 0.3, "M pieces", fontsize=14, color=GRAY, ha="right", va="center")
    save(fig, "L32-sum.svg")


# ---------------------------------------------------------------------------
def P(x, y, z):
    """Oblique view: x to the right, z up, y back into the page."""
    return np.array([x + 0.62 * y, z + 0.4 * y])


def hall():
    """The Hall slab. The bias current I runs along x, B points up through
    the face, and a positive carrier drifting along x is pushed toward the
    near edge (u × B = x × z = −y), so the near edge charges positive."""
    fig, ax = frame((7.0, 3.9), (-2.5, 8.4), (-1.0, 3.9))
    Lx, w, t = 4.0, 2.4, 0.42
    top = [P(0, 0, t), P(Lx, 0, t), P(Lx, w, t), P(0, w, t)]
    front = [P(0, 0, 0), P(Lx, 0, 0), P(Lx, 0, t), P(0, 0, t)]
    right = [P(Lx, 0, 0), P(Lx, w, 0), P(Lx, w, t), P(Lx, 0, t)]
    ax.add_patch(Polygon(top, closed=True, fc=FILL, ec=GRAY, lw=1.4, zorder=2))
    ax.add_patch(Polygon(front, closed=True, fc="#cfdcea", ec=GRAY, lw=1.4, zorder=2))
    ax.add_patch(Polygon(right, closed=True, fc="#dbe5f0", ec=GRAY, lw=1.4, zorder=2))
    # the bias current, in and out along x
    y0 = w / 2
    arrow(ax, P(-3.1, y0, t / 2), P(-1.25, y0, t / 2), color=NAVY, lw=2.4, ms=18, z=5)
    arrow(ax, P(Lx + 1.45, y0, t / 2), P(Lx + 3.1, y0, t / 2), color=NAVY, lw=2.4, ms=18, z=5)
    lab(ax, *(P(-2.2, y0, t / 2) + np.array([0, 0.36])), "I", size=18, color=NAVY)
    # B up through the face
    for x in (1.7, 2.6, 3.5):
        base = P(x, 1.5, t)
        arrow(ax, base, base + np.array([0, 1.35]), color=TEAL, lw=2.4, ms=18, z=6)
        ax.add_patch(Circle(tuple(base), 0.06, fc=TEAL, ec="none", zorder=6))
    vec(ax, *(P(3.5, 1.5, t) + np.array([0.3, 1.15])), "B", size=19, color=TEAL, ha="left")
    # one carrier, its drift velocity, and its path toward the near edge
    s = np.linspace(0, 1, 30)
    path = np.array([P(0.55 + 2.2 * q, 1.05 - 0.6 * q ** 2, t) for q in s])
    ax.plot(path[:, 0], path[:, 1], color=NAVY, lw=1.6, ls=(0, (3, 2)), zorder=4)
    arrow(ax, path[-4], path[-1], color=NAVY, lw=0.1, ms=14, z=4)
    ax.add_patch(Circle(tuple(path[0]), 0.1, fc=NAVY, ec="none", zorder=5))
    vec(ax, *(path[0] + np.array([0.42, 0.3])), "u", size=17, color=NAVY)
    # the piled-up charge
    for x in np.linspace(0.45, 3.55, 6):
        ax.text(*P(x, 0.17, t), "+", fontsize=15, color=INK, ha="center", va="center", zorder=5)
    for x in np.linspace(1.1, 3.55, 5):
        ax.text(*P(x, w - 0.17, t), "\u2212", fontsize=15, color=INK, ha="center", va="center", zorder=5)
    # the Hall voltage, across the width
    a0, a1 = P(Lx + 0.55, 0, t / 2), P(Lx + 0.55, w, t / 2)
    dim(ax, a0, a1, color=PURPLE, lw=2.2)
    lab(ax, *(0.5 * (a0 + a1) + np.array([0.12, -0.5])), "V", "H", size=19, color=PURPLE, ha="left")
    # the width and the thickness
    b0, b1 = P(-0.45, 0, t), P(-0.45, w, t)
    dim(ax, b0, b1)
    lab(ax, *(0.5 * (b0 + b1) + np.array([-0.28, 0.16])), "w", size=17, color=GRAY)
    for z in (0, t):
        ax.plot([P(1.2, 0, z)[0] - 0.0, P(1.2, 0, z)[0]], [z, z], color=GRAY, lw=1.0)
    ax.annotate("", xy=P(1.2, 0, 0), xytext=P(1.2, 0, 0) + np.array([0, -0.45]),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.1, shrinkA=0, shrinkB=0))
    ax.annotate("", xy=P(1.2, 0, t), xytext=P(1.2, 0, t) + np.array([0, 0.0001]),
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=1.1))
    lab(ax, *(P(1.2, 0, 0) + np.array([0.26, -0.3])), "t", size=17, color=GRAY)
    save(fig, "L32-hall.svg")


# ---------------------------------------------------------------------------
def setup():
    """Units are centimeters: tube radius 2, coil band 1 cm wide at z = 0.
    Drawn for the wide half of a big-figure frame."""
    fig, ax = frame((7.4, 4.6), (-4.7, 10.4), (-4.75, 4.55))
    # the tube, seen from the side; it ends at the coil
    ax.add_patch(Rectangle((-4.0, -2.0), 4.5, 4.0, facecolor=FILL, edgecolor=GRAY, lw=1.2))
    # the winding: a band at the top and bottom of the tube's outline
    for y0 in (2.0, -2.35):
        ax.add_patch(Rectangle((-0.5, y0), 1.0, 0.35, facecolor=LILAC, edgecolor=PURPLE, lw=2.0, zorder=3))
    ax.plot([0, 0], [-2.0, 2.0], color=PURPLE, lw=1.0, ls=":")          # plane of the coil
    ax.text(0.85, 2.2, "N turns", ha="left", va="center", fontsize=16, color=PURPLE)
    # the leads to the supply, and the current in them
    ax.plot([-0.3, -0.3, -3.9], [2.35, 3.5, 3.5], color=NAVY, lw=1.8, zorder=2)
    ax.plot([0.3, 0.3, -3.9], [2.35, 4.2, 4.2], color=NAVY, lw=1.8, zorder=2)
    arrow(ax, (-3.3, 3.5), (-2.1, 3.5), color=NAVY, lw=1.8, ms=16)
    arrow(ax, (-2.1, 4.2), (-3.3, 4.2), color=NAVY, lw=1.8, ms=16)
    lab(ax, -1.45, 3.86, "I", size=17, color=NAVY)
    # the axis
    ax.plot([-4.5, 9.4], [0, 0], color=GRAY, lw=1.0, ls="--")
    lab(ax, 9.6, 0.0, "z", size=17, color=GRAY, ha="left")
    # the sensor on the axis
    zs = 5.0
    ax.add_patch(Rectangle((zs - 0.17, -0.55), 0.34, 1.1, facecolor=GRAY, edgecolor=INK, lw=1.0, zorder=4))
    ax.text(zs, 0.9, "Hall sensor", ha="center", va="bottom", fontsize=16, color=INK)
    # the ruler
    ax.add_patch(Rectangle((-0.3, -3.6), 9.0, 0.5, facecolor="white", edgecolor=GRAY, lw=1.0))
    for k in range(0, 9):
        ax.plot([k, k], [-3.1, -3.3], color=GRAY, lw=1.0)
        ax.text(k, -3.78, str(k), ha="center", va="top", fontsize=14, color=GRAY)
    ax.text(8.9, -3.35, "cm", ha="left", va="center", fontsize=14, color=GRAY)
    # dimensions: the mean radius a and the distance z
    a_mean = 2.0 + 0.35 / 2
    ax.plot([-1.7, -0.5], [a_mean, a_mean], color=GRAY, lw=1.0, ls=":")
    dim(ax, (-1.3, 0.0), (-1.3, a_mean))
    lab(ax, -1.65, 1.1, "a", size=17, color=GRAY, ha="right")
    dim(ax, (0.0, -1.3), (zs, -1.3))
    lab(ax, zs / 2, -1.75, "z", size=17, color=GRAY, va="top")
    # the field on the axis
    arrow(ax, (1.2, 0.0), (3.3, 0.0), color=TEAL, lw=2.8, ms=20)
    lab(ax, 2.15, 0.75, "B", "z", size=18, color=TEAL, italic=False, bold=True)
    save(fig, "L32-setup.svg")


def prelab():
    """The pre-lab: the coil edge-on, its current out of the page at the top
    and into it at the bottom, and three points on its axis. Open space above
    and below the axis is left for the pen."""
    fig, ax = frame((9.0, 3.4), (-2.2, 6.8), (-1.7, 1.7))
    a = 1.0                                              # 2 cm, drawn at 0.5 per cm
    ax.plot([0, 0], [-a, a], color=PURPLE, lw=1.4, ls=":")
    wire(ax, 0, a, out=True, r=0.15, color=PURPLE)
    wire(ax, 0, -a, out=False, r=0.15, color=PURPLE)
    ax.text(0.0, a + 0.3, "N turns", ha="center", va="bottom", fontsize=14, color=PURPLE)
    dim(ax, (-0.45, 0.0), (-0.45, a))
    lab(ax, -0.68, a / 2, "a", size=17, color=GRAY, ha="right")
    arrow(ax, (-1.6, 0), (6.3, 0), color=GRAY, lw=1.1, ms=12, z=1)
    lab(ax, 6.5, 0.0, "z", size=17, color=GRAY, ha="left")
    for zc in (0, 2, 4):
        x = zc * a / 2 * 2.0
        ax.add_patch(Circle((x, 0), 0.085, fc="white", ec=TEAL, lw=2.2, zorder=6))
        ax.text(x + (0.2 if zc == 0 else 0), -0.34, "0" if zc == 0 else f"{zc} cm", ha="center", va="top",
                fontsize=14, color=GRAY)
    arrow(ax, (4.75, 0.42), (5.75, 0.42), color=TEAL, lw=2.4, ms=17)
    vec(ax, 5.25, 0.8, "B", size=18, color=TEAL)
    save(fig, "L32-prelab.svg")


if __name__ == "__main__":
    pieces()
    hall()
    setup()
    prelab()
