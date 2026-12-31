#!/usr/bin/env python3
"""L39 figures: a plane wave meeting a boundary at an angle.

    L39-geometry.svg      the incident, reflected, and transmitted rays, their
                          angles from the normal, and the axes (x along the
                          boundary, z into region 2, y out of the page)
    L39-te.svg, -tm.svg   the incident wave's fields in the TE case (E out of
                          the page) and in the TM case (H out of the page)
    L39-phase-drift.svg   the two sides of the tangential-E condition along the
                          boundary: equal at x = 0 but drifting apart when the
                          rates differ, equal everywhere when they match
    L39-phase-match.svg   wavefronts of the incident and transmitted waves
                          meeting the boundary with the same spacing along it
    L39-te-e.svg          E of the incident, reflected, and transmitted TE waves
    L39-te-fields.svg     E and H of the three TE waves, the twin of
                          L40-tm-fields.svg
    L39-te-bc.svg         the tangential parts at the boundary: E out of the
                          page and the x component of each H
    L39-check-normal.svg, L39-check-grazing.svg   the two limiting cases
    L39-gamma-te.svg      Gamma_TE and tau_TE against the angle of incidence,
                          air into acrylic (n = 1.49)
    L39-power.svg         the beams that cross one area A of the boundary
    L39-ex-acrylic.svg    worked example: air into acrylic at 45 degrees
    L39-ex-window.svg     example problem: a ray through a glass pane

Medium 1 is drawn on top and medium 2 below, so z points down the page and y,
by the right-hand rule, points out of it. Module 4's colors (Lesson 33): E is
teal and H is purple. Rays and wave vectors are navy. On a frame that is not
about E and H, purple marks the one thing the frame points at and teal a
second. Labels are plain Unicode (see CLAUDE.md); the lesson text does the
explaining.

    python3 scripts/graphics/l39_figures.py   ->   book/extras/viz/img/L39-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle, Arc, Polygon

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, GRAY, INK = "#004a85", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # H, and the one thing a frame points at
TEAL = "#0b6b7d"      # E, and a second quantity
FADE = "#b9c2cc"
RULE = "#c7d2e0"
FILL1 = "#f2f7fb"     # region 1
FILL2 = "#d6e5f2"     # region 2
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})

N_ACRYLIC = 1.49
ETA0 = 376.73
THI = 50.0
THT = float(np.degrees(np.arcsin(np.sin(np.radians(THI)) / N_ACRYLIC)))


def lab(ax, x, y, base, sub="", size=15, color=INK, ha="center", va="center",
        italic=True, bold=False):
    """A symbol with an optional subscript, in plain text: an SVG with
    svg.fonttype 'none' cannot carry matplotlib's math fonts into a browser."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va, zorder=9,
                fontstyle="italic" if italic else "normal",
                fontweight="bold" if bold else "normal")
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72                     # base width in points
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va, zorder=9,
                fontweight="bold" if bold else "normal")
    return t


def vec(ax, x, y, name, sub="", size=16, color=INK, ha="center"):
    return lab(ax, x, y, name, sub, size=size, color=color, ha=ha, italic=False, bold=True)


def arrow(ax, x0, y0, x1, y1, color=NAVY, lw=2.0, ls="-", head=12, z=3, alpha=1.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", color=color,
                                 lw=lw, ls=ls, mutation_scale=head, shrinkA=0, shrinkB=0,
                                 zorder=z, alpha=alpha))


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def two_regions(ax, xlim, ylim, top="ε₁, μ₁", bot="ε₂, μ₂", size=15, prefix=True, box=False):
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.add_patch(Rectangle((xlim[0], 0), xlim[1] - xlim[0], ylim[1], fc=FILL1, ec="none"))
    ax.add_patch(Rectangle((xlim[0], ylim[0]), xlim[1] - xlim[0], -ylim[0], fc=FILL2, ec="none"))
    ax.plot(xlim, [0, 0], color=INK, lw=1.6)
    if top:
        ax.text(xlim[0] + 0.15, ylim[1] - 0.3, ("medium 1:  " if prefix else "") + top,
                fontsize=size, ha="left", va="center", zorder=9,
                bbox=dict(fc=FILL1, ec="none", pad=2.5) if box else None)
    if bot:
        ax.text(xlim[0] + 0.15, ylim[0] + 0.3, ("medium 2:  " if prefix else "") + bot,
                fontsize=size, ha="left", va="center", zorder=9,
                bbox=dict(fc=FILL2, ec="none", pad=2.5) if box else None)


def out_of_page(ax, x, y, r=0.1, color=TEAL):
    """A field pointing out of the page: a circle with a dot."""
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.6, zorder=5))
    ax.add_patch(Circle((x, y), r * 0.32, fc=color, ec="none", zorder=6))


def axes_key(ax, ox, oy, s=0.5):
    """x to the right, z down the page, y out of the page."""
    arrow(ax, ox, oy, ox + s, oy, color=GRAY, lw=1.4, head=10)
    arrow(ax, ox, oy, ox, oy - s, color=GRAY, lw=1.4, head=10)
    lab(ax, ox + s + 0.13, oy, "x", size=15, color=GRAY, ha="left")
    lab(ax, ox, oy - s - 0.18, "z", size=15, color=GRAY)
    out_of_page(ax, ox - 0.28, oy + 0.2, r=0.08, color=GRAY)
    lab(ax, ox - 0.44, oy + 0.2, "y", size=15, color=GRAY, ha="right")


def angle_arc(ax, center, r, start_deg, end_deg, label, sub, color, lr=None, label_deg=None,
              size=15):
    ax.add_patch(Arc(center, 2 * r, 2 * r, theta1=start_deg, theta2=end_deg, color=color, lw=1.4))
    mid = np.radians(label_deg if label_deg is not None else (start_deg + end_deg) / 2)
    lr = lr or r + 0.28
    lab(ax, center[0] + lr * np.cos(mid), center[1] + lr * np.sin(mid), label, sub,
        size=size, color=color)


# ---------------------------------------------------------------------------
def rays(ax, thi=THI, tht=THT, L=2.3, Lt=2.1, color=NAVY, lw=2.4, alpha=1.0, refl=True, trans=True):
    """Incident, reflected, and transmitted rays meeting at the origin; angles in degrees."""
    ti, tt = np.radians(thi), np.radians(tht)
    # incident comes from the upper left and travels down and to the right
    p0 = (-L * np.sin(ti), L * np.cos(ti))
    arrow(ax, *p0, -0.42 * L / 2.3 * np.sin(ti), 0.42 * L / 2.3 * np.cos(ti), color=color, lw=lw, head=16, alpha=alpha)
    ax.plot([p0[0], 0], [p0[1], 0], color=color, lw=lw, alpha=alpha, solid_capstyle="butt")
    if refl:      # leaves up and to the right
        arrow(ax, 0, 0, 0.75 * L * np.sin(ti), 0.75 * L * np.cos(ti), color=color, lw=lw, head=16, alpha=alpha)
        ax.plot([0, L * np.sin(ti)], [0, L * np.cos(ti)], color=color, lw=lw, alpha=alpha, solid_capstyle="butt")
    if trans:     # continues down and to the right, bent toward the normal
        arrow(ax, 0, 0, 0.75 * Lt * np.sin(tt), -0.75 * Lt * np.cos(tt), color=color, lw=lw, head=16, alpha=alpha)
        ax.plot([0, Lt * np.sin(tt)], [0, -Lt * np.cos(tt)], color=color, lw=lw, alpha=alpha, solid_capstyle="butt")
    return p0


def normal(ax, y0, y1, x=0.0):
    ax.plot([x, x], [y0, y1], color=GRAY, lw=1.1, ls="--", zorder=2)


def geometry():
    fig, ax = plt.subplots(figsize=(6.2, 3.7))
    xlim, ylim = (-3.3, 3.3), (-1.9, 2.0)
    two_regions(ax, xlim, ylim, size=16)
    normal(ax, -1.8, 1.9)
    rays(ax, L=2.25, Lt=1.75)
    ti, tt = np.radians(THI), np.radians(THT)
    vec(ax, -1.45 * np.sin(ti) - 0.5, 1.45 * np.cos(ti) - 0.12, "k̂", "i", color=NAVY, size=18)
    vec(ax, 1.45 * np.sin(ti) + 0.52, 1.45 * np.cos(ti) - 0.12, "k̂", "r", color=NAVY, size=18)
    vec(ax, 1.2 * np.sin(tt) + 0.36, -1.2 * np.cos(tt) - 0.05, "k̂", "t", color=NAVY, size=18)
    angle_arc(ax, (0, 0), 0.8, 90, 90 + THI, "θ", "i", PURPLE, lr=1.1, size=18)
    angle_arc(ax, (0, 0), 0.8, 90 - THI, 90, "θ", "r", PURPLE, lr=1.1, size=18)
    angle_arc(ax, (0, 0), 0.8, 270, 270 + THT, "θ", "t", PURPLE, lr=1.14, size=18)
    ax.text(0.12, 1.72, "normal", fontsize=14, color=GRAY, ha="left", va="center")
    axes_key(ax, 2.35, 1.62)
    save(fig, "L39-geometry.svg")


def polarization(mode):
    """One panel of the TE and TM comparison: the incident wave's two fields.
    TE: E along +y (out of the page) and H = k x E / eta, down and to the
    left. TM: H along +y and E = x cos(theta) - z sin(theta), up and to the
    right (z points down)."""
    fig, ax = plt.subplots(figsize=(4.6, 3.5))
    xlim, ylim = (-2.5, 2.5), (-1.7, 2.0)
    two_regions(ax, xlim, ylim, top="", bot="")
    normal(ax, ylim[0] + 0.1, ylim[1] - 0.1)
    rays(ax, L=2.0, Lt=1.7, lw=2.0)
    ti = np.radians(THI)
    m = np.array([-1.15 * np.sin(ti), 1.15 * np.cos(ti)])
    perp = np.array([-np.cos(ti), -np.sin(ti)])      # in the plane, perpendicular to k_i
    if mode == "TE":
        out_of_page(ax, m[0], m[1], r=0.15, color=TEAL)
        d = perp
        arrow(ax, m[0], m[1], m[0] + 0.8 * d[0], m[1] + 0.8 * d[1], color=PURPLE, lw=2.6, head=17, z=4)
        vec(ax, m[0] + 0.34, m[1] + 0.3, "E", size=19, color=TEAL)
        vec(ax, m[0] + 0.45 * d[0] - 0.4, m[1] + 0.45 * d[1] + 0.06, "H", size=19, color=PURPLE)
    else:
        d = -perp
        arrow(ax, m[0], m[1], m[0] + 0.8 * d[0], m[1] + 0.8 * d[1], color=TEAL, lw=2.6, head=17, z=4)
        out_of_page(ax, m[0], m[1], r=0.15, color=PURPLE)
        vec(ax, m[0] - 0.38, m[1] - 0.08, "H", size=19, color=PURPLE)
        vec(ax, m[0] + 1.0 * d[0] + 0.05, m[1] + 1.0 * d[1] + 0.12, "E", size=19, color=TEAL)
    vec(ax, -1.9 * np.sin(ti) - 0.42, 1.9 * np.cos(ti) - 0.05, "k̂", "i", size=17, color=NAVY)
    save(fig, f"L39-{mode.lower()}.svg")


def phase_match():
    """Wavefronts: lines of constant phase, one wavelength apart along each ray,
    meet the boundary at the same points from both sides."""
    fig, ax = plt.subplots(figsize=(12.4, 3.3))
    xlim, ylim = (-6.4, 6.4), (-1.5, 1.8)
    two_regions(ax, xlim, ylim, top="n₁ = 1", bot="n₂ = 1.49", size=19, box=True)
    ti, tt = np.radians(THI), np.radians(THT)
    lam1 = 0.78
    lam2 = lam1 / N_ACRYLIC
    d = lam1 / np.sin(ti)                     # spacing of the crossings along x
    xs = np.arange(-4.0 * d, 5.01 * d, d)
    half = 6.0
    # A front is perpendicular to its ray. The incident ray runs down and to the
    # right, so its fronts run up and to the right from the boundary; the
    # transmitted fronts run down and to the left from the same points.
    ui = np.array([np.cos(ti), np.sin(ti)])
    ut = np.array([np.cos(tt), np.sin(tt)])
    for x0 in xs:
        p = np.array([x0, 0.0])
        a = p + ui * half
        ax.plot([a[0], p[0]], [a[1], p[1]], color=NAVY, lw=1.4)
        b = p - ut * half
        ax.plot([p[0], b[0]], [p[1], b[1]], color=NAVY, lw=1.4)
        ax.plot([x0], [0], "o", ms=7, color=PURPLE, zorder=6)
    # the rays
    r0 = np.array([-5.6, 1.0])
    arrow(ax, r0[0], r0[1], r0[0] + 1.1 * np.sin(ti), r0[1] - 1.1 * np.cos(ti), color=NAVY, lw=2.6, head=17, z=7)
    vec(ax, r0[0] - 0.3, r0[1] - 0.5, "k̂", "i", color=NAVY, size=20)
    t0 = np.array([5.1, -0.35])
    arrow(ax, t0[0], t0[1], t0[0] + 0.95 * np.sin(tt), t0[1] - 0.95 * np.cos(tt), color=NAVY, lw=2.6, head=17, z=7)
    vec(ax, t0[0] + 0.85, t0[1] - 0.45, "k̂", "t", color=NAVY, size=20)
    # one wavelength between neighboring fronts, measured along each ray
    q = np.array([xs[5], 0.0]) + ui * 1.35
    q2 = q + np.array([np.sin(ti), -np.cos(ti)]) * lam1
    ax.annotate("", q, q2, arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.4, shrinkA=0, shrinkB=0))
    lab(ax, q[0] + 0.72, q[1] + 0.22, "λ", "1", color=INK, size=20)
    w = np.array([xs[4], 0.0]) - ut * 1.1
    w2 = w + np.array([np.sin(tt), -np.cos(tt)]) * lam2
    ax.annotate("", w, w2, arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.4, shrinkA=0, shrinkB=0))
    lab(ax, w[0] - 0.42, w[1] + 0.02, "λ", "2", color=INK, size=20)
    # spacing along the boundary
    x0, x1 = xs[2], xs[3]
    ax.annotate("", (x0, 0.22), (x1, 0.22),
                arrowprops=dict(arrowstyle="<|-|>", color=PURPLE, lw=1.6, shrinkA=0, shrinkB=0))
    ax.text((x0 + x1) / 2, 0.6, "d", fontsize=22, color=PURPLE, fontstyle="italic",
            fontweight="bold", ha="center", va="center", zorder=8,
            bbox=dict(fc=FILL1, ec="none", pad=1.5))
    save(fig, "L39-phase-match.svg")


def gamma_te():
    th = np.linspace(0, 89.9, 600)
    t = np.radians(th)
    n1, n2 = 1.0, N_ACRYLIC
    e1, e2 = ETA0 / n1, ETA0 / n2
    ct = np.sqrt(1 - (n1 * np.sin(t) / n2) ** 2)
    G = (e2 * np.cos(t) - e1 * ct) / (e2 * np.cos(t) + e1 * ct)
    tau = 1 + G
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    ax.axhline(0, color="#9fb6cc", lw=1.0)
    ax.plot(th, G, color=PURPLE, lw=2.8)
    ax.plot(th, tau, color=TEAL, lw=2.8)
    lab(ax, 70, -0.36, "Γ", "TE", size=19, color=PURPLE)
    lab(ax, 70, 0.66, "τ", "TE", size=19, color=TEAL)
    for y in (G[0], tau[0]):
        ax.text(2.5, y + 0.1, f"{y:.3f}".replace("-", "−"), fontsize=15,
                color=PURPLE if y < 0 else TEAL, ha="left", va="center")
    ax.set_xlim(0, 90); ax.set_ylim(-1.05, 1.05)
    ax.set_xticks([0, 30, 60, 90])
    ax.set_xticklabels(["0°", "30°", "60°", "90°"])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticklabels(["−1", "−0.5", "0", "0.5", "1"])
    ax.set_xlabel("angle of incidence", color=GRAY, fontsize=15)
    ax.grid(True, color="#e3edf6", lw=1.0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=15)
    save(fig, "L39-gamma-te.svg")


def te_fields(with_h=True):
    """E (out of the page, +y) and H = k x E / eta for each TE wave, drawn for
    Gamma, tau > 0. On the page +x is right and +z is down, so a vector
    a x + b z is drawn as (a, -b)."""
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    xlim, ylim = (-3.2, 3.2), (-2.4, 2.4)
    two_regions(ax, xlim, ylim, top="η₁", bot="η₂")
    normal(ax, -2.25, 2.25)
    rays(ax)
    ti, tt = np.radians(THI), np.radians(THT)
    angle_arc(ax, (0, 0), 0.62, 90, 90 + THI, "θ", "i", GRAY, lr=0.9, size=14)
    angle_arc(ax, (0, 0), 0.62, 90 - THI, 90, "θ", "i", GRAY, lr=0.9, size=14)
    angle_arc(ax, (0, 0), 0.62, 270, 270 + THT, "θ", "t", GRAY, lr=0.92, size=14)
    Hi = np.array([-np.cos(ti), -np.sin(ti)])      # -x cos + z sin
    Hr = np.array([np.cos(ti), -np.sin(ti)])       #  x cos + z sin
    Ht = np.array([-np.cos(tt), -np.sin(tt)])      # -x cos_t + z sin_t
    # Each wave's marker sits far enough up its ray that the H label clears
    # the boundary line. The last pair is the H label's offset from the arrow tip.
    pts = [(np.array([-1.9 * np.sin(ti), 1.9 * np.cos(ti)]), Hi, "i", (0.36, 0.34), (-0.25, -0.08)),
           (np.array([1.85 * np.sin(ti), 1.85 * np.cos(ti)]), Hr, "r", (-0.3, 0.34), (0.25, -0.08)),
           (np.array([1.5 * np.sin(tt), -1.5 * np.cos(tt)]), Ht, "t", (0.42, 0.05), (0.3, -0.32))]
    for p, h, sub, eoff, hoff in pts:
        out_of_page(ax, p[0], p[1], r=0.14, color=TEAL)
        vec(ax, p[0] + eoff[0], p[1] + eoff[1], "E", sub, size=17, color=TEAL)
        if with_h:
            arrow(ax, p[0], p[1], p[0] + 0.78 * h[0], p[1] + 0.78 * h[1], color=PURPLE, lw=2.6, head=16, z=4)
            vec(ax, p[0] + 0.78 * h[0] + hoff[0], p[1] + 0.78 * h[1] + hoff[1], "H", sub, size=17,
                color=PURPLE)
    axes_key(ax, 2.35, 1.95)
    save(fig, "L39-te-fields.svg" if with_h else "L39-te-e.svg")


def te_bc():
    """The tangential parts at z = 0, for Gamma, tau > 0. Each wave's E is a
    teal dot. Each H is a thin purple arrow, and its x component, the part
    along the boundary, is the bold purple arrow beside the boundary."""
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    xlim, ylim = (-3.2, 3.2), (-1.6, 2.1)
    two_regions(ax, xlim, ylim, top="", bot="")
    ti, tt = np.radians(THI), np.radians(THT)
    Hi = np.array([-np.cos(ti), -np.sin(ti)])
    Hr = np.array([np.cos(ti), -np.sin(ti)])
    Ht = np.array([-np.cos(tt), -np.sin(tt)])
    s = 1.25
    sets = [(np.array([-1.35, 1.5]), Hi, "i", 0.2, -0.42),
            (np.array([1.35, 1.5]), Hr, "r", 0.2, 0.42),
            (np.array([0.45, -0.55]), Ht, "t", -0.2, -0.42)]
    for p, h, sub, yb, dx in sets:
        tip = p + s * h
        out_of_page(ax, p[0], p[1], r=0.14, color=TEAL)
        vec(ax, p[0] - dx * 0.95, p[1] + 0.02, "E", sub, size=19, color=TEAL)
        arrow(ax, p[0], p[1], tip[0], tip[1], color=PURPLE, lw=1.5, head=12, z=4)
        vec(ax, tip[0] + dx, tip[1] + (0.3 if sub != "t" else 0.0), "H", sub, size=19, color=PURPLE)
        # its part along the boundary
        ax.plot([p[0], p[0]], [p[1], yb], color=PURPLE, lw=1.0, ls=":", zorder=3)
        ax.plot([tip[0], tip[0]], [tip[1], yb], color=PURPLE, lw=1.0, ls=":", zorder=3)
        arrow(ax, p[0], yb, tip[0], yb, color=PURPLE, lw=3.4, head=18, z=6)
    ax.text(xlim[0] + 0.15, ylim[1] - 0.3, "medium 1", fontsize=16, ha="left", va="center")
    ax.text(xlim[0] + 0.15, ylim[0] + 0.3, "medium 2", fontsize=16, ha="left", va="center")
    axes_key(ax, 2.45, -0.6, s=0.45)
    save(fig, "L39-te-bc.svg")


def check(case):
    """The two limits of the TE result. Normal incidence: all three rays on
    the normal. Grazing incidence: the incident ray almost along the boundary."""
    fig, ax = plt.subplots(figsize=(4.6, 3.1))
    xlim, ylim = (-2.5, 2.5), (-1.55, 1.75)
    two_regions(ax, xlim, ylim, top="", bot="")
    normal(ax, ylim[0] + 0.1, ylim[1] - 0.1)
    if case == "normal":
        arrow(ax, -0.22, 1.55, -0.22, 0.05, color=NAVY, lw=2.4, head=16)
        arrow(ax, 0.22, 0.05, 0.22, 1.55, color=NAVY, lw=2.4, head=16)
        arrow(ax, 0, -0.05, 0, -1.3, color=NAVY, lw=2.4, head=16)
        vec(ax, -0.62, 0.9, "k̂", "i", color=NAVY)
        vec(ax, 0.6, 0.9, "k̂", "r", color=NAVY)
        vec(ax, 0.4, -0.85, "k̂", "t", color=NAVY)
    else:
        thi = 80.0
        tht = float(np.degrees(np.arcsin(np.sin(np.radians(thi)) / N_ACRYLIC)))
        rays(ax, thi, tht, L=2.3, Lt=1.5, trans=False)
        tt = np.radians(tht)
        arrow(ax, 0, 0, 1.3 * np.sin(tt), -1.3 * np.cos(tt), color=FADE, lw=2.0, head=14)
        angle_arc(ax, (0, 0), 0.75, 90, 90 + thi, "θ", "i", PURPLE, lr=1.05, label_deg=125)
        vec(ax, -1.75, 0.68, "k̂", "i", color=NAVY)
        vec(ax, 1.75, 0.68, "k̂", "r", color=NAVY)
    save(fig, f"L39-check-{case}.svg")


def power():
    """The beams that cross one area A of the boundary. A beam at angle theta
    from the normal has the cross-section A cos(theta)."""
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    xlim, ylim = (-3.2, 3.2), (-1.95, 1.95)
    two_regions(ax, xlim, ylim, top="", bot="η₂", size=16)
    ax.text(xlim[1] - 0.15, ylim[1] - 0.3, "medium 1:  η₁", fontsize=16, ha="right", va="center", zorder=9)
    ti, tt = np.radians(THI), np.radians(THT)
    h = 0.8                                           # half of A
    di = np.array([np.sin(ti), -np.cos(ti)])          # incident direction on the page
    dt = np.array([np.sin(tt), -np.cos(tt)])
    Li, Lt = 3.2, 2.4
    # the two beams, as bands
    for x in (-h, h):
        a = np.array([x, 0.0])
        ax.plot([a[0] - Li * di[0], a[0]], [a[1] - Li * di[1], a[1]], color=NAVY, lw=1.6)
        ax.plot([a[0], a[0] + Lt * dt[0]], [a[1], a[1] + Lt * dt[1]], color=NAVY, lw=1.6)
    ax.add_patch(Polygon([(-h, 0), (h, 0), (h - Li * di[0], -Li * di[1]), (-h - Li * di[0], -Li * di[1])],
                         fc=NAVY, ec="none", alpha=0.08, zorder=1))
    ax.add_patch(Polygon([(-h, 0), (h, 0), (h + Lt * dt[0], Lt * dt[1]), (-h + Lt * dt[0], Lt * dt[1])],
                         fc=NAVY, ec="none", alpha=0.08, zorder=1))
    mid_i = -2.2 * di
    arrow(ax, mid_i[0] - 0.5 * di[0], mid_i[1] - 0.5 * di[1], mid_i[0] + 0.45 * di[0], mid_i[1] + 0.45 * di[1],
          color=NAVY, lw=2.4, head=16)
    mid_t = 1.6 * dt
    arrow(ax, mid_t[0] - 0.45 * dt[0], mid_t[1] - 0.45 * dt[1], mid_t[0] + 0.45 * dt[0], mid_t[1] + 0.45 * dt[1],
          color=NAVY, lw=2.4, head=16)
    # the area on the boundary
    ax.plot([-h, h], [0, 0], color=PURPLE, lw=6, solid_capstyle="butt", zorder=6)
    lab(ax, 0.0, 0.32, "A", size=21, color=PURPLE, bold=True)
    # the cross-section of each beam: perpendicular to its direction
    c0 = np.array([h, 0.0]) - 1.25 * di               # on the right-hand edge of the incident beam
    ni = np.array([-np.cos(ti), -np.sin(ti)])         # across the incident beam
    c1 = c0 + 2 * h * np.cos(ti) * ni
    ax.plot([c0[0], c1[0]], [c0[1], c1[1]], color=TEAL, lw=4, solid_capstyle="butt", zorder=6)
    lab(ax, c0[0] + 0.3, c0[1] + 0.12, "A cos θ", "i", size=19, color=TEAL, ha="left")
    e0 = np.array([h, 0.0]) + 1.0 * dt
    nt = np.array([-np.cos(tt), -np.sin(tt)])
    e1 = e0 + 2 * h * np.cos(tt) * nt
    ax.plot([e0[0], e1[0]], [e0[1], e1[1]], color=TEAL, lw=4, solid_capstyle="butt", zorder=6)
    lab(ax, e0[0] + 0.22, e0[1] + 0.05, "A cos θ", "t", size=19, color=TEAL, ha="left")
    # the angles
    normal(ax, -0.95, 0.95, x=-h)
    angle_arc(ax, (-h, 0), 0.55, 90, 90 + THI, "θ", "i", GRAY, lr=0.82, size=15, label_deg=112)
    angle_arc(ax, (-h, 0), 0.6, 270, 270 + THT, "θ", "t", GRAY, lr=0.9, size=15)
    save(fig, "L39-power.svg")


def ex_acrylic():
    """Worked example: air into acrylic at 45 degrees, a TE wave."""
    thi = 45.0
    tht = float(np.degrees(np.arcsin(np.sin(np.radians(thi)) / N_ACRYLIC)))
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    xlim, ylim = (-3.2, 3.2), (-2.4, 2.4)
    two_regions(ax, xlim, ylim, top="air,  n₁ = 1", bot="acrylic,  n₂ = 1.49", prefix=False)
    normal(ax, -2.25, 2.25)
    rays(ax, thi, tht)
    ti, tt = np.radians(thi), np.radians(tht)
    ax.add_patch(Arc((0, 0), 1.7, 1.7, theta1=90, theta2=90 + thi, color=PURPLE, lw=1.6))
    ax.text(-0.42, 1.13, "45°", fontsize=17, color=PURPLE, ha="center", va="center", fontweight="bold")
    ax.add_patch(Arc((0, 0), 1.9, 1.9, theta1=270, theta2=270 + tht, color=PURPLE, lw=1.6))
    lab(ax, 0.3, -1.25, "θ", "t", size=18, color=PURPLE, bold=True)
    for p, sub, off in ((np.array([-1.7 * np.sin(ti), 1.7 * np.cos(ti)]), "i", (0.36, 0.3)),
                        (np.array([1.7 * np.sin(ti), 1.7 * np.cos(ti)]), "r", (-0.34, 0.3)),
                        (np.array([1.45 * np.sin(tt), -1.45 * np.cos(tt)]), "t", (0.42, 0.05))):
        out_of_page(ax, p[0], p[1], r=0.14, color=TEAL)
        vec(ax, p[0] + off[0], p[1] + off[1], "E", sub, size=17, color=TEAL)
    save(fig, "L39-ex-acrylic.svg")


def ex_window():
    """Example problem: a TE wave through a glass pane. The statement's
    picture only: no angle inside the glass and no reflected rays, so there is
    room to draw them."""
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    xlim, ylim = (-3.4, 3.4), (-2.45, 2.3)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    top, bot = 0.55, -0.85
    ax.add_patch(Rectangle((xlim[0], bot), xlim[1] - xlim[0], top - bot, fc=FILL2, ec="none"))
    ax.add_patch(Rectangle((xlim[0], top), xlim[1] - xlim[0], ylim[1] - top, fc=FILL1, ec="none"))
    ax.add_patch(Rectangle((xlim[0], ylim[0]), xlim[1] - xlim[0], bot - ylim[0], fc=FILL1, ec="none"))
    for y in (top, bot):
        ax.plot(xlim, [y, y], color=INK, lw=1.6)
    thi = 50.0
    tht = float(np.degrees(np.arcsin(np.sin(np.radians(thi)) / 1.50)))
    ti, tt = np.radians(thi), np.radians(tht)
    x0 = -0.9
    L = 2.1
    p_in = np.array([x0 - L * np.sin(ti), top + L * np.cos(ti)])
    x1 = x0 + (top - bot) * np.tan(tt)
    p_out = np.array([x1 + L * np.sin(ti), bot - L * np.cos(ti)])
    ax.plot([p_in[0], x0, x1, p_out[0]], [p_in[1], top, bot, p_out[1]], color=NAVY, lw=2.4,
            solid_joinstyle="round")
    arrow(ax, p_in[0], p_in[1], x0 - 0.45 * L * np.sin(ti), top + 0.45 * L * np.cos(ti), color=NAVY, lw=2.4, head=16)
    arrow(ax, x0, top, x0 + 0.62 * (x1 - x0), top + 0.62 * (bot - top), color=NAVY, lw=2.4, head=16)
    arrow(ax, x1, bot, x1 + 0.6 * L * np.sin(ti), bot - 0.6 * L * np.cos(ti), color=NAVY, lw=2.4, head=16)
    normal(ax, top - 0.95, top + 1.6, x=x0)
    normal(ax, bot - 1.5, bot + 0.95, x=x1)
    ax.add_patch(Arc((x0, top), 1.5, 1.5, theta1=90, theta2=90 + thi, color=PURPLE, lw=1.6))
    ax.text(x0 - 0.4, top + 1.02, "50°", fontsize=17, color=PURPLE, ha="center", va="center",
            fontweight="bold")
    ax.text(xlim[0] + 0.15, ylim[1] - 0.3, "air", fontsize=15, ha="left", va="center")
    ax.text(xlim[1] - 0.15, (top + bot) / 2, "glass,  n = 1.50", fontsize=15, ha="right", va="center")
    ax.text(xlim[0] + 0.15, ylim[0] + 0.3, "air", fontsize=15, ha="left", va="center")
    save(fig, "L39-ex-window.svg")


def phase_drift():
    """Re of each side of the TE tangential-E condition along z = 0, in units
    of the incident wave's spacing along the boundary, d = lambda_1 / sin(theta_i).
    Top: the transmitted rate is 1.3 times the incident rate. Bottom: matched."""
    x = np.linspace(0, 3.0, 600)
    k1 = 2 * np.pi                      # one cycle per d
    left = np.cos(k1 * x)               # the incident term, amplitude normalized to 1
    fig, axs = plt.subplots(2, 1, figsize=(6.2, 4.9), sharex=True, gridspec_kw=dict(height_ratios=[1.45, 1]))
    for ax, ratio, title in ((axs[0], 1.3, "rates differ"), (axs[1], 1.0, "rates match")):
        right = np.cos(ratio * k1 * x)
        if ratio != 1:
            ax.fill_between(x, left, right, color=GRAY, alpha=0.16, lw=0)
        ax.plot(x, left, color=PURPLE, lw=2.6)
        ax.plot(x, right, color=TEAL, lw=2.4, ls=(0, (5, 3)))
        ax.axhline(0, color="#9fb6cc", lw=0.9)
        top = 2.75 if ratio != 1 else 1.6
        ax.set_ylim(-1.25, top); ax.set_yticks([])
        ax.text(0.02, top - 0.32, title, fontsize=17, fontweight="bold", color=GRAY, ha="left", va="center")
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.spines["bottom"].set_color(RULE)
        ax.tick_params(colors=GRAY, labelsize=16)
    # One term from each side of the condition. The reflected term is left
    # out so the figure does not assume the law of reflection it helps derive.
    axs[0].text(2.98, 1.92, "medium 1: incident term", fontsize=15, color=PURPLE, ha="right", va="center")
    axs[0].text(2.98, 1.42, "medium 2: transmitted term", fontsize=15, color=TEAL, ha="right", va="center")
    axs[1].set_xticks([0, 1, 2, 3])
    axs[1].set_xlabel("distance along the boundary,  x / d", color=GRAY, fontsize=16)
    fig.tight_layout(h_pad=0.6)
    save(fig, "L39-phase-drift.svg")


if __name__ == "__main__":
    geometry()
    polarization("TE")
    polarization("TM")
    phase_drift()
    phase_match()
    te_fields(with_h=False)
    te_fields()
    te_bc()
    check("normal")
    check("grazing")
    gamma_te()
    power()
    ex_acrylic()
    ex_window()
