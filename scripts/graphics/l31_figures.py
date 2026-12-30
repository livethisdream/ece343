#!/usr/bin/env python3
"""L31 figures: the magnetic boundary conditions.

    L31-components.svg  H on each side of a boundary that carries a surface
                        current, split into tangential and normal components
    L31-path.svg        the thin loop that straddles the boundary, with the
                        tangential component beside each long side
    L31-sheet.svg       the check against Lesson 30's current sheet: n̂, the
                        difference of the two fields, and the current
    L31-pillbox.svg     the flat pillbox, with the normal component of B
                        through each face
    L31-jump-e.svg      Lesson 24: surface charge steps the normal part of D
    L31-jump-m.svg      today: surface current steps the tangential part of H
    L31-bend.svg        the field bending at a boundary, with both angles
    L31-iron.svg        an iron cylinder (mu_r = 1000) in a uniform field: the
                        lines of B meet the iron almost along the normal, with
                        one surface point marked (80 deg inside, 0.32 deg out)
    L31-example.svg     the worked example, looking down on the boundary: the
                        tangential fields, their difference, and the current
    L31-problem.svg     the example problem: the boundary and the field H1
    L31-loop.svg        the first version of the loop figure. Lesson 38's page
                        still shows it, so it is kept as it was; Lesson 31
                        uses L31-path.svg.

The layout and colors follow L24's figures (l24_figures.py), so the two
lessons read as a pair: the tangential component is purple and the normal
component teal, as in the steps beside each figure, and the field vectors
themselves are navy. A surface current is drawn with the dot-and-cross
convention in navy: a dot comes out of the page and a cross goes into it.
A positive charge is red, which is the usual convention; nothing else is.

Labels are minimal and plain Unicode (see CLAUDE.md); vectors are bold and
upright, scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l31_figures.py          # all
    python3 scripts/graphics/l31_figures.py bend     # one
    ->   book/extras/viz/img/L31-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, FancyArrowPatch, Circle, Arc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, AMBER, RED, GRAY, INK = "#004a85", "#0067b9", "#8a5a00", "#b01e24", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the tangential component
TEAL = "#0b6b7d"      # the normal component
FADE = "#9aa8b6"      # what a figure is not about
FILL1 = "#f2f7fb"     # region 1
FILL2 = "#d6e5f2"     # region 2
IRON = "#b7c3cf"      # a high-permeability material
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def lab(ax, x, y, base, sub="", size=15, color=INK, ha="center", va="center",
        italic=True, bold=False):
    """A symbol with an optional subscript, in plain text: an SVG with
    svg.fonttype 'none' cannot carry matplotlib's math fonts into a browser."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va,
                fontstyle="italic" if italic else "normal",
                fontweight="bold" if bold else "normal")
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72                     # base width in points
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va)
    return t


def arrow(ax, x0, y0, x1, y1, color=NAVY, lw=2.0, ls="-", head=12):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", color=color,
                                 lw=lw, ls=ls, mutation_scale=head, shrinkA=0, shrinkB=0))


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def two_regions(ax, xlim=(-3.2, 3.2), ylim=(-1.6, 1.6), fill2=FILL2, sym="μ"):
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.add_patch(Rectangle((xlim[0], 0), xlim[1] - xlim[0], ylim[1], fc=FILL1, ec="none"))
    ax.add_patch(Rectangle((xlim[0], ylim[0]), xlim[1] - xlim[0], -ylim[0], fc=fill2, ec="none"))
    ax.plot(xlim, [0, 0], color=INK, lw=1.6)
    lab(ax, xlim[0] + 0.25, ylim[1] - 0.3, sym, "1", ha="left")
    lab(ax, xlim[0] + 0.25, ylim[0] + 0.3, sym, "2", ha="left")


def unit_vectors(ax, xlim=(-3.2, 3.2), ylim=(-1.6, 1.6)):
    ox, oy = xlim[1] - 0.95, ylim[0] + 0.3
    arrow(ax, ox, oy, ox + 0.55, oy, color=GRAY, lw=1.4, head=10)
    arrow(ax, ox, oy, ox, oy + 0.55, color=GRAY, lw=1.4, head=10)
    lab(ax, ox + 0.68, oy, "t̂", size=13, color=GRAY, ha="left", italic=False, bold=True)
    lab(ax, ox, oy + 0.72, "n̂", size=13, color=GRAY, italic=False, bold=True)


def into_page(ax, x, y, r=0.085, color=RED):
    """The symbol for a current flowing into the page: a circle with a cross."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.2, zorder=4))
    d = r * 0.62
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=1.1, zorder=5)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=1.1, zorder=5)


# ---------------------------------------------------------------------------
def loop():
    """The first loop figure, kept as it was for Lesson 38's page."""
    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    xlim, ylim = (-3.2, 3.4), (-1.6, 1.6)
    two_regions(ax, xlim, ylim)
    unit_vectors(ax, xlim, ylim)
    x0, x1, h = -1.9, 1.1, 0.8
    px = 2.05                                  # where the two fields meet the boundary
    # surface current along the boundary, flowing into the page (along n x t);
    # leave room for the h dimension and the field arrows
    for x in np.arange(-2.95, 3.2, 0.3):
        if abs(x - (x1 + 0.35)) > 0.17 and abs(x - px) > 0.2:
            into_page(ax, x, 0.0)
    lab(ax, -2.2, -0.32, "J", "s", size=14, color=RED, italic=False, bold=True)
    a, b, c, d = (x0, h / 2), (x1, h / 2), (x1, -h / 2), (x0, -h / 2)
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        ax.plot([p[0], q[0]], [p[1], q[1]], color=NAVY, lw=1.8)
        arrow(ax, p[0], p[1], mid[0], mid[1], color=NAVY, lw=1.8, head=13)
    for (qx, qy), name, va in ((a, "a", "bottom"), (b, "b", "bottom"), (c, "c", "top"), (d, "d", "top")):
        ax.plot(qx, qy, "o", color=NAVY, ms=4)
        ax.text(qx + (-0.12 if name in "ad" else 0.12), qy + (0.08 if va == "bottom" else -0.08),
                name, color=NAVY, fontsize=13, ha="right" if name in "ad" else "left", va=va)
    ax.annotate("", xy=(x0, -1.05), xytext=(x1, -1.05),
                arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.1))
    lab(ax, (x0 + x1) / 2, -1.28, "W", size=14, color=GRAY)
    ax.annotate("", xy=(x1 + 0.35, h / 2), xytext=(x1 + 0.35, -h / 2),
                arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.1))
    lab(ax, x1 + 0.52, 0.22, "h", size=14, color=GRAY, ha="left")
    # the fields on each side: the surface current makes the tangential parts
    # differ, H_t1 > H_t2. Dashed lines resolve each into its tangential and
    # normal parts, the components the two conditions compare.
    t1, n1, t2, n2 = 0.75, 1.0, 0.25, 0.7
    for (x0_, y0_, x1_, y1_) in ((px, n1, px + t1, n1), (px, 0.0, px, n1),
                                 (px - t2, -n2, px, -n2), (px, -n2, px, 0.0)):
        ax.plot([x0_, x1_], [y0_, y1_], color=AMBER, lw=1.4, ls=(0, (4, 3)))
    arrow(ax, px, 0.0, px + t1, n1, color=NAVY, lw=2.2)
    lab(ax, px + t1 + 0.1, n1 * 0.55, "H", "1", color=NAVY, italic=False, bold=True, ha="left")
    lab(ax, px + t1 / 2, n1 + 0.2, "H", "t1", size=13, color=AMBER, ha="center")
    lab(ax, px - 0.2, n1 * 0.5, "H", "n1", size=13, color=AMBER, ha="right")
    arrow(ax, px - t2, -n2, px, 0.0, color=BLUE, lw=2.2)
    lab(ax, px - t2 - 0.12, -n2 * 0.45, "H", "2", color=BLUE, italic=False, bold=True, ha="right")
    lab(ax, px - t2 / 2, -n2 - 0.2, "H", "t2", size=13, color=AMBER, ha="center")
    lab(ax, px + 0.1, -n2 * 0.45, "H", "n2", size=13, color=AMBER, ha="left")
    save(fig, "L31-loop.svg")


# ---------------------------------------------------------------------------
# The step-frame figures. These follow l24_figures.py: a 6 in canvas, 17 pt
# labels, purple for a tangential component and teal for a normal one.

def lab2(ax, x, y, base, sub="", size=17, color=INK, ha="center", va="center",
         italic=True, bold=False):
    """lab() with L24's sizes: the subscript takes the weight of its base."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va,
                fontstyle="italic" if italic else "normal",
                fontweight="bold" if bold else "normal", zorder=6)
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va, zorder=6,
                fontweight="bold" if bold else "normal")
    return t


def vec(ax, x, y, name, sub="", size=17, color=INK, ha="center", va="center"):
    """A vector label: bold and upright."""
    return lab2(ax, x, y, name, sub, size=size, color=color, ha=ha, va=va, italic=False, bold=True)


def arr(ax, p0, p1, color=NAVY, lw=2.2, ls="-", ms=17, z=3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", color=color, lw=lw, linestyle=ls,
                                 mutation_scale=ms, shrinkA=0, shrinkB=0, zorder=z))


def dim(ax, p0, p1, color=GRAY, lw=1.1):
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="<->", color=color, lw=lw,
                                                      shrinkA=0, shrinkB=0))


def regions(ax, xlim, ylim, sym="μ", size=17, fill2=FILL2):
    """Region 1 above the boundary y = 0 and region 2 below it."""
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.add_patch(Rectangle((xlim[0], 0), xlim[1] - xlim[0], ylim[1], fc=FILL1, ec="none", zorder=0))
    ax.add_patch(Rectangle((xlim[0], ylim[0]), xlim[1] - xlim[0], -ylim[0], fc=fill2, ec="none", zorder=0))
    ax.plot(xlim, [0, 0], color=INK, lw=1.6, zorder=1)
    if sym:
        lab2(ax, xlim[0] + 0.22, ylim[1] - 0.34, sym, "1", ha="left", size=size)
        lab2(ax, xlim[0] + 0.22, ylim[0] + 0.34, sym, "2", ha="left", size=size)


def normal_tangent(ax, ox, oy, L=0.62, t=True):
    """n̂ from region 2 into region 1, and t̂ along the boundary."""
    arr(ax, (ox, oy), (ox, oy + L), color=GRAY, lw=1.6, ms=13)
    vec(ax, ox, oy + L + 0.24, "n̂", size=16, color=GRAY)
    if t:
        arr(ax, (ox, oy), (ox + L, oy), color=GRAY, lw=1.6, ms=13)
        vec(ax, ox + L - 0.05, oy - 0.3, "t̂", size=16, color=GRAY)


def current(ax, x, y, out=False, r=0.115, color=NAVY, z=4):
    """A current perpendicular to the page: a dot for out, a cross for in."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.4, zorder=z))
    if out:
        ax.add_patch(Circle((x, y), r * 0.36, fc=color, ec="none", zorder=z + 1))
    else:
        d = r * 0.6
        ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=1.3, zorder=z + 1)
        ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=1.3, zorder=z + 1)


def sheet_current(ax, xs, skip=(), out=False):
    for x in xs:
        if all(abs(x - q) > 0.2 for q in skip):
            current(ax, x, 0.0, out=out)


def components():
    """H on each side of a boundary that carries a surface current into the
    page, split into its part along the boundary (purple) and its part along
    the normal (teal)."""
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    regions(ax, (-3.0, 3.0), (-2.3, 2.3))
    sheet_current(ax, np.arange(-2.7, 2.9, 0.45), skip=(1.8,))
    for (x0, y0), t, n, s in (((-1.75, 0.42), 1.7, 1.4, "1"), ((-1.75, -1.6), 0.8, 0.95, "2")):
        ax.plot([x0 + t, x0 + t], [y0, y0 + n], color=FADE, lw=1.0, ls=(0, (3, 3)), zorder=2)
        ax.plot([x0, x0 + t], [y0 + n, y0 + n], color=FADE, lw=1.0, ls=(0, (3, 3)), zorder=2)
        arr(ax, (x0, y0), (x0 + t, y0), color=PURPLE, lw=2.6)
        arr(ax, (x0, y0), (x0, y0 + n), color=TEAL, lw=2.6)
        arr(ax, (x0, y0), (x0 + t, y0 + n), color=NAVY, lw=2.8, ms=19, z=4)
        vec(ax, x0 + t + 0.12, y0 + n + 0.1, "H", s, color=NAVY, ha="left")
        lab2(ax, x0 + t + 0.12, y0 - 0.02, "H", "t" + s, color=PURPLE, ha="left")
        lab2(ax, x0 - 0.82, y0 + n * 0.62, "H", "n" + s, color=TEAL, ha="left")
    normal_tangent(ax, 1.8, 0.0)
    vec(ax, 0.8, -0.45, "J", "s", color=NAVY, ha="left")
    save(fig, "L31-components.svg")


def path():
    """The path a, b, c, d around the boundary, which carries a surface
    current into the page, with the tangential component of H beside each
    long side. The current makes the two differ."""
    fig, ax = plt.subplots(figsize=(6.0, 4.4))
    regions(ax, (-3.0, 3.0), (-2.2, 2.2))
    x0, x1, h = -1.7, 1.5, 1.3
    sheet_current(ax, np.arange(-2.6, 2.9, 0.45), skip=(x0, x1, 2.2))
    a, b, c, d = (x0, h / 2), (x1, h / 2), (x1, -h / 2), (x0, -h / 2)
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        ax.plot([p[0], q[0]], [p[1], q[1]], color=NAVY, lw=2.2, zorder=2, solid_capstyle="round")
        e = (0.14 * np.sign(q[0] - p[0]), 0.14 * np.sign(q[1] - p[1]))
        arr(ax, (mid[0] - e[0], mid[1] - e[1]), (mid[0] + e[0], mid[1] + e[1]), color=NAVY, lw=0.1, ms=20)
    for (px, py), name, dx, dy in ((a, "a", -0.2, 0.2), (b, "b", 0.2, 0.2), (c, "c", 0.2, -0.22), (d, "d", -0.2, -0.22)):
        ax.plot(px, py, "o", color=NAVY, ms=5, zorder=4)
        lab2(ax, px + dx, py + dy, name, size=17, color=NAVY)
    for y, s, L in ((h / 2 + 0.42, "1", 1.9), (-h / 2 - 0.42, "2", 0.9)):
        arr(ax, (-1.3, y), (-1.3 + L, y), color=PURPLE, lw=2.8, ms=19)
        lab2(ax, -1.3 + L + 0.15, y, "H", "t" + s, color=PURPLE, ha="left", size=18)
    dim(ax, (x0, -1.72), (x1, -1.72))
    lab2(ax, (x0 + x1) / 2, -1.95, "W", color=GRAY)
    dim(ax, (x0 - 0.5, -h / 2), (x0 - 0.5, h / 2))
    lab2(ax, x0 - 0.72, 0.3, "h", color=GRAY)
    normal_tangent(ax, 2.2, 0.0)
    vec(ax, 0.85, -0.36, "J", "s", color=NAVY, ha="left")
    save(fig, "L31-path.svg")


def sheet():
    """Lesson 30's current sheet, edge on: y to the right, z up, and the
    current along +x, out of the page. H is -y above and +y below. n̂ = z,
    the difference H1 - H2 points along -y, and n̂ x (H1 - H2) comes out of
    the page, along the current."""
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    regions(ax, (-3.0, 3.0), (-2.3, 2.3), sym="")
    sheet_current(ax, np.arange(-2.7, 2.9, 0.45), skip=(1.35,), out=True)
    for x in (-1.9, -0.4):
        arr(ax, (x + 0.55, 0.75), (x - 0.55, 0.75), color=PURPLE, lw=2.8, ms=19)
        arr(ax, (x - 0.55, -0.75), (x + 0.55, -0.75), color=PURPLE, lw=2.8, ms=19)
    vec(ax, -2.75, 1.22, "H", "1", color=PURPLE, ha="left", size=18)
    vec(ax, -2.75, -1.22, "H", "2", color=PURPLE, ha="left", size=18)
    # the cross product: n̂ up, the difference to the left, the result out of the page
    arr(ax, (1.35, 0.0), (1.35, 0.75), color=GRAY, lw=1.8, ms=14)
    vec(ax, 1.62, 0.6, "n̂", size=17, color=GRAY)
    arr(ax, (2.75, 1.55), (0.55, 1.55), color=PURPLE, lw=2.8, ms=19)
    vec(ax, 1.65, 1.92, "H₁ − H₂", color=PURPLE, size=17)
    vec(ax, 2.42, -0.45, "J", "s", color=NAVY, ha="left")
    # the axes: y right, z up, x out of the page
    ox, oy = 1.55, -1.95
    arr(ax, (ox, oy), (ox + 0.7, oy), color=GRAY, lw=1.4, ms=12)
    arr(ax, (ox, oy), (ox, oy + 0.7), color=GRAY, lw=1.4, ms=12)
    current(ax, ox, oy, out=True, color=GRAY, r=0.1)
    vec(ax, ox + 0.92, oy, "ŷ", size=15, color=GRAY)
    vec(ax, ox, oy + 0.92, "ẑ", size=15, color=GRAY)
    vec(ax, ox - 0.3, oy - 0.02, "x̂", size=15, color=GRAY)
    save(fig, "L31-sheet.svg")


def pillbox():
    """A short cylinder with one flat face in each region. The normal
    component of B through each face is teal. Nothing sits on the boundary:
    there is no magnetic charge."""
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    regions(ax, (-3.0, 3.0), (-2.3, 2.3))
    cx, w, h, e = -0.35, 3.0, 1.3, 0.5
    for s in (-1, 1):
        ax.plot([cx + s * w / 2] * 2, [-h / 2, h / 2], color=NAVY, lw=2.0, zorder=2)
    ax.add_patch(Ellipse((cx, h / 2), w, e, fc="#ffffff55", ec=NAVY, lw=2.0, zorder=2))
    ax.add_patch(Arc((cx, -h / 2), w, e, theta1=180, theta2=360, ec=NAVY, lw=2.0, zorder=2))
    ax.add_patch(Arc((cx, -h / 2), w, e, theta1=0, theta2=180, ec=NAVY, lw=1.2, ls=(0, (4, 3)), zorder=2))
    lab2(ax, cx + w / 2 + 0.14, h / 2 + 0.3, "ΔA", color=NAVY, ha="left")
    dim(ax, (cx - w / 2 - 0.32, -h / 2), (cx - w / 2 - 0.32, h / 2))
    lab2(ax, cx - w / 2 - 0.52, 0.34, "h", color=GRAY)
    arr(ax, (cx - 0.75, h / 2), (cx - 0.75, h / 2 + 0.62), color=GRAY, lw=1.6, ms=13)
    vec(ax, cx - 0.95, h / 2 + 0.52, "n̂", size=16, color=GRAY, ha="right")
    arr(ax, (cx - 0.75, -h / 2 - 0.25), (cx - 0.75, -h / 2 - 0.87), color=GRAY, lw=1.6, ms=13)
    vec(ax, cx - 0.95, -h / 2 - 0.72, "−n̂", size=16, color=GRAY, ha="right")
    arr(ax, (cx + 0.55, h / 2), (cx + 0.55, h / 2 + 1.15), color=TEAL, lw=2.8, ms=19)
    lab2(ax, cx + 0.72, h / 2 + 0.9, "B", "n1", color=TEAL, ha="left", size=18)
    arr(ax, (cx + 0.55, -h / 2 - 1.42), (cx + 0.55, -h / 2 - 0.27), color=TEAL, lw=2.8, ms=19)
    lab2(ax, cx + 0.72, -h / 2 - 0.95, "B", "n2", color=TEAL, ha="left", size=18)
    save(fig, "L31-pillbox.svg")


def jump(kind):
    """One compare panel. 'e': the surface charge of Lesson 24 steps the
    normal component of D (teal). 'm': a surface current steps the tangential
    component of H (purple)."""
    fig, ax = plt.subplots(figsize=(4.4, 3.5))
    regions(ax, (-2.5, 2.5), (-2.0, 2.0), sym="ε" if kind == "e" else "μ", size=18)
    if kind == "e":
        for x in np.arange(-2.2, 2.4, 0.4):
            ax.text(x, 0.0, "+", color=RED, fontsize=15, fontweight="bold", ha="center", va="center", zorder=3)
        arr(ax, (-0.2, 0.22), (-0.2, 1.75), color=TEAL, lw=3.0, ms=19)
        lab2(ax, 0.0, 1.1, "D", "n1", color=TEAL, ha="left", size=19)
        arr(ax, (-0.2, -1.0), (-0.2, -0.22), color=TEAL, lw=3.0, ms=19)
        lab2(ax, 0.0, -0.72, "D", "n2", color=TEAL, ha="left", size=19)
        lab2(ax, 1.85, 0.42, "ρ", "s", color=RED, ha="left", size=18)
    else:
        sheet_current(ax, np.arange(-2.2, 2.4, 0.45))
        arr(ax, (-1.0, 0.75), (0.9, 0.75), color=PURPLE, lw=3.0, ms=19)
        lab2(ax, 1.05, 0.75, "H", "t1", color=PURPLE, ha="left", size=19)
        arr(ax, (-1.0, -0.75), (-0.2, -0.75), color=PURPLE, lw=3.0, ms=19)
        lab2(ax, -0.05, -0.75, "H", "t2", color=PURPLE, ha="left", size=19)
        vec(ax, 1.85, -0.45, "J", "s", color=NAVY, ha="left", size=18)
    save(fig, f"L31-jump-{kind}.svg")


def bend():
    """The field crossing from region 1 down into region 2, for mu2 = 2 mu1
    and no surface current: 30 degrees from the normal above, 49.1 below. The
    tangential legs are equal; the normal leg halves."""
    fig, ax = plt.subplots(figsize=(6.0, 6.0))
    regions(ax, (-3.3, 3.3), (-3.3, 3.3), size=19)
    ax.plot([0, 0], [-3.1, 3.1], color=GRAY, lw=1.1, ls=(0, (4, 4)), zorder=1)
    L = 3.1
    th1 = np.radians(30)
    t, n1 = L * np.sin(th1), L * np.cos(th1)
    n2 = n1 / 2
    th2 = np.degrees(np.arctan2(t, n2))
    p1, p2 = (-t, n1), (t, -n2)
    arr(ax, p1, (0, n1), color=PURPLE, lw=2.8, ms=19)
    arr(ax, (0, n1), (0, 0), color=TEAL, lw=2.8, ms=19)
    arr(ax, (0, 0), (0, -n2), color=TEAL, lw=2.8, ms=19)
    arr(ax, (0, -n2), p2, color=PURPLE, lw=2.8, ms=19)
    arr(ax, p1, (0, 0), color=NAVY, lw=3.2, ms=22, z=4)
    arr(ax, (0, 0), p2, color=NAVY, lw=3.2, ms=22, z=4)
    r = 0.85
    ax.add_patch(Arc((0, 0), 2 * r, 2 * r, theta1=90, theta2=120, ec=INK, lw=1.4, zorder=3))
    ax.add_patch(Arc((0, 0), 2 * r, 2 * r, theta1=270, theta2=270 + th2, ec=INK, lw=1.4, zorder=3))
    lab2(ax, 1.38 * r * np.cos(np.radians(106)) - 0.08, 1.38 * r * np.sin(np.radians(106)), "θ", "1", size=19)
    a2 = np.radians(270 + th2 / 2)
    lab2(ax, 0.62 * r * np.cos(a2) - 0.02, 0.62 * r * np.sin(a2) - 0.05, "θ", "2", size=17)
    vec(ax, -t * 0.62 - 0.75, n1 * 0.62, "H", "1", color=NAVY, ha="left", size=20)
    vec(ax, t * 0.62 + 0.18, -n2 * 0.62 + 0.3, "H", "2", color=NAVY, ha="left", size=20)
    lab2(ax, -t / 2, n1 + 0.26, "H", "t1", color=PURPLE, size=19)
    lab2(ax, 0.16, n1 * 0.58, "H", "n1", color=TEAL, ha="left", size=19)
    lab2(ax, -0.95, -n2 * 0.55, "H", "n2", color=TEAL, ha="left", size=19)
    lab2(ax, t / 2 + 0.1, -n2 - 0.3, "H", "t2", color=PURPLE, size=19)
    save(fig, "L31-bend.svg")


def iron():
    """An iron cylinder (mu_r = 1000) in a uniform applied field, the exact
    two-dimensional solution. With alpha = (1 - mu_r)/(1 + mu_r) and the
    cylinder's radius a,
        outside:  H = H0 [ (1 - alpha a^2/r^2) cos(phi) r - (1 + alpha a^2/r^2) sin(phi) phi ]
        inside:   H = H0 2/(1 + mu_r) x
    which keeps tangential H and normal B continuous at r = a. B = mu H on
    each side, and the lines of B are the contours of the flux function
        outside:  A = (r - alpha a^2/r) sin(phi)
        inside:   A = 2 mu_r/(1 + mu_r) y
    drawn at equal steps, so closer lines mean a stronger field."""
    mur, a = 1000.0, 1.0
    alpha = (1 - mur) / (1 + mur)
    xl, yl = 3.0, 2.4
    x, y = np.meshgrid(np.linspace(-xl, xl, 401), np.linspace(-yl, yl, 321))
    r = np.maximum(np.hypot(x, y), 1e-9)
    A = np.where(r < a, 2 * mur / (1 + mur) * y, (r - alpha * a**2 / r) * y / r)

    fig, ax = plt.subplots(figsize=(6.0, 4.8))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-xl, xl); ax.set_ylim(-yl, yl)
    ax.add_patch(Rectangle((-xl, -yl), 2 * xl, 2 * yl, fc=FILL1, ec="none", zorder=0))
    ax.add_patch(Circle((0, 0), a, fc=IRON, ec=INK, lw=1.4, zorder=1))
    ax.contour(x, y, A, levels=np.arange(-2.25, 2.26, 0.25), colors=[NAVY], linewidths=1.5, linestyles="solid", zorder=2)
    ax.text(0, -0.5, "iron", fontsize=17, color=INK, ha="center", va="center", zorder=3,
            bbox=dict(boxstyle="round,pad=0.2", fc=IRON, ec="none"))
    ax.text(xl - 0.15, -2.12, "air", fontsize=17, color=GRAY, ha="right", va="center", zorder=5,
            bbox=dict(boxstyle="round,pad=0.12", fc=FILL1, ec="none"))
    vec(ax, -xl + 0.14, 2.14, "B", color=NAVY, ha="left", size=18)
    for yy in (-2.0, -1.0, 1.0, 2.0):
        arr(ax, (-2.75, yy), (-2.4, yy + 0.012 * yy), color=NAVY, lw=0.1, ms=20)
    # one surface point at 80 degrees around the cylinder: the field inside is
    # 80 degrees from the normal, the field just outside 0.32 degrees from it
    phi = np.radians(80)
    sx, sy = a * np.cos(phi), a * np.sin(phi)
    nx, ny = np.cos(phi), np.sin(phi)
    ax.plot([sx - 0.8 * nx, sx + 0.85 * nx], [sy - 0.8 * ny, sy + 0.85 * ny],
            color=GRAY, lw=1.2, ls=(0, (3, 3)), zorder=4)
    arr(ax, (sx - 0.5, sy), (sx, sy), color=PURPLE, lw=2.6, ms=16, z=5)
    th_out = np.arctan(np.tan(phi) / mur)
    ox, oy = np.cos(phi - th_out), np.sin(phi - th_out)
    arr(ax, (sx, sy), (sx + 0.7 * ox, sy + 0.7 * oy), color=PURPLE, lw=2.6, ms=16, z=5)
    ax.text(sx - 0.42, sy - 0.3, "80°", fontsize=17, color=PURPLE, ha="center", va="center", zorder=5,
            fontweight="bold", bbox=dict(boxstyle="round,pad=0.12", fc=IRON, ec="none"))
    ax.text(sx + 0.7 * ox + 0.16, sy + 0.62 * oy, f"{np.degrees(th_out):.2f}°",
            fontsize=17, color=PURPLE, ha="left", va="center", zorder=5, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.12", fc=FILL1, ec="none"))
    save(fig, "L31-iron.svg")


def example():
    """The worked example, looking down on the boundary z = 0 from region 2:
    x to the right, y up, z out of the page, so n̂ = -z goes into the page.
    The tangential parts of H1 and H2 are purple, the dashed arrow from the
    tip of H2's to the tip of H1's is their difference, and the surface
    current, n̂ x (H1 - H2), is navy, at right angles to the difference. To
    scale, in A/m."""
    fig, ax = plt.subplots(figsize=(6.0, 5.4))
    ax.set_aspect("equal"); ax.axis("off")
    s = 0.62
    ax.set_xlim(-0.9, 4.5); ax.set_ylim(-1.75, 3.55)
    ax.add_patch(Rectangle((-0.9, -1.75), 5.4, 5.3, fc=FILL1, ec="none", zorder=0))
    arr(ax, (-0.7, 0), (4.4, 0), color=FADE, lw=1.2, ms=13, z=1)
    arr(ax, (0, -1.6), (0, 3.45), color=FADE, lw=1.2, ms=13, z=1)
    lab2(ax, 4.3, -0.26, "x", color=GRAY)
    lab2(ax, -0.24, 3.3, "y", color=GRAY)
    h1, h2, js = np.array([1, 2]) * s, np.array([6, -2]) * s, np.array([4, 5]) * s
    arr(ax, (0, 0), js, color=NAVY, lw=3.0, ms=21, z=4)
    arr(ax, (0, 0), h1, color=PURPLE, lw=2.8, ms=19, z=5)
    arr(ax, (0, 0), h2, color=PURPLE, lw=2.8, ms=19, z=5)
    arr(ax, h2, h1, color=PURPLE, lw=2.0, ls=(0, (4, 3)), ms=17, z=3)
    vec(ax, 0.15, 1.64, "H", "t1", color=PURPLE, ha="left", size=18)
    vec(ax, h2[0] - 1.25, h2[1] - 0.2, "H", "t2", color=PURPLE, ha="left", size=18)
    vec(ax, js[0] + 0.12, js[1] - 0.05, "J", "s", color=NAVY, ha="left", size=19)
    vec(ax, 2.3, 0.5, "H", "t1", color=PURPLE, ha="left", size=16)
    ax.text(2.87, 0.5, "−", fontsize=16, color=PURPLE, ha="left", va="center", fontweight="bold", zorder=6)
    vec(ax, 3.15, 0.5, "H", "t2", color=PURPLE, ha="left", size=16)
    current(ax, 0.45, -1.35, out=False, color=GRAY, r=0.13)
    vec(ax, 0.7, -1.35, "n̂ = −ẑ", color=GRAY, ha="left", size=16)
    save(fig, "L31-example.svg")


def problem():
    """The example problem: air above the plane z = 0, a material with
    mu_r = 4 below, and the field H1 beside the boundary. The answer is not
    drawn; the figure is left open for the pen."""
    fig, ax = plt.subplots(figsize=(6.0, 5.0))
    regions(ax, (-3.0, 3.0), (-2.4, 2.6), sym="")
    p = np.array([-0.9, 0.0])
    e = np.array([30.0, 40.0]) * 0.042
    arr(ax, p, p + e, color=NAVY, lw=3.0, ms=21, z=4)
    ax.plot(*p, "o", color=NAVY, ms=6, zorder=5)
    vec(ax, p[0] + e[0] + 0.15, p[1] + e[1] - 0.1, "H", "1", color=NAVY, ha="left", size=19)
    ax.text(-2.8, 2.2, "region 1: air", fontsize=15, color=INK, ha="left", va="center")
    ax.text(-2.8, -1.95, "region 2:", fontsize=15, color=INK, ha="left", va="center")
    lab2(ax, -1.55, -1.95, "μ", "r", ha="left", size=16)
    ax.text(-1.15, -1.95, "= 4", fontsize=15, color=INK, ha="left", va="center")
    ox, oy = 2.0, 0.0
    arr(ax, (ox, oy), (ox + 0.65, oy), color=GRAY, lw=1.5, ms=13)
    arr(ax, (ox, oy), (ox, oy + 0.65), color=GRAY, lw=1.5, ms=13)
    vec(ax, ox + 0.62, oy - 0.3, "x̂", size=16, color=GRAY)
    vec(ax, ox, oy + 0.9, "ẑ", size=16, color=GRAY)
    save(fig, "L31-problem.svg")


FIGS = {"loop": loop, "components": components, "path": path, "sheet": sheet, "pillbox": pillbox,
        "jump-e": lambda: jump("e"), "jump-m": lambda: jump("m"), "bend": bend, "iron": iron,
        "example": example, "problem": problem}

if __name__ == "__main__":
    for key in (sys.argv[1:] or [k for k in FIGS if k != "loop"]):
        FIGS[key]()
