#!/usr/bin/env python3
"""L13 figures: single-stub matching on the Smith chart.

    L13-stub-tuner.svg    the circuit: a line of length d from the load, then
                          a shunt stub of length ℓ, shorted or open at its end
    L13-rim.svg           the chart read as admittance: a stub stays on the
                          rim, an open stub starts at the left end (WTG 0) and
                          a shorted stub at the right end (WTG 0.25λ), and the
                          rim reads a pure susceptance
    L13-stub-length.svg   a stub's length is the clockwise turn from its start
                          to the susceptance it adds, drawn for +j1
    L13-proc-load.svg     the procedure, one chart a step: plot y_L,
    L13-proc-line.svg     turn to the g = 1 circle,
    L13-proc-stub.svg     and turn the stub around the rim
    L13-line.svg          the worked load: y_L turns 0.0189λ to 1 − j0.585,
                          and the stub's +j0.585 takes it to the center
                          (zoomed on the right of the chart)
    L13-stub-first.svg    the stub for the first solution: +j0.585 on the rim
                          reads 0.084λ, so the open stub is 0.084λ and the
                          shorted stub 0.334λ
    L13-stub-second.svg   the second solution: 0.3142λ of line to 1 + j0.585,
                          and −j0.585 on the rim reads 0.416λ, so the shorted
                          stub is 0.166λ and the open stub 0.416λ
    L13-designs.svg       the four designs, line length against stub length,
                          in wavelengths
    L13-example.svg       the example problem (reading text only): y_L for
                          25 − j50 Ω and the two crossings, with their readings

On the frames about the tuner, the line length d is purple and the stub is
teal. On the frames about the stub alone, the shorted stub is purple and the
open stub teal, as in Lessons 9 and 12. The chart's own grid stays a quiet
gray-blue.

Labels are plain Unicode (see CLAUDE.md). The base chart comes from
l10_smith_base.py, which Lessons 10 through 13 share, through the helpers of
l12_figures.py; the helpers below are this lesson's own.

    python3 scripts/graphics/l13_figures.py   ->   book/extras/viz/img/L13-*.svg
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
from l10_smith_base import chart, gamma, save  # noqa: E402
from l03_figures import lab, terminal, NAVY, BLUE, PURPLE, TEAL, GRAY, INK  # noqa: E402
from l09_figures import line, load_box, dim, arrow  # noqa: E402
from l12_figures import (base, zoom, ring, r_ring, vswr_ring, turn, slide, pt, rim_reading, wtg,  # noqa: E402
                         GRID, G_L, X, D_SH)

Y_L = -G_L                                             # the load admittance, read at −Γ
D_SH2 = (wtg(gamma(1 + 1j * X)) - wtg(Y_L)) % 0.5      # 0.3142 wavelength
SHORT, OPEN = 1 + 0j, -1 + 0j                          # where each stub starts, read as admittance


def stub_len(b, start):
    """Length, in wavelengths, of the stub that adds jb, from its start."""
    return (wtg(gamma(1j * b)) - wtg(start)) % 0.5


def x_arc(ax, x, color=BLUE, lw=1.8):
    """The arc of constant reactance (or susceptance) x, inside the rim."""
    c = Circle((1, 1 / x), 1 / abs(x), fill=False, ec=color, lw=lw, zorder=2)
    ax.add_patch(c)
    c.set_clip_path(Circle((0, 0), 1, transform=ax.transData))


def starts(ax, fs=16, sub=True, x_short=0.9):
    """The two points where a stub starts on the admittance reading."""
    pt(ax, OPEN, TEAL, ms=11)
    pt(ax, SHORT, PURPLE, ms=11)
    ax.text(-0.84, 0.045, "open", color=TEAL, fontsize=fs, ha="left", va="bottom")
    ax.text(x_short, 0.045, "short", color=PURPLE, fontsize=fs, ha="right", va="bottom")
    if sub:
        ax.text(-0.84, -0.045, "y = 0", color=TEAL, fontsize=fs - 2.5, ha="left", va="top")
        ax.text(0.9, -0.045, "y = ∞", color=PURPLE, fontsize=fs - 2.5, ha="right", va="top")
    ax.text(-1.17, 0.0, "0", color=TEAL, fontsize=fs - 1, ha="right", va="center")
    ax.text(1.17, 0.0, "0.25λ", color=PURPLE, fontsize=fs - 1, ha="left", va="center", rotation=90)


# ---------------------------------------------------------------------------
def stub_tuner():
    """The single-stub tuner: the line d in purple, the stub ℓ in teal."""
    fig, ax = plt.subplots(figsize=(6.2, 4.9))
    ax.set_aspect("equal"); ax.axis("off")
    xs, xe = 2.4, 6.2
    terminal(ax, 0, 2); terminal(ax, 0, 0)
    line(ax, 0.0, xe)
    lab(ax, 1.0, 1.0, "Z", "0", size=17, color=NAVY)
    lab(ax, 4.6, 1.0, "Z", "0", size=17, color=NAVY)
    load_box(ax, xe + 0.8, xe)
    lab(ax, xe + 1.2, 1.0, "Z", "L", size=17, ha="left")
    # The stub hangs below the line, across it: its right conductor joins the
    # bottom conductor and its left conductor hops over it to reach the top.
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
    dim_x = xl - 0.75
    ax.plot([dim_x, dim_x], [-0.5, -3.0], color=TEAL, lw=1.8)
    for y in (-0.5, -3.0):
        ax.plot([dim_x - 0.16, dim_x + 0.16], [y, y], color=TEAL, lw=1.8)
    lab(ax, dim_x - 0.4, -1.75, "ℓ", size=21, color=TEAL)
    ax.text(xs, -3.25, "short or open", fontsize=14, color=GRAY, ha="center", va="top")
    arrow(ax, (xs + 0.25, 2.55), (xs + 0.95, 2.55), GRAY, lw=1.6, ms=14)
    lab(ax, xs + 1.1, 2.55, "y = 1 ± jb", size=16, ha="left")
    dim(ax, xr, xe, -0.75, PURPLE)
    lab(ax, (xr + xe) / 2, -0.95, "d", size=20, color=PURPLE, va="top")
    ax.set_xlim(-0.4, 8.2); ax.set_ylim(-3.75, 3.1)
    save(fig, "L13-stub-tuner.svg")


def rim():
    """A stub stays on the rim, which reads a pure susceptance."""
    fig, ax = rim_base()
    ring(ax, (0, 0), 1.0, NAVY, lw=2.4)
    for b in (0.5, 1, 2):
        for s in (1, -1):
            g = gamma(1j * s * b)
            ax.text(0.87 * g.real, 0.87 * g.imag, f"{s * b:+g}".replace("-", "−"),
                    fontsize=13, color=GRAY, ha="center", va="center")
    for start, color in ((SHORT, PURPLE), (OPEN, TEAL)):
        th = np.angle(start) - np.linspace(0.1, 0.62, 80)
        p = 1.09 * np.exp(1j * th)
        ax.plot(p.real, p.imag, color=color, lw=4.2, solid_capstyle="butt", zorder=3)
        arrow(ax, (p[-8].real, p[-8].imag), (p[-1].real + (p[-1] - p[-8]).real * 0.3,
                                             p[-1].imag + (p[-1] - p[-8]).imag * 0.3), color, lw=0, ms=19)
    starts(ax)
    ax.text(0, 0.6, "b > 0", color=NAVY, fontsize=17, ha="center", va="center")
    ax.text(0, -0.6, "b < 0", color=NAVY, fontsize=17, ha="center", va="center")
    save(fig, "L13-rim.svg")


def rim_base(top=1.14):
    """A whole chart with room outside the rim for the stub arcs and the two
    scale readings, and no more, so the chart itself renders large."""
    fig, ax = base(lim=1.36, vals=())
    ax.set_xlim(-1.3, 1.32); ax.set_ylim(-1.14, top)
    return fig, ax


def stub_arcs(ax, b, r_short=1.09, r_open=0.9):
    """The clockwise turn each kind of stub makes to reach jb on the rim."""
    for start, color, rad in ((SHORT, PURPLE, r_short), (OPEN, TEAL, r_open)):
        turn(ax, start, stub_len(b, start), color, lw=4.2, radius=rad, ms=19)


def stub_length():
    """Stub length as a turn around the rim, for a susceptance of +j1."""
    fig, ax = rim_base(top=1.2)
    ring(ax, (0, 0), 1.0, NAVY, lw=2.2)
    stub_arcs(ax, 1.0)
    starts(ax, sub=False)
    pt(ax, 1j, NAVY, "+j1", dx=0.1, dy=-0.2, ha="left", fs=16, ms=10)
    ax.text(0.1, 1.05, "0.125λ", color=NAVY, fontsize=15, ha="left", va="bottom")
    ax.text(-0.55, 0.46, "0.125λ", color=TEAL, fontsize=15, ha="left", va="center")
    ax.text(0.86, -0.86, "0.375λ", color=PURPLE, fontsize=15, ha="left", va="top")
    save(fig, "L13-stub-length.svg")


def procedure():
    """The procedure as three charts, one a panel, for a general load with
    |Γ| = 0.5."""
    m = 0.5
    gy = m * np.exp(1j * np.radians(105))            # y_L, opposite z_L
    phi = np.arccos(m)
    b = 2 * m / np.sqrt(1 - m * m)
    d = (np.radians(105) - phi) / (4 * np.pi)

    # 1: the load admittance and its VSWR circle
    fig, ax = base(5.6, lim=1.03, vals=())
    vswr_ring(ax, m)
    ax.plot([-gy.real, gy.real], [-gy.imag, gy.imag], color=GRAY, lw=1.1, ls=(0, (2, 3)), zorder=2)
    pt(ax, -gy, GRAY, ms=8)
    lab(ax, -gy.real + 0.15, -gy.imag - 0.05, "z", "L", size=25, color=GRAY)
    pt(ax, gy, NAVY, ms=10)
    lab(ax, gy.real - 0.16, gy.imag + 0.06, "y", "L", size=25, color=NAVY)
    save(fig, "L13-proc-load.svg")

    # 2: the line turns it to the g = 1 circle
    fig, ax = base(5.6, lim=1.03, vals=())
    r_ring(ax, 1, BLUE, lw=1.8)
    vswr_ring(ax, m, color=GRAY, lw=1.1)
    gi = turn(ax, gy, d, lw=4.6)
    pt(ax, gy, NAVY, ms=8)
    pt(ax, gi, NAVY, "1 + jb", dx=0.1, dy=-0.1, fs=23, ms=10)
    pt(ax, m * np.exp(-1j * phi), NAVY, "1 − jb", dx=0.1, dy=0.1, fs=23, ms=9, hollow=True)
    ax.text(-0.02, 0.6, "d", color=PURPLE, fontsize=29, ha="center", va="bottom", fontstyle="italic")
    save(fig, "L13-proc-line.svg")

    # 3: the stub turns around the rim to the opposite susceptance
    fig, ax = base(5.6, lim=1.06, vals=())
    ring(ax, (0, 0), 1.0, NAVY, lw=2.0)
    turn(ax, SHORT, stub_len(-b, SHORT), TEAL, lw=4.6, radius=0.9)
    pt(ax, SHORT, NAVY, "short", dx=-0.16, dy=0.09, ha="right", fs=22, ms=10)
    pt(ax, OPEN, NAVY, "open", dx=0.07, dy=0.09, fs=22, ms=10, hollow=True)
    pt(ax, gamma(-1j * b), NAVY, "−jb", dx=-0.13, dy=0.15, ha="right", fs=23, ms=10)
    ax.text(0.5, -0.5, "ℓ", color=TEAL, fontsize=30, ha="center", va="center", fontstyle="italic")
    save(fig, "L13-proc-stub.svg")


def line_move():
    """The line of the first solution, on the admittance reading (zoomed)."""
    fig, ax = base(vals=(2, 5))
    r_ring(ax, 1)
    vswr_ring(ax, abs(G_L))
    ax.plot([G_L.real, Y_L.real], [G_L.imag, Y_L.imag], color=GRAY, lw=1.1, ls=(0, (2, 3)), zorder=2)
    gi = turn(ax, Y_L, D_SH, lw=4.6, ms=15)
    slide(ax, 1, -X, 0.0)
    pt(ax, G_L, GRAY, ms=7)
    lab(ax, G_L.real - 0.11, G_L.imag + 0.03, "z", "L", size=17, color=GRAY)
    pt(ax, Y_L, NAVY, ms=7)
    lab(ax, Y_L.real + 0.09, Y_L.imag + 0.04, "y", "L", size=17, color=NAVY)
    pt(ax, gi, NAVY, "1 − j0.585", dx=0.0, dy=-0.1, ha="right", fs=15, ms=7)
    pt(ax, gamma(1 + 1j * X), NAVY, "1 + j0.585", dx=0.1, dy=0.07, fs=15, ms=8, hollow=True)
    pt(ax, 0j, TEAL, ms=10)
    ax.text(-0.06, -0.13, "stub", color=TEAL, fontsize=17, ha="right", va="center")
    ax.annotate("d", xy=(0.118, -0.262), xytext=(0.25, -0.5), color=PURPLE, fontsize=20, fontstyle="italic",
                ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=PURPLE, lw=1.3, shrinkA=7, shrinkB=3))
    ax.text(0.5, 0.52, "g = 1", color=BLUE, fontsize=14, ha="center", va="bottom")
    zoom(ax)
    save(fig, "L13-line.svg")


def stub_first():
    """The stub of the first solution: +j0.585 on the rim."""
    fig, ax = rim_base()
    ring(ax, (0, 0), 1.0, NAVY, lw=2.2)
    x_arc(ax, X)
    stub_arcs(ax, X)
    starts(ax, sub=False)
    target = gamma(1j * X)
    pt(ax, target, NAVY, "+j0.585", dx=0.13, dy=-0.11, ha="left", fs=15, ms=10)
    ax.text(1.2 * target.real - 0.02, 1.2 * target.imag, "0.084λ", color=NAVY, fontsize=15, ha="right", va="bottom")
    ax.text(-0.66, 0.36, "0.084λ", color=TEAL, fontsize=15, ha="left", va="center")
    ax.text(0.86, -0.86, "0.334λ", color=PURPLE, fontsize=15, ha="left", va="top")
    save(fig, "L13-stub-first.svg")


def stub_second():
    """The second solution: more line, and a stub of −j0.585."""
    fig, ax = rim_base()
    ring(ax, (0, 0), 1.0, NAVY, lw=2.2)
    r_ring(ax, 1, BLUE, lw=1.6)
    vswr_ring(ax, abs(G_L))
    up = turn(ax, Y_L, D_SH2, NAVY, lw=3.6, ms=16)
    pt(ax, Y_L, NAVY, ms=8)
    lab(ax, Y_L.real + 0.1, Y_L.imag - 0.07, "y", "L", size=16, color=NAVY)
    pt(ax, up, NAVY, "1 + j0.585", dx=0.07, dy=0.1, fs=14, ms=8)
    ax.text(-0.3, -0.06, "0.3142λ", color=NAVY, fontsize=14, ha="right", va="top")
    x_arc(ax, -X)
    stub_arcs(ax, -X)
    starts(ax, sub=False, x_short=0.82)
    target = gamma(-1j * X)
    pt(ax, target, NAVY, ms=10)
    ax.text(-0.76, -0.76, "−j0.585", color=NAVY, fontsize=15, ha="right", va="center")
    ax.text(-0.68, -0.93, "0.416λ", color=NAVY, fontsize=15, ha="right", va="center")
    ax.text(0.86, -0.86, "0.166λ", color=PURPLE, fontsize=15, ha="left", va="top")
    ax.text(0.0, 0.8, "0.416λ", color=TEAL, fontsize=15, ha="center", va="top")
    save(fig, "L13-stub-second.svg")


def designs():
    """The four designs, wide: line length to the left of the axis and stub
    length to the right, in wavelengths."""
    fig, ax = plt.subplots(figsize=(9.0, 2.75))
    ax.axis("off")
    rows = (("solution 1, open stub", D_SH, stub_len(X, OPEN)),
            ("solution 1, shorted stub", D_SH, stub_len(X, SHORT)),
            ("solution 2, shorted stub", D_SH2, stub_len(-X, SHORT)),
            ("solution 2, open stub", D_SH2, stub_len(-X, OPEN)))
    h = 0.56
    for k, (name, d, ell) in enumerate(rows):
        y = -k
        ax.add_patch(Rectangle((-d, y - h / 2), d, h, fc=PURPLE, ec="none"))
        ax.add_patch(Rectangle((0, y - h / 2), ell, h, fc=TEAL, ec="none"))
        ax.text(-d - 0.012, y, f"{d:.4f}λ", fontsize=14, color=PURPLE, ha="right", va="center")
        ax.text(ell + 0.012, y, f"{ell:.3f}λ", fontsize=14, color=TEAL, ha="left", va="center")
        ax.text(-0.53, y, name, fontsize=14, color=INK, ha="right", va="center")
    ax.plot([0, 0], [-3.5, 0.5], color=GRAY, lw=1.2)
    lab(ax, -0.015, 0.95, "line d", size=15, color=PURPLE, ha="right", italic=False)
    lab(ax, 0.015, 0.95, "stub ℓ", size=15, color=TEAL, ha="left", italic=False)
    ax.set_xlim(-0.87, 0.55); ax.set_ylim(-3.55, 1.35)
    save(fig, "L13-designs.svg")


def example():
    """The example problem's load, 25 − j50 Ω on 50 Ω, read as admittance."""
    gz = gamma((25 - 50j) / 50)
    gy = -gz
    m = abs(gz)
    b = 2 * m / np.sqrt(1 - m * m)
    up, lo = gamma(1 + 1j * b), gamma(1 - 1j * b)
    fig, ax = base(lim=1.3, vals=(0.2, 5))
    r_ring(ax, 1)
    vswr_ring(ax, m)
    ax.plot([gz.real, gy.real], [gz.imag, gy.imag], color=GRAY, lw=1.1, ls=(0, (2, 3)), zorder=2)
    rim_reading(ax, gy, "0.115λ", color=NAVY, fs=13.5)
    rim_reading(ax, up, "0.178λ", color=PURPLE, fs=13.5)
    rim_reading(ax, lo, "0.322λ", color=PURPLE, fs=13.5)
    pt(ax, gz, GRAY, ms=7)
    lab(ax, gz.real - 0.11, gz.imag - 0.04, "z", "L", size=16, color=GRAY)
    pt(ax, gy, NAVY, ms=8)
    lab(ax, gy.real - 0.16, gy.imag + 0.07, "y", "L", size=16, color=NAVY)
    pt(ax, up, PURPLE, "1 + j1.58", dx=0.09, dy=0.07, fs=14)
    pt(ax, lo, PURPLE, "1 − j1.58", dx=0.09, dy=-0.07, fs=14)
    ax.text(-1.03, 0.0, "0", color=GRAY, fontsize=12.5, ha="right", va="center")
    ax.text(1.03, 0.0, "0.25λ", color=GRAY, fontsize=12.5, ha="left", va="center")
    save(fig, "L13-example.svg")


if __name__ == "__main__":
    stub_tuner()
    rim()
    stub_length()
    procedure()
    line_move()
    stub_first()
    stub_second()
    designs()
    example()
