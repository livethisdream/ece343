#!/usr/bin/env python3
"""L15 figures: Lab 1, day 1, reflection on the NanoVNA.

    L15-vna.svg        what a VNA does on port 1: a source sends a wave to the
                       load (purple), a coupler picks off the wave that comes
                       back (teal), and two receivers measure them
    L15-db.svg         the analyzer's magnitude grid, 10 dB a division with
                       0 dB at the top: a load that reflects everything
                       (purple) and where a good 50 Ω load reads (teal)
    L15-cal-plane.svg  the hardware between port 1 and the load (purple) and
                       the calibration plane at the clip tips (teal)
    L15-capacitor.svg  a capacitor on the Smith chart: a point on the rim at
                       the angle −2φ (purple), which moves clockwise from the
                       open as the frequency rises

The VNA and calibration figures are wide and short, because each sits above
the caption row of a figure-first frame. The other two sit beside a step column. The
capacitor chart is general, with no frequencies marked: the packet asks each
team to plot the 470 pF capacitor's own points before the lab.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l15_figures.py   ->   book/extras/viz/img/L15-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l03_figures import resistor, lab, save, NAVY, PURPLE, TEAL, GRAY, INK  # noqa: E402
from l02_figures import arrow, bare  # noqa: E402
import l10_smith_base as smith  # noqa: E402

FADE = "#b9c2cc"      # parts a frame is not about
RULE = "#c7d2e0"      # grid lines
MINUS = "\u2212"


def wave_label(ax, x, y, sign, color, size=17, ha="center"):
    """V with the subscript 0 and a superscript sign, as the steps write it."""
    t = lab(ax, x, y, "V", "0", size=size, color=color, ha=ha)
    fig = ax.figure
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sign, (x, y), xytext=(shift + 0.5, size * 0.42), textcoords="offset points",
                fontsize=size * 0.75, color=color, ha="left", va="center")


def box(ax, x, y, w, h, color=INK, lw=1.6, fill="none", r=0.12):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fill, ec=color, lw=lw))


def sma(ax, x, y, color=INK):
    """A port: a short barrel on the edge of the instrument."""
    ax.add_patch(Rectangle((x - 0.05, y - 0.2), 0.34, 0.4, fc="white", ec=color, lw=1.5, zorder=3))


# ---------------------------------------------------------------------------
def vna():
    """Port 1 of a VNA with a load on it."""
    fig, ax = plt.subplots(figsize=(8.6, 2.25))
    ax.set_aspect("equal"); ax.axis("off")
    y = 2.3                                  # the signal path
    box(ax, 0, 0, 8.3, 3.5, color=GRAY, lw=1.4, r=0.25)
    ax.text(0.3, 0.45, "VNA", fontsize=15, color=GRAY, ha="left", va="center", fontweight="bold")
    # source
    ax.add_patch(Circle((1.2, y), 0.48, fc="none", ec=INK, lw=1.6))
    t = np.linspace(-0.3, 0.3, 60)
    ax.plot(1.2 + t, y + 0.2 * np.sin(np.pi * t / 0.3), color=INK, lw=1.5)
    ax.text(1.2, y - 0.62, "source", fontsize=14, color=INK, ha="center", va="top")
    # coupler
    ax.plot([1.68, 3.7], [y, y], color=INK, lw=1.6)
    box(ax, 3.7, y - 0.5, 2.0, 1.0)
    ax.text(4.7, y, "coupler", fontsize=14, color=INK, ha="center", va="center")
    ax.plot([5.7, 8.3], [y, y], color=INK, lw=1.6)
    sma(ax, 8.3, y)
    ax.text(8.2, y + 0.42, "port 1", fontsize=14, color=INK, ha="right", va="bottom")
    # the two receivers under the coupler
    for x, col, name in ((4.0, PURPLE, "sent"), (5.3, TEAL, "returned")):
        arrow(ax, (x, y - 0.5), (x, 1.05), color=col, lw=2.0, ms=14)
    box(ax, 2.25, 0.3, 1.95, 0.75, color=PURPLE)
    box(ax, 4.5, 0.3, 1.95, 0.75, color=TEAL)
    ax.text(3.225, 0.675, "receiver", fontsize=12.5, color=PURPLE, ha="center", va="center")
    ax.text(5.475, 0.675, "receiver", fontsize=12.5, color=TEAL, ha="center", va="center")
    # port 2, which this lab leaves open
    sma(ax, 8.3, 0.675, color=FADE)
    ax.plot([7.2, 8.3], [0.675, 0.675], color=FADE, lw=1.6)
    ax.text(8.2, 1.0, "port 2", fontsize=14, color=GRAY, ha="right", va="bottom")
    # cable and load
    ax.plot([8.59, 12.6], [y, y], color=INK, lw=1.6)
    box(ax, 12.6, y - 0.7, 1.7, 1.4, color=NAVY, lw=2.0, fill="#e3edf6")
    lab(ax, 13.4, y, "Z", "L", size=19, color=NAVY)
    ax.text(13.45, y + 0.85, "load", fontsize=14, color=NAVY, ha="center", va="bottom")
    # the two waves
    arrow(ax, (9.2, y + 0.55), (12.0, y + 0.55), color=PURPLE, lw=3.0, ms=20)
    wave_label(ax, 10.5, y + 1.05, "+", PURPLE, size=19)
    arrow(ax, (12.0, y - 0.55), (9.2, y - 0.55), color=TEAL, lw=3.0, ms=20)
    wave_label(ax, 10.5, y - 1.1, MINUS, TEAL, size=19)
    ax.set_xlim(-0.2, 14.6); ax.set_ylim(-0.2, 3.9)
    save(fig, "L15-vna.svg")


# ---------------------------------------------------------------------------
def db():
    """The magnitude grid as the NanoVNA draws it: 0 dB on the top line and
    10 dB a division below it."""
    fig, ax = plt.subplots(figsize=(6.0, 5.2))
    bare(ax)
    for k in range(0, 7):
        ax.plot([0, 1], [-10 * k] * 2, color=RULE, lw=1.0, zorder=1)
        if k % 2 == 0:
            ax.text(-0.03, -10 * k, f"{MINUS if k else ''}{10 * k} dB", fontsize=14, color=GRAY,
                    ha="right", va="center")
    for x in np.linspace(0, 1, 6):
        ax.plot([x, x], [-60, 0], color=RULE, lw=1.0, zorder=1)
    ax.add_patch(Rectangle((0, -50), 1, 20, fc=TEAL, ec="none", alpha=0.16, zorder=2))
    for yv in (-30, -50):
        ax.plot([0, 1], [yv, yv], color=TEAL, lw=1.6, ls=(0, (5, 3)), zorder=3)
    ax.text(0.5, -40, "a good 50 Ω load", fontsize=16, color=TEAL, ha="center", va="center")
    ax.plot([0, 1], [0, 0], color=PURPLE, lw=4.0, solid_capstyle="butt", zorder=4)
    ax.text(0.5, 2.2, "|Γ| = 1", fontsize=17, color=PURPLE, ha="center", va="bottom",
            fontstyle="italic")
    ax.text(0, -63, "50 kHz", fontsize=14, color=GRAY, ha="left", va="top")
    ax.text(1, -63, "5 MHz", fontsize=14, color=GRAY, ha="right", va="top")
    ax.text(0.5, -63, "frequency", fontsize=14, color=GRAY, ha="center", va="top")
    ax.set_xlim(-0.24, 1.03); ax.set_ylim(-69, 8)
    save(fig, "L15-db.svg")


# ---------------------------------------------------------------------------
def cal_plane():
    """Port 1, the cable, the adapter, and the clip leads, with the plane the
    calibration moves the measurement to."""
    fig, ax = plt.subplots(figsize=(8.6, 2.75))
    ax.set_aspect("equal"); ax.axis("off")
    y = 1.6
    box(ax, 0, 0.4, 2.6, 2.4, color=GRAY, lw=1.4, r=0.25)
    ax.text(1.3, y, "VNA", fontsize=15, color=GRAY, ha="center", va="center", fontweight="bold")
    sma(ax, 2.6, y)
    ax.text(2.95, y + 0.42, "port 1", fontsize=14, color=INK, ha="left", va="bottom")
    # cable
    ax.plot([2.89, 6.0], [y, y], color=PURPLE, lw=5.0, solid_capstyle="butt")
    ax.text(4.45, y - 0.4, "cable", fontsize=15, color=PURPLE, ha="center", va="top")
    # adapter
    ax.add_patch(Rectangle((6.0, y - 0.3), 1.0, 0.6, fc="white", ec=PURPLE, lw=2.0))
    ax.text(6.5, y - 0.5, "adapter", fontsize=15, color=PURPLE, ha="center", va="top")
    # clip leads: two wires that part and end in clips
    xs = np.linspace(7.0, 9.6, 60)
    s = (xs - 7.0) / 2.6
    for sgn in (1, -1):
        ax.plot(xs, y + sgn * 0.55 * (3 * s ** 2 - 2 * s ** 3), color=PURPLE, lw=2.4)
        ax.add_patch(Circle((9.6, y + sgn * 0.55), 0.11, fc=PURPLE, ec=PURPLE, zorder=4))
    ax.text(8.3, y - 0.95, "clip leads", fontsize=15, color=PURPLE, ha="center", va="top")
    # the calibration plane
    ax.plot([9.6, 9.6], [-0.1, 3.25], color=TEAL, lw=2.4, ls=(0, (5, 3)), zorder=3)
    ax.text(9.6, 3.35, "calibration plane, z = 0", fontsize=16, color=TEAL, ha="center", va="bottom")
    # the load across the clips
    ax.plot([9.71, 10.9, 10.9], [y + 0.55, y + 0.55, y + 0.45], color=NAVY, lw=1.8)
    resistor(ax, 10.9, y + 0.45, 10.9, y - 0.45, color=NAVY, lw=1.8)
    ax.plot([9.71, 10.9, 10.9], [y - 0.55, y - 0.55, y - 0.45], color=NAVY, lw=1.8)
    ax.text(11.3, y, "load", fontsize=15, color=NAVY, ha="left", va="center")
    ax.set_xlim(-0.2, 12.6); ax.set_ylim(-0.3, 3.95)
    save(fig, "L15-cal-plane.svg")


# ---------------------------------------------------------------------------
def capacitor():
    """A capacitor is a point on the rim, at the angle −2φ, and the point
    moves clockwise from the open as the frequency rises."""
    fig, ax = plt.subplots(figsize=(5.8, 5.8))
    smith.chart(ax, labels=False)
    two_phi = 58.0                               # degrees, as drawn
    g = np.exp(-1j * np.radians(two_phi))
    # where the point goes as the frequency rises
    th = np.radians(np.linspace(-two_phi - 9, -128, 80))
    ax.plot(1.085 * np.cos(th), 1.085 * np.sin(th), color=GRAY, lw=1.8)
    arrow(ax, (1.085 * np.cos(th[-2]), 1.085 * np.sin(th[-2])),
          (1.085 * np.cos(th[-1]), 1.085 * np.sin(th[-1])), color=GRAY, lw=1.8, ms=16)
    ax.text(0.42, -1.19, "frequency rises", fontsize=15, color=GRAY, ha="center", va="center")
    # the load itself
    smith.gamma_vector(ax, g, color=NAVY, lw=2.6)
    smith.angle_arc(ax, 0, -two_phi, 0.42, color=PURPLE, lw=3.0)
    ax.text(0.5, -0.2, MINUS + "2φ", fontsize=19, color=PURPLE, ha="left", va="center",
            fontstyle="italic")
    ax.text(0.2, -0.52, "Γ", fontsize=19, color=NAVY, ha="right", va="center", fontstyle="italic")
    smith.dot(ax, g, NAVY, size=11)
    smith.dot(ax, 1 + 0j, GRAY, "open", dx=-0.07, dy=0.09, ha="right", size=10, fs=15)
    smith.dot(ax, -1 + 0j, GRAY, "short", dx=0.07, dy=0.09, size=10, fs=15)
    ax.set_xlim(-1.14, 1.2); ax.set_ylim(-1.3, 1.12)
    save(fig, "L15-capacitor.svg")


if __name__ == "__main__":
    vna()
    db()
    cal_plane()
    capacitor()
