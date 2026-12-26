#!/usr/bin/env python3
"""L08 figures: matching with a length of line and one series component.

    L08-unmatched.svg      a mismatched load: both waves on the whole line, and
                           the standing wave they make
    L08-matched.svg        the same load behind a matching network: no
                           reflected wave on the source side
    L08-series-match.svg   the design: a series reactance −jx at a distance d
                           from the load, where z = 1 + jx
    L08-reactance.svg      the Γ plane: the circle of constant |Γ| and the
                           points where z = 1 + jx meet twice
    L08-distance.svg       the Γ plane: the load's phase rotates by 2βd to the
                           phase of the matching point
    L08-sol1.svg           the worked example, first solution: 46.2° of rotation
    L08-sol2.svg           the worked example, second solution: 193.6°
    L08-components.svg     the two finished designs, with their line lengths to
                           the same scale
    L08-bandwidth.svg      VSWR against frequency for the two designs

The Γ-plane figures sit beside a step column, so each is drawn on a small
canvas with large type; the two solution figures and the two matching figures
are panels of a compare frame; the series-match and components figures are
wide, because each takes the full width of its frame. Purple marks the first
colored term of a frame's steps and teal the second; where the two are the
waves, purple is the incident wave and teal the reflected one, as in Lesson 6,
and where they are the two designs, purple is solution 1 and teal solution 2.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l08_figures.py   ->   book/extras/viz/img/L08-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l03_figures import lab, save, terminal, inductor, NAVY, PURPLE, TEAL, GRAY, INK  # noqa: E402
from l06_figures import arrow, vamp, RULE, FILL  # noqa: E402

FADE = "#b9c2cc"      # what a frame is not about

# The worked example: 33.9 + j17.9 ohms on a 50 ohm line at 1 GHz.
Z0, F0 = 50.0, 1e9
ZL = 33.9 + 17.9j
GL = (ZL - Z0) / (ZL + Z0)                         # 0.281 at 119.9 degrees
X = 2 * abs(GL) / np.sqrt(1 - abs(GL) ** 2)        # 0.585
TH_D = 90 - np.degrees(np.arctan(X / 2))           # 73.7 degrees
TH_L = np.degrees(np.angle(GL))
D1, D2 = (TH_L - TH_D) / 720, (TH_L + TH_D) / 720  # 0.064 and 0.269 wavelengths


def rails(ax, x0, x1, yt=2.0, yb=0.0, color=NAVY, lw=5.0):
    """The two conductors of a length of line."""
    for y in (yt, yb):
        ax.plot([x0, x1], [y, y], color=color, lw=lw, solid_capstyle="butt")


def load_box(ax, x, yt=2.0, yb=0.0, lead=0.6):
    """The load: a box between the conductors at x, on short leads."""
    h = yt - yb
    for y in (yt, yb):
        ax.plot([x - lead, x], [y, y], color=INK, lw=1.6)
    ax.plot([x, x], [yt, yt - 0.25 * h], color=INK, lw=1.6)
    ax.plot([x, x], [yb + 0.25 * h, yb], color=INK, lw=1.6)
    ax.add_patch(Rectangle((x - 0.22, yb + 0.25 * h), 0.44, 0.5 * h, fc="none", ec=INK, lw=1.6))


def series_cap(ax, x0, x1, y, color=INK, lw=1.6, gap=0.16, h=0.36):
    """A capacitor in series on a horizontal wire from x0 to x1."""
    xm = (x0 + x1) / 2
    ax.plot([x0, xm - gap / 2], [y, y], color=color, lw=lw)
    ax.plot([xm + gap / 2, x1], [y, y], color=color, lw=lw)
    for x in (xm - gap / 2, xm + gap / 2):
        ax.plot([x, x], [y - h, y + h], color=color, lw=2.6)


# ---------------------------------------------------------------------------
# Why match: the two waves and the voltage magnitude, without and with a network
def why(matched):
    """One panel of the compare frame. The line runs 1.5 wavelengths from the
    source side to the load; the upper trace is the voltage magnitude along
    it, to the scale of the incident wave on the source side."""
    fig, ax = plt.subplots(figsize=(5.0, 3.5))
    ax.axis("off")
    g = 0.3                                          # |Γ| of the load, as drawn
    x = 2 * g / np.sqrt(1 - g ** 2)
    dn = 0.55                                        # the network, in wavelengths from the load
    th_d = np.pi / 2 - np.arctan(x / 2)
    gl = g * np.exp(1j * (th_d + 4 * np.pi * dn))    # so that z = 1 + jx at the network
    s = 4.0                                          # drawing units per wavelength
    xl, x0 = 1.5 * s, 0.0                            # the load end, the source end
    yt, yb = 1.0, 0.0
    d = np.linspace(0, 1.5, 600)
    env = np.abs(1 + gl * np.exp(-4j * np.pi * d))
    y0, k = 1.75, 0.9                                # baseline and scale of the trace
    ax.plot([x0, xl], [y0, y0], color=RULE, lw=1.2)
    if matched:
        xn = xl - dn * s
        rails(ax, x0, xn - 0.3, yt, yb, lw=4.0)
        rails(ax, xn + 0.3, xl, yt, yb, lw=4.0)
        ax.add_patch(Rectangle((xn - 0.3, yb - 0.12), 0.6, yt - yb + 0.24, fc="none", ec=NAVY, lw=2.2))
        ax.text(xn, yb - 0.3, "matching\nnetwork", fontsize=13, color=NAVY, ha="center", va="top",
                linespacing=1.05)
        near = d <= dn
        ax.plot(xl - d[near] * s, y0 + k * env[near] / np.sqrt(1 - g ** 2), color=NAVY, lw=2.8)
        ax.plot([x0, xn], [y0 + k, y0 + k], color=NAVY, lw=2.8)
        ax.plot([xn, xn], [y0, y0 + k * 1.75], color=RULE, lw=1.0, ls=":")
        arrow(ax, (0.9, 0.5), (3.1, 0.5), PURPLE, lw=2.6, ms=18)
        vamp(ax, 0.55, 0.5, "V", "+", size=15, color=PURPLE)
        arrow(ax, (xn + 0.5, 0.68), (xl - 0.3, 0.68), PURPLE, lw=2.2, ms=15)
        arrow(ax, (xl - 0.3, 0.32), (xn + 0.5, 0.32), TEAL, lw=2.2, ms=15)
    else:
        rails(ax, x0, xl, yt, yb, lw=4.0)
        ax.plot(xl - d * s, y0 + k * env, color=NAVY, lw=2.8)
        arrow(ax, (0.9, 0.68), (3.1, 0.68), PURPLE, lw=2.6, ms=18)
        vamp(ax, 0.55, 0.68, "V", "+", size=15, color=PURPLE)
        arrow(ax, (xl - 0.9, 0.32), (xl - 3.1, 0.32), TEAL, lw=2.6, ms=18)
        vamp(ax, xl - 0.45, 0.32, "V", "−", size=15, color=TEAL)
    load_box(ax, xl + 0.6, yt, yb)
    ax.text(xl + 0.6, yb - 0.3, "load", fontsize=13, color=GRAY, ha="center", va="top")
    ax.text(x0, y0 + k * 1.62, "|Ṽ|", fontsize=15, color=NAVY, ha="left", va="center", fontstyle="italic")
    ax.set_xlim(-0.2, xl + 1.1); ax.set_ylim(-1.0, y0 + k * 1.8)
    save(fig, "L08-matched.svg" if matched else "L08-unmatched.svg")


# ---------------------------------------------------------------------------
def series_match():
    """The design, wide: the load, a length d of line (purple), and the series
    reactance (teal) at the point where z = 1 + jx."""
    fig, ax = plt.subplots(figsize=(11.0, 3.3))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb = 2.0, 0.0
    terminal(ax, 0, yt); terminal(ax, 0, yb)
    rails(ax, 0.0, 3.2)
    # the series element on the top conductor
    ax.plot([3.2, 3.7], [yt, yt], color=INK, lw=1.6)
    ax.add_patch(Rectangle((3.7, yt - 0.26), 1.2, 0.52, fc="none", ec=TEAL, lw=2.6))
    ax.text(4.3, yt + 0.48, "−jx", fontsize=25, color=TEAL, ha="center", va="bottom", fontstyle="italic")
    ax.plot([4.9, 5.4], [yt, yt], color=INK, lw=1.6)
    ax.plot([3.2, 5.4], [yb, yb], color=NAVY, lw=5.0, solid_capstyle="butt")
    rails(ax, 5.4, 12.2)
    lab(ax, 8.8, 1.0, "Z", "0", size=24, color=NAVY)
    load_box(ax, 13.0)
    lab(ax, 13.4, 1.0, "Z", "L", size=24, ha="left")
    # what each side sees
    for xs in (2.6, 5.9):
        ax.plot([xs, xs], [yb - 0.3, yt + 0.3], color=GRAY, lw=1.2, ls=(0, (4, 3)))
    ax.text(2.45, yt + 0.48, "z = 1", fontsize=24, color=NAVY, ha="right", va="bottom", fontstyle="italic")
    ax.text(6.05, yt + 0.48, "z = 1 + jx", fontsize=24, color=INK, ha="left", va="bottom", fontstyle="italic")
    ax.annotate("", xy=(12.2, -0.62), xytext=(5.9, -0.62),
                arrowprops=dict(arrowstyle="<|-|>", color=PURPLE, lw=2.0, mutation_scale=16,
                                shrinkA=0, shrinkB=0))
    ax.plot([12.2, 12.2], [-0.85, -0.3], color=PURPLE, lw=1.2)
    ax.text(9.05, -0.8, "d", fontsize=26, color=PURPLE, ha="center", va="top", fontstyle="italic")
    ax.text(-0.35, 1.0, "source", fontsize=18, color=GRAY, ha="right", va="center")
    ax.set_xlim(-2.3, 14.6); ax.set_ylim(-1.75, 3.35)
    save(fig, "L08-series-match.svg")


# ---------------------------------------------------------------------------
# The Γ plane
def _gplane(ax, r=1.18, unit=True):
    ax.set_aspect("equal"); ax.axis("off")
    arrow(ax, (-r, 0), (r, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -r), (0, r), RULE, lw=1.2, ms=11, z=1)
    ax.text(r + 0.03, 0, "Re Γ", fontsize=13, color=GRAY, ha="left", va="center")
    ax.text(0, r + 0.03, "Im Γ", fontsize=13, color=GRAY, ha="center", va="bottom")
    if unit:
        ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=GRAY, lw=1.3, zorder=2))
        ax.text(1.03, -0.05, "1", fontsize=13, color=GRAY, ha="left", va="top")
    ax.set_xlim(-r - 0.05, r + 0.42); ax.set_ylim(-r - 0.05, r + 0.22)


def _pt(g, deg):
    t = np.radians(deg)
    return g * np.cos(t), g * np.sin(t)


def _turn(ax, r, a0, a1, color, lw=3.0, ms=17):
    """An arc of radius r about the origin from angle a0 clockwise to a1
    (degrees, a1 < a0), with an arrowhead at a1."""
    t = np.radians(np.linspace(a0, a1 + 4 * 0.3 / r, 120))
    ax.plot(r * np.cos(t), r * np.sin(t), color=color, lw=lw, solid_capstyle="butt", zorder=4)
    p0, p1 = _pt(r, a1 + 4 * 0.3 / r), _pt(r, a1)
    arrow(ax, p0, p1, color, lw=0.1, ms=ms, z=5)


G_DRAW = 0.5                                        # |Γ| in the two derivation figures
TD_DRAW = 90 - np.degrees(np.arctan(2 * G_DRAW / np.sqrt(1 - G_DRAW ** 2) / 2))   # 60 degrees


def reactance():
    """Along the line Γ stays on a circle about the origin (purple). The
    points where z = 1 + jx lie on the teal curve. The two meet twice."""
    fig, ax = plt.subplots(figsize=(5.0, 4.6))
    _gplane(ax)
    ax.add_patch(Circle((0, 0), G_DRAW, fc="none", ec=PURPLE, lw=3.0, zorder=3))
    xs = np.linspace(-60, 60, 2400)
    loc = 1j * xs / (2 + 1j * xs)
    ax.plot(loc.real, loc.imag, color=TEAL, lw=3.0, zorder=3)
    for sgn, name in ((1, "x > 0"), (-1, "x < 0")):
        p = _pt(G_DRAW, sgn * TD_DRAW)
        ax.plot(*p, "o", color=NAVY, ms=10, zorder=6)
        ax.text(p[0] + 0.02, p[1] + sgn * 0.13, name, fontsize=15, color=INK, ha="center",
                va="bottom" if sgn > 0 else "top", fontstyle="italic",
                bbox=dict(fc="white", ec="none", pad=1.0, alpha=0.0))
    ax.text(-0.4, 0.42, "|Γ|", fontsize=18, color=PURPLE, ha="right", va="bottom", fontstyle="italic")
    ax.text(1.3, 0.92, "jx", fontsize=17, color=TEAL, ha="center", va="bottom", fontstyle="italic")
    ax.plot([1.06, 1.54], [0.9, 0.9], color=TEAL, lw=1.4)
    ax.text(1.3, 0.87, "2 + jx", fontsize=17, color=TEAL, ha="center", va="top", fontstyle="italic")
    ax.plot([1.12, 0.9], [0.66, 0.32], color=TEAL, lw=1.0, ls=":")
    save(fig, "L08-reactance.svg")


def distance():
    """The load's Γ at angle θΓ turns clockwise through 2βd (purple) to the
    matching point at angle θd (teal)."""
    fig, ax = plt.subplots(figsize=(5.0, 4.6))
    _gplane(ax, r=0.86, unit=False)
    g, a_l, a_d = G_DRAW, 150.0, TD_DRAW
    ax.add_patch(Circle((0, 0), g, fc="none", ec=FADE, lw=1.6, zorder=2))
    pl, pd = _pt(g, a_l), _pt(g, a_d)
    ax.plot([0, pl[0]], [0, pl[1]], color=NAVY, lw=2.0, zorder=3)
    ax.plot([0, pd[0]], [0, pd[1]], color=NAVY, lw=2.0, zorder=3)
    ax.plot(*pl, "o", color=NAVY, ms=10, zorder=6)
    ax.plot(*pd, "o", color=NAVY, ms=10, zorder=6)
    ax.plot(*_pt(g, -a_d), "o", mfc="none", mec=FADE, mew=2.0, ms=9, zorder=6)
    ax.text(pl[0] - 0.06, pl[1] - 0.03, "load", fontsize=15, color=INK, ha="right", va="top")
    ax.text(pd[0] + 0.07, pd[1] + 0.07, "z = 1 + jx", fontsize=16, color=INK, ha="left", va="bottom",
            fontstyle="italic")
    # the rotation, outside the circle
    _turn(ax, g + 0.1, a_l - 2, a_d + 3, PURPLE, lw=3.4, ms=20)
    ax.text(*_pt(g + 0.15, 118), "2βd", fontsize=19, color=PURPLE, ha="right", va="bottom",
            fontstyle="italic")
    # the two phases, measured from the real axis
    ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=a_d, color=TEAL, lw=2.6, zorder=4))
    lab(ax, 0.3, 0.13, "θ", "d", size=18, color=TEAL, ha="left")
    ax.add_patch(Arc((0, 0), 0.3, 0.3, theta1=0, theta2=a_l, color=GRAY, lw=1.6, zorder=4))
    lab(ax, -0.07, 0.25, "θ", "Γ", size=17, color=GRAY, ha="center")
    ax.set_xlim(-0.95, 1.2); ax.set_ylim(-0.75, 1.0)
    save(fig, "L08-distance.svg")


def solution(k):
    """One panel of the worked example: Γ of the load turns clockwise to the
    matching point above the real axis (k = 0) or below it (k = 1)."""
    fig, ax = plt.subplots(figsize=(4.6, 3.7))
    r = 0.44
    ax.set_aspect("equal"); ax.axis("off")
    arrow(ax, (-r, 0), (r + 0.12, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -r), (0, r), RULE, lw=1.2, ms=11, z=1)
    ax.text(r + 0.13, 0, "Re Γ", fontsize=12, color=GRAY, ha="left", va="center")
    g = abs(GL)
    col = (PURPLE, TEAL)[k]
    a_d = (TH_D, -TH_D)[k]
    ax.add_patch(Circle((0, 0), g, fc="none", ec=FADE, lw=1.6, zorder=2))
    pl, pd = _pt(g, TH_L), _pt(g, a_d)
    ax.plot([0, pl[0]], [0, pl[1]], color=NAVY, lw=1.8, zorder=3)
    ax.plot([0, pd[0]], [0, pd[1]], color=NAVY, lw=1.8, zorder=3)
    ax.plot(*pl, "o", color=NAVY, ms=9, zorder=6)
    ax.plot(*pd, "o", color=NAVY, ms=9, zorder=6)
    ax.text(pl[0] - 0.05, pl[1] + 0.01, "119.9°", fontsize=15, color=INK, ha="right", va="center")
    if k == 0:
        ax.text(pd[0] + 0.03, pd[1] + 0.03, "73.7°", fontsize=15, color=INK, ha="left", va="bottom")
        _turn(ax, g + 0.07, TH_L - 6, a_d + 4, col, lw=3.2, ms=17)
        ax.text(*_pt(g + 0.12, 96), "46.2°", fontsize=17, color=col, ha="center", va="bottom",
                fontweight="bold")
    else:
        ax.text(pd[0] - 0.04, pd[1] - 0.03, "−73.7°", fontsize=15, color=INK, ha="right", va="top")
        _turn(ax, g + 0.07, TH_L - 6, a_d + 4, col, lw=3.2, ms=17)
        ax.text(g + 0.11, 0.12, "193.6°", fontsize=17, color=col, ha="left", va="bottom",
                fontweight="bold")
    ax.set_xlim(-0.52, 0.78); ax.set_ylim(-0.48, 0.5)
    save(fig, ("L08-sol1.svg", "L08-sol2.svg")[k])


# ---------------------------------------------------------------------------
def components():
    """The two designs side by side. Both lines are RG-58 at 1 GHz, drawn to
    one scale: 1.28 cm and 5.38 cm."""
    fig, axs = plt.subplots(1, 2, figsize=(11.6, 3.5), gridspec_kw=dict(width_ratios=[8.77, 13.48]))
    s = 1.15                                         # drawing units per centimeter
    for ax, k in zip(axs, (0, 1)):
        col = (PURPLE, TEAL)[k]
        ax.set_aspect("equal"); ax.axis("off")
        yt, yb = 2.0, 0.0
        for y in (yt, yb):                           # the line from the source
            ax.plot([-0.7, 0], [y, y], color=NAVY, lw=5.0, ls=(0, (1.2, 0.9)), solid_capstyle="butt")
        rails(ax, 0, 1.6)
        xa, xb = 1.6, 3.4                            # the series element sits between these
        ax.plot([xa, xb], [yb, yb], color=NAVY, lw=5.0, solid_capstyle="butt")
        if k == 0:
            series_cap(ax, xa, xb, yt, color=col, lw=2.2)
        else:
            ax.plot([xa, xa + 0.35], [yt, yt], color=col, lw=2.2)
            inductor(ax, xa + 0.35, xb - 0.35, yt, n=4, lw=2.2, color=col)
            ax.plot([xb - 0.35, xb], [yt, yt], color=col, lw=2.2)
        ax.text((xa + xb) / 2, yt + 0.5, ("5.44 pF", "4.65 nH")[k], fontsize=23, color=col,
                ha="center", va="bottom", fontweight="bold")
        ln = (D1, D2)[k] * 20 * s
        rails(ax, xb, xb + ln)
        xe = xb + ln
        load_box(ax, xe + 0.8)
        lab(ax, xe + 1.25, 1.0, "Z", "L", size=22, ha="left")
        ax.annotate("", xy=(xe, -0.6), xytext=(xb, -0.6),
                    arrowprops=dict(arrowstyle="<|-|>", color=col, lw=1.8, mutation_scale=14,
                                    shrinkA=0, shrinkB=0))
        for x in (xb, xe):
            ax.plot([x, x], [-0.82, -0.3], color=col, lw=1.2)
        ax.text((xb + xe) / 2, -0.82, ("1.28 cm", "5.38 cm")[k], fontsize=23, color=col,
                ha="center", va="top", fontweight="bold")
        ax.text(-0.7, yt + 1.95, ("solution 1", "solution 2")[k], fontsize=21, color=col,
                ha="left", va="center", fontweight="bold")
        ax.set_xlim(-0.9, xe + 2.2); ax.set_ylim(-1.75, 4.35)
    fig.subplots_adjust(wspace=0.04, left=0.01, right=0.99)
    save(fig, "L08-components.svg")


# ---------------------------------------------------------------------------
def _vswr(f, d, cap):
    """VSWR on the source side of each design against frequency. The load is
    33.9 ohms in series with the inductance that gives +j17.9 ohms at 1 GHz."""
    w = 2 * np.pi * f
    zl = 33.9 + 1j * w * (17.9 / (2 * np.pi * F0))
    t = np.tan(2 * np.pi * d * f / F0)
    zin = Z0 * (zl + 1j * Z0 * t) / (Z0 + 1j * zl * t)
    xc = X * Z0
    zs = 1 / (1j * w * (1 / (2 * np.pi * F0 * xc))) if cap else 1j * w * (xc / (2 * np.pi * F0))
    g = np.abs((zin + zs - Z0) / (zin + zs + Z0))
    return (1 + g) / (1 - g)


def bandwidth():
    fig, ax = plt.subplots(figsize=(5.8, 4.3))
    f = np.linspace(0.6e9, 1.4e9, 1601)
    ax.axhline(1.5, color=GRAY, lw=1.3, ls=(0, (5, 3)), zorder=1)
    ax.text(1.0, 1.53, "VSWR 1.5", fontsize=13, color=GRAY, ha="center", va="bottom")
    for d, cap, col, name, xy in ((D1, True, PURPLE, "solution 1", (1.3, 1.28)),
                                  (D2, False, TEAL, "solution 2", (1.08, 2.18))):
        s = _vswr(f, d, cap)
        ax.plot(f / 1e9, s, color=col, lw=3.0)
        ok = f[s <= 1.5] / 1e9
        ax.plot([ok.min(), ok.max()], [1.5, 1.5], "o", color=col, ms=8, zorder=5)
        ax.text(*xy, name, fontsize=15, color=col, ha="center", va="center", fontweight="bold")
    ax.set_xlim(0.6, 1.4); ax.set_ylim(0.97, 2.3)
    ax.set_xticks([0.6, 0.8, 1.0, 1.2, 1.4]); ax.set_xticklabels(["0.6", "0.8", "1.0", "1.2", "1.4"])
    ax.set_yticks([1.0, 1.5, 2.0]); ax.set_yticklabels(["1", "1.5", "2"])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(RULE)
    ax.tick_params(colors=GRAY, length=0, labelsize=13)
    ax.set_xlabel("frequency (GHz)", fontsize=14, color=GRAY)
    ax.set_ylabel("VSWR", fontsize=14, color=GRAY)
    save(fig, "L08-bandwidth.svg")


if __name__ == "__main__":
    why(False)
    why(True)
    series_match()
    reactance()
    distance()
    solution(0)
    solution(1)
    components()
    bandwidth()
