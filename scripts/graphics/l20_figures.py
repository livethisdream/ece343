#!/usr/bin/env python3
"""L20 figures: Gauss's law and the symmetric charge distributions.

    L20-flux.svg            a patch ds of a surface, its normal, and the part
                            of D along the normal
    L20-solid-angle.svg     a cone from a point charge to a patch of a closed
                            surface, and the solid angle the patch subtends
    L20-gauss-inside.svg    charge inside: every ray leaves the surface once
    L20-gauss-outside.svg   charge outside: a cone enters and leaves
    L20-gauss-many.svg      several charges, some inside and some outside
    L20-surfaces.svg        the three Gaussian surfaces, side by side
    L20-sphere.svg          a spherical Gaussian surface around a point charge
    L20-cylinder.svg        a cylindrical Gaussian surface around a line charge
    L20-pillbox.svg         a pillbox through a sheet of charge
    L20-coax-inner.svg      the coax, with a Gaussian circle inside the inner
                            conductor
    L20-coax-between.svg    ... between the conductors
    L20-coax-outer.svg      ... outside the shield
    L20-rg58.svg            the worked example: the field in RG-58 against
                            radius, with its values at the two conductors
    L20-rod-surface.svg     a Gaussian cylinder inside a cylinder of volume
                            charge, and the charge it encloses
    L20-rod.svg             the field of that cylinder against radius
    L20-shell-problem.svg   the example problem: a point charge inside a
                            charged shell, and the two field points

Most figures sit beside a step column, so each is drawn on a small canvas
with large type and room to write on. On the Gaussian-surface figures D is
purple and the part of the surface that carries flux is teal, as in the
steps beside them. A positive charge is red and a negative charge blue, which
is the usual convention; nothing else is red.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l20_figures.py   ->   book/extras/viz/img/L20-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon, Wedge

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, point, save, charge  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the Gaussian surface or its element (Neil, 2026-12-30: recolored so the
                      # field is teal through Module 2, as in Lessons 18, 22, 23, and 25)
TEAL = "#0b6b7d"      # D or E
RED = "#b01e24"       # positive charge, and nothing else
FILL = "#e3edf6"      # the inside of a closed surface, a dielectric
PINK = "#f6dcdd"      # a charged surface or volume
BAND = "#e7a9ac"      # the part of the charge a surface encloses
METAL = "#9aa8b6"     # conductor
AXIS = "#9aa8b6"
RULE = "#c7d2e0"


def frame(figsize, xlim, ylim):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def style(ax, size=18):
    ax.grid(True, color="#e3edf6", lw=1.0)
    for sname in ("top", "right"):
        ax.spines[sname].set_visible(False)
    for sname in ("left", "bottom"):
        ax.spines[sname].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=size - 2)


# ---------------------------------------------------------------------------
def flux():
    """A patch ds of an open surface. D (purple) leans away from the normal
    (teal), and only its part along the normal crosses the patch."""
    fig, ax = frame((6.0, 5.4), (-2.8, 2.9), (-2.0, 3.1))

    def edge(p0, p1, bulge, n=40):
        p0, p1 = np.array(p0, float), np.array(p1, float)
        t = np.linspace(0, 1, n)[:, None]
        d = p1 - p0
        nrm = np.array([-d[1], d[0]]) / np.hypot(*d)
        return p0 + t * d + bulge * np.sin(np.pi * t) * nrm

    c = [(-2.5, -1.0), (1.3, -1.7), (2.6, 0.1), (-1.1, 0.75)]
    pts = np.vstack([edge(c[0], c[1], -0.25), edge(c[1], c[2], 0.12),
                     edge(c[2], c[3], 0.25), edge(c[3], c[0], -0.12)])
    ax.add_patch(Polygon(pts, closed=True, fc=FILL, ec=NAVY, lw=1.8))
    lab(ax, -1.85, -0.7, "S", size=18, color=NAVY)
    o = np.array([0.15, -0.45])
    u, v = np.array([0.42, -0.07]), np.array([0.2, 0.26])
    ax.add_patch(Polygon([o - u - v, o + u - v, o + u + v, o - u + v], closed=True,
                         fc=PURPLE, ec=PURPLE, lw=1.4, alpha=0.55))
    lab(ax, o[0] + 0.78, o[1] - 0.3, "ds", size=17, color=PURPLE, ha="left")
    n = np.array([0.1, 1.0]); n = n / np.hypot(*n)
    D = np.array([1.75, 2.3])
    foot = (D @ n) * n
    ax.plot(*zip(o + D, o + foot), color=GRAY, lw=1.0, ls=":")
    arrow(ax, o, o + foot, color=TEAL, lw=4.5, ms=1, alpha=0.4)
    arrow(ax, o, o + 1.35 * n, color=PURPLE, lw=2.4, ms=18, z=4)
    arrow(ax, o, o + D, color=TEAL, lw=2.4, ms=18, z=4)
    vec(ax, *(o + 1.35 * n + np.array([-0.2, 0.05])), "n̂", size=18, color=PURPLE, ha="right")
    vec(ax, *(o + D + np.array([0.15, 0.1])), "D", size=18, color=TEAL, ha="left")
    vec(ax, *(o + foot + np.array([-0.2, 0.0])), "D · n̂", size=17, color=TEAL, ha="right")
    save(fig, "L20-flux.svg")


# ---------------------------------------------------------------------------
def blob(t):
    """A lumpy closed curve, radius as a function of angle."""
    return 1.55 + 0.28 * np.cos(2 * t) + 0.16 * np.sin(3 * t + 0.4)


def blob_xy(t):
    return np.array([blob(t) * np.cos(t), blob(t) * np.sin(t)])


def draw_blob(ax):
    t = np.linspace(0, 2 * np.pi, 400)
    ax.fill(*blob_xy(t), fc=FILL, ec=NAVY, lw=1.8)


def crossings(q, ang):
    """Where a ray from q at angle ang crosses the blob."""
    s = np.linspace(0.01, 6, 6000)
    xs, ys = q[0] + s * np.cos(ang), q[1] + s * np.sin(ang)
    inside = np.hypot(xs, ys) < blob(np.arctan2(ys, xs))
    idx = np.nonzero(np.diff(inside.astype(int)))[0]
    return [np.array([xs[k], ys[k]]) for k in idx]


def solid_angle():
    """Charge inside. A thin cone from the charge cuts the patch ds (teal)
    from the surface; the cone's opening is the solid angle dΩ (purple)."""
    fig, ax = frame((6.0, 5.4), (-2.5, 3.1), (-2.3, 2.75))
    draw_blob(ax)
    th0, dth = 0.95, 0.24
    for th in (th0 - dth / 2, th0 + dth / 2):
        ax.plot(*zip((0, 0), 1.0 * blob_xy(th)), color=GRAY, lw=1.0, ls="--")
    tt = np.linspace(th0 - dth / 2, th0 + dth / 2, 30)
    ax.plot(*blob_xy(tt), color=PURPLE, lw=6, solid_capstyle="butt")
    ax.add_patch(Wedge((0, 0), 0.75, np.degrees(th0 - dth / 2), np.degrees(th0 + dth / 2),
                       fc=TEAL, ec="none", alpha=0.6))
    lab(ax, 0.62, 0.42, "dΩ", size=17, color=TEAL, ha="left", italic=False)
    p = blob_xy(th0)
    dt = 1e-3
    tan = blob_xy(th0 + dt) - p
    n = np.array([tan[1], -tan[0]]); n = n / np.hypot(*n)
    rhat = p / np.hypot(*p)
    arrow(ax, p, p + 0.95 * n, color=NAVY, lw=2.0)
    arrow(ax, p, p + 0.95 * rhat, color=NAVY, lw=2.0)
    vec(ax, *(p + 1.0 * n + np.array([-0.14, 0.0])), "n̂", size=17, color=NAVY, ha="right")
    vec(ax, *(p + 1.0 * rhat + np.array([0.14, 0.02])), "r̂", size=17, color=NAVY, ha="left")
    lab(ax, *(p + np.array([-0.62, 0.42])), "ds", size=17, color=PURPLE, ha="right")
    ax.plot(*zip(p + np.array([-0.58, 0.36]), p + np.array([-0.12, 0.1])), color=PURPLE, lw=0.9)
    lab(ax, *(0.6 * p + np.array([-0.3, 0.05])), "r", size=17, color=GRAY)
    charge(ax, 0, 0, +1)
    lab(ax, -0.25, -0.3, "Q", size=17, color=RED, ha="right")
    lab(ax, -0.9, -0.75, "S", size=18, color=NAVY)
    save(fig, "L20-solid-angle.svg")


def gauss_panel(kind):
    """One panel of the Gauss's-law frame."""
    fig, ax = frame((4.6, 4.2), (-3.25, 2.5), (-2.6, 2.65))
    draw_blob(ax)
    if kind == "inside":
        for th in np.linspace(0, 2 * np.pi, 12, endpoint=False) + 0.2:
            p = blob_xy(th)
            u = p / np.hypot(*p)
            arrow(ax, 0.24 * u, p + 0.5 * u, color=TEAL, lw=1.6, ms=14)
        charge(ax, 0, 0, +1, r=0.2)
    elif kind == "outside":
        q = np.array([-2.85, -0.35])
        a0, a1 = 0.10, 0.30
        ends = [crossings(q, a) for a in (a0, a1)]
        for a in (a0, a1):
            ax.plot([q[0], q[0] + 5.3 * np.cos(a)], [q[1], q[1] + 5.3 * np.sin(a)],
                    color=GRAY, lw=1.0, ls="--")
        for k, color, text, dx, dy in ((0, TEAL, "−dΩ", 0.75, -0.5), (1, PURPLE, "+dΩ", -0.8, -0.62)):
            p0, p1 = ends[0][k], ends[1][k]
            t0, t1 = np.arctan2(p0[1], p0[0]), np.arctan2(p1[1], p1[0])
            if t0 - t1 > np.pi:
                t1 += 2 * np.pi
            if t1 - t0 > np.pi:
                t0 += 2 * np.pi
            tt = np.linspace(t0, t1, 30)
            ax.plot(*blob_xy(tt), color=color, lw=7, solid_capstyle="butt")
            m = 0.5 * (p0 + p1)
            lab(ax, m[0] + dx, m[1] + dy, text, size=19, color=color, italic=False)
        charge(ax, *q, +1, r=0.2)
    else:
        for x, y, s in ((-0.55, 0.45, +1), (0.55, -0.55, +1), (0.45, 0.75, -1)):
            charge(ax, x, y, s, r=0.2)
        for x, y, s in ((-2.55, -1.45, +1), (1.95, 1.95, -1), (-2.3, 1.7, +1)):
            charge(ax, x, y, s, r=0.2, faded=True)
        lab(ax, -0.75, -0.75, "S", size=19, color=NAVY)
    save(fig, f"L20-gauss-{kind}.svg")


# ---------------------------------------------------------------------------
def draw_sphere(ax, o=(0, 0), R=1.25, detail=True):
    o = np.array(o, float)
    ax.add_patch(Circle(o, R, fc=FILL, ec=NAVY, lw=1.8))
    ax.add_patch(Ellipse(o, 2 * R, 0.48 * R, fc="none", ec=NAVY, lw=1.0, ls="--"))
    for a in np.radians([0, 45, 90, 135, 180, 225, 270, 315]):
        u = np.array([np.cos(a), np.sin(a)])
        arrow(ax, o + R * u, o + (R + 0.62) * u, color=TEAL, lw=2.0, ms=15)
    if detail:
        tt = np.radians(np.linspace(36, 54, 20))
        ax.plot(o[0] + R * np.cos(tt), o[1] + R * np.sin(tt), color=PURPLE, lw=7, solid_capstyle="butt")
        a = np.radians(150)
        ax.plot([o[0], o[0] + R * np.cos(a)], [o[1], o[1] + R * np.sin(a)], color=GRAY, lw=1.2)
        lab(ax, o[0] + 0.55 * R * np.cos(a) + 0.08, o[1] + 0.55 * R * np.sin(a) + 0.2, "r", size=17, color=GRAY)
    charge(ax, *o, +1, r=0.15 if detail else 0.17)


def sphere():
    fig, ax = frame((6.0, 5.4), (-2.45, 2.75), (-2.3, 2.4))
    draw_sphere(ax)
    lab(ax, -0.2, -0.55, "Q", size=17, color=RED, ha="right")
    vec(ax, 1.5, 1.6, "D", size=18, color=TEAL, ha="left")
    lab(ax, 1.3, 0.55, "ds", size=17, color=PURPLE, ha="left")
    ax.plot([1.27, 1.0], [0.62, 0.8], color=PURPLE, lw=0.9)
    save(fig, "L20-sphere.svg")


def draw_cylinder(ax, o=(0, 0), R=0.9, H=1.4, e=0.28, detail=True, tail=0.55):
    ox, oy = o
    ax.add_patch(Polygon([(ox - R, oy - H), (ox - R, oy + H), (ox + R, oy + H), (ox + R, oy - H)],
                         fc=FILL, ec="none"))
    for sx in (-R, R):
        ax.plot([ox + sx] * 2, [oy - H, oy + H], color=NAVY, lw=1.8)
    ax.add_patch(Ellipse((ox, oy + H), 2 * R, 2 * e, fc=FILL, ec=NAVY, lw=1.8))
    t = np.linspace(np.pi, 2 * np.pi, 60)
    ax.plot(ox + R * np.cos(t), oy - H + e * np.sin(t), color=NAVY, lw=1.8)
    t = np.linspace(0, np.pi, 60)
    ax.plot(ox + R * np.cos(t), oy - H + e * np.sin(t), color=NAVY, lw=1.0, ls="--")
    ax.plot([ox, ox], [oy - H - tail, oy + H + tail], color=RED, lw=3.4)
    ys = (-0.85, 0.0, 0.85) if detail else (-0.7, 0.0, 0.7)
    for y in ys:
        arrow(ax, (ox + R, oy + y), (ox + R + 0.62, oy + y), color=TEAL, lw=2.0, ms=15)
        arrow(ax, (ox - R, oy + y), (ox - R - 0.62, oy + y), color=TEAL, lw=2.0, ms=15)


def cylinder():
    fig, ax = frame((6.0, 5.4), (-2.9, 3.1), (-2.55, 2.85))
    R, H = 0.9, 1.4
    draw_cylinder(ax, tail=0.8)
    ax.plot([R, R], [0.2, 0.65], color=PURPLE, lw=7, solid_capstyle="butt")
    lab(ax, R + 0.2, 0.45, "ds", size=17, color=PURPLE, ha="left")
    vec(ax, R + 0.72, -0.85, "D", size=18, color=TEAL, ha="left")
    lab(ax, -0.2, H + 1.0, "ρ", "ℓ", size=17, color=RED, ha="right")
    ax.plot([0, R], [H, H], color=GRAY, lw=1.2)
    lab(ax, 0.62, H + 0.52, "ρ", size=17, color=GRAY)
    # the outward normals of the two flat ends
    arrow(ax, (-0.45, H), (-0.45, H + 0.75), color=GRAY, lw=1.6, ms=13)
    arrow(ax, (-0.45, -H - 0.26), (-0.45, -H - 1.0), color=GRAY, lw=1.6, ms=13)
    vec(ax, -0.6, H + 0.7, "n̂", size=17, color=GRAY, ha="right")
    vec(ax, -0.6, -H - 0.9, "n̂", size=17, color=GRAY, ha="right")
    ax.annotate("", xy=(R + 1.45, H), xytext=(R + 1.45, -H),
                arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.0))
    ax.plot([R, R + 1.55], [H, H], color=GRAY, lw=0.8, ls=":")
    ax.plot([R, R + 1.55], [-H, -H], color=GRAY, lw=0.8, ls=":")
    lab(ax, R + 1.6, -0.35, "L", size=17, color=GRAY, ha="left")
    save(fig, "L20-cylinder.svg")


def draw_pillbox(ax, o=(0, 0), w=2.4, d=0.9, h=0.85, sx=6.0, sd=1.1, detail=True):
    """A sheet of charge seen from above its edge, and a box through it. The
    lower half of the box is drawn first, so the sheet hides it."""
    ox, oy = o

    def face(z, ww=w, dd=d):
        return [(ox - ww / 2 - dd / 2, oy + z - dd / 2), (ox + ww / 2 - dd / 2, oy + z - dd / 2),
                (ox + ww / 2 + dd / 2, oy + z + dd / 2), (ox - ww / 2 + dd / 2, oy + z + dd / 2)]

    lo, mid, hi = face(-h), face(0), face(h)
    ax.add_patch(Polygon(lo, fc=PURPLE, ec=PURPLE, lw=1.6, alpha=0.45))
    for k in (0, 1, 2):
        ax.plot([lo[k][0]] * 2, [lo[k][1], mid[k][1]], color=NAVY, lw=1.4)
    sheet = [(ox - sx - sd / 2, oy - sd / 2), (ox + sx - sd / 2, oy - sd / 2),
             (ox + sx + sd / 2, oy + sd / 2), (ox - sx + sd / 2, oy + sd / 2)]
    ax.add_patch(Polygon(sheet, fc=PINK, ec=RED, lw=1.6, alpha=0.92))
    ax.add_patch(Polygon(mid, fc=BAND, ec=RED, lw=1.0))
    for k in (0, 1, 2):
        ax.plot([mid[k][0]] * 2, [mid[k][1], hi[k][1]], color=NAVY, lw=1.8)
    ax.add_patch(Polygon(hi, fc=PURPLE, ec=PURPLE, lw=1.6, alpha=0.45))
    L = 0.8 if detail else 0.62
    arrow(ax, (ox, oy + h), (ox, oy + h + L), color=TEAL, lw=2.4 if detail else 2.0, ms=18 if detail else 15)
    arrow(ax, (ox, oy - h), (ox, oy - h - L), color=TEAL, lw=2.4 if detail else 2.0, ms=18 if detail else 15)
    return lo, mid, hi


def pillbox():
    """Wide, for a figure-first frame."""
    fig, ax = frame((12.4, 2.9), (-8.4, 8.4), (-1.95, 1.95))
    lo, mid, hi = draw_pillbox(ax, w=2.6, d=0.9, h=0.95, sx=6.6, sd=1.1)
    vec(ax, 0.22, 1.62, "D", size=19, color=TEAL, ha="left")
    vec(ax, 0.22, -1.62, "D", size=19, color=TEAL, ha="left")
    lab(ax, hi[1][0] + 0.55, 0.95 - 0.1, "A", size=19, color=PURPLE, ha="left")
    lab(ax, lo[1][0] + 0.2, -0.95 - 0.35, "A", size=19, color=PURPLE, ha="left")
    lab(ax, -5.2, 0.0, "ρ", "s", size=19, color=RED)
    lab(ax, 4.2, 0.0, "z = 0", size=18, color=GRAY, italic=False)
    arrow(ax, (7.75, -0.9), (7.75, 0.9), color=AXIS, lw=1.4, ms=13)
    lab(ax, 7.95, 0.75, "z", size=18, color=GRAY, ha="left")
    save(fig, "L20-pillbox.svg")


def surfaces():
    """Wide, for a figure-first frame: the three Gaussian surfaces."""
    fig, ax = frame((12.4, 2.9), (-8.4, 8.4), (-1.95, 1.95))
    draw_sphere(ax, o=(-6.3, 0), R=1.05, detail=False)
    lab(ax, -4.35, 0, "sphere", size=19, color=GRAY, ha="left", italic=False)
    draw_cylinder(ax, o=(-0.9, 0), R=0.7, H=1.0, e=0.2, detail=False, tail=0.6)
    lab(ax, 0.6, 0, "closed\ncylinder", size=19, color=GRAY, ha="left", italic=False)
    draw_pillbox(ax, o=(5.0, 0), w=1.3, d=0.6, h=0.65, sx=1.5, sd=1.0, detail=False)
    lab(ax, 7.15, 0, "pillbox", size=19, color=GRAY, ha="left", italic=False)
    save(fig, "L20-surfaces.svg")


# ---------------------------------------------------------------------------
def coax_panel(kind):
    """The coax in cross section with one Gaussian circle (teal). The charge
    sits on the two facing surfaces of the conductors."""
    fig, ax = frame((4.6, 4.2), (-2.3, 2.5), (-2.15, 2.25))
    a, b, t = 0.66, 1.4, 0.15
    ax.add_patch(Circle((0, 0), b + t, fc=METAL, ec=INK, lw=1.2))
    ax.add_patch(Circle((0, 0), b, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), a, fc=METAL, ec=INK, lw=1.2))
    for ang in np.radians(np.arange(15, 360, 45)):
        ax.text((a + 0.1) * np.cos(ang), (a + 0.1) * np.sin(ang) - 0.01, "+", fontsize=12,
                color=RED, ha="center", va="center", fontweight="bold")
    for ang in np.radians(np.arange(0, 360, 30)):
        ax.text((b - 0.1) * np.cos(ang), (b - 0.1) * np.sin(ang), "−", fontsize=12,
                color=NAVY, ha="center", va="center", fontweight="bold")
    rg = {"inner": 0.36, "between": 1.0, "outer": 1.92}[kind]
    ax.add_patch(Circle((0, 0), rg, fc="none", ec=PURPLE, lw=2.8, ls=(0, (4, 2.2))))
    ang = np.radians(40)
    tip = np.array([rg * np.cos(ang), rg * np.sin(ang)])
    if kind == "outer":
        ax.plot([0, tip[0]], [0, tip[1]], color=PURPLE, lw=1.4)
        lab(ax, tip[0] + 0.12, tip[1] + 0.22, "ρ", size=20, color=PURPLE, ha="left")
    else:
        if kind == "between":
            ax.plot([0, tip[0]], [0, tip[1]], color=PURPLE, lw=1.4)
        ax.plot([tip[0], 1.62], [tip[1], 1.62 * np.tan(ang)], color=PURPLE, lw=1.0, ls=":")
        lab(ax, 1.72, 1.62 * np.tan(ang) + 0.2, "ρ", size=20, color=PURPLE, ha="left")
    if kind == "between":
        for an in np.radians([100, 160, 220, 280, 340]):
            u = np.array([np.cos(an), np.sin(an)])
            arrow(ax, (a + 0.2) * u, (b - 0.2) * u, color=TEAL, lw=2.2, ms=16, z=6)
    ax.plot([0, 0], [0, -a], color=INK, lw=1.2)
    lab(ax, 0.17, -0.36, "a", size=17, color=INK)
    an = np.radians(195)
    ax.plot([0, b * np.cos(an)], [0, b * np.sin(an)], color=INK, lw=1.2)
    lab(ax, 0.72 * b * np.cos(an), 0.72 * b * np.sin(an) + 0.22, "b", size=17, color=INK)
    save(fig, f"L20-coax-{kind}.svg")


def rg58():
    """The worked example: E between the conductors of RG-58 for 1 nC/m."""
    a, b, er, e0, rl = 0.405e-3, 1.475e-3, 2.25, 8.854e-12, 1e-9
    Ea = rl / (2 * np.pi * er * e0 * a) / 1e3          # kV/m
    Eb = Ea * a / b
    fig, ax = plt.subplots(figsize=(6.0, 4.9))
    ax.axvspan(0, a * 1e3, color=METAL, alpha=0.45, lw=0)
    ax.axvspan(b * 1e3, 1.9, color=METAL, alpha=0.45, lw=0)
    rho = np.linspace(a, b, 300)
    ax.plot([0, a * 1e3], [0, 0], color=NAVY, lw=3.0, solid_capstyle="butt")
    ax.plot([b * 1e3, 1.9], [0, 0], color=NAVY, lw=3.0, solid_capstyle="butt")
    ax.plot([a * 1e3] * 2, [0, Ea], color=NAVY, lw=1.2, ls=":")
    ax.plot([b * 1e3] * 2, [0, Eb], color=NAVY, lw=1.2, ls=":")
    ax.plot(rho * 1e3, Ea * a / rho, color=NAVY, lw=3.0)
    ax.plot(a * 1e3, Ea, "o", ms=12, color=PURPLE, zorder=5)
    ax.plot(b * 1e3, Eb, "o", ms=12, color=TEAL, zorder=5)
    ax.text(a * 1e3 + 0.09, Ea, f"{Ea:.1f} kV/m", color=PURPLE, fontsize=17, va="center", fontweight="bold")
    ax.text(b * 1e3 - 0.07, 2.6, f"{Eb:.2f} kV/m", color=TEAL, fontsize=17, ha="right", va="center", fontweight="bold")
    ax.set_xlim(0, 1.9); ax.set_ylim(0, 23)
    ax.set_xticks([0, a * 1e3, b * 1e3]); ax.set_xticklabels(["0", "a", "b"], fontsize=17)
    for lbl in ax.get_xticklabels()[1:]:
        lbl.set_fontstyle("italic")
    ax.set_yticks([0, 5, 10, 15, 20])
    ax.set_xlabel("distance from the axis, ρ", color=GRAY, fontsize=16)
    ax.set_ylabel("E (kV/m)", color=GRAY, fontsize=16)
    style(ax, size=17)
    save(fig, "L20-rg58.svg")
    return Ea, Eb


# ---------------------------------------------------------------------------
def rod_surface():
    """A Gaussian cylinder (teal) of radius ρ inside a long cylinder of
    volume charge, and the charge it encloses (purple)."""
    fig, ax = frame((6.0, 5.4), (-2.9, 3.1), (-2.6, 2.8))
    a, Ht, e = 1.55, 2.0, 0.42
    ax.add_patch(Polygon([(-a, -2.45), (-a, Ht), (a, Ht), (a, -2.45)], fc=PINK, ec="none"))
    for sx in (-a, a):
        ax.plot([sx, sx], [-2.45, Ht], color=RED, lw=1.8)
    ax.add_patch(Ellipse((0, Ht), 2 * a, 2 * e, fc=PINK, ec=RED, lw=1.8))
    ax.plot([-a, a], [-2.45, -2.45], color=RED, lw=1.0, ls=":")
    ax.plot([0, a * np.cos(-0.5)], [Ht, Ht + e * np.sin(-0.5)], color=INK, lw=1.2)
    lab(ax, 0.6, Ht + 0.12, "a", size=17, color=INK)
    lab(ax, -a - 0.2, 1.3, "ρ", "v", size=17, color=RED, ha="right")
    R, H, eg = 0.85, 1.1, 0.23
    yc = -0.55
    ax.add_patch(Polygon([(-R, yc - H), (-R, yc + H), (R, yc + H), (R, yc - H)],
                         fc=TEAL, ec="none", alpha=0.3))
    ax.add_patch(Ellipse((0, yc - H), 2 * R, 2 * eg, fc=TEAL, ec="none", alpha=0.3))
    ax.add_patch(Ellipse((0, yc + H), 2 * R, 2 * eg, fc="#bcd9de", ec=PURPLE, lw=2.4, ls=(0, (4, 2.2))))
    ax.add_patch(Ellipse((0, yc - H), 2 * R, 2 * eg, fc="none", ec=PURPLE, lw=2.4, ls=(0, (4, 2.2))))
    for sx in (-R, R):
        ax.plot([sx, sx], [yc - H, yc + H], color=PURPLE, lw=2.4, ls=(0, (4, 2.2)))
    ax.plot([0, R], [yc + H, yc + H], color=PURPLE, lw=1.4)
    lab(ax, 0.42, yc + H + 0.42, "ρ", size=17, color=PURPLE)
    for y in (-0.75, 0.0, 0.75):
        arrow(ax, (R, yc + y), (R + 0.55, yc + y), color=NAVY, lw=2.0, ms=15)
        arrow(ax, (-R, yc + y), (-R - 0.55, yc + y), color=NAVY, lw=2.0, ms=15)
    vec(ax, -R - 0.3, yc + 0.38, "D", size=18, color=NAVY)
    lab(ax, 0, yc - 0.1, "Q", "encl", size=17, color=TEAL)
    ax.annotate("", xy=(a + 0.65, yc + H), xytext=(a + 0.65, yc - H),
                arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.0))
    ax.plot([R, a + 0.75], [yc + H, yc + H], color=GRAY, lw=0.8, ls=":")
    ax.plot([R, a + 0.75], [yc - H, yc - H], color=GRAY, lw=0.8, ls=":")
    lab(ax, a + 0.8, yc, "L", size=17, color=GRAY, ha="left")
    save(fig, "L20-rod-surface.svg")


def rod():
    """Wide, for a figure-first frame: the field inside the charge (purple)
    and outside it (teal)."""
    fig, ax = plt.subplots(figsize=(12.4, 2.7))
    u = np.linspace(0, 4, 800)                        # ρ / a
    ui, uo = u[u <= 1], u[u >= 1]
    ax.axvspan(0, 1, color=PINK, alpha=0.6, lw=0)
    ax.plot(uo, 1 / uo, color=TEAL, lw=3.2)
    ax.plot(ui, ui, color=PURPLE, lw=3.2)
    ax.set_xlim(0, 4); ax.set_ylim(0, 1.25)
    ax.set_xticks([0, 1, 2, 3, 4]); ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel("distance from the axis, ρ/a", color=GRAY, fontsize=18)
    ax.set_ylabel("field ÷ field at ρ = a", color=GRAY, fontsize=18)
    style(ax)
    ax.text(0.42, 0.72, "inside", color=PURPLE, fontsize=19, ha="right", va="center")
    ax.text(1.75, 0.72, "outside", color=TEAL, fontsize=19, ha="left", va="center")
    save(fig, "L20-rod.svg")


# ---------------------------------------------------------------------------
def shell_problem():
    """The example problem: a positive point charge at the center of a
    negatively charged shell, and the two field points."""
    fig, ax = frame((6.0, 4.2), (-1.7, 3.0), (-1.55, 1.75))
    a = 1.0
    ax.add_patch(Circle((0, 0), a, fc="none", ec=NAVY, lw=2.6))
    charge(ax, 0, 0, +1, r=0.1)
    lab(ax, -0.12, -0.22, "Q", size=16, color=RED, ha="right")
    an = np.radians(125)
    ax.plot([0, a * np.cos(an)], [0, a * np.sin(an)], color=INK, lw=1.0)
    lab(ax, 0.5 * np.cos(an) - 0.14, 0.5 * np.sin(an) - 0.05, "a", size=16, color=INK)
    lab(ax, -0.82, -0.95, "ρ", "s", size=16, color=NAVY, ha="right")
    ax.plot([0, 2.0], [0, 0], color=GRAY, lw=0.8, ls=":")
    for x, text in ((0.5, "5 cm"), (2.0, "20 cm")):
        point(ax, x, 0, r=0.05)
        ax.text(x, 0.2, text, fontsize=15, color=INK, ha="center")
    save(fig, "L20-shell-problem.svg")


if __name__ == "__main__":
    flux()
    solid_angle()
    for kind in ("inside", "outside", "many"):
        gauss_panel(kind)
    surfaces()
    sphere()
    cylinder()
    pillbox()
    for kind in ("inner", "between", "outer"):
        coax_panel(kind)
    print("RG-58: E(a) = %.3f kV/m, E(b) = %.3f kV/m" % rg58())
    rod_surface()
    rod()
    shell_problem()
