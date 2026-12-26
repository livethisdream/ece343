#!/usr/bin/env python3
"""L10 figures: what the Smith chart plots and how to read it.

    L10-zplane.svg      the right half of the z plane: lines of constant r
                        (purple) and constant x (teal), and the example load
    L10-gplane.svg      the same lines mapped into the Γ plane by
                        Γ = (z − 1)/(z + 1): circles and arcs
    L10-r-circle.svg    one circle of constant r, with the position of its
                        center (purple) and its radius (teal)
    L10-family-r.svg    the family of resistance circles, with their values
    L10-family-x.svg    the family of reactance arcs, with their values
    L10-landmarks.svg   the match, the short, and the open (purple), and the
                        rim (teal)
    L10-plot-load.svg   the example load z = 1.5 + j1.2 where the r = 1.5
                        circle (purple) crosses the x = 1.2 arc (teal), with
                        its reflection coefficient 0.469 at 41.7 degrees
    L10-vswr.svg        the load's circle of constant |Γ| (purple) and its
                        two crossings of the real axis (teal)
    L10-rim-scales.svg  the scales of the printed chart: the angle of Γ
                        (purple) and the two wavelength scales (teal)
    L10-ruler.svg       the ruler under the printed chart: the distance from
                        the center to the load (purple), read as |Γ| and VSWR
                        (wide)

Resistance is purple and reactance teal on every figure that draws both. On
the others, purple is the thing the frame reads and teal the second one, as
in the steps beside them. The grid stays a quiet gray-blue.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l10_figures.py   ->   book/extras/viz/img/L10-*.svg
"""

from __future__ import annotations
import sys

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

from l03_figures import lab
from l10_smith_base import (R_VALUES, X_VALUES, chart, gamma, gamma_circle, gamma_vector,
                            angle_arc, dot, r_circle, x_arc, save,
                            NAVY, PURPLE, TEAL, GRAY, INK, RIM)

Z_L = 1.5 + 1.2j                      # 75 + j60 ohms on a 50 ohm line
G_L = gamma(Z_L)                      # 0.469 at 41.7 degrees
S = (1 + abs(G_L)) / (1 - abs(G_L))   # VSWR, 2.77
MINUS = "\u2212"


def big_chart(size=5.8, **kw):
    fig, ax = plt.subplots(figsize=(size, size))
    chart(ax, **kw)
    return fig, ax


def zplane():
    """The right half of the z plane, with a few lines of the grid."""
    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    ax.set_xlim(-0.75, 3.75); ax.set_ylim(-2.25, 2.25); ax.set_aspect("equal"); ax.axis("off")
    ax.fill_between([0, 3.2], -2.0, 2.0, color=NAVY, alpha=0.05, lw=0)
    ax.plot([0, 3.3], [0, 0], color=RIM, lw=1.3)
    ax.plot([0, 0], [-2.0, 2.0], color=RIM, lw=1.6)
    for r in (0.5, 1, 2):
        ax.plot([r, r], [-2.0, 2.0], color=PURPLE, lw=2.4)
        ax.text(r, -2.08, f"{r:g}", color=PURPLE, fontsize=19, ha="center", va="top")
    ax.text(-0.12, -2.08, "r =", color=PURPLE, fontsize=19, ha="right", va="top")
    for x in (1, -1):
        ax.plot([0, 3.2], [x, x], color=TEAL, lw=2.4)
        ax.text(-0.1, x, f"{x:+g}".replace("-", MINUS), color=TEAL, fontsize=19, ha="right", va="center")
    ax.text(-0.1, 1.5, "x =", color=TEAL, fontsize=19, ha="right", va="center")
    ax.plot(Z_L.real, Z_L.imag, "o", color=NAVY, ms=10, zorder=5)
    ax.text(Z_L.real + 0.12, Z_L.imag + 0.22, "z", color=NAVY, fontsize=20, style="italic")
    ax.text(3.42, 0, "r", color=GRAY, fontsize=20, style="italic", ha="left", va="center")
    ax.text(0, 2.08, "x", color=GRAY, fontsize=20, style="italic", ha="center", va="bottom")
    save(fig, "L10-zplane.svg")


def gplane():
    """The same lines in the Γ plane."""
    fig, ax = big_chart(5.2, labels=False)
    for r in (0.5, 1, 2):
        r_circle(ax, r, PURPLE, lw=2.4)
        ax.text((r - 1) / (r + 1) + 0.025, -0.035, f"{r:g}", color=PURPLE, fontsize=19, ha="left", va="top")
    x_arc(ax, 1, TEAL, lw=2.4); x_arc(ax, -1, TEAL, lw=2.4)
    ax.text(0, 1.03, "+1", color=TEAL, fontsize=19, ha="center", va="bottom")
    ax.text(0, -1.03, MINUS + "1", color=TEAL, fontsize=19, ha="center", va="top")
    dot(ax, G_L, NAVY, size=10)
    ax.text(G_L.real + 0.05, G_L.imag + 0.07, "z", color=NAVY, fontsize=20, style="italic")
    save(fig, "L10-gplane.svg")


def r_circle_fig():
    """One circle of constant r: where its center is and how large it is."""
    r = 0.5
    c, rad = r / (1 + r), 1 / (1 + r)
    fig, ax = big_chart(labels=False, r_color="none", x_color="none")
    ax.plot([0, 0], [-1, 1], color=RIM, lw=1.1)
    lab(ax, 1.04, 0.09, "Γ", "r", size=15, color=GRAY, ha="left")
    lab(ax, 0, 1.07, "Γ", "i", size=15, color=GRAY)
    r_circle(ax, r, NAVY, lw=2.6)
    # the center, and its distance from the origin along the real axis
    ax.plot([0, c], [0, 0], color=PURPLE, lw=4.0, solid_capstyle="butt", zorder=4)
    ax.plot(c, 0, "o", color=PURPLE, ms=9, zorder=5)
    ax.text(c / 2, -0.07, "r / (1 + r)", color=PURPLE, fontsize=15, ha="center", va="top")
    # the radius
    th = np.radians(118)
    ax.plot([c, c + rad * np.cos(th)], [0, rad * np.sin(th)], color=TEAL, lw=3.0, zorder=4)
    ax.text(c + 0.5 * rad * np.cos(th) + 0.06, 0.5 * rad * np.sin(th) + 0.02, "1 / (1 + r)",
            color=TEAL, fontsize=15, ha="left", va="center")
    ax.plot(1, 0, "o", color=NAVY, ms=7, zorder=5)
    ax.text(0.97, -0.07, "Γ = 1", color=NAVY, fontsize=14, ha="right", va="top")
    save(fig, "L10-r-circle.svg")


def family_r():
    fig, ax = big_chart(5.2, labels=False, r_color="none", x_color="none")
    r_circle(ax, 0, PURPLE, lw=2.2)
    for r in R_VALUES:
        r_circle(ax, r, PURPLE, lw=2.2)
    for r in (0,) + R_VALUES:
        ax.text((r - 1) / (r + 1) - 0.025, 0.03, f"{r:g}", color=PURPLE, fontsize=18, ha="right", va="bottom")
    ax.plot(1, 0, "o", color=NAVY, ms=8, zorder=5)
    ax.set_xlim(-1.2, 1.12)
    save(fig, "L10-family-r.svg")


def family_x():
    fig, ax = big_chart(5.2, labels=False, r_color="none", x_color="none")
    for x in X_VALUES:
        for s in (1, -1):
            x_arc(ax, s * x, TEAL, lw=2.2)
            g = gamma(1j * s * x)
            ax.text(1.15 * g.real, 1.13 * g.imag, f"{s * x:+g}".replace("-", MINUS),
                    color=TEAL, fontsize=18, ha="center", va="center")
    ax.plot([-1, 1], [0, 0], color=TEAL, lw=2.2)
    ax.text(-1.1, 0, "0", color=TEAL, fontsize=18, ha="center", va="center")
    ax.plot(1, 0, "o", color=NAVY, ms=8, zorder=5)
    ax.set_xlim(-1.32, 1.32); ax.set_ylim(-1.25, 1.25)
    save(fig, "L10-family-x.svg")


def landmarks():
    """The three points that locate everything else, and the rim."""
    fig, ax = big_chart(labels=False)
    ax.add_patch(Circle((0, 0), 1, fill=False, ec=TEAL, lw=3.0))
    dot(ax, -1 + 0j, PURPLE, "short", dx=0.07, dy=-0.09, size=11, fs=16)
    dot(ax, 1 + 0j, PURPLE, "open", dx=-0.07, dy=-0.09, ha="right", size=11, fs=16)
    dot(ax, 0j, PURPLE, "match", dx=0.0, dy=-0.1, ha="center", size=11, fs=16)
    ax.text(0, 0.62, "inductive", color=GRAY, fontsize=15, ha="center", va="center")
    ax.text(0, -0.62, "capacitive", color=GRAY, fontsize=15, ha="center", va="center")
    save(fig, "L10-landmarks.svg")


def plot_load():
    """The example load: where its r circle crosses its x arc, and its Γ."""
    fig, ax = big_chart(labels=False)
    r_circle(ax, Z_L.real, PURPLE, lw=2.6)
    x_arc(ax, Z_L.imag, TEAL, lw=2.6)
    ax.text(0.6, -0.44, "r = 1.5", color=PURPLE, fontsize=15, ha="center", va="top")
    gx = gamma(1j * Z_L.imag)
    ax.text(gx.real * 1.02 - 0.02, gx.imag * 1.02 + 0.05, "x = 1.2", color=TEAL, fontsize=15, ha="center", va="bottom")
    gamma_vector(ax, G_L, NAVY, lw=2.2)
    angle_arc(ax, 0, np.degrees(np.angle(G_L)), 0.2, NAVY)
    ax.text(0.08, 0.3, "Γ = 0.469∠41.7°", color=NAVY, fontsize=15, ha="right", va="center")
    dot(ax, G_L, NAVY, size=10)
    ax.set_ylim(-1.12, 1.2)
    save(fig, "L10-plot-load.svg")


def vswr():
    """Every point of the dashed circle has the load's |Γ|. The circle
    crosses the real axis at r = VSWR and r = 1/VSWR."""
    fig, ax = big_chart(label_fs=11)
    gamma_circle(ax, abs(G_L), PURPLE, lw=2.6, ls="-")
    dot(ax, G_L, NAVY, "load", dx=0.06, dy=0.06, size=10, fs=15)
    dot(ax, abs(G_L) + 0j, TEAL, f"r = {S:.2f}", dx=0.05, dy=-0.12, size=10, fs=15)
    dot(ax, -abs(G_L) + 0j, TEAL, f"r = {1 / S:.2f}", dx=-0.05, dy=-0.12, ha="right", size=10, fs=15)
    save(fig, "L10-vswr.svg")


def curved_text(ax, text, rad, deg_mid, color, fs=10, step=4.1):
    """Text set along a circle about the center, reading clockwise, as the
    printed chart sets the names of its rim scales."""
    n = len(text)
    for i, ch in enumerate(text):
        deg = deg_mid + step * ((n - 1) / 2 - i) / rad
        th = np.radians(deg)
        ax.text(rad * np.cos(th), rad * np.sin(th), ch, fontsize=fs, color=color,
                ha="center", va="center", rotation=deg - 90, rotation_mode="anchor")


def rim_scales():
    """The scales of the printed chart (handouts/SmithChart_blank.pdf)."""
    fig, ax = plt.subplots(figsize=(5.6, 5.6))
    chart(ax, label_fs=10.5, x_labels=True)
    ax.set_xlim(-1.52, 1.52); ax.set_ylim(-1.52, 1.52)
    rings = ((1.16, PURPLE), (1.32, TEAL), (1.48, TEAL))       # inside to outside, as on the handout
    for rad, c in rings:
        ax.add_patch(Circle((0, 0), rad, fill=False, ec=c, lw=1.3))

    def tick(rad, deg, text, c):
        deg = (deg + 180) % 360 - 180                # into [-180, 180)
        th = np.radians(deg)
        ax.plot([rad * np.cos(th), (rad - 0.03) * np.cos(th)],
                [rad * np.sin(th), (rad - 0.03) * np.sin(th)], color=c, lw=1.3)
        ax.text((rad - 0.085) * np.cos(th), (rad - 0.085) * np.sin(th), text,
                fontsize=10.5, color=c, ha="center", va="center",
                rotation=(deg - 90) if 0 < deg < 180 else (deg + 90) if -180 < deg < 0 else (-90 if deg == 0 else 90),
                rotation_mode="anchor")
    for deg in (0, 45, 90, 135, 180, -135, -90, -45):
        tick(rings[0][0], deg, "" if abs(deg) == 135 else f"{deg}°".replace("-", MINUS), PURPLE)
    for k in range(4):                                         # quarter-turn steps of 1/8 wavelength
        wl = k / 8
        tick(rings[2][0], 180 - 720 * wl, f"{wl:g}", TEAL)     # toward generator, clockwise
        tick(rings[1][0], 180 + 720 * wl, f"{wl:g}", TEAL)     # toward load, counterclockwise
    curved_text(ax, "ANGLE OF Γ", rings[0][0] - 0.085, 132, PURPLE)
    curved_text(ax, "λ TOWARD LOAD", rings[1][0] - 0.085, 135, TEAL)
    curved_text(ax, "λ TOWARD GENERATOR", rings[2][0] - 0.085, 135, TEAL)
    # the example load and the ray that carries its angle out to the scale
    th = np.angle(G_L)
    ax.plot([0, rings[0][0] * np.cos(th)], [0, rings[0][0] * np.sin(th)], color=PURPLE, lw=2.0)
    ax.plot(rings[0][0] * np.cos(th), rings[0][0] * np.sin(th), "o", color=PURPLE, ms=8, zorder=5)
    dot(ax, G_L, NAVY, size=9)
    save(fig, "L10-rim-scales.svg")


def ruler():
    """The ruler under the printed chart. A compass set from the center to
    the load, moved to the ruler, reads |Γ| below the line and VSWR above."""
    fig, ax = plt.subplots(figsize=(11.0, 2.5))
    ax.set_aspect("equal"); ax.axis("off")
    # a small chart on the left, with the distance from the center to the load
    chart(ax, labels=False)
    ax.plot([0, G_L.real], [0, G_L.imag], color=PURPLE, lw=3.4, solid_capstyle="round", zorder=4)
    ax.plot(0, 0, "o", color=PURPLE, ms=6, zorder=5)
    dot(ax, G_L, NAVY, size=9)
    # the ruler: its center mark is at the right end, as on the handout
    L = 5.0                               # length of the ruler for |Γ| = 1
    x0, y0 = 6.9, -0.1                    # the center mark
    ax.plot([x0 - L, x0], [y0, y0], color=NAVY, lw=1.8)
    for m in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        ax.plot([x0 - L * m] * 2, [y0, y0 - 0.1], color=NAVY, lw=1.5)
        ax.text(x0 - L * m, y0 - 0.16, f"{m:g}", fontsize=14, color=NAVY, ha="center", va="top")
    for v in (1, 1.5, 2, 3, 5, 10):
        m = (v - 1) / (v + 1)
        ax.plot([x0 - L * m] * 2, [y0, y0 + 0.1], color=NAVY, lw=1.5)
        ax.text(x0 - L * m, y0 + 0.16, f"{v:g}", fontsize=14, color=NAVY, ha="center", va="bottom")
    ax.plot([x0 - L] * 2, [y0, y0 + 0.1], color=NAVY, lw=1.5)
    ax.text(x0 - L, y0 + 0.14, "∞", fontsize=16, color=NAVY, ha="center", va="bottom")
    ax.text(x0 + 0.2, y0 + 0.3, "VSWR", fontsize=14, color=GRAY, ha="left", va="center")
    ax.text(x0 + 0.2, y0 - 0.3, "|Γ|", fontsize=14, color=GRAY, ha="left", va="center")
    ax.text(x0, y0 - 0.62, "center", fontsize=13, color=GRAY, ha="center", va="top")
    # the same distance laid on the ruler
    m = abs(G_L)
    ax.plot([x0 - L * m, x0], [y0, y0], color=PURPLE, lw=5.0, solid_capstyle="butt", zorder=4)
    ax.plot([x0 - L * m] * 2, [y0 - 0.55, y0 + 0.55], color=PURPLE, lw=1.6, zorder=4)
    ax.text(x0 - L * m, y0 + 0.62, f"{S:.2f}", fontsize=14, color=PURPLE, ha="center", va="bottom", fontweight="bold")
    ax.text(x0 - L * m, y0 - 0.62, f"{m:.2f}", fontsize=14, color=PURPLE, ha="center", va="top", fontweight="bold")
    ax.set_xlim(-1.1, x0 + 1.1); ax.set_ylim(-1.1, 1.1)
    save(fig, "L10-ruler.svg")


FIGS = {"zplane": zplane, "gplane": gplane, "r-circle": r_circle_fig, "family-r": family_r,
        "family-x": family_x, "landmarks": landmarks, "plot-load": plot_load, "vswr": vswr,
        "rim-scales": rim_scales, "ruler": ruler}

if __name__ == "__main__":
    for key in (sys.argv[1:] or FIGS):
        FIGS[key]()
