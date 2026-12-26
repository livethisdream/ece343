#!/usr/bin/env python3
"""L07 figures: the input impedance of a terminated line.

    L07-line-waves.svg        the line from z = −ℓ to the load at z = 0, with
                              the incident and the reflected wave
    L07-input-impedance.svg   Z_in looking into the line at z = −ℓ, and the
                              single impedance that stands in for line and load
    L07-eighth-wave.svg       Γ for the 150 Ω load and Γ seen λ/8 back, in the
                              complex plane
    L07-source-circuit.svg    a generator V_g with internal impedance Z_g driving
                              the line, and the same circuit with Z_in in its place
    L07-phasors.svg           the incident and reflected voltages of the worked
                              example, added at the input and at the load
    L07-short.svg             the reactance of a shorted line against its length
    L07-open.svg              the reactance of an open line against its length
    L07-stubs.svg             shorted and open stubs, the reactances they stand in for
    L07-matched.svg           a matched line: Z_in = Z_0 at any length
    L07-half-wave.svg         a half-wave line: Z_in = Z_L
    L07-inversion.svg         a quarter-wave line inverts the load about Z_0
    L07-transformer.svg       a quarter-wave section of impedance Z_1 between
                              the main line and a real load
    L07-power.svg             incident, reflected, and delivered power
    L07-example.svg           the circuit of the example problem

A figure beside a step column is drawn on a small canvas with large type.
The short, open, matched, and half-wave figures are panels of a compare
frame; the source circuit, the transformer, and the example circuit are wide.
Where a frame colors the two waves, purple is the incident wave and teal the
reflected one, as in Lessons 4 to 6. On the other frames purple marks the
first quantity the steps color and teal the second.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l07_figures.py   ->   book/extras/viz/img/L07-*.svg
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
from l06_figures import (lab, sup, vamp, arrow, save,  # noqa: E402
                         NAVY, PURPLE, TEAL, GRAY, INK, RULE)
from l03_figures import capacitor  # noqa: E402

FADE = "#b9c2cc"      # the same wave at the other end of the line

Z0 = 50.0
G_L = (150 - Z0) / (150 + Z0)            # 0.5, the 150 Ω load of the worked examples


# ---------------------------------------------------------------------------
# Drawing pieces
def rich(ax, x, y, s, size=15, color=INK, ha="left", va="center"):
    """One line of plain text with subscripts: in "Z_in = Z_0" the run after
    each underscore is a subscript. A browser sets the text in its own font,
    so nothing here depends on a measured width staying exact: a symbol ends
    at an anchor and its subscript starts there, and a word with no subscript
    is centered on its place."""
    fig = ax.figure
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()

    def width(txt, fs, style):
        t = ax.text(0, 0, txt, fontsize=fs, fontstyle=style)
        w = t.get_window_extent(renderer=rend).width / fig.dpi * 72
        t.remove()
        return w

    words, total = [], 0.0
    for k, word in enumerate(s.split(" ")):
        base, _, sub = word.partition("_")
        wb = width(base, size, "italic")
        ws = width(sub, size * 0.7, "normal") + 0.5 if sub else 0.0
        total += (size * 0.3 if k else 0) + wb + ws
        words.append((base, sub, wb, ws))
    dx = {"left": 0, "center": -total / 2, "right": -total}[ha]
    for k, (base, sub, wb, ws) in enumerate(words):
        dx += size * 0.3 if k else 0
        kw = dict(textcoords="offset points", color=color, va=va)
        if sub:
            ax.annotate(base, (x, y), xytext=(dx + wb, 0), fontsize=size, ha="right",
                        fontstyle="italic", **kw)
            ax.annotate(sub, (x, y), xytext=(dx + wb + 0.5, -size * 0.32), fontsize=size * 0.7,
                        ha="left", **kw)
        else:
            ax.annotate(base, (x, y), xytext=(dx + wb / 2, 0), fontsize=size, ha="center",
                        fontstyle="italic", **kw)
        dx += wb + ws


def rails(ax, x0, x1, yt=2.0, yb=0.0, color=NAVY, lw=5.0):
    """The two conductors of a line."""
    for y in (yt, yb):
        ax.plot([x0, x1], [y, y], color=color, lw=lw, solid_capstyle="butt")


def stub_left(ax, x0, yt=2.0, yb=0.0, d=0.7):
    """Dashes: the line continues toward the source."""
    for y in (yt, yb):
        ax.plot([x0 - d, x0], [y, y], color=NAVY, lw=5.0, ls=(0, (1.2, 0.9)), solid_capstyle="butt")


def load_box(ax, x0, x, yt=2.0, yb=0.0, color=INK):
    """Thin wires from the end of the line at x0 to a load drawn at x."""
    for y in (yt, yb):
        ax.plot([x0, x], [y, y], color=INK, lw=1.6)
    h = (yt - yb) / 2
    ax.plot([x, x], [yt, yb + h + 0.5], color=INK, lw=1.6)
    ax.plot([x, x], [yb + h - 0.5, yb], color=INK, lw=1.6)
    ax.add_patch(Rectangle((x - 0.22, yb + h - 0.5), 0.44, 1.0, fc="none", ec=color, lw=1.8))


def term(ax, x, y):
    """An open terminal: a small ring, with no fill so it sits on either page."""
    ax.add_patch(Circle((x, y), 0.09, fc="none", ec=INK, lw=1.5, zorder=4))


def zmark(ax, x, txt, y=-0.35, size=14):
    ax.plot([x, x], [y, y - 0.25], color=GRAY, lw=1.2)
    ax.text(x, y - 0.37, txt, fontsize=size, color=GRAY, ha="center", va="top", fontstyle="italic")


def span(ax, x0, x1, y, txt, size=15, color=GRAY):
    ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="<|-|>", color=color, lw=1.2))
    ax.text((x0 + x1) / 2, y + 0.13, txt, fontsize=size, color=color, ha="center", va="bottom",
            fontstyle="italic")


def generator(ax, x, x1, yt=2.0, yb=0.0, vg="V_g", zg="Z_g"):
    """A source at x with a series impedance on the top wire, ending at x1."""
    ax.add_patch(Circle((x, 1.0), 0.42, fc="none", ec=INK, lw=1.6, zorder=3))
    ax.text(x, 1.22, "+", fontsize=12, color=INK, ha="center", va="center", zorder=4)
    ax.text(x, 0.76, "−", fontsize=12, color=INK, ha="center", va="center", zorder=4)
    ax.plot([x, x], [1.42, yt], color=INK, lw=1.6)
    ax.plot([x, x], [yb, 0.58], color=INK, lw=1.6)
    ax.plot([x, x1], [yb, yb], color=INK, lw=1.6)
    xa, xb = x + 0.6, x + 1.6
    ax.plot([x, xa], [yt, yt], color=INK, lw=1.6)
    ax.plot([xb, x1], [yt, yt], color=INK, lw=1.6)
    ax.add_patch(Rectangle((xa, yt - 0.22), xb - xa, 0.44, fc="none", ec=INK, lw=1.6, zorder=3))
    if "_" in vg:                                      # symbols
        rich(ax, x - 0.62, 1.0, vg, size=16, ha="right")
        rich(ax, (xa + xb) / 2, yt + 0.75, zg, size=16, ha="center")
    else:                                              # values
        ax.text(x - 0.62, 1.0, vg, fontsize=16, color=INK, ha="right", va="center")
        ax.text((xa + xb) / 2, yt + 0.75, zg, fontsize=16, color=INK, ha="center", va="center")


# ---------------------------------------------------------------------------
def line_waves():
    """Lesson 6's line with both ends named: the source end at z = −ℓ and the
    load at z = 0, and the two waves between them."""
    fig, ax = plt.subplots(figsize=(6.4, 3.9))
    ax.set_aspect("equal"); ax.axis("off")
    for y in (2, 0):
        ax.plot([0, 0.9], [y, y], color=INK, lw=1.6)
        term(ax, 0, y)
    rails(ax, 0.9, 6.6)
    lab(ax, 3.75, 2.45, "Z", "0", size=16, color=NAVY)
    load_box(ax, 6.6, 7.4)
    lab(ax, 7.8, 1.0, "Z", "L", size=16, ha="left")
    arrow(ax, (2.4, 1.4), (5.4, 1.4), PURPLE, lw=2.6, ms=20)
    vamp(ax, 2.05, 1.4, "V", "+", color=PURPLE)
    arrow(ax, (5.4, 0.6), (2.4, 0.6), TEAL, lw=2.6, ms=20)
    vamp(ax, 6.05, 0.6, "ΓV", "+", color=TEAL)
    zmark(ax, 0.9, "z = −ℓ"); zmark(ax, 6.6, "z = 0")
    span(ax, 0.9, 6.6, 3.0, "ℓ")
    ax.set_xlim(-0.5, 8.7); ax.set_ylim(-1.35, 3.7)
    save(fig, "L07-line-waves.svg")


def input_impedance():
    """Above, the line and its load, and Z_in looking in at z = −ℓ. Below,
    the one impedance the source cannot tell from them."""
    fig, ax = plt.subplots(figsize=(6.4, 5.6))
    ax.set_aspect("equal"); ax.axis("off")
    y0 = 4.4                                           # the upper drawing
    for y in (y0 + 2, y0):
        ax.plot([0, 0.9], [y, y], color=INK, lw=1.6)
        term(ax, 0, y)
    rails(ax, 0.9, 6.0, yt=y0 + 2, yb=y0)
    lab(ax, 3.45, y0 + 1.0, "Z", "0", size=17, color=NAVY)
    load_box(ax, 6.0, 6.8, yt=y0 + 2, yb=y0)
    lab(ax, 7.2, y0 + 1.0, "Z", "L", size=16, ha="left")
    arrow(ax, (-1.3, y0 + 1.0), (-0.25, y0 + 1.0), PURPLE, lw=2.4, ms=18)
    lab(ax, -1.85, y0 + 1.0, "Z", "in", size=17, color=PURPLE, ha="right")
    zmark(ax, 0.9, "z = −ℓ", y=y0 - 0.35); zmark(ax, 6.0, "z = 0", y=y0 - 0.35)
    # the lower drawing: the same terminals with one impedance across them
    for y in (2, 0):
        ax.plot([0, 2.0], [y, y], color=INK, lw=1.6)
        term(ax, 0, y)
    ax.plot([2.0, 2.0], [2, 1.5], color=INK, lw=1.6)
    ax.plot([2.0, 2.0], [0.5, 0], color=INK, lw=1.6)
    ax.add_patch(Rectangle((1.78, 0.5), 0.44, 1.0, fc="none", ec=PURPLE, lw=2.2))
    lab(ax, 2.45, 1.0, "Z", "in", size=17, color=PURPLE, ha="left")
    arrow(ax, (-1.3, 1.0), (-0.25, 1.0), PURPLE, lw=2.4, ms=18)
    lab(ax, -1.85, 1.0, "Z", "in", size=17, color=PURPLE, ha="right")
    ax.text(4.3, 1.0, "the same to\nthe source", fontsize=13, color=GRAY, ha="left", va="center")
    ax.set_xlim(-2.9, 8.1); ax.set_ylim(-0.4, y0 + 2.5)
    save(fig, "L07-input-impedance.svg")


def eighth_wave():
    """Γ at the 150 Ω load and Γ seen λ/8 toward the source: the same
    length, turned 90° clockwise."""
    fig, ax = plt.subplots(figsize=(5.2, 4.8))
    ax.set_aspect("equal"); ax.axis("off")
    r = 1.22
    arrow(ax, (-r, 0), (r, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -r), (0, r), RULE, lw=1.2, ms=11, z=1)
    ax.text(r + 0.04, 0, "Re Γ", fontsize=13, color=GRAY, ha="left", va="center")
    ax.text(0, r + 0.04, "Im Γ", fontsize=13, color=GRAY, ha="center", va="bottom")
    ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=GRAY, lw=1.3, zorder=2))
    ax.add_patch(Circle((0, 0), G_L, fc="none", ec=GRAY, lw=1.1, ls=(0, (5, 3)), zorder=2))
    arrow(ax, (0, 0), (G_L, 0), PURPLE, lw=3.0, ms=20, z=5)
    arrow(ax, (0, 0), (0, -G_L), TEAL, lw=3.0, ms=20, z=5)
    ax.text(0.27, 0.07, "150 Ω", fontsize=17, color=PURPLE, ha="center", va="bottom")
    ax.text(0, -G_L - 0.07, "30 − j40 Ω", fontsize=17, color=TEAL, ha="center", va="top")
    # the turn, clockwise, toward the source
    ax.add_patch(Arc((0, 0), 0.56, 0.56, theta1=-82, theta2=0, color=NAVY, lw=1.8, zorder=4))
    th = np.radians(-82)
    arrow(ax, (0.28 * np.cos(th + 0.1), 0.28 * np.sin(th + 0.1)),
          (0.28 * np.cos(th), 0.28 * np.sin(th)), NAVY, lw=0, ms=14)
    ax.text(0.31, -0.25, "90°", fontsize=15, color=NAVY, ha="left", va="center")
    ax.text(1.03, -0.06, "1", fontsize=13, color=GRAY, ha="left", va="top")
    ax.text(-0.36, 0.36, "0.5", fontsize=13, color=GRAY, ha="right", va="bottom")
    ax.set_xlim(-r - 0.05, r + 0.45); ax.set_ylim(-r - 0.05, r + 0.25)
    save(fig, "L07-eighth-wave.svg")


def source_circuit():
    """Left: the generator, the line, and the load. Right: the same generator
    with the line and load replaced by Z_in."""
    fig, axs = plt.subplots(1, 2, figsize=(10.4, 3.0), gridspec_kw=dict(width_ratios=[1.75, 1]))
    ax = axs[0]
    ax.set_aspect("equal"); ax.axis("off")
    generator(ax, -1.9, 1.0)
    term(ax, 1.0, 2); term(ax, 1.0, 0)
    rails(ax, 1.09, 6.8)
    lab(ax, 3.9, 1.0, "Z", "0", size=18, color=NAVY)
    load_box(ax, 6.8, 7.6)
    lab(ax, 8.0, 1.0, "Z", "L", size=17, ha="left")
    zmark(ax, 1.0, "z = −ℓ", size=15); zmark(ax, 6.8, "z = 0", size=15)
    ax.set_xlim(-3.3, 9.0); ax.set_ylim(-1.4, 3.1)

    ax = axs[1]
    ax.set_aspect("equal"); ax.axis("off")
    generator(ax, -1.9, 2.0)
    term(ax, 1.0, 2); term(ax, 1.0, 0)
    ax.plot([2.0, 2.0], [2, 1.5], color=INK, lw=1.6)
    ax.plot([2.0, 2.0], [0.5, 0], color=INK, lw=1.6)
    ax.add_patch(Rectangle((1.78, 0.5), 0.44, 1.0, fc="none", ec=PURPLE, lw=2.2))
    lab(ax, 2.45, 1.0, "Z", "in", size=18, color=PURPLE, ha="left")
    ax.text(1.0, 1.52, "+", ha="center", va="center", fontsize=14, color=INK)
    ax.text(1.0, 0.45, "−", ha="center", va="center", fontsize=16, color=INK)
    ax.text(1.0, 1.0, "Ṽ(−ℓ)", ha="center", va="center", fontsize=15, color=INK, fontstyle="italic")
    zmark(ax, 1.0, "z = −ℓ", size=15)
    ax.set_xlim(-3.3, 3.7); ax.set_ylim(-1.4, 3.1)
    fig.subplots_adjust(wspace=0.05, left=0.01, right=0.99)
    save(fig, "L07-source-circuit.svg")


def phasors():
    """The worked example, in volts. At the load the incident wave, 5∠−45°,
    and the reflected wave, 2.5∠−45°, are in phase and add to 7.5∠−45°. At
    the input (faded) the incident wave is 45° earlier and the reflected wave
    45° later, and they add to 5 − j2.5."""
    fig, ax = plt.subplots(figsize=(5.6, 5.4))
    ax.set_aspect("equal"); ax.axis("off")
    arrow(ax, (-0.6, 0), (7.0, 0), RULE, lw=1.2, ms=11, z=1)
    arrow(ax, (0, -6.2), (0, 1.0), RULE, lw=1.2, ms=11, z=1)
    ax.text(7.05, 0, "Re", fontsize=13, color=GRAY, ha="left", va="center")
    ax.text(0, 1.05, "Im", fontsize=13, color=GRAY, ha="center", va="bottom")
    # at the input, z = −ℓ
    arrow(ax, (0, 0), (5, 0), PURPLE, lw=2.2, ms=15, z=3)
    arrow(ax, (5, 0), (5, -2.5), TEAL, lw=2.2, ms=15, z=3)
    for a in ax.patches[-2:]:
        a.set_alpha(0.45)
    arrow(ax, (0, 0), (5, -2.5), NAVY, lw=2.0, ms=15, z=4)
    ax.text(5.25, -2.6, "Ṽ(−ℓ)", fontsize=16, color=NAVY, ha="left", va="center", fontstyle="italic")
    ax.text(5.25, -3.25, "5 − j2.5 V", fontsize=14, color=NAVY, ha="left", va="center")
    # at the load, z = 0: both along −45°, head to tail
    u = np.array([np.cos(-np.pi / 4), np.sin(-np.pi / 4)])
    n = np.array([-u[1], u[0]])                       # to the upper right of the −45° line
    p1, p2 = 5 * u, 7.5 * u
    arrow(ax, (0, 0), tuple(p1), PURPLE, lw=3.2, ms=20, z=5)
    arrow(ax, tuple(p1), tuple(p2), TEAL, lw=3.2, ms=20, z=5)
    q = 2.5 * u - 0.55 * n
    vamp(ax, q[0], q[1], "V", "+", size=17, color=PURPLE)
    q = 6.25 * u - 0.75 * n
    vamp(ax, q[0] + 0.2, q[1], "ΓV", "+", size=17, color=TEAL)
    ax.text(p2[0] + 0.2, p2[1] - 0.1, "Ṽ(0)", fontsize=16, color=NAVY, ha="left", va="center",
            fontstyle="italic")
    ax.text(p2[0] + 0.2, p2[1] - 0.75, "7.5∠−45° V", fontsize=14, color=NAVY, ha="left", va="center")
    ax.plot(*p2, "o", color=NAVY, ms=7, zorder=6)
    ax.add_patch(Arc((0, 0), 2.4, 2.4, theta1=-45, theta2=0, color=GRAY, lw=1.3, zorder=2))
    ax.text(1.35, -0.52, "45°", fontsize=14, color=GRAY, ha="left", va="center")
    ax.set_xlim(-0.8, 8.4); ax.set_ylim(-6.6, 1.5)
    save(fig, "L07-phasors.svg")


# ---------------------------------------------------------------------------
def reactance(kind):
    """X_in/Z_0 of a shorted line (tan βℓ) or an open one (−cot βℓ), against
    its length up to λ/2. Positive is inductive."""
    fig, ax = plt.subplots(figsize=(4.8, 2.1))
    ymax = 3.2
    ax.axhline(0, color=RULE, lw=1.4, zorder=1)
    ax.axvline(0.25, color=RULE, lw=1.2, ls=(0, (4, 3)), zorder=1)
    eps = 0.004
    pieces = ((eps, 0.25 - eps), (0.25 + eps, 0.5 - eps)) if kind == "short" else \
             ((eps, 0.5 - eps),)
    for a, b in pieces:
        el = np.linspace(a, b, 400)
        x = np.tan(2 * np.pi * el) if kind == "short" else -1 / np.tan(2 * np.pi * el)
        keep = np.abs(x) <= ymax * 1.02
        ax.plot(el[keep], x[keep], color=TEAL, lw=3.0, solid_capstyle="round")
    ax.set_xlim(0, 0.5); ax.set_ylim(-ymax, ymax)
    ax.set_xticks([0, 0.25, 0.5]); ax.set_xticklabels(["ℓ = 0", "λ/4", "λ/2"])
    ax.set_yticks([])
    ax.set_ylabel("reactance", fontsize=14, color=GRAY)
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(RULE)
    ax.tick_params(colors=GRAY, length=0, labelsize=14)
    # each label sits in the quarter wavelength it describes, clear of the curve
    (x_ind, h_ind), (x_cap, h_cap) = (((0.015, "left"), (0.485, "right")) if kind == "short" else
                                      ((0.265, "left"), (0.235, "right")))
    ax.text(x_ind, 2.3, "inductive", fontsize=14, color=GRAY, va="center", ha=h_ind)
    ax.text(x_cap, -2.3, "capacitive", fontsize=14, color=GRAY, va="center", ha=h_cap)
    save(fig, f"L07-{kind}.svg")


def stubs():
    """A shorted stub and the inductor it stands in for; an open stub and the
    capacitor it stands in for. Both stubs are shorter than λ/4."""
    fig, axs = plt.subplots(2, 1, figsize=(6.0, 5.4))
    for ax, kind in zip(axs, ("short", "open")):
        ax.set_aspect("equal"); ax.axis("off")
        for y in (2, 0):
            ax.plot([0, 0.6], [y, y], color=INK, lw=1.6)
            term(ax, 0, y)
        rails(ax, 0.6, 3.6)
        if kind == "short":
            ax.plot([3.6, 3.6], [-0.08, 2.08], color=INK, lw=2.6)
        ax.text(2.1, 2.42, "shorted stub" if kind == "short" else "open stub", fontsize=15,
                color=INK, ha="center", va="bottom")
        ax.text(2.1, 1.0, "ℓ < λ/4", fontsize=15, color=GRAY, ha="center", va="center", fontstyle="italic")
        arrow(ax, (4.3, 1.0), (5.3, 1.0), GRAY, lw=1.6, ms=16)
        xe = 6.6
        for y in (2, 0):
            ax.plot([5.9, xe], [y, y], color=INK, lw=1.6)
            term(ax, 5.9, y)
        if kind == "short":                            # a vertical inductor
            ax.plot([xe, xe], [2, 1.6], color=INK, lw=1.6)
            ax.plot([xe, xe], [0.4, 0], color=INK, lw=1.6)
            th = np.linspace(-np.pi / 2, np.pi / 2, 40)
            for k in range(4):
                ax.plot(xe + 0.2 * np.cos(th), 1.45 - 0.3 * k + 0.15 * np.sin(th), color=INK, lw=1.8)
            ax.text(xe + 0.5, 1.0, "L", fontsize=17, color=INK, ha="left", va="center", fontstyle="italic")
        else:
            capacitor(ax, xe, 2.0, 0.0, gap=0.2, w=0.36)
            ax.text(xe + 0.6, 1.0, "C", fontsize=17, color=INK, ha="left", va="center", fontstyle="italic")
        ax.set_xlim(-0.4, 7.6); ax.set_ylim(-0.4, 3.0)
    fig.subplots_adjust(hspace=0.12)
    save(fig, "L07-stubs.svg")


def special(kind):
    """A panel for the matched line or the half-wave line: the line, its
    load, and what the input sees."""
    fig, ax = plt.subplots(figsize=(4.8, 2.9))
    ax.set_aspect("equal"); ax.axis("off")
    for y in (2, 0):
        ax.plot([0, 0.7], [y, y], color=INK, lw=1.6)
        term(ax, 0, y)
    rails(ax, 0.7, 4.6)
    lab(ax, 2.65, 1.0, "Z", "0", size=18, color=NAVY)
    load_box(ax, 4.6, 5.4, color=PURPLE)
    if kind == "matched":
        rich(ax, 5.85, 1.0, "Z_L = Z_0", size=17, color=PURPLE)
        rich(ax, -0.3, 1.0, "Z_in = Z_0", size=17, color=TEAL, ha="right")
        ax.text(2.65, 2.55, "any length", fontsize=15, color=GRAY, ha="center", va="bottom")
    else:
        rich(ax, 5.85, 1.0, "Z_L", size=17, color=PURPLE)
        rich(ax, -0.3, 1.0, "Z_in = Z_L", size=17, color=TEAL, ha="right")
        span(ax, 0.7, 4.6, 2.55, "ℓ = λ/2", size=16)
    ax.set_xlim(-2.9, 8.1); ax.set_ylim(-0.4, 3.5)
    save(fig, f"L07-{kind}.svg")


def inversion():
    """Impedance on a logarithmic axis centered on Z_0 = 50 Ω. A quarter-wave
    line sends each load to its mirror image: 25 Ω to 100 Ω, a short to an
    open."""
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    ax.axis("off")
    xs, xo = -3.3, 3.3                                  # where the short and the open sit
    ax.plot([-2.5, 2.5], [0, 0], color=GRAY, lw=1.6)
    for a, b in ((xs, -2.5), (2.5, xo)):
        ax.plot([a, b], [0, 0], color=GRAY, lw=1.6, ls=(0, (2, 2)))
    for k, txt in ((-2, "12.5"), (-1, "25"), (0, "50"), (1, "100"), (2, "200")):
        ax.plot([k, k], [-0.08, 0.08], color=GRAY, lw=1.4)
        ax.text(k, -0.2, txt, fontsize=14, color=GRAY, ha="center", va="top")
    ax.text(2.62, -0.2, "Ω", fontsize=14, color=GRAY, ha="center", va="top")
    ax.plot([0, 0], [-0.08, 1.75], color=NAVY, lw=1.4, ls=(0, (5, 3)))
    lab(ax, 0, 1.95, "Z", "0", size=17, color=NAVY)
    for x, txt in ((xs, "short"), (xo, "open")):
        ax.plot(x, 0, "o", ms=9, mfc="none", mec=GRAY, mew=1.8)
        ax.text(x, -0.2, txt, fontsize=14, color=GRAY, ha="center", va="top")
    # the two mirror pairs
    t = np.linspace(np.pi, 0, 80)
    ax.plot(xo * np.cos(t), 1.45 * np.sin(t), color=GRAY, lw=1.3, ls=(0, (5, 3)))
    ax.plot(np.cos(t), 0.85 * np.sin(t), color=NAVY, lw=2.2)
    arrow(ax, (np.cos(0.12), 0.85 * np.sin(0.12)), (1, 0.06), NAVY, lw=0, ms=18)
    ax.plot(-1, 0, "o", ms=12, color=PURPLE, zorder=5)
    ax.plot(1, 0, "o", ms=12, color=TEAL, zorder=5)
    rich(ax, -1, -0.95, "Z_L", size=18, color=PURPLE, ha="center")
    rich(ax, 1, -0.95, "Z_in", size=18, color=TEAL, ha="center")
    ax.text(0.12, 1.03, "λ/4", fontsize=15, color=NAVY, ha="left", va="center", fontstyle="italic")
    ax.set_xlim(-3.8, 3.8); ax.set_ylim(-1.3, 2.3)
    save(fig, "L07-inversion.svg")


def transformer():
    """The main line, a quarter-wave section of a different line, and a real
    load. Z_in is what the main line sees at the junction."""
    fig, ax = plt.subplots(figsize=(10.4, 2.9))
    ax.set_aspect("equal"); ax.axis("off")
    stub_left(ax, 0.0)
    rails(ax, 0.0, 5.0)
    lab(ax, 2.2, 1.0, "Z", "0", size=19, color=NAVY)
    rails(ax, 5.0, 9.0, color=PURPLE, lw=7.0)
    lab(ax, 7.3, 1.0, "Z", "1", size=19, color=PURPLE)
    load_box(ax, 9.0, 9.9)
    lab(ax, 10.3, 1.0, "R", "L", size=18, ha="left")
    span(ax, 5.0, 9.0, 2.5, "λ/4", size=17)
    ax.plot([5.0, 5.0], [-0.45, 2.45], color=TEAL, lw=1.6, ls=(0, (4, 3)))
    arrow(ax, (4.25, -0.75), (5.75, -0.75), TEAL, lw=2.4, ms=18)
    rich(ax, 4.05, -0.75, "Z_in", size=18, color=TEAL, ha="right")
    ax.set_xlim(-3.2, 13.6); ax.set_ylim(-1.2, 3.2)
    save(fig, "L07-transformer.svg")


def power():
    """The end of the line: the incident wave carries P_inc toward the load,
    the reflected wave carries |Γ|² of it back, and the load absorbs the rest."""
    fig, ax = plt.subplots(figsize=(6.4, 4.1))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb = 2.4, 0.0
    stub_left(ax, 0.0, yt, yb)
    rails(ax, 0.0, 4.9, yt, yb)
    lab(ax, 1.4, yt + 0.48, "Z", "0", size=16, color=NAVY)
    load_box(ax, 4.9, 6.2, yt, yb)
    lab(ax, 6.65, 1.2, "Z", "L", size=16, ha="left")
    arrow(ax, (0.5, 1.75), (4.2, 1.75), PURPLE, lw=5.0, ms=28)
    rich(ax, 2.2, 1.32, "P_inc", size=17, color=PURPLE, ha="center")
    arrow(ax, (4.2, 0.62), (2.2, 0.62), TEAL, lw=2.4, ms=20)
    rich(ax, 2.0, 0.62, "|Γ|²P_inc", size=17, color=TEAL, ha="right")
    arrow(ax, (4.7, 1.2), (5.75, 1.2), NAVY, lw=3.6, ms=24)
    ax.text(5.2, 1.55, "P", fontsize=17, color=NAVY, ha="center", va="bottom", fontstyle="italic")
    ax.plot([4.9, 4.9], [-0.35, -0.6], color=GRAY, lw=1.2)
    ax.text(4.9, -0.72, "z = 0", fontsize=14, color=GRAY, ha="center", va="top", fontstyle="italic")
    ax.set_xlim(-0.9, 7.6); ax.set_ylim(-1.35, 3.3)
    save(fig, "L07-power.svg")


def example():
    """The example problem's circuit, with its values and room to write."""
    fig, ax = plt.subplots(figsize=(11.0, 3.7))
    ax.set_aspect("equal"); ax.axis("off")
    generator(ax, -1.9, 1.0, vg="20 V", zg="50 Ω")
    term(ax, 1.0, 2); term(ax, 1.0, 0)
    rails(ax, 1.09, 6.8)
    lab(ax, 3.9, 1.0, "Z", "0", size=18, color=NAVY)
    ax.text(3.9, 0.42, "100 Ω", fontsize=16, color=NAVY, ha="center", va="center")
    load_box(ax, 6.8, 7.7)
    ax.text(8.1, 1.0, "200 Ω", fontsize=17, color=INK, ha="left", va="center")
    span(ax, 1.0, 6.8, 2.55, "λ/4", size=17)
    zmark(ax, 1.0, "z = −ℓ", size=15); zmark(ax, 6.8, "z = 0", size=15)
    ax.set_xlim(-4.0, 10.0); ax.set_ylim(-1.4, 3.4)
    save(fig, "L07-example.svg")


if __name__ == "__main__":
    line_waves()
    input_impedance()
    eighth_wave()
    source_circuit()
    phasors()
    reactance("short")
    reactance("open")
    stubs()
    special("matched")
    special("half-wave")
    inversion()
    transformer()
    power()
    example()
