#!/usr/bin/env python3
"""L34 figures: Maxwell's equations, Faraday's law on a wire loop, a pair of
fields checked against the curl equations, and the ideal transformer.

    L34-integral-closed.svg   compare panel: two closed surfaces, D leaving
                              the charge inside one and B passing through
                              the other
    L34-integral-path.svg     compare panel: a closed path C, the surface
                              inside it, its normal, and the flux through it
    L34-equations.svg         one wide row of four panels, one per law: D
                              leaving a charge, closed B lines, E curling
                              around a growing B, H curling around a current
    L34-static.svg            what makes each field: charge makes E, current
                              makes H, and the two time-derivative links
                              between them, which vanish in the static limit
    L34-loop.svg              a wire loop of radius a with a resistor in a
                              small gap, the path C, its normal, B through
                              it, and the induced current
    L34-ramp.svg              B(t) ramps from 0 to B0 over t0, and the EMF
                              around the loop is a constant pulse
    L34-sine.svg              B(t) = B0 sin(2πft) and the EMF around the
                              loop, which lags B by a quarter period
    L34-pair.svg              E along x and H along y, both varying along z
    L34-capacitor.svg         the example problem: circular plates, the field
                              between them, and a point 2 cm from the axis
    L34-transformer.svg       a closed core with two windings, the core flux,
                              and the terminal voltages and currents
    L34-transformer-path.svg  the same core with the path through it and the
                              currents that cross the window
    L34-core.svg              the worked example: the flux density in a
                              6 cm² core and a 4 cm² core against saturation

Module 4's color rule, set by Lesson 33: a field (E, D, B, the flux) is teal,
and the path, the loop, the surface, or the EMF around the loop is purple.
Where a figure draws E and H together, E is teal and H is purple. A current
and a normal are navy. Red marks a positive charge and nothing else.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l34_figures.py   ->   book/extras/viz/img/L34-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, save  # noqa: E402

NAVY, RED, GRAY, INK = "#004a85", "#b01e24", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the path C, the loop, a surface, the EMF; or H beside E
TEAL = "#0b6b7d"      # a field: E, D, B, the flux
FADE = "#b9c2cc"
FILL = "#e3edf6"      # the core
PFILL = "#efe2ec"     # a surface, tinted toward the path's purple
METAL = "#9aa8b6"
RULE = "#c7d2e0"

# Example values (the lesson recomputes every number from these).
A_LOOP, B0, T0, R, F = 0.10, 0.2, 3.0, 1e3, 1e3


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


def into(ax, x, y, r=0.13, color=TEAL, lw=1.6):
    """A vector into the page."""
    ax.add_patch(Circle((x, y), r, fill=False, ec=color, lw=lw, zorder=5))
    d = r * 0.6
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=lw, zorder=5)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=lw, zorder=5)


def outof(ax, x, y, r=0.13, color=TEAL, lw=1.6):
    """A vector out of the page."""
    ax.add_patch(Circle((x, y), r, fill=False, ec=color, lw=lw, zorder=5))
    ax.add_patch(Circle((x, y), r * 0.3, fc=color, ec="none", zorder=5))


def blob(t, r0=1.2):
    return r0 + 0.14 * np.cos(2 * t + 0.4) + 0.09 * np.sin(3 * t)


def ring_arrows(ax, cx, cy, r, color, ccw=True, n=4, lw=2.2, ms=20, start=np.pi / 4):
    """A circle about (cx, cy) with n arrowheads along it."""
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color=color, lw=lw)
    for k in range(n):
        a = 2 * np.pi * k / n + start
        d = 0.09 if ccw else -0.09
        arrow(ax, (cx + r * np.cos(a - d), cy + r * np.sin(a - d)),
              (cx + r * np.cos(a + d), cy + r * np.sin(a + d)), color=color, lw=0.1, ms=ms, z=5)


# ---------------------------------------------------------------------------
def integral_closed():
    """Two closed surfaces (purple). D (teal) leaves the charge inside the
    first, so its flux is the charge. Every line of B (teal) that enters the
    second also leaves it, so its flux is zero."""
    fig, ax = frame((4.6, 2.8), (-3.3, 3.3), (-1.9, 2.1))
    t = np.linspace(0, 2 * np.pi, 300)
    # left: D out of a surface around a positive charge
    cx = -1.65
    r = blob(t, 1.0)
    ax.fill(cx + r * np.cos(t), r * np.sin(t), fc=PFILL, ec=PURPLE, lw=2.6)
    for th in np.radians([15, 75, 135, 195, 255, 315]):
        u = np.array([np.cos(th), np.sin(th)])
        arrow(ax, np.array([cx, 0]) + 0.34 * u, np.array([cx, 0]) + 1.55 * u, color=TEAL, lw=2.2, ms=16, z=4)
    ax.add_patch(Circle((cx, 0), 0.22, fc=RED, ec="none", zorder=6))
    ax.text(cx, -0.02, "+", color="white", fontsize=15, fontweight="bold", ha="center", va="center", zorder=7)
    vec(ax, cx + 1.0, 1.6, "D", size=20, color=TEAL)
    lab(ax, cx - 1.05, -1.35, "S", size=20, color=PURPLE)
    # right: B straight through a surface with nothing inside
    cx = 1.65
    ax.fill(cx + r * np.cos(t), r * np.sin(t), fc=PFILL, ec=PURPLE, lw=2.6)
    for x in (-0.6, 0.0, 0.6):
        arrow(ax, (cx + x, -1.6), (cx + x, 1.65), color=TEAL, lw=2.2, ms=16, z=4)
    vec(ax, cx + 1.05, 1.6, "B", size=20, color=TEAL)
    lab(ax, cx + 1.25, -1.2, "S", size=20, color=PURPLE)
    save(fig, "L34-integral-closed.svg")


def integral_path():
    """A closed path C (purple) and the open surface S inside it. Traveling
    counterclockwise as seen from above, the right-hand rule puts the normal
    up. A flux (teal) passes through the surface."""
    fig, ax = frame((4.6, 2.8), (-3.3, 3.3), (-1.45, 2.55))
    a, b = 2.5, 0.95
    t = np.linspace(0, 2 * np.pi, 300)
    ax.fill(a * np.cos(t), b * np.sin(t), fc=PFILL, ec=PURPLE, lw=2.6, zorder=1)
    for th in np.radians((-60, 125)):
        p = np.array([a * np.cos(th), b * np.sin(th)])
        d = np.array([-a * np.sin(th), b * np.cos(th)]); d = 0.14 * d / np.hypot(*d)
        arrow(ax, p - d, p + d, color=PURPLE, lw=0.1, ms=28, z=5)
    lab(ax, 2.45, -0.85, "C", size=21, color=PURPLE, ha="left")
    lab(ax, -0.3, -0.5, "S", size=20, color=PURPLE)
    for x, y in ((-1.5, 0.1), (-0.8, -0.3), (0.9, -0.25), (1.6, 0.15)):
        arrow(ax, (x, y), (x, y + 1.4), color=TEAL, lw=2.2, ms=17, z=4)
        ax.add_patch(Ellipse((x, y), 0.16, 0.07, fc=TEAL, ec="none", zorder=4))
    vec(ax, 2.0, 1.7, "B", size=20, color=TEAL, ha="left")
    ax.text(2.42, 1.7, "or", fontsize=17, color=TEAL, ha="left", va="center")
    vec(ax, 2.86, 1.7, "D", size=20, color=TEAL, ha="left")
    arrow(ax, (0.05, 0.0), (0.05, 2.1), color=NAVY, lw=2.4, ms=18, z=4)
    vec(ax, 0.3, 2.2, "n̂", size=20, color=NAVY, ha="left")
    save(fig, "L34-integral-path.svg")


def equations():
    """One panel per law, in a row above the four captions. Every field is
    teal. A positive charge is red, and a current is navy."""
    fig, axs = plt.subplots(1, 4, figsize=(11.0, 1.7))
    titles = ["Gauss", "Gauss, magnetic", "Faraday", "Ampere–Maxwell"]
    for ax, ti in zip(axs, titles):
        ax.set_xlim(-2.56, 2.56); ax.set_ylim(-1.5, 1.62)
        ax.set_aspect("equal"); ax.axis("off")
        # an unseen box, so that the tight crop keeps each panel's full width
        ax.add_patch(Rectangle((-2.56, -1.5), 5.12, 3.12, fc="none", ec="none"))
        ax.text(0, 1.6, ti, fontsize=13, color=GRAY, ha="center", va="top")
    # 1: D leaves a positive charge
    a = axs[0]
    for k in range(8):
        th = 2 * np.pi * k / 8 + np.pi / 8
        arrow(a, (0.26 * np.cos(th), -0.1 + 0.26 * np.sin(th)),
              (1.05 * np.cos(th), -0.1 + 1.05 * np.sin(th)), color=TEAL, lw=1.6, ms=12)
    a.add_patch(Circle((0, -0.1), 0.19, fc=RED, ec="none", zorder=6))
    a.text(0, -0.12, "+", fontsize=11, color="white", ha="center", va="center", fontweight="bold", zorder=7)
    vec(a, 1.22, 0.62, "D", size=15, color=TEAL)
    # 2: closed lines of B around two wires, current out at the left, in at the right
    a = axs[1]
    th = np.linspace(0, 2 * np.pi, 200)
    for cx in (-0.62, 0.62):
        for r in (0.3, 0.56):
            a.plot(cx + r * np.cos(th), -0.1 + r * 1.3 * np.sin(th), color=TEAL, lw=1.6)
            xi = cx - np.sign(cx) * r           # the side of each loop that faces the center
            arrow(a, (xi, -0.2), (xi, 0.02), color=TEAL, lw=0.1, ms=13, z=5)
    outof(a, -0.62, -0.1, r=0.11, color=NAVY)
    into(a, 0.62, -0.1, r=0.11, color=NAVY)
    vec(a, 1.3, 0.75, "B", size=15, color=TEAL)
    # 3: E curls clockwise around a B that points out of the page and grows
    a = axs[2]
    for (x, y) in [(0, -0.1), (0.3, 0.14), (-0.3, 0.14), (0.3, -0.34), (-0.3, -0.34)]:
        outof(a, x, y, r=0.1)
    ring_arrows(a, 0, -0.1, 0.9, TEAL, ccw=False, lw=1.8, ms=14)
    vec(a, 1.2, 0.75, "E", size=15, color=TEAL)
    a.text(0, -1.5, "B growing", fontsize=12, color=TEAL, ha="center", va="bottom")
    # 4: H curls counterclockwise around a current, or a changing D, out of the page
    a = axs[3]
    outof(a, 0, -0.1, r=0.15, color=NAVY, lw=2.0)
    ring_arrows(a, 0, -0.1, 0.9, TEAL, ccw=True, lw=1.8, ms=14)
    vec(a, 1.2, 0.75, "H", size=15, color=TEAL)
    a.text(0, -1.5, "J or ∂D/∂t", fontsize=12, color=NAVY, ha="center", va="bottom")
    fig.subplots_adjust(left=0.0, right=1.0, top=1.0, bottom=0.0, wspace=0.0)
    save(fig, "L34-equations.svg")


def static():
    """What makes each field. Charge makes E (teal) and current makes H
    (purple). The two links between the fields are time derivatives, so in
    the static limit they vanish, and the figure fades them."""
    fig, ax = frame((6.0, 4.4), (-3.3, 3.3), (-2.45, 2.5))
    for x, name, col in ((-1.9, "E", TEAL), (1.9, "H", PURPLE)):
        ax.add_patch(Circle((x, -0.35), 0.62, fc="none", ec=col, lw=2.6))
        vec(ax, x, -0.37, name, size=26, color=col)
    for x, word, sym in ((-1.9, "charge", "ρᵥ"), (1.9, "current", "J")):
        arrow(ax, (x, 1.45), (x, 0.36), color=INK, lw=2.2, ms=18)
        ax.text(x, 2.2, word, fontsize=18, color=INK, ha="center", va="center")
    lab(ax, -1.9, 1.75, "ρᵥ", size=19)
    vec(ax, 1.9, 1.75, "J", size=19)
    # the two links, faded: each is a time derivative
    t = np.linspace(0, 1, 60)
    for sgn, word in ((1, "∂B/∂t"), (-1, "∂D/∂t")):
        x = sgn * (1.2 - 2.4 * t)
        y = -0.35 + sgn * (0.55 + 0.75 * np.sin(np.pi * t)) - (0 if sgn > 0 else 0)
        ax.plot(x, y, color=FADE, lw=2.4, ls=(0, (5, 3)))
        arrow(ax, (x[-3], y[-3]), (x[-1], y[-1]), color=FADE, lw=0.1, ms=22, z=4)
        ax.text(0, -0.35 + sgn * 1.68, word + " = 0", fontsize=18, color=GRAY, ha="center", va="center")
    save(fig, "L34-static.svg")


def loop():
    """The wire loop of the two EMF examples, seen from above and in front.
    The path C (purple) runs along the wire, counterclockwise as seen from
    +z, so the right-hand rule puts the normal along +z. B (teal) points up
    through it. When B grows, the induced current (navy) runs clockwise."""
    fig, ax = frame((6.0, 4.5), (-3.3, 3.7), (-2.25, 2.75))
    a, b = 2.5, 0.95
    gap = np.radians(7)
    t = np.linspace(-np.pi / 2 + gap, 3 * np.pi / 2 - gap, 300)
    tt = np.linspace(0, 2 * np.pi, 200)
    ax.fill(a * np.cos(tt), b * np.sin(tt), fc=PFILL, ec="none", zorder=1)
    ax.plot(a * np.cos(t), b * np.sin(t), color=PURPLE, lw=3.0, zorder=2, solid_capstyle="butt")
    for th in np.radians((-52, 125)):
        p = np.array([a * np.cos(th), b * np.sin(th)])
        d = np.array([-a * np.sin(th), b * np.cos(th)]); d = 0.14 * d / np.hypot(*d)
        arrow(ax, p - d, p + d, color=PURPLE, lw=0.1, ms=28, z=5)
    lab(ax, 2.6, -0.7, "C", size=20, color=PURPLE, ha="left")
    # the resistor in the gap at the front
    gx = a * np.sin(gap)
    zx = np.linspace(-gx, gx, 9)
    zy = -b + 0.13 * np.array([0, 1, -1, 1, -1, 1, -1, 1, 0])
    ax.plot(zx, zy, color=INK, lw=2.0, zorder=6)
    lab(ax, 0.0, -1.42, "R", size=19)
    # the radius
    ax.plot([0.05, a * np.cos(np.radians(-14))], [0.0, b * np.sin(np.radians(-14))], color=GRAY, lw=1.3, zorder=3)
    lab(ax, 1.35, -0.36, "a", size=19, color=GRAY)
    # B up through the loop
    for x, y in ((-1.5, 0.1), (-0.8, -0.3), (0.9, 0.32), (1.75, 0.1)):
        arrow(ax, (x, y), (x, y + 1.6), color=TEAL, lw=2.2, ms=17, z=4)
        ax.add_patch(Ellipse((x, y), 0.16, 0.07, fc=TEAL, ec="none", zorder=4))
    vec(ax, 2.1, 1.75, "B", size=20, color=TEAL, ha="left")
    ax.text(2.42, 1.75, "(t)", fontsize=18, color=TEAL, ha="left", va="center")
    # the normal
    arrow(ax, (0.05, 0.0), (0.05, 2.3), color=NAVY, lw=2.4, ms=18, z=4)
    vec(ax, 0.3, 2.4, "n̂", size=20, color=NAVY, ha="left")
    ax.text(0.72, 2.4, "= ẑ", fontsize=19, color=NAVY, ha="left", va="center", fontweight="bold")
    # the induced current, clockwise seen from above: right to left in front
    ti = np.linspace(np.radians(-30), np.radians(-64), 40)
    xi, yi = 1.13 * a * np.cos(ti), 1.34 * b * np.sin(ti) - 0.12
    ax.plot(xi, yi, color=NAVY, lw=2.4)
    arrow(ax, (xi[-2], yi[-2]), (xi[-1] - 0.06, yi[-1] - 0.02), color=NAVY, lw=0.1, ms=22, z=5)
    lab(ax, 2.2, -1.5, "I", "ind", size=19, color=NAVY, ha="left")
    save(fig, "L34-loop.svg")


def ramp():
    """B (teal) rises linearly for 3 s and holds. The EMF around C (purple)
    is a constant −2.09 mV during the ramp and zero otherwise."""
    area = np.pi * A_LOOP ** 2
    v = -area * B0 / T0 * 1e3                    # mV
    t = np.linspace(-1, 5, 1201)
    B = np.clip(t / T0, 0, 1) * B0
    emf = np.where((t > 0) & (t < T0), v, 0.0)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.0, 4.8), sharex=True)
    a1.plot(t, B, color=TEAL, lw=2.8)
    a1.set_ylim(-0.02, 0.27); a1.set_yticks([0, 0.1, 0.2])
    a1.text(-0.9, 0.25, "B (T)", color=TEAL, fontsize=17, ha="left", va="top")
    a2.axhline(0, color=RULE, lw=1.2)
    a2.plot(t, emf, color=PURPLE, lw=2.8)
    a2.set_ylim(-2.7, 0.9); a2.set_yticks([-2, -1, 0])
    a2.text(3.25, -2.6, "EMF (mV)", color=PURPLE, fontsize=17, ha="left", va="bottom")
    a2.text(1.5, v + 0.2, f"−{abs(v):.2f} mV", color=PURPLE, fontsize=17, ha="center", va="bottom")
    a2.set_xlabel("t (s)", color=GRAY, fontsize=16)
    a2.set_xticks([0, 1, 2, 3, 4, 5])
    for ax in (a1, a2):
        style(ax)
        ax.axvline(0, color=GRAY, lw=1.0, ls=":")
        ax.axvline(T0, color=GRAY, lw=1.0, ls=":")
    fig.tight_layout()
    save(fig, "L34-ramp.svg")


def sine():
    """B (teal) and the EMF around the loop (purple) over two periods, each
    against its own peak. The EMF is a negative cosine: it peaks where B
    passes through zero, a quarter period after B's peak."""
    w = 2 * np.pi * F
    peak = np.pi * A_LOOP ** 2 * B0 * w
    t = np.linspace(0, 2e-3, 600)
    fig, ax = plt.subplots(figsize=(11.0, 3.0))
    ax.axhline(0, color=RULE, lw=1.2)
    ax.plot(t * 1e3, np.sin(w * t), color=TEAL, lw=2.8)
    ax.plot(t * 1e3, -np.cos(w * t), color=PURPLE, lw=2.8)
    ax.plot([0.5, 0.5], [0, 1], color=GRAY, lw=1.2, ls=":")
    ax.plot([0.5], [0], "o", color=TEAL, ms=10, zorder=5)
    ax.plot([0.5], [1], "o", color=PURPLE, ms=10, zorder=5)
    ax.text(0.27, 1.12, "B, peak 0.2 T", color=TEAL, fontsize=19, ha="right", va="bottom")
    ax.text(0.53, 1.12, f"EMF, peak {peak:.1f} V", color=PURPLE, fontsize=19, ha="left", va="bottom")
    ax.set_xlim(0, 2.0); ax.set_ylim(-1.2, 1.6)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0])
    ax.set_xticklabels(["0", "0.5", "1.0", "1.5", "2.0 ms"])
    ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(["−peak", "0", "+peak"])
    style(ax, size=19)
    fig.tight_layout()
    save(fig, "L34-sine.svg")


def pair():
    """The pair of fields the lesson checks, at one instant: E (teal) along
    x and H (purple) along y, both varying along z as one cosine. With x up
    and z to the right, y comes out of the page, drawn down and to the left."""
    fig, ax = frame((6.0, 4.6), (-1.75, 6.9), (-2.75, 2.75))
    ey = np.array([-0.62, -0.5])                 # the y axis in the drawing
    z = np.linspace(0, 6.0, 300)
    k = 2 * np.pi / 3.0
    amp = 1.75
    arrow(ax, (-0.2, 0), (6.6, 0), color=GRAY, lw=1.4, ms=14, z=2)
    arrow(ax, (0, -0.2), (0, 2.5), color=GRAY, lw=1.4, ms=14, z=2)
    arrow(ax, -0.25 * ey, 2.2 * ey, color=GRAY, lw=1.4, ms=14, z=2)
    lab(ax, 6.75, -0.02, "z", size=19, color=GRAY, ha="left")
    lab(ax, 0.22, 2.55, "x", size=19, color=GRAY, ha="left")
    lab(ax, 2.2 * ey[0] - 0.2, 2.2 * ey[1] - 0.12, "y", size=19, color=GRAY)
    c = np.cos(k * z)
    ax.plot(z, amp * c, color=TEAL, lw=2.4, zorder=3)
    ax.plot(z + 1.05 * amp * c * ey[0], 1.05 * amp * c * ey[1], color=PURPLE, lw=2.4, zorder=3)
    for zi in np.arange(0, 6.01, 0.5):
        ci = np.cos(k * zi)
        if abs(ci) < 0.4:
            continue
        arrow(ax, (zi, 0), (zi, amp * ci), color=TEAL, lw=1.6, ms=12, z=4)
        arrow(ax, (zi, 0), (zi + 1.05 * amp * ci * ey[0], 1.05 * amp * ci * ey[1]), color=PURPLE, lw=1.6, ms=12, z=4)
    vec(ax, 3.0, 2.2, "E", size=22, color=TEAL)
    vec(ax, 2.55, -1.75, "H", size=22, color=PURPLE)
    save(fig, "L34-pair.svg")


def capacitor():
    """The example problem's geometry and nothing else, with room to draw on:
    two circular plates of radius 5 cm, the uniform E between them, the z
    axis, and the point 2 cm from the axis where the problem asks for H."""
    fig, ax = frame((6.4, 4.2), (-3.6, 3.9), (-2.3, 2.6))
    a, b = 2.8, 0.5
    for yc in (-1.15, 1.15):
        ax.add_patch(Ellipse((0, yc), 2 * a, 2 * b, fc="#e4e9ef", ec=GRAY, lw=1.6, zorder=2 if yc < 0 else 6))
    for x, y0 in ((-2.1, -1.0), (-1.1, -0.82), (1.75, -0.9), (2.35, -1.05)):
        arrow(ax, (x, y0), (x, y0 + 1.72), color=TEAL, lw=2.2, ms=17, z=4)
    vec(ax, -2.75, 0.0, "E", size=21, color=TEAL)
    ax.plot([0, 0], [-2.1, 2.35], color=GRAY, lw=1.3, ls=(0, (6, 3)), zorder=7)
    lab(ax, 0.2, 2.35, "z", size=19, color=GRAY, ha="left")
    # the field point, 2 cm from the axis
    ax.plot([0, 1.12], [0.0, 0.0], color=INK, lw=1.4, zorder=5)
    ax.add_patch(Circle((1.12, 0.0), 0.085, fc=INK, ec="none", zorder=6))
    ax.text(0.6, 0.14, "2 cm", fontsize=16, color=INK, ha="center", va="bottom")
    # the plate radius, on the top plate
    ax.annotate("", xy=(a, 1.15), xytext=(0, 1.15), zorder=8,
                arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.2, shrinkA=0, shrinkB=0))
    ax.text(3.0, 1.15, "5 cm", fontsize=17, color=GRAY, ha="left", va="center", zorder=8)
    save(fig, "L34-capacitor.svg")


def transformer(path=False):
    """A closed core with winding 1 on the left leg and winding 2 on the
    right. Current i1 enters the top of winding 1 and crosses the front of
    the leg from left to right, so the right-hand rule puts its flux up the
    left leg and clockwise around the core. Winding 2 is wound the same way
    around that flux, and i2 leaves its top terminal.

    path=False: the flux (teal) and the two windings (purple), for the
    voltage ratio. path=True: the path through the core (purple), its normal,
    and the winding currents (navy) that cross the window, for Ampere's law."""
    fig, ax = frame((6.4, 3.4), (-2.3, 8.3), (-0.95, 4.2))
    wind = NAVY if path else PURPLE
    # the core, as four bars so that the window stays clear
    for (x, y, w, h) in ((0, 0, 6, 1.1), (0, 2.9, 6, 1.1), (0, 1.1, 1.1, 1.8), (4.9, 1.1, 1.1, 1.8)):
        ax.add_patch(Rectangle((x, y), w, h, fc=FILL, ec="none", zorder=1))
    ax.plot([0, 6, 6, 0, 0], [0, 0, 4, 4, 0], color=GRAY, lw=1.4, zorder=2)
    ax.plot([1.1, 4.9, 4.9, 1.1, 1.1], [1.1, 1.1, 2.9, 2.9, 1.1], color=GRAY, lw=1.4, zorder=2)
    # the line through the middle of the core, clockwise
    loop_c = PURPLE if path else TEAL
    ax.plot([0.55, 5.45, 5.45, 0.55, 0.55], [0.55, 0.55, 3.45, 3.45, 0.55], color=loop_c, lw=2.2,
            ls=(0, (5, 3)), zorder=3)
    arrow(ax, (2.8, 3.45), (3.2, 3.45), color=loop_c, lw=0.1, ms=24, z=4)
    arrow(ax, (3.2, 0.55), (2.8, 0.55), color=loop_c, lw=0.1, ms=24, z=4)
    if path:
        lab(ax, 3.0, 2.52, "ℓ", "c", size=20, color=PURPLE)
    else:
        lab(ax, 3.0, 2.0, "Φ", size=22, color=TEAL)
    # the windings: the front of each turn, falling toward the window
    n1, n2 = 6, 4
    y1 = np.linspace(2.72, 1.5, n1)
    y2 = np.linspace(2.6, 1.62, n2)
    for yk in y1:
        ax.plot([-0.14, 1.24], [yk, yk - 0.16], color=wind, lw=3.0, solid_capstyle="round", zorder=5)
    for yk in y2:
        ax.plot([6.14, 4.76], [yk, yk - 0.16], color=wind, lw=3.0, solid_capstyle="round", zorder=5)
    # leads and terminals
    for xe, xt, ytop, ybot in ((-0.14, -1.35, y1[0], y1[-1] - 0.2), (6.14, 7.35, y2[0], y2[-1] - 0.2)):
        ax.plot([xe, xt], [ytop, ytop], color=wind, lw=2.0, zorder=4)
        ax.plot([xe, xt], [ybot, ybot], color=wind, lw=2.0, zorder=4)
        for yy in (ytop, ybot):
            ax.add_patch(Circle((xt, yy), 0.09, fc=INK, ec="none", zorder=6))
    # the currents: i1 enters the top of winding 1, i2 leaves the top of winding 2
    arrow(ax, (-1.2, y1[0] + 0.32), (-0.45, y1[0] + 0.32), color=NAVY, lw=2.2, ms=16)
    lab(ax, -0.85, y1[0] + 0.72, "i", "1", size=19, color=NAVY)
    arrow(ax, (6.45, y2[0] + 0.32), (7.2, y2[0] + 0.32), color=NAVY, lw=2.2, ms=16)
    lab(ax, 6.8, y2[0] + 0.72, "i", "2", size=19, color=NAVY)
    lab(ax, 0.5, -0.48, "N", "1", size=20, color=wind)
    lab(ax, 5.4, -0.48, "N", "2", size=20, color=wind)
    if path:
        # where each winding crosses the window: i1 into the page, i2 out of it
        for yk in y1:
            into(ax, 1.52, yk - 0.2, r=0.105, color=NAVY, lw=1.4)
        for yk in y2:
            outof(ax, 4.48, yk - 0.2, r=0.105, color=NAVY, lw=1.4)
        into(ax, 2.72, 1.7, r=0.16, color=NAVY, lw=1.8)
        vec(ax, 3.02, 1.72, "n̂", size=20, color=NAVY, ha="left")
    else:
        for xt, name, y_hi, y_lo in ((-1.35, "1", y1[0], y1[-1] - 0.2), (7.35, "2", y2[0], y2[-1] - 0.2)):
            sx = -0.42 if name == "1" else 0.42
            ax.text(xt + sx, y_hi, "+", fontsize=19, ha="center", va="center", color=INK)
            ax.text(xt + sx, y_lo, "−", fontsize=19, ha="center", va="center", color=INK)
            lab(ax, xt + sx - 0.08, (y_hi + y_lo) / 2, "v", name, size=20)
    save(fig, "L34-transformer-path.svg" if path else "L34-transformer.svg")


def core():
    """The worked example: the flux density over one 60 Hz period in a 6 cm²
    core (teal), which peaks at 1.25 T, and in a 4 cm² core (faded), which
    would peak at 1.88 T, against the 1.5 to 1.7 T where silicon steel
    saturates."""
    w = 2 * np.pi * 60
    phi = 120 * np.sqrt(2) / (600 * w)           # Wb
    b6, b4 = phi / 6e-4, phi / 4e-4
    t = np.linspace(0, 1 / 60, 400)
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    for s in (1, -1):
        ax.axhspan(s * 1.5, s * 1.7, color=FADE, alpha=0.55, lw=0)
    ax.axhline(0, color=RULE, lw=1.2)
    ax.plot(t * 1e3, b4 * np.sin(w * t), color=GRAY, lw=2.0, ls=(0, (5, 3)))
    ax.plot(t * 1e3, b6 * np.sin(w * t), color=TEAL, lw=2.8)
    ax.text(16.4, 1.78, "saturation", fontsize=16, color=GRAY, ha="right", va="bottom")
    ax.text(8.9, 1.0, f"6 cm²: {b6:.2f} T", fontsize=17, color=TEAL, ha="left", va="center")
    ax.text(1000 / 240, b4 + 0.08, f"4 cm²: {b4:.2f} T", fontsize=17, color=GRAY, ha="center", va="bottom")
    ax.set_xlim(0, 1000 / 60); ax.set_ylim(-2.15, 2.45)
    ax.set_xticks([0, 1000 / 240, 1000 / 120, 1000 / 80, 1000 / 60])
    ax.set_xticklabels(["0", "T/4", "T/2", "3T/4", "T"])
    ax.set_yticks([-1.5, 0, 1.5])
    ax.set_ylabel("B (T)", color=TEAL, fontsize=17)
    ax.set_xlabel("time", fontsize=16, color=GRAY)
    style(ax)
    fig.tight_layout()
    save(fig, "L34-core.svg")


if __name__ == "__main__":
    integral_closed()
    integral_path()
    equations()
    static()
    loop()
    ramp()
    sine()
    pair()
    capacitor()
    transformer()
    transformer(path=True)
    core()
