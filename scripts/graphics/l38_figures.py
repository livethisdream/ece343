#!/usr/bin/env python3
"""L38 figures: a plane wave at normal incidence on a planar boundary.

    L38-geometry.svg     the boundary at z = 0, with the incident and reflected
                         waves in medium 1 and the transmitted wave in medium 2,
                         each drawn with its E (along x), H (along y), and
                         direction of travel
    L38-wave-i.svg       one panel a wave: E, H, and the direction of travel of
    L38-wave-r.svg       the incident, reflected, and transmitted waves
    L38-wave-t.svg
    L38-loop.svg         the thin loop that straddles the boundary, with the
                         tangential field on each side
    L38-tl-line.svg      Lesson 6's line and its load
    L38-tl-boundary.svg  the same picture for the boundary: η1 and η2
    L38-example.svg      worked example: E and H of the three waves at z = 0
    L38-standing.svg     the envelope of |E| on both sides of the boundary
    L38-volume.svg       Poynting's theorem: power entering a closed surface
    L38-savg.svg         E(t), H(t), and their product about its average
    L38-power.svg        the incident power splits into reflected and transmitted
    L38-pec.svg          the standing wave in front of a perfect conductor:
                         |E| and |H| against z
    L38-surface-current.svg  n̂, H at the wall, and the surface current
    L38-seawater.svg     air to seawater: the power split, and the decay with
                         depth

Module 4's colors (Lesson 33): where a frame is about E and H together, E is
teal and H is purple. Where one field meets a loop or a surface, the field is
teal and the loop or surface is purple. The incident, reflected, and
transmitted waves are told apart by position and arrow, never by a third
color. A current and a direction of travel are navy.

Labels are minimal and plain Unicode (see CLAUDE.md); the lesson text does the
explaining.

    python3 scripts/graphics/l38_figures.py   ->   book/extras/viz/img/L38-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, dim, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # H, or the loop or surface a field is measured on
TEAL = "#0b6b7d"      # E, or the field
FADE = "#b9c2cc"
FILL1 = "#f2f7fb"     # medium 1
FILL2 = "#d6e5f2"     # medium 2
PEC = "#c9d0d8"       # a perfect conductor
PFILL = "#efe2ec"     # the inside of a loop or a closed surface
METAL = "#9aa8b6"
RULE = "#c7d2e0"

ETA0 = float(np.sqrt(4e-7 * np.pi / 8.8541878128e-12))      # 376.73 Ω


def frame(figsize, xlim, ylim, equal=True):
    fig, ax = plt.subplots(figsize=figsize)
    if equal:
        ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def style(ax, size=14):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=size)


def dot_out(ax, x, y, r=0.15, color=PURPLE, lw=2.0):
    """A vector out of the page."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=lw, zorder=4))
    ax.add_patch(Circle((x, y), r * 0.32, fc=color, ec="none", zorder=5))


def cross_in(ax, x, y, r=0.15, color=PURPLE, lw=2.0):
    """A vector into the page."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=lw, zorder=4))
    d = r * 0.62
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=lw * 0.9, zorder=5)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=lw * 0.9, zorder=5)


def media(ax, x0, x1, y0, y1, zb=0.0, second=FILL2):
    ax.add_patch(Rectangle((x0, y0), zb - x0, y1 - y0, fc=FILL1, ec="none", zorder=0))
    ax.add_patch(Rectangle((zb, y0), x1 - zb, y1 - y0, fc=second, ec="none", zorder=0))
    ax.plot([zb, zb], [y0, y1], color=INK, lw=1.8, zorder=2)


def axis_key(ax, ox, oy, s=0.7, size=15):
    """x up, z to the right, y out of the page."""
    arrow(ax, (ox, oy), (ox + s, oy), color=GRAY, lw=1.4, ms=11)
    arrow(ax, (ox, oy), (ox, oy + s), color=GRAY, lw=1.4, ms=11)
    lab(ax, ox + s + 0.2, oy, "z", size=size, color=GRAY)
    lab(ax, ox, oy + s + 0.22, "x", size=size, color=GRAY)
    dot_out(ax, ox, oy, r=0.1, color=GRAY, lw=1.4)
    lab(ax, ox - 0.3, oy - 0.26, "y", size=size, color=GRAY)


def triad(ax, x, y, sub, h_out, k_dir, e_len=0.95, size=19, e_left=True):
    """E up along x (teal), H out of or into the page (purple), and the
    direction of travel (navy) of one wave."""
    arrow(ax, (x, y), (x, y + e_len), color=TEAL, lw=2.8, ms=18, z=4)
    vec(ax, x - 0.42 if e_left else x + 0.2, y + e_len - 0.2, "E", sub, size=size, color=TEAL,
        ha="right" if e_left else "left")
    (dot_out if h_out else cross_in)(ax, x, y - 0.42, r=0.17)
    vec(ax, x - 0.5 if e_left else x + 0.3, y - 0.46, "H", sub, size=size, color=PURPLE,
        ha="right" if e_left else "left")
    arrow(ax, (x + 0.35 * k_dir, y + 0.1), (x + 1.35 * k_dir, y + 0.1), color=NAVY, lw=2.4, ms=17, z=4)


# ---------------------------------------------------------------------------
def geometry():
    """Incident, reflected, and transmitted waves at a boundary at z = 0, each
    with its E (teal, along x), H (purple, along y), and direction of travel
    (navy). Position and the arrow tell the three waves apart."""
    X0, X1, Y0, Y1 = -6.6, 5.0, -1.95, 1.95
    fig, ax = frame((10.0, 3.4), (X0, X1), (Y0, Y1))
    media(ax, X0, X1, Y0, Y1)
    ax.text(-1.75, 1.6, "medium 1:  ε₁, μ₁, η₁", fontsize=17, color=GRAY, ha="center", va="center")
    ax.text(2.6, 1.6, "medium 2:  ε₂, μ₂, η₂", fontsize=17, color=GRAY, ha="center", va="center")
    lab(ax, 0.12, Y0 + 0.24, "z = 0", size=17, color=GRAY, ha="left")

    k1, k2 = 2 * np.pi / 1.7, 2 * np.pi / 1.2       # the shorter wavelength is in medium 2

    def wave(x0, x1, y, k, amp):
        x = np.linspace(x0, x1, 300)
        ax.plot(x, y + amp * np.sin(k * (x - x0)), color=FADE, lw=2.2, zorder=1)

    yi, yr, yt = 0.5, -1.25, -0.45
    wave(-3.3, -0.15, yi + 0.1, k1, 0.3)
    triad(ax, -5.4, yi, "i", True, +1, e_len=1.0, size=21)
    ax.text(-4.35, yi + 0.47, "incident", fontsize=17, color=NAVY, ha="center", va="center")

    wave(-3.3, -0.15, yr + 0.1, k1, 0.17)
    triad(ax, -4.0, yr, "r", False, -1, e_len=0.75, e_left=False, size=21)
    ax.text(-5.05, yr + 0.47, "reflected", fontsize=17, color=NAVY, ha="center", va="center")

    wave(3.45, 4.8, yt + 0.1, k2, 0.25)
    triad(ax, 1.05, yt, "t", True, +1, e_len=0.9, size=21)
    ax.text(2.42, yt + 0.47, "transmitted", fontsize=16, color=NAVY, ha="center", va="center")

    axis_key(ax, 3.9, -1.45, s=0.55, size=15)
    save(fig, "L38-geometry.svg")


def wave_panel(which):
    """One wave's E, H, and direction of travel, with x up, z to the right,
    and y out of the page. The reflected wave travels toward −z, so its H
    points into the page."""
    fig, ax = frame((4.2, 2.45), (-2.4, 2.4), (-0.95, 1.85))
    k_dir = -1 if which == "r" else +1
    h_out = which != "r"
    arrow(ax, (0, 0), (0, 1.5), color=TEAL, lw=3.2, ms=22, z=4)
    vec(ax, -0.55, 1.3, "E", which, size=23, color=TEAL, ha="right")
    arrow(ax, (0, 0), (1.6 * k_dir, 0), color=NAVY, lw=2.8, ms=20, z=4)
    lab(ax, 1.95 * k_dir, 0.02, "k̂", size=22, color=NAVY, bold=True, italic=False)
    (dot_out if h_out else cross_in)(ax, 0, 0, r=0.2, lw=2.4)
    vec(ax, -0.32 * k_dir, -0.5, "H", which, size=23, color=PURPLE,
        ha="right" if k_dir > 0 else "left")
    ax.text(0.38 * k_dir, -0.55, "out of the page" if h_out else "into the page",
            fontsize=15, color=PURPLE, ha="left" if k_dir > 0 else "right", va="center")
    save(fig, f"L38-wave-{which}.svg")


def loop():
    """The thin loop (purple) of width W and height h that straddles the
    boundary. The boundary is the plane z = 0, so the loop's long sides run
    along x, tangent to it, with the tangential field (teal) on each side."""
    X0, X1, Y0, Y1 = -3.2, 3.2, -1.95, 1.95
    fig, ax = frame((6.4, 3.9), (X0, X1), (Y0, Y1))
    media(ax, X0, X1, Y0, Y1)
    lab(ax, -2.2, 1.62, "medium 1", size=15, color=GRAY, italic=False)
    lab(ax, 2.2, 1.62, "medium 2", size=15, color=GRAY, italic=False)
    h2, w2 = 0.55, 1.2
    ax.add_patch(Rectangle((-h2, -w2), 2 * h2, 2 * w2, fc=PFILL, ec=PURPLE, lw=2.6, alpha=0.9, zorder=3))
    # the direction we go around the loop: up in medium 1, down in medium 2
    arrow(ax, (-h2, -0.2), (-h2, 0.25), color=PURPLE, lw=2.6, ms=20, z=5)
    arrow(ax, (h2, 0.2), (h2, -0.25), color=PURPLE, lw=2.6, ms=20, z=5)
    # tangential fields
    arrow(ax, (-1.35, -0.75), (-1.35, 0.75), color=TEAL, lw=2.8, ms=19, z=4)
    lab(ax, -2.05, 0.1, "E", "t1", size=20, color=TEAL)
    arrow(ax, (1.35, -0.5), (1.35, 0.5), color=TEAL, lw=2.8, ms=19, z=4)
    lab(ax, 1.75, 0.1, "E", "t2", size=20, color=TEAL, ha="left")
    # dimensions
    dim(ax, (-2.55, -w2), (-2.55, w2))
    lab(ax, -2.8, 0.0, "W", size=18, color=GRAY)
    dim(ax, (-h2, -w2 - 0.3), (h2, -w2 - 0.3))
    lab(ax, 0.75, -w2 - 0.32, "h", size=18, color=GRAY, ha="left")
    for y in (-w2, w2):
        ax.plot([-2.7, -h2 - 0.08], [y, y], color=GRAY, lw=0.8, ls=":", zorder=2)
    axis_key(ax, 2.3, -1.45, s=0.55, size=14)
    save(fig, "L38-loop.svg")


def tl_panel(kind):
    """The transmission-line picture, one panel each. On the line V (teal) and
    I (purple) are continuous at the load ZL. At the boundary E (teal) and H
    (purple) are continuous, and medium 2 is the load."""
    fig, ax = frame((5.2, 2.9), (-4.2, 2.6), (-1.5, 1.75))
    if kind == "line":
        for y in (0.6, -0.6):
            ax.plot([-3.9, 0.0], [y, y], color=NAVY, lw=2.4, solid_capstyle="round", zorder=3)
        ax.plot([0, 0.9, 0.9], [0.6, 0.6, 0.38], color=NAVY, lw=2.4, zorder=3)
        ax.plot([0, 0.9, 0.9], [-0.6, -0.6, -0.38], color=NAVY, lw=2.4, zorder=3)
        ax.add_patch(Rectangle((0.6, -0.38), 0.6, 0.76, fc="white", ec=NAVY, lw=2.2, zorder=4))
        lab(ax, 1.45, 0.0, "Z", "L", size=20, color=INK, ha="left")
        lab(ax, -3.1, 0.0, "Z", "0", size=20, color=INK)
        ax.plot([0, 0], [-1.05, 1.05], color=GRAY, lw=1.0, ls=":", zorder=2)
        dim(ax, (-0.35, -0.52), (-0.35, 0.52), color=TEAL, lw=2.0)
        lab(ax, -0.62, 0.0, "V", size=21, color=TEAL, ha="right")
        arrow(ax, (-1.9, 0.6), (-1.15, 0.6), color=PURPLE, lw=3.0, ms=20, z=5)
        lab(ax, -1.5, 1.08, "I", size=21, color=PURPLE)
        lab(ax, 0.0, -1.28, "z = 0", size=15, color=GRAY)
    else:
        media(ax, -4.2, 2.6, -1.5, 1.75)
        lab(ax, -3.1, 0.0, "η", "1", size=21, color=INK, italic=False)
        lab(ax, 1.55, 0.0, "η", "2", size=21, color=INK, italic=False, ha="left")
        arrow(ax, (-0.45, -0.55), (-0.45, 0.55), color=TEAL, lw=2.8, ms=19, z=4)
        vec(ax, -0.7, 0.0, "E", size=21, color=TEAL, ha="right")
        dot_out(ax, -1.5, 0.75, r=0.17)
        vec(ax, -1.5, 1.18, "H", size=21, color=PURPLE)
        lab(ax, 0.12, -1.28, "z = 0", size=15, color=GRAY, ha="left")
    save(fig, f"L38-tl-{kind}.svg")


def example():
    """The worked example at z = 0: the electric fields (teal arrows, to
    scale) and the magnetic fields (purple) of the three waves. On each row
    the two values in medium 1 add to the value in medium 2."""
    eta2 = ETA0 / np.sqrt(2.0)
    G = (eta2 - ETA0) / (eta2 + ETA0)
    T = 1 + G
    hi, hr, ht = 1e3 / ETA0, -G * 1e3 / ETA0, T * 1e3 / eta2
    X0, X1, Y0, Y1 = -4.3, 2.9, -2.35, 2.4
    fig, ax = frame((6.2, 4.1), (X0, X1), (Y0, Y1))
    media(ax, X0, X1, Y0, Y1)
    lab(ax, -2.15, 2.1, "air", size=15, color=GRAY, italic=False)
    ax.text(1.45, 2.1, "εᵣ = 2", fontsize=15, color=GRAY, ha="center", va="center")
    s, yb = 1.45, 0.25                                # V/m to drawing units; E baseline
    for x, e, name in ((-3.25, 1.0, "i"), (-1.75, G, "r"), (1.2, T, "t")):
        ax.plot([x - 0.35, x + 0.35], [yb, yb], color=METAL, lw=1.2, zorder=2)
        arrow(ax, (x, yb), (x, yb + s * e), color=TEAL, lw=3.0, ms=18 if abs(e) > 0.5 else 12, z=4)
    lab(ax, -2.9, yb + 0.75, "1.000", size=16, color=TEAL, ha="left", italic=False)
    lab(ax, -1.45, yb - 0.16, f"−{abs(G):.3f}", size=16, color=TEAL, ha="left", italic=False)
    lab(ax, 1.55, yb + 0.62, f"{T:.3f}", size=16, color=TEAL, ha="left", italic=False)
    vec(ax, -3.9, yb + 1.6, "E", size=18, color=TEAL)
    ax.text(-3.62, yb + 1.6, "(V/m)", fontsize=14, color=TEAL, ha="left", va="center")
    yh = -1.55
    for x, v in ((-3.25, hi), (-1.75, hr), (1.2, ht)):
        dot_out(ax, x, yh, r=0.17)
    lab(ax, -2.95, yh, f"{hi:.2f}", size=16, color=PURPLE, ha="left", italic=False)
    lab(ax, -1.45, yh, f"{hr:.3f}", size=16, color=PURPLE, ha="left", italic=False)
    lab(ax, 1.5, yh, f"{ht:.2f}", size=16, color=PURPLE, ha="left", italic=False)
    vec(ax, -3.9, yh + 0.62, "H", size=18, color=PURPLE)
    ax.text(-3.62, yh + 0.62, "(mA/m)", fontsize=14, color=PURPLE, ha="left", va="center")
    for x, t in ((-3.25, "incident"), (-1.6, "reflected"), (1.2, "transmitted")):
        ax.text(x, Y0 + 0.2, t, fontsize=13, color=GRAY, ha="center", va="center")
    save(fig, "L38-example.svg")


def standing():
    """The envelope of |E| for the worked example, air into εr2 = 2, in units
    of |E0|. Medium 1 holds a standing wave between Emax and Emin (purple);
    medium 2 holds one traveling wave, so its envelope is flat."""
    G = (1 - np.sqrt(2.0)) / (1 + np.sqrt(2.0))
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    u1 = np.linspace(-1.2, 0, 700)
    e1 = np.abs(1 + G * np.exp(1j * 4 * np.pi * u1))
    ax.add_patch(Rectangle((0, 0), 0.45, 1.5, fc=FILL2, ec="none", zorder=0))
    ax.axvline(0, color=INK, lw=1.8)
    for lev in (1 + abs(G), 1 - abs(G)):
        ax.plot([-1.2, 0], [lev, lev], color=PURPLE, lw=1.6, ls=(0, (5, 4)), zorder=2)
    ax.plot(u1, e1, color=TEAL, lw=3.0, zorder=3)
    ax.plot([0, 0.45], [1 + G, 1 + G], color=TEAL, lw=3.0, zorder=3)
    lab(ax, -1.02, 1 + abs(G) + 0.09, "E", "max", size=17, color=PURPLE)
    lab(ax, -1.02, 1 - abs(G) - 0.1, "E", "min", size=17, color=PURPLE)
    ax.text(0.225, 0.97, "|E|", fontsize=18, color=TEAL, ha="center", va="center", fontweight="bold")
    dim(ax, (-0.5, 0.62), (0.0, 0.62))
    lab(ax, -0.25, 0.5, "λ₁ / 2", size=15, color=GRAY, italic=False)
    ax.text(-0.6, 0.1, "medium 1", fontsize=14, color=GRAY, ha="center", va="center")
    ax.text(0.225, 0.1, "medium 2", fontsize=14, color=GRAY, ha="center", va="center")
    ax.set_xlim(-1.2, 0.45); ax.set_ylim(0, 1.42)
    ax.set_xticks([-1.0, -0.75, -0.5, -0.25, 0, 0.25])
    ax.set_xticklabels(["−1", "−0.75", "−0.5", "−0.25", "0", "0.25"])
    ax.set_yticks([0, 0.5, 1.0])
    ax.set_xlabel("z / λ₁", color=GRAY, fontsize=15)
    ax.set_ylabel("|E| / |E₀|", color=GRAY, fontsize=15)
    style(ax)
    save(fig, "L38-standing.svg")


def volume():
    """Poynting's theorem: the vector S (teal) carries power in through the
    closed surface (purple) of a volume, where it raises the stored energy w
    or becomes heat."""
    fig, ax = frame((6.0, 4.3), (-3.6, 3.6), (-2.6, 2.6))
    t = np.linspace(0, 2 * np.pi, 400)
    r = 1.75 + 0.16 * np.cos(3 * t + 0.5) + 0.1 * np.sin(2 * t)
    xs, ys = 1.12 * r * np.cos(t), 0.86 * r * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([xs, ys]), closed=True, fc=PFILL, ec=PURPLE, lw=2.6, zorder=2))
    for a in np.radians([20, 80, 140, 200, 262, 318]):
        i = int(np.argmin(np.abs(t - a)))
        p = np.array([xs[i], ys[i]])
        d = p / np.linalg.norm(p)
        arrow(ax, p + 1.25 * d, p + 0.12 * d, color=TEAL, lw=2.8, ms=19, z=4)
    vec(ax, 3.25, 1.55, "S", size=22, color=TEAL)
    lab(ax, -2.35, -1.5, "S", size=21, color=PURPLE)
    lab(ax, 0.95, -0.8, "V", size=19, color=GRAY)
    ax.text(-0.15, 0.3, "stored:  w", fontsize=17, color=INK, ha="center", va="center")
    ax.text(-0.15, -0.35, "heat:  σE²", fontsize=17, color=INK, ha="center", va="center")
    save(fig, "L38-volume.svg")


def savg():
    """E(t) (teal) and H(t) (purple) of a plane wave at one point, in phase,
    and their product S(t) (navy), which swings at 2ω between zero and its
    peak. Its average over a period is half the peak."""
    fig, axs = plt.subplots(2, 1, figsize=(6.2, 4.5), sharex=True,
                            gridspec_kw=dict(height_ratios=[1, 1.15], hspace=0.22))
    t = np.linspace(0, 2, 600)                          # t / T
    c = np.cos(2 * np.pi * t)
    a = axs[0]
    a.axhline(0, color=RULE, lw=1.0)
    a.plot(t, c, color=TEAL, lw=2.8)
    a.plot(t, 0.6 * c, color=PURPLE, lw=2.8)
    a.text(2.04, 1.0, "E", fontsize=18, color=TEAL, fontweight="bold", ha="left", va="center")
    a.text(2.04, 0.45, "H", fontsize=18, color=PURPLE, fontweight="bold", ha="left", va="center")
    a.set_ylim(-1.2, 1.35); a.set_yticks([])
    b = axs[1]
    b.fill_between(t, 0, c ** 2, color=NAVY, alpha=0.1, lw=0)
    b.plot(t, c ** 2, color=NAVY, lw=2.8)
    b.plot([0, 2], [0.5, 0.5], color=NAVY, lw=1.6, ls=(0, (5, 4)))
    b.text(1.0, 1.16, "S = E H", fontsize=17, color=NAVY, ha="center", va="center", fontweight="bold")
    b.text(2.03, 0.5, "average", fontsize=15, color=NAVY, ha="left", va="center")
    b.set_ylim(0, 1.32); b.set_yticks([0, 0.5, 1.0]); b.set_yticklabels(["0", "½", "1"])
    b.set_xticks([0, 0.5, 1, 1.5, 2]); b.set_xticklabels(["0", "0.5", "1", "1.5", "2"])
    b.set_xlabel("t / T", color=GRAY, fontsize=15)
    b.set_xlim(0, 2)
    for x in axs:
        style(x)
    a.spines["left"].set_visible(False)
    a.tick_params(bottom=False)
    save(fig, "L38-savg.svg")


def power():
    """The incident power density splits at the boundary into a reflected and
    a transmitted part. The widths are not to scale, but the two parts add to
    the incident width: the boundary keeps nothing."""
    X0, X1, Y0, Y1 = -6.6, 5.6, -1.6, 1.75
    fig, ax = frame((10.0, 3.0), (X0, X1), (Y0, Y1))
    media(ax, X0, X1, Y0, Y1)
    lab(ax, -5.6, -1.1, "η", "1", size=21, color=GRAY, italic=False)
    lab(ax, 4.6, -1.1, "η", "2", size=21, color=GRAY, italic=False)

    def band(x0, x1, y, w, head=0.55):
        s = 1 if x1 > x0 else -1
        pts = [(x0, y - w / 2), (x1 - s * head, y - w / 2), (x1 - s * head, y - w / 2 - 0.16),
               (x1, y), (x1 - s * head, y + w / 2 + 0.16), (x1 - s * head, y + w / 2), (x0, y + w / 2)]
        ax.add_patch(Polygon(pts, closed=True, fc=NAVY, ec="none", alpha=0.78, zorder=3))

    wi, wr = 1.2, 0.3
    wt = wi - wr
    band(-5.6, -0.2, 0.6, wi)
    band(-0.2, -4.6, -0.95, wr, head=0.45)
    band(0.2, 4.6, 0.6 - wr / 2, wt)
    lab(ax, -5.95, 0.6, "S", "i", size=22, color=NAVY)
    lab(ax, -4.95, -0.95, "S", "r", size=22, color=NAVY)
    lab(ax, 4.9, 0.45, "S", "t", size=22, color=NAVY)
    save(fig, "L38-power.svg")


def pec():
    """|E| (teal) and |H| (purple, dashed) in front of a perfect conductor at
    z = 0, in units of E0 and E0/η1."""
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    u = np.linspace(-1.1, 0, 600)                   # z / λ1
    e = 2 * np.abs(np.sin(2 * np.pi * u))
    h = 2 * np.abs(np.cos(2 * np.pi * u))
    ax.add_patch(Rectangle((0, 0), 0.16, 2.6, fc=PEC, ec="none"))
    ax.axvline(0, color=INK, lw=1.8)
    ax.plot(u, h, color=PURPLE, lw=2.6, ls=(0, (5, 3)))
    ax.plot(u, e, color=TEAL, lw=3.0)
    ax.text(-0.25, 2.14, "|E|", color=TEAL, fontsize=18, ha="center", fontweight="bold")
    ax.text(-0.5, 2.14, "|H|", color=PURPLE, fontsize=18, ha="center", fontweight="bold")
    ax.text(0.08, 1.2, "conductor", rotation=90, ha="center", va="center", fontsize=14, color=GRAY)
    ax.set_xlim(-1.1, 0.16); ax.set_ylim(0, 2.45)
    ax.set_xticks([-1.0, -0.75, -0.5, -0.25, 0])
    ax.set_xticklabels(["−1", "−0.75", "−0.5", "−0.25", "0"])
    ax.set_yticks([0, 1, 2])
    ax.set_xlabel("z / λ₁", color=GRAY, fontsize=15)
    ax.set_ylabel("|E| / E₀,   |H| η₁ / E₀", color=GRAY, fontsize=15)
    style(ax)
    save(fig, "L38-pec.svg")


def surface_current():
    """At the wall: the normal n̂ points from the conductor into medium 1,
    along −z. H (purple) just outside the wall points out of the page, along
    y. Their cross product, the surface current Js (navy), runs up the wall,
    along x."""
    X0, X1, Y0, Y1 = -4.4, 1.9, -1.75, 2.05
    fig, ax = frame((6.3, 3.8), (X0, X1), (Y0, Y1))
    media(ax, X0, X1, Y0, Y1, second=PEC)
    lab(ax, -3.4, 1.72, "medium 1", size=15, color=GRAY, italic=False)
    ax.text(0.95, 1.72, "conductor", fontsize=15, color=GRAY, ha="center", va="center")
    ax.text(0.95, 0.0, "E = 0\nH = 0", fontsize=16, color=GRAY, ha="center", va="center",
            linespacing=1.5)
    # the normal
    arrow(ax, (0, -1.0), (-1.2, -1.0), color=GRAY, lw=2.4, ms=18, z=4)
    vec(ax, -1.45, -1.0, "n̂", size=21, color=GRAY, ha="right")
    # H just outside the wall
    for y in (0.95, 0.15):
        dot_out(ax, -0.75, y, r=0.18)
    vec(ax, -1.15, 0.55, "H", "1", size=21, color=PURPLE, ha="right")
    # the surface current, on the wall
    arrow(ax, (0, -0.35), (0, 1.55), color=NAVY, lw=4.6, ms=26, z=5)
    vec(ax, 0.2, 1.42, "J", "s", size=21, color=NAVY, ha="left")
    axis_key(ax, -3.7, -1.3, s=0.6, size=14)
    save(fig, "L38-surface-current.svg")


def seawater():
    """Air to seawater at 1 MHz. Left: of the incident power, 99.0% reflects
    and 1.0% enters the water (the arrows are not to scale). Right: the field
    that enters decays with depth, to 1/e at the skin depth δ = 25 cm."""
    mu0, e0 = 4e-7 * np.pi, 8.8541878128e-12
    f, sig, er = 1e6, 4.0, 81.0
    w = 2 * np.pi * f
    eta2 = np.sqrt(1j * w * mu0 / (sig + 1j * w * er * e0))
    G = (eta2 - ETA0) / (eta2 + ETA0)
    refl = abs(G) ** 2
    delta = 1 / np.sqrt(np.pi * f * mu0 * sig)          # m
    fig = plt.figure(figsize=(10.0, 2.9))
    ax = fig.add_axes([0.0, 0.0, 0.5, 1.0])
    ax.set_aspect("equal"); ax.axis("off")
    X0, X1, Y0, Y1 = -4.3, 2.8, -1.75, 1.75
    ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1)
    media(ax, X0, X1, Y0, Y1)
    lab(ax, -3.75, 1.38, "air", size=17, color=GRAY, italic=False)
    lab(ax, 1.5, 1.38, "seawater", size=17, color=GRAY, italic=False)
    arrow(ax, (-3.1, 0.75), (-0.2, 0.75), color=NAVY, lw=5.0, ms=28, z=4)
    arrow(ax, (-0.2, -0.75), (-3.1, -0.75), color=NAVY, lw=4.8, ms=28, z=4)
    arrow(ax, (0.25, 0.0), (1.6, 0.0), color=NAVY, lw=1.6, ms=14, z=4)
    lab(ax, -1.7, 1.22, "100%", size=20, color=NAVY, italic=False)
    lab(ax, -1.7, -1.24, f"{100 * refl:.1f}%", size=20, color=NAVY, italic=False)
    lab(ax, 0.95, 0.45, f"{100 * (1 - refl):.1f}%", size=20, color=NAVY, italic=False)

    b = fig.add_axes([0.62, 0.26, 0.36, 0.7])
    z = np.linspace(0, 100, 400)                        # cm
    d = 100 * delta
    b.plot(z, np.exp(-z / d), color=TEAL, lw=3.0)
    b.plot([d, d], [0, np.exp(-1)], color=PURPLE, lw=1.8, ls=(0, (5, 4)))
    b.plot([0, d], [np.exp(-1), np.exp(-1)], color=PURPLE, lw=1.8, ls=(0, (5, 4)))
    b.plot(d, np.exp(-1), "o", color=PURPLE, ms=8, zorder=5)
    b.text(d + 3, np.exp(-1) + 0.08, f"δ = {d:.0f} cm", fontsize=19, color=PURPLE, ha="left", va="center")
    b.text(9, 0.93, "|E|", fontsize=20, color=TEAL, fontweight="bold", ha="left", va="center")
    b.set_xlim(0, 100); b.set_ylim(0, 1.05)
    b.set_xticks([0, 25, 50, 75, 100]); b.set_yticks([0, 0.5, 1.0])
    b.set_yticklabels(["0", "0.5", "1"])
    b.set_xlabel("depth z (cm)", color=GRAY, fontsize=17)
    b.set_ylabel("|E| / |E(0)|", color=GRAY, fontsize=17)
    style(b, size=16)
    save(fig, "L38-seawater.svg")


if __name__ == "__main__":
    geometry()
    for which in ("i", "r", "t"):
        wave_panel(which)
    loop()
    tl_panel("line")
    tl_panel("boundary")
    example()
    standing()
    volume()
    savg()
    power()
    pec()
    surface_current()
    seawater()
