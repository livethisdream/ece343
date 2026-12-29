#!/usr/bin/env python3
"""L21 figures: the point form of Gauss's law.

    L21-shrink.svg         a closed surface S shrinking onto a point inside a
                           charge, with the volume Δv it encloses
    L21-sources.svg        three fields, each with a small test region: one
                           inside a charge, one outside a point charge, and a
                           uniform one
    L21-cylinder.svg       Lesson 20's cylinder of uniform charge in cross
                           section, with its flux density inside and outside
    L21-ball-density.svg   a ball whose charge density grows with radius
    L21-ball-volume.svg    the same ball, counted shell by shell
    L21-ball-surface.svg   the same ball, counted by the flux through r = a
    L21-slab.svg           a slab of uniform charge and the flux density it
                           sets up, inside and outside
    L21-ep.svg             the example problem: a cylinder with more charge
                           toward its edge, and the two field points
    L21-lines.svg          flux lines that begin on a positive charge and end
                           on a negative one
    L21-form-integral.svg  the integral form: a surface around a charge
    L21-form-point.svg     the point form: one point in a field

Most figures sit beside a step column, so each is drawn on a small canvas
with large type and room to write on. Where a frame's equations color two
quantities, the figure draws the first in purple and the second in teal.
Charge is red, the convention for positive charge, and the field is navy.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l21_figures.py   ->   book/extras/viz/img/L21-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle, Polygon, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, point, charge, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the first colored quantity of a frame
TEAL = "#0b6b7d"      # the second
RED = "#b01e24"       # positive charge, and nothing else
FILL = "#f6dcdd"      # a region of charge
AXIS = "#9aa8b6"
RULE = "#c7d2e0"
TINT = "#d3e7eb"      # the volume or the point a frame is about, under a teal label


def frame(figsize, xlim, ylim):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def blob(scale, n=240, cx=0.0, cy=0.0):
    """A smooth closed curve that is plainly not a sphere."""
    t = np.linspace(0, 2 * np.pi, n)
    r = scale * (1 + 0.13 * np.cos(3 * t + 0.6) + 0.08 * np.sin(2 * t))
    return np.column_stack([cx + r * np.cos(t), cy + r * np.sin(t)])


def annulus(ax, r0, r1, color, z=1):
    """A filled ring, so that shaded rings do not stack their alphas."""
    t = np.linspace(0, 2 * np.pi, 72)
    ring = np.concatenate([np.column_stack([r1 * np.cos(t), r1 * np.sin(t)]),
                           np.column_stack([r0 * np.cos(t[::-1]), r0 * np.sin(t[::-1])])])
    ax.add_patch(Polygon(ring, closed=True, fc=color, ec="none", lw=0, zorder=z))


def graded(ax, a, n=13):
    """A disk of charge whose density grows in proportion to the radius."""
    for i in range(n):
        r0, r1 = a * i / n, a * (i + 1) / n
        annulus(ax, r0, r1, to_rgba(RED, 0.04 + 0.32 * r1 / a))
    ax.add_patch(Circle((0, 0), a, fc="none", ec=RED, lw=1.4, zorder=2))


def radial(ax, r, length, angles, color, lw=2.0, ms=14, c=(0.0, 0.0)):
    for a in angles:
        u = np.array([np.cos(a), np.sin(a)])
        p = np.array(c) + r * u
        arrow(ax, p, p + length * u, color=color, lw=lw, ms=ms)


# ---------------------------------------------------------------------------
def shrink():
    """Gauss's law on a surface that shrinks onto one point of a charge."""
    fig, ax = frame((6.0, 5.4), (-3.0, 3.0), (-2.7, 2.7))
    ax.add_patch(Rectangle((-2.9, -2.6), 5.8, 5.2, fc=FILL, ec="none", zorder=0))
    for s in (2.0, 1.4):
        ax.add_patch(Polygon(blob(s), closed=True, fc="none", ec=GRAY, lw=1.4,
                             ls=(0, (5, 3)), zorder=2))
    inner = blob(0.78)
    ax.add_patch(Polygon(inner, closed=True, fc=TINT, ec=PURPLE, lw=2.8, zorder=3))
    for i in range(10, 240, 40):
        p = inner[i]
        u = p / np.hypot(*p)
        arrow(ax, p, p + 0.46 * u, color=NAVY, lw=1.8, ms=13, z=4)
    point(ax, 0, 0, color=NAVY, r=0.065)
    lab(ax, 0.02, -0.34, "Δv", size=18, color=TEAL)
    lab(ax, -0.3, 1.08, "S", size=19, color=PURPLE)
    vec(ax, 1.5, 0.42, "D", size=18, color=NAVY)
    lab(ax, -2.45, 2.12, "ρ", "v", size=19, color=RED)
    save(fig, "L21-shrink.svg")


def sources():
    """Three fields and a small test region in each. Only the first region
    holds charge, and only there does more flux leave than enter. The panels
    carry no captions: the steps under the figure are the captions."""
    fig, axs = plt.subplots(1, 3, figsize=(12.4, 3.0))
    for ax in axs:
        ax.set_aspect("equal"); ax.axis("off")
        ax.set_xlim(-2.25, 2.25); ax.set_ylim(-1.65, 1.65)
    ring = dict(fc="none", ec=PURPLE, lw=2.6, ls=(0, (5, 3)), zorder=4)

    # inside a uniform volume charge: D grows in proportion to r
    ax = axs[0]
    ax.add_patch(Circle((0, 0), 1.6, fc=FILL, ec="none", zorder=0))
    ax.add_patch(Circle((0, 0), 0.75, **ring))
    for r in (0.4, 0.8, 1.2):
        ang = np.radians(np.arange(0, 360, 45) + (22.5 if r == 0.8 else 0))
        radial(ax, r, 0.42 * r, ang, NAVY, lw=2.2, ms=11)
    lab(ax, -1.9, 1.3, "ρ", "v", size=20, color=RED)

    # outside a point charge: D spreads, and falls as 1/r²
    ax = axs[1]
    charge(ax, 0, 0, +1, r=0.14)
    ax.add_patch(Circle((0.74, 0.62), 0.42, **ring))
    for r in (0.5, 0.92, 1.3):
        ang = np.radians(np.arange(0, 360, 45) + (22.5 if r == 0.92 else 0))
        radial(ax, r, min(0.19 / r ** 2, 0.44), ang, NAVY, lw=2.2, ms=11)

    # a uniform field
    ax = axs[2]
    ax.add_patch(Circle((0, 0), 0.75, **ring))
    for y in (-1.2, -0.6, 0.0, 0.6, 1.2):
        for x in (-1.5, -0.35, 0.8):
            arrow(ax, (x, y), (x + 0.7, y), color=NAVY, lw=2.2, ms=11)
    fig.subplots_adjust(wspace=0.0, left=0.0, right=1.0)
    save(fig, "L21-sources.svg")


def cylinder():
    """Lesson 20's cylinder in cross section. The flux density grows with ρ
    inside the charge (purple) and falls as 1/ρ outside it (teal)."""
    fig, ax = frame((5.8, 5.8), (-2.75, 2.75), (-2.75, 2.75))
    a = 1.25
    ax.add_patch(Circle((0, 0), a, fc=FILL, ec=RED, lw=1.4, zorder=1))
    ang = np.radians(np.arange(0, 360, 45))
    for r in (0.3, 0.72):
        radial(ax, r, 0.44 * r / 0.72, ang + (np.pi / 8 if r == 0.72 else 0), PURPLE, lw=2.2, ms=13)
    for r in (1.36, 2.02):
        radial(ax, r, 0.58 * a / r, ang + (np.pi / 8 if r == 2.02 else 0), TEAL, lw=2.2, ms=13)
    th = np.radians(270)
    ax.plot([0, a * np.cos(th)], [0, a * np.sin(th)], color=GRAY, lw=1.2, zorder=2)
    lab(ax, 0.14, -0.78, "a", size=18, color=GRAY)
    lab(ax, -0.72, 0.62, "ρ", "v", size=18, color=RED)
    lab(ax, -2.65, 2.5, "ρ < a", size=18, color=PURPLE, ha="left")
    lab(ax, 2.65, 2.5, "ρ > a", size=18, color=TEAL, ha="right")
    save(fig, "L21-cylinder.svg")


def ball(k):
    fig, ax = frame((4.6, 3.2), (-2.5, 2.5), (-1.74, 1.74))
    a = 1.3
    if k == 0:                       # the density, read from the field
        graded(ax, a)
        ang = np.radians(np.arange(0, 360, 60))
        for r in (0.42, 0.88):
            radial(ax, r, 0.34 * (r / 0.88) ** 2 + 0.06, ang + (np.pi / 6 if r == 0.42 else 0),
                   NAVY, lw=1.8, ms=12)
        lab(ax, -1.75, 1.3, "ρ", "v", size=18, color=RED)
        ax.plot([0, a * np.cos(-0.26)], [0, a * np.sin(-0.26)], color=GRAY, lw=1.1, zorder=3)
        lab(ax, 0.8, -0.42, "a", size=17, color=GRAY)
        name = "L21-ball-density.svg"
    elif k == 1:                     # the charge counted through the volume
        graded(ax, a)
        r0, r1 = 0.78, 0.96
        annulus(ax, r0, r1, to_rgba(PURPLE, 0.6), z=3)
        ax.plot([1.0, 1.75], [0.35, 0.9], color=PURPLE, lw=1.1, zorder=4)
        lab(ax, 2.02, 1.0, "dv", size=18, color=PURPLE)
        name = "L21-ball-volume.svg"
    else:                            # the charge counted on the surface
        ax.add_patch(Circle((0, 0), a, fc=to_rgba(RED, 0.07), ec=TEAL, lw=3.0, zorder=2))
        radial(ax, a, 0.5, np.radians(np.arange(0, 360, 45)), TEAL, lw=2.0, ms=13)
        lab(ax, 2.1, 1.0, "D", "0", size=18, color=TEAL, italic=True)
        lab(ax, -1.8, -1.3, "r = a", size=17, color=TEAL)
        name = "L21-ball-surface.svg"
    save(fig, name)


def slab():
    """A slab of uniform charge between x = −d and x = d: the flux density
    as arrows on the slab, and as a plot against x."""
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.0, 6.0), gridspec_kw={"height_ratios": [1, 1.15]})
    d, X = 1.0, 2.6
    for q in (ax, bx):
        q.axis("off"); q.set_xlim(-X - 0.2, X + 0.45)
    ax.set_ylim(-1.15, 1.35)
    ax.add_patch(Rectangle((-d, -1.0), 2 * d, 2.0, fc=FILL, ec="none", zorder=0))
    for x in (-d, d):
        ax.plot([x, x], [-1.0, 1.0], color=RED, lw=1.4)
    for y in (-0.55, 0.0, 0.55):
        for s in (-1, 1):
            arrow(ax, (s * 0.18, y), (s * 0.40, y), color=PURPLE, lw=2.2, ms=12)
            arrow(ax, (s * 0.52, y), (s * 0.96, y), color=PURPLE, lw=2.2, ms=13)
            arrow(ax, (s * 1.12, y), (s * 1.74, y), color=TEAL, lw=2.2, ms=13)
            arrow(ax, (s * 1.9, y), (s * 2.52, y), color=TEAL, lw=2.2, ms=13)
    lab(ax, 0, 1.2, "ρ", "v", size=18, color=RED)

    bx.set_ylim(-1.75, 1.7)
    arrow(bx, (-X, 0), (X + 0.15, 0), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(bx, (0, -1.45), (0, 1.6), color=AXIS, lw=1.2, ms=12, z=1)
    lab(bx, X + 0.3, 0, "x", size=17, color=GRAY)
    lab(bx, 0.16, 1.5, "D", "x", size=18, color=INK, ha="left")
    for x in (-d, d):
        bx.plot([x, x], [-1.0, 1.0], color=RULE, lw=1.2, ls=(0, (4, 3)), zorder=1)
    bx.plot([-d, d], [-1, 1], color=PURPLE, lw=3.2, solid_capstyle="round", zorder=3)
    bx.plot([d, X - 0.1], [1, 1], color=TEAL, lw=3.2, solid_capstyle="round", zorder=3)
    bx.plot([-X + 0.1, -d], [-1, -1], color=TEAL, lw=3.2, solid_capstyle="round", zorder=3)
    lab(bx, -d, 0.22, "−d", size=17, color=GRAY)
    lab(bx, d, -0.24, "d", size=17, color=GRAY)
    lab(bx, 1.75, 1.32, "ρ", "v", size=18, color=TEAL, ha="center")
    lab(bx, 1.98, 1.32, "d", size=18, color=TEAL, ha="left")
    lab(bx, -2.02, -1.34, "−ρ", "v", size=18, color=TEAL, ha="center")
    lab(bx, -1.7, -1.34, "d", size=18, color=TEAL, ha="left")
    fig.subplots_adjust(hspace=0.02)
    save(fig, "L21-slab.svg")


def ep():
    """The example problem: the density grows toward the edge of the
    cylinder, and the two field points sit inside and outside it."""
    fig, ax = frame((6.4, 3.3), (-2.4, 5.4), (-2.0, 2.0))
    a = 1.6
    graded(ax, a, n=14)
    arrow(ax, (0, 0), (4.6, 0), color=AXIS, lw=1.2, ms=12, z=3)
    lab(ax, 4.8, 0, "ρ", size=18, color=GRAY)
    for x, name in ((0.8, "1 cm"), (3.2, "4 cm")):
        point(ax, x, 0, color=NAVY, r=0.085)
        ax.text(x, -0.42, name, ha="center", va="center", fontsize=16, color=NAVY)
    th = np.radians(125)
    ax.plot([0, a * np.cos(th)], [0, a * np.sin(th)], color=GRAY, lw=1.2, zorder=3)
    ax.text(-1.2, 1.72, "a = 2 cm", ha="right", va="center", fontsize=16, color=GRAY)
    save(fig, "L21-ep.svg")


def lines():
    """Flux lines begin on the positive charge and end on the negative one."""
    fig, ax = frame((6.0, 4.6), (-2.75, 2.75), (-2.1, 2.1))
    d = 1.1

    def field(p):
        e = np.zeros(2)
        for q, cx in ((1, -d), (-1, d)):
            r = p - np.array([cx, 0.0])
            e += q * r / (np.hypot(*r) ** 3 + 1e-12)
        return e / np.hypot(*e)

    for th in np.radians([0, 30, 60, 90, 125, 235, 270, 300, 330]):
        p = np.array([-d + 0.2 * np.cos(th), 0.2 * np.sin(th)])
        pts = [p]
        for _ in range(4000):
            p = p + 0.01 * field(p)
            if np.hypot(p[0] - d, p[1]) < 0.2 or abs(p[0]) > 2.7 or abs(p[1]) > 2.05:
                break
            pts.append(p)
        pts = np.array(pts)
        ax.plot(pts[:, 0], pts[:, 1], color=NAVY, lw=1.7, zorder=2)
        m = len(pts) // 2
        arrow(ax, pts[m - 4], pts[m + 4], color=NAVY, lw=1.7, ms=15, z=3)
    charge(ax, -d, 0, +1, r=0.2)
    charge(ax, d, 0, -1, r=0.2)
    save(fig, "L21-lines.svg")


def form(k):
    """The two forms of one law: a surface around a charge (purple), and one
    point of the field (teal)."""
    fig, ax = frame((4.8, 3.5), (-2.6, 2.6), (-1.9, 1.9))
    if k == 0:
        ax.add_patch(Polygon(blob(0.62, cx=-0.1), closed=True, fc=FILL, ec=RED, lw=1.2, zorder=1))
        t = np.linspace(0, 2 * np.pi, 200)
        ax.plot(1.55 * np.cos(t), 1.2 * np.sin(t), color=PURPLE, lw=2.8, zorder=3)
        for a in np.radians(np.arange(0, 360, 45)):
            p = np.array([1.55 * np.cos(a), 1.2 * np.sin(a)])
            n = np.array([np.cos(a) / 1.55, np.sin(a) / 1.2]); n /= np.hypot(*n)
            arrow(ax, p, p + 0.5 * n, color=NAVY, lw=1.8, ms=13)
        lab(ax, -1.6, 1.25, "S", size=19, color=PURPLE)
        lab(ax, -0.32, 0.0, "Q", "encl", size=17, color=RED)
        name = "L21-form-integral.svg"
    else:
        ax.add_patch(Rectangle((-2.5, -1.8), 5.0, 3.6, fc=FILL, ec="none", zorder=0))
        for y in (-1.2, -0.4, 0.4, 1.2):
            for x in (-2.1, -1.0, 0.1, 1.2):
                L = 0.26 + 0.17 * (x + 2.1)
                arrow(ax, (x, y), (x + L, y), color=NAVY, lw=1.8, ms=12)
        ax.add_patch(Rectangle((-0.42, -0.26), 0.36, 0.36, fc=TINT, ec=TEAL, lw=2.4, zorder=4))
        lab(ax, -0.24, -0.62, "ρ", "v", size=18, color=TEAL)
        name = "L21-form-point.svg"
    save(fig, name)


if __name__ == "__main__":
    shrink()
    sources()
    cylinder()
    for k in range(3):
        ball(k)
    slab()
    ep()
    lines()
    form(0)
    form(1)
