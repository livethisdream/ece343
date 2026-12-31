#!/usr/bin/env python3
"""L33 figures: Faraday's law, displacement current, and relaxation time.

    L33-lenz-approach.svg  compare panel: a magnet moving toward a ring, the
                           induced current, and the field it makes
    L33-lenz-recede.svg    compare panel: the magnet moving away
    L33-faraday.svg        a closed path C, the surface inside it, its normal
                           by the right-hand rule, B through it, and the
                           current a growing flux induces
    L33-ac-loop.svg        the flux through a fixed loop and the EMF around
                           it against time, a quarter period apart
    L33-sliding-bar.svg    a bar sliding on two rails in a uniform B into the
                           page: v, B, and the force qv×B on a charge in the
                           bar, with the path C and the induced current
    L33-coax-strip.svg     a coax in side view with the strip of length Δz,
                           its path C, and v(z), v(z+Δz) on the short sides
    L33-continuity.svg     a closed surface with current density leaving it
                           and the charge inside
    L33-capacitor.svg      a wire charging a capacitor, a path C around the
                           wire, a flat surface S1 the wire crosses and a bag
                           S2 that passes between the plates
    L33-displacement.svg   the same capacitor with the growing D that crosses
                           the bag S2
    L33-ratio.svg          σ/(ωε) against frequency for copper, seawater, and
                           polyethylene
    L33-relaxation.svg     the free charge density in a material decaying as
                           exp(-t/τᵣ)
    L33-relax-scale.svg    the relaxation times of four materials on a log
                           time axis

Most figures sit beside a step column, so each is drawn on a small canvas
with large type and room to write on. This lesson sets Module 4's color rule:
a field (B, D, and the flux of B) is teal, and the path, the loop, the
surface, or what is measured around the loop is purple. A current is navy.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l33_figures.py   ->   book/extras/viz/img/L33-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the path C, the loop, or a surface it bounds
TEAL = "#0b6b7d"      # a field: B, D
FADE = "#b9c2cc"
FILL = "#e3edf6"      # the surface inside a closed path
PFILL = "#efe2ec"     # a surface, tinted toward the path's purple
METAL = "#9aa8b6"
RULE = "#c7d2e0"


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
    ax.add_patch(Circle((x, y), r, fill=False, ec=color, lw=lw))
    d = r * 0.6
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=lw)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=lw)


def outof(ax, x, y, r=0.13, color=TEAL, lw=1.6):
    """A vector out of the page."""
    ax.add_patch(Circle((x, y), r, fill=False, ec=color, lw=lw))
    ax.add_patch(Circle((x, y), r * 0.3, fc=color, ec="none"))


# ---------------------------------------------------------------------------
def lenz(approach):
    """One panel of the Lenz's-law frame. The magnet's north pole faces the
    ring, so B (teal) passes through the ring to the right. We see the ring
    from the right and in front, so its left half is the near half. The
    induced current (purple, on the ring) runs up the near half when its
    field must point left, back toward the magnet."""
    fig, ax = frame((4.6, 3.5), (-0.2, 6.5), (-2.25, 2.3))
    ax.add_patch(Rectangle((0.1, -0.36), 2.1, 0.72, fc="#e4e9ef", ec=GRAY, lw=1.4))
    ax.plot([1.15, 1.15], [-0.36, 0.36], color=GRAY, lw=1.0)
    ax.text(0.62, -0.02, "S", ha="center", va="center", fontsize=18, color=GRAY, fontweight="bold")
    ax.text(1.68, -0.02, "N", ha="center", va="center", fontsize=18, color=GRAY, fontweight="bold")
    # the magnet's field, spreading from the north pole through the ring
    xs = np.linspace(2.25, 6.1, 60)
    for yy in (-0.72, -0.36, 0.0, 0.36, 0.72):
        ys = yy * (0.55 + 0.42 * (xs - 2.25) / 3.6)
        ax.plot(xs, ys, color=TEAL, lw=1.5)
        k = 16
        arrow(ax, (xs[k], ys[k]), (xs[k + 2], ys[k + 2]), color=TEAL, lw=0.1, ms=15)
    vec(ax, 6.2, 0.95, "B", size=19, color=TEAL)
    # the motion of the magnet
    x0, x1 = (0.5, 1.8) if approach else (1.8, 0.5)
    arrow(ax, (x0, -0.95), (x1, -0.95), color=INK, lw=2.2, ms=18)
    vec(ax, 1.15, -1.45, "v", size=19)
    # the ring: far half thin, near half heavy
    xc, a, b = 4.5, 0.42, 1.55
    th = np.linspace(-np.pi / 2, np.pi / 2, 80)
    ax.plot(xc + a * np.cos(th), b * np.sin(th), color=PURPLE, lw=1.6, alpha=0.55, zorder=2)
    ax.plot(xc - a * np.cos(th), b * np.sin(th), color=PURPLE, lw=3.4, zorder=5)
    # the induced current on the near half
    s = 1 if approach else -1
    arrow(ax, (xc - a, -0.12 * s), (xc - a, 0.12 * s), color=PURPLE, lw=0.1, ms=30, z=6)
    lab(ax, xc - a - 0.2, -1.75, "I", "ind", size=19, color=PURPLE, ha="right")
    # the field the induced current makes inside the ring
    xa, xb = (xc + 0.75, xc - 0.95) if approach else (xc - 0.95, xc + 0.75)
    arrow(ax, (xa, 1.9), (xb, 1.9), color=TEAL, lw=3.4, ms=22, z=6)
    vec(ax, xc + 1.05, 1.9, "B", "ind", size=19, color=TEAL, ha="left")
    save(fig, "L33-lenz-approach.svg" if approach else "L33-lenz-recede.svg")


def faraday():
    """A closed path C (purple), seen from above and in front, and the flat
    surface inside it. Traveling counterclockwise, the right-hand rule puts
    the normal up. B (teal) passes up through the surface. When that flux
    grows, the induced current (navy) runs clockwise, against C."""
    fig, ax = frame((6.0, 4.2), (-3.2, 3.6), (-1.7, 2.7))
    a, b = 2.5, 0.95
    t = np.linspace(0, 2 * np.pi, 300)
    ax.fill(a * np.cos(t), b * np.sin(t), fc=PFILL, ec=PURPLE, lw=2.6, zorder=1)
    for th in np.radians((-60, 125)):
        p = np.array([a * np.cos(th), b * np.sin(th)])
        d = np.array([-a * np.sin(th), b * np.cos(th)]); d = 0.14 * d / np.hypot(*d)
        arrow(ax, p - d, p + d, color=PURPLE, lw=0.1, ms=28, z=5)
    lab(ax, 2.55, -0.75, "C", size=20, color=PURPLE, ha="left")
    lab(ax, -0.25, -0.5, "S", size=19, color=PURPLE)
    # B up through the surface
    for x, y in ((-1.5, 0.1), (-0.75, -0.3), (0.85, -0.25), (1.6, 0.15)):
        arrow(ax, (x, y), (x, y + 1.6), color=TEAL, lw=2.2, ms=17, z=4)
        ax.add_patch(Ellipse((x, y), 0.16, 0.07, fc=TEAL, ec="none", zorder=4))
    vec(ax, 1.95, 1.75, "B", size=20, color=TEAL)
    # the normal
    arrow(ax, (0.05, 0.0), (0.05, 2.25), color=NAVY, lw=2.4, ms=18, z=4)
    vec(ax, 0.32, 2.3, "n̂", size=20, color=NAVY, ha="left")
    # the induced current, clockwise seen from above: right to left in front
    tt = np.linspace(np.radians(-58), np.radians(-122), 40)
    xi, yi = 1.12 * a * np.cos(tt), 1.32 * b * np.sin(tt) - 0.12
    ax.plot(xi, yi, color=NAVY, lw=2.4)
    arrow(ax, (xi[-2], yi[-2]), (xi[-1] - 0.06, yi[-1] + 0.03), color=NAVY, lw=0.1, ms=22, z=5)
    lab(ax, 1.75, -1.45, "I", "ind", size=19, color=NAVY, ha="left")
    save(fig, "L33-faraday.svg")


def ac_loop():
    """The flux through a fixed loop (teal) and the EMF around it (purple)
    over one period. The EMF peaks where the flux passes through zero."""
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    wt = np.linspace(0, 2 * np.pi, 400)
    ax.axhline(0, color=RULE, lw=1.2)
    ax.plot(wt, np.cos(wt), color=TEAL, lw=2.8)
    ax.plot(wt, np.sin(wt), color=PURPLE, lw=2.8)
    ax.plot([np.pi / 2, np.pi / 2], [0, 1], color=GRAY, lw=1.2, ls=":")
    ax.plot([np.pi / 2], [1], "o", color=PURPLE, ms=9, zorder=5)
    ax.plot([np.pi / 2], [0], "o", color=TEAL, ms=9, zorder=5)
    ax.text(0.28, 1.06, "Φ", color=TEAL, fontsize=19, fontstyle="italic", ha="left", va="bottom")
    ax.text(np.pi / 2 + 0.22, 1.06, "EMF", color=PURPLE, fontsize=18, ha="left", va="bottom")
    ax.set_xlim(0, 2 * np.pi); ax.set_ylim(-1.2, 1.38)
    ax.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    ax.set_xticklabels(["0", "T/4", "T/2", "3T/4", "T"])
    ax.set_yticks([-1, 0, 1]); ax.set_yticklabels(["−peak", "0", "+peak"])
    ax.set_xlabel("time", fontsize=16, color=GRAY)
    style(ax)
    fig.tight_layout()
    save(fig, "L33-ac-loop.svg")


def sliding_bar():
    """The bar slides right at v in a field B into the page (teal crosses).
    A charge in the bar feels qv×B, up the bar. The path C (purple) runs
    counterclockwise, so its normal comes out of the page, against B."""
    fig, ax = frame((6.0, 5.0), (-1.1, 6.6), (-1.35, 4.25))
    for i in range(6):
        for j in range(3):
            x, y = 0.6 + i * 1.0, 0.55 + j * 0.95
            if (i < 2 and j == 2) or (i == 3 and j > 0) or (i > 3 and j == 1):
                continue      # room for the normal, the force, and the velocity
            into(ax, x, y)
    vec(ax, 5.95, 3.6, "B", size=19, color=TEAL)
    into(ax, 5.5, 3.6)
    # rails, closed at the left
    ax.plot([6.3, 0, 0, 6.3], [0, 0, 3.0, 3.0], color=METAL, lw=6.0, solid_capstyle="butt", zorder=1)
    xb = 4.1
    ax.add_patch(Rectangle((xb - 0.11, -0.3), 0.22, 3.6, fc=METAL, ec=GRAY, lw=1.2, zorder=3))
    # the path C, counterclockwise, drawn on the conductors
    ax.plot([0, xb, xb, 0, 0], [0, 0, 3.0, 3.0, 0], color=PURPLE, lw=2.4, zorder=4)
    arrow(ax, (1.7, 0), (2.0, 0), color=PURPLE, lw=0.1, ms=26, z=5)
    arrow(ax, (2.0, 3.0), (1.7, 3.0), color=PURPLE, lw=0.1, ms=26, z=5)
    arrow(ax, (0, 1.65), (0, 1.35), color=PURPLE, lw=0.1, ms=26, z=5)
    lab(ax, 1.0, -0.42, "C", size=20, color=PURPLE)
    # the normal of C: out of the page
    outof(ax, 0.75, 2.4, r=0.16, color=NAVY, lw=1.8)
    vec(ax, 1.08, 2.42, "n̂", size=19, color=NAVY, ha="left")
    # a charge in the bar: v to the right, the force up the bar
    ax.add_patch(Circle((xb, 1.5), 0.13, fc=INK, ec="none", zorder=6))
    arrow(ax, (xb + 0.2, 1.5), (xb + 1.45, 1.5), color=INK, lw=2.4, ms=18, z=6)
    vec(ax, xb + 1.62, 1.5, "v", size=19, ha="left")
    arrow(ax, (xb - 0.42, 1.5), (xb - 0.42, 2.7), color=NAVY, lw=2.4, ms=18, z=6)
    vec(ax, xb - 0.62, 2.1, "F", size=19, color=NAVY, ha="right")
    lab(ax, xb - 0.3, 1.2, "q", size=17, ha="right")
    # dimensions
    ax.annotate("", xy=(xb, -0.95), xytext=(0, -0.95), arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.2))
    lab(ax, xb / 2, -1.2, "x", size=18, color=GRAY)
    ax.annotate("", xy=(-0.6, 3.0), xytext=(-0.6, 0), arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.2))
    lab(ax, -0.85, 1.5, "ℓ", size=19, color=GRAY)
    # the induced current, along C
    arrow(ax, (3.3, 3.45), (2.2, 3.45), color=NAVY, lw=2.4, ms=18)
    lab(ax, 2.75, 3.9, "I", "ind", size=18, color=NAVY)
    save(fig, "L33-sliding-bar.svg")


def coax_strip():
    """Side view of a coax: inner conductor, shield, and the strip of length
    Δz between them. The path C (purple) runs counterclockwise, so the
    strip's normal comes out of the page, along B (teal dots)."""
    fig, ax = frame((7.4, 3.5), (-0.3, 9.9), (-1.25, 3.3))
    ax.add_patch(Rectangle((0, -0.28), 9.6, 0.56, fc=METAL, ec=GRAY, lw=1.0))
    ax.add_patch(Rectangle((0, 2.2), 9.6, 0.2, fc=METAL, ec=GRAY, lw=1.0))
    arrow(ax, (0.25, 0.0), (1.45, 0.0), color=NAVY, lw=2.4, ms=18, z=5)
    lab(ax, 0.85, -0.72, "i", size=20, color=NAVY)
    arrow(ax, (9.35, 2.8), (8.15, 2.8), color=NAVY, lw=2.4, ms=18)
    lab(ax, 7.8, 2.8, "i", size=20, color=NAVY)
    z0, z1, y0, y1 = 3.4, 6.2, 0.28, 2.2
    ax.add_patch(Rectangle((z0, y0), z1 - z0, y1 - y0, fc=PFILL, ec="none", zorder=0))
    for xx in np.linspace(z0 + 0.55, z1 - 0.55, 3):
        for yy in (0.85, 1.62):
            outof(ax, xx, yy, r=0.14)
    vec(ax, 7.1, 1.62, "B", size=20, color=TEAL)
    outof(ax, 6.65, 1.62, r=0.14)
    ax.plot([z0, z1, z1, z0, z0], [y0, y0, y1, y1, y0], color=PURPLE, lw=2.6, zorder=4)
    zm, ym = (z0 + z1) / 2, (y0 + y1) / 2
    for p0, p1 in (((zm - 0.15, y0), (zm + 0.15, y0)), ((z1, ym - 0.15), (z1, ym + 0.15)),
                   ((zm + 0.15, y1), (zm - 0.15, y1)), ((z0, ym + 0.15), (z0, ym - 0.15))):
        arrow(ax, p0, p1, color=PURPLE, lw=0.1, ms=26, z=5)
    lab(ax, zm, y1 + 0.6, "C", size=20, color=PURPLE)
    lab(ax, z0 - 0.2, ym, "v(z)", size=18, ha="right", italic=False)
    lab(ax, z1 + 0.2, 0.75, "v(z+Δz)", size=18, ha="left", italic=False)
    ax.annotate("", xy=(z1, -0.62), xytext=(z0, -0.62), arrowprops=dict(arrowstyle="<->", color=GRAY, lw=1.2))
    lab(ax, zm, -0.98, "Δz", size=19, color=GRAY)
    save(fig, "L33-coax-strip.svg")


def continuity():
    """A closed surface S (purple) with current density (teal) leaving it,
    and the charge inside, which the current drains."""
    fig, ax = frame((6.0, 4.6), (-3.1, 3.1), (-2.4, 2.4))
    t = np.linspace(0, 2 * np.pi, 300)
    r = 1.45 + 0.2 * np.cos(2 * t + 0.4) + 0.12 * np.sin(3 * t)
    ax.fill(r * np.cos(t), r * np.sin(t), fc=PFILL, ec=PURPLE, lw=2.6)
    for th in np.radians([20, 75, 130, 185, 240, 300]):
        rr = 1.45 + 0.2 * np.cos(2 * th + 0.4) + 0.12 * np.sin(3 * th)
        u = np.array([np.cos(th), np.sin(th)])
        arrow(ax, (rr - 0.3) * u, (rr + 0.75) * u, color=TEAL, lw=2.4, ms=18, z=5)
    vec(ax, 2.6, 1.15, "J", size=20, color=TEAL)
    lab(ax, -0.25, 0.0, "Q", "encl", size=20)
    lab(ax, -1.45, -1.55, "S", size=20, color=PURPLE)
    save(fig, "L33-continuity.svg")


def capacitor(repaired=False):
    """A current i charges a capacitor. The path C (purple) circles the wire.
    The flat surface S1 and the bag S2 share C as their edge; the wire
    crosses S1, and S2 passes between the plates. The repaired figure adds
    the growing D (teal) that crosses S2."""
    k = 1.25
    if repaired:    # beside a step column
        fig, ax = frame((7.6, 3.9), (-0.2, 8.0), (-2.0, 2.1))
        xl, xr = 0.0, 7.8
    else:           # a wide strip above a row of captions
        fig, ax = frame((9.2, 3.0), (-2.0, 9.8), (-1.95, 1.95))
        xl, xr = -1.8, 9.6
    ax.plot([xl, 3.4], [0, 0], color=INK, lw=2.4)
    ax.plot([4.6, xr], [0, 0], color=INK, lw=2.4)
    for xp in (3.4, 4.6):
        ax.add_patch(Rectangle((xp - 0.07, -0.8), 0.14, 1.6, fc=METAL, ec=GRAY, lw=1.0, zorder=3))
    ax.text(3.25, -1.72, "+Q", ha="center", fontsize=15 * k, color=INK)
    ax.text(4.85, -1.72, "−Q", ha="center", fontsize=15 * k, color=INK)
    for x0 in (xl + 0.25, xr - 1.2):
        arrow(ax, (x0, 0.35), (x0 + 0.9, 0.35), color=NAVY, lw=2.2, ms=17)
        lab(ax, x0 + 0.45, 0.85, "i", size=18 * k, color=NAVY)
    xc = 2.0
    ax.add_patch(Ellipse((xc, 0), 0.5, 2.2, fc=PFILL, ec="none", zorder=0))
    ax.add_patch(Ellipse((xc, 0), 0.5, 2.2, fill=False, ec=PURPLE, lw=2.6, zorder=4))
    lab(ax, xc - 0.42, 1.35, "C", size=18 * k, color=PURPLE, ha="right")
    lab(ax, xc - 0.25, -1.55, "S", "1", size=17 * k, color=PURPLE, ha="right")
    xa = np.linspace(xc, 3.7, 40)
    th = np.linspace(np.pi / 2, -np.pi / 2, 80)
    xs = np.concatenate([xa, 3.7 + 0.32 * np.cos(th), xa[::-1]])
    ys = np.concatenate([np.full_like(xa, 1.1), 1.1 * np.sin(th), np.full_like(xa, -1.1)])
    ax.plot(xs, ys, color=PURPLE, lw=2.0, ls=(0, (5, 3)), zorder=4)
    lab(ax, 2.85, 1.55, "S", "2", size=17 * k, color=PURPLE)
    if not repaired:
        save(fig, "L33-capacitor.svg")
        return
    for yy in (-0.55, -0.18, 0.18, 0.55):
        arrow(ax, (3.52, yy), (4.5, yy), color=TEAL, lw=2.0, ms=13, z=5)
    vec(ax, 4.85, 1.25, "D", size=18 * k, color=TEAL)
    save(fig, "L33-displacement.svg")


def ratio():
    """σ/(ωε) against frequency. Copper and seawater fall as 1/f. RG-58's
    polyethylene, whose loss Lesson 27 wrote as an effective conductivity
    ωε tanδ, stays at its loss tangent."""
    e0 = 8.854e-12
    f = np.logspace(3, 11, 200)
    fig, ax = plt.subplots(figsize=(11.0, 3.0))
    ax.axhspan(1, 1e20, color=FILL, alpha=0.6, lw=0)
    ax.axhline(1, color=GRAY, lw=1.4, ls="--")
    cu = 5.8e7 / (2 * np.pi * f * e0)
    sea = 4 / (2 * np.pi * f * 81 * e0)
    ax.loglog(f, cu, color=NAVY, lw=2.6)
    ax.loglog(f, sea, color=NAVY, lw=2.6)
    ax.loglog(f, np.full_like(f, 2e-4), color=NAVY, lw=2.6)
    fx = 4 / (2 * np.pi * 81 * e0)
    ax.plot([fx], [1], "o", color=NAVY, ms=10, zorder=5)
    ax.text(3e3, 1e12, "copper", fontsize=19, color=NAVY, rotation=-6, ha="left", va="top")
    ax.text(1e5, 4e4, "seawater", fontsize=19, color=NAVY, rotation=-6, ha="left", va="bottom")
    ax.text(3e5, 4e-5, "polyethylene", fontsize=19, color=NAVY, ha="left", va="top")
    ax.text(fx * 1.5, 300, "0.89 GHz", fontsize=18, color=NAVY, ha="left", va="center")
    ax.text(8e10, 1e17, "conduction larger", fontsize=18, color=GRAY, ha="right", va="center")
    ax.text(8e10, 1e-7, "displacement larger", fontsize=18, color=GRAY, ha="right", va="center")
    ax.set_xlim(1e3, 1e11); ax.set_ylim(1e-9, 1e20)
    ax.set_xticks([1e3, 1e6, 1e9]); ax.set_xticklabels(["1 kHz", "1 MHz", "1 GHz"])
    ax.set_yticks([1e-6, 1, 1e6, 1e12, 1e18])
    ax.set_yticklabels(["10⁻⁶", "1", "10⁶", "10¹²", "10¹⁸"])
    ax.minorticks_off()
    ax.set_ylabel("σ / (ωε)", fontsize=19, color=GRAY)
    style(ax, size=19)
    fig.tight_layout()
    save(fig, "L33-ratio.svg")


def relaxation():
    """Free charge density against time. One relaxation time (purple) leaves
    37% of the charge."""
    fig, ax = plt.subplots(figsize=(6.0, 4.4))
    t = np.linspace(0, 4.3, 300)
    ax.plot(t, np.exp(-t), color=NAVY, lw=2.8)
    ax.plot([0, 1, 1], [np.exp(-1), np.exp(-1), 0], color=PURPLE, lw=1.6, ls="--")
    ax.plot(1, np.exp(-1), "o", color=PURPLE, ms=10, zorder=5)
    ax.set_xlim(0, 4.4); ax.set_ylim(0, 1.12)
    ax.set_xticks([0, 1, 2, 3, 4]); ax.set_xticklabels(["0", "τᵣ", "2τᵣ", "3τᵣ", "4τᵣ"])
    ax.set_yticks([0, np.exp(-1), 1]); ax.set_yticklabels(["0", "0.37", "1"])
    ax.set_xlabel("time", fontsize=16, color=GRAY)
    ax.text(0.12, 1.04, "ρᵥ / ρ₀", color=GRAY, fontsize=16, va="bottom")
    style(ax)
    ax.get_xticklabels()[1].set_color(PURPLE)
    fig.tight_layout()
    save(fig, "L33-relaxation.svg")


def relax_scale():
    """The relaxation times of four materials on one log time axis, with the
    collision time in copper, below which Ohm's law does not hold."""
    e0 = 8.854e-12
    items = [("copper", e0 / 5.8e7, "1.5×10⁻¹⁹ s"), ("seawater", 81 * e0 / 4, "0.18 ns"),
             ("distilled water", 80 * e0 / 6e-6, "0.12 ms"), ("polystyrene", 2.56 * e0 / 1e-17, "26 days")]
    fig, ax = plt.subplots(figsize=(11.0, 2.9))
    ax.axis("off")
    lo, hi = -20.5, 8.6
    ax.set_xlim(lo - 0.6, hi + 0.6); ax.set_ylim(-1.45, 1.75)
    arrow(ax, (lo, 0), (hi + 0.4, 0), color=GRAY, lw=1.6, ms=16, z=1)
    ticks = [(-18, "1 as"), (-15, "1 fs"), (-12, "1 ps"), (-9, "1 ns"), (-6, "1 μs"), (-3, "1 ms"),
             (0, "1 s"), (np.log10(3600), "1 hour"), (np.log10(3.156e7), "1 year")]
    for x, name in ticks:
        ax.plot([x, x], [-0.12, 0.12], color=GRAY, lw=1.4)
        ax.text(x, -0.38, name, fontsize=14, color=GRAY, ha="center", va="top")
    for name, tau, val in items:
        x = np.log10(tau)
        ax.plot([x, x], [0, 0.62], color=PURPLE, lw=1.6)
        ax.plot([x], [0], "o", color=PURPLE, ms=13, zorder=5)
        ax.text(x, 1.22, name, fontsize=17, color=INK, ha="center", va="center")
        ax.text(x, 0.82, val, fontsize=15, color=PURPLE, ha="center", va="center")
    xc = np.log10(2.4e-14)
    ax.plot([xc], [0], "o", mfc="white", mec=NAVY, mew=2.0, ms=11, zorder=5)
    ax.plot([xc, xc], [0, -0.85], color=NAVY, lw=1.2, ls=":")
    ax.text(xc, -1.0, "collision time in copper", fontsize=14, color=NAVY, ha="center", va="top")
    save(fig, "L33-relax-scale.svg")


if __name__ == "__main__":
    lenz(True)
    lenz(False)
    faraday()
    ac_loop()
    sliding_bar()
    coax_strip()
    continuity()
    capacitor()
    capacitor(repaired=True)
    ratio()
    relaxation()
    relax_scale()
