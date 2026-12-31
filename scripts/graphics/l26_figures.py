#!/usr/bin/env python3
"""L26 figures: the electrostatics lab's pre-brief.

    L26-grid-sum.svg    a row of point charges, the grid the code fills, and
                        the field at one grid point
    L26-trap-plane.svg  the grid's plane from above: the two derivatives a
                        grid in one plane can take
    L26-trap-side.svg   the same plane edge-on: E has no z component in the
                        plane and gains one above and below it
    L26-relax.svg       the coax cross section on a grid, with one point and
                        the four neighbors it is the average of
    L26-gauss.svg       the coax cross section with a square contour around
                        the inner conductor and the field that crosses it

Module 2's colors: the field is teal, and the surface, the contour, or the
one thing a frame points at is purple. A positive charge is red, which is the
usual convention; nothing else is red.

Labels are plain Unicode (see CLAUDE.md); the lab page does the explaining.

    python3 scripts/graphics/l26_figures.py   ->   book/extras/viz/img/L26-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, RED, GRAY, INK = "#004a85", "#0067b9", "#b01e24", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the surface, the contour, or the thing the frame points at
TEAL = "#0b6b7d"      # the field
FADE = "#b9c2cc"
METAL = "#9aa8b6"
FILL = "#e3edf6"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

A, B = 0.405, 1.475   # RG-58's conductor radii, mm

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def lab(ax, x, y, base, sub="", size=15, color=INK, ha="center", va="center", italic=True, bold=False):
    """A symbol with an optional subscript, in plain text (see l03_figures.py)."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va,
                fontstyle="italic" if italic else "normal",
                fontweight="bold" if bold else "normal", zorder=8)
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va, zorder=8)
    return t


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def arrow(ax, p0, p1, color=INK, lw=1.8, ms=16, alpha=1.0, z=3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, alpha=alpha,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0, zorder=z))


def frame(size, xlim, ylim):
    fig, ax = plt.subplots(figsize=size)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def plus(ax, x, y, r=0.2, size=13):
    ax.add_patch(Circle((x, y), r, fc=RED, ec="none", zorder=6))
    ax.text(x, y, "+", color="white", fontsize=size, fontweight="bold", ha="center", va="center_baseline",
            zorder=7)


# ---------------------------------------------------------------------------
def grid_sum():
    """A line of charge as a row of point charges. The code finds E at every
    grid point at once; one point shows the vector from one charge to it."""
    fig, ax = frame((6.0, 4.6), (-4.3, 4.3), (-1.1, 5.3))
    qx = np.arange(-2.5, 2.6, 1.0)                       # six charges on y = 0
    gx, gy = np.meshgrid(np.arange(-3.5, 3.6, 1.0), np.arange(0.5, 4.6, 1.0))
    ex, ey = np.zeros_like(gx), np.zeros_like(gy)
    for x in qx:
        rx, ry = gx - x, gy
        r3 = np.hypot(rx, ry) ** 3
        ex += rx / r3; ey += ry / r3
    mag = np.hypot(ex, ey)
    ux, uy = ex / mag, ey / mag
    P = (1.5, 2.5)
    LABEL = (-0.55, 1.95)                                # r − r_n sits here, so no faint arrow does
    for x, y, dx, dy in zip(gx.ravel(), gy.ravel(), ux.ravel(), uy.ravel()):
        here = (abs(x - P[0]) < 0.01 and abs(y - P[1]) < 0.01)
        ax.add_patch(Circle((x, y), 0.07, fc=GRAY, ec="none", zorder=4))
        if here or np.hypot(x - LABEL[0], y - LABEL[1]) < 0.8 or np.hypot(x - 2.0, y - 3.6) < 0.75:
            continue
        arrow(ax, (x, y), (x + 0.55 * dx, y + 0.55 * dy), color=TEAL, lw=1.3, ms=10, alpha=0.4, z=2)
    for x in qx:
        plus(ax, x, 0.0)
    # the nth charge, the vector from it to the point, and the field there
    n = (-1.5, 0.0)
    arrow(ax, n, P, color=PURPLE, lw=2.4, ms=18, z=5)
    i = np.argmin(np.hypot(gx - P[0], gy - P[1]))
    d = np.array([ux.ravel()[i], uy.ravel()[i]])
    arrow(ax, P, (P[0] + 1.5 * d[0], P[1] + 1.5 * d[1]), color=TEAL, lw=2.8, ms=20, z=6)
    ax.add_patch(Circle(P, 0.12, fc=INK, ec="none", zorder=7))
    lab(ax, P[0] + 1.5 * d[0] + 0.3, P[1] + 1.5 * d[1] + 0.1, "E", size=19, color=TEAL, italic=False,
        bold=True, ha="left")
    lab(ax, LABEL[0] + 0.35, LABEL[1], "r − r", "n", size=17, color=PURPLE, italic=False, bold=True, ha="right")
    lab(ax, -1.5, -0.65, "q", "n", size=17, color=RED)
    save(fig, "L26-grid-sum.svg")


# ---------------------------------------------------------------------------
def trap_plane():
    """The grid's plane from above. At a grid point the code can take a
    difference along x and a difference along y."""
    fig, ax = frame((4.4, 3.7), (-3.2, 3.2), (-2.6, 2.7))
    g = np.arange(-2.5, 2.6, 1.0)
    for x in np.arange(-2.5, 2.6, 1.0):
        for y in g[(g > -2.6) & (g < 2.6)]:
            ax.add_patch(Circle((x, y), 0.07, fc=GRAY, ec="none", zorder=3))
    plus(ax, 0, 0, r=0.24, size=14)
    for ang in np.radians([30, 150, 210, 270, 330, 90]):
        c, s = np.cos(ang), np.sin(ang)
        arrow(ax, (0.42 * c, 0.42 * s), (1.25 * c, 1.25 * s), color=TEAL, lw=2.0, ms=14)
    P = np.array([1.5, 1.5])
    for d in ((1, 0), (0, 1)):
        d = np.array(d, float)
        ax.plot(*zip(P - d, P + d), color=PURPLE, lw=2.6, zorder=4, solid_capstyle="butt")
        for q in (P - d, P + d):
            ax.add_patch(Circle(q, 0.13, fc=PURPLE, ec="none", zorder=5))
    ax.add_patch(Circle(P, 0.13, fc=INK, ec="none", zorder=6))
    lab(ax, 2.72, 1.5, "x", size=18, color=PURPLE, ha="left")
    lab(ax, 1.78, 2.5, "y", size=18, color=PURPLE, ha="left")
    lab(ax, -1.25, -1.05, "E", size=18, color=TEAL, italic=False, bold=True)
    save(fig, "L26-trap-plane.svg")


def trap_side():
    """The plane edge-on. In the plane E has no z component; a step above or
    below gives it one."""
    fig, ax = frame((4.9, 3.7), (-2.9, 4.2), (-2.6, 2.7))
    ax.plot([-2.7, 2.9], [0, 0], color=PURPLE, lw=3.0, zorder=2, solid_capstyle="butt")
    arrow(ax, (-2.3, -2.0), (-2.3, 2.3), color=GRAY, lw=1.3, ms=13)
    lab(ax, -2.3, 2.48, "z", size=18, color=GRAY, va="bottom")
    lab(ax, -1.1, 0.3, "z = 0", size=15, color=PURPLE, italic=False, va="bottom")
    plus(ax, 0, 0, r=0.24, size=14)
    for z in (1.4, 0.0, -1.4):
        p = np.array([1.5, z])
        u = p / np.hypot(*p)
        ax.plot([0.3 * u[0], p[0]], [0.3 * u[1], p[1]], color=FADE, lw=1.2, ls=(0, (4, 3)), zorder=1)
        arrow(ax, p, p + 1.15 * u, color=TEAL, lw=2.6, ms=18, z=5)
        ax.add_patch(Circle(p, 0.11, fc=INK, ec="none", zorder=6))
    for y, rel in ((2.2, "> 0"), (0.0, "= 0"), (-2.2, "< 0")):
        lab(ax, 3.02, y, "E", "z", size=16, color=TEAL, ha="left")
        ax.text(3.5, y, rel, fontsize=16, color=TEAL, ha="left", va="center")
    save(fig, "L26-trap-side.svg")


# ---------------------------------------------------------------------------
def coax(ax, ring=0.3):
    ax.add_patch(Circle((0, 0), B + ring, fc=METAL, ec=INK, lw=1.2, zorder=1))
    ax.add_patch(Circle((0, 0), B, fc=FILL, ec=INK, lw=1.2, zorder=1))
    ax.add_patch(Circle((0, 0), A, fc=METAL, ec=INK, lw=1.2, zorder=4))


def relax():
    """RG-58's cross section on a grid. The conductors hold their voltages,
    and each point between them is the average of its four neighbors."""
    fig, ax = frame((5.6, 5.6), (-1.85, 1.85), (-1.85, 1.85))
    coax(ax)
    h = B / 6
    k = np.arange(-6, 7)
    for i in k:
        for j in k:
            r = np.hypot(i * h, j * h)
            if A + 0.04 < r < B - 0.04:
                ax.add_patch(Circle((i * h, j * h), 0.03, fc=GRAY, ec="none", zorder=3))
    p = np.array([3 * h, 2 * h])
    for d in ((h, 0), (-h, 0), (0, h), (0, -h)):
        q = p + np.array(d)
        ax.plot(*zip(p, q), color=PURPLE, lw=2.4, zorder=5)
        ax.add_patch(Circle(q, 0.07, fc=PURPLE, ec="none", zorder=6))
    ax.add_patch(Circle(p, 0.075, fc=INK, ec="none", zorder=7))
    ax.text(0, 0, "1 V", fontsize=16, ha="center", va="center", zorder=8)
    ax.text(0, B + 0.15, "0 V", fontsize=15, ha="center", va="center", zorder=8)
    save(fig, "L26-relax.svg")


def gauss():
    """A square contour around the inner conductor, and the field that
    crosses it on the way to the shield."""
    fig, ax = frame((5.6, 5.6), (-1.85, 1.85), (-1.85, 1.85))
    coax(ax)
    for ang in np.radians(np.arange(0, 360, 45) + 22.5):
        c, s = np.cos(ang), np.sin(ang)
        arrow(ax, ((A + 0.03) * c, (A + 0.03) * s), ((B - 0.05) * c, (B - 0.05) * s), color=TEAL,
              lw=1.8, ms=15, z=3)
    s = 0.7
    ax.plot([s, s, -s, -s, s], [-s, s, s, -s, -s], color=PURPLE, lw=2.8, ls=(0, (5, 2.5)), zorder=5)
    # one element of the contour and its outward normal
    ax.plot([s, s], [-0.14, 0.14], color=PURPLE, lw=6.0, zorder=6, solid_capstyle="butt")
    arrow(ax, (s, 0.0), (s + 0.5, 0.0), color=PURPLE, lw=2.6, ms=18, z=7)
    lab(ax, s + 0.33, 0.2, "n̂ dℓ", size=15, color=PURPLE, italic=False, bold=True)
    lab(ax, 0.0, 1.2, "E", size=19, color=TEAL, italic=False, bold=True)
    for ang in np.radians(np.arange(0, 360, 45)):
        ax.text(0.27 * np.cos(ang), 0.27 * np.sin(ang), "+", color=RED, fontsize=12, fontweight="bold",
                ha="center", va="center_baseline", zorder=8)
    lab(ax, 0.0, -0.01, "ρ", "ℓ", size=15, color=RED)
    save(fig, "L26-gauss.svg")


FIGS = {"grid-sum": grid_sum, "trap-plane": trap_plane, "trap-side": trap_side,
        "relax": relax, "gauss": gauss}

if __name__ == "__main__":
    for key in (sys.argv[1:] or FIGS):
        FIGS[key]()
