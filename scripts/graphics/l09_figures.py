#!/usr/bin/env python3
"""L09 figures: matching with a parallel component, then with a stub.

    L09-parallel.svg       two elements across a line: their admittances add
    L09-shunt-match.svg    a susceptance −jb across the line at a distance d
                           from the load, where y = 1 + jb (wide)
    L09-rotation.svg       the Γ plane: the load's phase rotates by 2βd to
                           reach the matching phase θ_d
    L09-load.svg           the worked load, Γ = 0.281∠119.9°: its magnitude
                           (purple) and its angle (teal)
    L09-sol1.svg           solution 1: a rotation of 13.6°
    L09-sol2.svg           solution 2: a rotation of 226.2°
    L09-shunt-designs.svg  the two lumped designs, with d to one scale (wide)
    L09-stub-short.svg     a shorted stub of length ℓ_s
    L09-stub-open.svg      an open stub of length ℓ_s
    L09-stub-b.svg         stub susceptance against length, with the four
                           stubs of the worked example marked
    L09-designs.svg        line length and stub length of the four stub
                           designs, to one scale (wide)
    L09-stub-match.svg     a shorted stub of length ℓ_s across the line at a
                           distance d from the load

The distance d and the rotation that sets it are purple and the canceling
element is teal, as in the steps beside them. On the three stub figures the
two colors tell the shorted stub (purple) from the open one (teal).

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l09_figures.py   ->   book/extras/viz/img/L09-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l03_figures import lab, save, terminal, capacitor, NAVY, PURPLE, TEAL, GRAY, INK  # noqa: E402

RULE = "#c7d2e0"      # axes and zero lines

# The worked load of Lessons 8 and 9: 33.9 + j17.9 ohms on a 50 ohm line.
G_L = (33.9 + 17.9j - 50) / (33.9 + 17.9j + 50)       # 0.281 at 119.9 degrees
TH_L = np.degrees(np.angle(G_L))
B = 2 * abs(G_L) / np.sqrt(1 - abs(G_L) ** 2)         # 0.585
TH_D = 90 + np.degrees(np.arctan(B / 2))              # 106.3 degrees
D1, D2 = (TH_L - TH_D) / 720, (TH_L + TH_D) / 720     # 0.019 and 0.314 wavelengths
LAM_CM = 20.0                                         # RG-58 at 1 GHz
# stub lengths in wavelengths, keyed by (solution, kind)
STUB = {(1, "open"): np.arctan(B) / (2 * np.pi),
        (1, "short"): 0.5 - np.arctan(1 / B) / (2 * np.pi),
        (2, "short"): np.arctan(1 / B) / (2 * np.pi),
        (2, "open"): 0.5 - np.arctan(B) / (2 * np.pi)}


def arrow(ax, p0, p1, color=INK, lw=2.2, ms=16, z=3, style="-|>"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color,
                                 lw=lw, shrinkA=0, shrinkB=0, zorder=z))


def line(ax, x0, x1, yt=2.0, yb=0.0):
    for y in (yt, yb):
        ax.plot([x0, x1], [y, y], color=NAVY, lw=5.0, solid_capstyle="butt")


def load_box(ax, x, x0, yt=2.0, yb=0.0):
    """Thin wires from the end of the line at x0 to a load at x."""
    for y in (yt, yb):
        ax.plot([x0, x], [y, y], color=INK, lw=1.6)
    ax.plot([x, x], [yt, 1.5], color=INK, lw=1.6)
    ax.plot([x, x], [0.5, yb], color=INK, lw=1.6)
    ax.add_patch(Rectangle((x - 0.22, 0.5), 0.44, 1.0, fc="none", ec=INK, lw=1.6))


def shunt_box(ax, x, color, yt=2.0, yb=0.0, lw=2.2):
    """An element across the line at x."""
    ax.plot([x, x], [yt, 1.5], color=color, lw=lw)
    ax.plot([x, x], [0.5, yb], color=color, lw=lw)
    ax.add_patch(Rectangle((x - 0.24, 0.5), 0.48, 1.0, fc="none", ec=color, lw=lw))
    for y in (yt, yb):
        ax.add_patch(Circle((x, y), 0.07, fc=color, ec=color, zorder=4))


def shunt_inductor(ax, x, color, yt=2.0, yb=0.0, lw=2.0, n=4):
    r = 0.16
    top = (yt + yb) / 2 + n * r
    ax.plot([x, x], [yt, top], color=color, lw=lw)
    ax.plot([x, x], [top - 2 * n * r, yb], color=color, lw=lw)
    th = np.linspace(-np.pi / 2, np.pi / 2, 40)
    for k in range(n):
        ax.plot(x + r * np.cos(th), top - r - 2 * r * k + r * np.sin(th), color=color, lw=lw)


def dim(ax, x0, x1, y, color, lw=1.8):
    """A dimension line with a tick at each end."""
    ax.plot([x0, x1], [y, y], color=color, lw=lw)
    for x in (x0, x1):
        ax.plot([x, x], [y - 0.16, y + 0.16], color=color, lw=lw)


# ---------------------------------------------------------------------------
def parallel():
    """Two elements across the line. The source sees the sum of their
    admittances."""
    fig, ax = plt.subplots(figsize=(6.2, 3.7))
    ax.set_aspect("equal"); ax.axis("off")
    terminal(ax, 0, 2); terminal(ax, 0, 0)
    line(ax, 0.0, 3.0)
    lab(ax, 1.5, 1.0, "Z", "0", size=17, color=NAVY)
    for y in (2.0, 0.0):
        ax.plot([3.0, 6.3], [y, y], color=INK, lw=1.6)
    shunt_box(ax, 4.3, PURPLE)
    shunt_box(ax, 6.3, TEAL)
    lab(ax, 4.3, 1.0, "y₁", size=17, color=PURPLE)
    lab(ax, 6.3, 1.0, "y₂", size=17, color=TEAL)
    arrow(ax, (3.05, 2.55), (3.75, 2.55), GRAY, lw=1.6, ms=15)
    lab(ax, 3.95, 2.55, "y = y₁ + y₂", size=17, ha="left")
    ax.set_xlim(-0.5, 7.2); ax.set_ylim(-0.5, 3.1)
    save(fig, "L09-parallel.svg")


def shunt_match():
    """The matching idea, wide: move d from the load, then cancel jb."""
    fig, ax = plt.subplots(figsize=(9.0, 2.7))
    ax.set_aspect("equal"); ax.axis("off")
    xs, xe, xl = 4.6, 10.6, 11.6
    terminal(ax, 0, 2); terminal(ax, 0, 0)
    line(ax, 0.0, xe)
    lab(ax, 1.6, 1.0, "Z", "0", size=16, color=NAVY)
    lab(ax, 7.9, 1.0, "Z", "0", size=16, color=NAVY)
    load_box(ax, xl, xe)
    lab(ax, xl + 0.42, 1.0, "Z", "L", size=16, ha="left")
    shunt_box(ax, xs, TEAL)
    lab(ax, xs - 0.42, 1.0, "−jb", size=17, color=TEAL, ha="right")
    # what each side of the element sees, looking toward the load
    arrow(ax, (xs + 0.25, 2.55), (xs + 0.95, 2.55), GRAY, lw=1.6, ms=14)
    lab(ax, xs + 1.1, 2.55, "y = 1 + jb", size=16, ha="left")
    arrow(ax, (0.9, 2.55), (1.6, 2.55), GRAY, lw=1.6, ms=14)
    lab(ax, 1.75, 2.55, "y = 1", size=16, ha="left")
    dim(ax, xs, xe, -0.6, PURPLE)
    lab(ax, (xs + xe) / 2, -0.78, "d", size=18, color=PURPLE, va="top")
    ax.set_xlim(-0.4, 12.9); ax.set_ylim(-1.45, 3.05)
    save(fig, "L09-shunt-match.svg")


# ---------------------------------------------------------------------------
# The Γ plane. Only the circle of constant |Γ| is drawn, at a radius of 1, so
# the rotation is large enough to read.
def _plane(ax, r=1.42, names=True):
    ax.set_aspect("equal"); ax.axis("off")
    arrow(ax, (-r, 0), (r, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -r), (0, r), RULE, lw=1.2, ms=11, z=1)
    if names:
        ax.text(r + 0.04, 0, "Re Γ", fontsize=13, color=GRAY, ha="left", va="center")
        ax.text(0, r + 0.04, "Im Γ", fontsize=13, color=GRAY, ha="center", va="bottom")
    ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=GRAY, lw=1.3, ls=(0, (5, 3)), zorder=2))


def _pt(deg, r=1.0):
    return np.array([r * np.cos(np.radians(deg)), r * np.sin(np.radians(deg))])


def _arc(ax, a0, a1, r, color, lw=3.0, head=True, ms=18):
    """An arc from angle a0 to a1 (degrees), with an arrowhead at a1."""
    t = np.radians(np.linspace(a0, a1, 120))
    ax.plot(r * np.cos(t), r * np.sin(t), color=color, lw=lw, solid_capstyle="butt", zorder=4)
    if head:
        back = a1 + (4 if a0 > a1 else -4) / r
        arrow(ax, tuple(_pt(back, r)), tuple(_pt(a1, r)), color, lw=0, ms=ms, z=5)


def _radius(ax, deg, color=NAVY, lw=2.0):
    p = _pt(deg)
    ax.plot([0, p[0]], [0, p[1]], color=color, lw=lw, zorder=3)
    ax.plot(*p, "o", color=color, ms=8, zorder=6)


def rotation():
    """Moving toward the source turns Γ clockwise. Drawn for b > 0, where the
    matching phase θ_d is negative."""
    fig, ax = plt.subplots(figsize=(5.2, 5.0))
    _plane(ax)
    _radius(ax, TH_L)
    _radius(ax, -TH_D)
    # θ_Γ, counterclockwise from the real axis
    _arc(ax, 0, TH_L, 0.42, GRAY, lw=1.4, head=False)
    lab(ax, 0.3, 0.5, "θ", "Γ", size=16, color=GRAY)
    # θ_d, clockwise from the real axis
    _arc(ax, 0, -TH_D, 0.3, TEAL, lw=2.6, ms=14)
    lab(ax, 0.26, -0.42, "θ", "d", size=17, color=TEAL)
    # the rotation 2βd, clockwise along the circle
    _arc(ax, TH_L, -TH_D, 1.0, PURPLE, lw=3.4)
    lab(ax, 1.08, -0.42, "2βd", size=18, color=PURPLE, ha="left")
    p = _pt(TH_L)
    ax.text(p[0] - 0.06, p[1] + 0.08, "load", fontsize=15, color=NAVY, ha="right", va="bottom")
    q = _pt(-TH_D)
    ax.text(q[0] - 0.06, q[1] - 0.08, "y = 1 + jb", fontsize=15, color=NAVY, ha="center", va="top",
            fontstyle="italic")
    ax.set_xlim(-1.5, 1.95); ax.set_ylim(-1.55, 1.65)
    save(fig, "L09-rotation.svg")


def load():
    """The worked load in the Γ plane: its magnitude and its angle, in the
    colors Lesson 6 gave them."""
    fig, ax = plt.subplots(figsize=(5.0, 4.9))
    _plane(ax)
    p = _pt(TH_L)
    arrow(ax, (0, 0), tuple(p), PURPLE, lw=3.0, ms=20, z=5)
    ax.plot(*p, "o", color=NAVY, ms=8, zorder=6)
    ax.text(p[0] - 0.06, p[1] + 0.07, "Γ", fontsize=20, color=NAVY, ha="right", va="bottom",
            fontstyle="italic")
    ax.text(-0.3, 0.2, "0.281", fontsize=17, color=PURPLE, ha="right", va="center")
    _arc(ax, 0, TH_L, 0.36, TEAL, lw=2.4, head=False)
    ax.text(0.3, 0.36, "119.9°", fontsize=17, color=TEAL, ha="left", va="bottom")
    ax.set_xlim(-1.5, 1.95); ax.set_ylim(-1.55, 1.65)
    save(fig, "L09-load.svg")


def solution(k):
    """A compare panel: the rotation from the load to the matching point of
    solution k (1 or 2). The axes are the ones the frame before names."""
    fig, ax = plt.subplots(figsize=(3.8, 3.7))
    _plane(ax, r=1.3, names=False)
    _radius(ax, TH_L)
    p = _pt(TH_L)
    if k == 1:
        _radius(ax, TH_D)
        _arc(ax, TH_L, TH_D, 1.0, PURPLE, lw=4.0, head=False)
        ax.text(p[0] - 0.1, p[1] - 0.04, "119.9°", fontsize=15, color=NAVY, ha="right", va="center")
        q = _pt(TH_D)
        ax.text(q[0] + 0.1, q[1] + 0.02, "106.3°", fontsize=15, color=NAVY, ha="left", va="center")
        ax.text(-0.5, 1.12, "13.6°", fontsize=16, color=PURPLE, ha="center", va="bottom")
    else:
        _radius(ax, -TH_D)
        _arc(ax, TH_L, -TH_D, 1.0, PURPLE, lw=4.0)
        ax.text(p[0] - 0.08, p[1] + 0.02, "119.9°", fontsize=15, color=NAVY, ha="right", va="bottom")
        q = _pt(-TH_D)
        ax.text(q[0] - 0.08, q[1] - 0.04, "−106.3°", fontsize=15, color=NAVY, ha="right", va="top")
        ax.text(0.9, -0.36, "226.2°", fontsize=16, color=PURPLE, ha="right", va="center")
    ax.set_xlim(-1.5, 1.8); ax.set_ylim(-1.5, 1.6)
    save(fig, f"L09-sol{k}.svg")


# ---------------------------------------------------------------------------
def shunt_designs():
    """The two lumped designs side by side, wide. One wavelength is 10 units
    in both, so the two distances compare."""
    fig, ax = plt.subplots(figsize=(9.0, 2.7))
    ax.set_aspect("equal"); ax.axis("off")
    s = 10.0
    for x0, xe, d, val, kind, name in ((0.0, 3.4, D1, "1.86 pF", "C", "solution 1"),
                                       (7.2, 12.2, D2, "13.6 nH", "L", "solution 2")):
        terminal(ax, x0, 2); terminal(ax, x0, 0)
        line(ax, x0, xe)
        load_box(ax, xe + 0.9, xe)
        lab(ax, xe + 1.3, 1.0, "Z", "L", size=15, ha="left")
        xc = xe - d * s
        if kind == "C":
            capacitor(ax, xc, 2.0, 0.0, color=TEAL, lw=2.0)
        else:
            shunt_inductor(ax, xc, TEAL)
        lab(ax, xc - 0.45, 1.0, val, size=16, color=TEAL, ha="right", italic=False)
        dim(ax, xc, xe, -0.6, PURPLE)
        lab(ax, (xc + xe) / 2, -0.8, f"{d:.3f}λ", size=16, color=PURPLE, va="top", italic=False)
        ax.text(x0, 2.5, name, fontsize=14, color=GRAY, ha="left", va="bottom")
    ax.set_xlim(-0.4, 14.6); ax.set_ylim(-1.5, 3.1)
    save(fig, "L09-shunt-designs.svg")


# ---------------------------------------------------------------------------
def stub_panel(kind):
    """A compare panel: one stub, seen from its input."""
    col = PURPLE if kind == "short" else TEAL
    fig, ax = plt.subplots(figsize=(4.2, 2.5))
    ax.set_aspect("equal"); ax.axis("off")
    terminal(ax, 0, 2); terminal(ax, 0, 0)
    x0, x1 = 0.0, 4.2
    for y in (2.0, 0.0):
        ax.plot([x0, x1], [y, y], color=col, lw=5.0, solid_capstyle="butt")
    if kind == "short":
        ax.plot([x1, x1], [-0.06, 2.06], color=col, lw=5.0, solid_capstyle="butt")
    ax.text(x1 + 0.2, 1.0, "short" if kind == "short" else "open", fontsize=14, color=GRAY,
            ha="left", va="center")
    arrow(ax, (-1.0, 1.0), (-0.25, 1.0), GRAY, lw=1.6, ms=15)
    lab(ax, -1.15, 1.0, "y", size=18, ha="right")
    dim(ax, x0, x1, -0.6, GRAY, lw=1.4)
    lab(ax, (x0 + x1) / 2, -0.78, "ℓ", "s", size=17, color=GRAY, va="top")
    lab(ax, (x0 + x1) / 2, 1.0, "Z", "0", size=16, color=col)
    ax.set_xlim(-1.6, 5.5); ax.set_ylim(-1.5, 2.45)
    save(fig, f"L09-stub-{kind}.svg")


def stub_b():
    """Stub susceptance against length: −cot for the shorted stub, tan for
    the open one, with the four stubs of the worked example."""
    fig, ax = plt.subplots(figsize=(5.8, 4.7))
    for sp in ("top", "right", "left", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    ylim = 3.0
    ax.plot([0, 0.5], [0, 0], color=RULE, lw=1.3, zorder=1)
    for x in (0, 0.25, 0.5):
        ax.plot([x, x], [-ylim, ylim], color=RULE, lw=1.0, ls=":" if x == 0.25 else "-", zorder=1)
    x = np.linspace(0.001, 0.499, 1200)
    short = -1 / np.tan(2 * np.pi * x)
    opn = np.tan(2 * np.pi * x)
    for y, col in ((short, PURPLE), (opn, TEAL)):
        y = np.where(np.abs(y) > ylim, np.nan, y)
        ax.plot(x, y, color=col, lw=3.0, zorder=3)
    for sgn in (1, -1):
        ax.plot([0, 0.5], [sgn * B, sgn * B], color=GRAY, lw=1.2, ls=(0, (5, 3)), zorder=2)
        ax.text(0.505, sgn * B, ("+" if sgn > 0 else "−") + "0.585", fontsize=14, color=GRAY,
                ha="left", va="center")
    marks = (((1, "open"), TEAL, 1, "right", -0.01), ((1, "short"), PURPLE, 1, "right", -0.01),
             ((2, "short"), PURPLE, -1, "left", 0.01), ((2, "open"), TEAL, -1, "left", 0.01))
    for key, col, sgn, ha, dx in marks:
        ell = STUB[key]
        ax.plot(ell, sgn * B, "o", ms=10, color=col, mec="white", mew=1.2, zorder=5)
        ax.text(ell + dx, sgn * (B + 0.62), f"{ell:.3f}λ", fontsize=15, color=col, ha=ha, va="center")
    ax.text(0.185, 2.45, "open", fontsize=15, color=TEAL, ha="right", va="center")
    ax.text(0.435, 2.45, "shorted", fontsize=15, color=PURPLE, ha="right", va="center")
    for xt, t in ((0, "0"), (0.25, "λ/4"), (0.5, "λ/2")):
        ax.text(xt, -ylim - 0.18, t, fontsize=14, color=GRAY, ha="center", va="top")
    lab(ax, 0.375, -ylim - 0.62, "stub length ℓ", "s", size=15, color=GRAY, va="top", italic=False)
    lab(ax, -0.022, 0, "b", "s", size=17, color=GRAY, ha="right")
    ax.set_xlim(-0.06, 0.6); ax.set_ylim(-ylim - 1.1, ylim + 0.1)
    save(fig, "L09-stub-b.svg")


# ---------------------------------------------------------------------------
def designs():
    """The four stub designs, wide: line length to the left of the axis and
    stub length to the right, in centimeters of RG-58 at 1 GHz."""
    fig, ax = plt.subplots(figsize=(9.0, 2.75))
    ax.axis("off")
    rows = (("solution 1, open stub", D1, STUB[(1, "open")]),
            ("solution 1, shorted stub", D1, STUB[(1, "short")]),
            ("solution 2, shorted stub", D2, STUB[(2, "short")]),
            ("solution 2, open stub", D2, STUB[(2, "open")]))
    h = 0.56
    for k, (name, d, ell) in enumerate(rows):
        y = -k
        d_cm, l_cm = d * LAM_CM, ell * LAM_CM
        ax.add_patch(Rectangle((-d_cm, y - h / 2), d_cm, h, fc=PURPLE, ec="none"))
        ax.add_patch(Rectangle((0, y - h / 2), l_cm, h, fc=TEAL, ec="none"))
        ax.text(-d_cm - 0.25, y, f"{d_cm:.2f} cm", fontsize=14, color=PURPLE, ha="right", va="center")
        ax.text(l_cm + 0.25, y, f"{l_cm:.2f} cm", fontsize=14, color=TEAL, ha="left", va="center")
        ax.text(-10.6, y, name, fontsize=14, color=INK, ha="right", va="center")
    ax.plot([0, 0], [-3.5, 0.5], color=GRAY, lw=1.2)
    lab(ax, -0.3, 0.95, "line d", size=15, color=PURPLE, ha="right", italic=False)
    lab(ax, 0.3, 0.95, "stub ℓ", "s", size=15, color=TEAL, ha="left", italic=False)
    ax.set_xlim(-17.4, 11.0); ax.set_ylim(-3.55, 1.35)
    save(fig, "L09-designs.svg")


# ---------------------------------------------------------------------------
def stub_match():
    """The finished network: a shorted stub across the line at d."""
    fig, ax = plt.subplots(figsize=(6.2, 4.7))
    ax.set_aspect("equal"); ax.axis("off")
    xs, xe = 2.4, 6.2
    terminal(ax, 0, 2); terminal(ax, 0, 0)
    line(ax, 0.0, xe)
    lab(ax, 1.0, 1.0, "Z", "0", size=17, color=NAVY)
    lab(ax, 4.6, 1.0, "Z", "0", size=17, color=NAVY)
    load_box(ax, xe + 0.8, xe)
    lab(ax, xe + 1.2, 1.0, "Z", "L", size=17, ha="left")
    # The stub hangs below the line at xs, across it: its right conductor
    # joins the bottom conductor, and its left conductor reaches the top
    # conductor, hopping over the bottom one.
    xl, xr = xs - 0.3, xs + 0.3
    ax.plot([xl, xl], [2.0, 0.24], color=INK, lw=1.6)
    th = np.linspace(np.pi / 2, 3 * np.pi / 2, 30)
    ax.plot(xl + 0.24 * np.cos(th), 0.24 * np.sin(th), color=INK, lw=1.6)
    ax.plot([xl, xl], [-0.24, -0.5], color=INK, lw=1.6)
    ax.plot([xr, xr], [0.0, -0.5], color=INK, lw=1.6)
    ax.add_patch(Circle((xl, 2.0), 0.07, fc=INK, ec=INK, zorder=4))
    ax.add_patch(Circle((xr, 0.0), 0.07, fc=INK, ec=INK, zorder=4))
    for x in (xl, xr):
        ax.plot([x, x], [-0.5, -3.0], color=TEAL, lw=5.0, solid_capstyle="butt")
    ax.plot([xl - 0.05, xr + 0.05], [-3.0, -3.0], color=TEAL, lw=5.0, solid_capstyle="butt")
    dim_x = xl - 0.75
    ax.plot([dim_x, dim_x], [-0.5, -3.0], color=TEAL, lw=1.8)
    for y in (-0.5, -3.0):
        ax.plot([dim_x - 0.16, dim_x + 0.16], [y, y], color=TEAL, lw=1.8)
    lab(ax, dim_x - 0.5, -1.75, "ℓ", "s", size=19, color=TEAL)
    ax.text(xr + 0.3, -3.0, "short", fontsize=14, color=GRAY, ha="left", va="center")
    arrow(ax, (xs + 0.25, 2.55), (xs + 0.95, 2.55), GRAY, lw=1.6, ms=14)
    lab(ax, xs + 1.1, 2.55, "y = 1 + jb", size=16, ha="left")
    dim(ax, xr, xe, -0.75, PURPLE)
    lab(ax, (xr + xe) / 2, -0.95, "d", size=19, color=PURPLE, va="top")
    ax.set_xlim(-0.4, 8.2); ax.set_ylim(-3.45, 3.1)
    save(fig, "L09-stub-match.svg")


if __name__ == "__main__":
    parallel()
    shunt_match()
    rotation()
    load()
    solution(1)
    solution(2)
    shunt_designs()
    stub_panel("short")
    stub_panel("open")
    stub_b()
    designs()
    stub_match()
