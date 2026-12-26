#!/usr/bin/env python3
"""L02 figures: scalar and vector fields, and a traveling wave.

    L02-four-ideas.svg      the lesson's four ideas as four small pictures in
                            a row: a field, a wave, a phasor, a material
    L02-field-scalar.svg    a scalar field: the potential of two charges
    L02-field-vector.svg    a vector field: the electric field of the same
                            charges, as arrows
    L02-traveling-pulse.svg a pulse f(x) and the same pulse a time later,
                            f(x - v dt): same shape, moved a distance v dt
    L02-sinusoid.svg        a sinusoidal wave against time (period T) and
                            against position (wavelength)
    L02-unit-circle.svg     e^(j theta) on the unit circle, with its real and
                            imaginary parts
    L02-conjugates.svg      e^(j theta) and e^(-j theta), and their sum
    L02-conjugates-diff.svg e^(j theta) and e^(-j theta), and their difference
    L02-phasor.svg          a phasor: length A, angle phi
    L02-phasor-derivative.svg  a phasor and j omega times it, 90 degrees ahead
                            (Lesson 4 uses it)
    L02-phasor-sum.svg      3 and -j4 added head to tail: 5 at -53.1 degrees
    L02-e-force.svg         a test charge between two charged plates
    L02-b-force.svg         a moving charge in a magnetic field
    L02-conductor.svg       the current density in a conductor, beside the
                            conductivity of three materials on a log scale

The layout of a frame sets the canvas. A figure beside a step column gets the
narrow track, so it is drawn on a small canvas with large type. The panels of
a compare frame (the two fields, the two conjugate figures) are smaller
still, because a panel shows its figure about 250 px high. The figures that
take the full width of a figure-first frame (the four ideas, the pulse, the
conductor) are about six times as wide as they are high.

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


def save(fig, name, tight=True):
    """`tight=False` keeps the canvas as drawn, for a figure whose panels
    have to line up with the captions under it."""
    buf = io.StringIO()
    if tight:
        fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    else:
        fig.savefig(buf, format="svg", transparent=True)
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


def _charges(ax, lim, ylim):
    """The two charges and the frame of a field panel. The positive charge
    is red, which is the convention; the negative one is gray."""
    for cx, cy, q in CHARGES:
        ax.plot(cx, cy, "o", ms=15, color=RED if q > 0 else GRAY, mec="white", mew=1.4, zorder=4)
        ax.text(cx, cy, "+" if q > 0 else "−", ha="center", va="center", color="white",
                fontsize=15, fontweight="bold", zorder=5)
    ax.set_aspect("equal")
    ax.set_xlim(-lim, lim); ax.set_ylim(-ylim, ylim)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#c7d2e0")


def field_scalar():
    """The potential of the two charges: one number at every point, drawn as
    a shade of blue, darker where the potential is higher."""
    fig, ax = plt.subplots(figsize=(4.9, 3.5))
    lim, ylim = 2.6, 1.8
    x, y = np.meshgrid(np.linspace(-lim, lim, 240), np.linspace(-ylim, ylim, 170))
    v = np.clip(potential(x, y), -3, 3)
    ax.contourf(x, y, v, levels=16, cmap="Blues", vmin=-4.2, vmax=3.6)
    ax.contour(x, y, v, levels=np.linspace(-2.5, 2.5, 11), colors="white", linewidths=0.7, linestyles="solid")
    _charges(ax, lim, ylim)
    save(fig, "L02-field-scalar.svg")


def field_vector():
    """The electric field of the same charges: an arrow at every point."""
    fig, ax = plt.subplots(figsize=(4.9, 3.5))
    lim, ylim = 2.6, 1.8
    x, y = np.meshgrid(np.linspace(-lim + 0.2, lim - 0.2, 13), np.linspace(-ylim + 0.2, ylim - 0.2, 9))
    ex, ey = efield(x, y)
    mag = np.hypot(ex, ey)
    near = np.zeros_like(mag, dtype=bool)
    for cx, cy, _ in CHARGES:
        near |= np.hypot(x - cx, y - cy) < 0.3
    ux, uy = np.where(near, np.nan, ex / mag), np.where(near, np.nan, ey / mag)
    ax.quiver(x, y, ux, uy, color=NAVY, scale=19, width=0.0075, headwidth=3.8, pivot="mid")
    _charges(ax, lim, ylim)
    save(fig, "L02-field-vector.svg")


def _pulse(u, a=2.5):
    return np.exp(-((u - a) / 0.7) ** 2)


def traveling_pulse():
    """Wide: it takes the full width of its frame, with room above the
    pulses to write."""
    fig, ax = plt.subplots(figsize=(12.0, 2.5))
    a, shift = 3.6, 6.4
    ax.plot([0, 15.6], [0, 0], color="#c7d2e0", lw=1.4)
    u = np.linspace(-1.7, 1.7, 300)
    ax.plot(a + u, _pulse(u, 0), color=GRAY, lw=2.4, ls="--")
    ax.plot(a + shift + u, _pulse(u, 0), color=NAVY, lw=3.2)
    ax.text(a, 1.1, "f(x) at t", ha="center", va="bottom", fontsize=19, color=GRAY, fontstyle="italic")
    ax.text(a + shift, 1.1, "f(x − vΔt) at t + Δt", ha="center", va="bottom", fontsize=19,
            color=NAVY, fontstyle="italic")
    arrow(ax, (a, 0.5), (a + shift, 0.5), color=PURPLE, lw=2.4, ms=22)
    ax.text(a + shift / 2, 0.56, "vΔt", ha="center", va="bottom", fontsize=21, color=PURPLE,
            fontstyle="italic")
    ax.text(15.8, 0, "x", ha="left", va="center", fontsize=19, color=GRAY, fontstyle="italic")
    ax.set_xlim(0, 16.2); ax.set_ylim(-0.1, 1.5)
    bare(ax)
    save(fig, "L02-traveling-pulse.svg")


def four_ideas():
    """The outline of the lesson as four small pictures in a row: a field, a
    wave, a phasor, a material. Each sits over its caption, so the canvas is
    kept as drawn and the panels are equal quarters."""
    from matplotlib.patches import FancyBboxPatch
    fig, axs = plt.subplots(1, 4, figsize=(12.4, 2.0))
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.04, top=0.96, wspace=0.16)
    for ax in axs:
        bare(ax)

    ax = axs[0]                                   # a field: an arrow at every point
    x, y = np.meshgrid(np.linspace(-2.4, 2.4, 7), np.linspace(-0.7, 0.7, 3))
    ex, ey = efield(0.5 * x, 0.5 * y + 1.0)       # a patch of the field above the two charges
    mag = np.hypot(ex, ey)
    ax.quiver(x, y, ex / mag, ey / mag, color=NAVY, scale=11, width=0.011, headwidth=3.6, pivot="mid")
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-1.15, 1.15)

    ax = axs[1]                                   # a wave: the same shape, moved
    ax.plot([0.6, 9.4], [0, 0], color="#c7d2e0", lw=1.4)
    u = np.linspace(-1.7, 1.7, 200)
    ax.plot(2.7 + u, _pulse(u, 0), color=GRAY, lw=2.2, ls="--")
    ax.plot(7.3 + u, _pulse(u, 0), color=NAVY, lw=3.0)
    arrow(ax, (4.0, 0.5), (6.0, 0.5), color=GRAY, lw=2.0, ms=18)
    ax.set_xlim(0, 10); ax.set_ylim(-0.25, 1.3)

    ax = axs[2]                                   # a phasor: an arrow in the complex plane
    # The panel is 1.6 times as wide as it is high, and so are the limits,
    # so the angle is drawn true.
    arrow(ax, (-0.5, 0), (2.3, 0), color=GRAY, lw=1.4, ms=13, z=1)
    arrow(ax, (0, -0.3), (0, 1.3), color=GRAY, lw=1.4, ms=13, z=1)
    ph = np.radians(32)
    arrow(ax, (0, 0), (1.9 * np.cos(ph), 1.9 * np.sin(ph)), color=NAVY, lw=3.2, ms=20)
    t = np.linspace(0, ph, 30)
    ax.plot(0.7 * np.cos(t), 0.7 * np.sin(t), color=GRAY, lw=1.6)
    ax.set_xlim(-0.95, 2.75); ax.set_ylim(-0.42, 1.42)

    ax = axs[3]                                   # a material, with its three properties
    ax.add_patch(FancyBboxPatch((2.4, 0.2), 5.2, 1.6, boxstyle="round,pad=0,rounding_size=0.18",
                                fc="#e3edf6", ec=NAVY, lw=1.6))
    ax.text(5.0, 1.0, "ε\u00a0\u00a0\u00a0μ\u00a0\u00a0\u00a0σ", ha="center", va="center", fontsize=23, color=NAVY, fontstyle="italic")
    ax.set_xlim(0, 10); ax.set_ylim(0, 2)
    save(fig, "L02-four-ideas.svg", tight=False)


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


def unit_circle():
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


def conjugates(diff=False):
    """A panel of the compare frame: e^(jθ) and its mirror image, with their
    sum in purple (a real number), or with their difference in teal (an
    imaginary one). Both panels use one angle and one scale."""
    fig, ax = plt.subplots(figsize=(4.6, 3.9))
    x0, x1, y0, y1 = -1.45, 2.3, -1.25, 1.95      # one box for both panels
    ax.set_aspect("equal"); bare(ax)
    arrow(ax, (x0, 0), (x1, 0), color=GRAY, lw=1.2, ms=12, z=1)
    arrow(ax, (0, y0), (0, y1), color=GRAY, lw=1.2, ms=12, z=1)
    ax.text(x1, -0.1, "Re", ha="right", va="top", fontsize=14, color=GRAY)
    ax.text(-0.1, y1, "Im", ha="right", va="top", fontsize=14, color=GRAY)
    ax.set_xlim(x0 - 0.05, x1 + 0.05); ax.set_ylim(y0 - 0.05, y1 + 0.05)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(t), np.sin(t), color="#c7d2e0", lw=1.6, zorder=1)
    th = np.radians(55)
    c, sn = np.cos(th), np.sin(th)
    arrow(ax, (0, 0), (c, sn), color=NAVY, lw=2.6)
    sup(ax, c + 0.08, sn + 0.12, "e", "jθ", color=NAVY, size=19)
    if not diff:
        arrow(ax, (0, 0), (c, -sn), color=BLUE, lw=2.6)
        sup(ax, c + 0.08, -sn - 0.12, "e", "−jθ", color=BLUE, size=19)
        for s in (1, -1):
            ax.plot([c, 2 * c], [s * sn, 0], color=GRAY, lw=1.2, ls="--")
        arrow(ax, (0, 0), (2 * c, 0), color=PURPLE, lw=3.0)
        ax.text(2 * c + 0.08, 0.1, "2 cos θ", ha="left", va="bottom", fontsize=18, color=PURPLE,
                fontstyle="italic")
        save(fig, "L02-conjugates.svg")
        return
    # e^(jθ) − e^(−jθ): add the negative of the mirror image.
    arrow(ax, (0, 0), (c, -sn), color=BLUE, lw=1.6, ls=(0, (4, 3)), ms=13)
    sup(ax, c + 0.08, -sn - 0.12, "e", "−jθ", color=BLUE, size=19)
    arrow(ax, (0, 0), (-c, sn), color=BLUE, lw=2.6)
    sup(ax, -c - 0.34, sn + 0.04, "−e", "−jθ", color=BLUE, size=19, ha="right")
    for s in (1, -1):
        ax.plot([s * c, 0], [sn, 2 * sn], color=GRAY, lw=1.2, ls="--")
    arrow(ax, (0, 0), (0, 2 * sn), color=TEAL, lw=3.0)
    ax.text(0.16, 2 * sn - 0.1, "j2 sin θ", ha="left", va="bottom", fontsize=18, color=TEAL,
            fontstyle="italic")
    save(fig, "L02-conjugates-diff.svg")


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
        ax.text(x, -0.48, "−", ha="center", va="center", fontsize=17, color=GRAY)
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
    """Wide, for a figure-first frame: the conductor at left, and at right
    the conductivity of three materials on a logarithmic axis."""
    from matplotlib.patches import Polygon, Ellipse
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.4, 2.6), gridspec_kw=dict(width_ratios=[5, 7]))
    fig.subplots_adjust(wspace=0.06)
    ax.set_aspect("equal"); bare(ax)
    ax.add_patch(Polygon([(0.4, 0.5), (5.0, 0.5), (5.0, 1.9), (0.4, 1.9)], fc="#e9c9a3", ec=INK, lw=1.2))
    ax.add_patch(Ellipse((5.0, 1.2), 0.5, 1.4, fc="#d8ad7c", ec=INK, lw=1.2, zorder=3))
    ax.add_patch(Ellipse((0.4, 1.2), 0.5, 1.4, fc="#e9c9a3", ec=INK, lw=1.2, zorder=1))
    for y in (0.85, 1.2, 1.55):
        arrow(ax, (1.0, y), (4.2, y), color=PURPLE, lw=2.2, ms=16, z=4)
    ax.text(2.6, 2.02, "J", ha="center", va="bottom", fontsize=21, color=PURPLE, fontstyle="italic")
    arrow(ax, (1.0, 0.05), (4.2, 0.05), color=NAVY, lw=2.6, ms=18)
    ax.text(4.32, 0.05, "E", ha="left", va="center", fontsize=21, color=NAVY, fontweight="bold")
    ax.text(5.42, 1.2, "σ", ha="left", va="center", fontsize=22, color=GRAY, fontstyle="italic")
    ax.set_xlim(-0.1, 6.1); ax.set_ylim(-0.3, 2.65)

    # σ in S/m, by its exponent
    bare(bx)
    lo, hi = -17, 9.5
    arrow(bx, (lo, 0), (hi, 0), color=GRAY, lw=1.4, ms=14, z=1)
    for e in range(-16, 9, 4):
        bx.plot([e, e], [-0.07, 0.07], color=GRAY, lw=1.2)
    bx.text(hi + 0.2, 0, "σ", ha="left", va="center", fontsize=20, color=GRAY, fontstyle="italic")
    for e, name, base, power in ((-15, "polyethylene", "10", "−15"),
                                 (np.log10(4), "seawater", "4", ""),
                                 (np.log10(5.8e7), "copper", "5.8 × 10", "7")):
        bx.plot(e, 0, "o", ms=12, color=NAVY, zorder=4)
        bx.text(e, 0.3, name, ha="center", va="bottom", fontsize=18, color=INK)
        # base, raised exponent, unit: three pieces set left to right and
        # centered on the dot as one label
        parts = [(base, 17, 0)] + ([(power, 12.5, 6)] if power else []) + [(" S/m", 17, 0)]
        widths = []
        for txt, size, _ in parts:
            t = bx.text(0, 0, txt.replace(" ", "\u00a0"), fontsize=size)
            fig.canvas.draw()
            widths.append(t.get_window_extent(renderer=fig.canvas.get_renderer()).width / fig.dpi * 72)
            t.remove()
        x0 = -sum(widths) / 2
        for (txt, size, rise), w in zip(parts, widths):
            bx.annotate(txt.replace(" ", "\u00a0"), (e, -0.3), xytext=(x0, -17 + rise),
                        textcoords="offset points", fontsize=size, color=GRAY, ha="left", va="baseline")
            x0 += w
    bx.set_xlim(lo - 0.5, hi + 1.6); bx.set_ylim(-1.0, 1.0)
    save(fig, "L02-conductor.svg")


if __name__ == "__main__":
    four_ideas()
    field_scalar()
    field_vector()
    traveling_pulse()
    sinusoid()
    unit_circle()
    conjugates()
    conjugates(diff=True)
    phasor("plain")
    phasor("derivative")
    phasor("sum")
    e_force()
    b_force()
    conductor()
