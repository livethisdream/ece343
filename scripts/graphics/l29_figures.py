#!/usr/bin/env python3
"""L29 figures: Ampere's law and the field of a line current.

    L29-path.svg            a closed path C, one step dl, and the part of H
                            along the step
    L29-circulation.svg     a line current inside a closed path, with a near
                            step and a far step that sweep the same angle dφ
    L29-ampere-inside.svg   current inside: H runs around the whole path
    L29-ampere-outside.svg  current outside: the angle is swept back on the
                            near side and forward on the far side
    L29-ampere-many.svg     several currents, some inside and some outside
    L29-two-caps.svg        a path C, a flat surface and a dome that share it
                            as their edge, and one current through both
    L29-paths.svg           three Amperian paths, side by side
    L29-line-current.svg    a circular Amperian path around a line current
    L29-near-wire.svg       the worked example: B against distance from a
                            10 A wire, with its value at 1 cm
    L29-wire-path.svg       an Amperian circle inside a round wire, and the
                            current it encloses
    L29-solid-wire.svg      H against radius for the round wire
    L29-tube-problem.svg    the example problem: a hollow conductor
    L29-curl-check.svg      H and the z component of its curl against radius

This lesson mirrors Lesson 20, and its figures mirror l20_figures.py: most
sit beside a step column, so each is drawn on a small canvas with large type
and room to write on. Through Module 3 the field H is teal and the path, or
the step dl along it, is purple, as in the steps beside the figure. A current
is drawn in navy with the dot-and-cross convention: a dot comes out of the
page and a cross goes into it. The current flows along +z, out of the page,
so H circles counterclockwise.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l29_figures.py   ->   book/extras/viz/img/L29-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Wedge

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the path C or a step dl along it
TEAL = "#0b6b7d"      # H or B
FADE = "#b9c2cc"      # what a panel is not about
FILL = "#e3edf6"      # the surface inside a closed path
PINK = "#f6dcdd"      # a conductor carrying current
BAND = "#e7a9ac"      # the part of the current a path encloses
METAL = "#9aa8b6"
RULE = "#c7d2e0"


def frame(figsize, xlim, ylim):
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    return fig, ax


def style(ax, size=18):
    for sname in ("top", "right"):
        ax.spines[sname].set_visible(False)
    for sname in ("left", "bottom"):
        ax.spines[sname].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=size - 2)


def wire(ax, x, y, out=True, r=0.17, color=NAVY, z=6):
    """A current perpendicular to the page: a dot for out, a cross for in."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=2.0, zorder=z))
    if out:
        ax.add_patch(Circle((x, y), r * 0.32, fc=color, ec="none", zorder=z + 1))
    else:
        d = r * 0.55
        ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=2.0, zorder=z + 1)
        ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=2.0, zorder=z + 1)


def blob(t):
    """A lumpy closed path, radius as a function of angle."""
    return 1.55 + 0.26 * np.cos(2 * t + 0.3) + 0.15 * np.sin(3 * t)


def blob_xy(t):
    return np.array([blob(t) * np.cos(t), blob(t) * np.sin(t)])


def draw_blob(ax, color=NAVY, heads=(0.55, 2.2, 3.7, 5.3)):
    """The path, traversed counterclockwise, and the surface inside it."""
    t = np.linspace(0, 2 * np.pi, 400)
    ax.fill(*blob_xy(t), fc=FILL, ec=color, lw=2.0)
    for th in heads:
        arrow(ax, blob_xy(th - 0.03), blob_xy(th + 0.03), color=color, lw=0.1, ms=20, z=4)


def crossings(q, ang):
    """Where a ray from q at angle ang crosses the blob."""
    s = np.linspace(0.01, 6, 6000)
    xs, ys = q[0] + s * np.cos(ang), q[1] + s * np.sin(ang)
    inside = np.hypot(xs, ys) < blob(np.arctan2(ys, xs))
    idx = np.nonzero(np.diff(inside.astype(int)))[0]
    return [np.array([xs[k], ys[k]]) for k in idx]


def phihat(p, q=(0.0, 0.0)):
    d = np.array(p, float) - np.array(q, float)
    return np.array([-d[1], d[0]]) / np.hypot(*d)


# ---------------------------------------------------------------------------
def path():
    """One step dl (purple) of a closed path. H (teal) leans away from the
    step, and only its part along the step counts."""
    fig, ax = frame((6.0, 4.4), (-2.6, 3.1), (-1.9, 2.3))
    draw_blob(ax, heads=(2.2, 3.7, 5.3))
    th0, dth = 0.55, 0.3
    tt = np.linspace(th0 - dth / 2, th0 + dth / 2, 30)
    ax.plot(*blob_xy(tt), color=PURPLE, lw=6, solid_capstyle="butt", zorder=4)
    p = blob_xy(th0)
    tan = blob_xy(th0 + 1e-3) - p; tan = tan / np.hypot(*tan)
    arrow(ax, blob_xy(tt[-1]) - 0.02 * tan, blob_xy(tt[-1]) + 0.3 * tan, color=PURPLE, lw=0.1, ms=26, z=5)
    H = np.array([0.45, 1.3])
    foot = (H @ tan) * tan
    ax.plot(*zip(p + H, p + foot), color=GRAY, lw=1.0, ls=":")
    arrow(ax, p, p + H, color=TEAL, lw=2.4, ms=18, z=6)
    vec(ax, *(p + H + np.array([0.18, 0.1])), "H", size=18, color=TEAL, ha="left")
    vec(ax, *(p + np.array([0.3, -0.25])), "dl", size=18, color=PURPLE, ha="left")
    lab(ax, -0.9, -0.85, "C", size=19, color=NAVY)
    # the surface normal the right-hand rule gives: out of the page
    ax.add_patch(Circle((-0.35, 0.25), 0.15, fc="white", ec=NAVY, lw=1.8))
    ax.add_patch(Circle((-0.35, 0.25), 0.05, fc=NAVY, ec="none"))
    vec(ax, -0.1, 0.27, "n̂", size=18, color=NAVY, ha="left")
    save(fig, "L29-path.svg")


def circulation():
    """A line current inside the path. A near step and a far step (purple)
    sweep the same angle dφ; the far step is longer and its H (teal) weaker."""
    fig, ax = frame((6.0, 5.4), (-2.75, 2.75), (-2.3, 2.6))
    draw_blob(ax, heads=(0.2, 4.2, 5.4))
    dth = 0.34
    for th0, name in ((1.25, "near"), (2.9, "far")):
        t0, t1 = th0 - dth / 2, th0 + dth / 2
        rr = blob(th0)
        ax.add_patch(Wedge((0, 0), rr, np.degrees(t0), np.degrees(t1), fc=GRAY, ec="none", alpha=0.2))
        tt = np.linspace(t0, t1, 30)
        ax.plot(*blob_xy(tt), color=PURPLE, lw=6, solid_capstyle="butt", zorder=4)
        p = blob_xy(th0)
        L = 1.75 / rr
        arrow(ax, p, p + L * phihat(p), color=TEAL, lw=2.4, ms=18, z=5)
        u = p / rr
        if name == "near":
            vec(ax, *(p + L * phihat(p) + np.array([-0.05, 0.3])), "H", size=18, color=TEAL)
            vec(ax, *(p + 0.32 * u + np.array([0.3, 0.05])), "dl", size=18, color=PURPLE, ha="left")
            lab(ax, 0.42, 0.62, "dφ", size=17, color=GRAY, ha="left")
            lab(ax, *(0.62 * p + np.array([-0.3, 0.0])), "ρ", size=17, color=GRAY)
        else:
            vec(ax, *(p + L * phihat(p) + np.array([-0.3, -0.1])), "H", size=18, color=TEAL)
            lab(ax, -0.95, 0.5, "dφ", size=17, color=GRAY)
    wire(ax, 0, 0)
    lab(ax, 0.3, -0.35, "I", size=18, color=NAVY, ha="left")
    lab(ax, 0.75, -0.95, "C", size=19, color=NAVY)
    save(fig, "L29-circulation.svg")


def ampere_panel(kind):
    """One panel of the Ampere's-law frame."""
    fig, ax = frame((4.6, 4.2), (-3.25, 2.5), (-2.6, 2.65))
    if kind == "inside":
        draw_blob(ax, heads=())
        for th in np.linspace(0, 2 * np.pi, 10, endpoint=False) + 0.2:
            p = blob_xy(th)
            L = 1.15 / blob(th)
            arrow(ax, p - 0.5 * L * phihat(p), p + 0.5 * L * phihat(p), color=TEAL, lw=2.0, ms=15, z=5)
        wire(ax, 0, 0, r=0.2)
    elif kind == "outside":
        draw_blob(ax, heads=(0.9, 4.6))
        q = np.array([-2.85, -0.35])
        a0, a1 = 0.10, 0.30
        ends = [crossings(q, a) for a in (a0, a1)]
        for a in (a0, a1):
            ax.plot([q[0], q[0] + 5.3 * np.cos(a)], [q[1], q[1] + 5.3 * np.sin(a)],
                    color=GRAY, lw=1.0, ls="--")
        for k, color, text, dx, dy in ((0, TEAL, "−dφ", 0.75, -0.5), (1, PURPLE, "+dφ", -0.8, -0.62)):
            p0, p1 = ends[0][k], ends[1][k]
            t0, t1 = np.arctan2(p0[1], p0[0]), np.arctan2(p1[1], p1[0])
            if t0 - t1 > np.pi:
                t1 += 2 * np.pi
            if t1 - t0 > np.pi:
                t0 += 2 * np.pi
            tt = np.linspace(t0, t1, 30)
            ax.plot(*blob_xy(tt), color=color, lw=7, solid_capstyle="butt", zorder=5)
            m = 0.5 * (p0 + p1)
            lab(ax, m[0] + dx, m[1] + dy, text, size=19, color=color, italic=False)
        wire(ax, *q, r=0.2)
    else:
        draw_blob(ax, heads=(0.9, 4.6))
        for x, y, out in ((-0.55, 0.45, True), (0.55, -0.55, True), (0.45, 0.75, False)):
            wire(ax, x, y, out, r=0.2)
        for x, y, out in ((-2.55, -1.45, True), (1.95, 1.95, False), (-2.3, 1.7, True)):
            wire(ax, x, y, out, r=0.2, color=FADE)
        lab(ax, -0.75, -0.75, "C", size=19, color=NAVY)
    save(fig, f"L29-ampere-{kind}.svg")


def two_caps():
    """A path C (purple), two surfaces with C as their edge, and one current
    through both."""
    fig, ax = frame((6.0, 4.6), (-2.5, 2.7), (-1.6, 2.45))
    a, b = 1.6, 0.42                       # the ellipse that draws C in perspective
    t = np.linspace(0, 2 * np.pi, 400)
    tt = np.linspace(0, np.pi, 200)
    ax.fill(a * np.cos(tt), 1.45 * np.sin(tt), fc=FILL, ec="none", alpha=0.45)
    ax.plot(a * np.cos(tt), 1.45 * np.sin(tt), color=NAVY, lw=1.6, ls="--")
    ax.fill(a * np.cos(t), b * np.sin(t), fc=FILL, ec="none", zorder=2)
    ax.plot(a * np.cos(t), b * np.sin(t), color=PURPLE, lw=2.6, zorder=3)
    for k in (60, 260):
        arrow(ax, (a * np.cos(t[k]), b * np.sin(t[k])), (a * np.cos(t[k + 4]), b * np.sin(t[k + 4])),
              color=PURPLE, lw=0.1, ms=22, z=4)
    # the current, through both surfaces
    ax.plot([0.35, 0.35], [-1.5, -0.05], color=NAVY, lw=2.6, zorder=4)
    ax.plot([0.35, 0.35], [0.05, 1.36], color=NAVY, lw=2.6, ls=(0, (4, 3)), zorder=1)
    arrow(ax, (0.35, 1.38), (0.35, 2.3), color=NAVY, lw=2.6, ms=18)
    lab(ax, 0.55, 2.05, "I", size=19, color=NAVY, ha="left")
    # the normals the right-hand rule gives
    arrow(ax, (-0.75, 0.0), (-0.75, 0.75), color=GRAY, lw=2.0, ms=15, z=5)
    vec(ax, -0.92, 0.5, "n̂", size=17, color=GRAY, ha="right")
    arrow(ax, (-0.95, 1.14), (-1.3, 1.8), color=GRAY, lw=2.0, ms=15)
    vec(ax, -1.42, 1.62, "n̂", size=17, color=GRAY, ha="right")
    lab(ax, 1.0, -0.1, "S", "1", size=18, color=NAVY)
    lab(ax, 1.35, 1.3, "S", "2", size=18, color=NAVY)
    lab(ax, 1.95, -0.3, "C", size=19, color=PURPLE)
    save(fig, "L29-two-caps.svg")


# ---------------------------------------------------------------------------
def paths():
    """The Amperian paths (purple) that match three symmetries, with H in
    teal: a circle around a wire, a rectangle around a sheet, and a rectangle
    through the winding of a solenoid."""
    fig, axs = plt.subplots(1, 3, figsize=(12.4, 3.3))
    for ax in axs:
        ax.set_aspect("equal"); ax.axis("off")
        ax.set_xlim(-2.6, 2.6); ax.set_ylim(-1.75, 1.75)

    def rect(ax, x0, x1, y0, y1):
        ax.add_patch(Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True,
                             fc=FILL, ec=PURPLE, lw=2.6, zorder=2))
        for p0, p1 in ((((x0 + x1) / 2 - 0.05, y0), ((x0 + x1) / 2 + 0.05, y0)),
                       (((x0 + x1) / 2 + 0.05, y1), ((x0 + x1) / 2 - 0.05, y1))):
            arrow(ax, p0, p1, color=PURPLE, lw=0.1, ms=22, z=4)

    # a wire: H runs along the circle
    ax = axs[0]
    R = 1.1
    t = np.linspace(0, 2 * np.pi, 200)
    ax.fill(R * np.cos(t), R * np.sin(t), fc=FILL, ec=PURPLE, lw=2.6)
    for th in np.radians([45, 135, 225, 315]):
        p = R * np.array([np.cos(th), np.sin(th)])
        arrow(ax, p, p + 0.62 * phihat(p), color=TEAL, lw=2.2, ms=16, z=5)
    wire(ax, 0, 0, r=0.16)
    vec(ax, 1.45, 1.25, "H", size=17, color=TEAL, ha="left")

    # a sheet of current out of the page: H is parallel to the sheet, opposite
    # on its two sides
    ax = axs[1]
    rect(ax, -1.3, 1.3, -0.85, 0.85)
    for x in np.linspace(-2.3, 2.3, 9):
        wire(ax, x, 0, r=0.11)
    for x in (-0.75, 0.55):
        arrow(ax, (x + 0.75, 1.25), (x, 1.25), color=TEAL, lw=2.2, ms=16)
        arrow(ax, (x, -1.25), (x + 0.75, -1.25), color=TEAL, lw=2.2, ms=16)
    vec(ax, 1.55, 1.25, "H", size=17, color=TEAL, ha="left")

    # a solenoid, cut along its axis: H runs along the axis inside
    ax = axs[2]
    rect(ax, -1.1, 1.1, 0.25, 1.6)
    for x in np.linspace(-2.3, 2.3, 9):
        wire(ax, x, 0.95, r=0.11)
        wire(ax, x, -0.95, out=False, r=0.11)
    for y in (-0.35, 0.0):
        for x in (-1.9, -0.4, 1.1):
            arrow(ax, (x, y), (x + 0.8, y), color=TEAL, lw=2.2, ms=16)
    vec(ax, 2.1, -0.18, "H", size=17, color=TEAL, ha="left")
    fig.subplots_adjust(wspace=0.05)
    save(fig, "L29-paths.svg")


def line_current():
    fig, ax = frame((6.0, 5.4), (-2.6, 2.6), (-2.3, 2.4))
    R = 1.35
    t = np.linspace(0, 2 * np.pi, 300)
    ax.fill(R * np.cos(t), R * np.sin(t), fc=FILL, ec=PURPLE, lw=2.2)
    for th in np.radians([0, 90, 135, 180, 225, 270, 315]):
        p = R * np.array([np.cos(th), np.sin(th)])
        arrow(ax, p, p + 0.7 * phihat(p), color=TEAL, lw=2.2, ms=16, z=5)
    tt = np.radians(np.linspace(36, 54, 20))
    ax.plot(R * np.cos(tt), R * np.sin(tt), color=PURPLE, lw=7, solid_capstyle="butt", zorder=4)
    p = R * np.array([np.cos(tt[-1]), np.sin(tt[-1])])
    arrow(ax, p - 0.02 * phihat(p), p + 0.3 * phihat(p), color=PURPLE, lw=0.1, ms=26, z=5)
    vec(ax, 1.2, 1.2, "dl", size=18, color=PURPLE, ha="left")
    a = np.radians(-35)
    ax.plot([0, R * np.cos(a)], [0, R * np.sin(a)], color=GRAY, lw=1.2)
    lab(ax, 0.62, -0.2, "ρ", size=18, color=GRAY)
    vec(ax, -0.85, 1.75, "H", size=18, color=TEAL)
    wire(ax, 0, 0)
    lab(ax, -0.28, 0.3, "I", size=18, color=NAVY, ha="right")
    lab(ax, -1.35, -1.25, "C", size=19, color=PURPLE)
    save(fig, "L29-line-current.svg")


def near_wire():
    """The worked example: B in air against distance from a 10 A wire."""
    mu0, I = 4e-7 * np.pi, 10.0
    rho = np.linspace(0.6, 6.5, 400)                     # cm
    B = mu0 * I / (2 * np.pi * rho * 1e-2) * 1e6         # μT
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    ax.axhline(50, color=GRAY, lw=1.4, ls="--")
    ax.text(6.5, 60, "Earth's field, 50 μT", fontsize=15, color=GRAY, ha="right")
    ax.plot(rho, B, color=NAVY, lw=2.6)
    ax.plot([1], [200], "o", color=TEAL, ms=11, zorder=5)
    ax.text(1.25, 205, "200 μT", fontsize=17, color=TEAL, fontweight="bold")
    ax.plot([4], [50], "o", color=GRAY, ms=8, zorder=5)
    ax.set_xlim(0, 6.6); ax.set_ylim(0, 340)
    ax.set_xticks([0, 1, 2, 3, 4, 5, 6]); ax.set_yticks([0, 100, 200, 300])
    ax.set_xlabel("ρ (cm)", fontsize=17, color=INK)
    ax.set_ylabel("B (μT)", fontsize=17, color=INK)
    style(ax)
    save(fig, "L29-near-wire.svg")


# ---------------------------------------------------------------------------
def dots(ax, r0, r1, color=NAVY, step=0.34, size=0.035):
    """Uniform current out of the page, for r0 < r < r1."""
    for x in np.arange(-r1, r1 + 1e-9, step):
        for y in np.arange(-r1, r1 + 1e-9, step):
            if r0 + 0.08 < np.hypot(x, y) < r1 - 0.08:
                ax.add_patch(Circle((x, y), size, fc=color, ec="none", zorder=3))


def wire_path():
    """A round wire in cross section. The Amperian circle (purple) lies
    inside it, and the darker disk is the current it encloses."""
    fig, ax = frame((6.0, 5.4), (-2.6, 2.6), (-2.3, 2.4))
    a, rho = 1.9, 1.15
    ax.add_patch(Circle((0, 0), a, fc=PINK, ec=METAL, lw=2.0))
    ax.add_patch(Circle((0, 0), rho, fc=BAND, ec=PURPLE, lw=2.4, zorder=2))
    for th in np.radians([70, 160, 250, 340]):
        p = rho * np.array([np.cos(th), np.sin(th)])
        arrow(ax, p, p + 0.62 * phihat(p), color=TEAL, lw=2.2, ms=16, z=5)
    for ang, r, name, f in ((25, rho, "ρ", 0.55), (-50, a, "a", 0.82)):
        th = np.radians(ang)
        ax.plot([0, r * np.cos(th)], [0, r * np.sin(th)], color=GRAY, lw=1.3, zorder=4)
        lab(ax, f * r * np.cos(th) + 0.04, f * r * np.sin(th) + 0.24, name, size=18, color=GRAY)
    vec(ax, -0.2, 1.72, "H", size=18, color=TEAL)
    lab(ax, 1.0, 1.05, "C", size=19, color=PURPLE)
    lab(ax, -0.55, -0.4, "I", "encl", size=18, color=INK)
    # the uniform current comes out of the page
    wire(ax, -1.25, -0.95, r=0.14)
    vec(ax, -1.02, -0.93, "J", size=17, color=NAVY, ha="left")
    save(fig, "L29-wire-path.svg")


def solid_wire():
    """H against radius: inside the wire purple, outside it teal."""
    a = 1.0
    fig, ax = plt.subplots(figsize=(12.4, 2.7))
    ax.axvspan(0, a, color=PINK, alpha=0.8, lw=0)
    r1 = np.linspace(0, a, 50); r2 = np.linspace(a, 4, 300)
    ax.plot(r1, r1 / a, color=PURPLE, lw=3.0)
    ax.plot(r2, a / r2, color=TEAL, lw=3.0)
    ax.plot([a], [1], "o", color=INK, ms=7, zorder=5)
    ax.set_xlim(0, 4); ax.set_ylim(0, 1.2)
    ax.set_xticks([0, a]); ax.set_xticklabels(["0", "a"], fontsize=21)
    ax.set_yticks([0, 1]); ax.set_yticklabels(["0", "I/2πa"], fontsize=21)
    ax.text(4.05, 0.0, "ρ", fontsize=22, fontstyle="italic", color=INK, ha="left", va="center")
    ax.text(0.5, 1.06, "wire", ha="center", fontsize=19, color=GRAY)
    ax.text(0.22, 0.6, "∝ ρ", fontsize=22, color=PURPLE)
    ax.text(2.0, 0.62, "∝ 1/ρ", fontsize=22, color=TEAL)
    lab(ax, 3.6, 0.95, "H", "φ", size=23, color=INK)
    style(ax)
    save(fig, "L29-solid-wire.svg")


def tube_problem():
    """The example problem: a copper tube whose wall carries the current."""
    fig, ax = frame((6.4, 4.6), (-3.3, 3.5), (-2.4, 2.4))
    a, b = 1.0, 2.0
    ax.add_patch(Circle((0, 0), b, fc=PINK, ec=METAL, lw=2.0))
    ax.add_patch(Circle((0, 0), a, fc="white", ec=METAL, lw=2.0, zorder=2))
    dots(ax, a, b, step=0.36)
    for ang, r, name in ((180, a, "a = 2 mm"), (0, b, "b = 4 mm")):
        th = np.radians(ang)
        ax.plot([0, r * np.cos(th)], [0, r * np.sin(th)], color=GRAY, lw=1.3, zorder=4)
    ax.plot([b, 2.35], [0, 0], color=GRAY, lw=1.0, zorder=4)
    ax.text(2.42, 0, "b = 4 mm", fontsize=16, color=GRAY, ha="left", va="center")
    ax.text(-0.5, 0.25, "a", fontsize=17, color=GRAY, fontstyle="italic", ha="center", zorder=5)
    ax.plot([0], [0], "o", color=GRAY, ms=4, zorder=5)
    ax.text(-2.3, 1.75, "I = 6 A", fontsize=16, color=NAVY, ha="right", va="center")
    ax.plot([-2.25, -1.25], [1.7, 1.05], color=NAVY, lw=0.9)
    save(fig, "L29-tube-problem.svg")


def curl_check():
    """H (top) and the z component of its curl (bottom) against radius."""
    a = 1.0
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.0, 5.4), sharex=True)
    r1 = np.linspace(0, a, 50); r2 = np.linspace(a, 3.2, 300)
    for ax in (ax1, ax2):
        ax.axvspan(0, a, color=PINK, alpha=0.8, lw=0)
        ax.set_xlim(0, 3.2)
        style(ax)
    ax1.plot(r1, r1 / a, color=PURPLE, lw=3.0)
    ax1.plot(r2, a / r2, color=TEAL, lw=3.0)
    ax1.set_ylim(0, 1.25); ax1.set_yticks([0, 1]); ax1.set_yticklabels(["0", "I/2πa"], fontsize=16)
    lab(ax1, 2.3, 0.85, "H", "φ", size=19, color=INK)
    ax2.plot(r1, np.ones_like(r1), color=PURPLE, lw=3.0)
    ax2.plot(r2, np.zeros_like(r2), color=TEAL, lw=3.0, clip_on=False, zorder=5)
    ax2.plot([a, a], [0, 1], color=GRAY, lw=1.0, ls=":")
    ax2.set_ylim(0, 1.25); ax2.set_yticks([0, 1]); ax2.set_yticklabels(["0", "J"], fontsize=16)
    ax2.set_xticks([0, a]); ax2.set_xticklabels(["0", "a"], fontsize=17)
    ax2.set_xlabel("ρ", fontsize=18, fontstyle="italic", color=INK)
    lab(ax2, 2.2, 0.75, "(∇ × H)", "z", size=18, color=INK, italic=False)
    ax1.text(0.5, 1.1, "wire", ha="center", fontsize=15, color=GRAY)
    fig.subplots_adjust(hspace=0.25)
    save(fig, "L29-curl-check.svg")


if __name__ == "__main__":
    path()
    circulation()
    for kind in ("inside", "outside", "many"):
        ampere_panel(kind)
    two_caps()
    paths()
    line_current()
    near_wire()
    wire_path()
    solid_wire()
    tube_problem()
    curl_check()
