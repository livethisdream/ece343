#!/usr/bin/env python3
"""L16 figures: the two-port black box of the L15-L16 lab.

    L16-lab-loads.svg      the 1 kohm resistor, a fixed point at r = 20; and
                           the 50 ohm resistor in series with 470 pF, which
                           rides the r = 1 circle from 50 kHz to 5 MHz, marked
                           at 2 MHz. Each Gamma is drawn as a ray from the
                           center.
    L16-two-port.svg       the DUT between the analyzer's two ports, with the
                           incident wave a, the reflected wave S11 a (purple),
                           and the transmitted wave S21 a (teal)
    L16-power-balance.svg  the reflected and transmitted power fractions of a
                           lossless low-pass filter, which add to 1
    L16-filter-types.svg   |S21| and |S11| in dB for the four filter types
    L16-cutoff.svg         |S21| of a low-pass filter near its passband edge,
                           with the -3 dB point marked
    L16-reactance.svg      the Smith chart with its inductive upper half and
                           its capacitive lower half tinted

On every figure here the reflected wave, S11, is purple and the transmitted
wave, S21, is teal, as in the steps beside them. The filter curves are
Butterworth responses chosen to show the idea; they are not the lab's DUT.

    python3 scripts/graphics/l16_figures.py   ->   book/extras/viz/img/L16-*.svg
"""

from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt

from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Wedge

from l10_smith_base import chart, gamma, dot, r_circle, save, NAVY, PURPLE, TEAL, GRAY, INK

RULE = "#c7d2e0"      # axes and reference lines
FILL = "#e3edf6"      # the DUT and the analyzer ports

Z0, C = 50.0, 470e-12


def zl(f):
    """Normalized impedance of 50 ohm in series with 470 pF."""
    return (Z0 - 1j / (2 * np.pi * f * C)) / Z0


def ray(ax, g, color):
    ax.annotate("", xy=(g.real, g.imag), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6, mutation_scale=12))


def lab_loads():
    fig, ax = plt.subplots(figsize=(5.4, 5.4))
    chart(ax)
    r_circle(ax, 1, GRAY, lw=1.2, ls="--")

    f = np.logspace(np.log10(50e3), np.log10(5e6), 300)
    g = gamma(zl(f))
    ax.plot(g.real, g.imag, color=PURPLE, lw=2.8, solid_capstyle="round", zorder=4)
    g2 = gamma(zl(2e6))
    ray(ax, g2, PURPLE)
    dot(ax, g[0], PURPLE, "50 kHz", dx=-0.05, dy=-0.1, ha="right", size=5, fs=11)
    dot(ax, g[-1], PURPLE, "5 MHz", dx=0.0, dy=-0.1, ha="center", size=5, fs=11)
    dot(ax, g2, PURPLE, "2 MHz", dx=0.1, dy=-0.13, size=7, fs=12)

    g1k = gamma(1000 / Z0)
    ray(ax, g1k, NAVY)
    dot(ax, g1k, NAVY, "1 kΩ", dx=-0.02, dy=0.11, ha="right")

    ax.text(-0.1, -0.78, "50 Ω + 470 pF", color=PURPLE, fontsize=12, ha="center")
    ax.text(0.5, 0.53, "r = 1", color=GRAY, fontsize=11, ha="center", va="bottom")
    save(fig, "L16-lab-loads.svg")


# ---------------------------------------------------------------------------
# A lossless filter for the sketches: a Butterworth response of order n, so
# that |S21|^2 + |S11|^2 = 1 holds exactly.

def s21sq(kind, f, n=3):
    """Transmitted power fraction at normalized frequency f."""
    if kind == "low":
        u = f
    elif kind == "high":
        u = 1 / f
    elif kind == "bandpass":
        u = (f - 1 / f) / 0.9
    else:                                     # band-stop
        u = 0.9 / (f - 1 / f)
    return 1 / (1 + np.abs(u) ** (2 * n))


def db(p, floor=-60.0):
    return np.maximum(10 * np.log10(np.maximum(p, 1e-12)), floor)


def wave(ax, p0, p1, color, lw=2.6):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=20, color=color,
                                 lw=lw, shrinkA=0, shrinkB=0, zorder=4))


def two_port():
    """The DUT between port 1, which sends the wave, and port 2, a matched
    receiver. Three arrows: a toward the DUT, S11 a back, S21 a through."""
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.set_aspect("equal"); ax.axis("off")
    y = 0.0
    ax.plot([1.3, 8.7], [y, y], color=INK, lw=1.8, zorder=1)
    for x0, w, name in ((0.0, 1.3, "port 1"), (8.7, 1.3, "port 2")):
        ax.add_patch(FancyBboxPatch((x0, y - 0.75), w, 1.5, boxstyle="round,pad=0,rounding_size=0.12",
                                    fc=FILL, ec=NAVY, lw=1.6, zorder=2))
        ax.text(x0 + w / 2, y - 1.15, name, fontsize=15, color=NAVY, ha="center", va="center")
    ax.text(9.35, y, "50 Ω", fontsize=13, color=NAVY, ha="center", va="center", zorder=3)
    ax.add_patch(FancyBboxPatch((3.9, y - 1.0), 2.2, 2.0, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=FILL, ec=INK, lw=1.8, zorder=2))
    ax.text(5.0, y, "DUT", fontsize=18, color=INK, ha="center", va="center", zorder=3)
    wave(ax, (1.6, 0.75), (3.6, 0.75), NAVY)
    ax.text(2.6, 1.2, "a", fontsize=19, color=NAVY, ha="center", va="center", fontstyle="italic")
    wave(ax, (3.6, -0.75), (1.6, -0.75), PURPLE)
    ax.text(2.6, -1.25, "S₁₁a", fontsize=19, color=PURPLE, ha="center", va="center", fontstyle="italic")
    wave(ax, (6.4, 0.75), (8.4, 0.75), TEAL)
    ax.text(7.4, 1.2, "S₂₁a", fontsize=19, color=TEAL, ha="center", va="center", fontstyle="italic")
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-2.3, 2.3)
    save(fig, "L16-two-port.svg")


def _axes(ax, xlabel="frequency", fs=14):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRAY)
    ax.set_xticks([])
    ax.tick_params(colors=GRAY, labelsize=fs - 1, length=3)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=fs, color=GRAY)


def power_balance():
    """The two power fractions of a lossless low-pass filter. At every
    frequency one rises as the other falls, and they add to 1."""
    fig, ax = plt.subplots(figsize=(6.2, 3.7))
    f = np.linspace(0, 2.4, 500)
    t = s21sq("low", f)
    ax.plot([0, 2.4], [1, 1], color=GRAY, lw=1.2, ls="--")
    ax.plot(f, t, color=TEAL, lw=3.0)
    ax.plot(f, 1 - t, color=PURPLE, lw=3.0)
    ax.text(0.28, 0.80, "|S₂₁|²", fontsize=17, color=TEAL, ha="center", fontstyle="italic")
    ax.text(0.28, 0.10, "|S₁₁|²", fontsize=17, color=PURPLE, ha="center", fontstyle="italic")
    ax.text(2.1, 0.80, "|S₁₁|²", fontsize=17, color=PURPLE, ha="center", fontstyle="italic")
    ax.text(2.1, 0.10, "|S₂₁|²", fontsize=17, color=TEAL, ha="center", fontstyle="italic")
    _axes(ax)
    ax.set_yticks([0, 0.5, 1]); ax.set_yticklabels(["0", "0.5", "1"])
    ax.set_ylabel("fraction of the power", fontsize=14, color=GRAY)
    ax.set_xlim(0, 2.4); ax.set_ylim(-0.02, 1.12)
    save(fig, "L16-power-balance.svg")


def filter_types():
    """Four panels, one filter type each: |S21| (teal) near 0 dB in the
    passband, and |S11| (purple) near 0 dB in the stopband."""
    fig, axes = plt.subplots(1, 4, figsize=(13.4, 2.25), sharey=True)
    f = np.logspace(-1, 1, 600)
    for ax, (kind, name) in zip(axes, (("low", "low-pass"), ("high", "high-pass"),
                                       ("bandpass", "band-pass"), ("bandstop", "band-stop"))):
        t = s21sq(kind, f)
        ax.plot([f[0], f[-1]], [0, 0], color=RULE, lw=1.2)
        ax.plot(f, db(1 - t), color=PURPLE, lw=2.0)
        ax.plot(f, db(t), color=TEAL, lw=3.2)
        ax.set_xscale("log")
        _axes(ax, xlabel="frequency", fs=12)
        ax.xaxis.labelpad = 2
        ax.minorticks_off(); ax.set_xticks([])
        ax.set_title(name, fontsize=16, color=INK, pad=5)
        ax.set_xlim(f[0], f[-1]); ax.set_ylim(-42, 4)
        ax.set_yticks([0, -20, -40]); ax.set_yticklabels(["0 dB", "−20", "−40"])
    axes[0].text(0.13, -10, "|S₂₁|", fontsize=15, color=TEAL, ha="left", fontstyle="italic")
    axes[0].text(0.13, -30, "|S₁₁|", fontsize=15, color=PURPLE, ha="left", fontstyle="italic")
    fig.subplots_adjust(wspace=0.1)
    save(fig, "L16-filter-types.svg")


def cutoff():
    """|S21| of a low-pass filter around the edge of its passband. The
    cutoff is the frequency where the trace is 3 dB below the passband."""
    fig, ax = plt.subplots(figsize=(6.2, 4.3))
    f = np.linspace(0.2, 1.7, 500)
    ax.plot([0.2, 1.7], [0, 0], color=GRAY, lw=1.2, ls="--")
    ax.plot([0.2, 1.0], [-3.01, -3.01], color=PURPLE, lw=1.4, ls="--")
    ax.plot([1.0, 1.0], [-3.01, -13], color=PURPLE, lw=1.4, ls="--")
    ax.plot(f, db(s21sq("low", f)), color=TEAL, lw=3.2)
    ax.plot(1.0, -3.01, "o", ms=11, color=PURPLE, zorder=5)
    ax.text(1.52, -8.2, "|S₂₁|", fontsize=17, color=TEAL, ha="left", fontstyle="italic")
    ax.text(1.06, -2.4, "−3 dB", fontsize=16, color=PURPLE, ha="left", va="center")
    ax.text(0.6, -7.0, "passband", fontsize=14, color=GRAY, ha="center")
    ax.text(1.5, -1.6, "stopband", fontsize=14, color=GRAY, ha="center")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(GRAY)
    ax.set_xticks([1.0]); ax.set_xticklabels([""])
    ax.text(0.985, -13.9, "f", fontsize=17, color=PURPLE, fontstyle="italic", ha="right", va="top", clip_on=False)
    ax.text(0.99, -14.5, "c", fontsize=12, color=PURPLE, fontstyle="italic", ha="left", va="top", clip_on=False)
    ax.set_yticks([0, -3, -6, -9, -12]); ax.set_yticklabels(["0 dB", "−3", "−6", "−9", "−12"])
    ax.tick_params(axis="y", colors=GRAY, labelsize=13, length=3)
    ax.tick_params(axis="x", length=0)
    ax.set_xlabel("frequency", fontsize=14, color=GRAY, loc="right")
    ax.set_xlim(0.2, 1.7); ax.set_ylim(-13, 1.2)
    save(fig, "L16-cutoff.svg")


def reactance():
    """The Smith chart by the sign of the reactance: the upper half is
    inductive (purple) and the lower half capacitive (teal)."""
    fig, ax = plt.subplots(figsize=(5.6, 5.6))
    ax.add_patch(Wedge((0, 0), 1, 0, 180, fc=PURPLE, ec="none", alpha=0.13, zorder=0))
    ax.add_patch(Wedge((0, 0), 1, 180, 360, fc=TEAL, ec="none", alpha=0.13, zorder=0))
    chart(ax, labels=False)
    ax.text(0, 0.50, "X > 0", fontsize=20, color=PURPLE, ha="center", va="center", fontstyle="italic")
    ax.text(0, 0.34, "inductive", fontsize=15, color=PURPLE, ha="center", va="center")
    ax.text(0, -0.36, "X < 0", fontsize=20, color=TEAL, ha="center", va="center", fontstyle="italic")
    ax.text(0, -0.52, "capacitive", fontsize=15, color=TEAL, ha="center", va="center")
    ax.text(-1.03, 0, "short", fontsize=12, color=GRAY, ha="right", va="center")
    ax.text(1.03, 0, "open", fontsize=12, color=GRAY, ha="left", va="center")
    ax.set_xlim(-1.32, 1.3)
    save(fig, "L16-reactance.svg")


if __name__ == "__main__":
    lab_loads()
    two_port()
    power_balance()
    filter_types()
    cutoff()
    reactance()
