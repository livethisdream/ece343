#!/usr/bin/env python3
"""L12 figures: matching on the Smith chart with a length of line and one
capacitor or inductor.

    L12-move-line.svg       a length of line turns the load around its VSWR
                            circle, as far as the r = 1 circle
    L12-move-element.svg    a reactive element slides the point along the
                            r = 1 circle to the center
    L12-series-moves.svg    a series reactance moves z along its constant-r
                            circle: an inductor up, a capacitor down
    L12-shunt-moves.svg     a shunt susceptance moves y, read opposite z,
                            along its constant-g circle: a capacitor up, an
                            inductor down
    L12-crossings.svg       the VSWR circle crosses the r = 1 circle at the
                            angles ±φ, with cos φ = |Γ|
    L12-example-load.svg    the worked load 0.678 + j0.358, its VSWR circle,
                            and the two crossings, with their readings on
                            the wavelengths-toward-generator scale
    L12-series-both.svg     the two series matches: 0.0642 wavelength of
                            line to 1 + j0.585 and a series capacitor, or
                            0.2689 wavelength to 1 − j0.585 and a series
                            inductor (zoomed on the right of the chart)
    L12-shunt-match.svg     the shunt match: y_L opposite the load, 0.0189
                            wavelength of line to 1 − j0.585, then a shunt
                            capacitor; the other crossing is marked (zoomed)
    L12-stub-starts.svg     the chart read as admittance: an open stub
                            starts at the left end of the real axis and a
                            shorted stub at the right end, and each turns
                            clockwise around the rim to +j0.585

The move a length of line makes is purple and the move an element makes is
teal, as in the steps beside each chart. On L12-series-moves and
L12-shunt-moves the two colors tell the two elements apart, and on
L12-stub-starts the shorted stub (purple) from the open one (teal), as in
Lesson 9. The chart's own grid stays a quiet gray-blue, and the circle a
frame aims for is blue.

Labels are plain Unicode (see CLAUDE.md). The base chart comes from
l10_smith_base.py, which Lessons 10 through 13 share; the helpers here are
this lesson's own.

    python3 scripts/graphics/l12_figures.py   ->   book/extras/viz/img/L12-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l10_smith_base import chart, gamma, save  # noqa: E402
from l03_figures import lab, NAVY, BLUE, PURPLE, TEAL, GRAY, INK  # noqa: E402

# The worked load of Lessons 8, 9, and 12: 33.9 + j17.9 ohms on a 50 ohm line.
Z_L = (33.9 + 17.9j) / 50
G_L = gamma(Z_L)                                       # 0.281 at 119.9 degrees
X = 2 * abs(G_L) / np.sqrt(1 - abs(G_L) ** 2)          # 0.585
PHI = np.arccos(abs(G_L))                              # 73.7 degrees


def wtg(g):
    """Reading of the point g on the wavelengths-toward-generator scale."""
    return ((np.pi - np.angle(g)) / (4 * np.pi)) % 0.5


GRID = "#b7c6d6"      # the chart's own grid: quiet on the light page and on the dark one

D1 = (wtg(gamma(1 + 1j * X)) - wtg(G_L)) % 0.5         # 0.0642 wavelength
D2 = (wtg(gamma(1 - 1j * X)) - wtg(G_L)) % 0.5         # 0.2689
D_SH = (wtg(gamma(1 - 1j * X)) - wtg(-G_L)) % 0.5      # 0.0189


def base(size=6.2, lim=1.1, vals=(0.2, 0.5, 1, 2, 5)):
    """One large chart with some of the grid values along the real axis."""
    fig, ax = plt.subplots(figsize=(size, size))
    chart(ax, labels=False, r_color=GRID, x_color=GRID)
    for r in vals:
        ax.text((r - 1) / (r + 1) + 0.012, -0.022, f"{r:g}", fontsize=10.5, color=GRAY, ha="left", va="top")
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
    return fig, ax


def zoom(ax):
    """Show the right two thirds of the chart, where a small VSWR circle and
    the r = 1 circle sit, so the construction is large enough to trace."""
    ax.set_xlim(-0.62, 1.04); ax.set_ylim(-0.83, 0.83)


def ring(ax, center, radius, color, lw=2.0, ls="-", z=2):
    ax.add_patch(Circle(center, radius, fill=False, ec=color, lw=lw, ls=ls, zorder=z))


def r_ring(ax, r, color=BLUE, lw=2.0):
    """The circle of constant r (or constant g, on the admittance reading)."""
    ring(ax, (r / (1 + r), 0), 1 / (1 + r), color, lw)


def vswr_ring(ax, mag, color=NAVY, lw=1.5):
    ring(ax, (0, 0), mag, color, lw, ls=(0, (5, 4)))


def head(ax, p0, p1, color, ms=20):
    ax.add_patch(FancyArrowPatch((p0.real, p0.imag), (p1.real, p1.imag), arrowstyle="-|>",
                                 mutation_scale=ms, color=color, lw=0, shrinkA=0, shrinkB=0, zorder=4))


def turn(ax, g0, d, color=PURPLE, lw=4.0, radius=None, ms=20):
    """The clockwise turn a line of d wavelengths makes, starting at g0."""
    th = np.angle(g0) - 4 * np.pi * np.linspace(0, d, 240)
    m = abs(g0) if radius is None else radius
    p = m * np.exp(1j * th)
    ax.plot(p.real, p.imag, color=color, lw=lw, solid_capstyle="butt", zorder=3)
    head(ax, p[-10], p[-1] + (p[-1] - p[-10]) * 0.2, color, ms)
    return abs(g0) * np.exp(1j * th[-1])


def slide(ax, r, x0, x1, color=TEAL, lw=4.0, ms=20):
    """The move a reactance makes along the constant-r circle, from x0 to x1."""
    g = gamma(r + 1j * np.linspace(x0, x1, 240))
    ax.plot(g.real, g.imag, color=color, lw=lw, solid_capstyle="butt", zorder=3)
    head(ax, g[-12], g[-1], color, ms)


def pt(ax, g, color, label=None, dx=0.05, dy=0.05, ha="left", va="center", fs=14.5, ms=9, hollow=False,
       weight="normal"):
    ax.plot(g.real, g.imag, "o", ms=ms, zorder=6, mfc="none" if hollow else color, mec=color, mew=2.0)
    if label:
        ax.text(g.real + dx, g.imag + dy, label, color=color, fontsize=fs, ha=ha, va=va, zorder=7,
                fontweight=weight)


def rim_reading(ax, g, label, color=GRAY, r_text=1.07, fs=12.5, r0=None):
    """A ray from the point g out to the rim, with the reading of the
    wavelengths-toward-generator scale where it lands."""
    u = g / abs(g)
    a = abs(g) if r0 is None else r0
    ax.plot([a * u.real, u.real], [a * u.imag, u.imag], color=color, lw=1.1, ls=(0, (2, 3)), zorder=2)
    ha = "center" if abs(u.real) < 0.35 else ("left" if u.real > 0 else "right")
    va = "center" if abs(u.imag) < 0.35 else ("bottom" if u.imag > 0 else "top")
    ax.text(r_text * u.real, r_text * u.imag, label, color=color, fontsize=fs, ha=ha, va=va)


# ---------------------------------------------------------------------------
def two_moves():
    """The two moves of a match, one a panel. The load here is a general one,
    with |Γ| = 0.5, so the two moves are easy to tell apart."""
    g0 = 0.5 * np.exp(1j * np.radians(150))
    phi = np.arccos(0.5)
    x = 2 * 0.5 / np.sqrt(1 - 0.25)
    d = (np.radians(150) - phi) / (4 * np.pi)

    fig, ax = base(5.6, lim=1.03, vals=(0.2, 2, 5))
    r_ring(ax, 1, BLUE, lw=1.8)
    vswr_ring(ax, 0.5)
    gi = turn(ax, g0, d, lw=4.6)
    pt(ax, g0, NAVY, "load", dx=-0.06, dy=0.05, ha="right", fs=17)
    pt(ax, gi, PURPLE, ms=10)
    ax.text(-0.04, 0.6, "line", color=PURPLE, fontsize=18, ha="center", va="bottom")
    pt(ax, 0j, GRAY, ms=7)
    save(fig, "L12-move-line.svg")

    fig, ax = base(5.6, lim=1.03, vals=(0.2, 2, 5))
    r_ring(ax, 1, BLUE, lw=1.8)
    vswr_ring(ax, 0.5, color=GRAY, lw=1.1)
    slide(ax, 1, x, 0.0, lw=4.6)
    pt(ax, g0, GRAY, ms=7)
    pt(ax, gi, PURPLE, ms=10)
    pt(ax, 0j, TEAL, "match", dx=-0.07, dy=-0.13, ha="right", fs=17, ms=10)
    ax.text(0.13, 0.2, "element", color=TEAL, fontsize=18, ha="left", va="center")
    save(fig, "L12-move-element.svg")


def element_moves():
    """A series element moves z along constant r; a shunt element moves y,
    which sits opposite z, along constant g."""
    z0 = 0.5 + 0.3j

    fig, ax = base()
    r_ring(ax, 0.5)
    slide(ax, 0.5, 0.3, 1.5, PURPLE)
    slide(ax, 0.5, 0.3, -1.0, TEAL)
    pt(ax, gamma(z0), NAVY, "z", dx=-0.06, dy=0.0, ha="right", fs=17)
    p = gamma(0.5 + 1.0j)
    ax.text(p.real - 0.07, p.imag + 0.07, "series L", color=PURPLE, fontsize=16, ha="right")
    p = gamma(0.5 - 0.55j)
    ax.text(p.real - 0.07, p.imag - 0.09, "series C", color=TEAL, fontsize=16, ha="right")
    ax.text(0.36, 0.035, "r = 0.5", color=BLUE, fontsize=14, ha="left", va="bottom")
    save(fig, "L12-series-moves.svg")

    fig, ax = base()
    r_ring(ax, 0.5)
    gz = -gamma(z0)                      # the impedance whose admittance is y
    gy = gamma(z0)
    ax.plot([gz.real, gy.real], [gz.imag, gy.imag], color=GRAY, lw=1.1, ls=(0, (2, 3)), zorder=2)
    slide(ax, 0.5, 0.3, 1.5, PURPLE)
    slide(ax, 0.5, 0.3, -1.0, TEAL)
    pt(ax, gz, GRAY, "z", dx=0.06, dy=-0.02, fs=17, ms=8)
    pt(ax, gy, NAVY, "y", dx=-0.06, dy=0.0, ha="right", fs=17)
    p = gamma(0.5 + 1.0j)
    ax.text(p.real - 0.07, p.imag + 0.07, "shunt C", color=PURPLE, fontsize=16, ha="right")
    p = gamma(0.5 - 0.55j)
    ax.text(p.real - 0.07, p.imag - 0.09, "shunt L", color=TEAL, fontsize=16, ha="right")
    ax.text(0.36, 0.035, "g = 0.5", color=BLUE, fontsize=14, ha="left", va="bottom")
    save(fig, "L12-shunt-moves.svg")


def crossings():
    """Where a VSWR circle meets the r = 1 circle. Drawn for |Γ| = 0.6."""
    m = 0.6
    phi = np.arccos(m)
    up, lo = m * np.exp(1j * phi), m * np.exp(-1j * phi)
    fig, ax = base(vals=(0.5, 2, 5))
    r_ring(ax, 1)
    vswr_ring(ax, m)
    # the ray to the upper crossing and its projection onto the real axis
    ax.plot([0, up.real], [0, up.imag], color=NAVY, lw=1.8, zorder=3)
    ax.plot([up.real, up.real], [0, up.imag], color=GRAY, lw=1.2, ls=(0, (2, 3)), zorder=2)
    ax.plot([0, up.real], [0, 0], color=NAVY, lw=2.6, zorder=3)
    th = np.linspace(0, phi, 60)
    ax.plot(0.2 * np.cos(th), 0.2 * np.sin(th), color=PURPLE, lw=2.6, zorder=4)
    ax.text(0.25 * np.cos(phi / 2), 0.25 * np.sin(phi / 2), "φ", color=PURPLE, fontsize=18,
            ha="left", va="center", fontstyle="italic")
    ax.text(0.085, 0.33, "|Γ|", color=NAVY, fontsize=15, ha="right", va="center")
    ax.text(up.real / 2, -0.035, "|Γ|²", color=NAVY, fontsize=15, ha="center", va="top")
    pt(ax, up, NAVY, "1 + jx", dx=0.05, dy=0.07, fs=16)
    pt(ax, lo, NAVY, "1 − jx", dx=0.05, dy=-0.07, fs=16)
    ax.text(0.62, -0.2, "r = 1", color=BLUE, fontsize=14, ha="center", va="center")
    save(fig, "L12-crossings.svg")


def example_load():
    """The worked load, its VSWR circle, and the two crossings of r = 1."""
    fig, ax = base(lim=1.2, vals=(0.2, 2, 5))
    r_ring(ax, 1)
    vswr_ring(ax, abs(G_L))
    up, lo = gamma(1 + 1j * X), gamma(1 - 1j * X)
    rim_reading(ax, G_L, "0.0834λ", color=PURPLE, fs=13.5)
    rim_reading(ax, up, "0.1476λ", color=TEAL, fs=13.5)
    rim_reading(ax, lo, "0.3524λ", color=TEAL, fs=13.5)
    pt(ax, G_L, PURPLE, "load", dx=-0.07, dy=-0.02, ha="right", fs=15)
    pt(ax, up, TEAL, "1 + j0.585", dx=0.12, dy=0.06, fs=14)
    pt(ax, lo, TEAL, "1 − j0.585", dx=0.12, dy=-0.06, fs=14)
    ax.text(-1.03, 0.0, "0", color=GRAY, fontsize=12.5, ha="right", va="center")
    ax.text(1.03, 0.0, "0.25λ", color=GRAY, fontsize=12.5, ha="left", va="center")
    save(fig, "L12-example-load.svg")


def series_solutions():
    """Both series matches on one chart: the line turns the load to the
    upper crossing, or on to the lower one, and the element slides each to
    the center."""
    fig, ax = base(vals=(5,))
    r_ring(ax, 1)
    vswr_ring(ax, abs(G_L))
    up = turn(ax, G_L, D1, lw=4.6)
    th = np.angle(G_L) - 4 * np.pi * np.linspace(D1, D2, 240)
    p = abs(G_L) * np.exp(1j * th)
    ax.plot(p.real, p.imag, color=PURPLE, lw=2.6, solid_capstyle="butt", zorder=3)
    head(ax, p[-10], p[-1] + (p[-1] - p[-10]) * 0.2, PURPLE, 18)
    lo = p[-1]
    slide(ax, 1, X, 0.0, lw=4.6)
    slide(ax, 1, -X, 0.0, lw=2.6, ms=18)
    pt(ax, G_L, NAVY, "load", dx=-0.05, dy=0.0, ha="right", fs=17)
    pt(ax, up, NAVY, "1 + j0.585", dx=0.09, dy=0.07, fs=16)
    pt(ax, lo, NAVY, "1 − j0.585", dx=0.09, dy=-0.07, fs=16)
    pt(ax, 0j, TEAL, ms=10)
    ax.text(0.11, 0.12, "C", color=TEAL, fontsize=20, ha="center", va="center", fontstyle="italic")
    ax.text(0.11, -0.13, "L", color=TEAL, fontsize=20, ha="center", va="center", fontstyle="italic")
    ax.text(-0.04, 0.37, "0.0642λ", color=PURPLE, fontsize=15, ha="right", va="center")
    ax.text(0.31, -0.09, "0.2689λ", color=PURPLE, fontsize=15, ha="left", va="center")
    ax.text(0.5, 0.52, "r = 1", color=BLUE, fontsize=14, ha="center", va="bottom")
    zoom(ax)
    save(fig, "L12-series-both.svg")


def shunt_match():
    """The shunt match on the admittance reading of the chart."""
    fig, ax = base(vals=(2, 5))
    gy = -G_L
    r_ring(ax, 1)
    vswr_ring(ax, abs(G_L))
    ax.plot([G_L.real, gy.real], [G_L.imag, gy.imag], color=GRAY, lw=1.1, ls=(0, (2, 3)), zorder=2)
    gi = turn(ax, gy, D_SH, lw=4.6, ms=15)
    slide(ax, 1, -X, 0.0)
    pt(ax, G_L, GRAY, ms=7)
    lab(ax, G_L.real - 0.11, G_L.imag + 0.03, "z", "L", size=17, color=GRAY)
    pt(ax, gy, NAVY, ms=7)
    lab(ax, gy.real + 0.09, gy.imag + 0.04, "y", "L", size=17, color=NAVY)
    pt(ax, gi, NAVY, "1 − j0.585", dx=0.0, dy=-0.1, ha="right", fs=15, ms=7)
    pt(ax, gamma(1 + 1j * X), NAVY, "1 + j0.585", dx=0.1, dy=0.07, fs=15, ms=8, hollow=True)
    pt(ax, 0j, TEAL, ms=10)
    ax.text(-0.07, -0.13, "C", color=TEAL, fontsize=20, ha="center", va="center", fontstyle="italic")
    ax.annotate("d", xy=(0.118, -0.262), xytext=(0.25, -0.5), color=PURPLE, fontsize=20, fontstyle="italic",
                ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=PURPLE, lw=1.3, shrinkA=7, shrinkB=3))
    ax.text(0.5, 0.52, "g = 1", color=BLUE, fontsize=14, ha="center", va="bottom")
    zoom(ax)
    save(fig, "L12-shunt-match.svg")


def stub_starts():
    """Where a stub starts on the chart read as admittance, and the turn each
    kind makes to reach a susceptance of +j0.585."""
    fig, ax = base(lim=1.36, vals=(0.5, 1, 2))
    ring(ax, (0, 0), 1.0, NAVY, lw=2.2)
    target = gamma(1j * X)               # +j0.585 on the rim
    for start, color, rad in ((1 + 0j, PURPLE, 1.09), (-1 + 0j, TEAL, 0.9)):
        d = (wtg(target) - wtg(start)) % 0.5
        turn(ax, start, d, color, lw=4.2, radius=rad, ms=19)
    pt(ax, -1 + 0j, TEAL, ms=11)
    pt(ax, 1 + 0j, PURPLE, ms=11)
    pt(ax, target, NAVY, "+j0.585", dx=-0.11, dy=0.16, ha="center", fs=15, ms=10)
    ax.text(-0.84, 0.045, "open", color=TEAL, fontsize=16, ha="left", va="bottom")
    ax.text(-0.84, -0.045, "y = 0", color=TEAL, fontsize=13.5, ha="left", va="top")
    ax.text(0.9, 0.045, "short", color=PURPLE, fontsize=16, ha="right", va="bottom")
    ax.text(0.9, -0.045, "y = ∞", color=PURPLE, fontsize=13.5, ha="right", va="top")
    ax.text(-1.17, 0.0, "0", color=TEAL, fontsize=15, ha="right", va="center")
    ax.text(1.17, 0.0, "0.25λ", color=PURPLE, fontsize=15, ha="left", va="center", rotation=90)
    ax.text(-0.52, 0.5, "0.084λ", color=TEAL, fontsize=15, ha="left", va="center")
    ax.text(0.2, -1.2, "0.334λ", color=PURPLE, fontsize=15, ha="center", va="top")
    save(fig, "L12-stub-starts.svg")


if __name__ == "__main__":
    two_moves()
    element_moves()
    crossings()
    example_load()
    series_solutions()
    shunt_match()
    stub_starts()
