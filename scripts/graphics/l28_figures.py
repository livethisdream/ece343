#!/usr/bin/env python3
"""L28 figures: the Biot-Savart law and Gauss's law for magnetism.

    L28-force.svg           F = q v x B on a positive charge moving through B
                            into the page, and the circle it follows
    L28-source-charge.svg   a charge element dQ and its field E
    L28-source-current.svg  a current element I dl and its field H
    L28-biot-savart.svg     a current element I dl, the vector R to the field
                            point, and the field dH it makes there
    L28-el-filament.svg     the current element of a filament, I dl
    L28-el-sheet.svg        the current element of a sheet, Js ds
    L28-el-volume.svg       the current element of a volume, J dv
    L28-finite-wire.svg     a finite straight wire, one element and its mirror
                            image, R, and the field on the bisecting plane
    L28-long-wire.svg       the field of a long wire: circles around it
    L28-loop.svg            a circular loop, one element and the element
                            opposite it, R, and their fields on the axis
    L28-loop-far.svg        the loop's field on its axis against the dipole
                            form it approaches
    L28-square-loop.svg     a square loop, one side as a finite wire (L = s,
                            rho = s/2), the corner distance, the inscribed circle
    L28-detour.svg          the example problem: a wire with a half-circle detour
    L28-field-lines.svg     field lines of an electric dipole beside the field
                            lines of a current loop, both in cross section
    L28-gauss-closed.svg    closed field lines crossing a closed surface
    L28-gauss-caps.svg      a curve C with a flat cap and a domed cap crossed
                            by the same lines

Module 3's colors: the field (H, B, and E where it appears) is teal, and the
other thing a frame points at (the current element, the vector R, a path or
a surface) is purple. The current itself is navy. Red and blue mark only the
sign of a charge. Most figures sit beside a step column, so each is drawn on
a small canvas with large type and room to write on.

Labels are plain Unicode (see CLAUDE.md); vectors are bold and upright,
scalars italic. The lesson text does the explaining.

The field lines are contours of each field's flux function, so every line
carries the same flux and the spacing shows the strength. For the charges,
psi = sum q_i cos(theta_i); for the loop, psi = rho A_phi, with A_phi from a
direct numerical integral around the loop.

    python3 scripts/graphics/l28_figures.py   ->   book/extras/viz/img/L28-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import (lab, vec, arrow, charge, point, save,  # noqa: E402
                         NAVY, GRAY, INK, PURPLE, TEAL, AXIS, FADE)
from l19_figures import P, axes3d, frame, style  # noqa: E402

FILL = "#e3edf6"      # a conductor's body
PFILL = "#ecd9e8"     # a purple surface, filled


def into(ax, x, y, r=0.17, color=TEAL, lw=1.8):
    """A vector pointing into the page: a circle with a cross."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=lw, zorder=6))
    d = r * 0.62
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=lw, zorder=7)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=lw, zorder=7)


def outof(ax, x, y, r=0.17, color=TEAL, lw=1.8):
    """A vector pointing out of the page: a circle with a dot."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=lw, zorder=6))
    ax.add_patch(Circle((x, y), r * 0.28, fc=color, ec="none", zorder=7))


def ring(ax, r, cy=0.0, k=0.3, color=TEAL, lw=2.0, heads=(-90.0,), cx=0.0, ms=15, back=True, front=True):
    """A circle of radius r around a vertical axis, seen from above its edge.
    The field runs counterclockwise seen from above, so the near side (the
    lower half) runs left to right."""
    if back:
        t = np.linspace(0, np.pi, 90)
        ax.plot(cx + r * np.cos(t), cy + k * r * np.sin(t), color=color, lw=lw, zorder=2)
    if front:
        t = np.linspace(np.pi, 2 * np.pi, 90)
        ax.plot(cx + r * np.cos(t), cy + k * r * np.sin(t), color=color, lw=lw, zorder=5)
        for deg in heads:
            a = np.radians(deg)
            p = np.array([cx + r * np.cos(a), cy + k * r * np.sin(a)])
            d = np.array([-r * np.sin(a), k * r * np.cos(a)]); d = d / np.hypot(*d)
            arrow(ax, p - 0.12 * d, p + 0.12 * d, color=color, lw=lw, ms=ms, z=5)


# ---------------------------------------------------------------------------
def force():
    """F = q v x B: a positive charge moving right through B into the page."""
    fig, ax = plt.subplots(figsize=(5.6, 4.6))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2.5, 2.1)
    for x in np.arange(-2.4, 2.5, 0.8):
        for y in np.arange(-2.0, 1.7, 0.8):
            if (x > 1.9 and y > 1.3) or (1.2 < x < 1.9 and y < -1.9) or (abs(x) < 0.1 and -1.5 < y < -1.0):
                continue                      # room for the B and v labels and for F
            into(ax, x, y, r=0.1, color="#6fa9b4", lw=1.3)
    vec(ax, 2.4, 1.6, "B", size=18, color=TEAL)
    rc = 1.4
    th = np.linspace(0, 2 * np.pi, 200)
    ax.plot(rc * np.cos(th), rc * np.sin(th) - 0.2, color=GRAY, lw=1.3, ls="--")
    q = np.array([0, -0.2 - rc])
    arrow(ax, q, q + np.array([1.3, 0]), color=PURPLE, lw=2.6, ms=18)
    vec(ax, 1.6, -2.0, "v", size=18, color=PURPLE)
    arrow(ax, q, q + np.array([0, 1.1]), color=NAVY, lw=2.6, ms=18)
    vec(ax, q[0] - 0.17, q[1] + 0.85, "F", size=18, color=NAVY, ha="right")
    charge(ax, *q, +1, r=0.18)
    lab(ax, q[0] - 0.32, q[1] - 0.3, "q", size=16, color=INK, ha="right")
    save(fig, "L28-force.svg")


# ---------------------------------------------------------------------------
def source_charge():
    """The source of electrostatics: a charge, with its field pointing away."""
    fig, ax = plt.subplots(figsize=(4.6, 3.3))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-1.65, 1.65)
    for a in np.radians(np.arange(0, 360, 60)):
        u = np.array([np.cos(a), np.sin(a)])
        arrow(ax, 0.34 * u, 1.35 * u, color=TEAL, lw=2.0, ms=15)
    charge(ax, 0, 0, +1, r=0.2)
    lab(ax, -0.78, -0.45, "dQ", size=16, color=INK)
    vec(ax, 1.55, 0.32, "E", size=18, color=TEAL, ha="left")
    save(fig, "L28-source-charge.svg")


def source_current():
    """The source of magnetostatics: a current element, with its field
    circling it."""
    fig, ax = plt.subplots(figsize=(4.6, 3.3))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-1.65, 1.65)
    ax.plot([0, 0], [-1.5, 1.5], color=AXIS, lw=1.0, ls=":", zorder=1)
    for r in (0.8, 1.5):
        ring(ax, r, cy=0.0, k=0.32, heads=(-90,), front=False)
    ax.plot([0, 0], [-0.55, 0.35], color=PURPLE, lw=5.5, solid_capstyle="butt", zorder=4)
    arrow(ax, (0, 0.2), (0, 0.78), color=PURPLE, lw=2.4, ms=20, z=4)
    for r in (0.8, 1.5):
        ring(ax, r, cy=0.0, k=0.32, heads=(-55,), back=False)
    vec(ax, 0.18, 1.0, "I dl", size=17, color=PURPLE, ha="left")
    vec(ax, 1.62, 0.3, "H", size=18, color=TEAL, ha="left")
    save(fig, "L28-source-current.svg")


# ---------------------------------------------------------------------------
def biot_savart():
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.5, 4.9); ax.set_ylim(-1.75, 3.0)
    ax.plot([0, 0], [-1.6, 2.9], color=NAVY, lw=3.0, solid_capstyle="round", zorder=2, alpha=0.55)
    arrow(ax, (0, 2.0), (0, 2.75), color=NAVY, lw=2.0, ms=16)
    lab(ax, -0.2, 2.45, "I", size=17, color=NAVY, ha="right")
    # the element
    e0, e1 = np.array([0, -0.2]), np.array([0, 0.55])
    ax.plot(*zip(e0, e1), color=PURPLE, lw=6.5, solid_capstyle="butt", zorder=4)
    arrow(ax, e1 - np.array([0, 0.1]), e1 + np.array([0, 0.42]), color=PURPLE, lw=2.4, ms=20, z=4)
    vec(ax, -0.25, 0.2, "I dl", size=18, color=PURPLE, ha="right")
    # R to the field point
    src, obs = np.array([0, 0.2]), np.array([3.6, 1.7])
    unit = (obs - src) / np.linalg.norm(obs - src)
    arrow(ax, src, obs - 0.24 * unit, color=INK, lw=2.0, ms=16)   # head stops at the marker
    vec(ax, 1.95, 0.72, "R", size=18, color=INK, ha="left")
    # angle between dl and R
    ang = np.linspace(np.pi / 2, np.arctan2(obs[1] - src[1], obs[0] - src[0]), 40)
    ax.plot(src[0] + 1.25 * np.cos(ang), src[1] + 1.25 * np.sin(ang), color=INK, lw=1.0)
    lab(ax, 0.78, 1.72, "θ", size=17, color=INK)
    into(ax, *obs, r=0.22, lw=2.2)
    vec(ax, obs[0] + 0.36, obs[1] + 0.05, "dH", size=18, color=TEAL, ha="left")
    ax.text(obs[0] + 0.1, obs[1] - 0.5, "field point", fontsize=13, color=GRAY, ha="center", va="center")
    save(fig, "L28-biot-savart.svg")


# ---------------------------------------------------------------------------
def el_filament():
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-1.5, 1.5)
    t = np.linspace(-2.0, 2.0, 200)
    y = 0.55 * np.sin(1.1 * t) - 0.2
    ax.plot(t, y, color=NAVY, lw=3.0, alpha=0.55, solid_capstyle="round")
    i0, i1 = 96, 118
    ax.plot(t[i0:i1], y[i0:i1], color=PURPLE, lw=6.5, solid_capstyle="butt", zorder=4)
    d = np.array([t[i1] - t[i1 - 1], y[i1] - y[i1 - 1]]); d = d / np.hypot(*d)
    p = np.array([t[i1 - 1], y[i1 - 1]])
    arrow(ax, p - 0.05 * d, p + 0.45 * d, color=PURPLE, lw=2.4, ms=20, z=4)
    vec(ax, 0.2, 0.75, "I dl", size=18, color=PURPLE)
    save(fig, "L28-el-filament.svg")


def el_sheet():
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-1.5, 1.5)
    sk = 0.55

    def Q(u, v):                       # u along the flow, v across it
        return np.array([u + sk * v, 0.75 * v])

    ax.add_patch(Polygon([Q(-1.8, -1), Q(1.5, -1), Q(1.5, 1), Q(-1.8, 1)], closed=True,
                         fc=FILL, ec=NAVY, lw=1.6, alpha=0.9, zorder=1))
    for v in (-0.6, 0.6):
        arrow(ax, Q(-1.5, v), Q(-0.7, v), color=NAVY, lw=1.4, ms=12, alpha=0.55)
        arrow(ax, Q(0.5, v), Q(1.3, v), color=NAVY, lw=1.4, ms=12, alpha=0.55)
    ax.add_patch(Polygon([Q(-0.45, -0.3), Q(0.1, -0.3), Q(0.1, 0.3), Q(-0.45, 0.3)], closed=True,
                         fc=PFILL, ec=PURPLE, lw=2.0, zorder=3))
    arrow(ax, Q(-0.17, 0), Q(0.75, 0), color=PURPLE, lw=2.4, ms=20, z=4)
    vec(ax, -0.2, 1.2, "J", "s", size=18, color=PURPLE, ha="right")
    lab(ax, 0.02, 1.2, "ds", size=18, color=PURPLE, ha="left")
    save(fig, "L28-el-sheet.svg")


def el_volume():
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-1.5, 1.5)
    # a thick conductor: a cylinder lying along the flow
    L, r, k = 1.55, 0.95, 0.38
    t = np.linspace(0, 2 * np.pi, 120)
    body = [(-L + k * r * np.cos(a), r * np.sin(a)) for a in np.linspace(np.pi / 2, 3 * np.pi / 2, 60)]
    body += [(L + k * r * np.cos(a), r * np.sin(a)) for a in np.linspace(-np.pi / 2, np.pi / 2, 60)]
    ax.add_patch(Polygon(body, closed=True, fc=FILL, ec=NAVY, lw=1.6, alpha=0.9, zorder=1))
    ax.plot(L + k * r * np.cos(t), r * np.sin(t), color=NAVY, lw=1.6, zorder=2)
    for y in (-0.55, 0.55):
        arrow(ax, (-1.5, y), (-0.8, y), color=NAVY, lw=1.4, ms=12, alpha=0.55)
        arrow(ax, (0.3, y), (1.0, y), color=NAVY, lw=1.4, ms=12, alpha=0.55)
    # the element: a small box
    s, o = 0.42, np.array([0.14, 0.11])
    c = np.array([-0.55, -0.2])
    f = [c, c + (s, 0), c + (s, s), c + (0, s)]
    ax.add_patch(Polygon(f, closed=True, fc=PFILL, ec=PURPLE, lw=1.8, zorder=3))
    ax.add_patch(Polygon([f[3], f[2], f[2] + o, f[3] + o], closed=True, fc=PFILL, ec=PURPLE, lw=1.8, zorder=3))
    ax.add_patch(Polygon([f[1], f[1] + o, f[2] + o, f[2]], closed=True, fc=PFILL, ec=PURPLE, lw=1.8, zorder=3))
    arrow(ax, c + (s / 2, s / 2), c + (s / 2 + 0.95, s / 2), color=PURPLE, lw=2.4, ms=20, z=4)
    vec(ax, -0.1, 1.25, "J", size=18, color=PURPLE, ha="right")
    lab(ax, 0.02, 1.25, "dv", size=18, color=PURPLE, ha="left")
    save(fig, "L28-el-volume.svg")


# ---------------------------------------------------------------------------
def finite_wire():
    fig, ax = plt.subplots(figsize=(5.8, 5.6))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.7, 4.1); ax.set_ylim(-2.9, 2.9)
    Lh = 2.2
    arrow(ax, (0, -2.75), (0, 2.85), color=AXIS, lw=1.2, ms=12, z=1)
    lab(ax, 0.14, 2.85, "z", size=15, color=GRAY, ha="left", va="top")
    ax.plot([0, 3.9], [0, 0], color=AXIS, lw=1.0, ls=":")
    ax.plot([0, 0], [-Lh, Lh], color=NAVY, lw=4.0, solid_capstyle="butt", zorder=3, alpha=0.55)
    lab(ax, -1.25, 0.0, "I", size=17, color=NAVY, ha="right")
    arrow(ax, (-1.05, -0.4), (-1.05, 0.4), color=NAVY, lw=2.0, ms=16)
    lab(ax, -0.2, Lh, "L/2", size=15, color=GRAY, ha="right")
    lab(ax, -0.2, -Lh, "−L/2", size=15, color=GRAY, ha="right")
    zp, rho = 1.2, 3.0
    obs = np.array([rho, 0])
    for z, ls, w, al in ((zp, "-", 2.4, 1.0), (-zp, "--", 1.4, 0.75)):
        ax.plot([0, 0], [z - 0.2, z + 0.2], color=NAVY, lw=7, solid_capstyle="butt", zorder=4, alpha=al)
        u = (obs - np.array([0, z])) / np.hypot(rho, z)
        arrow(ax, (0, z), obs - 0.27 * u, color=PURPLE, lw=w, ls=ls, alpha=al)
    arrow(ax, (0, zp + 0.1), (0, zp + 0.62), color=NAVY, lw=2.4, ms=20, z=5)
    vec(ax, 0.2, zp + 0.48, "dl", size=17, color=NAVY, ha="left")
    lab(ax, -0.22, zp, "z′", size=16, color=INK, ha="right")
    lab(ax, -0.22, -zp, "−z′", size=16, color=INK, ha="right")
    vec(ax, 1.6, 0.92, "R", size=18, color=PURPLE, ha="left")
    into(ax, *obs, r=0.23, lw=2.2)
    vec(ax, rho + 0.36, 0.0, "dH", size=18, color=TEAL, ha="left")
    # rho as a dimension, below the axis
    y = -2.35
    arrow(ax, (0.05, y), (rho, y), color=INK, lw=1.2, ms=12)
    arrow(ax, (rho - 0.05, y), (0, y), color=INK, lw=1.2, ms=12)
    ax.plot([rho, rho], [y - 0.12, -0.3], color=INK, lw=0.8, ls=":")
    lab(ax, rho / 2, y - 0.3, "ρ", size=17, color=INK)
    save(fig, "L28-finite-wire.svg")


# ---------------------------------------------------------------------------
def long_wire():
    """The field of a long wire: circles around it, counterclockwise seen
    from the end the current flows toward."""
    fig, ax = plt.subplots(figsize=(6.0, 4.4))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.9, 2.9); ax.set_ylim(-2.1, 2.15)
    k = 0.3
    radii = (0.75, 1.5, 2.4)
    for r in radii:
        ring(ax, r, k=k, front=False)
    ax.plot([0, 0], [-2.0, 1.75], color=NAVY, lw=4.0, solid_capstyle="butt", zorder=3, alpha=0.55)
    arrow(ax, (0, 1.5), (0, 2.1), color=NAVY, lw=2.2, ms=18, z=3)
    lab(ax, -0.22, 1.8, "I", size=17, color=NAVY, ha="right")
    for r in radii:
        ring(ax, r, k=k, back=False, heads=(-62,))
    a = np.radians(-25)
    tip = np.array([radii[2] * np.cos(a), k * radii[2] * np.sin(a)])
    arrow(ax, (0, 0), tip, color=INK, lw=1.3, ms=12, z=6)
    lab(ax, 1.9, 0.02, "ρ", size=17, color=INK)
    vec(ax, 2.5, -0.55, "H", size=18, color=TEAL, ha="left")
    save(fig, "L28-long-wire.svg")


# ---------------------------------------------------------------------------
def loop():
    fig, ax = frame((6.0, 5.5), (-2.3, 3.0), (-1.5, 3.9))
    axes3d(ax, L=2.4, zmax=3.75)
    a, h = 1.6, 2.2
    ph = np.linspace(0, 2 * np.pi, 300)
    pts = np.array([P(a * np.cos(t), a * np.sin(t), 0) for t in ph])
    ax.plot(pts[:, 0], pts[:, 1], color=NAVY, lw=3.4, alpha=0.55)
    # current direction: counterclockwise seen from +z
    t0 = -0.25 * np.pi
    arrow(ax, P(a * np.cos(t0), a * np.sin(t0), 0), P(a * np.cos(t0 + 0.25), a * np.sin(t0 + 0.25), 0),
          color=NAVY, lw=2.0, ms=18)
    lab(ax, *(P(a * np.cos(t0), a * np.sin(t0), 0) + np.array([0.42, 0.02])), "I", size=17, color=NAVY, ha="left")
    Pz = P(0, 0, h)
    f1, f2 = 0.45 * np.pi, 0.45 * np.pi + np.pi
    for f, w, ls, alpha in ((f1, 2.4, "-", 1.0), (f2, 1.4, "--", 0.7)):
        e = P(a * np.cos(f), a * np.sin(f), 0)
        tip = P(a * np.cos(f) - 0.55 * np.sin(f), a * np.sin(f) + 0.55 * np.cos(f), 0)
        arrow(ax, e, tip, color=NAVY, lw=2.6 if alpha == 1 else 1.6, ms=18 if alpha == 1 else 13, alpha=alpha, z=4)
        arrow(ax, e, Pz, color=PURPLE, lw=w, ls=ls, alpha=alpha)
    e1 = P(a * np.cos(f1), a * np.sin(f1), 0)
    vec(ax, *(e1 + np.array([0.2, -0.3])), "dl", size=17, color=NAVY, ha="left")
    vec(ax, *(0.5 * (e1 + Pz) + np.array([0.3, 0.0])), "R", size=18, color=PURPLE, ha="left")
    ax.plot(*zip(P(0, 0, 0), e1), color=INK, lw=1.0)
    lab(ax, *(0.5 * (P(0, 0, 0) + e1) + np.array([-0.05, 0.19])), "a", size=16, color=INK)
    point(ax, *Pz)
    lab(ax, -0.17, h / 2 + 0.2, "z", size=16, color=INK, ha="right")
    # dH from each element: perpendicular to R and to dl, in the plane of R and z-hat
    s = 0.95
    for f, w, ls, alpha in ((f1, 2.4, "-", 1.0), (f2, 1.4, "--", 0.7)):
        src = np.array([a * np.cos(f), a * np.sin(f), 0])
        R = np.array([0, 0, h]) - src
        dl = np.array([-np.sin(f), np.cos(f), 0])
        d = np.cross(dl, R); d = s * d / np.linalg.norm(d)
        arrow(ax, Pz, Pz + P(*d), color=TEAL, lw=w, ls=ls, alpha=alpha)
        if f == f1:
            vec(ax, *(Pz + P(*d) + np.array([-0.12, 0.2])), "dH", size=18, color=TEAL, ha="right")
    save(fig, "L28-loop.svg")


def loop_far():
    """Wide, for a figure-first frame: the loop's field on its axis (teal)
    against the dipole form it approaches far away (purple)."""
    fig, ax = plt.subplots(figsize=(12.4, 2.7))
    u = np.linspace(0, 5, 500)                         # z / a
    up = u[u > 0.93]
    ax.plot(up, up ** -3.0, color=PURPLE, lw=2.2, ls="--")
    ax.plot(u, (1 + u ** 2) ** -1.5, color=TEAL, lw=3.2)
    ax.set_xlim(0, 5); ax.set_ylim(0, 1.25)
    ax.set_xticks([0, 1, 2, 3, 4, 5]); ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel("height above the loop, z/a", color=GRAY, fontsize=18)
    ax.set_ylabel("field ÷ center field", color=GRAY, fontsize=18)
    style(ax)
    ax.text(0.5, 0.5, "loop", color=TEAL, fontsize=19, ha="right", va="center")
    ax.text(1.32, 0.72, "magnetic dipole with the same moment", color=PURPLE, fontsize=19, ha="left", va="center")
    save(fig, "L28-loop-far.svg")


# ---------------------------------------------------------------------------
def square_loop():
    """A square loop: one side picked out as a finite wire with L = s and
    rho = s/2, the corner distance, and the inscribed circle."""
    fig, ax = plt.subplots(figsize=(5.2, 5.0))
    ax.set_aspect("equal"); ax.axis("off")
    h = 1.6
    ax.set_xlim(-2.3, 2.5); ax.set_ylim(-2.4, 2.2)
    sq = np.array([[h, h], [-h, h], [-h, -h], [h, -h]])
    ax.plot(sq[:, 0], sq[:, 1], color=NAVY, lw=3.0, alpha=0.5, solid_capstyle="round")
    ax.plot([h, h], [-h, h], color=PURPLE, lw=4.6, solid_capstyle="round", zorder=3)
    arrow(ax, (h, -0.35), (h, 0.4), color=PURPLE, lw=2.0, ms=20)
    lab(ax, h + 0.22, 0.0, "I", size=17, color=PURPLE, ha="left")
    for (x0, y0, x1, y1) in ((0.35, h, -0.35, h), (-h, 0.35, -h, -0.35), (-0.35, -h, 0.35, -h)):
        arrow(ax, (x0, y0), (x1, y1), color=NAVY, lw=1.6, ms=14, alpha=0.6)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(h * np.cos(t), h * np.sin(t), color=GRAY, lw=1.2, ls="--")
    outof(ax, 0, 0, r=0.2, lw=2.2)
    vec(ax, -0.3, 0.36, "H", size=18, color=TEAL, ha="right")
    arrow(ax, (0.26, 0), (h - 0.06, 0), color=INK, lw=1.2, ms=12)
    lab(ax, 0.9, -0.27, "s/2", size=16, color=INK)
    ax.plot([0.16, h], [0.16, h], color=INK, lw=1.0, ls=":")
    lab(ax, 0.66, 1.02, "s/√2", size=16, color=INK, ha="right")
    lab(ax, 0, -h - 0.4, "s", size=17, color=INK)
    save(fig, "L28-square-loop.svg")


def detour():
    """The example problem: a long wire on the x axis with a half-circle
    detour of radius a around the origin."""
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-4.2, 4.4); ax.set_ylim(-0.75, 2.4)
    a = 1.5
    arrow(ax, (-4.1, 0), (4.3, 0), color=AXIS, lw=1.2, ms=12, z=1)
    arrow(ax, (0, -0.6), (0, 2.3), color=AXIS, lw=1.2, ms=12, z=1)
    lab(ax, 4.3, -0.3, "x", size=15, color=GRAY, ha="right")
    lab(ax, 0.16, 2.25, "y", size=15, color=GRAY, ha="left")
    t = np.linspace(np.pi, 0, 120)
    xs = np.concatenate([[-3.9, -a], a * np.cos(t), [a, 3.7]])
    ys = np.concatenate([[0, 0], a * np.sin(t), [0, 0]])
    ax.plot(xs, ys, color=NAVY, lw=3.4, solid_capstyle="round", zorder=3)
    arrow(ax, (-3.0, 0), (-2.4, 0), color=NAVY, lw=2.0, ms=18, z=4)
    arrow(ax, (2.5, 0), (3.1, 0), color=NAVY, lw=2.0, ms=18, z=4)
    tm = np.radians(100)
    arrow(ax, (a * np.cos(tm + 0.1), a * np.sin(tm + 0.1)), (a * np.cos(tm - 0.12), a * np.sin(tm - 0.12)),
          color=NAVY, lw=2.0, ms=18, z=4)
    lab(ax, -2.7, 0.38, "I", size=17, color=NAVY)
    point(ax, 0, 0, r=0.08)
    te = np.radians(40)
    ax.plot([0, a * np.cos(te)], [0, a * np.sin(te)], color=INK, lw=1.0)
    lab(ax, 0.48, 0.66, "a", size=16, color=INK)
    lab(ax, -a, -0.36, "−a", size=15, color=GRAY)
    lab(ax, a, -0.36, "a", size=15, color=GRAY)
    save(fig, "L28-detour.svg")


# ---------------------------------------------------------------------------
def a_phi(rho, z, a=1.0, n=720):
    """A_phi of a unit loop of radius a, up to the constant mu0 I a / 4 pi."""
    ph = (np.arange(n) + 0.5) * 2 * np.pi / n
    r = np.sqrt(rho[..., None] ** 2 + a ** 2 + z[..., None] ** 2 - 2 * a * rho[..., None] * np.cos(ph))
    return (np.cos(ph) / r).sum(-1) * 2 * np.pi / n


def field_lines():
    """Wide, for a figure-first frame."""
    fig, (axe, axm) = plt.subplots(1, 2, figsize=(12.4, 4.0))
    fig.subplots_adjust(wspace=0.04)
    xm, zm = 3.7, 2.2
    for ax in (axe, axm):
        ax.set_aspect("equal"); ax.axis("off")
        ax.set_xlim(-xm, xm); ax.set_ylim(-zm - 0.55, zm)
    x = np.linspace(-xm, xm, 371); z = np.linspace(-zm, zm, 221)
    X, Z = np.meshgrid(x, z)

    # electric dipole: +q at z = +0.7, -q at z = -0.7; psi = cos(theta+) - cos(theta-)
    d = 0.7
    rp = np.hypot(X, Z - d); rm = np.hypot(X, Z + d)
    psi = (Z - d) / np.maximum(rp, 1e-9) - (Z + d) / np.maximum(rm, 1e-9)
    axe.contour(X, Z, psi, levels=np.linspace(-1.88, -0.12, 9), colors=TEAL, linewidths=1.3,
                linestyles="solid", alpha=0.8)
    charge(axe, 0, d, +1, r=0.19); charge(axe, 0, -d, -1, r=0.19)
    arrow(axe, (0, 0.2), (0, -0.2), color=TEAL, lw=1.5, ms=14)
    axe.text(0, -zm - 0.3, "electric dipole", fontsize=17, color=GRAY, ha="center", va="center")

    # current loop of radius 1 in the plane z = 0, seen in cross section:
    # out of the page at x = -1, into the page at x = +1, so B points up through the middle
    rho = np.abs(X)
    psi_m = rho * a_phi(rho, Z)
    lv = [0.12, 0.3, 0.55, 0.85, 1.2, 1.65, 2.2, 3.0, 4.0]
    axm.contour(X, Z, psi_m, levels=lv, colors=TEAL, linewidths=1.3, linestyles="solid", alpha=0.8)
    outof(axm, -1, 0, r=0.19, color=NAVY, lw=2.0); into(axm, 1, 0, r=0.19, color=NAVY, lw=2.0)
    arrow(axm, (0, -0.22), (0, 0.22), color=TEAL, lw=1.5, ms=14)
    axm.text(0, -zm - 0.3, "current loop", fontsize=17, color=GRAY, ha="center", va="center")
    save(fig, "L28-field-lines.svg")


# ---------------------------------------------------------------------------
def gauss_closed():
    """Closed field lines crossing a closed surface: each line that enters
    also leaves."""
    fig, ax = plt.subplots(figsize=(5.0, 3.1))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.9, 2.9); ax.set_ylim(-1.75, 1.75)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.fill(1.05 + 0.85 * np.cos(t), 0.8 * np.sin(t), color=PFILL, alpha=0.75, zorder=1)
    for w, h in ((0.65, 1.1), (1.2, 1.38), (1.75, 1.65)):
        ax.plot(w * np.cos(t), h * np.sin(t), color=TEAL, lw=1.7, zorder=2)
        arrow(ax, (w, -0.14), (w, 0.14), color=TEAL, lw=1.7, ms=14)
        arrow(ax, (-w, 0.14), (-w, -0.14), color=TEAL, lw=1.7, ms=14)
    ax.plot(1.05 + 0.85 * np.cos(t), 0.8 * np.sin(t), color=PURPLE, lw=2.4, ls="--", zorder=4)
    lab(ax, 2.05, -0.75, "S", size=18, color=PURPLE, ha="left")
    vec(ax, -2.05, 0.75, "B", size=18, color=TEAL, ha="right")
    save(fig, "L28-gauss-closed.svg")


def gauss_caps():
    """One boundary curve C with a flat cap S1 and a domed cap S2, crossed
    by the same field lines."""
    fig, ax = plt.subplots(figsize=(5.0, 3.1))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.9, 2.9); ax.set_ylim(-1.45, 2.05)
    a, e = 1.5, 0.4
    t = np.linspace(0, 2 * np.pi, 300)
    tt = np.linspace(0, np.pi, 200)
    ax.fill(a * np.cos(t), e * np.sin(t), color=PFILL, alpha=0.9, zorder=1)
    for x in (-0.9, -0.3, 0.3, 0.9):
        arrow(ax, (x, -1.35), (x, 2.0), color=TEAL, lw=1.7, ms=14)
    ax.plot(a * np.cos(tt), 1.25 * np.sin(tt), color=PURPLE, lw=2.2, ls="--", zorder=4)
    ax.plot(a * np.cos(t), e * np.sin(t), color=INK, lw=2.4, zorder=4)
    lab(ax, a + 0.17, -0.12, "C", size=18, color=INK, ha="left")
    lab(ax, -a - 0.15, -0.38, "S₁", size=18, color=PURPLE, ha="right")
    lab(ax, -1.25, 1.2, "S₂", size=18, color=PURPLE, ha="right")
    vec(ax, 1.15, 1.75, "B", size=18, color=TEAL, ha="left")
    save(fig, "L28-gauss-caps.svg")


if __name__ == "__main__":
    force()
    source_charge()
    source_current()
    biot_savart()
    el_filament()
    el_sheet()
    el_volume()
    finite_wire()
    long_wire()
    loop()
    loop_far()
    square_loop()
    detour()
    field_lines()
    gauss_closed()
    gauss_caps()
