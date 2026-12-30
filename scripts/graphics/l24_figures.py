#!/usr/bin/env python3
"""L24 figures: the electric boundary conditions.

    L24-components.svg  a field on each side of a boundary, split into its
                        tangential and normal components
    L24-loop.svg        the thin loop that straddles the boundary, with the
                        tangential component beside each long side
    L24-pillbox.svg     the flat Gaussian pillbox, with the normal component
                        of D through each face
    L24-both-t.svg      E on the two sides: equal tangential components
    L24-both-n.svg      D on the two sides: equal normal components
    L24-bend.svg        the field bending at a dielectric boundary, with both
                        angles from the normal
    L24-example.svg     the worked example, drawn to scale
    L24-oblique.svg     the example problem: the plane y = x and the field E1
    L24-conductor.svg   a charged conductor: no field inside, charge on the
                        surface
    L24-surface.svg     the field just outside a conductor's surface

Through the lesson the tangential component is purple and the normal
component teal, as in the steps beside each figure. The field vectors
themselves are navy. A positive charge is red, which is the usual convention;
nothing else is red. The style is Lesson 22's (l22_figures.py).

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l24_figures.py   ->   book/extras/viz/img/L24-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, FancyArrowPatch, Polygon, Arc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, RED, GRAY, INK = "#004a85", "#0067b9", "#b01e24", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the tangential component
TEAL = "#0b6b7d"      # the normal component
FADE = "#9aa8b6"      # what a figure is not about
FILL1 = "#f2f7fb"     # region 1, the lower permittivity
FILL2 = "#d6e5f2"     # region 2
METAL = "#b4bfca"     # conductor
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def lab(ax, x, y, base, sub="", size=17, color=INK, ha="center", va="center",
        italic=True, bold=False):
    """A symbol with an optional subscript, in plain text: an SVG with
    svg.fonttype 'none' cannot carry matplotlib's math fonts into a browser."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va,
                fontstyle="italic" if italic else "normal",
                fontweight="bold" if bold else "normal", zorder=6)
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72                     # base width in points
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va, zorder=6,
                fontweight="bold" if bold else "normal")
    return t


def vec(ax, x, y, name, sub="", size=17, color=INK, ha="center", va="center"):
    """A vector label: bold and upright."""
    return lab(ax, x, y, name, sub, size=size, color=color, ha=ha, va=va, italic=False, bold=True)


def arrow(ax, p0, p1, color=NAVY, lw=2.2, ls="-", ms=17, z=3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", color=color, lw=lw, linestyle=ls,
                                 mutation_scale=ms, shrinkA=0, shrinkB=0, zorder=z))


def dim(ax, p0, p1, color=GRAY, lw=1.1):
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="<->", color=color, lw=lw,
                                                      shrinkA=0, shrinkB=0))


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def regions(ax, xlim, ylim, eps=True, size=17, fill2=FILL2):
    """Region 1 above the boundary y = 0 and region 2 below it."""
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.add_patch(Rectangle((xlim[0], 0), xlim[1] - xlim[0], ylim[1], fc=FILL1, ec="none", zorder=0))
    ax.add_patch(Rectangle((xlim[0], ylim[0]), xlim[1] - xlim[0], -ylim[0], fc=fill2, ec="none", zorder=0))
    ax.plot(xlim, [0, 0], color=INK, lw=1.6, zorder=1)
    if eps:
        lab(ax, xlim[0] + 0.22, ylim[1] - 0.34, "ε", "1", ha="left", size=size)
        lab(ax, xlim[0] + 0.22, ylim[0] + 0.34, "ε", "2", ha="left", size=size)


def unit_vectors(ax, ox, oy, L=0.62, t=True):
    """n̂ from region 2 into region 1, and t̂ along the boundary."""
    arrow(ax, (ox, oy), (ox, oy + L), color=GRAY, lw=1.6, ms=13)
    vec(ax, ox, oy + L + 0.24, "n̂", size=16, color=GRAY)
    if t:
        arrow(ax, (ox, oy), (ox + L, oy), color=GRAY, lw=1.6, ms=13)
        vec(ax, ox + L - 0.05, oy - 0.3, "t̂", size=16, color=GRAY)


# ---------------------------------------------------------------------------
def components():
    """A field on each side, split into its part along the boundary (purple)
    and its part along the normal (teal). eps2 = 2 eps1, so the tangential
    parts match and the normal part halves."""
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    regions(ax, (-3.0, 3.0), (-2.3, 2.3))
    t, n1, n2 = 1.35, 1.5, 0.75
    for (x0, y0), n, s in (((-1.6, 0.3), n1, "1"), ((-1.6, -1.55), n2, "2")):
        ax.plot([x0 + t, x0 + t], [y0, y0 + n], color=FADE, lw=1.0, ls=(0, (3, 3)), zorder=2)
        ax.plot([x0, x0 + t], [y0 + n, y0 + n], color=FADE, lw=1.0, ls=(0, (3, 3)), zorder=2)
        arrow(ax, (x0, y0), (x0 + t, y0), color=PURPLE, lw=2.6)
        arrow(ax, (x0, y0), (x0, y0 + n), color=TEAL, lw=2.6)
        arrow(ax, (x0, y0), (x0 + t, y0 + n), color=NAVY, lw=2.8, ms=19, z=4)
        vec(ax, x0 + t + 0.12, y0 + n + 0.1, "E", s, color=NAVY, ha="left")
        lab(ax, x0 + t + 0.12, y0 - 0.02, "E", "t" + s, color=PURPLE, ha="left")
        lab(ax, x0 - 0.8, y0 + n * 0.62, "E", "n" + s, color=TEAL, ha="left")
    unit_vectors(ax, 1.75, 0.0)
    save(fig, "L24-components.svg")


def loop():
    """The path a, b, c, d around the boundary, with the tangential component
    of the field beside each long side."""
    fig, ax = plt.subplots(figsize=(6.0, 4.4))
    regions(ax, (-3.0, 3.0), (-2.2, 2.2))
    x0, x1, h = -1.7, 1.5, 1.3
    a, b, c, d = (x0, h / 2), (x1, h / 2), (x1, -h / 2), (x0, -h / 2)
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        ax.plot([p[0], q[0]], [p[1], q[1]], color=NAVY, lw=2.2, zorder=2, solid_capstyle="round")
        e = (0.14 * np.sign(q[0] - p[0]), 0.14 * np.sign(q[1] - p[1]))
        arrow(ax, (mid[0] - e[0], mid[1] - e[1]), (mid[0] + e[0], mid[1] + e[1]), color=NAVY, lw=0.1, ms=20)
    for (px, py), name, dx, dy in ((a, "a", -0.2, 0.2), (b, "b", 0.2, 0.2), (c, "c", 0.2, -0.22), (d, "d", -0.2, -0.22)):
        ax.plot(px, py, "o", color=NAVY, ms=5, zorder=4)
        lab(ax, px + dx, py + dy, name, size=17, color=NAVY)
    # the tangential components: equal, one beside each long side
    for y, s in ((h / 2 + 0.42, "1"), (-h / 2 - 0.42, "2")):
        arrow(ax, (-0.95, y), (0.45, y), color=PURPLE, lw=2.8, ms=19)
        lab(ax, 0.6, y, "E", "t" + s, color=PURPLE, ha="left", size=18)
    dim(ax, (x0, -1.72), (x1, -1.72))
    lab(ax, (x0 + x1) / 2, -1.95, "W", color=GRAY)
    dim(ax, (x0 - 0.5, -h / 2), (x0 - 0.5, h / 2))
    lab(ax, x0 - 0.72, 0.3, "h", color=GRAY)
    unit_vectors(ax, 2.15, 0.0)
    save(fig, "L24-loop.svg")


def pillbox():
    """A short cylinder with one flat face in each region. The normal
    component of D through each face is teal; the plus signs are the surface
    charge on the boundary."""
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    regions(ax, (-3.0, 3.0), (-2.3, 2.3))
    cx, w, h, e = -0.35, 3.0, 1.3, 0.5
    for x in np.arange(-2.75, 2.3, 0.36):
        ax.text(x, 0.0, "+", color=RED, fontsize=14, fontweight="bold", ha="center", va="center", zorder=3)
    for s in (-1, 1):
        ax.plot([cx + s * w / 2] * 2, [-h / 2, h / 2], color=NAVY, lw=2.0, zorder=2)
    ax.add_patch(Ellipse((cx, h / 2), w, e, fc="#ffffff55", ec=NAVY, lw=2.0, zorder=2))
    ax.add_patch(Arc((cx, -h / 2), w, e, theta1=180, theta2=360, ec=NAVY, lw=2.0, zorder=2))
    ax.add_patch(Arc((cx, -h / 2), w, e, theta1=0, theta2=180, ec=NAVY, lw=1.2, ls=(0, (4, 3)), zorder=2))
    lab(ax, cx + w / 2 + 0.14, h / 2 + 0.3, "ΔA", color=NAVY, ha="left")
    dim(ax, (cx - w / 2 - 0.32, -h / 2), (cx - w / 2 - 0.32, h / 2))
    lab(ax, cx - w / 2 - 0.52, 0.34, "h", color=GRAY)
    # outward normals of the two faces
    arrow(ax, (cx - 0.75, h / 2), (cx - 0.75, h / 2 + 0.62), color=GRAY, lw=1.6, ms=13)
    vec(ax, cx - 0.95, h / 2 + 0.52, "n̂", size=16, color=GRAY, ha="right")
    arrow(ax, (cx - 0.75, -h / 2 - 0.25), (cx - 0.75, -h / 2 - 0.87), color=GRAY, lw=1.6, ms=13)
    vec(ax, cx - 0.95, -h / 2 - 0.72, "−n̂", size=16, color=GRAY, ha="right")
    # the normal components of D
    arrow(ax, (cx + 0.55, h / 2), (cx + 0.55, h / 2 + 1.25), color=TEAL, lw=2.8, ms=19)
    lab(ax, cx + 0.72, h / 2 + 0.95, "D", "n1", color=TEAL, ha="left", size=18)
    arrow(ax, (cx + 0.55, -h / 2 - 1.05), (cx + 0.55, -h / 2 - 0.27), color=TEAL, lw=2.8, ms=19)
    lab(ax, cx + 0.72, -h / 2 - 0.78, "D", "n2", color=TEAL, ha="left", size=18)
    lab(ax, 2.42, 0.32, "ρ", "s", color=RED, ha="left")
    save(fig, "L24-pillbox.svg")


def both(kind):
    """One compare panel: the field on each side of a point on the boundary,
    for eps2 = 2 eps1 and no surface charge. 't' draws E with its equal
    tangential components in purple; 'n' draws D with its equal normal
    components in teal."""
    fig, ax = plt.subplots(figsize=(4.4, 3.9))
    regions(ax, (-2.5, 2.5), (-2.2, 2.2), size=18)
    ax.plot([0, 0], [-2.05, 2.05], color=FADE, lw=1.0, ls=(0, (3, 3)), zorder=1)
    if kind == "t":
        t1, n1, t2, n2, name = 1.2, 1.9, 1.2, 0.95, "E"
    else:
        t1, n1, t2, n2, name = 0.8, 1.6, 1.6, 1.6, "D"
    tip, tail = (t1, n1), (-t2, -n2)
    if kind == "t":
        ax.plot([0, 0], [0, n1], color=FADE, lw=2.0, zorder=2)
        ax.plot([0, 0], [-n2, 0], color=FADE, lw=2.0, zorder=2)
        arrow(ax, (0, n1), tip, color=PURPLE, lw=3.0, ms=19)
        arrow(ax, tail, (0, -n2), color=PURPLE, lw=3.0, ms=19)
    else:
        ax.plot([0, t1], [n1, n1], color=FADE, lw=2.0, zorder=2)
        ax.plot([-t2, 0], [-n2, -n2], color=FADE, lw=2.0, zorder=2)
        arrow(ax, (0, 0), (0, n1), color=TEAL, lw=3.0, ms=19)
        arrow(ax, (0, -n2), (0, 0), color=TEAL, lw=3.0, ms=19)
    arrow(ax, (0, 0), tip, color=NAVY, lw=2.8, ms=19, z=4)
    arrow(ax, tail, (0, 0), color=NAVY, lw=2.8, ms=19, z=4)
    vec(ax, t1 * 0.62 + 0.22, n1 * 0.5 - 0.1, name, "1", color=NAVY, ha="left", size=19)
    if kind == "t":
        vec(ax, -t2 - 0.85, -n2 + 0.08, name, "2", color=NAVY, ha="left", size=19)
    else:
        vec(ax, -t2 * 0.62 - 0.6, -n2 * 0.38 + 0.12, name, "2", color=NAVY, ha="left", size=19)
    save(fig, f"L24-both-{kind}.svg")


def bend():
    """The field crossing from region 1 down into region 2, for eps2 = 2 eps1:
    30 degrees from the normal above, 49.1 below. The tangential legs are
    equal; the normal leg halves."""
    fig, ax = plt.subplots(figsize=(6.0, 6.0))
    regions(ax, (-3.3, 3.3), (-3.3, 3.3), size=19)
    ax.plot([0, 0], [-3.1, 3.1], color=GRAY, lw=1.1, ls=(0, (4, 4)), zorder=1)
    L = 3.1
    th1 = np.radians(30)
    t, n1 = L * np.sin(th1), L * np.cos(th1)
    n2 = n1 / 2
    th2 = np.degrees(np.arctan2(t, n2))
    p1, p2 = (-t, n1), (t, -n2)
    arrow(ax, p1, (0, n1), color=PURPLE, lw=2.8, ms=19)
    arrow(ax, (0, n1), (0, 0), color=TEAL, lw=2.8, ms=19)
    arrow(ax, (0, 0), (0, -n2), color=TEAL, lw=2.8, ms=19)
    arrow(ax, (0, -n2), p2, color=PURPLE, lw=2.8, ms=19)
    arrow(ax, p1, (0, 0), color=NAVY, lw=3.2, ms=22, z=4)
    arrow(ax, (0, 0), p2, color=NAVY, lw=3.2, ms=22, z=4)
    r = 0.85
    ax.add_patch(Arc((0, 0), 2 * r, 2 * r, theta1=90, theta2=120, ec=INK, lw=1.4, zorder=3))
    ax.add_patch(Arc((0, 0), 2 * r, 2 * r, theta1=270, theta2=270 + th2, ec=INK, lw=1.4, zorder=3))
    lab(ax, 1.38 * r * np.cos(np.radians(106)) - 0.08, 1.38 * r * np.sin(np.radians(106)), "θ", "1", size=19)
    a2 = np.radians(270 + th2 / 2)
    lab(ax, 0.62 * r * np.cos(a2) - 0.02, 0.62 * r * np.sin(a2) - 0.05, "θ", "2", size=17)
    vec(ax, -t * 0.62 - 0.75, n1 * 0.62, "E", "1", color=NAVY, ha="left", size=20)
    vec(ax, t * 0.62 + 0.18, -n2 * 0.62 + 0.3, "E", "2", color=NAVY, ha="left", size=20)
    lab(ax, -t / 2, n1 + 0.26, "E", "t1", color=PURPLE, size=19)
    lab(ax, 0.16, n1 * 0.58, "E", "n1", color=TEAL, ha="left", size=19)
    lab(ax, -0.95, -n2 * 0.55, "E", "n2", color=TEAL, ha="left", size=19)
    lab(ax, t / 2 + 0.1, -n2 - 0.3, "E", "t2", color=PURPLE, size=19)
    save(fig, "L24-bend.svg")


def example():
    """The worked example in the plane of the normal and the tangential part,
    to scale: tangential 5.83 V/m on both sides, normal 4 V/m in the
    dielectric and 8 V/m in free space."""
    fig, ax = plt.subplots(figsize=(6.0, 5.2))
    regions(ax, (-3.0, 3.0), (-2.0, 3.2), eps=False)
    s = 0.31
    t, n1, n2 = np.sqrt(34) * s, 8 * s, 4 * s
    ox = -0.75
    ax.plot([ox, ox], [-1.85, 3.05], color=GRAY, lw=1.1, ls=(0, (4, 4)), zorder=1)
    arrow(ax, (ox - t, -n2), (ox, -n2), color=PURPLE, lw=2.8, ms=19)
    arrow(ax, (ox, -n2), (ox, 0), color=TEAL, lw=2.8, ms=19)
    arrow(ax, (ox, 0), (ox, n1), color=TEAL, lw=2.8, ms=19)
    arrow(ax, (ox, n1), (ox + t, n1), color=PURPLE, lw=2.8, ms=19)
    arrow(ax, (ox - t, -n2), (ox, 0), color=NAVY, lw=3.0, ms=21, z=4)
    arrow(ax, (ox, 0), (ox + t, n1), color=NAVY, lw=3.0, ms=21, z=4)
    vec(ax, ox + t * 0.6 + 0.2, n1 * 0.5, "E", "1", color=NAVY, ha="left", size=19)
    vec(ax, ox - t * 0.5 - 0.95, -n2 * 0.3, "E", "2", color=NAVY, ha="left", size=19)
    lab(ax, ox + t / 2, n1 + 0.27, "5.83", color=PURPLE, italic=False, size=17)
    lab(ax, ox - t / 2, -n2 - 0.27, "5.83", color=PURPLE, italic=False, size=17)
    lab(ax, ox - 0.3, n1 * 0.55, "8", color=TEAL, italic=False, size=17)
    lab(ax, ox + 0.16, -n2 * 0.5, "4", color=TEAL, italic=False, ha="left", size=17)
    ax.text(2.8, 2.85, "free space", fontsize=15, color=INK, ha="right", va="center")
    lab(ax, 2.02, -1.65, "ε", "r", ha="left", size=17)
    ax.text(2.8, -1.65, "= 2", fontsize=16, color=INK, ha="right", va="center")
    arrow(ax, (2.2, 0.0), (2.2, 0.62), color=GRAY, lw=1.6, ms=13)
    vec(ax, 2.2, 0.86, "ŷ", size=16, color=GRAY)
    save(fig, "L24-example.svg")


def oblique():
    """The example problem: the plane y = x, air above it, and the field E1
    beside the boundary. The answer is not drawn; the figure is left open for
    the pen."""
    fig, ax = plt.subplots(figsize=(6.0, 5.6))
    ax.set_aspect("equal"); ax.axis("off")
    lo, hi = -2.0, 3.6
    ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
    ax.add_patch(Polygon([(lo, lo), (hi, hi), (lo, hi)], fc=FILL1, ec="none", zorder=0))
    ax.add_patch(Polygon([(lo, lo), (hi, hi), (hi, lo)], fc=FILL2, ec="none", zorder=0))
    ax.plot([lo, hi], [lo, hi], color=INK, lw=1.6, zorder=1)
    arrow(ax, (lo + 0.1, 0), (hi - 0.15, 0), color=GRAY, lw=1.2, ms=13, z=1)
    arrow(ax, (0, lo + 0.1), (0, hi - 0.15), color=GRAY, lw=1.2, ms=13, z=1)
    lab(ax, hi - 0.2, -0.28, "x", color=GRAY)
    lab(ax, 0.26, hi - 0.25, "y", color=GRAY)
    p = np.array([1.0, 1.0])
    e = np.array([2.0, 8.0]) * 0.24
    arrow(ax, p, p + e, color=NAVY, lw=3.0, ms=21, z=4)
    ax.plot(*p, "o", color=NAVY, ms=6, zorder=5)
    vec(ax, p[0] + e[0] + 0.2, p[1] + e[1] - 0.15, "E", "1", color=NAVY, ha="left", size=19)
    ax.text(-1.85, 3.2, "region 1: air", fontsize=15, color=INK, ha="left", va="center")
    ax.text(1.9, -1.2, "region 2:", fontsize=15, color=INK, ha="left", va="center")
    lab(ax, 1.9, -1.62, "ε", "r", ha="left", size=16)
    ax.text(2.32, -1.62, "= 3", fontsize=15, color=INK, ha="left", va="center")
    ax.text(2.7, 3.1, "y = x", fontsize=15, color=INK, fontstyle="italic", ha="center", va="center",
            rotation=45, rotation_mode="anchor")
    save(fig, "L24-oblique.svg")


def conductor():
    """A charged conductor in equilibrium: no field inside, and all of its
    charge on the surface."""
    fig, ax = plt.subplots(figsize=(6.0, 4.4))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-3.0, 3.0); ax.set_ylim(-2.2, 2.2)
    ax.add_patch(Rectangle((-3.0, -2.2), 6.0, 4.4, fc=FILL1, ec="none", zorder=0))
    a, b = 2.2, 1.35
    ax.add_patch(Ellipse((0, 0), 2 * a, 2 * b, fc=METAL, ec=INK, lw=1.6, zorder=1))
    for th in np.linspace(0, 2 * np.pi, 22, endpoint=False):
        ax.text((a - 0.2) * np.cos(th), (b - 0.2) * np.sin(th), "+", color=RED, fontsize=14,
                fontweight="bold", ha="center", va="center", zorder=3)
    vec(ax, 0, 0.28, "E = 0", size=18)
    lab(ax, -0.62, -0.34, "ρ", "v", size=18, ha="left")
    ax.text(-0.08, -0.34, "= 0", fontsize=18, color=INK, ha="left", va="center", fontweight="bold")
    lab(ax, a * np.cos(0.62) + 0.22, b * np.sin(0.62) + 0.22, "ρ", "s", color=RED, ha="left", size=18)
    lab(ax, -2.78, 1.86, "ε", ha="left")
    save(fig, "L24-conductor.svg")


def surface():
    """Just outside a conductor: the field has only a normal component, in
    teal, set by the surface charge under it."""
    fig, ax = plt.subplots(figsize=(6.0, 3.7))
    regions(ax, (-3.0, 3.0), (-1.45, 2.25), eps=False, fill2=METAL)
    for x in np.arange(-2.7, 2.8, 0.36):
        ax.text(x, -0.2, "+", color=RED, fontsize=14, fontweight="bold", ha="center", va="center", zorder=3)
    for x in (-2.2, -1.2, -0.2, 0.8):
        arrow(ax, (x, 0.0), (x, 1.5), color=TEAL, lw=2.8, ms=19)
    vec(ax, 1.0, 1.25, "E", "1", color=TEAL, ha="left", size=19)
    unit_vectors(ax, 2.2, 0.0, t=False)
    lab(ax, -2.78, 1.92, "ε", "1", ha="left")
    ax.text(-2.78, -1.05, "conductor", fontsize=15, color=INK, ha="left", va="center")
    vec(ax, -0.1, -1.05, "E", "2", ha="left", size=18)
    ax.text(0.52, -1.05, "= 0", fontsize=18, color=INK, ha="left", va="center", fontweight="bold")
    lab(ax, 2.5, -0.62, "ρ", "s", color=RED, ha="left", size=18)
    save(fig, "L24-surface.svg")


FIGS = {"components": components, "loop": loop, "pillbox": pillbox,
        "both-t": lambda: both("t"), "both-n": lambda: both("n"), "bend": bend,
        "example": example, "oblique": oblique, "conductor": conductor, "surface": surface}

if __name__ == "__main__":
    for key in (sys.argv[1:] or FIGS):
        FIGS[key]()
