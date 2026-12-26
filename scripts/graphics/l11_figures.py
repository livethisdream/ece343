#!/usr/bin/env python3
"""L11 figures: moving along the line on the Smith chart.

Each figure is one large chart with one construction on it, so there is room
to trace over it with the pen. The worked load is z_L = 1.5 + j1.2
(75 + j60 ohms on a 50 ohm line), Gamma_L = 0.469 at 41.7 degrees.

    L11-turn.svg          moving a distance d turns Gamma clockwise by
                          2 beta d (purple) on the circle of constant
                          |Gamma_L| (teal)
    L11-wtg.svg           the wavelengths-toward-generator scale on the rim:
                          the load's angle (teal) and its reading, 0.192
                          wavelength (purple)
    L11-zin.svg           the worked example: 0.1 wavelength of line (purple)
                          from the load to the input point (teal)
    L11-quarter.svg       a quarter wavelength is half a turn: z_L to 1/z_L
    L11-half.svg          half a wavelength is a full turn: back to z_L
    L11-admittance.svg    z_L (purple) and y_L (teal), opposite through the
                          center
    L11-ends-z.svg        read as impedance: the short (purple) at the left
                          edge and the open (teal) at the right edge
    L11-ends-y.svg        read as admittance: the two trade places
    L11-extremes.svg      the voltage maximum (purple) and minimum (teal),
                          where the VSWR circle crosses the real axis
    L11-unknown-load.svg  the example problem: VSWR = 3, and 0.1 wavelength
                          from the voltage minimum toward the load

The chart's own grid is the quiet gray-blue of l10_smith_base.py. On every
figure the quantity being moved or read is purple and the second one is teal,
as in the steps beside it. On the two L11-ends figures the colors tell the
short (purple) from the open (teal), as Lesson 9 colors the two stubs.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l11_figures.py   ->   book/extras/viz/img/L11-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l10_smith_base import chart, gamma  # noqa: E402
from l03_figures import lab, save, NAVY, PURPLE, TEAL, GRAY, INK  # noqa: E402

RIM = "#8fa5bb"       # the rim scale's ticks

Z_L = 1.5 + 1.2j
G_L = gamma(Z_L)                                   # 0.469 at 41.7 degrees
WTG_L = (180 - np.degrees(np.angle(G_L))) / 720    # 0.192 wavelength


def wtg_angle(w):
    """The angle of Gamma, in radians, at the reading w on the WTG scale."""
    return np.pi - 4 * np.pi * w


def pol(mag, ang):
    return mag * np.exp(1j * ang)


def base(lim=1.14, rim=False, numbers=True, size=6.2, xlim=None):
    """One chart on a square canvas. `rim` adds the WTG scale outside the
    unit circle; `numbers` labels the r circles along the real axis."""
    xlim = xlim or lim
    fig, ax = plt.subplots(figsize=(size * xlim / lim, size))
    chart(ax, labels=False)
    ax.set_xlim(-xlim, xlim); ax.set_ylim(-lim, lim)
    if numbers:
        for r in (0.2, 0.5, 1, 2, 5):
            ax.text((r - 1) / (r + 1) + 0.012, -0.03, f"{r:g}", fontsize=10.5, color=GRAY,
                    ha="left", va="top")
    if rim:
        for k in range(20):
            a = wtg_angle(k * 0.025)
            r1 = 1.05 if k % 5 == 0 else 1.028
            ax.plot([np.cos(a), r1 * np.cos(a)], [np.sin(a), r1 * np.sin(a)], color=RIM, lw=1.1)
        for w, txt, ha, va in ((0, "0", "right", "center"), (0.125, "0.125λ", "center", "bottom"),
                               (0.25, "0.25λ", "left", "center"), (0.375, "0.375λ", "center", "top")):
            a = wtg_angle(w)
            ax.text(1.07 * np.cos(a), 1.07 * np.sin(a), txt, fontsize=12, color=GRAY, ha=ha, va=va)
    return fig, ax


def circle(ax, mag, color=GRAY, lw=1.6, ls=(0, (5, 4))):
    ax.add_patch(Circle((0, 0), mag, fill=False, ec=color, lw=lw, ls=ls))


def turn(ax, g0, d, color=PURPLE, lw=3.4, ms=20, ccw=False):
    """An arc from g0 through d wavelengths: clockwise (toward the
    generator) unless ccw. Returns the point where it ends."""
    s = 1 if ccw else -1
    th = np.angle(g0) + s * 4 * np.pi * np.linspace(0, d, 240)
    m = abs(g0)
    ax.plot(m * np.cos(th[:-4]), m * np.sin(th[:-4]), color=color, lw=lw, solid_capstyle="butt", zorder=4)
    ax.add_patch(FancyArrowPatch((m * np.cos(th[-12]), m * np.sin(th[-12])),
                                 (m * np.cos(th[-1]), m * np.sin(th[-1])),
                                 arrowstyle="-|>", mutation_scale=ms, color=color, lw=0, zorder=4,
                                 shrinkA=0, shrinkB=0))
    return pol(m, th[-1])


def ray(ax, g, color, r1=1.05, lw=1.6):
    a = np.angle(g)
    ax.plot([0, r1 * np.cos(a)], [0, r1 * np.sin(a)], color=color, lw=lw, zorder=3)


def pt(ax, g, color, size=10, hollow=False):
    ax.plot(g.real, g.imag, "o", ms=size, zorder=6, mec=color, mew=2.0,
            mfc="white" if hollow else color)


# ---------------------------------------------------------------------------
def turn_fig():
    """Moving toward the generator turns Gamma clockwise on its circle."""
    fig, ax = base()
    circle(ax, abs(G_L), TEAL, lw=2.0)
    ax.plot([0, G_L.real], [0, G_L.imag], color=TEAL, lw=2.2, zorder=3)
    gi = turn(ax, G_L, 0.1)
    ax.plot([0, gi.real], [0, gi.imag], color=GRAY, lw=1.3, ls=(0, (2, 3)), zorder=3)
    pt(ax, G_L, NAVY); pt(ax, gi, PURPLE)
    lab(ax, G_L.real + 0.05, G_L.imag + 0.07, "Γ", "L", size=17, color=NAVY, ha="left")
    lab(ax, gi.real + 0.05, gi.imag - 0.08, "Γ(d)", size=17, color=PURPLE, ha="left")
    lab(ax, -0.02, 0.2, "|Γ", "L", size=16, color=TEAL, ha="left")
    lab(ax, -0.02 + 0.175, 0.2, "|", size=16, color=TEAL, ha="left")
    lab(ax, 0.55, 0.045, "2βd", size=17, color=PURPLE, ha="left", va="bottom")
    save(fig, "L11-turn.svg")


def wtg_fig():
    """The WTG scale on the rim, with the load's angle and its reading."""
    fig, ax = base(lim=1.2, rim=True)
    circle(ax, abs(G_L))
    ray(ax, G_L, PURPLE, lw=2.0)
    a = np.linspace(0, np.angle(G_L), 60)
    ax.plot(0.26 * np.cos(a), 0.26 * np.sin(a), color=TEAL, lw=2.6, zorder=4)
    pt(ax, G_L, NAVY)
    lab(ax, 0.3, 0.1, "θ", "Γ", size=16, color=TEAL, ha="left")
    ang = np.angle(G_L)
    lab(ax, 1.09 * np.cos(ang), 1.09 * np.sin(ang) + 0.02, "0.192λ", size=16, color=PURPLE,
        ha="left", va="bottom", italic=False)
    # the direction the scale counts in
    t = np.linspace(wtg_angle(0.015), wtg_angle(0.085), 40)
    ax.plot(1.17 * np.cos(t[:-2]), 1.17 * np.sin(t[:-2]), color=GRAY, lw=1.6)
    ax.add_patch(FancyArrowPatch((1.17 * np.cos(t[-6]), 1.17 * np.sin(t[-6])),
                                 (1.17 * np.cos(t[-1]), 1.17 * np.sin(t[-1])),
                                 arrowstyle="-|>", mutation_scale=15, color=GRAY, lw=0, shrinkA=0, shrinkB=0))
    save(fig, "L11-wtg.svg")


def zin_fig():
    """The worked example: 0.1 wavelength from the load toward the source."""
    fig, ax = base(lim=1.2, rim=True)
    circle(ax, abs(G_L))
    ray(ax, G_L, GRAY, lw=1.4)
    gi = turn(ax, G_L, 0.1)
    ray(ax, gi, GRAY, lw=1.4)
    pt(ax, G_L, NAVY); pt(ax, gi, TEAL)
    a0, a1 = np.angle(G_L), np.angle(gi)
    lab(ax, 1.09 * np.cos(a0), 1.09 * np.sin(a0) + 0.02, "0.192λ", size=15, color=GRAY,
        ha="left", va="bottom", italic=False)
    lab(ax, 1.09 * np.cos(a1) - 0.02, 1.09 * np.sin(a1) - 0.03, "0.292λ", size=15, color=GRAY,
        ha="left", va="top", italic=False)
    lab(ax, G_L.real - 0.13, G_L.imag + 0.07, "z", "L", size=17, color=NAVY, ha="right")
    lab(ax, gi.real - 0.14, gi.imag - 0.1, "z", "in", size=17, color=TEAL, ha="right")
    lab(ax, 0.52, 0.05, "0.1λ", size=16, color=PURPLE, ha="left", va="bottom", italic=False)
    save(fig, "L11-zin.svg")


def panel(d):
    """A compare panel: a turn of d wavelengths from the load."""
    fig, ax = base(numbers=False, size=5.0)
    circle(ax, abs(G_L))
    quarter = d == 0.25
    ge = turn(ax, G_L, d if quarter else 0.492, lw=4.0, ms=24)
    pt(ax, G_L, NAVY, size=12)
    if quarter:
        ax.plot([G_L.real, ge.real], [G_L.imag, ge.imag], color=GRAY, lw=1.4, ls=(0, (2, 3)), zorder=3)
        pt(ax, ge, TEAL, size=12)
        lab(ax, G_L.real + 0.07, G_L.imag + 0.08, "z", "L", size=22, color=NAVY, ha="left")
        lab(ax, ge.real - 0.07, ge.imag - 0.09, "1/z", "L", size=22, color=TEAL, ha="right")
    else:
        lab(ax, G_L.real + 0.07, G_L.imag + 0.08, "z", "L", size=22, color=NAVY, ha="left")
    save(fig, "L11-quarter.svg" if quarter else "L11-half.svg")


def admittance_fig():
    """z_L and y_L sit opposite each other through the center."""
    fig, ax = base()
    circle(ax, abs(G_L))
    ax.plot([G_L.real, -G_L.real], [G_L.imag, -G_L.imag], color=GRAY, lw=1.5, ls=(0, (2, 3)), zorder=3)
    ax.plot(0, 0, "o", ms=4, color=GRAY, zorder=4)
    pt(ax, G_L, PURPLE, size=11); pt(ax, -G_L, TEAL, size=11)
    lab(ax, G_L.real + 0.06, G_L.imag + 0.08, "z", "L", size=18, color=PURPLE, ha="left")
    lab(ax, G_L.real + 0.2, G_L.imag + 0.08, "at Γ", "L", size=16, color=PURPLE, ha="left", italic=False)
    lab(ax, -G_L.real - 0.06, -G_L.imag - 0.09, "at −Γ", "L", size=16, color=TEAL, ha="right", italic=False)
    lab(ax, -G_L.real - 0.41, -G_L.imag - 0.09, "y", "L", size=18, color=TEAL, ha="right")
    save(fig, "L11-admittance.svg")


def ends(kind):
    """Where the short and the open sit: read as impedance (kind 'z') or as
    admittance (kind 'y'). The arrows show a stub getting longer."""
    fig, ax = base(lim=1.2, numbers=False, size=4.7, xlim=1.62)
    left, right = (PURPLE, TEAL) if kind == "z" else (TEAL, PURPLE)
    for g0, col in ((-1 + 0j, left), (1 + 0j, right)):
        th = np.angle(g0) - np.linspace(0.12, 0.9, 60)
        ax.plot(np.cos(th[:-3]), np.sin(th[:-3]), color=col, lw=4.0, solid_capstyle="butt", zorder=4)
        ax.add_patch(FancyArrowPatch((np.cos(th[-9]), np.sin(th[-9])), (np.cos(th[-1]), np.sin(th[-1])),
                                     arrowstyle="-|>", mutation_scale=24, color=col, lw=0, zorder=4,
                                     shrinkA=0, shrinkB=0))
        pt(ax, g0, col, size=13)
    names = {"z": (("short", "z = 0"), ("open", "z = ∞")), "y": (("open", "y = 0"), ("short", "y = ∞"))}[kind]
    for (name, val), x, ha, col in ((names[0], -1.08, "right", left), (names[1], 1.08, "left", right)):
        ax.text(x, 0.0, name, fontsize=19, color=col, ha=ha, va="bottom", fontweight="bold")
        ax.text(x, -0.07, val, fontsize=19, color=col, ha=ha, va="top", fontstyle="italic")
    save(fig, f"L11-ends-{kind}.svg")


def extremes_fig():
    """The voltage maximum and minimum are the real-axis crossings."""
    fig, ax = base(lim=1.2, rim=True, numbers=False)
    m = abs(G_L)
    circle(ax, m)
    ray(ax, G_L, GRAY, lw=1.4)
    turn(ax, G_L, 0.25 - WTG_L, color=PURPLE)
    turn(ax, pol(m, -0.0), 0.25, color=TEAL, lw=2.4, ms=17)
    pt(ax, G_L, NAVY); pt(ax, m + 0j, PURPLE, size=11); pt(ax, -m + 0j, TEAL, size=11)
    a0 = np.angle(G_L)
    lab(ax, 1.09 * np.cos(a0), 1.09 * np.sin(a0) + 0.02, "0.192λ", size=15, color=GRAY,
        ha="left", va="bottom", italic=False)
    lab(ax, G_L.real - 0.13, G_L.imag + 0.07, "z", "L", size=17, color=NAVY, ha="right")
    ax.text(m + 0.1, -0.04, "max", fontsize=16, color=PURPLE, ha="left", va="top", fontweight="bold")
    ax.text(m + 0.1, -0.17, "r = 2.77", fontsize=14, color=PURPLE, ha="left", va="top")
    ax.text(-m - 0.06, 0.17, "min", fontsize=16, color=TEAL, ha="right", va="bottom", fontweight="bold")
    ax.text(-m - 0.06, 0.04, "r = 0.362", fontsize=14, color=TEAL, ha="right", va="bottom")
    save(fig, "L11-extremes.svg")


def unknown_load_fig():
    """The example problem: from the voltage minimum on the VSWR = 3 circle,
    0.1 wavelength toward the load (counterclockwise)."""
    fig, ax = base(lim=1.2, rim=True)
    m = 0.5
    circle(ax, m)
    gl = turn(ax, -m + 0j, 0.1, ccw=True)
    ray(ax, gl, GRAY, lw=1.4)
    pt(ax, -m + 0j, TEAL, size=11); pt(ax, gl, PURPLE, size=11)
    ax.text(-m - 0.05, 0.06, "min", fontsize=16, color=TEAL, ha="right", va="bottom", fontweight="bold")
    lab(ax, gl.real + 0.07, gl.imag - 0.02, "z", "L", size=17, color=PURPLE, ha="left", va="top")
    a = np.angle(gl)
    lab(ax, 1.09 * np.cos(a) - 0.02, 1.09 * np.sin(a) - 0.02, "0.4λ", size=15, color=GRAY,
        ha="right", va="top", italic=False)
    ax.text(m + 0.03, 0.04, "r = 3", fontsize=14, color=GRAY, ha="left", va="bottom")
    ax.plot(m, 0, "o", ms=6, color=GRAY, zorder=5)
    save(fig, "L11-unknown-load.svg")


if __name__ == "__main__":
    turn_fig()
    wtg_fig()
    zin_fig()
    panel(0.25)
    panel(0.5)
    admittance_fig()
    ends("z")
    ends("y")
    extremes_fig()
    unknown_load_fig()
