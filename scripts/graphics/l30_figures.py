#!/usr/bin/env python3
"""L30 figures: Ampere's law for the coax, the current sheet, the solenoid, and
the toroid, and the flux that gives the coaxial inductance.

    L30-coax-inner.svg      the coax in cross section, with the Amperian
                            circle inside the inner conductor
    L30-coax-between.svg    the circle between the conductors
    L30-coax-outer.svg      the circle outside the shield
    L30-rg58.svg            the worked example: H against radius in RG-58
                            for 1 A
    L30-sheet-strips.svg    edge view of a current sheet: two strips at ±y,
                            their fields at a point above, and the sum
    L30-sheet.svg           the sheet with a rectangular Amperian path
                            through it
    L30-solenoid-symmetry.svg
                            side section of a long solenoid, with one
                            rectangle outside the coil and one inside it,
                            neither enclosing a current
    L30-solenoid.svg        the rectangle with one long side inside the coil
    L30-finite-solenoid.svg a finite solenoid with one slice dz′ at z′ and
                            the field point z on the axis
    L30-lab-solenoid.svg    the worked example: B on the axis of a 10 cm coil
    L30-toroid.svg          top view of a toroid with a circular Amperian
                            path in the core
    L30-coax-flux.svg       a long section of the coax, with the strip
                            between the conductors that the flux crosses
    L30-plates-problem.svg  the example problem: two plates in cross section

Module 3's convention, as in l29_figures.py: the field H or B is teal, and the
Amperian path (or the strip of current, or the surface the flux crosses) is
purple. A current is navy, with a dot for out of the page and a cross for
into it. Most figures sit beside a step column, so each is drawn on a small
canvas with large type and room to write on.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l30_figures.py   ->   book/extras/viz/img/L30-*.svg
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
from l18_figures import lab, vec, arrow, save  # noqa: E402
from l29_figures import frame, style, wire, phihat  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the Amperian path, a strip of current, or the surface S
TEAL = "#0b6b7d"      # H or B
FADE = "#b9c2cc"
FILL = "#e3edf6"      # dielectric, core, or the surface inside a path
PINK = "#f6dcdd"      # a conductor carrying current
BAND = "#e7a9ac"      # the part of the current a path encloses
METAL = "#9aa8b6"
RULE = "#c7d2e0"


def dim(ax, p0, p1, color=GRAY, lw=1.1):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="<->", color=color, lw=lw, shrinkA=0, shrinkB=0))


def ienc0(ax, x, y, size=15, color=GRAY):
    """The label I_encl = 0, centered near (x, y), with a real subscript."""
    ax.annotate("I", (x, y), xytext=(-size * 1.6, 0), textcoords="offset points",
                fontsize=size, color=color, ha="right", va="center", fontstyle="italic")
    ax.annotate("encl", (x, y), xytext=(-size * 1.6 + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va="center")
    ax.annotate("= 0", (x, y), xytext=(size * 0.55, 0), textcoords="offset points",
                fontsize=size, color=color, ha="left", va="center")


def loop_rect(ax, x0, x1, y0, y1, color=PURPLE, lw=2.6, fill=FILL, ms=22, alpha=1.0, z=2):
    """A rectangular path, traversed counterclockwise, with a head on each
    long side."""
    ax.add_patch(Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True,
                         fc=fill, ec=color, lw=lw, alpha=alpha, zorder=z))
    xm = (x0 + x1) / 2
    arrow(ax, (xm - 0.05, y0), (xm + 0.05, y0), color=color, lw=0.1, ms=ms, alpha=alpha, z=z + 2)
    arrow(ax, (xm + 0.05, y1), (xm - 0.05, y1), color=color, lw=0.1, ms=ms, alpha=alpha, z=z + 2)


def axis_key(ax, x, y, right="y", up="z", out="x", L=0.5, size=15):
    """Two axes in the page and one out of it."""
    arrow(ax, (x, y), (x + L, y), color=GRAY, lw=1.2, ms=11)
    arrow(ax, (x, y), (x, y + L), color=GRAY, lw=1.2, ms=11)
    lab(ax, x + L + 0.16, y, right, size=size, color=GRAY)
    lab(ax, x, y + L + 0.18, up, size=size, color=GRAY)
    ax.add_patch(Circle((x, y), 0.085, fc="white", ec=GRAY, lw=1.1, zorder=6))
    ax.add_patch(Circle((x, y), 0.028, fc=GRAY, ec="none", zorder=7))
    lab(ax, x - 0.2, y - 0.2, out, size=size, color=GRAY)


# ---------------------------------------------------------------------------
def coax_panel(kind):
    """The coax in cross section with one Amperian circle (purple). The inner
    conductor carries I out of the page and the shield carries it back."""
    fig, ax = frame((4.6, 4.2), (-2.3, 2.5), (-2.15, 2.25))
    a, b, t = 0.72, 1.4, 0.16
    ax.add_patch(Circle((0, 0), b + t, fc=METAL, ec=INK, lw=1.2))
    ax.add_patch(Circle((0, 0), b, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), a, fc=PINK, ec=INK, lw=1.2))
    for ang in np.radians(np.arange(0, 360, 45)):
        wire(ax, (b + t / 2) * np.cos(ang), (b + t / 2) * np.sin(ang), out=False, r=0.1, z=4)
    rg = {"inner": 0.5, "between": 1.05, "outer": 1.95}[kind]
    if kind == "inner":
        ax.add_patch(Circle((0, 0), rg, fc=BAND, ec="none", zorder=2))
    ax.add_patch(Circle((0, 0), rg, fc="none", ec=PURPLE, lw=2.8, ls=(0, (4, 2.2)), zorder=5))
    wire(ax, 0, 0, r=0.13, z=6)
    if kind != "outer":
        n = 3 if kind == "inner" else 4
        L = 0.36 if kind == "inner" else 0.62
        for th in np.radians(np.arange(n) * 360 / n + (150 if kind == "inner" else 100)):
            p = rg * np.array([np.cos(th), np.sin(th)])
            arrow(ax, p - 0.5 * L * phihat(p), p + 0.5 * L * phihat(p), color=TEAL, lw=2.2, ms=16, z=7)
    ang = np.radians(40)
    tip = np.array([rg * np.cos(ang), rg * np.sin(ang)])
    if kind == "outer":
        lab(ax, tip[0] + 0.14, tip[1] + 0.2, "ρ", size=20, color=PURPLE, ha="left")
    else:
        ax.plot([tip[0], 1.62], [tip[1], 1.62 * np.tan(ang)], color=PURPLE, lw=1.0, ls=":", zorder=8)
        lab(ax, 1.72, 1.62 * np.tan(ang) + 0.2, "ρ", size=20, color=PURPLE, ha="left")
    lab(ax, -1.85, -1.75, "a", size=17, color=INK)
    ax.plot([-1.72, -a * np.cos(np.radians(52))], [-1.62, -a * np.sin(np.radians(52))], color=INK, lw=0.9, zorder=8)
    lab(ax, 1.9, -1.75, "b", size=17, color=INK)
    ax.plot([1.78, b * np.cos(np.radians(-48))], [-1.62, b * np.sin(np.radians(-48))], color=INK, lw=0.9, zorder=8)
    save(fig, f"L30-coax-{kind}.svg")


def rg58():
    """The worked example: H against radius in RG-58 carrying 1 A."""
    a, b = 0.405, 1.475                                  # mm
    Ha = 1 / (2 * np.pi * a * 1e-3)
    fig, ax = plt.subplots(figsize=(6.0, 4.1))
    ax.axvspan(0, a, color=PINK, alpha=0.8, lw=0)
    ax.axvspan(a, b, color=FILL, alpha=0.9, lw=0)
    ax.axvspan(b, b + 0.09, color=METAL, alpha=0.8, lw=0)
    r1 = np.linspace(0, a, 30); r2 = np.linspace(a, b, 200)
    ax.plot(r1, Ha * r1 / a, color=NAVY, lw=2.0, ls=(0, (4, 2)))
    ax.plot(r2, Ha * a / r2, color=TEAL, lw=3.0)
    ax.plot([b, b], [Ha * a / b, 0], color=TEAL, lw=1.4, ls=":")
    ax.plot([b, 2.2], [0, 0], color=TEAL, lw=3.0, clip_on=False, zorder=5)
    ax.plot([a], [Ha], "o", color=TEAL, ms=10, zorder=6)
    ax.plot([b], [Ha * a / b], "o", color=TEAL, ms=10, zorder=6)
    ax.text(a + 0.09, Ha + 5, "393 A/m", fontsize=17, color=TEAL, fontweight="bold", va="bottom")
    ax.text(b + 0.14, Ha * a / b + 12, "108 A/m", fontsize=17, color=TEAL, fontweight="bold", va="bottom")
    ax.text(1.86, 22, "0", fontsize=17, color=TEAL, fontweight="bold", ha="center")
    ax.set_xlim(0, 2.2); ax.set_ylim(0, 470)
    ax.set_xticks([0, a, b]); ax.set_xticklabels(["0", "a", "b"])
    ax.set_yticks([0, 100, 200, 300, 400])
    ax.set_xlabel("ρ", fontsize=18, fontstyle="italic", color=INK)
    ax.set_ylabel("H (A/m)", fontsize=17, color=INK)
    style(ax)
    ax.tick_params(axis="x", labelsize=18)
    save(fig, "L30-rg58.svg")


# ---------------------------------------------------------------------------
def sheet_strips():
    """Edge view of the sheet. Two strips at ±y (purple) give fields at P
    whose z parts cancel; the sum (teal) points along −y."""
    fig, ax = frame((6.0, 4.4), (-3.1, 3.1), (-1.25, 3.3))
    for x in np.arange(-2.8, 2.81, 0.4):
        wire(ax, x, 0, r=0.1, color=FADE if abs(abs(x) - 1.6) > 0.05 else PURPLE, z=4)
    s, h = 1.6, 1.7
    P = np.array([0.0, h])
    for sx in (s, -s):
        wire(ax, sx, 0, r=0.15, color=PURPLE, z=6)
        ax.plot([sx, 0], [0, h], color=GRAY, lw=1.1, ls="--")
        R = P - np.array([sx, 0.0])
        d = np.array([-R[1], R[0]]) / np.hypot(*R)           # x̂ × R̂, turned 90° counterclockwise
        arrow(ax, P, P + 0.95 * d, color=TEAL, lw=1.6, ms=14, z=5)
    d1 = np.array([-h, s]) / np.hypot(s, h)
    tot = 2 * 0.95 * d1[0]
    ax.plot([0.95 * d1[0], tot], [h + 0.95 * d1[1], h], color=GRAY, lw=0.9, ls=":")
    ax.plot([0.95 * d1[0], tot], [h - 0.95 * d1[1], h], color=GRAY, lw=0.9, ls=":")
    arrow(ax, P, (tot, h), color=TEAL, lw=3.0, ms=20, z=7)
    ax.add_patch(Circle(P, 0.07, fc=INK, ec="none", zorder=8))
    lab(ax, 0.25, h + 0.08, "P", size=18, color=INK, ha="left")
    vec(ax, tot - 0.15, h, "H", size=19, color=TEAL, ha="right")
    lab(ax, -s, -0.5, "−y", size=17, color=PURPLE)
    lab(ax, s, -0.5, "y", size=17, color=PURPLE)
    vec(ax, 1.25, 0.95, "R", size=17, color=GRAY)
    vec(ax, 2.75, -0.5, "J", "s", size=17, color=NAVY)
    axis_key(ax, 2.2, 2.3)
    save(fig, "L30-sheet-strips.svg")


def sheet():
    """The sheet and its rectangular Amperian path (purple), traversed
    counterclockwise. H (teal) runs along −y above and +y below."""
    fig, ax = frame((6.0, 4.0), (-3.1, 3.1), (-2.05, 2.05))
    x0, x1, hh = -1.4, 1.4, 1.05
    loop_rect(ax, x0, x1, -hh, hh)
    for x in np.arange(-2.8, 2.81, 0.4):
        wire(ax, x, 0, r=0.1, z=5)
    for x in (-1.75, -0.4, 0.95):
        arrow(ax, (x + 0.8, 1.6), (x, 1.6), color=TEAL, lw=2.2, ms=16)
        arrow(ax, (x, -1.6), (x + 0.8, -1.6), color=TEAL, lw=2.2, ms=16)
    vec(ax, 2.2, 1.6, "H", size=19, color=TEAL)
    vec(ax, 2.2, -1.6, "H", size=19, color=TEAL)
    dim(ax, (x0, 0.55), (x1, 0.55))
    lab(ax, 0.75, 0.75, "w", size=17, color=GRAY)
    lab(ax, x1 + 0.25, -0.75, "C", size=19, color=PURPLE)
    vec(ax, 2.75, 0.4, "J", "s", size=17, color=NAVY)
    axis_key(ax, -2.85, 0.5, L=0.45)
    save(fig, "L30-sheet.svg")


# ---------------------------------------------------------------------------
def turns(ax, xs, R, r=0.12):
    for x in xs:
        wire(ax, x, R, r=r, z=5)
        wire(ax, x, -R, out=False, r=r, z=5)


def solenoid_symmetry():
    """A long solenoid cut along its axis. One rectangle lies outside the
    coil and one inside; neither encloses a current."""
    fig, ax = frame((12.4, 3.3), (-7.4, 7.4), (-1.75, 2.15))
    R = 0.95
    turns(ax, np.arange(-6.75, 6.76, 0.5), R, r=0.13)
    loop_rect(ax, -5.0, -1.5, -0.55, 0.55, lw=2.2, ms=18)
    loop_rect(ax, 1.5, 5.0, 1.4, 1.95, lw=2.2, ms=18)
    for x in (-4.0, -2.5, 3.7, 5.6):
        y = 0.0
        arrow(ax, (x - 0.45, y), (x + 0.45, y), color=TEAL, lw=2.2, ms=16, z=6)
    vec(ax, 2.3, 0.0, "H", size=26, color=TEAL)
    ienc0(ax, -0.2, 0.0, size=21)
    ienc0(ax, 6.3, 1.68, size=21)
    lab(ax, 7.2, 0, "z", size=23, color=GRAY)
    vec(ax, -7.1, 1.62, "H", size=23, color=TEAL, ha="left")
    ax.text(-6.5, 1.62, "= 0 outside", fontsize=21, color=TEAL, ha="left", va="center")
    save(fig, "L30-solenoid-symmetry.svg")


def solenoid():
    """The Amperian rectangle (purple) with one long side inside the coil."""
    fig, ax = frame((6.0, 4.1), (-3.1, 3.1), (-1.6, 2.65))
    R = 0.9
    xs = np.arange(-2.7, 2.71, 0.45)
    x0, x1, yin, yout = -1.125, 1.125, 0.3, 1.75
    loop_rect(ax, x0, x1, yin, yout)
    turns(ax, xs, R, r=0.12)
    for x in (-2.35, -0.4, 1.55):
        arrow(ax, (x, -0.25), (x + 0.8, -0.25), color=TEAL, lw=2.2, ms=16)
    vec(ax, -1.95, 0.22, "H", size=19, color=TEAL)
    dim(ax, (x0, 2.15), (x1, 2.15))
    lab(ax, 0, 2.4, "w", size=17, color=GRAY)
    lab(ax, x1 + 0.28, 1.45, "C", size=19, color=PURPLE)
    vec(ax, -2.2, 1.55, "H", size=17, color=TEAL)
    ax.text(-1.98, 1.55, "= 0", fontsize=16, color=TEAL, ha="left", va="center")
    lab(ax, 2.95, -0.25, "z", size=17, color=GRAY)
    save(fig, "L30-solenoid.svg")


def finite_solenoid():
    """A coil from −ℓ/2 to ℓ/2. One slice (purple) at z′ holds n dz′ turns
    and adds dH (teal) at the field point z."""
    fig, ax = frame((6.0, 4.4), (-3.35, 3.35), (-2.35, 2.55))
    R, half = 1.05, 2.25
    ax.add_patch(Rectangle((-half, -R), 2 * half, 2 * R, fc=FILL, ec="none"))
    turns(ax, np.arange(-half + 0.225, half, 0.45), R, r=0.11)
    zp, dz = -0.9, 0.36
    ax.add_patch(Rectangle((zp - dz / 2, -R - 0.2), dz, 2 * R + 0.4, fc=PURPLE, ec=PURPLE,
                           alpha=0.3, lw=1.2, zorder=6))
    ax.plot([-3.2, 3.0], [0, 0], color=GRAY, lw=1.0, ls="--")
    lab(ax, 3.2, 0, "z", size=17, color=GRAY)
    zf = 1.1
    dim(ax, (zp, 0.32), (zf, 0.32))
    ax.text((zp + zf) / 2 + 0.1, 0.38, "u = z − z′", fontsize=15, color=GRAY, ha="center", va="bottom",
            fontstyle="italic")
    arrow(ax, (zf, 0), (zf + 0.85, 0), color=TEAL, lw=2.6, ms=18, z=7)
    ax.add_patch(Circle((zf, 0), 0.07, fc=INK, ec="none", zorder=8))
    lab(ax, zf, -0.3, "z", size=17, color=INK)
    vec(ax, zf + 0.6, -0.33, "dH", size=18, color=TEAL)
    ax.text(zp, R + 0.75, "n dz′ turns", fontsize=16, color=PURPLE, ha="center", fontstyle="italic")
    lab(ax, zp, -R - 0.5, "z′", size=17, color=PURPLE)
    for x, t in ((-half, "−ℓ/2"), (half, "ℓ/2")):
        ax.plot([x, x], [-R - 0.2, -R - 0.42], color=GRAY, lw=1.0)
        ax.text(x, -R - 0.7, t, fontsize=16, color=GRAY, ha="center", va="center")
    dim(ax, (-2.75, 0), (-2.75, R))
    lab(ax, -3.0, R / 2, "a", size=17, color=GRAY)
    save(fig, "L30-finite-solenoid.svg")


def lab_solenoid():
    """The worked example: B on the axis of a 500-turn, 10 cm coil at 2 A."""
    mu0, n, I, ell, a = 4e-7 * np.pi, 5000.0, 2.0, 0.10, 0.01
    z = np.linspace(-0.09, 0.09, 500)

    def B(zz):
        p, m = zz + ell / 2, zz - ell / 2
        return mu0 * n * I / 2 * (p / np.hypot(p, a) - m / np.hypot(m, a)) * 1e3     # mT

    fig, ax = plt.subplots(figsize=(6.0, 4.1))
    ax.axvspan(-5, 5, color=FILL, alpha=0.9, lw=0)
    B0 = mu0 * n * I * 1e3
    ax.axhline(B0, color=GRAY, lw=1.4, ls="--")
    ax.text(-8.8, B0 + 0.45, "μ₀nI = 12.6 mT", fontsize=15, color=GRAY, ha="left")
    ax.plot(z * 100, B(z), color=NAVY, lw=2.6)
    ax.plot([0], [B(0.0)], "o", color=TEAL, ms=11, zorder=5)
    ax.text(0, B(0.0) - 1.6, "12.3 mT", fontsize=17, color=TEAL, fontweight="bold", ha="center")
    ax.plot([5], [B(0.05)], "o", color=GRAY, ms=8, zorder=5)
    ax.text(5.4, B(0.05) + 0.2, "6.25 mT", fontsize=15, color=GRAY, ha="left")
    ax.text(0, 1.0, "coil", fontsize=15, color=GRAY, ha="center")
    ax.set_xlim(-9, 9); ax.set_ylim(0, 15)
    ax.set_xticks([-5, 0, 5]); ax.set_yticks([0, 5, 10])
    ax.set_xlabel("z (cm)", fontsize=17, color=INK)
    ax.set_ylabel("B (mT)", fontsize=17, color=INK)
    style(ax)
    save(fig, "L30-lab-solenoid.svg")


# ---------------------------------------------------------------------------
def toroid():
    """Top view of a toroid. The Amperian circle (purple) lies in the core;
    the two dotted circles enclose no net current."""
    fig, ax = frame((6.0, 5.4), (-2.75, 2.75), (-2.45, 2.5))
    r1, r2, rm = 0.95, 1.95, 1.45
    ax.add_patch(Circle((0, 0), r2, fc=FILL, ec=METAL, lw=1.4))
    ax.add_patch(Circle((0, 0), r1, fc="white", ec=METAL, lw=1.4))
    for th in np.radians(np.arange(0, 360, 30)):
        wire(ax, r1 * np.cos(th), r1 * np.sin(th), r=0.1, z=5)
        wire(ax, r2 * np.cos(th), r2 * np.sin(th), out=False, r=0.1, z=5)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(rm * np.cos(t), rm * np.sin(t), color=PURPLE, lw=2.6, zorder=4)
    for th in np.radians([15, 105, 195, 285]):
        p = rm * np.array([np.cos(th), np.sin(th)])
        arrow(ax, p - 0.3 * phihat(p), p + 0.3 * phihat(p), color=TEAL, lw=2.4, ms=17, z=6)
    for r in (0.64, 2.35):
        ax.plot(r * np.cos(t), r * np.sin(t), color=GRAY, lw=1.3, ls=":")
    ienc0(ax, 0.02, 0.18, size=13)
    ienc0(ax, 2.25, 2.3, size=14)
    th = np.radians(-45)
    ax.plot([0, rm * np.cos(th)], [0, rm * np.sin(th)], color=GRAY, lw=1.2, zorder=3)
    lab(ax, 1.03, -0.7, "ρ", size=17, color=GRAY)
    vec(ax, 1.2, 1.22, "H", size=18, color=TEAL)
    lab(ax, -0.82, -0.84, "C", size=19, color=PURPLE)
    save(fig, "L30-toroid.svg")


# ---------------------------------------------------------------------------
def coax_flux():
    """A length of coax cut along its axis. The flux of B (teal) crosses the
    strip S (purple) between the conductors."""
    fig, ax = frame((6.0, 4.4), (-3.3, 3.5), (-2.3, 2.45))
    a, b, L, t = 0.36, 1.5, 3.1, 0.13
    ax.add_patch(Rectangle((-L, b), 2 * L, t, fc=METAL, ec="none"))
    ax.add_patch(Rectangle((-L, -b - t), 2 * L, t, fc=METAL, ec="none"))
    ax.add_patch(Rectangle((-L, -b), 2 * L, 2 * b, fc=FILL, ec="none"))
    ax.add_patch(Rectangle((-L, -a), 2 * L, 2 * a, fc=PINK, ec=METAL, lw=1.0))
    arrow(ax, (-2.9, 0), (-1.9, 0), color=NAVY, lw=2.4, ms=17)
    lab(ax, -1.65, 0, "I", size=18, color=NAVY)
    arrow(ax, (-1.9, b + 0.42), (-2.9, b + 0.42), color=NAVY, lw=2.4, ms=17)
    lab(ax, -1.65, b + 0.44, "I", size=18, color=NAVY)
    x0, x1 = -0.9, 1.9
    ax.add_patch(Rectangle((x0, a), x1 - x0, b - a, fc="white", ec=PURPLE, lw=2.6, zorder=3))
    # B falls as 1/ρ across the strip, so each row holds fewer flux symbols
    for y in (0.58, 0.86, 1.14, 1.36):
        n = int(round(4.1 / y))
        for x in np.linspace(x0 + 0.24, x1 - 0.24, n):
            ax.add_patch(Circle((x, y), 0.085, fc="white", ec=TEAL, lw=1.5, zorder=4))
            ax.add_patch(Circle((x, y), 0.03, fc=TEAL, ec="none", zorder=5))
    vec(ax, x1 + 0.22, 1.05, "B", size=19, color=TEAL, ha="left")
    lab(ax, x0 - 0.25, 1.05, "S", size=19, color=PURPLE)
    dim(ax, (x0, -0.75), (x1, -0.75))
    lab(ax, (x0 + x1) / 2, -1.05, "ℓ", size=18, color=GRAY)
    dim(ax, (2.55, 0), (2.55, a))
    lab(ax, 2.8, a / 2 + 0.02, "a", size=17, color=GRAY)
    dim(ax, (3.05, 0), (3.05, b))
    lab(ax, 3.3, 0.95, "b", size=17, color=GRAY)
    ax.plot([-L, L + 0.3], [0, 0], color=GRAY, lw=0.8, ls=(0, (6, 3, 1, 3)), zorder=2)
    lab(ax, -3.05, -1.95, "ρ", size=17, color=GRAY)
    arrow(ax, (-2.8, -2.2), (-2.8, -1.7), color=GRAY, lw=1.2, ms=11)
    arrow(ax, (-2.8, -2.2), (-2.3, -2.2), color=GRAY, lw=1.2, ms=11)
    lab(ax, -2.12, -2.2, "z", size=17, color=GRAY)
    save(fig, "L30-coax-flux.svg")


def plates_problem():
    """The example problem: two wide plates in cross section, with room to
    draw the fields and a path on."""
    fig, ax = frame((7.4, 3.3), (-3.9, 3.9), (-1.75, 1.75))
    w, d, t = 2.6, 0.55, 0.14
    for y, out in ((d, True), (-d - t, False)):
        ax.add_patch(Rectangle((-w, y), 2 * w, t, fc=PINK, ec=METAL, lw=1.2))
        for x in np.linspace(-w + 0.3, w - 0.3, 9):
            wire(ax, x, y + t / 2, out=out, r=0.1, z=5)
    dim(ax, (-w, 1.2), (w, 1.2))
    ax.text(0, 1.45, "w = 20 mm", fontsize=16, color=GRAY, ha="center", va="center")
    dim(ax, (w + 0.3, -d), (w + 0.3, d))
    ax.text(w + 0.45, 0, "d = 1 mm", fontsize=16, color=GRAY, ha="left", va="center")
    ax.text(-w - 0.15, d + t / 2, "I", fontsize=17, color=NAVY, ha="right", va="center", fontstyle="italic")
    ax.text(-w - 0.15, -d - t / 2, "I", fontsize=17, color=NAVY, ha="right", va="center", fontstyle="italic")
    axis_key(ax, -3.55, -1.4, L=0.45)
    save(fig, "L30-plates-problem.svg")


if __name__ == "__main__":
    for kind in ("inner", "between", "outer"):
        coax_panel(kind)
    rg58()
    sheet_strips()
    sheet()
    solenoid_symmetry()
    solenoid()
    finite_solenoid()
    lab_solenoid()
    toroid()
    coax_flux()
    plates_problem()
