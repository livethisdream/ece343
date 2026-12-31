#!/usr/bin/env python3
"""L36 figures: plane-wave solutions in lossless and lossy media.

    L36-plane.svg           a field along x that depends only on z: the same
                            arrow at every point of each plane z = constant
    L36-travel.svg          the two terms of the general solution at two
                            instants: one moves toward +z, the other toward −z
    L36-loss-angle.svg      the complex permittivity in the complex plane and
                            the angle δc it makes below the real axis
    L36-decaying-wave.svg   a snapshot of E_x(z) for a wave traveling in +z in a
                            lossy medium, with its envelope ±|E0+| e^(−αz), the
                            wavelength, and the skin depth δ = 1/α marked
    L36-regimes.svg         α and β, normalized to ω√(με), against the ratio
                            σ/(ωε), with the low-loss and good-conductor limits
                            and three materials marked
    L36-ex-wave.svg         worked example: a wave in a block of polyethylene
    L36-ex-line.svg         worked example: the same polyethylene in a coax
    L36-root-j.svg          j and its square root in the complex plane
    L36-skin.svg            the wave inside a good conductor, where α = β: the
                            skin depth and the wavelength on one axis
    L36-case-low.svg        Which Limit Applies: polyethylene, drawn to its α/β
    L36-case-mid.svg        seawater at 1 GHz
    L36-case-cond.svg       seawater at 10 kHz

Module 4's colors (Lesson 33): a field is teal. In this lesson the thing a
frame points at beside the field is purple: the plane of constant z, the
envelope and the skin depth, and α where β is the teal curve. The backward
wave is purple where the forward wave is teal.

Labels are minimal and plain Unicode (see CLAUDE.md); the lesson text does the
explaining.

    python3 scripts/graphics/l36_figures.py   ->   book/extras/viz/img/L36-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle, Arc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, dim, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # what the frame points at: a plane, the envelope, δ, α
TEAL = "#0b6b7d"      # the field, and β
FADE = "#b9c2cc"
FILL = "#e3edf6"      # polyethylene
PFILL = "#efe2ec"     # a plane of constant z
METAL = "#9aa8b6"
RULE = "#c7d2e0"


def frame(figsize, xlim, ylim, equal=True):
    fig, ax = plt.subplots(figsize=figsize)
    if equal:
        ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def style(ax, size=14):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=size)


# ---------------------------------------------------------------------------
def plane():
    """E along x, depending only on z. x is up, z is to the right, and y comes
    out of the page, drawn down and to the left. On each plane z = constant
    (purple) every arrow of E (teal) is the same; from plane to plane it
    changes."""
    fig, ax = frame((6.0, 4.3), (-1.5, 6.6), (-2.1, 2.5))
    yv = np.array([-0.62, -0.5])                 # the drawn direction of +y

    def P(x, y, z):
        return np.array([z, x]) + y * yv

    # axes
    arrow(ax, P(0, 0, -0.2), P(0, 0, 6.3), color=METAL, lw=1.3, ms=13, z=1)
    arrow(ax, P(0, 0, -0.2), P(2.2, 0, -0.2), color=METAL, lw=1.3, ms=13, z=1)
    arrow(ax, P(0, 0, -0.2), P(0, 1.9, -0.2), color=METAL, lw=1.3, ms=13, z=1)
    lab(ax, 6.45, 0.0, "z", size=17, color=GRAY)
    lab(ax, -0.2, 2.4, "x", size=17, color=GRAY)
    lab(ax, -1.42, -1.25, "y", size=17, color=GRAY)
    for z0, e in ((1.3, 1.25), (3.1, 0.55), (4.9, -0.9)):
        corners = [P(-1.55, -1, z0), P(-1.55, 1, z0), P(1.55, 1, z0), P(1.55, -1, z0)]
        ax.add_patch(Polygon(corners, closed=True, fc=PFILL, ec=PURPLE, lw=1.8, alpha=0.9, zorder=2))
        for y in (-0.62, 0.0, 0.62):
            a = P(0, y, z0)
            arrow(ax, a, a + np.array([0, e]), color=TEAL, lw=2.6, ms=17, z=4)
    vec(ax, 0.62, 1.6, "E", size=20, color=TEAL)
    save(fig, "L36-plane.svg")


def travel():
    """The two terms of the general solution, each at t = 0 (faded) and a
    little later (solid). The forward wave (purple) has moved toward +z and the
    backward wave (teal) toward −z, the colors Lesson 4 gave the two line waves. λ is the distance between two crests."""
    fig, axs = plt.subplots(1, 2, figsize=(10.0, 3.3))
    z = np.linspace(0, 2.6, 700)                 # z/λ
    sh = 0.22
    for ax, s, col in ((axs[0], +1, PURPLE), (axs[1], -1, TEAL)):
        ax.axis("off")
        ax.set_xlim(-0.08, 2.75); ax.set_ylim(-2.0, 1.95)
        arrow(ax, (-0.05, 0), (2.72, 0), color=METAL, lw=1.2, ms=12, z=1)
        lab(ax, 2.72, -0.28, "z", size=20, color=GRAY)
        x0 = 1.0
        ax.plot(z, np.cos(2 * np.pi * (z - x0)), color=col, lw=1.6, alpha=0.35)
        ax.plot(z, np.cos(2 * np.pi * (z - x0 - s * sh)), color=col, lw=3.2)
        ax.plot([x0], [1], "o", color=col, ms=6, alpha=0.4)
        ax.plot([x0 + s * sh], [1], "o", color=col, ms=7)
        arrow(ax, (x0 + s * 0.02, 1.32), (x0 + s * (sh + 0.1), 1.32), color=col, lw=2.2, ms=17)
        lab(ax, x0 + s * (sh + 0.2), 1.36, "v", "p", size=21, color=col,
            ha="left" if s > 0 else "right")
    # λ between two crests of the forward wave
    ax = axs[0]
    dim(ax, (0.22, -1.3), (1.22, -1.3), color=GRAY, lw=1.2)
    lab(ax, 0.72, -1.72, "λ", size=21, color=GRAY)
    for xx in (0.22, 1.22):
        ax.plot([xx, xx], [-1.42, -1.05], color=GRAY, lw=1.0)
    fig.subplots_adjust(wspace=0.06, left=0.01, right=0.99)
    save(fig, "L36-travel.svg")


def loss_angle():
    """ε_c = ε − jσ/ω in the complex plane: ε along the real axis, σ/ω down,
    and the angle δc (purple) between ε_c and the real axis."""
    fig, ax = frame((5.8, 3.7), (-0.7, 5.9), (-2.75, 1.25))
    arrow(ax, (-0.5, 0), (5.7, 0), color=METAL, lw=1.3, ms=13, z=1)
    arrow(ax, (0, -2.6), (0, 1.1), color=METAL, lw=1.3, ms=13, z=1)
    ax.text(5.7, 0.28, "Re", fontsize=15, color=GRAY, ha="right")
    ax.text(0.14, 0.98, "Im", fontsize=15, color=GRAY, ha="left", va="center")
    tip = np.array([4.6, -1.9])
    ax.plot([0, tip[0]], [0, 0], color=GRAY, lw=2.4, zorder=2)
    ax.plot([tip[0], tip[0]], [0, tip[1]], color=GRAY, lw=1.6, ls=(0, (4, 3)), zorder=2)
    arrow(ax, (0, 0), tip, color=NAVY, lw=2.8, ms=20, z=4)
    ang = np.degrees(np.arctan2(tip[1], tip[0]))
    ax.add_patch(Arc((0, 0), 3.4, 3.4, theta1=ang, theta2=0, color=PURPLE, lw=2.4, zorder=3))
    lab(ax, 2.1, -0.4, "δ", "c", size=19, color=PURPLE)
    lab(ax, 2.6, 0.36, "ε", size=19, color=GRAY)
    lab(ax, 4.78, -0.95, "σ/ω", size=18, color=GRAY, ha="left")
    lab(ax, 2.55, -1.62, "ε", "c", size=20, color=NAVY)
    save(fig, "L36-loss-angle.svg")


def decaying_wave():
    """E_x(z, 0) = |E0+| e^(−αz) cos(βz) for a wave traveling in +z in a lossy
    medium. Depth is in units of δ = 1/α; here β = 4π/δ, two wavelengths per
    skin depth, so the oscillation stays visible under the envelope. The field
    is teal; the envelope and the skin depth it sets are purple."""
    z = np.linspace(0, 3, 1200)                  # z/δ
    env = np.exp(-z)
    fig, ax = plt.subplots(figsize=(6.4, 3.7))
    ax.plot(z, env * np.cos(4 * np.pi * z), color=TEAL, lw=2.6)
    ax.plot(z, env, color=PURPLE, lw=1.8, ls="--")
    ax.plot(z, -env, color=PURPLE, lw=1.8, ls="--")
    ax.axhline(0, color=RULE, lw=1.0)
    ax.plot([1, 1], [-1.2, np.exp(-1)], color=PURPLE, lw=1.2, ls=":")
    ax.plot(1, np.exp(-1), "o", color=PURPLE, ms=7)
    ax.text(1.06, np.exp(-1) + 0.1, "1/e", fontsize=16, color=PURPLE)
    ax.text(1.72, 0.36, "|E₀⁺| e⁻ᵅᶻ", fontsize=16, color=PURPLE)
    # one wavelength, between the crests at z = δ/2 and z = δ
    dim(ax, (1.5, -0.62), (2.0, -0.62), color=GRAY, lw=1.2)
    for xx in (1.5, 2.0):
        ax.plot([xx, xx], [-0.74, -0.3], color=GRAY, lw=1.0)
    ax.text(1.75, -0.9, "λ", fontsize=17, color=GRAY, ha="center", va="center", fontstyle="italic")
    ax.set_xlim(0, 3); ax.set_ylim(-1.2, 1.1)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels(["0", "δ", "2δ", "3δ"])
    ax.get_xticklabels()[1].set_color(PURPLE)
    ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(["−|E₀⁺|", "0", "|E₀⁺|"])
    ax.set_xlabel("depth z", color=GRAY, fontsize=15)
    style(ax, 15)
    save(fig, "L36-decaying-wave.svg")


# Materials marked on the regimes plot: name, σ/(ωε), label offset (points).
MATERIALS = [
    ("polyethylene", 2e-4, (9, -5)),
    ("seawater, 1 GHz", 0.888, (9, -16)),
    ("seawater, 10 kHz", 8.88e4, (-136, 9)),
]


def regimes():
    """α/ω√(με) (purple) and β/ω√(με) (teal) against p = σ/(ωε), exactly. The
    two limits are dashed gray, drawn on top, and run past the region where
    they hold, so the eye can see where each one departs from the exact curve.
    Three materials are marked on the α curve; copper (p = 10¹⁰) is off the
    plot, up and to the right along the merged curves."""
    p = np.logspace(-4, 5, 500)
    g = 1j * np.sqrt(1 - 1j * p)
    a, b = g.real, g.imag
    fig, ax = plt.subplots(figsize=(6.4, 4.3))
    # β is drawn wide and α narrow on top of it, so β stays visible on both
    # sides of α where the two merge in the good-conductor regime.
    ax.loglog(p, b, color=TEAL, lw=5.5, zorder=2, solid_capstyle="butt", alpha=0.75)
    ax.loglog(p, a, color=PURPLE, lw=2.4, zorder=3)
    lo = p < 10
    ax.loglog(p[lo], p[lo] / 2, color=GRAY, lw=1.4, ls=(0, (2, 5)), zorder=4)
    hi = p > 0.05
    ax.loglog(p[hi], np.sqrt(p[hi] / 2), color=GRAY, lw=1.4, ls=(0, (2, 5)), zorder=4)
    ax.axvline(1, color=RULE, lw=1.0)
    ax.text(2e-4, 1.7, "β", fontsize=19, color=TEAL, fontstyle="italic")
    ax.text(0.12, 0.011, "α", fontsize=19, color=PURPLE, fontstyle="italic")
    ax.text(2e-4, 60, "low loss", fontsize=14, color=GRAY)
    ax.text(15, 3e-3, "good conductor", fontsize=14, color=GRAY)
    ax.text(1.2e-3, 1.3e-4, "low-loss limit", fontsize=13, color=GRAY, rotation=38)
    ax.text(3.0, 3.6, "good-conductor limit", fontsize=13, color=GRAY, rotation=22)
    for name, pm, off in MATERIALS:
        am = (1j * np.sqrt(1 - 1j * pm)).real
        ax.plot(pm, am, "o", color=INK, ms=7, zorder=5)
        ax.annotate(name, (pm, am), xytext=off, textcoords="offset points",
                    fontsize=13, color=INK)
    # copper (p = 10¹⁰, α/ω√(με) = 7×10⁴) lies up the same line, off the plot
    ax.annotate("copper, 100 MHz ↗", (1e5, 2.2), xytext=(-4, 0), ha="right",
                textcoords="offset points", fontsize=13, color=INK, va="center")
    ax.set_xlim(1e-4, 1e5); ax.set_ylim(2e-5, 600)
    ax.set_xticks([1e-4, 1e-2, 1, 1e2, 1e4])
    ax.set_yticks([1e-4, 1e-2, 1, 1e2])
    ax.set_xlabel("σ/(ωε)", color=GRAY, fontsize=15)
    ax.set_ylabel("divided by ω√(με)", color=GRAY, fontsize=15)
    ax.grid(True, which="major", color="#e3edf6", lw=1.0)
    style(ax)
    save(fig, "L36-regimes.svg")


# ---------------------------------------------------------------------------
def ex_wave():
    """Worked example, first panel: a plane wave (teal) traveling through a
    block of polyethylene."""
    fig, ax = frame((4.4, 2.7), (-0.3, 6.3), (-1.75, 1.75))
    ax.add_patch(Rectangle((0.2, -1.45), 5.2, 2.9, fc=FILL, ec=METAL, lw=1.4))
    z = np.linspace(0.2, 5.4, 400)
    ax.plot(z, 0.85 * np.cos(2 * np.pi * (z - 0.2) / 1.3), color=TEAL, lw=2.6)
    arrow(ax, (5.45, 0), (6.2, 0), color=TEAL, lw=2.4, ms=18)
    ax.text(0.42, -1.2, "polyethylene", fontsize=15, color=GRAY, ha="left", va="center")
    save(fig, "L36-ex-wave.svg")


def ex_line():
    """Worked example, second panel: the same polyethylene between the
    conductors of a coaxial line, in cross-section."""
    fig, ax = frame((4.4, 2.7), (-3.4, 3.4), (-1.75, 1.75))
    ax.add_patch(Circle((0, 0), 1.6, fc=METAL, ec="none"))
    ax.add_patch(Circle((0, 0), 1.42, fc=FILL, ec="none"))
    ax.add_patch(Circle((0, 0), 0.42, fc=METAL, ec="none"))
    ax.plot([1.0, 1.95], [-0.95, -1.25], color=GRAY, lw=1.0)
    ax.text(2.0, -1.25, "polyethylene", fontsize=15, color=GRAY, ha="left", va="center")
    ax.text(-3.3, 1.25, "RG-58", fontsize=15, color=GRAY, ha="left", va="center")
    save(fig, "L36-ex-line.svg")


def root_j():
    """j = e^(jπ/2) and its square root e^(jπ/4) (purple) on the unit circle.
    The root's real and imaginary parts are equal, 1/√2 each."""
    fig, ax = frame((5.4, 3.6), (-1.45, 1.75), (-0.25, 1.5))
    arrow(ax, (-1.35, 0), (1.6, 0), color=METAL, lw=1.3, ms=13, z=1)
    arrow(ax, (0, -0.2), (0, 1.42), color=METAL, lw=1.3, ms=13, z=1)
    ax.text(1.62, 0.09, "Re", fontsize=15, color=GRAY, ha="right")
    ax.text(0.06, 1.4, "Im", fontsize=15, color=GRAY, ha="left", va="center")
    t = np.linspace(0, np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color=FADE, lw=1.4)
    arrow(ax, (0, 0), (0, 1), color=GRAY, lw=2.2, ms=17, z=3)
    lab(ax, -0.14, 0.72, "j", size=20, color=GRAY)
    r = 1 / np.sqrt(2)
    ax.plot([r, r], [0, r], color=GRAY, lw=1.4, ls=(0, (4, 3)))
    ax.plot([0, r], [r, r], color=GRAY, lw=1.4, ls=(0, (4, 3)))
    arrow(ax, (0, 0), (r, r), color=PURPLE, lw=3.0, ms=20, z=4)
    ax.text(r + 0.06, r + 0.05, "√j", fontsize=20, color=PURPLE, ha="left", va="bottom",
            fontstyle="italic")
    ax.add_patch(Arc((0, 0), 0.62, 0.62, theta1=0, theta2=45, color=PURPLE, lw=2.0))
    ax.text(0.37, 0.09, "π/4", fontsize=15, color=PURPLE, ha="left", va="bottom")
    ax.text(r + 0.05, 0.32, "1/√2", fontsize=16, color=GRAY, ha="left", va="center")
    ax.text(r / 2 + 0.03, r + 0.05, "1/√2", fontsize=16, color=GRAY, ha="center", va="bottom")
    ax.text(1.0, -0.14, "1", fontsize=15, color=GRAY, ha="center", va="center")
    ax.plot([1, 1], [-0.03, 0.03], color=GRAY, lw=1.2)
    save(fig, "L36-root-j.svg")


def skin():
    """Inside a good conductor α = β, so the snapshot is e^(−z/δ) cos(z/δ).
    The envelope (purple) reaches 1/e at one skin depth, and one wavelength is
    2πδ, by which depth the field is gone."""
    z = np.linspace(0, 7.2, 900)                 # z/δ
    env = np.exp(-z)
    fig, ax = plt.subplots(figsize=(6.4, 3.9))
    ax.axvspan(0, 7.2, color="#eef1f5", zorder=0)
    ax.plot(z, env * np.cos(z), color=TEAL, lw=2.8, zorder=3)
    ax.plot(z, env, color=PURPLE, lw=1.8, ls="--", zorder=2)
    ax.plot(z, -env, color=PURPLE, lw=1.8, ls="--", zorder=2)
    ax.axhline(0, color=RULE, lw=1.0)
    ax.plot([1, 1], [-1.1, np.exp(-1)], color=PURPLE, lw=1.2, ls=":")
    ax.plot(1, np.exp(-1), "o", color=PURPLE, ms=7, zorder=4)
    ax.text(1.18, np.exp(-1) + 0.06, "1/e", fontsize=16, color=PURPLE)
    ax.plot([2 * np.pi] * 2, [-1.1, 0.3], color=GRAY, lw=1.0, ls=":")
    ax.text(3.6, 0.72, "conductor", fontsize=15, color=GRAY, ha="center")
    ax.set_xlim(0, 7.2); ax.set_ylim(-1.1, 1.1)
    ax.set_xticks([0, 1, 2, 3, 2 * np.pi])
    ax.set_xticklabels(["0", "δ", "2δ", "3δ", "λ = 2πδ"])
    ax.get_xticklabels()[1].set_color(PURPLE)
    ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(["−|E₀⁺|", "0", "|E₀⁺|"])
    ax.set_xlabel("depth z", color=GRAY, fontsize=15)
    style(ax, 15)
    save(fig, "L36-skin.svg")


def case(name, ratio):
    """One panel of Which Limit Applies: a snapshot over two wavelengths, drawn
    to the material's own α/β, with the envelope (purple) and, where it falls
    on the plot, the skin depth δ = λ/(2π α/β)."""
    x = np.linspace(0, 2, 900)                   # z/λ
    env = np.exp(-ratio * 2 * np.pi * x)
    fig, ax = plt.subplots(figsize=(4.4, 2.5))
    ax.plot(x, env * np.cos(2 * np.pi * x), color=TEAL, lw=2.6, zorder=3)
    ax.plot(x, env, color=PURPLE, lw=1.8, ls="--")
    ax.plot(x, -env, color=PURPLE, lw=1.8, ls="--")
    ax.axhline(0, color=RULE, lw=1.0)
    d = 1 / (2 * np.pi * ratio)
    ticks, labels = [0, 1, 2], ["0", "λ", "2λ"]
    if d < 2:
        ax.plot([d, d], [-1.15, np.exp(-1)], color=PURPLE, lw=1.2, ls=":")
        ax.plot(d, np.exp(-1), "o", color=PURPLE, ms=7, zorder=4)
        ax.text(d + 0.05, np.exp(-1) + 0.1, "δ", fontsize=18, color=PURPLE, fontstyle="italic")
    ax.set_xlim(0, 2); ax.set_ylim(-1.15, 1.15)
    ax.set_xticks(ticks); ax.set_xticklabels(labels)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("depth z", color=GRAY, fontsize=15)
    style(ax, 16)
    ax.spines["left"].set_visible(False)
    save(fig, name)


def cases():
    e0, mu0 = 8.854e-12, 4e-7 * np.pi

    def ratio(f, er, sig):
        w = 2 * np.pi * f
        g = np.sqrt(1j * w * mu0 * (sig + 1j * w * er * e0))
        return g.real / g.imag

    w = 2 * np.pi * 1e8
    case("L36-case-low.svg", ratio(1e8, 2.25, w * 2.25 * e0 * 2e-4))   # 1.0e-4
    case("L36-case-mid.svg", ratio(1e9, 81, 4))                         # 0.380
    case("L36-case-cond.svg", ratio(1e4, 81, 4))                        # 1.000


if __name__ == "__main__":
    plane()
    travel()
    loss_angle()
    decaying_wave()
    regimes()
    ex_wave()
    ex_line()
    root_j()
    skin()
    cases()
