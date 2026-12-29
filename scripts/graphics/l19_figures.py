#!/usr/bin/env python3
"""L19 figures: the field of charge distributions, by direct integration.

    L19-ring.svg           a ring of line charge, one element and the element
                           opposite it, and their fields on the axis
    L19-quarter-ring.svg   the worked example: a quarter of the ring, and the
                           two parts of its field on the axis
    L19-disk.svg           a disk of surface charge cut into rings of width dρ′
    L19-disk-field.svg     the disk's field on its axis, against the infinite
                           sheet and the point charge it approaches
    L19-strip.svg          a flat strip of surface charge, long in y, with an
                           element dQ at (x′, y′): the rectangular case
    L19-shell.svg          a spherical shell in cross section: the ring at θ′,
                           and the triangle the law of cosines solves
    L19-shell-outside.svg  a field point outside the shell, and its field
    L19-shell-inside.svg   a field point inside the shell: the small near
                           patch and the large far patch, whose fields cancel
    L19-sphere-field.svg   the field of a uniformly charged solid sphere,
                           inside and outside, against a shell's
    L19-tube.svg           the example problem: a tube of surface charge

Most figures sit beside a step column, so each is drawn on a small canvas
with large type and room to write on. In every geometry figure the vector R
from the element to the field point is purple and the element dQ is teal, as
in the steps beside it; the charge itself is red, the convention for
positive charge, and the field is navy.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l19_figures.py   ->   book/extras/viz/img/L19-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, point, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the vector R, or the first colored quantity of a frame
TEAL = "#0b6b7d"      # the element dQ, or the second
RED = "#b01e24"       # positive charge, and nothing else
FILL = "#f6dcdd"      # surface charge
BAND = "#e7a9ac"      # the part of the charge a frame is about
AXIS = "#9aa8b6"
RULE = "#c7d2e0"


def P(x, y, z):
    """Oblique projection: x comes toward the viewer, down and to the left."""
    return np.array([y - 0.42 * x, z - 0.30 * x])


def axes3d(ax, L=2.6, zmax=3.2):
    for end, name, off in (((L, 0, 0), "x", (-0.12, -0.12)),
                           ((0, L, 0), "y", (0.05, -0.25)),
                           ((0, 0, zmax), "z", (0.15, -0.05))):
        arrow(ax, P(0, 0, 0), P(*end), color=AXIS, lw=1.2, ms=12)
        lab(ax, *(P(*end) + np.array(off)), name, size=15, color=GRAY, ha="left", va="top")


def frame(figsize, xlim, ylim):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def circle3d(r, t0=0.0, t1=2 * np.pi, z=0.0, n=300):
    return np.array([P(r * np.cos(t), r * np.sin(t), z) for t in np.linspace(t0, t1, n)])


def element(ax, p, r=0.11, alpha=1.0):
    ax.add_patch(Circle(p, r, fc=TEAL, ec="none", zorder=5, alpha=alpha))


# ---------------------------------------------------------------------------
def ring():
    fig, ax = frame((6.0, 5.4), (-2.3, 3.0), (-1.5, 3.9))
    axes3d(ax, L=2.4, zmax=3.75)
    a, h = 1.6, 2.2
    pts = circle3d(a)
    ax.plot(pts[:, 0], pts[:, 1], color=RED, lw=3.2)
    Pz = P(0, 0, h)
    f1, f2 = 0.6 * np.pi, 0.6 * np.pi + np.pi
    e1 = P(a * np.cos(f1), a * np.sin(f1), 0); e2 = P(a * np.cos(f2), a * np.sin(f2), 0)
    element(ax, e1); element(ax, e2, alpha=0.5)
    arrow(ax, e1, Pz, color=PURPLE, lw=2.2)
    ax.plot(*zip(e2, Pz), color=PURPLE, lw=1.2, ls="--", alpha=0.7)
    vec(ax, *(0.5 * (e1 + Pz) + np.array([0.3, 0.05])), "R", size=17, color=PURPLE, ha="left")
    lab(ax, *(e1 + np.array([0.12, -0.33])), "dQ", size=16, color=TEAL, ha="left")
    # radius and angle
    ax.plot(*zip(P(0, 0, 0), e1), color=INK, lw=1.0)
    lab(ax, *(0.5 * (P(0, 0, 0) + e1) + np.array([-0.05, 0.19])), "a", size=16, color=INK)
    arc = circle3d(0.55, 0, f1, n=40)
    ax.plot(arc[:, 0], arc[:, 1], color=INK, lw=1.0)
    lab(ax, 0.6, -0.16, "φ′", size=15, color=INK)
    # field point, height, and the two dE
    point(ax, *Pz)
    lab(ax, -0.17, h / 2 + 0.2, "h", size=16, color=GRAY, ha="right")
    d1 = np.array([0, 0, h]) - np.array([a * np.cos(f1), a * np.sin(f1), 0])
    d2 = np.array([0, 0, h]) - np.array([a * np.cos(f2), a * np.sin(f2), 0])
    s = 0.85 / np.linalg.norm(d1)
    q1, q2 = P(*(s * d1)), P(*(s * d2))
    arrow(ax, Pz, Pz + q1, color=NAVY, lw=1.6)
    arrow(ax, Pz, Pz + q2, color=NAVY, lw=1.6, ls="--")
    arrow(ax, Pz, Pz + q1 + q2, color=NAVY, lw=3.0, ms=20)
    vec(ax, *(Pz + q1 + np.array([-0.12, 0.08])), "dE", size=16, color=NAVY, ha="right")
    lab(ax, *(P(a * np.cos(0.15 * np.pi), a * np.sin(0.15 * np.pi), 0) + np.array([0.05, -0.32])), "ρ", "ℓ", size=16, color=RED, va="top")
    save(fig, "L19-ring.svg")


def quarter_ring():
    """The worked example. Only the quarter in the first quadrant is charged,
    so the field on the axis keeps a part in the xy plane (purple) beside its
    z part (teal)."""
    fig, ax = frame((6.0, 5.4), (-2.3, 3.0), (-1.5, 3.9))
    axes3d(ax, L=2.4, zmax=3.75)
    a, h = 1.6, 1.3
    rest = circle3d(a, np.pi / 2, 2 * np.pi)
    ax.plot(rest[:, 0], rest[:, 1], color=AXIS, lw=1.4, ls=(0, (4, 3)))
    q = circle3d(a, 0, np.pi / 2, n=80)
    ax.plot(q[:, 0], q[:, 1], color=RED, lw=3.6, solid_capstyle="round")
    Pz = P(0, 0, h)
    point(ax, *Pz)
    lab(ax, 0.17, h / 2 + 0.1, "h", size=16, color=GRAY, ha="left")
    ax.plot(*zip(P(0, 0, 0), P(0, a, 0)), color=INK, lw=1.0)
    lab(ax, *(P(0, 0.55 * a, 0) + np.array([0, 0.2])), "a", size=16, color=INK)
    # the two parts of E, in the proportions of the result
    s = 0.7
    flat = P(-a * s, -a * s, 0)                      # −a x̂ − a ŷ
    up = np.array([0, 0.5 * np.pi * h * s])          # (πh/2) ẑ
    arrow(ax, Pz, Pz + flat, color=PURPLE, lw=2.4)
    arrow(ax, Pz, Pz + up, color=TEAL, lw=2.4)
    ax.plot(*zip(Pz + flat, Pz + flat + up), color=AXIS, lw=1.0, ls=":")
    ax.plot(*zip(Pz + up, Pz + flat + up), color=AXIS, lw=1.0, ls=":")
    arrow(ax, Pz, Pz + flat + up, color=NAVY, lw=3.0, ms=20)
    vec(ax, *(Pz + flat + up + np.array([-0.12, 0.1])), "E", size=17, color=NAVY, ha="right")
    lab(ax, *(P(a * np.cos(0.2 * np.pi), a * np.sin(0.2 * np.pi), 0) + np.array([0.12, -0.3])), "ρ", "ℓ", size=16, color=RED, va="top")
    save(fig, "L19-quarter-ring.svg")


# ---------------------------------------------------------------------------
def disk():
    fig, ax = frame((6.0, 5.4), (-2.3, 3.0), (-1.5, 3.9))
    a, h, rp, dr = 1.7, 2.3, 1.05, 0.22
    ax.add_patch(Polygon(circle3d(a), closed=True, fc=FILL, ec=RED, lw=1.8))
    ax.add_patch(Polygon(np.vstack([circle3d(rp + dr), circle3d(rp)[::-1]]), closed=True, fc=BAND, ec=RED, lw=0.8))
    axes3d(ax, L=2.5, zmax=3.75)
    Pz = P(0, 0, h)
    f1 = 0.45 * np.pi
    e1 = P((rp + dr / 2) * np.cos(f1), (rp + dr / 2) * np.sin(f1), 0)
    element(ax, e1, r=0.1)
    lab(ax, *(e1 + np.array([0.75, 0.42])), "dQ", size=16, color=TEAL, ha="left")
    ax.plot(*zip(e1 + np.array([0.1, 0.06]), e1 + np.array([0.72, 0.38])), color=TEAL, lw=0.9)
    arrow(ax, e1, Pz, color=PURPLE, lw=2.2)
    vec(ax, *(0.5 * (e1 + Pz) + np.array([0.3, 0.2])), "R", size=17, color=PURPLE, ha="left")
    ax.plot([0, -rp], [0, 0], color=INK, lw=1.0)
    lab(ax, -rp / 2, 0.24, "ρ′", size=15, color=INK)
    ax.plot([-rp - dr / 2, -rp - dr / 2 - 0.25], [-0.03, -0.95], color=INK, lw=0.9)
    lab(ax, -rp - dr / 2 - 0.3, -1.0, "dρ′", size=15, color=INK, va="top")
    lab(ax, -a - 0.12, 0, "a", size=16, color=RED, ha="right")
    point(ax, *Pz)
    lab(ax, -0.17, h / 2 + 0.25, "h", size=16, color=GRAY, ha="right")
    arrow(ax, Pz, Pz + np.array([0, 0.85]), color=NAVY, lw=3.0, ms=20)
    vec(ax, *(Pz + np.array([-0.17, 0.55])), "E", size=17, color=NAVY, ha="right")
    lab(ax, *(P(a, 0, 0) + np.array([0.32, -0.12])), "ρ", "s", size=16, color=RED, ha="left")
    save(fig, "L19-disk.svg")


# ---------------------------------------------------------------------------
def strip():
    """A flat strip of width w, long in y, with one element dQ at (x′, y′)."""
    fig, ax = frame((6.6, 5.0), (-3.5, 4.4), (-1.7, 3.5))
    w2, Ly, h = 1.9, 2.3, 2.1
    corners = [P(w2, -Ly, 0), P(w2, Ly, 0), P(-w2, Ly, 0), P(-w2, -Ly, 0)]
    ax.add_patch(Polygon(corners, closed=True, fc=FILL, ec="none"))
    for sx in (w2, -w2):                               # the two long edges
        ax.plot(*zip(P(sx, -Ly, 0), P(sx, Ly, 0)), color=RED, lw=1.8)
    for sy in (-Ly, Ly):                               # open ends: the strip goes on
        ax.plot(*zip(P(w2, sy, 0), P(-w2, sy, 0)), color=RED, lw=1.0, ls=":")
    axes3d(ax, L=2.9, zmax=3.3)
    # the line of elements at x′, and one element on it
    xp, yp = 1.1, 1.3
    ax.plot(*zip(P(xp, -Ly, 0), P(xp, Ly, 0)), color=BAND, lw=3.0)
    e1 = P(xp, yp, 0); Pz = P(0, 0, h)
    element(ax, e1, r=0.11)
    lab(ax, *(e1 + np.array([0.22, 0.16])), "dQ", size=16, color=TEAL, ha="left")
    arrow(ax, e1, Pz, color=PURPLE, lw=2.2)
    vec(ax, *(0.5 * (e1 + Pz) + np.array([0.27, 0.1])), "R", size=17, color=PURPLE, ha="left")
    # the width, marked beyond the far end
    off = np.array([0.75, 0.0])
    a, b = P(w2, Ly, 0) + off, P(-w2, Ly, 0) + off
    ax.annotate("", xy=a, xytext=b, arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.0))
    lab(ax, *(0.5 * (a + b) + np.array([0.22, -0.05])), "w", size=16, color=GRAY, ha="left")
    point(ax, *Pz)
    lab(ax, -0.17, h / 2 + 0.2, "h", size=16, color=GRAY, ha="right")
    arrow(ax, Pz, Pz + np.array([0, 0.8]), color=NAVY, lw=3.0, ms=20)
    vec(ax, *(Pz + np.array([-0.17, 0.55])), "E", size=17, color=NAVY, ha="right")
    lab(ax, *P(-1.0, -1.5, 0), "ρ", "s", size=16, color=RED)
    save(fig, "L19-strip.svg")


# ---------------------------------------------------------------------------
def style(ax, size=18):
    ax.grid(True, color="#e3edf6", lw=1.0)
    for sname in ("top", "right"):
        ax.spines[sname].set_visible(False)
    for sname in ("left", "bottom"):
        ax.spines[sname].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=size - 2)


def disk_field():
    """Wide, for a figure-first frame: the disk's field (navy) between the
    sheet it matches close in (purple) and the point charge it matches far
    away (teal)."""
    fig, ax = plt.subplots(figsize=(12.4, 2.7))
    u = np.linspace(0.001, 4, 500)                    # h / a
    ax.plot(u, np.ones_like(u), color=PURPLE, lw=2.2, ls="--")
    up = u[u > 0.62]
    ax.plot(up, 0.5 / up ** 2, color=TEAL, lw=2.2, ls="--")
    ax.plot(u, 1 - u / np.sqrt(1 + u ** 2), color=NAVY, lw=3.2)
    ax.set_xlim(0, 4); ax.set_ylim(0, 1.25)
    ax.set_xticks([0, 1, 2, 3, 4]); ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel("height above the disk, h/a", color=GRAY, fontsize=18)
    ax.set_ylabel("field ÷ sheet field", color=GRAY, fontsize=18)
    style(ax)
    ax.text(2.2, 1.12, "infinite sheet", color=PURPLE, fontsize=19, ha="left", va="center")
    ax.text(1.0, 0.72, "point charge, same total charge", color=TEAL, fontsize=19, ha="left", va="center")
    ax.text(0.2, 0.42, "disk", color=NAVY, fontsize=19, ha="left", va="center")
    save(fig, "L19-disk-field.svg")


# ---------------------------------------------------------------------------
def shell():
    fig, ax = plt.subplots(figsize=(6.0, 5.6))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.7, 2.9); ax.set_ylim(-2.1, 3.95)
    a, r, th = 1.6, 3.3, np.radians(50)
    ax.add_patch(Circle((0, 0), a, fc=FILL, ec=RED, lw=2.4))
    # the ring of charge at θ′ (seen edge-on as an ellipse)
    zr, xr = a * np.cos(th), a * np.sin(th)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(xr * np.cos(t), zr + 0.16 * xr * np.sin(t), color=RED, lw=1.0, ls=":")
    arrow(ax, (0, -2.0), (0, 3.9), color=AXIS, lw=1.2, ms=12)
    lab(ax, 0.15, 3.9, "z", size=15, color=GRAY, ha="left", va="top")
    src = np.array([xr, zr]); Pz = np.array([0, r])
    ax.plot([0, src[0]], [0, src[1]], color=INK, lw=1.2)
    lab(ax, 0.5 * xr + 0.2, 0.5 * zr - 0.1, "a", size=16, color=INK, ha="left")
    arc = np.linspace(np.pi / 2, np.pi / 2 - th, 40)
    ax.plot(0.5 * np.cos(arc), 0.5 * np.sin(arc), color=INK, lw=1.0)
    lab(ax, 0.34, 0.78, "θ′", size=15, color=INK)
    element(ax, src)
    lab(ax, src[0] + 0.3, src[1] + 0.12, "dQ", size=16, color=TEAL, ha="left", va="top")
    arrow(ax, src, Pz, color=PURPLE, lw=2.2)
    vec(ax, 0.5 * (src[0] + Pz[0]) + 0.22, 0.5 * (src[1] + Pz[1]) + 0.14, "R", size=17, color=PURPLE, ha="left")
    point(ax, *Pz)
    ax.annotate("", xy=(-2.0, r), xytext=(-2.0, 0),
                arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.0))
    ax.plot([-2.1, 0], [0, 0], color=GRAY, lw=0.8, ls=":")
    ax.plot([-2.1, 0], [r, r], color=GRAY, lw=0.8, ls=":")
    lab(ax, -2.15, 0.5 * r, "r", size=16, color=GRAY, ha="right")
    lab(ax, -1.25, -1.4, "ρ", "s", size=16, color=RED, ha="right")
    save(fig, "L19-shell.svg")


def shell_case(inside):
    """One panel of the outside-and-inside frame. Outside, the field is that
    of a point charge at the center. Inside, a cone from the field point
    cuts a small patch on the near side and a large one on the far side, and
    their fields are equal and opposite."""
    fig, ax = plt.subplots(figsize=(4.6, 4.2))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-2.0, 2.2)
    a = 1.6
    ax.add_patch(Circle((0, 0), a, fc="none", ec=RED, lw=2.4))
    ax.plot(0, 0, "+", color=GRAY, ms=9, mew=1.2)
    if not inside:
        p = np.array([a * 1.0, a * 0.78]) * 1.05
        u = p / np.linalg.norm(p)
        ax.plot([0, p[0]], [0, p[1]], color=GRAY, lw=1.0, ls=":")
        lab(ax, *(0.45 * p + np.array([-0.12, 0.2])), "r", size=19, color=GRAY)
        ax.plot([0, 0], [0, -a], color=INK, lw=1.0)
        lab(ax, 0.2, -0.55 * a, "a", size=19, color=INK)
        point(ax, *p)
        arrow(ax, p, p + 0.75 * u, color=NAVY, lw=3.0, ms=20)
        vec(ax, *(p + 0.45 * u + np.array([-0.3, 0.25])), "E", size=20, color=NAVY)
    else:
        p = np.array([0.0, 0.75])
        half = np.radians(22)
        ends = []
        for sgn in (1, -1):                          # the cone up, then the cone down
            for da in (-half, half):
                d = sgn * np.array([np.sin(da), np.cos(da)])
                b = p @ d
                s = -b + np.sqrt(b * b - (p @ p - a * a))
                ends.append(p + s * d)
        for e in ends:
            ax.plot([p[0], e[0]], [p[1], e[1]], color=GRAY, lw=1.0)
        for e0, e1 in ((ends[0], ends[1]), (ends[2], ends[3])):
            t0, t1 = np.arctan2(e0[1], e0[0]), np.arctan2(e1[1], e1[0])
            tt = np.linspace(t0, t1, 60)
            ax.plot(a * np.cos(tt), a * np.sin(tt), color=RED, lw=7.0, solid_capstyle="butt")
        point(ax, *p)
        arrow(ax, p + np.array([0.0, -0.02]), p + np.array([0.0, -0.62]), color=NAVY, lw=2.4, ms=16)
        arrow(ax, p + np.array([0.0, 0.02]), p + np.array([0.0, 0.62]), color=NAVY, lw=2.4, ms=16)
        ax.plot([0, -a * np.cos(0.3)], [0, -a * np.sin(0.3)], color=INK, lw=1.0)
        lab(ax, -0.8, -0.05, "a", size=19, color=INK)
    save(fig, "L19-shell-inside.svg" if inside else "L19-shell-outside.svg")


def sphere_field():
    """Wide, for a figure-first frame: the solid sphere's field inside
    (purple) and outside (teal), with a shell of the same charge dashed."""
    fig, ax = plt.subplots(figsize=(12.4, 2.7))
    u = np.linspace(0, 4, 800)                        # r / a
    ax.plot([0, 1], [0, 0], color=GRAY, lw=2.0, ls="--")
    ax.plot([1, 1], [0, 1], color=GRAY, lw=1.2, ls=":")
    ui, uo = u[u <= 1], u[u >= 1]
    ax.plot(uo, 1 / uo ** 2, color=TEAL, lw=3.2)
    ax.plot(ui, ui, color=PURPLE, lw=3.2)
    ax.set_xlim(0, 4); ax.set_ylim(-0.04, 1.25)
    ax.set_xticks([0, 1, 2, 3, 4]); ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel("distance from the center, r/a", color=GRAY, fontsize=18)
    ax.set_ylabel("field ÷ field at r = a", color=GRAY, fontsize=18)
    style(ax)
    ax.text(0.45, 0.72, "inside", color=PURPLE, fontsize=19, ha="right", va="center")
    ax.text(1.5, 0.62, "outside", color=TEAL, fontsize=19, ha="left", va="center")
    ax.text(0.3, 0.13, "shell", color=GRAY, fontsize=18, ha="left", va="center")
    save(fig, "L19-sphere-field.svg")


# ---------------------------------------------------------------------------
def tube():
    """The example problem: surface charge on the wall of a tube that stands
    on the xy plane, and the field point at the center of its lower end."""
    fig, ax = frame((5.2, 5.2), (-2.6, 2.9), (-1.5, 3.9))
    a, L = 1.5, 2.0
    bot, top = circle3d(a), circle3d(a, z=L)
    # the silhouette: the two points of each rim farthest left and right
    il, ir = np.argmin(bot[:, 0]), np.argmax(bot[:, 0])
    wall = np.vstack([bot[min(il, ir):max(il, ir) + 1], top[min(il, ir):max(il, ir) + 1][::-1]])
    ax.add_patch(Polygon(wall, closed=True, fc=FILL, ec="none"))
    ax.add_patch(Polygon(top, closed=True, fc="none", ec=RED, lw=1.8))
    ax.plot(bot[:, 0], bot[:, 1], color=RED, lw=1.8)
    for i in (il, ir):
        ax.plot([bot[i, 0], top[i, 0]], [bot[i, 1], top[i, 1]], color=RED, lw=1.8)
    axes3d(ax, L=2.6, zmax=3.75)
    point(ax, 0, 0)
    ax.plot(*zip(P(0, 0, 0), P(0, a, 0)), color=INK, lw=1.0)
    lab(ax, *(P(0, 0.55 * a, 0) + np.array([0, 0.2])), "a", size=16, color=INK)
    x0 = top[ir, 0] + 0.35
    ax.annotate("", xy=(x0, bot[ir, 1]), xytext=(x0, top[ir, 1]),
                arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.0))
    lab(ax, x0 + 0.15, 0.5 * (bot[ir, 1] + top[ir, 1]), "L", size=16, color=GRAY, ha="left")
    lab(ax, bot[il, 0] - 0.15, 0.5 * (bot[il, 1] + top[il, 1]), "ρ", "s", size=16, color=RED, ha="right")
    save(fig, "L19-tube.svg")


if __name__ == "__main__":
    ring()
    quarter_ring()
    disk()
    disk_field()
    strip()
    shell()
    shell_case(False)
    shell_case(True)
    sphere_field()
    tube()
