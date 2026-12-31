#!/usr/bin/env python3
"""L40 figures: TM incidence, the Brewster angle, and total internal reflection.

    L40-tm-incident.svg  the plane of incidence with the three wave vectors; the
                         incident and transmitted TM fields drawn, the reflected
                         wave faded
    L40-tm-fields.svg    the TM sign convention: all three waves, drawn for
                         positive Γ_TM and τ_TM, with the parts of E_i and E_r
                         along the boundary dashed
    L40-bc-e.svg         the tangential E on each side of the boundary
    L40-bc-h.svg         the tangential H on each side of the boundary
    L40-brewster.svg     a wave at the Brewster angle on acrylic: the reflected
                         and transmitted rays are perpendicular, and only the TE
                         part reflects
    L40-critical.svg     three rays in acrylic meeting air: below, at, and past
                         the critical angle
    L40-tir.svg          the instantaneous TE field when acrylic meets air at
                         50 degrees, past the critical angle, and beside it the
                         field against depth with its envelope e^(−αz)
    L40-ex-front.svg     worked example: a beam in air on the block's front face
    L40-ex-back.svg      worked example: the beam inside, on the far face
    L40-water.svg        the reflected power fraction of each polarization for
                         light in air striking water (n = 1.33), with the
                         Brewster angle marked

Medium 1 is on top, z points down the page, and y points out of it, as in
L39's figures. Module 4's colors (Lesson 33): E is teal and H is purple. Wave
vectors and rays are navy. Where a frame is not about E and H together, purple
marks the one thing the frame points at: the right angle at the Brewster
angle, the critical ray, the envelope of the evanescent field. On the last
plot the TE curve is purple and the TM curve is teal, as in the widget.
Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l40_figures.py   ->   book/extras/viz/img/L40-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle, Circle, Arc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l18_figures import lab, vec, arrow, dim, save  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # H; or the one thing a frame points at
TEAL = "#0b6b7d"      # E
FADE = "#b9c2cc"
FILL1 = "#f2f7fb"
FILL2 = "#d6e5f2"
RULE = "#c7d2e0"

N_ACRYLIC = 1.49
N_WATER = 1.33
ETA0 = 376.73


def regions(ax, xlim, ylim, top="", bot="", size=15, normal=True):
    """Medium 1 above the boundary, medium 2 below, and the dashed normal."""
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.add_patch(Rectangle((xlim[0], 0), xlim[1] - xlim[0], ylim[1], fc=FILL1, ec="none", zorder=0))
    ax.add_patch(Rectangle((xlim[0], ylim[0]), xlim[1] - xlim[0], -ylim[0], fc=FILL2, ec="none", zorder=0))
    ax.plot(xlim, [0, 0], color=INK, lw=1.6, zorder=2)
    if normal:
        ax.plot([0, 0], [ylim[0] + 0.1, ylim[1] - 0.1], color=GRAY, lw=1.0, ls="--", zorder=1)
    if top:
        ax.text(xlim[0] + 0.15, ylim[1] - 0.28, top, fontsize=size, ha="left", va="center", color=INK)
    if bot:
        ax.text(xlim[0] + 0.15, ylim[0] + 0.28, bot, fontsize=size, ha="left", va="center", color=INK)


def outof(ax, x, y, r=0.14, color=PURPLE):
    """Out of the page."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.8, zorder=6))
    ax.add_patch(Circle((x, y), r * 0.32, fc=color, ec="none", zorder=7))


def into(ax, x, y, r=0.14, color=PURPLE):
    """Into the page."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.8, zorder=6))
    d = r * 0.62
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=1.5, zorder=7)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=1.5, zorder=7)


def ray(ax, ang, up, L, color=NAVY, inward=False, lw=2.2, frac=None, ms=17):
    """A ray through the origin at `ang` degrees from the normal. Its travel
    direction on the page is (sin a, −cos a), down and to the right; up=True
    turns it up and to the right. inward=True draws it arriving."""
    a = np.radians(ang)
    d = np.array([np.sin(a), np.cos(a) if up else -np.cos(a)])
    if inward:
        ax.plot([-d[0] * L, 0], [-d[1] * L, 0], color=color, lw=lw, zorder=3, solid_capstyle="round")
        arrow(ax, -d * L, -d * (frac or 0.42) * L, color=color, lw=lw, ms=ms)
    else:
        ax.plot([0, d[0] * L], [0, d[1] * L], color=color, lw=lw, zorder=3, solid_capstyle="round")
        arrow(ax, (0, 0), d * (frac or 0.72) * L, color=color, lw=lw, ms=ms)
    return d


def axes_key(ax, ox, oy, size=14):
    arrow(ax, (ox, oy), (ox + 0.55, oy), color=GRAY, lw=1.3, ms=11)
    arrow(ax, (ox, oy), (ox, oy - 0.55), color=GRAY, lw=1.3, ms=11)
    lab(ax, ox + 0.72, oy, "x", size=size, color=GRAY)
    lab(ax, ox, oy - 0.75, "z", size=size, color=GRAY)
    outof(ax, ox - 0.3, oy + 0.26, r=0.09, color=GRAY)
    lab(ax, ox - 0.56, oy + 0.26, "y", size=size, color=GRAY)


# ---------------------------------------------------------------------------
def tm_scene(name, reflected):
    """The plane of incidence for a TM wave. On the page +x is right and +z is
    down, so a vector a x + b z is drawn as (a, −b). reflected=False fades the
    reflected wave and marks the angle E_i makes with the boundary;
    reflected=True draws all three and dashes the parts of E_i and E_r along
    the boundary."""
    fig, ax = plt.subplots(figsize=(6.0, 5.85))
    regions(ax, (-3.0, 3.0), (-2.85, 3.0), "medium 1:  η₁", "medium 2:  η₂", size=16)
    thi = 50.0
    tht = np.degrees(np.arcsin(np.sin(np.radians(thi)) / N_ACRYLIC))
    ti, tt = np.radians(thi), np.radians(tht)
    L = 3.0
    di = ray(ax, thi, False, L, inward=True, frac=0.3)
    dr = ray(ax, thi, True, L, color=NAVY if reflected else FADE, frac=0.78)
    dt = ray(ax, tht, False, 2.85, frac=0.62)
    # angles from the normal
    ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=90, theta2=90 + thi, color=NAVY, lw=1.3, zorder=3))
    lab(ax, -0.36, 0.98, "θ", "i", size=18, color=NAVY)
    ax.add_patch(Arc((0, 0), 1.7, 1.7, theta1=270, theta2=270 + tht, color=NAVY, lw=1.3, zorder=3))
    lab(ax, 0.3, -1.12, "θ", "t", size=18, color=NAVY)
    if reflected:
        ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=90 - thi, theta2=90, color=NAVY, lw=1.3, zorder=3))
        lab(ax, 0.36, 0.98, "θ", "i", size=18, color=NAVY)
    # wave-vector labels at the ray ends
    vec(ax, -di[0] * L - 0.3, -di[1] * L + 0.02, "k", "i", size=18, color=NAVY)
    vec(ax, dr[0] * L + 0.28, dr[1] * L + 0.02, "k", "r", size=18, color=NAVY if reflected else FADE)
    vec(ax, dt[0] * 2.85 + 0.3, dt[1] * 2.85 + 0.08, "k", "t", size=18, color=NAVY)

    Ei = np.array([np.cos(ti), np.sin(ti)])        # x cos − z sin
    Er = np.array([np.cos(ti), -np.sin(ti)])       # x cos + z sin
    Et = np.array([np.cos(tt), np.sin(tt)])
    Le = 0.95

    def field(p, d, e, mark, sub, eoff, hoff, on=True, hs=-0.55):
        ec, hc = (TEAL, PURPLE) if on else (FADE, FADE)
        h = p + hs * d                              # the H mark sits on the ray, clear of E's tail
        mark(ax, h[0], h[1], color=hc)
        arrow(ax, p, p + Le * e, color=ec, lw=2.8, ms=19, z=8)
        vec(ax, p[0] + Le * e[0] + eoff[0], p[1] + Le * e[1] + eoff[1], "E", sub, size=20, color=ec)
        vec(ax, h[0] + hoff[0], h[1] + hoff[1], "H", sub, size=20, color=hc)

    pi_, pr_, pt_ = -di * 1.95, dr * 2.05, dt * 1.45
    field(pi_, di, Ei, outof, "i", (0.0, 0.26), (-0.42, -0.1), hs=-0.6)
    field(pr_, dr, Er, into, "r", (0.3, -0.12), (-0.2, 0.42), on=reflected)
    field(pt_, dt, Et, outof, "t", (0.33, 0.05), (-0.45, -0.05), hs=0.62)
    if reflected:
        # the part of each field along the boundary points toward +x
        for p in (pi_, pr_):
            arrow(ax, p, p + np.array([Le * np.cos(ti), 0]), color=TEAL, lw=1.8, ls=(0, (3, 2.2)), ms=13, z=7)
    else:
        # E_i is perpendicular to k_i, so it makes the angle θ_i with the boundary
        ax.plot([pi_[0], pi_[0] + 0.9], [pi_[1], pi_[1]], color=GRAY, lw=1.0, ls="--", zorder=5)
        ax.add_patch(Arc(tuple(pi_), 1.1, 1.1, theta1=0, theta2=thi, color=TEAL, lw=1.3, zorder=5))
        lab(ax, pi_[0] + 0.82, pi_[1] + 0.26, "θ", "i", size=17, color=TEAL)
    axes_key(ax, 2.2, -1.75, size=15)
    save(fig, name)


def bc_panel(name, kind):
    """What the boundary condition compares: the parts of each wave's field
    along the boundary, just above and just below z = 0."""
    fig, ax = plt.subplots(figsize=(5.0, 2.9))
    regions(ax, (-2.5, 2.5), (-1.3, 1.6), "medium 1", "medium 2", size=14, normal=False)
    ax.text(2.35, -0.1, "z = 0", fontsize=13, color=GRAY, ha="right", va="top")
    if kind == "e":
        arrow(ax, (-1.9, 0.42), (-0.7, 0.42), color=TEAL, lw=2.8, ms=18)
        lab(ax, -1.75, 0.82, "E₀ cos θ", "i", size=15, color=TEAL, italic=False, ha="left")
        arrow(ax, (0.35, 0.42), (1.05, 0.42), color=TEAL, lw=2.8, ms=18)
        lab(ax, 0.3, 0.82, "Γ E₀ cos θ", "i", size=15, color=TEAL, italic=False, ha="left")
        arrow(ax, (-0.9, -0.42), (0.75, -0.42), color=TEAL, lw=2.8, ms=18)
        lab(ax, -0.85, -0.85, "τ E₀ cos θ", "t", size=15, color=TEAL, italic=False, ha="left")
    else:
        outof(ax, -1.75, 0.45, r=0.17)
        lab(ax, -1.45, 0.45, "E₀ / η", "1", size=15, color=PURPLE, italic=False, ha="left")
        into(ax, 0.35, 0.45, r=0.17)
        lab(ax, 0.65, 0.45, "Γ E₀ / η", "1", size=15, color=PURPLE, italic=False, ha="left")
        outof(ax, -0.75, -0.48, r=0.17)
        lab(ax, -0.45, -0.48, "τ E₀ / η", "2", size=15, color=PURPLE, italic=False, ha="left")
    save(fig, name)


def brewster():
    """Air over acrylic at the Brewster angle. E is teal: a dot for the TE
    part, out of the page, and an arrow in the page for the TM part. The right
    angle between the reflected and transmitted rays is purple."""
    fig, ax = plt.subplots(figsize=(6.6, 5.6))
    regions(ax, (-3.3, 3.3), (-2.7, 2.9), "air,  n₁ = 1", "acrylic,  n₂ = 1.49")
    thB = np.degrees(np.arctan(N_ACRYLIC))
    tht = 90 - thB
    L = 2.9
    di = ray(ax, thB, False, L, inward=True, frac=0.3)
    dr = ray(ax, thB, True, L, frac=0.8)
    dt = ray(ax, tht, False, 2.5, frac=0.86)
    ax.add_patch(Arc((0, 0), 2.0, 2.0, theta1=90, theta2=90 + thB, color=NAVY, lw=1.3))
    lab(ax, -1.42, 1.42, "θ", "B", size=15, color=NAVY, ha="left")
    ax.text(-1.08, 1.42, f"= {thB:.1f}°", fontsize=15, color=NAVY, ha="left", va="center")
    ax.add_patch(Arc((0, 0), 2.2, 2.2, theta1=270, theta2=270 + tht, color=NAVY, lw=1.3))
    lab(ax, -1.52, -1.3, "θ", "t", size=15, color=NAVY, ha="left")
    ax.text(-1.2, -1.3, f"= {tht:.1f}°", fontsize=15, color=NAVY, ha="left", va="center")

    def tm_tick(p, d):
        perp = np.array([-d[1], d[0]])
        arrow(ax, p - 0.3 * perp, p + 0.3 * perp, color=TEAL, lw=2.4, ms=14, z=8)

    outof(ax, *(-di * 2.6), r=0.13, color=TEAL)
    tm_tick(-di * 2.2, di)
    outof(ax, *(dr * 1.75), r=0.13, color=TEAL)
    outof(ax, *(dt * 1.25), r=0.13, color=TEAL)
    tm_tick(dt * 1.75, dt)
    # the right angle between the reflected and transmitted rays
    s = 0.34
    c = (dr + dt) * s
    ax.plot([dr[0] * s, c[0], dt[0] * s], [dr[1] * s, c[1], dt[1] * s], color=PURPLE, lw=1.8, zorder=5)
    ax.text(c[0] + 0.16, c[1] - 0.02, "90°", fontsize=16, color=PURPLE, ha="left", va="center",
            fontweight="bold")
    ax.text(dr[0] * L + 0.1, dr[1] * L + 0.12, "TE only", fontsize=15, color=INK, ha="right", va="bottom")
    ax.text(-dr[0] * L - 0.1, dr[1] * L + 0.12, "TE + TM", fontsize=15, color=INK, ha="left", va="bottom")
    ax.text(dt[0] * 2.5 + 0.12, dt[1] * 2.5 + 0.12, "TE + TM", fontsize=15, color=INK, ha="left", va="center")
    save(fig, "L40-brewster.svg")


def critical():
    """Acrylic (top) meeting air (bottom) at 30°, the critical angle, and 50°.
    The ray at the critical angle is purple."""
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    regions(ax, (-3.4, 3.4), (-1.45, 2.55), "", "air,  n₂ = 1")
    ax.text(3.25, 2.27, "acrylic,  n₁ = 1.49", fontsize=15, ha="right", va="center", color=INK)
    thc = np.degrees(np.arcsin(1 / N_ACRYLIC))
    L = 2.1
    for th, col in ((30.0, NAVY), (50.0, NAVY), (thc, PURPLE)):
        ray(ax, th, False, L, color=col, inward=True, frac=0.45)
        st = N_ACRYLIC * np.sin(np.radians(th))
        if st < 1 - 1e-9:
            ray(ax, np.degrees(np.arcsin(st)), False, 1.7, color=col)
        elif st <= 1 + 1e-9:
            ax.plot([0, 3.1], [-0.05, -0.05], color=col, lw=2.6, zorder=4)
            arrow(ax, (0, -0.05), (2.2, -0.05), color=col, lw=2.6, ms=17, z=4)
        else:
            ray(ax, th, True, L * 0.95, color=col)
    ends = {th: np.array([-np.sin(np.radians(th)), np.cos(np.radians(th))]) * (L + 0.08)
            for th in (30.0, thc, 50.0)}
    p = ends[30.0]
    ax.text(p[0] + 0.08, p[1] + 0.16, "30°", fontsize=15, color=NAVY, ha="center", va="bottom",
            fontweight="bold")
    p = ends[thc]
    lab(ax, p[0] - 0.42, p[1] + 0.22, "θ", "c", size=15, color=PURPLE, ha="right", italic=False, bold=True)
    p = ends[50.0]
    ax.text(p[0] - 0.1, p[1] - 0.05, "50°", fontsize=15, color=NAVY, ha="right", va="center",
            fontweight="bold")
    tt = np.degrees(np.arcsin(N_ACRYLIC * 0.5))
    assert abs(tt - 48.2) < 0.05
    ax.text(1.42, -1.1, f"{tt:.1f}°", fontsize=15, color=NAVY, ha="left", va="center", fontweight="bold")
    q = np.array([np.sin(np.radians(50)), np.cos(np.radians(50))]) * (L * 0.95 + 0.1)
    ax.text(q[0] + 0.05, q[1] + 0.02, "50°", fontsize=15, color=NAVY, ha="left", va="center",
            fontweight="bold")
    save(fig, "L40-critical.svg")


def tir():
    """Re{E_y} at one instant, in units of the free-space wavelength, and
    beside it the same field against depth along one vertical line, with the
    envelope of the evanescent field. The field is teal; the envelope and the
    decay length 1/α are purple."""
    n1, n2 = N_ACRYLIC, 1.0
    th = np.radians(50.0)
    k0 = 2 * np.pi
    k1 = n1 * k0
    kx = k1 * np.sin(th)
    q = np.sqrt((n1 * np.sin(th) / n2) ** 2 - 1)
    alpha = k0 * n2 * q
    eta1, eta2 = ETA0 / n1, ETA0 / n2
    ct = -1j * q
    G = (eta2 * np.cos(th) - eta1 * ct) / (eta2 * np.cos(th) + eta1 * ct)
    tau = 1 + G
    assert abs(q - 0.550) < 5e-4 and abs(1 / alpha - 0.289) < 5e-4 and abs(abs(G) - 1) < 1e-12

    def field(X, Z):
        return np.where(Z < 0,
                        np.exp(-1j * k1 * (X * np.sin(th) + Z * np.cos(th)))
                        + G * np.exp(-1j * k1 * (X * np.sin(th) - Z * np.cos(th))),
                        tau * np.exp(-1j * kx * X) * np.exp(-alpha * np.clip(Z, 0, None)))

    x = np.linspace(-1.0, 1.0, 220)
    zz = np.linspace(-1.0, 1.0, 180)             # z: negative in the acrylic, positive in the air
    X, Z = np.meshgrid(x, zz)
    E = field(X, Z).real
    # one field, one hue: teal where E_y points out of the page, gray where it points in
    cmap = LinearSegmentedColormap.from_list("tg", ["#7d8793", "#ffffff", TEAL])
    fig, (ax, axp) = plt.subplots(1, 2, figsize=(7.6, 5.0), sharey=True,
                                  gridspec_kw=dict(width_ratios=[1.55, 1], wspace=0.07))
    ax.imshow(E, extent=(x[0], x[-1], zz[-1], zz[0]), origin="upper", cmap=cmap,
              vmin=-2, vmax=2, aspect="auto", interpolation="bilinear")
    ax.plot([x[0], x[-1]], [0, 0], color=INK, lw=1.6)
    box = dict(fc="white", ec="none", pad=1.6, alpha=0.88)
    ax.text(x[0] + 0.06, -0.86, "acrylic,  θᵢ = 50°", fontsize=15, ha="left", va="center", bbox=box)
    ax.text(x[0] + 0.06, 0.86, "air", fontsize=15, ha="left", va="center", bbox=box)
    ax.annotate("", (0.8, 0.5), (-0.3, 0.5),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.0, mutation_scale=18))
    ax.text(0.25, 0.62, "travels along x", fontsize=15, ha="center", va="top", color=INK, bbox=box)
    ax.set_ylim(zz[-1], zz[0])
    ax.set_xticks([-1, -0.5, 0, 0.5, 1]); ax.set_xticklabels(["−1", "−0.5", "0", "0.5", "1"])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1]); ax.set_yticklabels(["−1", "−0.5", "0", "0.5", "1"])
    ax.set_xlabel("x / λ₀", color=GRAY, fontsize=15)
    ax.set_ylabel("z / λ₀", color=GRAY, fontsize=15)
    ax.tick_params(colors=GRAY, labelsize=14)
    for s in ax.spines.values():
        s.set_color(RULE)
    # the field along the vertical line through a crest of the evanescent field, and its envelope
    zc = np.linspace(zz[0], zz[-1], 600)
    x0 = -np.angle(tau) / kx                      # where tau e^(−j kx x) is real and positive
    prof = field(np.full_like(zc, x0), zc).real
    axp.plot(prof, zc, color=TEAL, lw=2.6)
    zpos = np.linspace(0, zz[-1], 200)
    env = np.abs(tau) * np.exp(-alpha * zpos)
    axp.plot(env, zpos, color=PURPLE, lw=1.9, ls="--")
    axp.axhline(0, color=INK, lw=1.6)
    axp.axvline(0, color=RULE, lw=1.0)
    d = 1 / alpha
    e1 = np.abs(tau) / np.e
    axp.plot([e1], [d], "o", color=PURPLE, ms=7)
    axp.plot([-2.2, e1], [d, d], color=PURPLE, lw=1.2, ls=":")
    axp.annotate("", (-1.75, 0), (-1.75, d),
                 arrowprops=dict(arrowstyle="<|-|>", color=PURPLE, lw=1.3, shrinkA=0, shrinkB=0))
    axp.text(-1.6, d / 2, "1/α", fontsize=16, color=PURPLE, ha="left", va="center")
    axp.text(0.85, 0.5, "e⁻ᵅᶻ", fontsize=17, color=PURPLE, ha="left", va="center")
    axp.set_xlim(-2.2, 2.2); axp.set_xticks([-2, 0, 2]); axp.set_xticklabels(["−2", "0", "2"])
    axp.set_xlabel("E / E₀", color=GRAY, fontsize=15)
    axp.tick_params(colors=GRAY, labelsize=14)
    for s in axp.spines.values():
        s.set_color(RULE)
    save(fig, "L40-tir.svg")


def ex_panel(name, n1, n2, thi, top, bot):
    """One face of the acrylic block: the incident, reflected, and transmitted
    rays with their angles from the normal."""
    fig, ax = plt.subplots(figsize=(5.0, 3.1))
    regions(ax, (-2.6, 2.6), (-1.55, 1.65), top, bot, size=14)
    tht = np.degrees(np.arcsin(n1 * np.sin(np.radians(thi)) / n2))
    L = 1.5
    ray(ax, thi, False, L, inward=True, frac=0.4, ms=15)
    ray(ax, thi, True, L, lw=1.5, ms=13)
    ray(ax, tht, False, L, ms=15)
    ax.add_patch(Arc((0, 0), 1.1, 1.1, theta1=90, theta2=90 + thi, color=NAVY, lw=1.2))
    ax.add_patch(Arc((0, 0), 1.1, 1.1, theta1=270, theta2=270 + tht, color=NAVY, lw=1.2))
    a = np.radians(thi + 15)
    ax.text(-1.15 * np.sin(a) - 0.1, 1.15 * np.cos(a), f"{thi:.0f}°", fontsize=14, color=NAVY, ha="center",
            va="center", fontweight="bold")
    b = np.radians(tht + 17)
    ax.text(1.2 * np.sin(b) + 0.15, -1.2 * np.cos(b), f"{tht:.1f}°", fontsize=14, color=NAVY,
            ha="center", va="center", fontweight="bold")
    save(fig, name)
    return tht


def water():
    th = np.linspace(0, 89.9, 700)
    t = np.radians(th)
    n1, n2 = 1.0, N_WATER
    e1, e2 = ETA0 / n1, ETA0 / n2
    ct = np.sqrt(1 - (n1 * np.sin(t) / n2) ** 2)
    Gte = (e2 * np.cos(t) - e1 * ct) / (e2 * np.cos(t) + e1 * ct)
    Gtm = (e2 * ct - e1 * np.cos(t)) / (e2 * ct + e1 * np.cos(t))
    thB = np.degrees(np.arctan(n2 / n1))
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    ax.plot(th, 100 * Gte ** 2, color=PURPLE, lw=2.8)
    ax.plot(th, 100 * Gtm ** 2, color=TEAL, lw=2.8, ls="--")
    ax.axvline(thB, color=GRAY, lw=1.2, ls=":")
    lab(ax, thB - 18.5, 66, "θ", "B", size=16, color=GRAY, italic=False, ha="left")
    ax.text(thB - 14.3, 66, f"= {thB:.1f}°", fontsize=16, color=GRAY, ha="left", va="center")
    rte = 100 * np.interp(thB, th, Gte ** 2)
    assert abs(rte - 7.7) < 0.05 and abs(thB - 53.1) < 0.05
    ax.plot([thB], [rte], "o", color=PURPLE, ms=8)
    ax.plot([thB], [0], "o", color=TEAL, ms=8, clip_on=False, zorder=6)
    ax.annotate(f"{rte:.1f}%", (thB, rte), xytext=(-10, 10), textcoords="offset points",
                fontsize=16, color=PURPLE, ha="right")
    ax.text(63, 30, "TE", fontsize=18, color=PURPLE, fontweight="bold")
    ax.text(80.5, 9, "TM", fontsize=18, color=TEAL, fontweight="bold")
    ax.set_xlim(0, 90); ax.set_ylim(0, 100)
    ax.set_xticks([0, 15, 30, 45, 60, 75, 90])
    ax.set_xticklabels(["0°", "15°", "30°", "45°", "60°", "75°", "90°"])
    ax.set_xlabel("angle of incidence  θᵢ", color=GRAY, fontsize=16)
    ax.set_ylabel("reflected power (%)", color=GRAY, fontsize=16)
    ax.grid(True, color="#e3edf6", lw=1.0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=15)
    save(fig, "L40-water.svg")


if __name__ == "__main__":
    tm_scene("L40-tm-incident.svg", reflected=False)
    tm_scene("L40-tm-fields.svg", reflected=True)
    bc_panel("L40-bc-e.svg", "e")
    bc_panel("L40-bc-h.svg", "h")
    brewster()
    critical()
    tir()
    water()
    t1 = ex_panel("L40-ex-front.svg", 1.0, N_ACRYLIC, 45.0, "air", "acrylic")
    t2 = ex_panel("L40-ex-back.svg", N_ACRYLIC, 1.0, 30.0, "acrylic", "air")
    assert abs(t1 - 28.33) < 0.005 and abs(t2 - 48.16) < 0.005
