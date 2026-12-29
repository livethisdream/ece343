#!/usr/bin/env python3
"""L18 figures: Coulomb's law, superposition, and the first distribution.

    L18-coulomb.svg          source point r′, field point r, and R = r − r′
    L18-force-pair.svg       two like charges repel and two unlike charges
                             attract, a distance R apart
    L18-superposition.svg    the forces on Q from Q1 and Q2, and their sum
    L18-ex-f31.svg           the worked example: the force on q3 from q1 alone
    L18-ex-f32.svg           the force on q3 from q2 alone
    L18-ex-sum.svg           the two forces and their vector sum
    L18-field.svg            the field of a point charge: arrows that shrink
                             as 1/R², with R and E marked at one field point
    L18-dipole.svg           a dipole and a field point on its bisector
    L18-density-line.svg     an element dℓ of a line charge
    L18-density-surface.svg  an element ds of a surface charge
    L18-density-volume.svg   an element dv of a volume charge
    L18-sum-to-integral.svg  point charges and their sum beside a continuous
                             distribution and its integral
    L18-line-charge.svg      a finite line charge, one element dQ, and its
                             mirror image, whose z components cancel
    L18-limit-far.svg        the line seen from far away
    L18-limit-near.svg       the line seen from close by
    L18-limit-plot.svg       the exact field between its two limits

Most figures sit beside a step column, so each is drawn on a small canvas
with large type. In every figure the separation vector R (or the first of two
contributions) is purple and the field (or the second contribution) is teal,
as in the steps beside it. A positive charge is red and a negative charge
blue, which is the usual convention; nothing else is red.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l18_figures.py   ->   book/extras/viz/img/L18-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, RED, GRAY, INK = "#004a85", "#0067b9", "#b01e24", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the separation vector, or the first of two contributions
TEAL = "#0b6b7d"      # the field, or the second of two contributions
AXIS = "#9aa8b6"
FADE = "#b9c2cc"      # what a panel is not about
FILL = "#e3edf6"      # a charged surface or volume
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def lab(ax, x, y, base, sub="", size=16, color=INK, ha="center", va="center", italic=True, bold=False):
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
    w = bb.width / fig.dpi * 72
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va,
                fontweight="bold" if bold else "normal")
    return t


def vec(ax, x, y, name, sub="", size=16, color=INK, ha="center", va="center"):
    """A vector label: bold and upright."""
    return lab(ax, x, y, name, sub, size=size, color=color, ha=ha, va=va, italic=False, bold=True)


def arrow(ax, p0, p1, color=INK, lw=1.8, ls="-", ms=16, alpha=1.0, z=3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, alpha=alpha,
                                 color=color, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0, zorder=z))


def charge(ax, x, y, sign, r=0.16, zorder=5, faded=False):
    fc = FADE if faded else (RED if sign > 0 else NAVY)
    ax.add_patch(Circle((x, y), r, fc=fc, ec="none", zorder=zorder))
    ax.text(x, y - 0.01, "+" if sign > 0 else "−", color="white", fontsize=13, fontweight="bold",
            ha="center", va="center", zorder=zorder + 1)


def point(ax, x, y, color=INK, r=0.07):
    ax.add_patch(Circle((x, y), r, fc=color, ec="none", zorder=5))


def dim(ax, p0, p1, color=GRAY, lw=1.0):
    """A two-headed dimension line."""
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw,
                                                      shrinkA=0, shrinkB=0))


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def axes2d(ax, xr, yr, xl="x", yl="y", size=14):
    arrow(ax, (xr[0], 0), (xr[1], 0), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(ax, (0, yr[0]), (0, yr[1]), color=AXIS, lw=1.2, ms=12, z=1)
    lab(ax, xr[1], -0.28, xl, size=size, color=GRAY, ha="right", va="top")
    lab(ax, 0.18, yr[1], yl, size=size, color=GRAY, ha="left", va="top")


# ---------------------------------------------------------------------------
def coulomb():
    """Lesson 17's construction: the vector R runs from the source to the
    field point."""
    fig, ax = plt.subplots(figsize=(6.4, 3.9))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.6, 6.3); ax.set_ylim(-0.5, 3.6)
    axes2d(ax, (-0.4, 6.0), (-0.4, 3.5))
    src, obs = np.array([1.4, 2.4]), np.array([5.0, 1.0])
    arrow(ax, (0, 0), src, color=GRAY, lw=1.6)
    arrow(ax, (0, 0), obs, color=GRAY, lw=1.6)
    arrow(ax, src, obs, color=PURPLE, lw=2.6, ms=18)
    charge(ax, *src, +1)
    point(ax, *obs, color=INK)
    vec(ax, 0.4, 1.45, "r′", color=GRAY)
    vec(ax, 2.7, 0.2, "r", color=GRAY)
    vec(ax, 3.5, 2.2, "R = r − r′", color=PURPLE, ha="left")
    lab(ax, 1.4, 2.82, "Q", size=16, color=RED)
    ax.text(1.66, 2.86, "source", fontsize=12.5, color=GRAY, ha="left", va="center")
    ax.text(5.12, 0.68, "field point", fontsize=12.5, color=GRAY, ha="left", va="center")
    ax.text(-0.12, -0.18, "O", fontsize=12.5, color=GRAY, ha="right", va="top")
    save(fig, "L18-coulomb.svg")


# ---------------------------------------------------------------------------
def force_pair():
    """Coulomb's law in a picture: the force on each charge lies along the
    line between them, outward for like charges and inward for unlike."""
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.5, 6.5); ax.set_ylim(-1.15, 3.2)
    xa, xb, f = 1.6, 4.4, 1.25
    for y, s2 in ((2.2, +1), (0.0, -1)):
        ax.plot([xa, xb], [y, y], color=AXIS, lw=1.0, ls="--", zorder=1)
        out = 1 if s2 > 0 else -1
        arrow(ax, (xa, y), (xa - out * f, y), color=PURPLE, lw=2.6, ms=18)
        arrow(ax, (xb, y), (xb + out * f, y), color=PURPLE, lw=2.6, ms=18)
        charge(ax, xa, y, +1, r=0.2); charge(ax, xb, y, s2, r=0.2)
        lab(ax, xa, y + 0.5, "Q", "1", color=RED)
        lab(ax, xb, y + 0.5, "Q", "2", color=RED if s2 > 0 else NAVY)
    vec(ax, xa - f - 0.1, 2.2 + 0.36, "F", color=PURPLE, ha="left")
    vec(ax, xb + f + 0.1, 2.2 + 0.36, "F", color=PURPLE, ha="right")
    vec(ax, xa + f / 2 + 0.25, 0.36, "F", color=PURPLE)
    vec(ax, xb - f / 2 - 0.25, 0.36, "F", color=PURPLE)
    dim(ax, (xa, -0.7), (xb, -0.7), color=TEAL, lw=1.6)
    for x in (xa, xb):
        ax.plot([x, x], [-0.9, -0.3], color=TEAL, lw=1.0)
    lab(ax, (xa + xb) / 2, -0.98, "R", color=TEAL, va="center")
    save(fig, "L18-force-pair.svg")


# ---------------------------------------------------------------------------
def superposition():
    """Two source charges act on Q. Each force is the one that source would
    exert alone, and the total is their vector sum."""
    fig, ax = plt.subplots(figsize=(6.0, 4.5))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.5, 6.6); ax.set_ylim(-0.6, 4.6)
    s1, s2, P = np.array([0.4, 3.5]), np.array([0.9, 0.2]), np.array([3.3, 1.9])
    f1 = 1.9 * (P - s1) / np.linalg.norm(P - s1)
    f2 = 1.5 * (P - s2) / np.linalg.norm(P - s2)
    for s in (s1, s2):
        ax.plot(*zip(s, P), color=AXIS, lw=1.0, ls="--", zorder=1)
    ax.plot(*zip(P + f1, P + f1 + f2), color=AXIS, lw=1.0, ls="--", zorder=1)
    ax.plot(*zip(P + f2, P + f1 + f2), color=AXIS, lw=1.0, ls="--", zorder=1)
    arrow(ax, P, P + f1, color=PURPLE, lw=2.4, ms=17)
    arrow(ax, P, P + f2, color=TEAL, lw=2.4, ms=17)
    arrow(ax, P, P + f1 + f2, color=NAVY, lw=3.0, ms=20)
    charge(ax, *s1, +1, r=0.2); charge(ax, *s2, +1, r=0.2); charge(ax, *P, +1, r=0.2)
    lab(ax, s1[0] + 0.45, s1[1] + 0.3, "Q", "1", color=RED)
    lab(ax, s2[0] + 0.5, s2[1] - 0.3, "Q", "2", color=RED)
    lab(ax, P[0] - 0.12, P[1] + 0.45, "Q", color=RED)
    vec(ax, *(P + f1 + np.array([-0.2, -0.42])), "F", "1", color=PURPLE)
    vec(ax, *(P + f2 + np.array([-0.3, 0.4])), "F", "2", color=TEAL)
    vec(ax, *(P + f1 + f2 + np.array([0.12, 0.12])), "F", color=NAVY, ha="left", size=17)
    save(fig, "L18-superposition.svg")


# ---------------------------------------------------------------------------
def example_panel(mode):
    """The worked example, one panel of a compare frame: the force on q3 from
    q1 alone (mode "f31"), from q2 alone ("f32"), and both with their sum
    ("sum"). Forces are drawn at 1.25 units per mN in all three."""
    fig, ax = plt.subplots(figsize=(4.0, 3.45))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.9, 6.3); ax.set_ylim(-3.1, 4.5)
    axes2d(ax, (-0.9, 6.1), (-3.0, 4.4), "x (m)", "y (m)", size=13)
    for k in (-1, 1, 2):
        ax.plot([-0.07, 0.07], [k, k], color=AXIS, lw=1)
    for k in range(1, 6):
        ax.plot([k, k], [-0.07, 0.07], color=AXIS, lw=1)
    for k in (2, 4):
        ax.text(k, -0.2, str(k), fontsize=12, color=GRAY, ha="center", va="top")
    q1, q2, q3 = np.array([0, 3.0]), np.array([0, -2.0]), np.array([4.0, 0])
    k = 1.25
    f31, f32 = k * np.array([-1.726, 1.294]), k * np.array([0.804, 0.402])
    one, two = mode in ("f31", "sum"), mode in ("f32", "sum")
    if one:
        ax.plot(*zip(q1, q3), color=GRAY, lw=1.0, ls="--", zorder=1)
        arrow(ax, q3, q3 + f31, color=PURPLE, lw=2.6, ms=18)
        vec(ax, *(q3 + f31 + np.array([-0.15, -0.5])), "F", "31", color=PURPLE, ha="right", size=17)
    if two:
        ax.plot(*zip(q2, q3), color=GRAY, lw=1.0, ls="--", zorder=1)
        arrow(ax, q3, q3 + f32, color=TEAL, lw=2.6, ms=18)
        vec(ax, *(q3 + f32 + np.array([0.12, 0.1])), "F", "32", color=TEAL, ha="left", size=17)
    if mode == "f31":
        vec(ax, 1.75, 2.15, "R", "31", color=GRAY, ha="left")
    if mode == "f32":
        vec(ax, 1.75, -1.62, "R", "32", color=GRAY, ha="left")
    if mode == "sum":
        ax.plot(*zip(q3 + f31, q3 + f31 + f32), color=AXIS, lw=1.0, ls="--", zorder=1)
        ax.plot(*zip(q3 + f32, q3 + f31 + f32), color=AXIS, lw=1.0, ls="--", zorder=1)
        arrow(ax, q3, q3 + f31 + f32, color=NAVY, lw=3.0, ms=20)
        vec(ax, *(q3 + f31 + f32 + np.array([0.15, 0.3])), "F", "3", color=NAVY, ha="left", size=17)
    charge(ax, *q1, -1, r=0.22, faded=not one)
    charge(ax, *q2, +1, r=0.22, faded=not two)
    charge(ax, *q3, +1, r=0.22)
    c1, c2 = (NAVY if one else FADE), (RED if two else FADE)
    lab(ax, -0.6, 3.5, "q", "1", color=c1, ha="right")
    ax.text(-0.45, 2.55, "−3 μC", fontsize=13, color=c1, ha="right", va="center")
    lab(ax, -0.6, -1.5, "q", "2", color=c2, ha="right")
    ax.text(-0.45, -2.45, "1 μC", fontsize=13, color=c2, ha="right", va="center")
    lab(ax, 4.5, -1.3, "q", "3", color=RED, ha="left")
    ax.text(4.5, -2.2, "2 μC", fontsize=13, color=RED, ha="left", va="center")
    save(fig, f"L18-ex-{mode}.svg")


# ---------------------------------------------------------------------------
def field():
    """The field of a point charge: an arrow at each point of the space
    around Q, along R and shrinking as 1/R². One field point carries the
    separation vector and the field there."""
    fig, ax = plt.subplots(figsize=(5.6, 5.3))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-3.1, 3.3); ax.set_ylim(-3.0, 3.1)
    scale = 1.35                       # arrow length at R = 1
    ang0 = np.radians(30)
    P = 1.7 * np.array([np.cos(ang0), np.sin(ang0)])
    for R, n, off in ((1.0, 12, 0.0), (1.7, 12, 0.0), (2.45, 12, 0.0)):
        for a in np.linspace(0, 2 * np.pi, n, endpoint=False) + off:
            u = np.array([np.cos(a), np.sin(a)])
            if R == 1.7 and abs(a - ang0) < 1e-6:
                continue
            if R == 1.0 and abs(a - ang0) < 1e-6:
                continue               # the separation vector passes here
            arrow(ax, R * u, (R + scale / R ** 2) * u, color=BLUE, lw=1.5, ms=11, alpha=0.6)
    arrow(ax, (0, 0), P, color=PURPLE, lw=2.6, ms=18)
    u = P / np.linalg.norm(P)
    arrow(ax, P, P + scale / 1.7 ** 2 * u, color=TEAL, lw=3.0, ms=18, z=6)
    charge(ax, 0, 0, +1, r=0.2)
    ax.add_patch(Circle(P, 0.09, fc="white", ec=INK, lw=1.4, zorder=7))
    lab(ax, -0.32, -0.36, "Q", color=RED)
    vec(ax, 0.62, 0.78, "R", color=PURPLE, size=17)
    vec(ax, *(P + np.array([0.62, 0.72])), "E", color=TEAL, size=17)
    lab(ax, P[0] + 0.1, P[1] - 0.32, "q", color=INK, size=15)
    save(fig, "L18-field.svg")


# ---------------------------------------------------------------------------
def dipole():
    """A dipole on the y axis and a field point on its bisector. The field
    of +q is purple and the field of −q teal; their sum points along −y."""
    fig, ax = plt.subplots(figsize=(6.2, 5.0))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.6, 5.6); ax.set_ylim(-2.9, 2.6)
    axes2d(ax, (-1.0, 5.4), (-2.8, 2.5), size=15)
    d2, x = 1.2, 3.0
    p, m, P = np.array([0, d2]), np.array([0, -d2]), np.array([x, 0])
    ax.plot(*zip(p, P), color=GRAY, lw=1.2, ls="--", zorder=1)
    ax.plot(*zip(m, P), color=GRAY, lw=1.2, ls="--", zorder=1)
    up = (P - p) / np.linalg.norm(P - p); um = (P - m) / np.linalg.norm(P - m)
    L = 1.7
    ax.plot(*zip(P + L * up, P + L * (up - um)), color=AXIS, lw=1.0, ls="--", zorder=1)
    ax.plot(*zip(P - L * um, P + L * (up - um)), color=AXIS, lw=1.0, ls="--", zorder=1)
    arrow(ax, P, P + L * up, color=PURPLE, lw=2.6, ms=18)
    arrow(ax, P, P - L * um, color=TEAL, lw=2.6, ms=18)
    arrow(ax, P, P + L * (up - um), color=NAVY, lw=3.0, ms=20)
    charge(ax, *p, +1, r=0.2); charge(ax, *m, -1, r=0.2)
    point(ax, *P, r=0.08)
    lab(ax, -0.32, d2, "+q", color=RED, ha="right")
    lab(ax, -0.32, -d2, "−q", color=NAVY, ha="right")
    dim(ax, (-1.15, -d2), (-1.15, d2))
    lab(ax, -1.28, 0.32, "d", color=GRAY, ha="right")
    vec(ax, 1.5, 0.98, "R", "+", color=GRAY)
    vec(ax, 0.95, -1.32, "R", "−", color=GRAY)
    vec(ax, *(P + L * up + np.array([0.15, 0.05])), "E", "+", color=PURPLE, ha="left", size=17)
    vec(ax, 1.35, -0.3, "E", "−", color=TEAL, ha="left", size=17)
    vec(ax, *(P + L * (up - um) + np.array([0.18, -0.1])), "E", color=NAVY, ha="left", size=17)
    lab(ax, x + 0.12, 0.36, "(x, 0)", size=14, color=INK, ha="left", italic=False)
    save(fig, "L18-dipole.svg")


# ---------------------------------------------------------------------------
def density(kind):
    """One panel of the compare frame: a line, a surface, or a volume of
    charge, with one element in purple. The element holds the charge dQ."""
    fig, ax = plt.subplots(figsize=(4.6, 3.4))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(0, 6); ax.set_ylim(0, 4.4)
    if kind == "line":
        t = np.linspace(0, 1, 200)
        x = 0.6 + 4.8 * t
        y = 1.5 + 1.5 * np.sin(1.9 * t + 0.2) * t ** 0.6
        ax.plot(x, y, color=NAVY, lw=5, solid_capstyle="round")
        i0, i1 = 95, 118
        ax.plot(x[i0:i1], y[i0:i1], color=PURPLE, lw=9, solid_capstyle="butt")
        xm, ym = x[(i0 + i1) // 2], y[(i0 + i1) // 2]
        lab(ax, xm - 0.15, ym + 0.62, "dQ", color=PURPLE, size=20)
        lab(ax, xm + 0.3, ym - 0.6, "dℓ", color=INK, size=18)
        lab(ax, 1.35, 1.0, "ρ", "ℓ", color=NAVY, size=20)
    elif kind == "surface":
        sh = 1.5
        quad = np.array([[0.5, 0.8], [4.4, 0.8], [4.4 + sh, 3.5], [0.5 + sh, 3.5]])
        ax.add_patch(Polygon(quad, closed=True, fc=FILL, ec=NAVY, lw=2.0, joinstyle="round"))
        def at(u, v):
            return np.array([0.5 + 3.9 * u + sh * v, 0.8 + 2.7 * v])
        patch = np.array([at(0.48, 0.42), at(0.64, 0.42), at(0.64, 0.66), at(0.48, 0.66)])
        ax.add_patch(Polygon(patch, closed=True, fc=PURPLE, ec="none"))
        c = patch.mean(axis=0)
        lab(ax, c[0] - 0.1, c[1] + 0.8, "dQ", color=PURPLE, size=20)
        lab(ax, c[0] + 0.85, c[1] - 0.15, "ds", color=INK, size=18)
        lab(ax, 1.5, 1.35, "ρ", "s", color=NAVY, size=20)
    else:
        th = np.linspace(0, 2 * np.pi, 200)
        r = 1.0 + 0.1 * np.cos(3 * th + 0.6) + 0.06 * np.sin(2 * th)
        ax.add_patch(Polygon(np.c_[3.0 + 2.45 * r * np.cos(th), 2.15 + 1.75 * r * np.sin(th)],
                             closed=True, fc=FILL, ec=NAVY, lw=2.0))
        # a small cube, drawn as three faces
        o, s, k = np.array([3.2, 2.0]), 0.5, np.array([0.2, 0.17])
        front = np.array([o, o + [s, 0], o + [s, s], o + [0, s]])
        top = np.array([o + [0, s], o + [s, s], o + [s, s] + k, o + [0, s] + k])
        side = np.array([o + [s, 0], o + [s, 0] + k, o + [s, s] + k, o + [s, s]])
        ax.add_patch(Polygon(front, closed=True, fc=PURPLE, ec="white", lw=0.8))
        ax.add_patch(Polygon(top, closed=True, fc=PURPLE, ec="white", lw=0.8, alpha=0.75))
        ax.add_patch(Polygon(side, closed=True, fc=PURPLE, ec="white", lw=0.8, alpha=0.55))
        lab(ax, o[0] + 0.2, o[1] + 1.2, "dQ", color=PURPLE, size=20)
        lab(ax, o[0] + 1.15, o[1] + 0.2, "dv", color=INK, size=18)
        lab(ax, 1.65, 1.6, "ρ", "v", color=NAVY, size=20)
    save(fig, f"L18-density-{kind}.svg")


# ---------------------------------------------------------------------------
def sum_to_integral():
    """Left: point charges, the vector from each to the field point, and the
    field there. Right: a continuous distribution, one element dQ, its
    vector R, and its contribution dE. Wide and low, for a figure-first
    frame, whose figure is a strip across the top of the slide."""
    fig, ax = plt.subplots(figsize=(11.0, 2.6))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(0, 19.6); ax.set_ylim(0, 4.3)
    # the sum
    P = np.array([6.6, 2.5])
    qs = [np.array(v) for v in ((0.6, 3.6), (2.0, 2.2), (0.9, 0.7), (3.4, 0.8))]
    for q in qs:
        arrow(ax, q, P - 0.16 * (P - q) / np.linalg.norm(P - q), color=PURPLE, lw=1.5, ms=13)
        charge(ax, *q, +1, r=0.22)
    arrow(ax, P, P + np.array([1.5, 0.5]), color=TEAL, lw=3.0, ms=19)
    point(ax, *P, r=0.1)
    lab(ax, 1.25, 3.85, "Q", "1", color=RED, size=17)
    lab(ax, 1.35, 2.1, "Q", "2", color=RED, size=17, ha="right")
    lab(ax, 4.05, 0.6, "Q", "N", color=RED, size=17)
    vec(ax, 3.9, 3.55, "r − r", "n", color=PURPLE, size=17)
    vec(ax, 8.3, 3.1, "E", color=TEAL, size=18, ha="left")
    # between the two
    arrow(ax, (9.6, 2.1), (11.0, 2.1), color=GRAY, lw=2.2, ms=20)
    # the integral
    th = np.linspace(0, 2 * np.pi, 200)
    r = 1.0 + 0.1 * np.cos(2 * th + 0.4) + 0.06 * np.sin(3 * th)
    cx, cy = 13.2, 2.1
    ax.add_patch(Polygon(np.c_[cx + 1.7 * r * np.cos(th), cy + 1.75 * r * np.sin(th)],
                         closed=True, fc=FILL, ec=NAVY, lw=2.0))
    e = np.array([13.5, 1.75])
    ax.add_patch(Polygon(np.array([e + [-0.19, -0.19], e + [0.19, -0.19], e + [0.19, 0.19], e + [-0.19, 0.19]]),
                         closed=True, fc=NAVY, ec="none", zorder=4))
    P2 = np.array([17.3, 2.6])
    u = (P2 - e) / np.linalg.norm(P2 - e)
    arrow(ax, e, P2 - 0.16 * u, color=PURPLE, lw=2.6, ms=18)
    arrow(ax, P2, P2 + 1.3 * u, color=TEAL, lw=3.0, ms=19)
    point(ax, *P2, r=0.1)
    lab(ax, 12.75, 1.5, "dQ", color=NAVY, size=18)
    vec(ax, 15.75, 2.85, "r − r′", color=PURPLE, size=17)
    vec(ax, 18.75, 3.3, "dE", color=TEAL, size=18, ha="left")
    save(fig, "L18-sum-to-integral.svg")


# ---------------------------------------------------------------------------
def line_charge():
    """The finite line on the z axis, drawn large for the pen: the element at
    z′, its vector R to the field point, and its field dE, with the mirror
    element dashed."""
    fig, ax = plt.subplots(figsize=(5.2, 4.95))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.5, 5.3); ax.set_ylim(-3.2, 3.3)
    arrow(ax, (0, -3.1), (0, 3.2), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(ax, (-0.6, 0), (5.1, 0), color=AXIS, lw=1.2, ms=12, z=1)
    lab(ax, 0.2, 3.2, "z", size=15, color=GRAY, ha="left", va="top")
    lab(ax, 5.1, -0.2, "ρ", size=15, color=GRAY, ha="right", va="top")
    h = 2.4
    ax.plot([0, 0], [-h, h], color=NAVY, lw=6, solid_capstyle="butt", zorder=2)
    for yy, txt in ((h, "L/2"), (-h, "−L/2")):
        ax.plot([-0.14, 0.14], [yy, yy], color=INK, lw=1.2)
        lab(ax, -0.26, yy, txt, size=15, color=INK, ha="right")
    lab(ax, -0.3, 0.6, "ρ", "ℓ", color=NAVY, ha="right", size=17)
    zp, P = 1.5, np.array([3.0, 0])
    src, img = np.array([0, zp]), np.array([0, -zp])
    arrow(ax, img, P, color=PURPLE, lw=1.4, ls="--", alpha=0.7)
    arrow(ax, src, P, color=PURPLE, lw=2.6, ms=18)
    ax.add_patch(Circle(src, 0.13, fc=INK, ec="none", zorder=5))
    ax.add_patch(Circle(img, 0.13, fc=GRAY, ec="none", zorder=5))
    lab(ax, 0.28, zp + 0.3, "dQ", size=16, color=INK, ha="left")
    lab(ax, -0.28, zp, "z′", size=15, color=INK, ha="right")
    lab(ax, -0.28, -zp, "−z′", size=15, color=GRAY, ha="right")
    vec(ax, 1.75, 1.05, "R", color=PURPLE, size=18)
    # the substitution angle α at the field point, between the ρ axis and R
    a0 = np.degrees(np.arctan2(zp, -P[0]))
    tt = np.radians(np.linspace(a0, 180, 30))
    ax.plot(P[0] + 1.0 * np.cos(tt), P[1] + 1.0 * np.sin(tt), color=INK, lw=1.0)
    am = np.radians((a0 + 180) / 2)
    lab(ax, P[0] + 1.3 * np.cos(am), P[1] + 1.3 * np.sin(am), "α", size=15, color=INK)
    u1 = (P - src) / np.linalg.norm(P - src); u2 = (P - img) / np.linalg.norm(P - img)
    L = 1.35
    arrow(ax, P, P + L * u2, color=TEAL, lw=1.6, ls="--", alpha=0.7)
    arrow(ax, P, P + L * u1, color=TEAL, lw=3.0, ms=19)
    vec(ax, *(P + L * u1 + np.array([0.12, -0.3])), "dE", color=TEAL, ha="left", size=18)
    point(ax, *P, r=0.09)
    dim(ax, (0, -0.5), (P[0], -0.5))
    lab(ax, P[0] / 2 + 0.55, -0.78, "ρ", size=16, color=GRAY, va="top")
    save(fig, "L18-line-charge.svg")


# ---------------------------------------------------------------------------
def limit_far():
    """From far away the line is a point charge."""
    fig, ax = plt.subplots(figsize=(4.0, 2.75))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.9, 6.2); ax.set_ylim(-1.6, 1.8)
    ax.plot([0, 0], [-0.45, 0.45], color=NAVY, lw=6, solid_capstyle="butt")
    P = np.array([4.1, 0])
    ax.plot([0, P[0]], [0, 0], color=AXIS, lw=1.0, ls="--", zorder=1)
    arrow(ax, P, P + [1.4, 0], color=PURPLE, lw=3.0, ms=19)
    point(ax, *P, r=0.09)
    dim(ax, (-0.45, -0.45), (-0.45, 0.45))
    lab(ax, -0.62, 0.0, "L", color=GRAY, ha="right", size=18)
    dim(ax, (0, -0.95), (P[0], -0.95))
    lab(ax, P[0] / 2, -1.3, "ρ", color=GRAY, size=18)
    vec(ax, P[0] + 0.75, 0.48, "E", color=PURPLE, size=19)
    save(fig, "L18-limit-far.svg")


def limit_near():
    """From close by the line has no ends: the field is the same at every
    height and points straight out."""
    fig, ax = plt.subplots(figsize=(4.0, 2.75))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.6, 4.5); ax.set_ylim(-1.6, 1.8)
    ax.plot([0, 0], [-1.6, 1.8], color=NAVY, lw=6, solid_capstyle="butt")
    x0 = 1.1
    for y in (-1.0, 1.0):
        arrow(ax, (x0, y), (x0 + 1.5, y), color=TEAL, lw=2.0, ms=15, alpha=0.5)
    arrow(ax, (x0, 0), (x0 + 1.5, 0), color=TEAL, lw=3.0, ms=19)
    point(ax, x0, 0, r=0.09)
    dim(ax, (0, -0.45), (x0, -0.45))
    lab(ax, x0 / 2, -0.8, "ρ", color=GRAY, size=18)
    lab(ax, -0.4, 0.75, "L", color=GRAY, ha="right", size=18)
    arrow(ax, (-0.4, 1.05), (-0.4, 1.7), color=GRAY, lw=1.0, ms=10)
    arrow(ax, (-0.4, 0.45), (-0.4, -1.5), color=GRAY, lw=1.0, ms=10)
    vec(ax, x0 + 1.75, 0.0, "E", color=TEAL, size=19, ha="left")
    save(fig, "L18-limit-near.svg")


def limit_plot():
    """The exact field of the finite line against distance, on logarithmic
    axes, between the infinite-line limit (teal) and the point-charge limit
    (purple). The field is in units of ρℓ/4πεL."""
    fig, ax = plt.subplots(figsize=(4.0, 2.75))
    u = np.logspace(-1.5, 1.5, 300)                 # ρ/L
    ax.loglog(u, 2 / u, color=TEAL, lw=2.0, ls="--")
    ax.loglog(u, 1 / u ** 2, color=PURPLE, lw=2.0, ls="--")
    ax.loglog(u, 1 / (u * np.sqrt(u ** 2 + 0.25)), color=NAVY, lw=3.2)
    ax.set_xlim(10 ** -1.5, 10 ** 1.5); ax.set_ylim(10 ** -3.2, 10 ** 2.6)
    ax.set_xticks([0.1, 1, 10]); ax.set_xticklabels(["0.1", "1", "10"], fontsize=13, color=GRAY)
    ax.set_yticks([]); ax.minorticks_off()
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
    ax.tick_params(axis="x", color=AXIS, length=4)
    ax.patch.set_alpha(0)
    ax.set_xlabel("ρ / L", fontsize=15, color=GRAY, fontstyle="italic")
    ax.set_ylabel("E", fontsize=16, color=NAVY, fontstyle="italic", rotation=0, labelpad=12)
    ax.text(3.2, 10 ** 0.45, "1/ρ", color=TEAL, fontsize=17, fontstyle="italic", ha="left", va="center")
    ax.text(0.115, 10 ** 2.15, "1/ρ²", color=PURPLE, fontsize=17, fontstyle="italic", ha="left", va="center")
    save(fig, "L18-limit-plot.svg")


if __name__ == "__main__":
    coulomb()
    force_pair()
    superposition()
    for mode in ("f31", "f32", "sum"):
        example_panel(mode)
    field()
    dipole()
    for kind in ("line", "surface", "volume"):
        density(kind)
    sum_to_integral()
    line_charge()
    limit_far()
    limit_near()
    limit_plot()
