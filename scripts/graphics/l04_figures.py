#!/usr/bin/env python3
"""L04 figures: the wave equation and its solution.

    L04-cell-phasor.svg    one section of the line in phasor form: the series
                           impedance (purple) and the shunt admittance (teal)
    L04-cell-lossless.svg  the same section with R′ and G′ removed
    L04-gamma-plane.svg    the propagation constant in the complex plane, with
                           its real part α and its imaginary part jβ
    L04-roots.svg          the two roots of the characteristic equation, −γ
                           and +γ, in the complex plane
    L04-sol-minus.svg      the magnitude of e^(−γz) along the line
    L04-sol-plus.svg       the magnitude of e^(+γz) along the line
    L04-snapshot.svg       the two terms of v(z, t) at one instant, each a
                           sinusoid inside an exponential envelope
    L04-travel.svg         each term at two instants, with one crest followed

Most figures sit beside a step column, so each is drawn on a small canvas
with large type. The two solution figures are panels of a compare frame, and
the travel figure is wide, because it takes the full width of its frame. In
all of these the first term of the solution is purple and the second teal,
as in the steps with them.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l04_figures.py   ->   book/extras/viz/img/L04-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l03_figures import (resistor, inductor, capacitor, terminal, lab, save,  # noqa: E402
                         NAVY, PURPLE, TEAL, GRAY, INK)
from l02_figures import sup, bare, arrow  # noqa: E402

RULE = "#c7d2e0"      # axes and zero lines

# One lossy line for every plot: three wavelengths from the source to the
# load, with an attenuation of 0.2 Np a wavelength so the decay shows.
NLAM = 3.0
ALPHA = 0.2           # Np per wavelength
BETA = 2 * np.pi      # rad per wavelength
Z = np.linspace(-NLAM, 0, 700)


# ---------------------------------------------------------------------------
def cell_phasor(name="L04-cell-phasor.svg", lossless=False):
    """The section of Lesson 3 with its phasors. The two series elements are
    one impedance and the two shunt elements one admittance, and each pair
    takes the color its factor has in the steps. `lossless` removes R′ and
    G′, for the frame that sets them to zero."""
    fig, ax = plt.subplots(figsize=(6.2, 3.9))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb, xe = 2.0, 0.0, 9.4
    if lossless:
        ax.plot([0, 2.9], [yt, yt], color=INK, lw=1.6)
    else:
        ax.plot([0, 0.9], [yt, yt], color=INK, lw=1.6)
        resistor(ax, 0.9, yt, 2.5, yt, color=PURPLE)
        ax.plot([2.5, 2.9], [yt, yt], color=PURPLE, lw=1.6)
    inductor(ax, 2.9, 4.5, yt, color=PURPLE)
    ax.plot([4.5, xe], [yt, yt], color=INK, lw=1.6)
    ax.plot([0, xe], [yb, yb], color=INK, lw=1.6)
    xg, xc = 5.9, 7.5
    if lossless:
        xg = xc = 6.7
    else:
        ax.plot([xg, xg], [yt, 1.65], color=TEAL, lw=1.6)
        resistor(ax, xg, 1.65, xg, 0.35, color=TEAL)
        ax.plot([xg, xg], [0.35, yb], color=TEAL, lw=1.6)
    capacitor(ax, xc, yt, yb, color=TEAL)
    for x in {xg, xc}:
        for y in (yt, yb):
            ax.add_patch(Circle((x, y), 0.05, fc=INK, ec=INK, zorder=3))
    for x in (0, xe):
        for y in (yt, yb):
            terminal(ax, x, y)
    if lossless:
        lab(ax, 3.7, yt + 0.55, "jωL′Δz", size=17, color=PURPLE, va="bottom")
        lab(ax, xc, yb - 0.3, "jωC′Δz", size=17, color=TEAL, va="top")
    else:
        lab(ax, 2.7, yt + 0.55, "(R′ + jωL′)Δz", size=17, color=PURPLE, va="bottom")
        lab(ax, (xg + xc) / 2, yb - 0.3, "(G′ + jωC′)Δz", size=17, color=TEAL, va="top")
    # port voltages and currents
    lab(ax, -0.3, 1.0, "Ṽ(z)", size=15, ha="right")
    lab(ax, xe + 0.3, 1.0, "Ṽ(z + Δz)", size=15, ha="left")
    for x in (0, xe):
        ax.text(x, 1.5, "+", ha="center", va="center", fontsize=13, color=INK)
        ax.text(x, 0.45, "−", ha="center", va="center", fontsize=15, color=INK)
    ax.add_patch(FancyArrowPatch((0.15, yt), (0.75, yt), arrowstyle="-|>",
                                 mutation_scale=14, color=INK, lw=1.6))
    lab(ax, -0.3, yt + 0.3, "Ĩ(z)", size=15, va="bottom")
    ax.add_patch(FancyArrowPatch((xe - 0.75, yt), (xe - 0.15, yt), arrowstyle="-|>",
                                 mutation_scale=14, color=INK, lw=1.6))
    lab(ax, xe + 0.3, yt + 0.3, "Ĩ(z + Δz)", size=15, va="bottom")
    ax.set_xlim(-1.5, xe + 2.5)
    ax.set_ylim(-1.1, 3.4)
    save(fig, name)


# ---------------------------------------------------------------------------
def _plane(ax, lo, hi):
    ax.set_aspect("equal"); bare(ax)
    arrow(ax, (lo, 0), (hi, 0), color=GRAY, lw=1.2, ms=12, z=1)
    arrow(ax, (0, lo), (0, hi), color=GRAY, lw=1.2, ms=12, z=1)
    ax.text(hi, -0.08, "Re", ha="right", va="top", fontsize=13, color=GRAY)
    ax.text(0.06, hi, "Im", ha="left", va="top", fontsize=13, color=GRAY)
    ax.set_xlim(lo - 0.1, hi + 0.1); ax.set_ylim(lo - 0.1, hi + 0.1)


G = np.array([0.72, 1.12])     # γ as drawn: in the first quadrant


def gamma_plane():
    """γ = α + jβ, tip to tail: α along the real axis, then jβ straight up."""
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    _plane(ax, -0.45, 1.6)
    a, b = G
    ax.plot([0, a], [0, 0], color=PURPLE, lw=3.4, solid_capstyle="butt", zorder=2)
    ax.plot([a, a], [0, b], color=TEAL, lw=3.4, solid_capstyle="butt", zorder=2)
    arrow(ax, (0, 0), (a, b), color=NAVY, lw=2.8)
    ax.text(a / 2, -0.09, "α", ha="center", va="top", fontsize=19, color=PURPLE, fontstyle="italic")
    ax.text(a + 0.08, b / 2, "jβ", ha="left", va="center", fontsize=19, color=TEAL, fontstyle="italic")
    ax.text(a / 2 - 0.1, b / 2 + 0.1, "γ", ha="right", va="bottom", fontsize=20, color=NAVY,
            fontstyle="italic")
    save(fig, "L04-gamma-plane.svg")


def roots():
    """The two roots of s² − γ² = 0 are mirror images through the origin."""
    fig, ax = plt.subplots(figsize=(5.0, 5.0))
    _plane(ax, -1.6, 1.6)
    a, b = G
    ax.plot([-a, a], [-b, b], color=RULE, lw=1.4, ls=(0, (5, 3)), zorder=1)
    arrow(ax, (0, 0), (a, b), color=TEAL, lw=2.8)
    arrow(ax, (0, 0), (-a, -b), color=PURPLE, lw=2.8)
    ax.text(a + 0.08, b + 0.04, "+γ", ha="left", va="bottom", fontsize=20, color=TEAL,
            fontstyle="italic")
    ax.text(-a - 0.08, -b - 0.04, "−γ", ha="right", va="top", fontsize=20, color=PURPLE,
            fontstyle="italic")
    ax.text(-1.55, 1.5, "s plane", ha="left", va="top", fontsize=13, color=GRAY)
    save(fig, "L04-roots.svg")


# ---------------------------------------------------------------------------
def _line_axis(ax, y0, ylo, yhi, ends=True):
    """A z axis from the source to the load, with no ticks but the two ends."""
    bare(ax)
    ax.plot([-NLAM, 0], [y0, y0], color=RULE, lw=1.2, zorder=1)
    ax.set_xlim(-NLAM - 0.12, 0.42); ax.set_ylim(ylo, yhi)
    ax.text(0.1, y0, "z", ha="left", va="center", fontsize=15, color=GRAY, fontstyle="italic")
    if ends:
        ax.text(-NLAM, ylo, "source", ha="left", va="bottom", fontsize=13, color=GRAY)
        ax.text(0, ylo, "load", ha="right", va="bottom", fontsize=13, color=GRAY)


def solution(k):
    """One panel: |e^(−γz)| falls as z increases (k = 0), |e^(+γz)| rises
    (k = 1). The two share a scale so the panels compare."""
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    _line_axis(ax, 0, -0.3, 2.15)
    col, sgn, name = ((PURPLE, -1, "−γz"), (TEAL, +1, "+γz"))[k]
    y = np.exp(sgn * ALPHA * Z)
    ax.fill_between(Z, 0, y, color=col, alpha=0.10, lw=0)
    ax.plot(Z, y, color=col, lw=3.2)
    sup(ax, -1.65, 1.95, "e", name, size=20, color=col)
    save(fig, ("L04-sol-minus.svg", "L04-sol-plus.svg")[k])


def _terms(t):
    """The two terms of v(z, t), with both constants equal to 1 at z = 0."""
    return (np.exp(-ALPHA * Z) * np.cos(2 * np.pi * t - BETA * Z),
            np.exp(ALPHA * Z) * np.cos(2 * np.pi * t + BETA * Z))


def snapshot():
    """Each term at one instant: a sinusoid in z inside its envelope."""
    fig, axs = plt.subplots(2, 1, figsize=(5.8, 4.9))
    fwd, bwd = _terms(0.0)
    for ax, v, sgn, col, power in ((axs[0], fwd, -1, PURPLE, "−αz"), (axs[1], bwd, 1, TEAL, "αz")):
        _line_axis(ax, 0, -2.25, 2.25, ends=ax is axs[1])
        env = np.exp(sgn * ALPHA * Z)
        for s in (1, -1):
            ax.plot(Z, s * env, color=GRAY, lw=1.4, ls=(0, (5, 3)))
        ax.plot(Z, v, color=col, lw=2.6)
        if sgn < 0:
            sup(ax, -1.9, np.exp(ALPHA * 1.9) + 0.42, "e", power, size=17, color=GRAY)
        else:
            sup(ax, -1.6, np.exp(-ALPHA * 1.6) + 0.5, "e", power, size=17, color=GRAY)
    fig.subplots_adjust(hspace=0.08)
    save(fig, "L04-snapshot.svg")


def travel():
    """Each term a quarter period apart, side by side: the crest of the first
    has moved toward the load, and the crest of the second toward the source."""
    fig, axs = plt.subplots(1, 2, figsize=(12.4, 3.5))
    t0, t1 = 0.0, 0.25
    for ax, k, col in ((axs[0], 0, PURPLE), (axs[1], 1, TEAL)):
        _line_axis(ax, 0, -2.25, 2.75)
        ax.plot(Z, _terms(t0)[k], color=col, lw=2.0, alpha=0.32)
        ax.plot(Z, _terms(t1)[k], color=col, lw=2.8)
        # the crest nearest the middle of the line, at each instant
        zc = (-1.5 + t0, -1.5 + t1) if k == 0 else (-1.5 - t0, -1.5 - t1)
        amp = [np.exp((-ALPHA if k == 0 else ALPHA) * z) for z in zc]
        ax.plot(zc[0], amp[0], "o", ms=8, mfc="white", mec=col, mew=1.8, zorder=4)
        ax.plot(zc[1], amp[1], "o", ms=9, color=col, zorder=4)
        ya = max(amp) + 0.5
        arrow(ax, (zc[0], ya), (zc[1] + (0.12 if k == 0 else -0.12), ya), color=col, lw=2.4, ms=18)
        for z, a in zip(zc, amp):
            ax.plot([z, z], [a + 0.14, ya], color=col, lw=1.0, ls=":")
        # which curve is which instant, beside the two crest marks
        ax.text(zc[0] + (-0.1 if k == 0 else 0.1), ya, "t", ha="right" if k == 0 else "left",
                va="center", fontsize=15, color=col, alpha=0.6, fontstyle="italic")
        ax.text(zc[1] + (0.24 if k == 0 else -0.24), ya, "t + Δt", ha="left" if k == 0 else "right",
                va="center", fontsize=15, color=col, fontstyle="italic")
        ax.text(-NLAM, 2.6, ("first term", "second term")[k], ha="left", va="center",
                fontsize=15, color=col, fontweight="bold")
    fig.subplots_adjust(wspace=0.12, left=0.02, right=0.98)
    save(fig, "L04-travel.svg")


if __name__ == "__main__":
    cell_phasor()
    cell_phasor("L04-cell-lossless.svg", lossless=True)
    gamma_plane()
    roots()
    solution(0)
    solution(1)
    snapshot()
    travel()
