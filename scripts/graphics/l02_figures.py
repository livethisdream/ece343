#!/usr/bin/env python3
"""L02 figures: scalar and vector fields, and a traveling wave.

    L02-fields.svg          a scalar field (the potential of two charges, as a
                            colored map) beside a vector field (the electric
                            field of the same charges, as arrows)
    L02-traveling-pulse.svg a pulse f(x) and the same pulse a time later,
                            f(x - v dt): same shape, moved a distance v dt
    L02-sinusoid.svg        a sinusoidal wave against time (period T) and
                            against position (wavelength)
    L02-unit-circle.svg     e^(j theta) on the unit circle, with its real and
                            imaginary parts
    L02-conjugates.svg      e^(j theta) and e^(-j theta), and their sum
    L02-phasor.svg          a phasor: length A, angle phi
    L02-phasor-derivative.svg  a phasor and j omega times it, 90 degrees ahead
    L02-phasor-sum.svg      3 and -j4 added head to tail: 5 at -53.1 degrees
    L02-e-force.svg         a test charge between two charged plates
    L02-b-force.svg         a moving charge in a magnetic field
    L02-conductor.svg       the current density in a conductor

The figures from L02-sinusoid.svg on sit beside a step column (frames.css
gives them the narrower track), so they are drawn on a small canvas with
large type.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l02_figures.py   ->   book/extras/viz/img/L02-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, PURPLE, RED, GRAY, INK = "#004a85", "#0067b9", "#8e3a80", "#b01e24", "#5b6573", "#15202b"
TEAL = "#0b6b7d"   # the second highlighted quantity, where a frame needs two
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"
plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


# Two point charges, +q at (-1, 0) and -q at (+1, 0), in arbitrary units.
CHARGES = [(-1.0, 0.0, 1.0), (1.0, 0.0, -1.0)]


def potential(x, y):
    v = np.zeros_like(x)
    for cx, cy, q in CHARGES:
        v += q / np.hypot(x - cx, y - cy)
    return v


def efield(x, y):
    ex, ey = np.zeros_like(x), np.zeros_like(y)
    for cx, cy, q in CHARGES:
        dx, dy = x - cx, y - cy
        r3 = np.hypot(dx, dy) ** 3
        ex += q * dx / r3
        ey += q * dy / r3
    return ex, ey


def fields():
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.9))
    lim = 2.6

    ax = axs[0]
    x, y = np.meshgrid(np.linspace(-lim, lim, 300), np.linspace(-1.9, 1.9, 220))
    v = np.clip(potential(x, y), -3, 3)
    ax.contourf(x, y, v, levels=24, cmap="RdBu_r", vmin=-3, vmax=3)
    ax.contour(x, y, v, levels=np.linspace(-2.5, 2.5, 11), colors="white", linewidths=0.6)
    ax.set_title("scalar field: potential V(x, y)", fontsize=13, color=INK, pad=8)

    ax = axs[1]
    x, y = np.meshgrid(np.linspace(-lim, lim, 17), np.linspace(-1.8, 1.8, 13))
    ex, ey = efield(x, y)
    mag = np.hypot(ex, ey)
    near = np.zeros_like(mag, dtype=bool)
    for cx, cy, _ in CHARGES:
        near |= np.hypot(x - cx, y - cy) < 0.35
    ux, uy = np.where(near, np.nan, ex / mag), np.where(near, np.nan, ey / mag)
    ax.quiver(x, y, ux, uy, np.log(mag), cmap="Blues", clim=(-3.5, 2.5),
              scale=26, width=0.0055, headwidth=3.6)
    ax.set_title("vector field: E(x, y)", fontsize=13, color=INK, pad=8)

    for ax in axs:
        for cx, cy, q in CHARGES:
            ax.plot(cx, cy, "o", ms=13, color=RED if q > 0 else BLUE, mec="white", mew=1.2, zorder=4)
            ax.text(cx, cy, "+" if q > 0 else "−", ha="center", va="center", color="white",
                    fontsize=13, fontweight="bold", zorder=5)
        ax.set_aspect("equal")
        ax.set_xlim(-lim, lim); ax.set_ylim(-1.9, 1.9)
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_color("#c7d2e0")
    fig.subplots_adjust(wspace=0.08)
    save(fig, "L02-fields.svg")


def traveling_pulse():
    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    x = np.linspace(0, 10, 800)
    a, shift = 2.5, 4.0
    f = lambda u: np.exp(-((u - a) / 0.7) ** 2)
    ax.plot(x, f(x), color=GRAY, lw=2.2, ls="--")
    ax.plot(x, f(x - shift), color=NAVY, lw=2.8)
    ax.text(a, 1.08, "f(x) at t", ha="center", va="bottom", fontsize=14, color=GRAY, fontstyle="italic")
    ax.text(a + shift + 0.4, 1.08, "f(x − vΔt) at t + Δt", ha="center", va="bottom", fontsize=14,
            color=NAVY, fontstyle="italic")
    ax.annotate("", xy=(a + shift, 0.55), xytext=(a, 0.55),
                arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=1.8))
    ax.text(a + shift / 2, 0.6, "vΔt", ha="center", va="bottom", fontsize=15, color=PURPLE, fontstyle="italic")
    ax.axhline(0, color="#c7d2e0", lw=1.2)
    ax.set_xlim(0, 10); ax.set_ylim(-0.08, 1.35)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.text(10, -0.04, "x", ha="right", va="top", fontsize=13, color=GRAY, fontstyle="italic")
    save(fig, "L02-traveling-pulse.svg")


# ---------------------------------------------------------------------------
# Figures that sit beside a step column.

def sup(ax, x, y, base, power, size=15, color=INK, ha="left", va="center"):
    """`base` with `power` as a superscript, in plain text."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va, fontstyle="italic")
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(power, (x, y), xytext=(shift + 0.5, size * 0.38), textcoords="offset points",
                fontsize=size * 0.72, color=color, ha="left", va=va, fontstyle="italic")


def bare(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)


def arrow(ax, p0, p1, color=INK, lw=2.2, ms=16, ls="-", z=3):
    ax.annotate("", xy=p1, xytext=p0, zorder=z,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=ms,
                                linestyle=ls, shrinkA=0, shrinkB=0))


def sinusoid():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(5.8, 4.6))
    u = np.linspace(0, 2.6, 600)
    # One color a quantity: the period is purple, the wavelength teal, and
    # the steps beside the figure color T and λ to match.
    for ax, var, span, where, col in ((a1, "t", "T", "at one position", PURPLE),
                                      (a2, "x", "λ", "at one instant", TEAL)):
        ax.plot(u, np.cos(2 * np.pi * u), color=NAVY, lw=2.6)
        ax.axhline(0, color="#c7d2e0", lw=1.2)
        ax.annotate("", xy=(2, 1.22), xytext=(1, 1.22),
                    arrowprops=dict(arrowstyle="<|-|>", color=col, lw=1.6, mutation_scale=14))
        ax.text(1.5, 1.3, span, ha="center", va="bottom", fontsize=15, color=col, fontstyle="italic")
        for xx in (1, 2):
            ax.plot([xx, xx], [1.0, 1.22], color=col, lw=1.0, ls=":")
        ax.text(2.66, 0, var, ha="left", va="center", fontsize=15, color=GRAY, fontstyle="italic")
        ax.text(0.02, -1.18, where, ha="left", va="top", fontsize=12.5, color=GRAY)
        ax.annotate("", xy=(0.5, 0), xytext=(0.5, -1),
                    arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.4, mutation_scale=12))
        ax.text(0.42, -0.5, "A", ha="right", va="center", fontsize=14, color=GRAY, fontstyle="italic")
        ax.set_xlim(0, 2.85); ax.set_ylim(-1.5, 1.75)
        bare(ax)
    fig.subplots_adjust(hspace=0.25)
    save(fig, "L02-sinusoid.svg")


def _plane(ax, r=1.45, re="Re", im="Im"):
    ax.set_aspect("equal"); bare(ax)
    arrow(ax, (-r, 0), (r, 0), color=GRAY, lw=1.2, ms=12, z=1)
    arrow(ax, (0, -r), (0, r), color=GRAY, lw=1.2, ms=12, z=1)
    ax.text(r, -0.08, re, ha="right", va="top", fontsize=13, color=GRAY)
    ax.text(0.06, r, im, ha="left", va="top", fontsize=13, color=GRAY)
    ax.set_xlim(-r - 0.1, r + 0.1); ax.set_ylim(-r - 0.1, r + 0.1)


def unit_circle(conj=False):
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    _plane(ax)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(t), np.sin(t), color="#c7d2e0", lw=1.6, zorder=1)
    th = np.radians(50)
    c, sn = np.cos(th), np.sin(th)
    arrow(ax, (0, 0), (c, sn), color=NAVY, lw=2.6)
    sup(ax, c + 0.06, sn + 0.1, "e", "jθ", color=NAVY, size=17)
    a = np.linspace(0, th, 40)
    ax.plot(0.3 * np.cos(a), 0.3 * np.sin(a), color=GRAY, lw=1.5)
    ax.text(0.4, 0.17, "θ", fontsize=15, color=GRAY, fontstyle="italic", ha="center", va="center")
    if conj:
        arrow(ax, (0, 0), (c, -sn), color=BLUE, lw=2.6)
        sup(ax, c + 0.06, -sn - 0.1, "e", "−jθ", color=BLUE, size=17)
        ax.plot([c, 2 * c], [sn, 0], color=GRAY, lw=1.2, ls="--")
        ax.plot([c, 2 * c], [-sn, 0], color=GRAY, lw=1.2, ls="--")
        arrow(ax, (0, 0), (2 * c, 0), color=PURPLE, lw=2.8)
        ax.text(2 * c + 0.08, 0.1, "2 cos θ", ha="left", va="bottom", fontsize=15, color=PURPLE,
                fontstyle="italic")
        ax.text(0, -1.62, "the sum is real", ha="center", va="top", fontsize=13, color=GRAY)
        save(fig, "L02-conjugates.svg")
        return
    # Tip to tail, in the colors the equation uses: cos θ along the real axis,
    # then j sin θ straight up to the point.
    ax.plot([0, c], [0, 0], color=PURPLE, lw=3.0, solid_capstyle="butt", zorder=2)
    ax.plot([c, c], [0, sn], color=TEAL, lw=3.0, solid_capstyle="butt", zorder=2)
    ax.text(c / 2, -0.09, "cos θ", ha="center", va="top", fontsize=15, color=PURPLE, fontstyle="italic")
    # Reads up the leg: set level, the label would run across the circle.
    ax.text(c + 0.06, sn / 2 - 0.09, "j sin θ", ha="left", va="center", fontsize=14, color=TEAL,
            fontstyle="italic", rotation=90)
    ax.plot(0, 1, "o", ms=7, color=NAVY, zorder=4)
    ax.text(-0.09, 1.07, "j", ha="right", va="bottom", fontsize=16, color=NAVY, fontstyle="italic")
    ax.text(-0.78, -0.92, "radius 1", ha="right", va="top", fontsize=12.5, color=GRAY)
    save(fig, "L02-unit-circle.svg")


def phasor(mode="plain"):
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    if mode == "sum":
        ax.set_aspect("equal"); bare(ax)
        arrow(ax, (-1.2, 0), (5.6, 0), color=GRAY, lw=1.2, ms=12, z=1)
        arrow(ax, (0, -4.9), (0, 1.3), color=GRAY, lw=1.2, ms=12, z=1)
        ax.text(5.6, 0.12, "Re", ha="right", va="bottom", fontsize=13, color=GRAY)
        ax.text(0.12, 1.3, "Im", ha="left", va="top", fontsize=13, color=GRAY)
        arrow(ax, (0, 0), (3, 0), color=NAVY, lw=2.6)
        arrow(ax, (3, 0), (3, -4), color=NAVY, lw=2.6)
        arrow(ax, (0, 0), (3, -4), color=PURPLE, lw=2.8)
        ax.text(1.5, 0.18, "3", ha="center", va="bottom", fontsize=16, color=NAVY)
        ax.text(3.18, -2.0, "−j4", ha="left", va="center", fontsize=16, color=NAVY)
        ax.text(1.25, -2.35, "5", ha="right", va="center", fontsize=16, color=PURPLE)
        a = np.linspace(0, -np.arctan2(4, 3), 40)
        ax.plot(0.9 * np.cos(a), 0.9 * np.sin(a), color=PURPLE, lw=1.5)
        ax.text(1.12, -0.42, "−53.1°", ha="left", va="center", fontsize=14, color=PURPLE)
        ax.set_xlim(-1.3, 5.8); ax.set_ylim(-5.0, 1.5)
        save(fig, "L02-phasor-sum.svg")
        return
    _plane(ax)
    ph = np.radians(35)
    A = 1.15 if mode == "plain" else 0.95
    c, sn = A * np.cos(ph), A * np.sin(ph)
    arrow(ax, (0, 0), (c, sn), color=NAVY, lw=2.8)
    a = np.linspace(0, ph, 40)
    # On the definition frame the amplitude is purple and the phase teal, as
    # in the steps beside it; on the derivative frame the angle is not the point.
    phc = TEAL if mode == "plain" else GRAY
    ax.plot(0.36 * np.cos(a), 0.36 * np.sin(a), color=phc, lw=1.8 if mode == "plain" else 1.5)
    ax.text(0.47, 0.14, "ϕ", fontsize=16, color=phc, fontstyle="italic", ha="center", va="center")
    if mode == "plain":
        ax.text(c + 0.06, sn + 0.06, "Ṽ", ha="left", va="bottom", fontsize=17, color=NAVY,
                fontstyle="italic")
        ax.text(c / 2 - 0.1, sn / 2 + 0.12, "A", ha="right", va="bottom", fontsize=17, color=PURPLE,
                fontstyle="italic")
        ax.plot([c, c], [0, sn], color=GRAY, lw=1.2, ls="--")
        ax.plot([0, c], [0, 0], color=GRAY, lw=3.0, solid_capstyle="butt", zorder=2)
        ax.text(c / 2, -0.09, "A cos ϕ", ha="center", va="top", fontsize=15, color=GRAY,
                fontstyle="italic")
        ax.text(0, -1.62, "the real part is v(t) at t = 0", ha="center", va="top", fontsize=13,
                color=GRAY)
        save(fig, "L02-phasor.svg")
        return
    ax.text(c + 0.06, sn + 0.06, "Ṽ", ha="left", va="bottom", fontsize=17, color=NAVY, fontstyle="italic")
    k = 1.3
    arrow(ax, (0, 0), (-k * sn, k * c), color=PURPLE, lw=2.8)
    ax.text(-k * sn - 0.04, k * c + 0.06, "jωṼ", ha="center", va="bottom", fontsize=17, color=PURPLE,
            fontstyle="italic")
    q = 0.16
    ux, uy = np.cos(ph), np.sin(ph)
    ax.plot([q * ux, q * ux - q * uy, -q * uy], [q * uy, q * uy + q * ux, q * ux], color=GRAY, lw=1.3)
    ax.text(0, -1.62, "multiplying by j turns a phasor 90° ahead", ha="center", va="top",
            fontsize=13, color=GRAY)
    save(fig, "L02-phasor-derivative.svg")


def e_force():
    fig, ax = plt.subplots(figsize=(5.4, 4.0))
    ax.set_aspect("equal"); bare(ax)
    from matplotlib.patches import Rectangle, Circle
    ax.add_patch(Rectangle((0, 0), 5, 2.4, fc="#e3edf6", ec="none"))
    ax.add_patch(Rectangle((0, 2.4), 5, 0.22, fc="#9aa8b6", ec=INK, lw=1.0))
    ax.add_patch(Rectangle((0, -0.22), 5, 0.22, fc="#9aa8b6", ec=INK, lw=1.0))
    for x in np.linspace(0.5, 4.5, 6):
        ax.text(x, 2.86, "+", ha="center", va="center", fontsize=15, color=RED)
        ax.text(x, -0.48, "−", ha="center", va="center", fontsize=17, color=BLUE)
    for x in (0.6, 1.5, 3.9, 4.6):
        arrow(ax, (x, 2.2), (x, 0.2), color=NAVY, lw=1.8, ms=14)
    ax.text(0.78, 1.2, "E", ha="left", va="center", fontsize=17, color=NAVY, fontweight="bold")
    ax.add_patch(Circle((2.7, 1.55), 0.2, fc=RED, ec=INK, lw=1.0, zorder=4))
    ax.text(2.7, 1.55, "+", ha="center", va="center", fontsize=13, color="white", zorder=5)
    ax.text(2.42, 1.55, "q", ha="right", va="center", fontsize=16, color=RED, fontstyle="italic")
    arrow(ax, (2.7, 1.33), (2.7, 0.45), color=PURPLE, lw=3.0, ms=18)
    ax.text(2.86, 0.85, "F", ha="left", va="center", fontsize=16, color=PURPLE, fontstyle="italic")
    ax.text(5.15, 1.2, "ε", ha="left", va="center", fontsize=18, color=GRAY, fontstyle="italic")
    ax.set_xlim(-0.2, 5.6); ax.set_ylim(-0.8, 3.15)
    save(fig, "L02-e-force.svg")


def b_force():
    fig, ax = plt.subplots(figsize=(5.4, 4.0))
    ax.set_aspect("equal"); bare(ax)
    from matplotlib.patches import Circle
    for x in np.arange(0.5, 5.1, 0.9):
        for y in np.arange(0.4, 3.3, 0.9):
            if 1.3 < x < 3.6 and 1.8 < y < 2.6:      # room for the force label
                continue
            ax.add_patch(Circle((x, y), 0.13, fc="none", ec="#9aa8b6", lw=1.0))
            ax.plot([x - 0.09, x + 0.09], [y - 0.09, y + 0.09], color="#9aa8b6", lw=1.0)
            ax.plot([x - 0.09, x + 0.09], [y + 0.09, y - 0.09], color="#9aa8b6", lw=1.0)
    ax.text(5.03, 3.5, "B, into the page", ha="right", va="bottom", fontsize=13.5, color=GRAY)
    R = 2.6
    t = np.linspace(-np.pi / 2, -np.pi / 2 + 1.25, 80)
    ax.plot(1.2 + R * np.cos(t), 0.85 + R + R * np.sin(t), color=GRAY, lw=1.4, ls="--")
    ax.add_patch(Circle((1.2, 0.85), 0.2, fc=RED, ec=INK, lw=1.0, zorder=4))
    ax.text(1.2, 0.85, "+", ha="center", va="center", fontsize=13, color="white", zorder=5)
    ax.text(0.92, 0.85, "q", ha="right", va="center", fontsize=16, color=RED, fontstyle="italic")
    arrow(ax, (1.42, 0.85), (2.75, 0.85), color=NAVY, lw=2.8, ms=18)
    ax.text(2.82, 0.85, "v", ha="left", va="center", fontsize=17, color=NAVY, fontweight="bold")
    arrow(ax, (1.2, 1.07), (1.2, 2.3), color=PURPLE, lw=3.0, ms=18)
    ax.text(1.36, 2.15, "F", ha="left", va="center", fontsize=16, color=PURPLE, fontstyle="italic")
    ax.set_xlim(0, 5.4); ax.set_ylim(0, 3.95)
    save(fig, "L02-b-force.svg")


def conductor():
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.set_aspect("equal"); bare(ax)
    from matplotlib.patches import Polygon, Ellipse
    ax.add_patch(Polygon([(0.4, 0.5), (5.0, 0.5), (5.0, 1.9), (0.4, 1.9)], fc="#e9c9a3", ec=INK, lw=1.2))
    ax.add_patch(Ellipse((5.0, 1.2), 0.5, 1.4, fc="#d8ad7c", ec=INK, lw=1.2, zorder=3))
    ax.add_patch(Ellipse((0.4, 1.2), 0.5, 1.4, fc="#e9c9a3", ec=INK, lw=1.2, zorder=1))
    for y in (0.85, 1.2, 1.55):
        arrow(ax, (1.0, y), (4.2, y), color=PURPLE, lw=2.0, ms=14, z=4)
    ax.text(2.6, 2.02, "J", ha="center", va="bottom", fontsize=17, color=PURPLE, fontstyle="italic")
    arrow(ax, (1.0, 0.02), (4.2, 0.02), color=NAVY, lw=2.4, ms=16)
    ax.text(4.3, 0.02, "E", ha="left", va="center", fontsize=17, color=NAVY, fontweight="bold")
    ax.annotate("area A", xy=(5.05, 1.5), xytext=(5.5, 2.45), fontsize=13.5, color=GRAY,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=1.0))
    ax.text(2.6, 1.2 - 0.02, "", ha="center")
    ax.text(0.1, 2.5, "conductivity σ", ha="left", va="center", fontsize=13.5, color=GRAY)
    ax.set_xlim(0, 6.2); ax.set_ylim(-0.35, 2.8)
    save(fig, "L02-conductor.svg")


if __name__ == "__main__":
    fields()
    traveling_pulse()
    sinusoid()
    unit_circle()
    unit_circle(conj=True)
    phasor("plain")
    phasor("derivative")
    phasor("sum")
    e_force()
    b_force()
    conductor()
