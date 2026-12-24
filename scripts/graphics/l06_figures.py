#!/usr/bin/env python3
"""L06 figures: the coaxial line, the reflection coefficient, and the standing wave.

    L06-two-waves.svg      source, line, and load, with the incident and the
                           reflected wave
    L06-load.svg           the end of the line: the load, its voltage and
                           current, and the two waves that meet there
    L06-coax.svg           coaxial cross section: radial E, circling H
    L06-rg58.svg           the RG-58 cross section with its dimensions
    L06-gamma-plane.svg    Γ in the complex plane: magnitude and phase
    L06-special-loads.svg  the matched load, short, open, and reactances
    L06-two-loads.svg      Γ for 125 Ω and for 50 + j50 Ω on a 50 Ω line
    L06-tau.svg            incident plus reflected voltage at the load
    L06-crank.svg          1 + Γe^(j2βz) as two arrows head to tail
    L06-envelope.svg       |V| along the line: maxima, minima, their spacing
    L06-vswr.svg           the envelope for a matched load, 125 Ω, and a short
    L06-dmax.svg           the first maximum and minimum for 50 + j50 Ω
    L06-power.svg          reflected power against VSWR

Every figure sits beside a step column, so each is drawn on a small canvas
with large type. On every frame purple marks the first colored term of the
steps and teal the second; where the two are the waves, purple is the
incident wave and teal the reflected one.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l06_figures.py   ->   book/extras/viz/img/L06-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, Arc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, PURPLE, GRAY, INK = "#004a85", "#0067b9", "#8e3a80", "#5b6573", "#15202b"
TEAL = "#0b6b7d"      # the second colored quantity on a frame
FILL = "#e3edf6"      # dielectric
METAL = "#9aa8b6"     # conductor
RULE = "#c7d2e0"      # axes
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})

Z0 = 50.0
G_R = (125 - Z0) / (125 + Z0)                    # 0.429
G_X = (50 + 50j - Z0) / (50 + 50j + Z0)          # 0.2 + j0.4 = 0.447 at 63.4 deg


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def lab(ax, x, y, base, sub="", size=15, color=INK, ha="center", va="center", italic=True):
    """A symbol with an optional subscript, in plain text (as in l03_figures)."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va,
                fontstyle="italic" if italic else "normal")
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va)
    return t


def sup(ax, x, y, base, power, size=15, color=INK):
    """A symbol with a superscript, left-aligned at x, in plain text."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha="left", va="center", fontstyle="italic")
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
    ax.annotate(power, (x, y), xytext=(w + 0.5, size * 0.42), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va="center", fontstyle="italic")


def vamp(ax, x, y, base, sign, size=16, color=INK, va="center"):
    """An amplitude such as V0+: `base` ends at x, and the subscript 0 and the
    superscript sign start there, so the label is centered near x."""
    ax.text(x, y, base, fontsize=size, color=color, ha="right", va=va, fontstyle="italic")
    dy = {"center": 0.0, "bottom": size * 0.5, "top": -size * 0.5}[va]
    ax.annotate("0", (x, y), xytext=(0.8, dy - size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va="center")
    ax.annotate(sign, (x, y), xytext=(0.8, dy + size * 0.42), textcoords="offset points",
                fontsize=size * 0.75, color=color, ha="left", va="center")


def arrow(ax, p0, p1, color=INK, lw=2.2, ms=16, z=3, style="-|>"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color,
                                 lw=lw, shrinkA=0, shrinkB=0, zorder=z))


# ---------------------------------------------------------------------------
# The line and its two waves
def two_waves():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb = 2.0, 0.0
    # source
    ax.plot([0, 0], [yb, 0.55], color=INK, lw=1.6)
    ax.plot([0, 0], [1.45, yt], color=INK, lw=1.6)
    ax.add_patch(Circle((0, 1.0), 0.45, fc="none", ec=INK, lw=1.6))
    s = np.linspace(-0.25, 0.25, 50)
    ax.plot(s, 1.0 + 0.14 * np.sin(2 * np.pi * s / 0.5), color=INK, lw=1.4)
    ax.plot([0, 1.0], [yt, yt], color=INK, lw=1.6)
    ax.plot([0, 1.0], [yb, yb], color=INK, lw=1.6)
    # line
    ax.plot([1.0, 7.0], [yt, yt], color=NAVY, lw=5.0, solid_capstyle="butt")
    ax.plot([1.0, 7.0], [yb, yb], color=NAVY, lw=5.0, solid_capstyle="butt")
    lab(ax, 4.2, 2.42, "Z", "0", size=16, color=NAVY)
    # load
    ax.plot([7.0, 7.8], [yt, yt], color=INK, lw=1.6)
    ax.plot([7.0, 7.8], [yb, yb], color=INK, lw=1.6)
    ax.plot([7.8, 7.8], [yt, 1.5], color=INK, lw=1.6)
    ax.plot([7.8, 7.8], [0.5, yb], color=INK, lw=1.6)
    ax.add_patch(Rectangle((7.58, 0.5), 0.44, 1.0, fc="none", ec=INK, lw=1.6))
    ax.text(8.3, 1.0, "load", fontsize=13, color=GRAY, ha="left", va="center")
    # the two waves
    arrow(ax, (2.7, 1.38), (5.9, 1.38), PURPLE, lw=2.6, ms=20)
    vamp(ax, 2.35, 1.38, "V", "+", color=PURPLE)
    arrow(ax, (5.9, 0.62), (2.7, 0.62), TEAL, lw=2.6, ms=20)
    vamp(ax, 6.3, 0.62, "V", "−", color=TEAL)
    # z axis
    ax.plot([7.0, 7.0], [-0.35, -0.6], color=GRAY, lw=1.2)
    ax.text(7.0, -0.72, "z = 0", fontsize=14, color=GRAY, ha="center", va="top", fontstyle="italic")
    ax.annotate("", xy=(8.6, -0.48), xytext=(0.6, -0.48),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.2))
    ax.text(8.7, -0.48, "z", fontsize=15, color=GRAY, ha="left", va="center", fontstyle="italic")
    ax.set_xlim(-0.7, 9.5); ax.set_ylim(-1.35, 2.95)
    save(fig, "L06-two-waves.svg")


def load_end():
    """The last stretch of the line and the load at z = 0."""
    fig, ax = plt.subplots(figsize=(6.2, 3.9))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb = 2.2, 0.0
    ax.plot([0, 4.6], [yt, yt], color=NAVY, lw=5.0, solid_capstyle="butt")
    ax.plot([0, 4.6], [yb, yb], color=NAVY, lw=5.0, solid_capstyle="butt")
    for y in (yt, yb):                                # the line continues to the left
        ax.plot([-0.7, 0], [y, y], color=NAVY, lw=5.0, ls=(0, (1.2, 0.9)), solid_capstyle="butt")
    lab(ax, 1.6, 2.68, "Z", "0", size=16, color=NAVY)
    ax.plot([4.6, 6.2], [yt, yt], color=INK, lw=1.6)
    ax.plot([4.6, 6.2], [yb, yb], color=INK, lw=1.6)
    ax.plot([6.2, 6.2], [yt, 1.65], color=INK, lw=1.6)
    ax.plot([6.2, 6.2], [0.55, yb], color=INK, lw=1.6)
    ax.add_patch(Rectangle((5.96, 0.55), 0.48, 1.1, fc="none", ec=INK, lw=1.6))
    lab(ax, 6.7, 1.1, "Z", "L", size=16, ha="left")
    # the two waves
    arrow(ax, (1.5, 1.55), (3.9, 1.55), PURPLE, lw=2.6, ms=20)
    vamp(ax, 0.95, 1.55, "V", "+", color=PURPLE)
    arrow(ax, (3.6, 0.65), (1.2, 0.65), TEAL, lw=2.6, ms=20)
    vamp(ax, 4.25, 0.65, "V", "−", color=TEAL)
    # load voltage and current
    ax.text(5.1, 1.78, "+", ha="center", va="center", fontsize=14, color=INK)
    ax.text(5.1, 0.42, "−", ha="center", va="center", fontsize=16, color=INK)
    ax.text(5.1, 1.1, "Ṽ(0)", ha="center", va="center", fontsize=15, color=INK, fontstyle="italic")
    arrow(ax, (4.75, yt), (5.5, yt), INK, lw=1.6, ms=15)
    ax.text(5.15, yt + 0.3, "Ĩ(0)", ha="center", va="bottom", fontsize=15, color=INK, fontstyle="italic")
    # z axis
    ax.plot([4.6, 4.6], [-0.35, -0.6], color=GRAY, lw=1.2)
    ax.text(4.6, -0.72, "z = 0", fontsize=14, color=GRAY, ha="center", va="top", fontstyle="italic")
    ax.annotate("", xy=(6.9, -0.48), xytext=(-0.5, -0.48),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.2))
    ax.text(7.0, -0.48, "z", fontsize=15, color=GRAY, ha="left", va="center", fontstyle="italic")
    ax.set_xlim(-0.9, 7.7); ax.set_ylim(-1.35, 3.1)
    save(fig, "L06-load.svg")


# ---------------------------------------------------------------------------
# Coaxial cross sections
def coax():
    """The fields between the conductors: E radial, H around the center."""
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    ax.set_aspect("equal"); ax.axis("off")
    a, b, t = 0.42, 1.55, 0.2
    ax.add_patch(Circle((0, 0), b + t, fc=METAL, ec=INK, lw=1.2))
    ax.add_patch(Circle((0, 0), b, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), a, fc=METAL, ec=INK, lw=1.2))
    for th in np.radians(np.arange(22.5, 360, 45)):          # E: inner to outer conductor
        c, s = np.cos(th), np.sin(th)
        arrow(ax, ((a + 0.04) * c, (a + 0.04) * s), ((b - 0.04) * c, (b - 0.04) * s), TEAL, lw=1.8, ms=15)
    for r in (0.8, 1.2):                                     # H: circles around the center
        ax.add_patch(Circle((0, 0), r, fc="none", ec=PURPLE, lw=1.8, ls=(0, (5, 3)), zorder=4))
        for th in np.radians([90, 270]):
            p = np.array([r * np.cos(th), r * np.sin(th)])
            d = np.array([-np.sin(th), np.cos(th)]) * 0.01
            arrow(ax, tuple(p - d), tuple(p + d), PURPLE, lw=0, ms=17, z=5)
    ax.text(1.0, 0.0, "E", fontsize=17, color=TEAL, ha="center", va="center", fontweight="bold",
            bbox=dict(fc=FILL, ec="none", pad=1.5), zorder=6)
    ax.text(0, 1.2, "H", fontsize=17, color=PURPLE, ha="center", va="center", fontweight="bold",
            bbox=dict(fc=FILL, ec="none", pad=2.5), zorder=6)
    # radii, drawn below the section so they stay clear of the fields
    y0 = -(b + t) - 0.38
    for r, y, name in ((a, y0, "a"), (b, y0 - 0.42, "b")):
        ax.plot([0, 0], [0 if name == "a" else y0, y], color=GRAY, lw=0.9, ls=":")
        ax.plot([r, r], [-np.sqrt(max((b + t) ** 2 - r ** 2, 0)) if name == "a" else 0, y],
                color=GRAY, lw=0.9, ls=":")
        ax.annotate("", xy=(r, y), xytext=(0, y), arrowprops=dict(arrowstyle="<|-|>", color=NAVY, lw=1.3))
        ax.text(r + 0.12, y, name, fontsize=16, color=NAVY, ha="left", va="center", fontstyle="italic")
    ax.set_xlim(-2.0, 2.0); ax.set_ylim(-2.85, 1.95)
    save(fig, "L06-coax.svg")


def rg58():
    """RG-58 to scale, with the two radii the example uses."""
    fig, ax = plt.subplots(figsize=(5.0, 4.6))
    ax.set_aspect("equal"); ax.axis("off")
    a, b, t = 0.405, 1.475, 0.2                              # mm
    ax.add_patch(Circle((0, 0), b + t, fc=METAL, ec=INK, lw=1.2))
    ax.add_patch(Circle((0, 0), b, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), a, fc=METAL, ec=INK, lw=1.2))
    arrow(ax, (0, 0), (a * np.cos(0.5), a * np.sin(0.5)), PURPLE, lw=1.8, ms=12, z=5)
    ax.plot([a * np.cos(0.5), 1.95], [a * np.sin(0.5), 1.25], color=PURPLE, lw=0.9, ls=":")
    ax.text(2.0, 1.25, "a = 0.405 mm", fontsize=14, color=PURPLE, ha="left", va="center")
    arrow(ax, (0, 0), (b * np.cos(-0.45), b * np.sin(-0.45)), TEAL, lw=1.8, ms=14, z=5)
    ax.text(2.0, -0.64, "b = 1.475 mm", fontsize=14, color=TEAL, ha="left", va="center")
    ax.text(0, 0.88, "polyethylene", fontsize=11.5, color=GRAY, ha="center", va="center")
    lab(ax, -0.5, -0.9, "ε", "r", size=14, ha="left")
    ax.text(-0.12, -0.9, "= 2.25", fontsize=14, color=INK, ha="left", va="center")
    ax.set_xlim(-1.8, 4.3); ax.set_ylim(-1.8, 1.8)
    save(fig, "L06-rg58.svg")


# ---------------------------------------------------------------------------
# The Γ plane
def _gplane(ax, r=1.32):
    ax.set_aspect("equal"); ax.axis("off")
    arrow(ax, (-r, 0), (r, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -r), (0, r), RULE, lw=1.2, ms=11, z=1)
    ax.text(r + 0.04, 0, "Re Γ", fontsize=13, color=GRAY, ha="left", va="center")
    ax.text(0, r + 0.04, "Im Γ", fontsize=13, color=GRAY, ha="center", va="bottom")
    ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=GRAY, lw=1.3, zorder=2))
    ax.set_xlim(-r - 0.1, r + 0.5); ax.set_ylim(-r - 0.1, r + 0.3)


def gamma_plane():
    """Γ as an arrow inside the unit circle: its length and its angle."""
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    _gplane(ax)
    ax.add_patch(Circle((0, 0), 1.0, fc=FILL, ec="none", alpha=0.6, zorder=0))
    g, th = 0.72, np.radians(52)
    p = (g * np.cos(th), g * np.sin(th))
    arrow(ax, (0, 0), p, PURPLE, lw=2.8, ms=20, z=5)
    ax.plot(*p, "o", color=NAVY, ms=7, zorder=6)
    ax.text(p[0] - 0.02, p[1] + 0.07, "Γ", fontsize=18, color=NAVY, ha="right", va="bottom", fontstyle="italic")
    ax.text(0.36, 0.2, "|Γ|", fontsize=17, color=PURPLE, ha="left", va="center", fontstyle="italic")
    ax.add_patch(Arc((0, 0), 0.5, 0.5, theta1=0, theta2=52, color=TEAL, lw=2.2, zorder=4))
    lab(ax, 0.06, 0.34, "θ", "Γ", size=16, color=TEAL, ha="right")
    ax.text(1.03, -0.06, "1", fontsize=13, color=GRAY, ha="left", va="top")
    ax.text(0.42, -0.45, "passive\nloads", fontsize=12, color=GRAY, ha="center", va="center")
    save(fig, "L06-gamma-plane.svg")


def special_loads():
    fig, ax = plt.subplots(figsize=(5.4, 4.6))
    _gplane(ax, r=1.75)
    ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=NAVY, lw=2.6, zorder=3))
    for x, name, val, ha, dx in ((0, "matched", "0", "right", -0.09), (-1, "short", "−1", "right", -0.1),
                                 (1, "open", "+1", "left", 0.1)):
        ax.plot(x, 0, "o", color=NAVY, ms=10, zorder=6)
        ax.text(x + dx, 0.1, name, fontsize=14, color=INK, ha=ha, va="bottom")
        ax.text(x + dx, -0.1, val, fontsize=14, color=GRAY, ha=ha, va="top")
    ax.annotate("reactance", xy=(np.cos(np.radians(50)), np.sin(np.radians(50))),
                xytext=(0.95, 1.12), fontsize=14, color=INK, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=1.0, shrinkA=2, shrinkB=3))
    ax.set_xlim(-1.85, 2.3); ax.set_ylim(-1.85, 2.0)
    save(fig, "L06-special-loads.svg")


def two_loads():
    """The right half of the Γ plane, where both loads fall."""
    fig, ax = plt.subplots(figsize=(5.2, 4.4))
    ax.set_aspect("equal"); ax.axis("off")
    arrow(ax, (-0.12, 0), (1.14, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -0.3), (0, 0.72), RULE, lw=1.2, ms=11, z=1)
    ax.text(1.16, 0, "Re Γ", fontsize=13, color=GRAY, ha="left", va="center")
    ax.text(0, 0.74, "Im Γ", fontsize=13, color=GRAY, ha="center", va="bottom")
    t = np.radians(np.linspace(-17, 44, 80))
    ax.plot(np.cos(t), np.sin(t), color=GRAY, lw=1.3)             # the unit circle
    ax.text(1.03, -0.05, "1", fontsize=13, color=GRAY, ha="left", va="top")
    # 125 ohms: on the real axis
    arrow(ax, (0, 0), (G_R, 0), PURPLE, lw=3.0, ms=20, z=5)
    ax.text(G_R, -0.06, "0.429", fontsize=16, color=PURPLE, ha="center", va="top")
    ax.text(G_R, -0.19, "125 Ω", fontsize=13, color=PURPLE, ha="center", va="top")
    # 50 + j50 ohms
    p = (G_X.real, G_X.imag)
    arrow(ax, (0, 0), p, TEAL, lw=3.0, ms=20, z=5)
    ax.text(p[0] + 0.04, p[1] + 0.02, "0.2 + j0.4", fontsize=16, color=TEAL, ha="left", va="bottom")
    ax.text(p[0] + 0.04, p[1] + 0.14, "50 + j50 Ω", fontsize=13, color=TEAL, ha="left", va="bottom")
    ax.add_patch(Arc((0, 0), 0.26, 0.26, theta1=0, theta2=np.degrees(np.angle(G_X)), color=TEAL, lw=1.8, zorder=4))
    ax.text(0.15, 0.1, "63.4°", fontsize=14, color=TEAL, ha="left", va="center")
    ax.set_xlim(-0.15, 1.4); ax.set_ylim(-0.34, 0.84)
    save(fig, "L06-two-loads.svg")


# ---------------------------------------------------------------------------
def tau():
    """The 125 ohm load: incident voltage plus reflected voltage, head to tail."""
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.axis("off")
    arrow(ax, (0, 1.0), (1.0, 1.0), PURPLE, lw=3.2, ms=22)
    vamp(ax, 0.5, 1.22, "V", "+", size=17, color=PURPLE)
    arrow(ax, (1.0, 1.0), (1.0 + G_R, 1.0), TEAL, lw=3.2, ms=22)
    vamp(ax, 1.0 + G_R / 2 + 0.05, 1.22, "ΓV", "+", size=17, color=TEAL)
    arrow(ax, (0, 0.45), (1.0 + G_R, 0.45), NAVY, lw=3.2, ms=22)
    vamp(ax, (1 + G_R) / 2 + 0.2, 0.22, "Ṽ(0) = τV", "+", size=17, color=NAVY)
    for x in (0, 1.0, 1 + G_R):
        ax.plot([x, x], [0.36, 1.1] if x != 1.0 else [0.9, 1.1], color=RULE, lw=1.0, zorder=0)
    ax.text(0, -0.2, "0", fontsize=13, color=GRAY, ha="center", va="center")
    ax.text(1.0, -0.2, "1", fontsize=13, color=GRAY, ha="center", va="center")
    ax.text(1 + G_R, -0.2, "1.429", fontsize=13, color=GRAY, ha="center", va="center")
    ax.plot([0, 1 + G_R], [-0.05, -0.05], color=RULE, lw=1.2)
    for x in (0, 1.0, 1 + G_R):
        ax.plot([x, x], [-0.09, -0.01], color=RULE, lw=1.2)
    ax.set_xlim(-0.12, 1.56); ax.set_ylim(-0.35, 1.5)
    save(fig, "L06-tau.svg")


def crank():
    """1 + Γe^(j2βz): a fixed arrow and one that turns about its tip."""
    fig, ax = plt.subplots(figsize=(5.4, 4.3))
    ax.set_aspect("equal"); ax.axis("off")
    g = abs(G_X)
    arrow(ax, (-0.25, 0), (1.75, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -0.62), (0, 0.72), RULE, lw=1.2, ms=11, z=1)
    ax.text(1.78, 0, "Re", fontsize=13, color=GRAY, ha="left", va="center")
    ax.text(0, 0.75, "Im", fontsize=13, color=GRAY, ha="center", va="bottom")
    ax.add_patch(Circle((1, 0), g, fc="none", ec=GRAY, lw=1.2, ls=(0, (5, 3)), zorder=2))
    th = np.radians(108)
    tip = (1 + g * np.cos(th), g * np.sin(th))
    arrow(ax, (0, 0), (1, 0), PURPLE, lw=2.8, ms=19, z=5)
    ax.text(0.5, -0.07, "1", fontsize=17, color=PURPLE, ha="center", va="top")
    arrow(ax, (1, 0), tip, TEAL, lw=2.8, ms=19, z=5)
    sup(ax, 0.93, 0.6, "Γe", "j2βz", size=16, color=TEAL)
    arrow(ax, (0, 0), tip, NAVY, lw=2.8, ms=19, z=4)
    ax.text(0.32, 0.3, "sum", fontsize=15, color=NAVY, ha="right", va="bottom")
    ax.add_patch(Arc((1, 0), 0.5, 0.5, theta1=0, theta2=108, color=GRAY, lw=1.3, zorder=3))
    arrow(ax, (1 + 0.25 * np.cos(th - 0.05), 0.25 * np.sin(th - 0.05)),
          (1 + 0.25 * np.cos(th), 0.25 * np.sin(th)), GRAY, lw=0, ms=12)
    ax.set_xlim(-0.3, 2.05); ax.set_ylim(-0.7, 0.92)
    save(fig, "L06-crank.svg")


# ---------------------------------------------------------------------------
# Standing-wave envelopes. x is the position z in wavelengths; the load is at 0.
def _env(G, z):
    return np.abs(1 + G * np.exp(1j * 4 * np.pi * z))


def _env_axes(ax, zmin, ymax=1.75):
    ax.set_xlim(zmin, 0.0); ax.set_ylim(0, ymax)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.spines["right"].set_visible(True); ax.spines["right"].set_color(INK)
    ax.spines["right"].set_linewidth(2.0)           # the load end of the line
    ax.set_yticks([]); ax.tick_params(colors=GRAY, length=0, labelsize=13)


def envelope():
    fig, ax = plt.subplots(figsize=(5.8, 3.9))
    z = np.linspace(-1.2, 0, 700)
    v = _env(G_R, z)
    _env_axes(ax, -1.2, 1.95)
    ax.axhline(1 + G_R, color=PURPLE, lw=1.6, ls=(0, (5, 3)))
    ax.axhline(1 - G_R, color=TEAL, lw=1.6, ls=(0, (5, 3)))
    ax.plot(z, v, color=NAVY, lw=2.8)
    lab(ax, -1.18, 1 + G_R + 0.12, "V", "max", size=16, color=PURPLE, ha="left")
    lab(ax, -1.18, 1 - G_R - 0.13, "V", "min", size=16, color=TEAL, ha="left")
    # spacing
    ax.annotate("", xy=(0, 1.72), xytext=(-0.5, 1.72), arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.2))
    ax.text(-0.25, 1.76, "λ/2", fontsize=15, color=GRAY, ha="center", va="bottom", fontstyle="italic")
    ax.annotate("", xy=(-0.5, 0.28), xytext=(-0.75, 0.28), arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.2))
    ax.text(-0.625, 0.22, "λ/4", fontsize=15, color=GRAY, ha="center", va="top", fontstyle="italic")
    ax.plot([-0.5, -0.5], [0.28, 1 + G_R], color=RULE, lw=1.0, ls=":")
    ax.plot([-0.75, -0.75], [0.28, 1 - G_R], color=RULE, lw=1.0, ls=":")
    ax.set_xticks([-1.0, -0.5, 0]); ax.set_xticklabels(["−λ", "−λ/2", "load"])
    ax.set_ylabel("voltage magnitude", fontsize=13, color=GRAY)
    save(fig, "L06-envelope.svg")


def vswr():
    fig, axs = plt.subplots(3, 1, figsize=(5.6, 5.4), sharex=True,
                            gridspec_kw=dict(height_ratios=(0.8, 1.6, 1.0)))
    z = np.linspace(-1.0, 0, 600)
    rows = ((0.0, "matched: VSWR = 1"), (G_R, "125 Ω: VSWR = 2.5"), (-1.0, "short: VSWR → ∞"))
    for ax, (G, name) in zip(axs, rows):
        _env_axes(ax, -1.0, 2.25)
        ax.plot(z, _env(G, z), color=NAVY, lw=2.6)
        ax.text(-0.99, 2.3, name, fontsize=14, color=INK, ha="left", va="bottom")
    ax = axs[1]
    ax.axhline(1 + G_R, color=PURPLE, lw=1.5, ls=(0, (5, 3)), zorder=1)
    ax.axhline(1 - G_R, color=TEAL, lw=1.5, ls=(0, (5, 3)), zorder=1)
    lab(ax, -0.25, 1 + G_R + 0.36, "V", "max", size=14, color=PURPLE, ha="center")
    lab(ax, -0.25, 1 - G_R - 0.3, "V", "min", size=14, color=TEAL, ha="center")
    axs[2].set_xticks([-1.0, -0.5, 0]); axs[2].set_xticklabels(["−λ", "−λ/2", "load"])
    fig.subplots_adjust(hspace=0.5)
    save(fig, "L06-vswr.svg")


def dmax():
    """50 + j50 ohms: the first maximum and the first minimum, from the load."""
    fig, ax = plt.subplots(figsize=(5.8, 3.9))
    z = np.linspace(-0.75, 0, 600)
    _env_axes(ax, -0.75, 1.75)
    ax.plot(z, _env(G_X, z), color=NAVY, lw=2.8)
    d1 = np.angle(G_X) / (4 * np.pi)                 # 0.088 wavelengths
    d2 = d1 + 0.25
    g = abs(G_X)
    ax.plot([-d1, -d1], [0, 1 + g], color=PURPLE, lw=1.5, ls=(0, (5, 3)))
    ax.plot(-d1, 1 + g, "o", color=PURPLE, ms=8, zorder=5)
    ax.plot([-d2, -d2], [0, 1 - g], color=TEAL, lw=1.5, ls=(0, (5, 3)))
    ax.plot(-d2, 1 - g, "o", color=TEAL, ms=8, zorder=5)
    ax.annotate("", xy=(0, 1.62), xytext=(-d1, 1.62), arrowprops=dict(arrowstyle="<|-|>", color=PURPLE, lw=1.3))
    ax.text(-d1 - 0.015, 1.62, "0.088λ", fontsize=15, color=PURPLE, ha="right", va="center")
    ax.annotate("", xy=(0, 0.27), xytext=(-d2, 0.27), arrowprops=dict(arrowstyle="<|-|>", color=TEAL, lw=1.3))
    ax.text(-d2 / 2, 0.21, "0.338λ", fontsize=15, color=TEAL, ha="center", va="top")
    ax.set_xticks([-0.5, -0.25, 0]); ax.set_xticklabels(["d = λ/2", "λ/4", "load"])
    ax.set_ylabel("voltage magnitude", fontsize=13, color=GRAY)
    save(fig, "L06-dmax.svg")


def power():
    fig, ax = plt.subplots(figsize=(5.6, 4.0))
    s = np.linspace(1, 3.4, 300)
    refl = 100 * ((s - 1) / (s + 1)) ** 2
    ax.axvspan(1, 2, color=FILL, lw=0, zorder=0)
    ax.text(1.5, 27.5, "VSWR below 2", fontsize=13, color=GRAY, ha="center", va="center")
    ax.plot(s, refl, color=NAVY, lw=2.8)
    for v in (1.5, 2.0, 2.5, 3.0):
        r = 100 * ((v - 1) / (v + 1)) ** 2
        ax.plot(v, r, "o", color=NAVY, ms=8, zorder=5)
        ax.text(v - 0.06, r + 1.1, f"{r:.1f}%", fontsize=14, color=INK, ha="right", va="bottom")
    ax.set_xlim(1, 3.4); ax.set_ylim(0, 31)
    ax.set_xticks([1, 1.5, 2, 2.5, 3]); ax.set_xticklabels(["1", "1.5", "2", "2.5", "3"])
    ax.set_yticks([0, 10, 20, 30]); ax.set_yticklabels(["0", "10%", "20%", "30%"])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(RULE)
    ax.tick_params(colors=GRAY, length=0, labelsize=13)
    ax.set_xlabel("VSWR", fontsize=14, color=GRAY)
    ax.set_ylabel("reflected power", fontsize=14, color=GRAY)
    save(fig, "L06-power.svg")


if __name__ == "__main__":
    two_waves()
    load_end()
    coax()
    rg58()
    gamma_plane()
    special_loads()
    two_loads()
    tau()
    crank()
    envelope()
    vswr()
    dmax()
    power()
