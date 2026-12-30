#!/usr/bin/env python3
"""L25 figures: capacitance from the field.

    L25-capacitor.svg        two conductors with +Q and −Q, the field between
                             them, and the path from the negative one to the
                             positive one
    L25-method.svg           the four steps as four panels: place the charge,
                             find the field, integrate for V, divide
    L25-parallel-plate.svg   two plates of area A, d apart; the outward normal
                             at the positive plate and the uniform field
    L25-plate-path.svg       the same plates with the path from z = 0 to z = d
    L25-board.svg            the worked example: two planes in a circuit board
    L25-coax.svg             coaxial cross section: the Gaussian cylinder of
                             radius ρ and the radial field
    L25-coax-path.svg        the same cross section with the radial path from
                             the shield to the inner conductor
    L25-two-layer.svg        parallel plates with two dielectric layers: the
                             same D in both, a larger E in the thin air layer
    L25-series-single.svg    compare panel: one dielectric
    L25-series-two.svg       compare panel: two layers
    L25-series-circuit.svg   compare panel: two capacitors in series
    L25-air-gap.svg          the worked example: the glass capacitor at 1 kV
                             without and with a 0.1 mm air gap

Most figures sit beside a step column, so each is drawn on a small canvas
with large type. The field is teal throughout the lesson. Purple marks the
one other thing a frame points at: the outward normal, the Gaussian surface,
or the path dl. In the two-layer figures the field in layer 1 is purple and
the field in layer 2 teal. Positive charge is red and negative charge navy,
the usual convention; nothing else is red. The style is Lesson 22's
(l22_figures.py).

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l25_figures.py   ->   book/extras/viz/img/L25-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Ellipse, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, RED, GRAY, INK = "#004a85", "#0067b9", "#b01e24", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the normal, the Gaussian surface, the path dl, or E in layer 1
TEAL = "#0b6b7d"      # the field
FILL = "#e3edf6"      # dielectric
FILL2 = "#c9dcee"     # the higher-permittivity layer
AIR = "#f6f9fc"       # an air layer
METAL = "#9aa8b6"     # conductor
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


def vec(ax, x, y, name, sub="", size=17, color=INK, ha="center", va="center"):
    """A vector label: bold and upright."""
    return lab(ax, x, y, name, sub, size=size, color=color, ha=ha, va=va, italic=False, bold=True)


def arrow(ax, p0, p1, color=INK, lw=1.8, ls="-", ms=16, alpha=1.0, z=3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, alpha=alpha,
                                 color=color, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0, zorder=z))


def dim(ax, p0, p1, color=GRAY, lw=1.1):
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


def frame(figsize, xlim, ylim):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def signs(ax, pts, sign, size=13):
    for x, y in pts:
        ax.text(x, y, "+" if sign > 0 else "−", color=RED if sign > 0 else NAVY, fontsize=size,
                fontweight="bold", ha="center", va="center", zorder=6)


def plates(ax, x0, x1, ytop, ybot, n=9, t=0.14, size=13, charges=True):
    """Two plates, positive on top. The charge sits on the facing surfaces."""
    ax.add_patch(Rectangle((x0, ytop), x1 - x0, t, fc=METAL, ec=INK, lw=1.0, zorder=4))
    ax.add_patch(Rectangle((x0, ybot - t), x1 - x0, t, fc=METAL, ec=INK, lw=1.0, zorder=4))
    if charges:
        xs = np.linspace(x0 + 0.25, x1 - 0.25, n)
        signs(ax, [(x, ytop + t + 0.17) for x in xs], +1, size)
        signs(ax, [(x, ybot - t - 0.17) for x in xs], -1, size)


# ---------------------------------------------------------------------------
# two conductors of no particular shape, for the definition and the method
def blob(c, rx, ry, k=0.14, ph=0.0, n=160):
    th = np.linspace(0, 2 * np.pi, n)
    r = 1 + k * np.cos(2 * th + ph) + 0.06 * np.cos(3 * th + 1.0)
    return c[0] + rx * r * np.cos(th), c[1] + ry * r * np.sin(th)


CP, CM = np.array([1.35, 2.55]), np.array([4.55, 1.45])     # centers of the + and − conductors


def pair(ax, charges=True, field=False, path=False, big=True):
    """The pair of conductors. `field` draws field lines from + to −, and
    `path` draws the path from the negative conductor to the positive one."""
    xp, yp = blob(CP, 0.85, 1.05, ph=0.6)
    xm, ym = blob(CM, 0.95, 0.8, ph=2.2)
    ax.fill(xp, yp, fc=METAL, ec=INK, lw=1.2, zorder=4)
    ax.fill(xm, ym, fc=METAL, ec=INK, lw=1.2, zorder=4)
    if field:
        for bow in (-1.1, -0.55, 0.0, 0.55, 1.1):
            t = np.linspace(0, 1, 60)
            a, b = CP + np.array([0.55, -0.1 + 0.3 * bow]), CM + np.array([-0.6, 0.1 + 0.3 * bow])
            x = a[0] + (b[0] - a[0]) * t
            y = a[1] + (b[1] - a[1]) * t + bow * np.sin(np.pi * t)
            ax.plot(x, y, color=TEAL, lw=2.0 if big else 1.8, zorder=2)
            arrow(ax, (x[31], y[31]), (x[33], y[33]), color=TEAL, lw=0.1, ms=17, z=3)
    if path:
        t = np.linspace(0, 1, 60)
        a, b = CM + np.array([-0.2, 0.75]), CP + np.array([0.55, 0.75])
        x = a[0] + (b[0] - a[0]) * t
        y = a[1] + (b[1] - a[1]) * t + 1.25 * np.sin(np.pi * t)
        ax.plot(x[:-3], y[:-3], color=PURPLE, lw=3.0, zorder=5)
        arrow(ax, (x[-5], y[-5]), (x[-1], y[-1]), color=PURPLE, lw=0.1, ms=20, z=5)
    if charges:
        ax.text(*CP, "+Q", fontsize=18, color=RED, fontweight="bold", ha="center", va="center", zorder=6)
        ax.text(*CM, "−Q", fontsize=18, color=NAVY, fontweight="bold", ha="center", va="center", zorder=6)


def capacitor():
    fig, ax = frame((6.0, 4.4), (0.1, 6.0), (0.0, 4.6))
    pair(ax, field=True, path=True)
    vec(ax, 3.75, 4.2, "dl", color=PURPLE, size=19)
    vec(ax, 2.15, 0.75, "E", color=TEAL, size=19)
    save(fig, "L25-capacitor.svg")


def method():
    """Four panels, one for each step of the method."""
    fig, axs = plt.subplots(1, 4, figsize=(12.4, 2.75), gridspec_kw={"wspace": 0.06})
    for ax in axs:
        ax.set_aspect("equal"); ax.axis("off")
        ax.set_xlim(0.1, 6.0); ax.set_ylim(0.0, 4.7)
    pair(axs[0], big=False)
    pair(axs[1], field=True, big=False)
    pair(axs[2], path=True, big=False)
    axs[2].text(3.3, 0.3, "V", fontsize=22, color=PURPLE, fontstyle="italic", ha="center", va="center")
    # the fourth panel: the pair has become a circuit element
    ax = axs[3]
    yc = 2.3
    ax.plot([0.9, 2.75], [yc, yc], color=NAVY, lw=2.2)
    ax.plot([3.25, 5.1], [yc, yc], color=NAVY, lw=2.2)
    ax.plot([2.75, 2.75], [yc - 0.95, yc + 0.95], color=NAVY, lw=4.0, solid_capstyle="butt")
    ax.plot([3.25, 3.25], [yc - 0.95, yc + 0.95], color=NAVY, lw=4.0, solid_capstyle="butt")
    ax.text(3.0, yc + 1.5, "C", fontsize=24, color=NAVY, fontstyle="italic", ha="center", va="center")
    for i, ax in enumerate(axs):
        ax.text(0.35, 4.4, str(i + 1), fontsize=17, color=GRAY, fontweight="bold", ha="center", va="center")
    save(fig, "L25-method.svg")


# ---------------------------------------------------------------------------
def parallel_plate():
    """The plates, the outward normal at the positive plate (purple), and the
    uniform field (teal)."""
    fig, ax = frame((6.0, 3.9), (-0.85, 6.6), (-0.95, 3.35))
    x0, x1, yb, yt = 0.0, 4.7, 0.0, 2.0
    ax.add_patch(Rectangle((x0, yb), x1 - x0, yt - yb, fc=FILL, ec="none"))
    plates(ax, x0, x1, yt, yb)
    for x in (0.55, 1.45, 3.25, 4.15):
        arrow(ax, (x, yt - 0.14), (x, yb + 0.1), color=TEAL, lw=2.4, ms=18)
    vec(ax, 3.7, 0.95, "E", color=TEAL, size=19)
    arrow(ax, (2.35, yt), (2.35, yt - 0.85), color=PURPLE, lw=3.2, ms=20, z=5)
    vec(ax, 2.72, yt - 0.5, "n̂", color=PURPLE, size=19)
    lab(ax, 1.0, 1.0, "ε", size=19)
    ax.text(x1 + 0.3, yt + 0.07, "+Q", fontsize=16, color=RED, fontweight="bold", ha="left", va="center")
    ax.text(x1 + 0.3, yb - 0.07, "−Q", fontsize=16, color=NAVY, fontweight="bold", ha="left", va="center")
    ax.text(x1 + 0.3, yt - 0.42, "z = d", fontsize=15, color=GRAY, ha="left", va="center")
    ax.text(x1 + 0.3, yb + 0.42, "z = 0", fontsize=15, color=GRAY, ha="left", va="center")
    dim(ax, (-0.4, yb), (-0.4, yt))
    lab(ax, -0.62, 1.0, "d", size=18, color=GRAY)
    ax.text((x0 + x1) / 2, yt + 0.85, "area A", fontsize=16, color=GRAY, ha="center", va="center")
    save(fig, "L25-parallel-plate.svg")


def plate_path():
    """The path from the negative plate up to the positive plate (purple)
    against the field (teal)."""
    fig, ax = frame((6.0, 3.9), (-0.85, 6.6), (-0.95, 3.35))
    x0, x1, yb, yt = 0.0, 4.7, 0.0, 2.0
    ax.add_patch(Rectangle((x0, yb), x1 - x0, yt - yb, fc=FILL, ec="none"))
    plates(ax, x0, x1, yt, yb)
    for x in (0.55, 1.45, 3.25, 4.15):
        arrow(ax, (x, yt - 0.14), (x, yb + 0.1), color=TEAL, lw=2.0, ms=16, alpha=0.75)
    vec(ax, 3.7, 0.95, "E", color=TEAL, size=19)
    arrow(ax, (2.35, yb + 0.02), (2.35, yt - 0.04), color=PURPLE, lw=3.4, ms=22, z=5)
    vec(ax, 2.0, 1.0, "dl", color=PURPLE, size=19)
    ax.text(x1 + 0.3, yt + 0.07, "+Q", fontsize=16, color=RED, fontweight="bold", ha="left", va="center")
    ax.text(x1 + 0.3, yb - 0.07, "−Q", fontsize=16, color=NAVY, fontweight="bold", ha="left", va="center")
    ax.text(x1 + 0.3, yt - 0.42, "z = d", fontsize=15, color=GRAY, ha="left", va="center")
    ax.text(x1 + 0.3, yb + 0.42, "z = 0", fontsize=15, color=GRAY, ha="left", va="center")
    arrow(ax, (-0.4, yb), (-0.4, yt + 0.75), color=GRAY, lw=1.2, ms=13)
    lab(ax, -0.62, yt + 0.6, "z", size=18, color=GRAY)
    save(fig, "L25-plate-path.svg")


def board():
    """The worked example: a power plane over a ground plane in FR-4. The
    drawing is not to scale: the planes are 500 times wider than the gap."""
    fig, ax = frame((6.0, 3.3), (-0.3, 6.6), (-1.0, 2.55))
    x0, x1 = 0.0, 5.0
    ax.add_patch(Rectangle((x0, 0.0), x1 - x0, 0.9, fc=FILL2, ec="none"))
    ax.add_patch(Rectangle((x0, 0.9), x1 - x0, 0.16, fc=METAL, ec=INK, lw=1.0))
    ax.add_patch(Rectangle((x0, -0.16), x1 - x0, 0.16, fc=METAL, ec=INK, lw=1.0))
    ax.text(2.5, 0.45, "FR-4", fontsize=17, color=INK, ha="center", va="center")
    lab(ax, 3.55, 0.45, "ε", "r", size=18, ha="right")
    ax.text(3.75, 0.45, "= 4.4", fontsize=17, color=INK, ha="left", va="center")
    dim(ax, (x0, 1.55), (x1, 1.55))
    ax.text(2.5, 1.95, "10 cm × 10 cm", fontsize=17, color=GRAY, ha="center", va="center")
    dim(ax, (x1 + 0.35, 0.0), (x1 + 0.35, 0.9))
    ax.text(x1 + 0.55, 0.45, "0.2 mm", fontsize=16, color=GRAY, ha="left", va="center")
    ax.text(2.5, -0.6, "copper planes", fontsize=15, color=GRAY, ha="center", va="center")
    save(fig, "L25-board.svg")


# ---------------------------------------------------------------------------
def coax_base(ax, a, b, t):
    ax.add_patch(Circle((0, 0), b + t, fc=METAL, ec=INK, lw=1.2))
    ax.add_patch(Circle((0, 0), b, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), a, fc=METAL, ec=INK, lw=1.2))
    signs(ax, [((a + 0.11) * np.cos(q), (a + 0.11) * np.sin(q) - 0.01)
               for q in np.radians(np.arange(15, 360, 45))], +1, 12)
    signs(ax, [((b - 0.11) * np.cos(q), (b - 0.11) * np.sin(q))
               for q in np.radians(np.arange(0, 360, 30))], -1, 12)


def coax():
    """The Gaussian cylinder of radius ρ (purple, dashed) and the field
    (teal) between the conductors."""
    a, b, t = 0.6, 1.75, 0.24
    fig, ax = frame((4.8, 4.8), (-2.2, 2.2), (-2.2, 2.2))
    coax_base(ax, a, b, t)
    rg = 1.2
    ax.add_patch(Circle((0, 0), rg, fc="none", ec=PURPLE, lw=2.8, ls=(0, (4, 2.2)), zorder=5))
    for q in np.radians([95, 155, 215, 275, 335]):
        u = np.array([np.cos(q), np.sin(q)])
        arrow(ax, (a + 0.24) * u, (b - 0.24) * u, color=TEAL, lw=2.4, ms=17, z=6)
    q = np.radians(35)
    ax.plot([0, rg * np.cos(q)], [0, rg * np.sin(q)], color=PURPLE, lw=1.6, zorder=6)
    lab(ax, 0.98 * np.cos(q) - 0.2, 0.98 * np.sin(q) + 0.2, "ρ", size=20, color=PURPLE)
    vec(ax, -1.0, 1.02, "E", color=TEAL, size=18)
    ax.plot([0, 0], [0, -a], color=INK, lw=1.2, zorder=6)
    lab(ax, 0.17, -0.3, "a", size=17)
    q = np.radians(195)
    ax.plot([0, b * np.cos(q)], [0, b * np.sin(q)], color=INK, lw=1.2, zorder=4)
    lab(ax, 0.83 * b * np.cos(q), 0.83 * b * np.sin(q) + 0.2, "b", size=17)
    lab(ax, 0.8, -1.27, "ε", size=19)
    save(fig, "L25-coax.svg")


def coax_path():
    """The radial path from the shield in to the inner conductor (purple),
    against the field (teal)."""
    a, b, t = 0.6, 1.75, 0.24
    fig, ax = frame((4.8, 4.8), (-2.2, 2.2), (-2.2, 2.2))
    coax_base(ax, a, b, t)
    for q in np.radians([95, 155, 215, 275]):
        u = np.array([np.cos(q), np.sin(q)])
        arrow(ax, (a + 0.24) * u, (b - 0.24) * u, color=TEAL, lw=2.0, ms=16, alpha=0.75, z=6)
    vec(ax, -1.0, 1.02, "E", color=TEAL, size=18)
    q = np.radians(20)
    u = np.array([np.cos(q), np.sin(q)])
    arrow(ax, (b - 0.02) * u, (a + 0.03) * u, color=PURPLE, lw=3.4, ms=22, z=7)
    vec(ax, 1.05, 0.82, "dl", color=PURPLE, size=19)
    ax.plot([0, 0], [0, -a], color=INK, lw=1.2, zorder=6)
    lab(ax, 0.17, -0.3, "a", size=17)
    q = np.radians(195)
    ax.plot([0, b * np.cos(q)], [0, b * np.sin(q)], color=INK, lw=1.2, zorder=4)
    lab(ax, 0.83 * b * np.cos(q), 0.83 * b * np.sin(q) + 0.2, "b", size=17)
    save(fig, "L25-coax-path.svg")


# ---------------------------------------------------------------------------
def layers(ax, x0, x1, yb, ym, yt, n=4, lw1=3.0, lw2=1.8, ms1=20, ms2=14, xs=None):
    """Air (layer 1) above glass (layer 2). The field in layer 1 is purple
    and long; the field in layer 2 is teal and short."""
    ax.add_patch(Rectangle((x0, yb), x1 - x0, ym - yb, fc=FILL2, ec="none"))
    ax.add_patch(Rectangle((x0, ym), x1 - x0, yt - ym, fc=AIR, ec="none"))
    ax.plot([x0, x1], [ym, ym], color=INK, lw=1.0, ls="--")
    for x in (np.linspace(x0 + 0.55, x1 - 1.3, n) if xs is None else xs):
        arrow(ax, (x, yt - 0.06), (x, ym + 0.05), color=PURPLE, lw=lw1, ms=ms1)
        arrow(ax, (x, ym - 0.3), (x, ym - 0.3 - 0.2 * (yt - ym) - 0.25), color=TEAL, lw=lw2, ms=ms2)


def two_layer():
    fig, ax = frame((6.0, 4.0), (-0.3, 7.3), (-0.95, 3.75))
    x0, x1, yb, ym, yt = 0.0, 4.7, 0.0, 1.5, 2.7
    layers(ax, x0, x1, yb, ym, yt)
    plates(ax, x0, x1, yt, yb)
    vec(ax, 3.95, 2.1, "E", "1", color=PURPLE, size=19)
    vec(ax, 3.95, 0.85, "E", "2", color=TEAL, size=19)
    ax.text(x1 + 0.3, 2.32, "air", fontsize=16, color=GRAY, ha="left", va="center")
    lab(ax, x1 + 0.3, 1.88, "ε", "1", size=18, color=GRAY, ha="left")
    lab(ax, x1 + 1.15, 1.88, "d", "1", size=18, color=GRAY, ha="left")
    ax.text(x1 + 0.3, 0.97, "glass", fontsize=16, color=GRAY, ha="left", va="center")
    lab(ax, x1 + 0.3, 0.53, "ε", "2", size=18, color=GRAY, ha="left")
    lab(ax, x1 + 1.15, 0.53, "d", "2", size=18, color=GRAY, ha="left")
    ax.text(x1 + 0.3, yt + 0.24, "+Q", fontsize=16, color=RED, fontweight="bold", ha="left", va="center")
    ax.text(x1 + 0.3, yb - 0.24, "−Q", fontsize=16, color=NAVY, fontweight="bold", ha="left", va="center")
    save(fig, "L25-two-layer.svg")


def series_single():
    fig, ax = frame((4.0, 2.75), (-0.2, 5.2), (-0.75, 2.85))
    x0, x1, yb, yt = 0.0, 3.6, 0.0, 2.0
    ax.add_patch(Rectangle((x0, yb), x1 - x0, yt - yb, fc=FILL2, ec="none"))
    plates(ax, x0, x1, yt, yb, n=6, size=14)
    for x in (0.6, 1.5, 2.4):
        arrow(ax, (x, yt - 0.1), (x, yb + 0.1), color=TEAL, lw=2.6, ms=18)
    vec(ax, 3.05, 1.0, "E", color=TEAL, size=20)
    lab(ax, x1 + 0.35, 1.3, "ε", size=21, color=GRAY, ha="left")
    lab(ax, x1 + 0.35, 0.6, "d", size=21, color=GRAY, ha="left")
    save(fig, "L25-series-single.svg")


def series_two():
    fig, ax = frame((4.0, 2.75), (-0.2, 5.2), (-0.75, 2.85))
    x0, x1, yb, ym, yt = 0.0, 3.6, 0.0, 1.15, 2.0
    layers(ax, x0, x1, yb, ym, yt, xs=(0.6, 1.5, 2.4), lw1=3.0, lw2=2.0, ms1=18, ms2=14)
    plates(ax, x0, x1, yt, yb, n=6, size=14)
    vec(ax, 3.05, 1.58, "E", "1", color=PURPLE, size=19)
    vec(ax, 3.05, 0.6, "E", "2", color=TEAL, size=19)
    lab(ax, x1 + 0.3, 1.58, "ε", "1", size=20, color=GRAY, ha="left")
    lab(ax, x1 + 0.95, 1.58, "d", "1", size=20, color=GRAY, ha="left")
    lab(ax, x1 + 0.3, 0.55, "ε", "2", size=20, color=GRAY, ha="left")
    lab(ax, x1 + 0.95, 0.55, "d", "2", size=20, color=GRAY, ha="left")
    save(fig, "L25-series-two.svg")


def series_circuit():
    """Two capacitors in series, drawn one above the other like the layers."""
    fig, ax = frame((4.0, 2.75), (-0.2, 5.2), (-0.75, 2.85))
    xc = 1.8
    for y, col, sub in ((1.58, PURPLE, "1"), (0.5, TEAL, "2")):
        ax.plot([xc - 0.8, xc + 0.8], [y + 0.14, y + 0.14], color=col, lw=4.0, solid_capstyle="butt")
        ax.plot([xc - 0.8, xc + 0.8], [y - 0.14, y - 0.14], color=col, lw=4.0, solid_capstyle="butt")
        lab(ax, xc + 1.3, y, "C", sub, size=21, color=col, ha="left")
    ax.plot([xc, xc], [1.72, 2.5], color=NAVY, lw=2.0)
    ax.plot([xc, xc], [0.64, 1.44], color=NAVY, lw=2.0)
    ax.plot([xc, xc], [0.36, -0.45], color=NAVY, lw=2.0)
    for y in (2.5, -0.45):
        ax.add_patch(Circle((xc, y), 0.09, fc="white", ec=NAVY, lw=1.8, zorder=5))
    save(fig, "L25-series-circuit.svg")


def air_gap():
    """The worked example at 1 kV: glass alone, and glass with an air gap."""
    fig, ax = frame((12.4, 2.9), (-0.3, 19.2), (-0.55, 3.75))
    x0, x1, yb = 0.0, 4.6, 0.0
    # no gap
    yt = 2.0
    ax.add_patch(Rectangle((x0, yb), x1 - x0, yt - yb, fc=FILL2, ec="none"))
    plates(ax, x0, x1, yt, yb, charges=False)
    for x in np.linspace(0.6, 4.0, 5):
        arrow(ax, (x, yt - 0.3), (x, yt - 0.3 - 0.75), color=TEAL, lw=2.4, ms=17)
    ax.text(x1 + 0.35, 1.35, "glass, 1 mm", fontsize=17, color=GRAY, ha="left", va="center")
    ax.text(x1 + 0.35, 0.65, "1.0 MV/m", fontsize=18, color=TEAL, fontweight="bold", ha="left", va="center")
    ax.text((x0 + x1) / 2, yt + 0.8, "1 kV, no gap", fontsize=17, color=GRAY, ha="center", va="center")
    # with the gap
    x0, x1 = 9.6, 14.2
    ym, yt = 2.0, 2.75
    ax.add_patch(Rectangle((x0, yb), x1 - x0, ym - yb, fc=FILL2, ec="none"))
    ax.add_patch(Rectangle((x0, ym), x1 - x0, yt - ym, fc=AIR, ec="none"))
    ax.plot([x0, x1], [ym, ym], color=INK, lw=1.0, ls="--")
    plates(ax, x0, x1, yt, yb, charges=False)
    for x in x0 + np.linspace(0.6, 4.0, 5):
        arrow(ax, (x, yt - 0.03), (x, ym + 0.04), color=PURPLE, lw=3.6, ms=18)
        arrow(ax, (x, ym - 0.3), (x, ym - 0.3 - 0.5), color=TEAL, lw=2.0, ms=15)
    ax.text(x1 + 0.35, 2.4, "air, 0.1 mm", fontsize=17, color=GRAY, ha="left", va="center")
    ax.text(x1 + 2.85, 2.4, "3.3 MV/m", fontsize=18, color=PURPLE, fontweight="bold", ha="left", va="center")
    ax.text(x1 + 0.35, 1.35, "glass, 1 mm", fontsize=17, color=GRAY, ha="left", va="center")
    ax.text(x1 + 0.35, 0.65, "0.67 MV/m", fontsize=18, color=TEAL, fontweight="bold", ha="left", va="center")
    ax.text((x0 + x1) / 2, yt + 0.6, "1 kV, with the gap", fontsize=17, color=GRAY, ha="center", va="center")
    save(fig, "L25-air-gap.svg")


FIGS = [capacitor, method, parallel_plate, plate_path, board, coax, coax_path,
        two_layer, series_single, series_two, series_circuit, air_gap]

if __name__ == "__main__":
    for f in FIGS:
        f()
