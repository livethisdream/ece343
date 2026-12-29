#!/usr/bin/env python3
"""L22 figures: work, path independence, and the potential.

    L22-work.svg            a charge carried from A to B through a field, with
                            the step dl and the field E at one point
    L22-paths.svg           two paths from A to B near a point charge; the
                            staircase path splits into radial steps and arcs
    L22-loop.svg            out from A to B by one path and back by another
    L22-v-point.svg         one charge and the distance r to the field point
    L22-v-sum.svg           several charges and the distance from each
    L22-v-dist.svg          a distribution, one element dQ, and its distance R
    L22-finite-line.svg     a line charge from z = −a to a, an element at z′,
                            and its distance R to a point on the plane z = 0
    L22-gradient.svg        three equipotentials, a step dl, and the field
    L22-reference.svg       the long line's potential rising with its length,
                            and the same curve referenced to ρ0
    L22-equipotentials.svg  the equipotentials of a point charge, the field
                            across them, and a step along one
    L22-hyperbolas.svg      the worked example: V = 10(x² − y²) and E at (1, 2)

Most figures sit beside a step column, so each is drawn on a small canvas
with large type. The step dl, or the distance R, is purple, and the field is
teal, as in the steps beside the figure. A positive charge is red and a
negative charge navy, which is the usual convention; nothing else is red.
The style is Lesson 18's (l18_figures.py).

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l22_figures.py   ->   book/extras/viz/img/L22-*.svg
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
PURPLE = "#8e3a80"    # the step dl, or the distance R
TEAL = "#0b6b7d"      # the field
AXIS = "#9aa8b6"
FADE = "#b9c2cc"      # what a figure is not about
FILL = "#e3edf6"      # a charged volume
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def lab(ax, x, y, base, sub="", size=16, color=INK, ha="center", va="center", italic=True, bold=False):
    """A symbol with an optional subscript, in plain text (see l03_figures.py)."""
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


def charge(ax, x, y, sign, r=0.16, zorder=5):
    ax.add_patch(Circle((x, y), r, fc=RED if sign > 0 else NAVY, ec="none", zorder=zorder))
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


# ---------------------------------------------------------------------------
def work():
    """A test charge carried from A to B. At one point on the path the step
    dl is purple and the field E teal; the faint lines are the field."""
    fig, ax = plt.subplots(figsize=(6.0, 4.5))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(0, 6.4); ax.set_ylim(0, 4.8)
    for y0 in (0.55, 1.6, 2.65, 3.7):
        x = np.linspace(0.2, 6.2, 60)
        y = y0 + 0.07 * (x - 0.2) ** 1.5 * (y0 - 1.6) / 2.1 + 0.12 * (x - 0.2)
        ax.plot(x, y, color=BLUE, lw=1.2, alpha=0.35, zorder=1)
        arrow(ax, (x[38], y[38]), (x[40], y[40]), color=BLUE, lw=0.1, ms=13, alpha=0.45, z=1)
    t = np.linspace(0, 1, 200)
    A, B = np.array([1.0, 0.9]), np.array([5.3, 4.0])
    px = A[0] + (B[0] - A[0]) * t + 0.5 * np.sin(np.pi * t)
    py = A[1] + (B[1] - A[1]) * t - 0.75 * np.sin(np.pi * t)
    ax.plot(px, py, color=NAVY, lw=2.6, zorder=2)
    i = 105
    p = np.array([px[i], py[i]])
    T = np.array([px[i + 1] - px[i - 1], py[i + 1] - py[i - 1]]); T /= np.hypot(*T)
    e = np.array([1.0, 0.16]); e /= np.hypot(*e)
    arrow(ax, p, p + 1.45 * e, color=TEAL, lw=3.0, ms=19, z=4)
    arrow(ax, p, p + 1.05 * T, color=PURPLE, lw=3.0, ms=19, z=4)
    charge(ax, *p, +1, r=0.17, zorder=6)
    point(ax, *A, r=0.09); point(ax, *B, r=0.09)
    lab(ax, A[0] - 0.3, A[1] - 0.1, "A", size=17, italic=False)
    lab(ax, B[0] + 0.3, B[1] + 0.12, "B", size=17, italic=False)
    lab(ax, p[0] - 0.36, p[1] + 0.22, "q", size=17, color=RED)
    vec(ax, *(p + 1.05 * T + np.array([-0.38, 0.12])), "dl", color=PURPLE, size=18)
    vec(ax, *(p + 1.45 * e + np.array([0.12, -0.3])), "E", color=TEAL, size=18)
    save(fig, "L22-work.svg")


# ---------------------------------------------------------------------------
def paths():
    """Two paths from A to B near a point charge, drawn large for the pen.
    The staircase splits into radial segments (purple), which cost work, and
    arcs (gray, dashed), which cost none. The field is teal."""
    fig, ax = plt.subplots(figsize=(5.4, 4.9))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.75, 3.75); ax.set_ylim(-0.85, 3.5)
    for r in (1.0, 1.6, 2.2, 2.8, 3.4):
        th = np.linspace(-0.1, np.pi / 2 + 0.22, 200)
        ax.plot(r * np.cos(th), r * np.sin(th), color=FADE, lw=1.0, alpha=0.6, zorder=0)
    A = np.array([1.0, 0.0])
    thB, rB = np.deg2rad(62), 3.4
    B = rB * np.array([np.cos(thB), np.sin(thB)])

    # the smooth path
    t = np.linspace(0, 1, 120)
    r1 = 1.0 + (rB - 1.0) * t
    th1 = thB * t ** 0.6
    curve = np.c_[r1 * np.cos(th1), r1 * np.sin(th1)]
    curve[:, 0] += 0.7 * np.sin(np.pi * t)
    ax.plot(curve[:, 0], curve[:, 1], color=NAVY, lw=2.2, zorder=2)
    arrow(ax, curve[66], curve[70], color=NAVY, lw=0.1, ms=18, z=2)

    # the staircase
    rs = np.linspace(1.0, rB, 5)
    ths = np.linspace(0, thB, 5)
    for k in range(4):
        r0, r1_, a0, a1 = rs[k], rs[k + 1], ths[k], ths[k + 1]
        aa = np.linspace(a0, a1, 30)
        ax.plot(r0 * np.cos(aa), r0 * np.sin(aa), color=GRAY, lw=2.0, ls=(0, (4, 2)), zorder=3)
        u = np.array([np.cos(a1), np.sin(a1)])
        ax.plot(*zip(r0 * u, r1_ * u), color=PURPLE, lw=3.4, solid_capstyle="butt", zorder=4)
    u2 = np.array([np.cos(ths[2]), np.sin(ths[2])])
    lab(ax, *(1.95 * u2 + np.array([-0.28, 0.2])), "dr", color=PURPLE, size=18)

    # the field, on a radius the paths do not use
    ue = np.array([np.cos(np.deg2rad(97)), np.sin(np.deg2rad(97))])
    arrow(ax, 1.25 * ue, 2.35 * ue, color=TEAL, lw=3.0, ms=19)
    vec(ax, *(2.35 * ue + np.array([0.3, -0.1])), "E", color=TEAL, size=18)

    dim(ax, (0, -0.42), (A[0], -0.42))
    lab(ax, 0.42, -0.7, "r", "A", color=GRAY, size=16)
    uB = np.array([np.cos(thB), np.sin(thB)])
    ax.plot(*zip(0.2 * uB, 2.8 * uB), color=AXIS, lw=1.2, ls="--", zorder=1)
    lab(ax, *(1.3 * uB + np.array([-0.3, 0.14])), "r", "B", color=GRAY, size=16)

    charge(ax, 0, 0, +1, r=0.18)
    lab(ax, -0.36, -0.3, "Q", size=17, color=RED)
    point(ax, *A, r=0.08); point(ax, *B, r=0.08)
    lab(ax, A[0] + 0.12, A[1] - 0.3, "A", size=17, italic=False, ha="left")
    lab(ax, B[0] + 0.26, B[1] + 0.12, "B", size=17, italic=False)
    save(fig, "L22-paths.svg")


# ---------------------------------------------------------------------------
def loop():
    """Out from A to B by one path (purple) and back by another (teal). The
    two together are a closed loop C."""
    fig, ax = plt.subplots(figsize=(6.0, 4.3))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(0, 6.4); ax.set_ylim(0, 4.6)
    A, B = np.array([0.9, 1.1]), np.array([5.5, 3.5])
    t = np.linspace(0, 1, 100)
    d = B - A
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    for sgn, col in ((1, PURPLE), (-1, TEAL)):
        bulge = (1.25 if sgn > 0 else 1.45) * np.sin(np.pi * t) + 0.25 * sgn * np.sin(2 * np.pi * t)
        pts = A + np.outer(t, d) + np.outer(sgn * bulge, n)
        ax.plot(pts[:, 0], pts[:, 1], color=col, lw=3.0, zorder=2)
        i0, i1 = (48, 52) if sgn > 0 else (52, 48)
        arrow(ax, pts[i0], pts[i1], color=col, lw=0.1, ms=24, z=3)
    point(ax, *A, r=0.1); point(ax, *B, r=0.1)
    lab(ax, A[0] - 0.32, A[1] - 0.12, "A", size=18, italic=False)
    lab(ax, B[0] + 0.32, B[1] + 0.12, "B", size=18, italic=False)
    lab(ax, 3.2, 2.3, "C", size=19, color=GRAY)
    save(fig, "L22-loop.svg")


# ---------------------------------------------------------------------------
def v_panel(kind):
    """One panel of the compare frame: the distance (purple) from one charge,
    from each of several charges, or from an element of a distribution to the
    field point."""
    fig, ax = plt.subplots(figsize=(4.0, 2.75))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.6, 6.5); ax.set_ylim(-1.6, 1.8)
    P = np.array([5.3, 0.7])
    if kind == "point":
        Q = np.array([0.7, -0.6])
        ax.plot(*zip(Q, P), color=PURPLE, lw=2.6, zorder=2)
        charge(ax, *Q, +1, r=0.24)
        lab(ax, Q[0], Q[1] - 0.62, "Q", color=RED, size=19)
        lab(ax, 2.85, 0.5, "r", color=PURPLE, size=21)
    elif kind == "sum":
        qs = ((np.array([0.3, 1.1]), +1, "1"), (np.array([1.3, -0.25]), -1, "2"), (np.array([0.5, -1.2]), +1, "N"))
        for q, s, _ in qs:
            ax.plot(*zip(q, P), color=PURPLE, lw=2.0, zorder=2)
            charge(ax, *q, s, r=0.24)
        lab(ax, -0.15, 1.1, "Q", "1", color=RED, size=17, ha="right")
        lab(ax, 0.85, -0.2, "Q", "2", color=NAVY, size=17, ha="right")
        lab(ax, -0.05, -1.2, "Q", "N", color=RED, size=17, ha="right")
        vec(ax, 3.55, 1.42, "|r − r", "n", color=PURPLE, size=17, ha="right")
        ax.annotate("|", (3.55, 1.42), xytext=(10, 0), textcoords="offset points", fontsize=17,
                    color=PURPLE, ha="left", va="center", fontweight="bold")
    else:
        th = np.linspace(0, 2 * np.pi, 200)
        r = 1.0 + 0.1 * np.cos(2 * th + 0.4) + 0.06 * np.sin(3 * th)
        ax.add_patch(Polygon(np.c_[1.2 + 1.5 * r * np.cos(th), 0.0 + 1.35 * r * np.sin(th)],
                             closed=True, fc=FILL, ec=NAVY, lw=2.0))
        e = np.array([1.5, -0.3])
        ax.add_patch(Polygon(np.array([e + [-0.2, -0.2], e + [0.2, -0.2], e + [0.2, 0.2], e + [-0.2, 0.2]]),
                             closed=True, fc=NAVY, ec="none", zorder=4))
        ax.plot(*zip(e, P), color=PURPLE, lw=2.6, zorder=3)
        lab(ax, 0.75, -0.3, "dQ", color=NAVY, size=18)
        lab(ax, 3.7, 0.62, "R", color=PURPLE, size=21)
    ax.add_patch(Circle(P, 0.13, fc=INK, ec="none", zorder=6))
    lab(ax, P[0] + 0.3, P[1] + 0.05, "P", size=18, italic=False, ha="left")
    save(fig, f"L22-v-{kind}.svg")


# ---------------------------------------------------------------------------
def finite_line():
    """Lesson 18's finite line, with half-length a, drawn large for the pen:
    the element at z′ and its distance R to a point P on the plane z = 0."""
    fig, ax = plt.subplots(figsize=(5.2, 4.95))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.5, 5.3); ax.set_ylim(-3.2, 3.3)
    arrow(ax, (0, -3.1), (0, 3.2), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(ax, (-0.6, 0), (5.1, 0), color=AXIS, lw=1.2, ms=12, z=1)
    lab(ax, 0.2, 3.2, "z", size=15, color=GRAY, ha="left", va="top")
    lab(ax, 5.1, -0.2, "ρ", size=15, color=GRAY, ha="right", va="top")
    h = 2.4
    ax.plot([0, 0], [-h, h], color=NAVY, lw=6, solid_capstyle="butt", zorder=2)
    for yy, txt in ((h, "a"), (-h, "−a")):
        ax.plot([-0.14, 0.14], [yy, yy], color=INK, lw=1.2)
        lab(ax, -0.26, yy, txt, size=16, color=INK, ha="right")
    lab(ax, -0.3, 0.6, "ρ", "ℓ", color=NAVY, ha="right", size=17)
    zp, P = 1.5, np.array([3.4, 0])
    src = np.array([0, zp])
    ax.plot(*zip(src, P), color=PURPLE, lw=2.8, zorder=3)
    ax.plot([0, 0], [zp - 0.17, zp + 0.17], color=INK, lw=9, solid_capstyle="butt", zorder=4)
    lab(ax, 0.3, zp + 0.36, "dQ", size=17, color=INK, ha="left")
    lab(ax, -0.28, zp, "z′", size=16, color=INK, ha="right")
    lab(ax, 1.95, 1.08, "R", color=PURPLE, size=19)
    point(ax, *P, r=0.1)
    lab(ax, P[0] + 0.12, 0.36, "P", size=17, italic=False, ha="left")
    dim(ax, (0, -0.5), (P[0], -0.5))
    lab(ax, P[0] / 2, -0.78, "ρ", size=17, color=GRAY, va="top")
    save(fig, "L22-finite-line.svg")


# ---------------------------------------------------------------------------
def gradient():
    """Three equipotentials, a short step dl (purple) from a point on the
    middle one, the field E (teal) pointing toward lower potential, and the
    gradient, dashed, pointing the other way."""
    fig, ax = plt.subplots(figsize=(6.0, 4.4))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(0, 6.6); ax.set_ylim(0.1, 4.9)
    c = np.array([3.0, -6.5])
    ph = np.radians(np.linspace(73, 107, 80))
    for R, txt in ((8.0, "30 V"), (9.2, "20 V"), (10.4, "10 V")):
        ax.plot(c[0] + R * np.cos(ph), c[1] + R * np.sin(ph), color=NAVY, lw=2.0, zorder=1)
        ax.text(c[0] + R * np.cos(ph[0]) + 0.12, c[1] + R * np.sin(ph[0]), txt, fontsize=14,
                color=NAVY, ha="left", va="center")
    a0 = np.radians(97)
    u = np.array([np.cos(a0), np.sin(a0)])
    p = c + 9.2 * u
    arrow(ax, p, p - 1.0 * u, color=GRAY, lw=1.8, ls="--", ms=15, z=3)
    arrow(ax, p, p + 1.2 * u, color=TEAL, lw=3.0, ms=19, z=4)
    s = np.array([np.cos(np.radians(40)), np.sin(np.radians(40))])
    arrow(ax, p, p + 1.25 * s, color=PURPLE, lw=3.0, ms=19, z=4)
    point(ax, *p, r=0.09)
    vec(ax, *(p + 1.2 * u + np.array([-0.3, -0.1])), "E", color=TEAL, size=18)
    vec(ax, *(p + 1.25 * s + np.array([0.3, 0.05])), "dl", color=PURPLE, size=18)
    vec(ax, *(p - 1.0 * u + np.array([-0.42, 0.12])), "∇V", color=GRAY, size=17)
    save(fig, "L22-gradient.svg")


# ---------------------------------------------------------------------------
def reference():
    """Wide and low, for a figure-first frame. Left: the potential of a line
    of half-length a against distance, on a logarithmic axis; a longer line
    lifts the whole curve. Right: the infinite line's potential with its zero
    set at ρ0 (purple). Both in units of ρℓ/2πε."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 2.5), gridspec_kw={"wspace": 0.34})
    rho = np.logspace(-1, 1, 200)
    for ax in (a1, a2):
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            ax.spines[side].set_color(AXIS)
        ax.set_xscale("log"); ax.set_xlim(0.1, 10)
        ax.set_xticks([]); ax.set_yticks([]); ax.minorticks_off()
        ax.patch.set_alpha(0)
        ax.set_xlabel("ρ  (logarithmic)", fontsize=14, color=GRAY, fontstyle="italic")
        ax.set_ylabel("V", fontsize=17, color=NAVY, fontstyle="italic", rotation=0, labelpad=12)
    for a, txt, al in ((30, "a", 0.45), (300, "10a", 0.7), (3000, "100a", 1.0)):
        a1.plot(rho, np.log((a + np.sqrt(a * a + rho ** 2)) / rho), color=NAVY, lw=2.8, alpha=al)
        a1.text(11.5, np.log(2 * a / 10), txt, fontsize=15, color=NAVY, alpha=al, fontstyle="italic",
                ha="left", va="center")
    a1.set_ylim(0, 11.5)
    a1.annotate("", xy=(0.45, 9.3), xytext=(0.45, 5.0),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.6, mutation_scale=16))
    a2.axhline(0, color=AXIS, lw=1.2)
    a2.plot(rho, np.log(1.0 / rho), color=NAVY, lw=2.8)
    a2.plot([1], [0], "o", ms=11, color=PURPLE, zorder=5)
    a2.set_ylim(-2.9, 2.9)
    lab(a2, 1.0, -0.75, "ρ", "0", color=PURPLE, size=18)
    a2.text(11.5, 0, "V = 0", fontsize=14, color=GRAY, ha="left", va="center")
    save(fig, "L22-reference.svg")


# ---------------------------------------------------------------------------
def equipotentials():
    """The equipotentials of a point charge at equal steps of potential,
    which crowd together near the charge. The field (teal) crosses each one
    at a right angle; a step dl (purple) lies along one."""
    fig, ax = plt.subplots(figsize=(5.6, 5.3))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-3.15, 3.7); ax.set_ylim(-3.15, 3.5)
    th = np.linspace(0, 2 * np.pi, 240)
    radii = [2.7 / k for k in (1, 2, 3, 4, 5)]
    for r in radii:
        ax.plot(r * np.cos(th), r * np.sin(th), color=NAVY, lw=1.8, zorder=1)
    for a in np.radians(np.arange(0, 360, 45) + 22.5):
        if abs(a - np.radians(22.5)) < 1e-6:
            continue
        u = np.array([np.cos(a), np.sin(a)])
        arrow(ax, 1.0 * u, 2.05 * u, color=TEAL, lw=1.8, ms=14, alpha=0.5)
    a0 = np.radians(22.5)
    u = np.array([np.cos(a0), np.sin(a0)]); tng = np.array([-u[1], u[0]])
    p = 2.7 * u
    arrow(ax, p, p + 0.95 * u, color=TEAL, lw=3.0, ms=19, z=4)
    arrow(ax, p, p + 1.05 * tng, color=PURPLE, lw=3.0, ms=19, z=4)
    k = 0.2                                           # the right-angle mark
    ax.plot(*zip(p + k * u, p + k * (u + tng), p + k * tng), color=INK, lw=1.0, zorder=5)
    point(ax, *p, r=0.08)
    charge(ax, 0, 0, +1, r=0.2)
    vec(ax, *(p + 0.95 * u + np.array([0.02, -0.34])), "E", color=TEAL, size=18)
    vec(ax, *(p + 1.05 * tng + np.array([0.12, 0.3])), "dl", color=PURPLE, size=18)
    ax.text(0, -2.7 - 0.1, "100 V", fontsize=13.5, color=NAVY, ha="center", va="top")
    ax.text(0, -1.35 - 0.1, "200 V", fontsize=13.5, color=NAVY, ha="center", va="top")
    save(fig, "L22-equipotentials.svg")


# ---------------------------------------------------------------------------
def hyperbolas():
    """The worked example, drawn large for the pen: the equipotentials of
    V = 10(x² − y²), the −30 V one in purple, and the field at (1, 2) in teal."""
    fig, ax = plt.subplots(figsize=(5.2, 4.95))
    ax.set_aspect("equal"); ax.axis("off")
    m = 3.3
    ax.set_xlim(-0.55, 4.6); ax.set_ylim(-0.6, 3.95)
    arrow(ax, (0, 0), (m + 0.35, 0), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(ax, (0, 0), (0, m + 0.35), color=AXIS, lw=1.2, ms=12, z=1)
    for k in (1, 2, 3):
        ax.plot([k, k], [-0.06, 0.06], color=AXIS, lw=1)
        ax.plot([-0.06, 0.06], [k, k], color=AXIS, lw=1)
        ax.text(k, -0.16, str(k), fontsize=13, color=GRAY, ha="center", va="top")
        ax.text(-0.16, k, str(k), fontsize=13, color=GRAY, ha="right", va="center")
    ax.text(m + 0.45, -0.02, "x (m)", fontsize=14, color=GRAY, ha="left", va="center", fontstyle="italic")
    ax.text(0.14, m + 0.5, "y (m)", fontsize=14, color=GRAY, ha="left", va="center", fontstyle="italic")
    s = np.linspace(0, m, 200)
    for c in (3, 6):                                   # x² − y² = c: V = 30, 60 V
        y = s[np.sqrt(c + s ** 2) <= m]
        ax.plot(np.sqrt(c + y ** 2), y, color=NAVY, lw=1.8, zorder=2)
        ax.text(m + 0.08, y[-1], f"{10 * c} V", fontsize=13.5, color=NAVY, ha="left", va="center")
    for c in (3, 6):                                   # V = −30, −60 V
        x = s[np.sqrt(c + s ** 2) <= m]
        col, lw = (PURPLE, 3.2) if c == 3 else (NAVY, 1.8)
        ax.plot(x, np.sqrt(c + x ** 2), color=col, lw=lw, zorder=2)
        ax.text(x[-1] + (0.27 if c == 3 else -0.16), m + 0.12, f"−{10 * c} V", fontsize=13.5, color=col,
                ha="right", va="bottom",
                fontweight="bold" if c == 3 else "normal")
    ax.plot([0, m], [0, m], color=NAVY, lw=1.8, zorder=2)
    ax.text(m + 0.12, m + 0.12, "0 V", fontsize=13.5, color=NAVY, ha="left", va="bottom")
    p = np.array([1.0, 2.0])
    e = np.array([-20.0, 40.0]) / 44.72
    arrow(ax, p, p + 1.1 * e, color=TEAL, lw=3.0, ms=19, z=4)
    point(ax, *p, r=0.08)
    vec(ax, *(p + 1.1 * e + np.array([-0.26, -0.05])), "E", color=TEAL, size=18)
    ax.text(0.95, 1.58, "(1, 2)", fontsize=14, color=INK, ha="center", va="center")
    save(fig, "L22-hyperbolas.svg")


if __name__ == "__main__":
    work()
    paths()
    loop()
    for kind in ("point", "sum", "dist"):
        v_panel(kind)
    finite_line()
    gradient()
    reference()
    equipotentials()
    hyperbolas()
