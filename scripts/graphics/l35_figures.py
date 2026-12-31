#!/usr/bin/env python3
"""L35 figures: Maxwell's equations with phasors, decoupled into the
Helmholtz equation.

    L35-components.svg   two components of E at one point against time, each
                         a cosine with its own amplitude and phase
    L35-faraday.svg      compare panel: a changing H (purple) and the E (teal)
                         that curls around it, against the right-hand rule
    L35-ampere.svg       compare panel: a changing E (teal) and the H (purple)
                         that curls around it, by the right-hand rule
    L35-region.svg       an antenna with its charge and current, the wave
                         that leaves it, and a region far away that holds
                         neither charge nor conductivity
    L35-chain.svg        loops of H and E linked like a chain: each field
                         curls around the other
    L35-beta.svg         the phase constant against frequency in free space
                         and in polyethylene, with 1 GHz marked
    L35-speed.svg        E along z at one instant and a time Δt later: the
                         wave has moved a distance v_p Δt
    L35-loop-line.svg    compare panel: V and I on a lossless line, each
                         setting the other's derivative through jωL′ and jωC′
    L35-loop-fields.svg  compare panel: E and H in the region, each setting
                         the other's curl through jωμ and jωε
    L35-wavelength.svg   one 100 MHz wave in free space and in polyethylene:
                         3.00 m and 2.00 m a wavelength

Module 4's colors where a frame shows both fields: E is teal and H is purple.
On the line panel V takes E's color and I takes H's, because that pairing is
what the frame shows. Labels are plain Unicode (see CLAUDE.md); vectors are
bold and upright, scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l35_figures.py   ->   book/extras/viz/img/L35-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, charge, dim, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # H, and I on the line
TEAL = "#0b6b7d"      # E, and V on the line
FADE = "#b9c2cc"
FILL = "#e3edf6"
RULE = "#c7d2e0"

MU0 = 4e-7 * np.pi
EPS0 = 8.854e-12
C0 = 1 / np.sqrt(MU0 * EPS0)


def frame(figsize, xlim, ylim):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def style(ax, size=17):
    for sname in ("top", "right"):
        ax.spines[sname].set_visible(False)
    for sname in ("left", "bottom"):
        ax.spines[sname].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=size - 2)


def head(ax, x, y, dx, dy, color, s=0.2, z=6):
    """A filled arrowhead at (x, y) pointing along (dx, dy)."""
    n = np.hypot(dx, dy); dx, dy = dx / n, dy / n
    ax.fill([x + s * dx, x - 0.55 * s * dy - 0.3 * s * dx, x + 0.55 * s * dy - 0.3 * s * dx],
            [y + s * dy, y + 0.55 * s * dx - 0.3 * s * dy, y - 0.55 * s * dx - 0.3 * s * dy],
            color=color, lw=0, zorder=z)


# ---------------------------------------------------------------------------
def components():
    """Two components of E at one point. Each is a cosine at the same
    frequency, with its own amplitude and its own phase."""
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    t = np.linspace(0, 2, 400)
    ex = 1.0 * np.cos(2 * np.pi * t)
    ey = 0.6 * np.cos(2 * np.pi * t - np.pi / 3)
    ax.axhline(0, color=RULE, lw=1.0)
    ax.plot(t, ex, color=TEAL, lw=3.0)
    ax.plot(t, ey, color=TEAL, lw=2.4, ls=(0, (5, 3)))
    ax.set_xlim(0, 2); ax.set_ylim(-1.25, 1.45)
    ax.set_xticks([0, 1, 2]); ax.set_xticklabels(["0", "T", "2T"])
    ax.set_yticks([])
    style(ax)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("t", fontsize=17, color=GRAY, fontstyle="italic")
    lab(ax, 1.03, 1.2, "E", "x", size=19, color=TEAL, ha="left")
    lab(ax, 1.36, 0.62, "E", "y", size=19, color=TEAL, ha="left")
    save(fig, "L35-components.svg")


def curl_panel(faraday):
    """One panel of the Four Equations frame. A straight arrow is the field
    that changes, and the loop is the field that curls around it. We see the
    loop from above and in front, so its lower half is the near half. In
    Faraday's law E runs right to left on the near half, against the
    right-hand rule about ∂H/∂t. In the Ampere–Maxwell law H runs left to
    right on the near half, by the right-hand rule about ∂E/∂t."""
    straight, ring = (PURPLE, TEAL) if faraday else (TEAL, PURPLE)
    fig, ax = frame((4.4, 3.5), (-2.9, 2.9), (-2.2, 2.4))
    a, b = 1.9, 0.62
    th = np.linspace(0, np.pi, 80)
    ax.plot(a * np.cos(th), b * np.sin(th), color=ring, lw=1.8, alpha=0.6, zorder=1)
    arrow(ax, (0, -1.95), (0, 2.05), color=straight, lw=4.0, ms=26, z=3)
    ax.plot(a * np.cos(th), -b * np.sin(th), color=ring, lw=3.4, zorder=5)
    s = -1 if faraday else 1
    for xx in (-1.0, 1.0):
        yy = -b * np.sqrt(1 - (xx / a) ** 2)
        slope = b * xx / (a * a * np.sqrt(1 - (xx / a) ** 2))
        head(ax, xx, yy, s, s * slope, ring, s=0.34)
    vec(ax, 0.3, 1.85, "∂H/∂t" if faraday else "∂E/∂t", size=19, color=straight, ha="left")
    vec(ax, a + 0.25, -0.5, "E" if faraday else "H", size=21, color=ring, ha="left")
    save(fig, "L35-faraday.svg" if faraday else "L35-ampere.svg")


def region():
    """The sources are on the antenna at the left: charge on its arms and
    current along them. The wave they launch crosses a region far away
    (dashed) that holds no charge and does not conduct."""
    fig, ax = frame((6.0, 3.9), (-0.6, 8.2), (-2.6, 2.75))
    # the antenna: two arms and a feed gap
    ax.plot([0.4, 0.4], [0.12, 1.5], color=GRAY, lw=5, solid_capstyle="round")
    ax.plot([0.4, 0.4], [-0.12, -1.5], color=GRAY, lw=5, solid_capstyle="round")
    charge(ax, 0.4, 1.78, +1, r=0.2)
    charge(ax, 0.4, -1.78, -1, r=0.2)
    arrow(ax, (-0.1, -0.6), (-0.1, 0.6), color=NAVY, lw=2.2, ms=16)
    lab(ax, -0.32, 0.0, "I", size=18, color=NAVY, ha="right")
    # wavefronts leaving it
    for k, r in enumerate((1.5, 2.5, 3.5, 4.5, 5.5, 6.5)):
        pm = min(0.62, np.arcsin(min(1.0, 1.5 / (0.62 * r))))
        phi = np.linspace(-pm, pm, 60)
        ax.plot(0.4 + r * np.cos(phi), r * np.sin(phi) * 0.62, color=TEAL, lw=2.0,
                alpha=0.9 - 0.09 * k, zorder=2)
    # the region
    ax.add_patch(Rectangle((4.3, -1.75), 3.5, 3.5, fc=FILL, ec=NAVY, lw=1.8,
                           ls=(0, (5, 3)), alpha=0.3, zorder=1))
    ax.add_patch(Rectangle((4.3, -1.75), 3.5, 3.5, fc="none", ec=NAVY, lw=1.8,
                           ls=(0, (5, 3)), zorder=4))
    lab(ax, 6.05, 2.25, "ρ", "v", size=18, color=NAVY, ha="right")
    ax.text(6.3, 2.25, "= 0", fontsize=18, color=NAVY, ha="left", va="center")
    ax.text(6.05, -2.25, "σ = 0", fontsize=18, color=NAVY, ha="center", va="center")
    save(fig, "L35-region.svg")


def chain():
    """Loops of H (purple, lying flat) and E (teal, upright) linked like a
    chain. Each loop curls around the line of the loop before it. The lower
    half of a flat loop is its near half, and it passes in front of the
    upright loops."""
    fig, ax = frame((7.0, 4.2), (-1.5, 7.6), (-2.0, 2.45))
    a, b = 1.12, 0.36          # a flat loop of H
    ex, ey = 1.0, 1.35         # an upright loop of E
    th = np.linspace(0, np.pi, 80)
    full = np.linspace(0, 2 * np.pi, 160)
    for i, x0 in enumerate((0.0, 3.0, 6.0)):
        ax.plot(x0 + a * np.cos(th), b * np.sin(th), color=PURPLE, lw=2.0, alpha=0.6, zorder=1)
    for x0 in (1.5, 4.5):
        ax.plot(x0 + ex * np.cos(full), ey * np.sin(full), color=TEAL, lw=3.4, zorder=3)
        head(ax, x0 - 0.05, ey, -1, 0, TEAL, s=0.36, z=4)
    for x0 in (0.0, 3.0, 6.0):
        ax.plot(x0 + a * np.cos(th), -b * np.sin(th), color=PURPLE, lw=3.4, zorder=5)
        head(ax, x0 + 0.05, -b, 1, 0, PURPLE, s=0.36, z=6)
    vec(ax, 0.0, -0.95, "H̃", size=22, color=PURPLE)
    vec(ax, 1.5, 1.95, "Ẽ", size=22, color=TEAL)
    vec(ax, 3.0, -0.95, "H̃", size=22, color=PURPLE)
    vec(ax, 4.5, 1.95, "Ẽ", size=22, color=TEAL)
    vec(ax, 6.0, -0.95, "H̃", size=22, color=PURPLE)
    save(fig, "L35-chain.svg")


def beta():
    """β = ω√(με) against frequency: a straight line whose slope the medium
    sets. Free space reaches 20.96 rad/m at 1 GHz."""
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    f = np.linspace(0, 1.2e9, 50)
    b0 = 2 * np.pi * f / C0
    ax.plot(f / 1e9, b0 * 1.5, color=GRAY, lw=2.2, ls=(0, (5, 3)))
    ax.plot(f / 1e9, b0, color=NAVY, lw=3.0)
    b1 = 2 * np.pi * 1e9 / C0
    ax.plot([1, 1], [0, b1], color=GRAY, lw=1.0, ls=":")
    ax.plot([0, 1], [b1, b1], color=GRAY, lw=1.0, ls=":")
    ax.plot([1], [b1], "o", color=NAVY, ms=9)
    ax.set_xlim(0, 1.2); ax.set_ylim(0, 40)
    ax.set_xticks([0, 0.5, 1.0]); ax.set_yticks([0, 10, 20, 30, 40])
    style(ax)
    ax.set_xlabel("f  (GHz)", fontsize=16, color=GRAY)
    ax.set_ylabel("β  (rad/m)", fontsize=16, color=GRAY)
    ax.text(1.04, b1 - 3.6, f"{b1:.2f}", fontsize=16, color=NAVY, ha="left", va="center")
    ax.text(0.4, 3.2, "free space", fontsize=15, color=NAVY, ha="left", va="center")
    ax.text(0.86, 31.5, "polyethylene", fontsize=15, color=GRAY, ha="right", va="center")
    save(fig, "L35-beta.svg")


def speed():
    """E along z at one instant (solid) and a time Δt later (dashed). Every
    crest has moved the same distance, v_p Δt."""
    fig, ax = frame((6.4, 2.75), (-0.3, 6.6), (-1.05, 1.75))
    z = np.linspace(0, 6.2, 400)
    k = 2 * np.pi / 2.6
    sh = 0.75
    arrow(ax, (-0.1, 0), (6.5, 0), color=FADE, lw=1.2, ms=12, z=1)
    lab(ax, 6.5, -0.32, "z", size=17, color=GRAY, ha="right")
    ax.plot(z, 0.8 * np.cos(k * (z - 0.65)), color=TEAL, lw=3.0, zorder=3)
    ax.plot(z, 0.8 * np.cos(k * (z - 0.65 - sh)), color=TEAL, lw=2.2, ls=(0, (5, 3)), alpha=0.8, zorder=2)
    x0 = 0.65 + 2.6
    ax.plot([x0, x0], [0.8, 1.25], color=GRAY, lw=1.0)
    ax.plot([x0 + sh, x0 + sh], [0.8, 1.25], color=GRAY, lw=1.0)
    arrow(ax, (x0, 1.12), (x0 + sh, 1.12), color=INK, lw=1.8, ms=14)
    lab(ax, x0 + sh / 2 - 0.2, 1.52, "v", "p", size=18)
    ax.text(x0 + sh / 2 + 0.12, 1.52, "Δt", fontsize=18, color=INK, ha="left", va="center",
            fontstyle="italic")
    vec(ax, 0.2, 1.3, "E", size=20, color=TEAL)
    save(fig, "L35-speed.svg")


def node(ax, x, y, text, color):
    ax.add_patch(FancyBboxPatch((x - 0.5, y - 0.36), 1.0, 0.72,
                                boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc="none", ec=color, lw=2.0))
    ax.text(x, y - 0.02, text, ha="center", va="center", fontsize=24, color=color,
            fontweight="bold")


def loop_panel(fields):
    """One panel of the side-by-side frame. An arrow runs from the quantity
    that sets a derivative to the quantity whose derivative it sets, and its
    label is the factor between them. E and V are teal; H and I are purple."""
    fig, ax = frame((4.4, 2.9), (-2.5, 2.5), (-1.6, 1.6))
    left, right = ("Ẽ", "H̃") if fields else ("Ṽ", "Ĩ")
    top, bottom = ("jωε", "jωμ") if fields else ("jωC′", "jωL′")
    node(ax, -1.55, 0, left, TEAL); node(ax, 1.55, 0, right, PURPLE)
    for p0, p1 in (((-1.0, 0.45), (1.0, 0.45)), ((1.0, -0.45), (-1.0, -0.45))):
        ax.add_patch(FancyArrowPatch(p0, p1, connectionstyle="arc3,rad=-0.45",
                                     arrowstyle="-|>", mutation_scale=20, color=GRAY, lw=2.0))
    ax.text(0, 1.28, top, ha="center", va="center", fontsize=20, color=INK, fontstyle="italic")
    ax.text(0, -1.3, bottom, ha="center", va="center", fontsize=20, color=INK, fontstyle="italic")
    save(fig, "L35-loop-fields.svg" if fields else "L35-loop-line.svg")


def wavelength():
    """A 100 MHz wave along 6 m of free space (gray) and of polyethylene
    (navy). The wavelength is 3.00 m in free space and 2.00 m in the
    dielectric."""
    f = 1e8
    lam0 = C0 / f
    lam = lam0 / 1.5
    fig, ax = frame((6.0, 4.1), (-0.4, 6.5), (-3.6, 2.5))
    z = np.linspace(0, 6, 500)
    for y0, L, color, name in ((1.2, lam0, GRAY, "free space"), (-1.9, lam, NAVY, "polyethylene")):
        ax.plot([0, 6], [y0, y0], color=FADE, lw=1.0, zorder=1)
        ax.plot(z, y0 + 0.62 * np.cos(2 * np.pi * z / L), color=color, lw=2.8, zorder=3)
        for xx in (0, L):
            ax.plot([xx, xx], [y0 + 0.62, y0 + 1.02], color=GRAY, lw=1.0)
        dim(ax, (0, y0 + 0.9), (L, y0 + 0.9), color=INK, lw=1.4)
        ax.text(L + 0.15, y0 + 0.92, f"{L:.2f} m", fontsize=17, color=INK, ha="left", va="center")
        ax.text(6.0, y0 - 1.0, name, fontsize=16, color=color, ha="right", va="center")
    arrow(ax, (0, -3.4), (6.3, -3.4), color=FADE, lw=1.2, ms=12, z=1)
    lab(ax, 6.45, -3.4, "z", size=17, color=GRAY, ha="left")
    save(fig, "L35-wavelength.svg")


if __name__ == "__main__":
    components()
    curl_panel(True)
    curl_panel(False)
    region()
    chain()
    beta()
    speed()
    loop_panel(True)
    loop_panel(False)
    wavelength()
