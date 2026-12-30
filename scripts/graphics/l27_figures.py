#!/usr/bin/env python3
"""L27 figures: current density, conductivity, and resistance.

    L27-static-steady.svg    three panels: a conductor in electrostatics, the
                             same conductor across a battery, and the steady
                             current around the loop
    L27-charge-tube.svg      charge moving at velocity u, at an angle to the
                             normal of a small area ΔS: in a time Δt it fills a
                             slanted tube of height u·n̂ Δt along the normal
    L27-flux.svg             a surface S, one element ds of it, and the
                             current density crossing it
    L27-wire-ring.svg        compare panel: the cross section of a wire and
                             the ring of radius ρ and width dρ
    L27-wire-uniform.svg     compare panel: a uniform current density
    L27-wire-edge.svg        compare panel: a current density that grows
                             toward the surface
    L27-drift.svg            a free electron accelerating and colliding in a
                             lattice, with a net drift opposite E
    L27-conductivity.svg     the conductivity of common materials on a log
                             axis
    L27-carriers-copper.svg  compare panel: a metal, one free electron an atom
    L27-carriers-silicon.svg compare panel: pure silicon, a few electrons and
                             holes
    L27-wire.svg             a straight wire of length ℓ and cross section A,
                             with the uniform field and current density
    L27-skin-dc.svg          compare panel: the current fills the RG-58 center
                             conductor at DC
    L27-skin-rf.svg          compare panel: at 100 MHz the current flows in a
                             layer one skin depth thick (not to scale)
    L27-coax-leak.svg        coaxial cross section with a slightly conducting
                             dielectric: the radial leakage current and a
                             cylinder of radius ρ that it crosses
    L27-coax-c.svg           compare panel: the charge and field that give C′
    L27-coax-g.svg           compare panel: the leakage current that gives G′
    L27-electrode.svg        the example problem: a hemispherical electrode
                             flush with the ground

Most figures sit beside a step column, so each is drawn on a small canvas
with large type. The module's color rule holds throughout: the field-like
quantity (J, E, and the velocity u that J follows) is teal, and the surface,
its element, or the one other thing a frame points at is purple. Positive
charge is red and negative charge navy, the usual convention; nothing else is
red. The style is Lesson 25's (l25_figures.py).

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

    python3 scripts/graphics/l27_figures.py   ->   book/extras/viz/img/L27-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Ellipse, Polygon, Wedge
import matplotlib.path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l25_figures import (lab, vec, arrow, dim, save, frame,  # noqa: E402
                         NAVY, BLUE, RED, GRAY, INK, PURPLE, TEAL, FILL, METAL)

FADE = "#c7d2e0"      # lattice ions, and what a figure is not about
SOIL = "#e9e4d8"


# ---------------------------------------------------------------------------
def battery(ax, x, y, h=0.34, color=NAVY):
    """A battery in a horizontal wire at (x, y): the long plate is positive."""
    ax.plot([x - 0.09, x - 0.09], [y - h, y + h], color=color, lw=2.2)
    ax.plot([x + 0.09, x + 0.09], [y - 0.55 * h, y + 0.55 * h], color=color, lw=4.0)


def bar(ax, x0, x1, y0, y1):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=METAL, ec=INK, lw=1.2, zorder=3))


def static_steady():
    """Electrostatics, a battery, and the steady current it drives."""
    fig, ax = frame((12.4, 2.15), (0.0, 26.0), (-1.45, 2.95))
    w, yb, yt = 5.6, 0.9, 1.9
    # 1: a conductor on its own
    x0 = 26 / 6 - w / 2
    bar(ax, x0, x0 + w, yb, yt)
    ax.text(x0 + w / 2, (yb + yt) / 2, "E = 0", fontsize=19, color=INK, fontweight="bold",
            ha="center", va="center", zorder=5)
    # 2 and 3: the same conductor across a battery
    for k, x0 in enumerate((13 - w / 2, 26 * 5 / 6 - w / 2)):
        bar(ax, x0, x0 + w, yb, yt)
        ym, yw = (yb + yt) / 2, -0.75
        ax.plot([x0, x0 - 0.7, x0 - 0.7, x0 + w / 2 - 0.09], [ym, ym, yw, yw], color=NAVY, lw=1.8)
        ax.plot([x0 + w, x0 + w + 0.7, x0 + w + 0.7, x0 + w / 2 + 0.09], [ym, ym, yw, yw],
                color=NAVY, lw=1.8)
        battery(ax, x0 + w / 2, yw)
        ax.text(x0 + w / 2 - 0.42, yw + 0.42, "+", fontsize=16, color=RED, fontweight="bold",
                ha="center", va="center")
        ax.text(x0 + w / 2 + 0.42, yw + 0.42, "−", fontsize=16, color=NAVY, fontweight="bold",
                ha="center", va="center")
        if k == 0:
            for y in (1.15, 1.4, 1.65):
                arrow(ax, (x0 + 0.5, y), (x0 + w - 1.2, y), color=TEAL, lw=2.4, ms=17, z=5)
            vec(ax, x0 + w - 0.6, ym, "E", color=TEAL, size=20)
        else:
            for y in (1.15, 1.4, 1.65):
                arrow(ax, (x0 + 0.5, y), (x0 + w - 1.2, y), color=TEAL, lw=2.0, ms=15, alpha=0.45, z=5)
            arrow(ax, (x0 - 0.7, -0.2), (x0 - 0.7, 0.75), color=NAVY, lw=1.8, ms=20)
            arrow(ax, (x0 + w + 0.7, 0.75), (x0 + w + 0.7, -0.2), color=NAVY, lw=1.8, ms=20)
            arrow(ax, (x0 + w / 2 - 0.5, yt + 0.42), (x0 + w / 2 + 0.5, yt + 0.42), color=NAVY, lw=1.8, ms=20)
            lab(ax, x0 + w / 2 + 0.85, yt + 0.42, "I", size=20, color=NAVY)
    save(fig, "L27-static-steady.svg")


# ---------------------------------------------------------------------------
def charge_tube():
    """Side view of a small area ΔS (edge-on, purple) with normal n̂. Charge
    moves with velocity u (teal) at an angle to n̂, so the charges that cross
    ΔS in Δt fill a slanted tube whose height along n̂ is u·n̂ Δt."""
    fig, ax = frame((7.0, 3.3), (-0.1, 8.8), (-2.62, 1.58))
    th = np.radians(28)                          # angle of u from the normal
    L = 2.6                                      # slant length u Δt
    dx, dy = L * np.cos(th), L * np.sin(th)
    x1, h = 4.8, 0.75                            # ΔS: the segment x = x1, |y| <= h
    tube = [(x1 - dx, -h - dy), (x1, -h), (x1, h), (x1 - dx, h - dy)]
    ax.add_patch(Polygon(tube, closed=True, fc=FILL, ec=GRAY, lw=1.0, ls="--"))
    ax.plot([x1, x1], [-h, h], color=PURPLE, lw=4.0, solid_capstyle="butt", zorder=5)
    lab(ax, x1 + 0.1, h + 0.33, "ΔS", size=18, color=PURPLE)
    arrow(ax, (x1, 0.0), (x1 + 1.1, 0.0), color=PURPLE, lw=2.4, ms=18, z=6)
    vec(ax, x1 + 1.35, 0.0, "n̂", size=19, color=PURPLE)
    rng = np.random.default_rng(4)
    poly = matplotlib.path.Path(tube)
    for _ in range(58):
        x = rng.uniform(0.2, 8.5)
        y = rng.uniform(-2.0, 1.3)
        inside = poly.contains_point((x, y), radius=-0.12)
        near = poly.contains_point((x, y), radius=0.12)
        if near and not inside:
            continue
        if not inside and (abs(x - x1) < 0.3 or (2.4 < x < 4.6 and 0.35 < y < 1.4)
                           or (x > 5.2 and y > 0.55)):
            continue
        if not inside and x1 < x < x1 + 1.7 and abs(y) < 0.4:   # clear of the n̂ arrow
            continue
        ax.text(x, y, "+", color=RED, fontsize=14, fontweight="bold" if inside else "normal",
                ha="center", va="center", alpha=1.0 if inside else 0.3)
    ux, uy = 5.75, 0.72                          # velocity arrow, clear of the tube
    arrow(ax, (ux, uy), (ux + 1.15 * np.cos(th), uy + 1.15 * np.sin(th)), color=TEAL, lw=2.8, ms=20)
    vec(ax, ux + 0.22, uy + 0.62, "u", size=20, color=TEAL)
    dim(ax, (x1 - dx, h - dy + 0.16), (x1, h + 0.16), color=TEAL)
    lab(ax, x1 - dx / 2 - 0.4, h - dy / 2 + 0.52, "u Δt", size=17, color=TEAL)
    yb = -h - dy - 0.3                           # the height measured along n̂
    dim(ax, (x1 - dx, yb), (x1, yb))
    ax.plot([x1, x1], [-h, yb - 0.05], color=GRAY, lw=0.9, ls=":")
    lab(ax, x1 - dx / 2, yb - 0.33, "u·n̂ Δt", size=17, color=GRAY)
    save(fig, "L27-charge-tube.svg")


# ---------------------------------------------------------------------------
def flux():
    """A surface S seen at an angle, one element ds of it (purple) with its
    normal, and the current density (teal) crossing the surface."""
    fig, ax = frame((6.0, 4.6), (-0.2, 6.6), (-0.3, 4.8))
    # the surface: a sheared sheet with a slight bow
    s = np.linspace(0, 1, 40)
    lo = np.c_[0.5 + 3.9 * s, 0.75 + 0.5 * s - 0.35 * np.sin(np.pi * s)]
    hi = lo + np.array([1.55, 1.75])
    ax.add_patch(Polygon(np.r_[lo, hi[::-1]], closed=True, fc=FILL, ec=NAVY, lw=1.6, zorder=2))
    lab(ax, 0.75, 0.42, "S", size=20, color=NAVY)

    def pt(u, v):                                # a point on the sheet
        base = np.array([0.5 + 3.9 * u, 0.75 + 0.5 * u - 0.35 * np.sin(np.pi * u)])
        return base + v * np.array([1.55, 1.75])

    up = np.array([0.18, 1.0])                   # the drawn direction of the normal
    for u, v in ((0.16, 0.3), (0.2, 0.74), (0.5, 0.2), (0.86, 0.3), (0.84, 0.76)):
        p = pt(u, v)
        d = np.array([0.42, 1.0]) / np.hypot(0.42, 1.0)
        arrow(ax, p, p + 1.25 * d, color=TEAL, lw=2.6, ms=18, z=4)
    vec(ax, 5.95, 3.95, "J", size=21, color=TEAL)
    # one element of the surface
    q = [pt(0.42, 0.5), pt(0.6, 0.5), pt(0.6, 0.78), pt(0.42, 0.78)]
    ax.add_patch(Polygon(q, closed=True, fc=PURPLE, ec=PURPLE, lw=1.6, alpha=0.3, zorder=3))
    ax.add_patch(Polygon(q, closed=True, fc="none", ec=PURPLE, lw=2.0, zorder=3))
    c = pt(0.51, 0.64)
    arrow(ax, c, c + 1.75 * up / np.hypot(*up), color=PURPLE, lw=3.0, ms=21, z=6)
    vec(ax, c[0] - 0.22, c[1] + 1.75, "ds", size=20, color=PURPLE)
    save(fig, "L27-flux.svg")


# ---------------------------------------------------------------------------
def out_of_page(ax, x, y, r, color=TEAL, alpha=1.0):
    """The arrowhead of a vector that points out of the page."""
    ax.add_patch(Circle((x, y), r, fc="none", ec=color, lw=1.3, alpha=alpha, zorder=4))
    ax.add_patch(Circle((x, y), 0.38 * r, fc=color, ec="none", alpha=alpha, zorder=4))


def cross_section(name, mode):
    """The cross section of a round wire, looking along −z, so the current
    comes out of the page. `mode` is "ring", "uniform", or "edge"."""
    fig, ax = frame((4.6, 3.1), (-2.4, 2.5), (-1.6, 1.7))
    a = 1.4
    ax.add_patch(Circle((0, 0), a, fc=FILL, ec=INK, lw=1.4, zorder=1))
    if mode == "ring":
        r0, dr = 0.82, 0.2
        ax.add_patch(Wedge((0, 0), r0 + dr, 0, 360, width=dr, fc=PURPLE, ec=PURPLE, lw=1.0,
                           alpha=0.55, zorder=3))
        q = np.radians(150)
        ax.plot([0, r0 * np.cos(q)], [0, r0 * np.sin(q)], color=PURPLE, lw=1.8, zorder=5)
        lab(ax, 0.45 * np.cos(q) - 0.08, 0.45 * np.sin(q) + 0.24, "ρ", size=21, color=PURPLE)
        lab(ax, 0.3, -0.52, "dρ", size=20, color=PURPLE)
        ax.plot([0.52, 0.86], [-0.62, -0.74], color=PURPLE, lw=1.0, zorder=5)
        ax.plot([0, a], [0, 0], color=INK, lw=1.3, zorder=5)
        lab(ax, 0.42, 0.2, "a", size=20)
        out_of_page(ax, 1.12 * np.cos(np.radians(60)), 1.12 * np.sin(np.radians(60)), 0.15)
        vec(ax, 1.5, 1.42, "J", size=20, color=TEAL)
        ax.plot([1.38, 0.72], [1.3, 1.02], color=TEAL, lw=1.0, zorder=5)
    else:
        for r, n in ((0.0, 1), (0.42, 6), (0.84, 11), (1.2, 16)):
            for q in np.linspace(0, 2 * np.pi, n, endpoint=False) + 0.3 * r:
                size = 0.11 if mode == "uniform" else 0.035 + 0.115 * r / 1.2
                if mode == "edge" and r == 0.0:
                    ax.add_patch(Circle((0, 0), 0.03, fc=TEAL, ec="none", zorder=4))
                    continue
                out_of_page(ax, r * np.cos(q), r * np.sin(q), size)
    save(fig, name)


def wire_ring():
    cross_section("L27-wire-ring.svg", "ring")


def wire_uniform():
    cross_section("L27-wire-uniform.svg", "uniform")


def wire_edge():
    cross_section("L27-wire-edge.svg", "edge")


# ---------------------------------------------------------------------------
def drift_path(seed=7, start=(7.4, 0.05), stop=1.0, clip=1.15):
    rng = np.random.default_rng(seed)
    p = np.array(start); acc = np.array([-1.3, 0.0])
    pts = [p.copy()]; hits = []
    for _ in range(30):
        ang = rng.uniform(0, 2 * np.pi)
        v0 = 0.9 * np.array([np.cos(ang), np.sin(ang)])
        T = rng.uniform(0.55, 0.85)
        for t in np.linspace(0, T, 12)[1:]:
            q = p + v0 * t + 0.5 * acc * t * t
            q[1] = np.clip(q[1], -clip, clip)
            pts.append(q)
        p = pts[-1].copy(); hits.append(p.copy())
        if p[0] < stop:
            break
    return np.array(pts), hits


def drift():
    """A free electron in a lattice: it accelerates opposite E (teal),
    collides with an ion, and starts again. The path zigzags, with a net
    drift u (purple) opposite E."""
    fig, ax = frame((7.0, 3.3), (-0.3, 8.3), (-2.2, 1.95))
    for xi in np.arange(0.3, 8.0, 0.9):
        for yi in np.arange(-1.2, 1.3, 0.8):
            ax.add_patch(Circle((xi, yi), 0.12, fc=FADE, ec="none"))
    pts, hits = drift_path()
    ax.plot(pts[:, 0], pts[:, 1], color=NAVY, lw=1.6)
    for hpt in hits[:-1]:
        ax.plot(*hpt, "o", ms=4, color=NAVY)
    ax.plot(*pts[0], "o", ms=9, color=NAVY)
    ax.text(pts[0, 0] + 0.5, pts[0, 1] - 0.03, "e⁻", fontsize=17, color=NAVY, ha="center", va="center")
    arrow(ax, (0.6, 1.68), (2.6, 1.68), color=TEAL, lw=2.8, ms=20)
    vec(ax, 3.0, 1.68, "E", size=21, color=TEAL)
    arrow(ax, (7.4, -1.62), (1.2, -1.62), color=PURPLE, lw=2.8, ms=20)
    vec(ax, 4.3, -2.0, "u", size=21, color=PURPLE)
    save(fig, "L27-drift.svg")


# ---------------------------------------------------------------------------
MATERIALS = [            # S/m, the Spring 2025 table; seawater at the course value (L2)
    ("copper", 5.8e7),
    ("gold", 4.4e7),
    ("aluminum", 3.7e7),
    ("iron", 1.0e7),
    ("carbon", 1.3e5),
    ("seawater", 4.0),
    ("tap water", 1.0e-2),
    ("distilled water", 6.0e-6),
    ("dry soil", 1.0e-4),
    ("silicon", 4.4e-4),
]

SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def sci(v):
    """5.8e7 as '5.8 × 10⁷', in plain Unicode."""
    m, e = f"{v:.1e}".split("e")
    e = int(e)
    return m if e == 0 else f"{m} × 10{str(e).translate(SUP)}"


def conductivity():
    """Conductivity on a log axis. The good-conductor threshold is purple,
    as in the step that states it."""
    rows = sorted(MATERIALS, key=lambda r: r[1])
    fig, ax = plt.subplots(figsize=(7.4, 5.6))
    y = np.arange(len(rows))
    vals = np.array([r[1] for r in rows])
    good = vals > 1e5
    ax.barh(y, np.log10(vals) + 12, left=-12, height=0.6,
            color=[NAVY if g else "#8fb0cf" for g in good])
    for yi, (name, v) in zip(y, rows):
        ax.text(-12.4, yi, name, ha="right", va="center", fontsize=15)
        ax.text(np.log10(v) + 0.3, yi, sci(v), ha="left", va="center", fontsize=14, color=GRAY)
    ax.plot([5, 5], [-1.05, len(rows) - 0.55], color=PURPLE, lw=2.2, ls="--")
    ax.text(5.0, len(rows) - 0.25, "good conductor", color=PURPLE, fontsize=15, fontweight="bold",
            ha="center", va="center")
    ax.plot([-10, -10], [-1.05, len(rows) - 0.55], color=GRAY, lw=1.6, ls="--")
    ax.text(-10.0, len(rows) - 0.25, "good insulator", color=GRAY, fontsize=15,
            ha="left", va="center")
    xr = np.log10(2.5e-6)                      # RG-58 dielectric at 100 MHz (L27, L5)
    ax.plot(xr, -0.68, marker="^", ms=10, color=GRAY, clip_on=False)
    ax.text(xr + 0.4, -0.68, "RG-58 dielectric, 100 MHz", color=GRAY, fontsize=13,
            ha="left", va="center")
    ax.set_xlim(-12, 13.5)
    ax.set_ylim(-1.05, len(rows) + 0.1)
    ax.set_xticks(range(-12, 9, 4))
    ax.set_xticklabels([f"10{s}" for s in ("⁻¹²", "⁻⁸", "⁻⁴", "⁰", "⁴", "⁸")])
    ax.set_xlabel("conductivity σ (S/m)", color=GRAY, fontsize=15)
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(FADE)
    ax.tick_params(colors=GRAY, labelsize=14)
    save(fig, "L27-conductivity.svg")


# ---------------------------------------------------------------------------
def carriers(name, n_e, n_h, seed):
    """A block of material with its free carriers: electrons are navy dots
    and holes are red rings, the usual colors for the sign of a charge."""
    fig, ax = frame((4.4, 3.2), (-0.15, 6.15), (-0.15, 4.35))
    ax.add_patch(Rectangle((0, 0), 6, 4.2, fc="#f2f7fb", ec=INK, lw=1.2))
    for xi in np.arange(0.5, 6.0, 1.0):
        for yi in np.arange(0.6, 4.2, 1.0):
            ax.add_patch(Circle((xi, yi), 0.17, fc=FADE, ec="none"))
    rng = np.random.default_rng(seed)
    if n_e >= 24:                                # a metal: one electron beside each ion
        for xi in np.arange(0.5, 6.0, 1.0):
            for yi in np.arange(0.6, 4.2, 1.0):
                dx, dy = rng.uniform(-0.17, 0.17, 2)
                ax.add_patch(Circle((xi + (0.45 if xi < 5 else -0.45) + dx, yi + 0.42 + dy), 0.085,
                                    fc=NAVY, ec="none", zorder=4))
    else:
        spots = [(1.0, 3.1), (4.0, 1.1), (2.0, 1.1), (5.0, 3.1)]
        for x, y in spots[:n_e]:
            ax.add_patch(Circle((x, y), 0.1, fc=NAVY, ec="none", zorder=4))
        for x, y in spots[n_e:n_e + n_h]:
            ax.add_patch(Circle((x, y), 0.13, fc="white", ec=RED, lw=2.0, zorder=4))
    save(fig, name)


def carriers_copper():
    carriers("L27-carriers-copper.svg", 24, 0, 3)


def carriers_silicon():
    carriers("L27-carriers-silicon.svg", 2, 2, 5)


# ---------------------------------------------------------------------------
def wire():
    """A straight wire: the uniform field and current density (teal) along
    it, and the cross section A (purple) that the current crosses."""
    fig, ax = frame((6.4, 3.3), (-1.35, 7.25), (-1.95, 2.25))
    x0, x1, r, w = 0.5, 5.3, 0.95, 0.32
    ax.add_patch(Rectangle((x0, -r), x1 - x0, 2 * r, fc=METAL, ec="none", alpha=0.6))
    ax.plot([x0, x1], [r, r], color=INK, lw=1.3)
    ax.plot([x0, x1], [-r, -r], color=INK, lw=1.3)
    ax.add_patch(Ellipse((x0, 0), 2 * w, 2 * r, fc="#c9d2dc", ec=INK, lw=1.3))
    ax.add_patch(Ellipse((x1, 0), 2 * w, 2 * r, fc="#dcc6d8", ec=PURPLE, lw=2.4, zorder=4))
    for yy in (-0.5, 0.0, 0.5):
        arrow(ax, (1.15, yy), (4.55, yy), color=TEAL, lw=2.6, ms=18, z=3)
    ax.text(2.85, r + 0.45, "E,  J = σE", fontsize=19, color=TEAL, fontweight="bold",
            ha="center", va="center")
    lab(ax, x1 + 0.1, r + 0.42, "A", size=20, color=PURPLE)
    ax.plot([x1 + w, x1 + 1.0], [0, 0], color=NAVY, lw=1.6)
    ax.plot([x0 - 1.0, x0 - w], [0, 0], color=NAVY, lw=1.6)
    ax.text(x0 - 0.75, 0.42, "+V", fontsize=18, ha="center", va="center")
    ax.text(x1 + 0.8, 0.42, "0", fontsize=18, ha="center", va="center")
    dim(ax, (x0, -r - 0.42), (x1, -r - 0.42))
    lab(ax, (x0 + x1) / 2, -r - 0.75, "ℓ", size=21, color=GRAY)
    ax.text(x0, -r - 0.78, "z = 0", fontsize=14, color=GRAY, ha="center", va="center")
    ax.text(x1, -r - 0.78, "z = ℓ", fontsize=14, color=GRAY, ha="center", va="center")
    save(fig, "L27-wire.svg")


# ---------------------------------------------------------------------------
def skin(name, rf):
    """The cross section of the center conductor. The part that carries the
    current is teal: all of it at DC, a thin layer at the surface at 100 MHz
    (drawn far thicker than the 6.6 µm it is)."""
    fig, ax = frame((3.9, 3.3), (-1.95, 1.95), (-1.65, 1.65))
    a = 1.35
    ax.add_patch(Circle((0, 0), a, fc=METAL, ec=INK, lw=1.4, alpha=0.9))
    if rf:
        ax.add_patch(Wedge((0, 0), a, 0, 360, width=0.14, fc=TEAL, ec="none", zorder=3))
        ax.add_patch(Circle((0, 0), a, fc="none", ec=INK, lw=1.4, zorder=4))
        ax.plot([a - 0.07, a + 0.3], [0.0, 0.0], color=TEAL, lw=1.2, zorder=5)
        lab(ax, a + 0.45, 0.0, "δ", size=22, color=TEAL)
    else:
        ax.add_patch(Circle((0, 0), a, fc=TEAL, ec="none", alpha=0.55, zorder=3))
        ax.add_patch(Circle((0, 0), a, fc="none", ec=INK, lw=1.4, zorder=4))
    q = np.radians(215)
    col = INK
    ax.plot([0, a * np.cos(q)], [0, a * np.sin(q)], color=col, lw=1.5, zorder=5)
    lab(ax, 0.5 * a * np.cos(q) + 0.2, 0.5 * a * np.sin(q) - 0.2, "a", size=21, color=col)
    save(fig, name)


def skin_dc():
    skin("L27-skin-dc.svg", False)


def skin_rf():
    skin("L27-skin-rf.svg", True)


# ---------------------------------------------------------------------------
def coax_shell(ax, a, b, t):
    ax.add_patch(Circle((0, 0), b + t, fc=METAL, ec=INK, lw=1.2))
    ax.add_patch(Circle((0, 0), b, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), a, fc=METAL, ec=INK, lw=1.2))


def radial(ax, a, b, angles, lw=2.4, ms=17, alpha=1.0):
    for q in np.radians(angles):
        u = np.array([np.cos(q), np.sin(q)])
        arrow(ax, (a + 0.16) * u, (b - 0.16) * u, color=TEAL, lw=lw, ms=ms, alpha=alpha, z=6)


def coax_leak():
    """The leakage current density (teal) flows radially through the
    dielectric and crosses a cylinder of radius ρ (purple, dashed)."""
    a, b, t = 0.6, 1.75, 0.24
    fig, ax = frame((4.8, 4.8), (-2.2, 2.2), (-2.2, 2.2))
    coax_shell(ax, a, b, t)
    rg = 1.2
    ax.add_patch(Circle((0, 0), rg, fc="none", ec=PURPLE, lw=2.8, ls=(0, (4, 2.2)), zorder=5))
    radial(ax, a, b, [95, 155, 215, 275, 335])
    q = np.radians(35)
    ax.plot([0, rg * np.cos(q)], [0, rg * np.sin(q)], color=PURPLE, lw=1.6, zorder=6)
    lab(ax, 0.98 * np.cos(q) - 0.2, 0.98 * np.sin(q) + 0.2, "ρ", size=20, color=PURPLE)
    vec(ax, -1.0, 1.02, "J", color=TEAL, size=19)
    ax.plot([0, 0], [0, -a], color=INK, lw=1.2, zorder=6)
    lab(ax, 0.17, -0.3, "a", size=17)
    q = np.radians(195)
    ax.plot([0, b * np.cos(q)], [0, b * np.sin(q)], color=INK, lw=1.2, zorder=4)
    lab(ax, 0.83 * b * np.cos(q), 0.83 * b * np.sin(q) + 0.2, "b", size=17)
    lab(ax, 0.72, -1.3, "σ, ε", size=18)
    ax.text(-0.22, 0.22, "V", fontsize=16, fontstyle="italic", ha="center", va="center", zorder=7)
    ax.text(0.0, b + t / 2 - 0.01, "0", fontsize=13, ha="center", va="center", zorder=7)
    save(fig, "L27-coax-leak.svg")


def coax_panel(name, leak):
    """One geometry, two results. With charge on the conductors the field
    (teal) gives C′; with a conducting dielectric the current density (teal)
    gives G′."""
    a, b, t = 0.6, 1.75, 0.22
    fig, ax = frame((3.6, 3.6), (-2.05, 2.05), (-2.05, 2.05))
    coax_shell(ax, a, b, t)
    radial(ax, a + (0.0 if leak else 0.12), b - (0.0 if leak else 0.12),
           np.arange(22.5, 360, 45), lw=2.4, ms=17)
    if leak:
        vec(ax, 0.0, 1.22, "J", color=TEAL, size=21)
        lab(ax, 0.0, -1.2, "σ", size=22)
    else:
        for q in np.radians(np.arange(0, 360, 45)):
            ax.text((a + 0.13) * np.cos(q), (a + 0.13) * np.sin(q) - 0.01, "+", color=RED, fontsize=13,
                    fontweight="bold", ha="center", va="center", zorder=7)
        for q in np.radians(np.arange(0, 360, 30)):
            ax.text((b - 0.12) * np.cos(q), (b - 0.12) * np.sin(q), "−", color=NAVY, fontsize=13,
                    fontweight="bold", ha="center", va="center", zorder=7)
        vec(ax, 0.0, 1.16, "E", color=TEAL, size=21)
        lab(ax, 0.0, -1.16, "ε", size=22)
    save(fig, name)


def coax_c():
    coax_panel("L27-coax-c.svg", False)


def coax_g():
    coax_panel("L27-coax-g.svg", True)


# ---------------------------------------------------------------------------
def electrode():
    """The example problem: a hemispherical electrode flush with the ground.
    The soil below is left empty, for the current lines the solution draws."""
    fig, ax = frame((7.6, 3.5), (-4.6, 4.6), (-2.95, 1.3))
    ax.add_patch(Rectangle((-4.6, -2.95), 9.2, 2.95, fc=SOIL, ec="none"))
    ax.plot([-4.6, 4.6], [0, 0], color=INK, lw=1.4)
    a = 1.0
    ax.add_patch(Wedge((0, 0), a, 180, 360, fc=METAL, ec=INK, lw=1.4, zorder=3))
    ax.plot([0, 0], [0, 1.2], color=NAVY, lw=1.8, zorder=4)
    arrow(ax, (0, 1.2), (0, 0.42), color=NAVY, lw=1.8, ms=20, z=4)
    lab(ax, 0.3, 0.85, "I", size=20, color=NAVY)
    q = np.radians(-40)
    ax.plot([0, a * np.cos(q)], [0, a * np.sin(q)], color=INK, lw=1.3, zorder=5)
    lab(ax, 0.42 * np.cos(q) - 0.02, 0.42 * np.sin(q) - 0.26, "a", size=19)
    ax.text(-4.3, 0.42, "air", fontsize=17, color=GRAY, ha="left", va="center")
    ax.text(-4.3, -0.48, "soil", fontsize=17, color=GRAY, ha="left", va="center")
    lab(ax, -3.3, -0.5, "σ", size=19, color=GRAY)
    save(fig, "L27-electrode.svg")


FIGS = [static_steady, charge_tube, flux, wire_ring, wire_uniform, wire_edge, drift, conductivity,
        carriers_copper, carriers_silicon, wire, skin_dc, skin_rf, coax_leak, coax_c, coax_g,
        electrode]

if __name__ == "__main__":
    for f in FIGS:
        f()
