#!/usr/bin/env python3
"""L37 figures: the uniform plane wave and its polarization.

    L37-wavefronts.svg     circular wavefronts around a small source, and a
                           patch far from it where the fronts are nearly flat
    L37-two-waves.svg      E, H, and the direction of travel for the forward
                           and the backward wave
    L37-fields.svg         one snapshot of a plane wave along z: E along x, H
                           along y, and the direction of travel
    L37-ex-plus.svg        worked example: E along x, travel along +z, H along y
    L37-ex-minus.svg       worked example: E along y, travel along −z, H along x
    L37-components.svg     the two components of E in the transverse plane,
                           their sum, and the path its tip traces
    L37-pol-linear.svg     the path of the tip for a linear wave
    L37-pol-circular.svg   for a circular wave
    L37-pol-elliptical.svg for an elliptical wave
    L37-handedness.svg     right- and left-hand circular polarization for a wave
                           traveling out of the page, with the tip's position at
                           t = 0 and t = T/4
    L37-circular.svg       a right-hand circular wave: the tip at t = 0 and
                           T/4, and the two components against time
    L37-ellipse.svg        the elliptical example (unit amplitudes, phase difference
                           135 degrees): the tip at t = 0, T/4, T/2, 3T/4, the sense of
                           rotation, and the two semi-axes
    L37-ex-circular.svg    worked example: a circular wave traveling into the
                           page, the way its tip turns, and the way the fingers
                           of the right hand curl about the direction of travel

Module 4's colors (Lesson 33): where a frame shows E and H together, E is
teal and H is purple. On a polarization frame the two colored quantities are
the components of E: the x component is purple and the y component is teal.
The whole field E, its tip, and the path the tip traces are blue. The
direction of travel is navy. On the wavefronts figure the fronts are teal and
the patch is purple.

Labels are plain Unicode (see CLAUDE.md); the lesson text does the explaining.

    python3 scripts/graphics/l37_figures.py   ->   book/extras/viz/img/L37-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, dim, save  # noqa: E402

NAVY, BLUE, GRAY, INK = "#004a85", "#0067b9", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # H beside E; the x component of E; the patch of a wavefront
TEAL = "#0b6b7d"      # E beside H; the y component of E; the wavefronts
AXIS = "#9aa8b6"
FADE = "#b9c2cc"
YV = np.array([-0.62, -0.5])   # the drawn direction of +y, which comes out of the page


def frame(figsize, xlim, ylim):
    fig, ax = plt.subplots(figsize=figsize)
    blank(ax, xlim, ylim)
    return fig, ax


def blank(ax, xl, yl):
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xl); ax.set_ylim(*yl)


def P(x, y, z):
    """Oblique projection: z to the right, x up, y out of the page."""
    return np.array([z, x], dtype=float) + y * YV


def out_of_page(ax, x, y, r=0.11, color=NAVY):
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.6, zorder=6))
    ax.add_patch(Circle((x, y), r * 0.32, fc=color, ec="none", zorder=7))


def into_page(ax, x, y, r=0.11, color=NAVY):
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.6, zorder=6))
    d = r * 0.6
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=1.6, zorder=7)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=1.6, zorder=7)


# ---------------------------------------------------------------------------
def wavefronts():
    """Spherical fronts (teal) near a small source are nearly flat over a
    small patch (purple) far away. The enlarged patch shows the fronts there
    and the direction of travel, perpendicular to them."""
    fig, (ax, az) = plt.subplots(1, 2, figsize=(10.0, 3.1),
                                 gridspec_kw={"width_ratios": [2.4, 1], "wspace": 0.04})
    blank(ax, (-2.0, 7.1), (-1.9, 1.9))
    ax.add_patch(Circle((0, 0), 0.12, fc=NAVY, ec="none", zorder=5))
    ax.text(-0.3, 0, "source", fontsize=17, color=GRAY, ha="right", va="center")
    for r in np.arange(0.5, 6.41, 0.5):
        a = np.arcsin(min(1, 1.85 / r))
        th = np.linspace(-a, a, 200)
        ax.plot(r * np.cos(th), r * np.sin(th), color=TEAL, lw=1.6, alpha=0.8)
    x0, half = 5.25, 0.9
    ax.add_patch(Rectangle((x0 - half, -half), 2 * half, 2 * half, fc="none", ec=PURPLE,
                           lw=2.4, zorder=6))
    arrow(ax, (x0 + half + 0.08, 0.0), (7.05, 0.0), color=PURPLE, lw=1.6, ms=15)

    blank(az, (-1.3, 1.3), (-1.3, 1.3))
    az.add_patch(Rectangle((-1.1, -1.1), 2.2, 2.2, fc="none", ec=PURPLE, lw=2.4))
    scale = 1.1 / half
    for r in np.arange(0.5, 6.41, 0.5):
        if abs(r - x0) > half + 0.2:
            continue
        yy = np.linspace(-half, half, 100)
        xx = np.sqrt(np.maximum(r * r - yy * yy, 0)) - x0
        m = np.abs(xx * scale) <= 1.1
        az.plot((xx * scale)[m], (yy * scale)[m], color=TEAL, lw=2.6)
    arrow(az, (-0.5, -0.55), (0.48, -0.55), color=NAVY, lw=2.6, ms=20)
    vec(az, 0.72, -0.5, "k̂", size=21, color=NAVY)
    save(fig, "L37-wavefronts.svg")


# ---------------------------------------------------------------------------
def triad(ax, o, e, h, k, L=1.45, labels=True, size=20, eoff=None, hoff=None, koff=None):
    """E (teal), H (purple), and the direction of travel (navy) from one
    point. e, h, and k are 3-vectors (x, y, z); the gray lines are the axes."""
    o = np.asarray(o, dtype=float)
    for d, name in (((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")):
        v = P(*d)
        a, b = o - 1.05 * L * v, o + 1.22 * L * v
        ax.plot([a[0], b[0]], [a[1], b[1]], color=FADE, lw=1.2, zorder=1)
        t = o + 1.38 * L * v
        lab(ax, t[0], t[1], name, size=size - 4, color=GRAY)
    ax.add_patch(Circle(o, 0.05, fc=INK, ec="none", zorder=6))
    for d, col, name, off in ((k, NAVY, "k̂", koff), (h, PURPLE, "H", hoff), (e, TEAL, "E", eoff)):
        v = P(*d) * L
        arrow(ax, o, o + v, color=col, lw=3.2, ms=22, z=4)
        if labels:
            u = v / np.hypot(*v)
            n = np.array([-u[1], u[0]])
            t = o + v * 0.62 + (np.asarray(off) if off is not None else 0.3 * n)
            vec(ax, t[0], t[1], name, size=size, color=col)


def two_waves():
    """The forward wave (left) and the backward wave (right). E points along
    x in both. H points along +y for travel toward +z and along −y for travel
    toward −z, so E × H points along the direction of travel in each."""
    fig, ax = frame((8.0, 3.7), (-2.4, 8.6), (-2.75, 2.35))
    triad(ax, (0.3, 0.0), (1, 0, 0), (0, 1, 0), (0, 0, 1),
          eoff=(-0.3, 0.1), hoff=(-0.32, 0.22), koff=(0.0, 0.3))
    triad(ax, (6.0, 0.0), (1, 0, 0), (0, -1, 0), (0, 0, -1),
          eoff=(-0.3, 0.1), hoff=(0.38, -0.16), koff=(0.0, 0.3))
    ax.text(0.3, -2.45, "toward +z", fontsize=18, color=GRAY, ha="center", va="center")
    ax.text(6.0, -2.45, "toward −z", fontsize=18, color=GRAY, ha="center", va="center")
    save(fig, "L37-two-waves.svg")


def ex_plus():
    """Worked example: E along x and travel along +z put H along +y."""
    fig, ax = frame((5.6, 4.4), (-2.6, 3.0), (-2.3, 2.4))
    triad(ax, (0.2, 0.1), (1, 0, 0), (0, 1, 0), (0, 0, 1), L=1.6, size=21,
          eoff=(-0.3, 0.1), hoff=(-0.34, 0.22), koff=(0.0, 0.32))
    save(fig, "L37-ex-plus.svg")


def ex_minus():
    """Worked example: E along y and travel along −z put H along +x."""
    fig, ax = frame((5.6, 4.4), (-2.9, 2.7), (-2.3, 2.4))
    triad(ax, (0.1, 0.1), (0, 1, 0), (1, 0, 0), (0, 0, -1), L=1.6, size=21,
          eoff=(-0.34, 0.22), hoff=(0.3, 0.1), koff=(0.0, 0.32))
    save(fig, "L37-ex-minus.svg")


# ---------------------------------------------------------------------------
def fields():
    """A snapshot of E (teal, along x) and H (purple, along y) on a wave
    traveling along +z. The y axis is drawn with only a slight lean, so a
    crest of H sits almost directly below the crest of E at the same z and the
    two read as in phase."""
    ex, ey, ez = np.array([0, 1.0]), np.array([-0.12, -0.66]), np.array([1.0, 0])
    Q = lambda x, y, z: x * ex + y * ey + z * ez
    fig, ax = plt.subplots(figsize=(8.0, 4.3))
    ax.set_aspect("equal"); ax.axis("off")
    L, A, Ah = 8.0, 1.4, 1.1
    z = np.linspace(0, L, 600)
    k = 2 * np.pi / 4.0
    for v, name in ((Q(0, 0, L + 0.7), "z"), (Q(A + 0.55, 0, 0), "x"), (Q(0, Ah + 0.85, 0), "y")):
        arrow(ax, (0, 0), v, color=AXIS, lw=1.3, ms=13, z=2)
        off = {"z": (0.28, 0), "x": (0, 0.3), "y": (-0.22, -0.26)}[name]
        lab(ax, v[0] + off[0], v[1] + off[1], name, size=18, color=GRAY)
    pe = np.array([Q(A * np.cos(k * zi), 0, zi) for zi in z])
    ph = np.array([Q(0, Ah * np.cos(k * zi), zi) for zi in z])
    for zi in np.arange(0, L + 1e-9, 0.25):
        b0 = Q(0, 0, zi)
        a = Q(A * np.cos(k * zi), 0, zi)
        hb = Q(0, Ah * np.cos(k * zi), zi)
        ax.plot([b0[0], a[0]], [b0[1], a[1]], color=TEAL, lw=1.0, alpha=0.55)
        ax.plot([b0[0], hb[0]], [b0[1], hb[1]], color=PURPLE, lw=1.0, alpha=0.55)
    ax.plot(ph[:, 0], ph[:, 1], color=PURPLE, lw=2.6)
    ax.plot(pe[:, 0], pe[:, 1], color=TEAL, lw=2.6)
    # at every crest and trough, both fields as arrows from one point on the axis
    for zi in np.arange(0, L + 1e-9, 2.0):
        b0 = Q(0, 0, zi); c = np.cos(k * zi)
        arrow(ax, b0, Q(A * c, 0, zi), color=TEAL, lw=2.4, ms=17, z=6)
        arrow(ax, b0, Q(0, Ah * c, zi), color=PURPLE, lw=2.4, ms=17, z=6)
        ax.plot([b0[0]], [b0[1]], "o", color=INK, ms=4, zorder=7)
    pE = Q(A, 0, 0); vec(ax, pE[0] + 0.5, pE[1] + 0.1, "E", size=22, color=TEAL)
    pH = Q(0, Ah, 0); vec(ax, pH[0] - 0.42, pH[1] + 0.3, "H", size=22, color=PURPLE)
    s = Q(0, 0, L * 0.6); s[1] += 2.05
    arrow(ax, s, (s[0] + 1.7, s[1]), color=NAVY, lw=2.8, ms=20)
    vec(ax, s[0] + 2.05, s[1] + 0.04, "k̂", size=22, color=NAVY)
    y0 = -1.85
    dim(ax, (0.0, y0), (4.0, y0), color=GRAY, lw=1.2)
    lab(ax, 2.0, y0 - 0.36, "λ", size=20, color=GRAY)
    ax.set_xlim(-1.3, L + 1.3); ax.set_ylim(-2.45, 2.75)
    save(fig, "L37-fields.svg")


# ---------------------------------------------------------------------------
def plane_axes(ax, r=1.45, size=18, k="out", names=("x", "y")):
    """The transverse plane, x to the right and y up, with the direction of
    travel marked at the origin: out of the page, or into it."""
    arrow(ax, (-r, 0), (r, 0), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(ax, (0, -r), (0, r), color=AXIS, lw=1.2, ms=12, z=1)
    lab(ax, r + 0.02, -0.24, names[0], size=size, color=GRAY)
    lab(ax, -0.24, r + 0.0, names[1], size=size, color=GRAY)
    if k == "out":
        out_of_page(ax, 0, 0, r=0.1)
    elif k == "in":
        into_page(ax, 0, 0, r=0.11)


def direction_marks(ax, x, y, color, n=(0.32, 0.57), ms=20):
    """Arrowheads along a closed path, showing the sense of rotation in time."""
    N = len(x)
    for f in n:
        i = int(f * N) % N
        j = (i + 4) % N
        arrow(ax, (x[i], y[i]), (x[j], y[j]), color=color, lw=1.8, ms=ms, z=6)


def components():
    """The x component (purple) and the y component (teal) of E at one
    instant, their sum E (blue), and the path the tip of E traces (faded)."""
    fig, ax = frame((5.6, 5.0), (-1.75, 1.85), (-1.6, 1.75))
    plane_axes(ax)
    a, b, d = 1.25, 0.95, np.radians(-60)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(a * np.cos(t), b * np.cos(t + d), color=BLUE, lw=1.8, alpha=0.4, zorder=2)
    wt = np.radians(25)
    x, y = a * np.cos(wt), b * np.cos(wt + d)
    ax.plot([x, x], [0, y], color=FADE, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.plot([0, x], [y, y], color=FADE, lw=1.3, ls=(0, (4, 3)), zorder=2)
    arrow(ax, (0, 0), (x, 0), color=PURPLE, lw=3.2, ms=20, z=4)
    arrow(ax, (0, 0), (0, y), color=TEAL, lw=3.2, ms=20, z=4)
    arrow(ax, (0, 0), (x, y), color=BLUE, lw=3.0, ms=20, z=5)
    lab(ax, x * 0.55, -0.22, "E", "x", size=20, color=PURPLE)
    lab(ax, -0.26, y * 0.6, "E", "y", size=20, color=TEAL)
    vec(ax, x + 0.2, y + 0.16, "E", size=21, color=BLUE)
    save(fig, "L37-components.svg")


POL_CASES = [("linear", 0.75 * np.sqrt(2), 0.75 * np.sqrt(2), 0.0),     # tilted 45°
             ("circular", 1.1, 1.1, -np.pi / 2),
             ("elliptical", 1.1, 1.1, 3 * np.pi / 4)]


def pol_panels():
    """The path of the tip (blue) for a linear, a circular, and an elliptical
    wave, one panel each, with the wave coming out of the page."""
    t = np.linspace(0, 2 * np.pi, 400)
    for name, a, b, d in POL_CASES:
        fig, ax = frame((4.2, 3.9), (-1.8, 1.85), (-1.7, 1.7))
        plane_axes(ax, size=20)
        x, y = a * np.cos(t), b * np.cos(t + d)
        ax.plot(x, y, color=BLUE, lw=3.4, zorder=4)
        if name == "linear":
            ax.plot([x[0], -x[0]], [y[0], -y[0]], "o", color=BLUE, ms=8)
        else:
            direction_marks(ax, x, y, BLUE, ms=24)
        save(fig, f"L37-pol-{name}.svg")


def handedness():
    """A circular wave coming out of the page. Right-hand: the tip goes from
    the x axis at t = 0 to the +y axis at T/4, counterclockwise. Left-hand: it
    goes to the −y axis, clockwise."""
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 4.2), gridspec_kw={"wspace": 0.02})
    t = np.linspace(0, 2 * np.pi, 400)
    for ax, (name, d) in zip(axs, [("right-hand", -np.pi / 2), ("left-hand", np.pi / 2)]):
        blank(ax, (-1.8, 1.8), (-2.05, 1.8))
        plane_axes(ax, size=18)
        x, y = np.cos(t), np.cos(t + d)
        ax.plot(x, y, color=BLUE, lw=3.0, zorder=4)
        direction_marks(ax, x, y, BLUE, n=(0.1, 0.6), ms=22)
        for tt, txt in ((0.0, "t = 0"), (np.pi / 2, "T/4")):
            px, py = np.cos(tt), np.cos(tt + d)
            ax.plot([px], [py], "o", color=BLUE, ms=10, zorder=7, mec="white", mew=1.4)
            if abs(px) > 0.5:
                ax.text(px + 0.1, 0.26, txt, fontsize=16, color=INK, ha="left", va="center")
            else:
                ax.text(0.14, py + (0.22 if py > 0 else -0.24), txt, fontsize=16, color=INK,
                        ha="left", va="center")
        ax.text(0, -1.85, name, ha="center", va="center", fontsize=18, color=INK)
    save(fig, "L37-handedness.svg")


def circular():
    """A right-hand circular wave along +z. Left: the tip at t = 0, where E is
    all x component (purple), and at T/4, where it is all y component (teal).
    Right: the two components against time; E_y peaks a quarter period after
    E_x."""
    fig, (ax, at) = plt.subplots(1, 2, figsize=(8.0, 3.9),
                                 gridspec_kw={"width_ratios": [1, 1.12], "wspace": 0.1})
    blank(ax, (-1.75, 1.8), (-1.7, 1.75))
    plane_axes(ax, size=18)
    t = np.linspace(0, 2 * np.pi, 400)
    x, y = 1.1 * np.cos(t), 1.1 * np.sin(t)
    ax.plot(x, y, color=BLUE, lw=2.2, alpha=0.55, zorder=2)
    direction_marks(ax, x, y, BLUE, n=(0.115, 0.6), ms=20)
    arrow(ax, (0, 0), (1.1, 0), color=PURPLE, lw=3.4, ms=20, z=5)
    arrow(ax, (0, 0), (0, 1.1), color=TEAL, lw=3.4, ms=20, z=5)
    ax.text(1.2, 0.3, "t = 0", fontsize=16, color=PURPLE, ha="left", va="center")
    ax.text(0.16, 1.28, "T/4", fontsize=16, color=TEAL, ha="left", va="center")

    at.axis("off")
    at.set_xlim(-0.08, 1.12); at.set_ylim(-1.75, 1.6)
    arrow(at, (0, 0), (1.1, 0), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(at, (0, -1.25), (0, 1.4), color=AXIS, lw=1.2, ms=12, z=1)
    tt = np.linspace(0, 1, 300)
    at.plot(tt, np.cos(2 * np.pi * tt), color=PURPLE, lw=3.0)
    at.plot(tt, np.sin(2 * np.pi * tt), color=TEAL, lw=3.0)
    for q, name in ((0.25, "T/4"), (0.5, "T/2"), (0.75, "3T/4"), (1.0, "T")):
        at.plot([q, q], [-0.07, 0.07], color=GRAY, lw=1.2)
        at.text(q, -1.5, name, fontsize=15, color=GRAY, ha="center", va="center")
    at.plot([0.25, 0.25], [0.07, 1.0], color=FADE, lw=1.2, ls=(0, (4, 3)), zorder=1)
    lab(at, 0.06, 1.3, "E", "x", size=19, color=PURPLE, ha="left")
    lab(at, 0.3, 1.3, "E", "y", size=19, color=TEAL, ha="left")
    lab(at, 1.1, 0.22, "t", size=17, color=GRAY)
    save(fig, "L37-circular.svg")


def ellipse():
    """The elliptical example: E = x cos(wt − 90°) + y cos(wt + 45°). The tip
    (blue) passes the four marked points a quarter period apart, clockwise.
    The dashed gray lines are the semi-major axis, 1.31, along y = −x, and the
    semi-minor axis, 0.54, along y = x."""
    fig, ax = frame((5.6, 5.4), (-1.9, 1.95), (-1.85, 1.85))
    plane_axes(ax, r=1.6, size=18, names=("x", "y"))
    t = np.linspace(0, 2 * np.pi, 400)
    x, y = np.sin(t), np.cos(t + np.pi / 4)
    ax.plot(x, y, color=BLUE, lw=3.0, zorder=4)
    direction_marks(ax, x, y, BLUE, n=(0.15, 0.62), ms=22)
    amaj, amin = np.sqrt(1 + np.sqrt(0.5)), np.sqrt(1 - np.sqrt(0.5))
    c = np.sqrt(0.5)
    ax.plot([0, -amaj * c], [0, amaj * c], color=GRAY, lw=1.8, ls=(0, (4, 3)), zorder=3)
    ax.plot([0, amin * c], [0, amin * c], color=GRAY, lw=1.8, ls=(0, (4, 3)), zorder=3)
    ax.text(-amaj * c - 0.2, amaj * c + 0.26, f"{amaj:.2f}", color=GRAY, fontsize=16,
            ha="center", va="center")
    ax.text(amin * c + 0.12, amin * c + 0.06, f"{amin:.2f}", color=GRAY, fontsize=16,
            ha="left", va="bottom")
    pts = [(0, "t = 0", "left", (0.12, 0.16)), (np.pi / 2, "T/4", "left", (0.13, -0.12)),
           (np.pi, "T/2", "right", (-0.12, -0.18)), (3 * np.pi / 2, "3T/4", "right", (-0.13, 0.12))]
    for tt, txt, ha, (ox, oy) in pts:
        px, py = np.sin(tt), np.cos(tt + np.pi / 4)
        ax.plot([px], [py], "o", color=BLUE, ms=10, zorder=7, mec="white", mew=1.4)
        ax.text(px + ox, py + oy, txt, fontsize=16, color=INK, ha=ha, va="center")
    save(fig, "L37-ellipse.svg")


def ex_circular():
    """Worked example: the wave travels along −z, into the page. The field is
    all x component (purple) at t = 0 and all y component (teal) at T/4, so
    the tip (blue) turns counterclockwise as drawn. The fingers of the right
    hand, with the thumb into the page, curl clockwise (dashed gray)."""
    fig, ax = frame((5.6, 5.2), (-1.95, 1.95), (-1.9, 1.75))
    plane_axes(ax, r=1.55, size=18, k="in")
    t = np.linspace(0, 2 * np.pi, 400)
    x, y = 1.05 * np.cos(t), 1.05 * np.sin(t)
    ax.plot(x, y, color=BLUE, lw=2.4, alpha=0.6, zorder=2)
    direction_marks(ax, x, y, BLUE, n=(0.115, 0.6), ms=22)
    arrow(ax, (0, 0), (1.05, 0), color=PURPLE, lw=3.4, ms=20, z=5)
    arrow(ax, (0, 0), (0, 1.05), color=TEAL, lw=3.4, ms=20, z=5)
    ax.text(0.55, 0.26, "t = 0", fontsize=16, color=PURPLE, ha="center", va="center")
    ax.text(0.16, 0.7, "T/4", fontsize=16, color=TEAL, ha="left", va="center")
    # the right-hand fingers about the direction of travel: clockwise as drawn
    th = np.radians(np.linspace(215, 145, 60))
    R = 1.42
    ax.plot(R * np.cos(th), R * np.sin(th), color=GRAY, lw=2.0, ls=(0, (5, 3)), zorder=3)
    arrow(ax, (R * np.cos(th[-3]), R * np.sin(th[-3])), (R * np.cos(th[-1]) + 0.07, R * np.sin(th[-1]) + 0.1),
          color=GRAY, lw=2.0, ms=20, z=4)
    ax.text(0, -1.78, "right-hand fingers", fontsize=16, color=GRAY, ha="center", va="center")
    save(fig, "L37-ex-circular.svg")


if __name__ == "__main__":
    wavefronts()
    two_waves()
    fields()
    ex_plus()
    ex_minus()
    components()
    pol_panels()
    handedness()
    circular()
    ellipse()
    ex_circular()
