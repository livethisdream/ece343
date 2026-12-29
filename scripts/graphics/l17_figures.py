#!/usr/bin/env python3
"""L17 figures: coordinate systems, differential elements, and the operators.

    L17-coord-cart.svg, L17-coord-cyl.svg, L17-coord-sph.svg
                           one point P located in Cartesian, cylindrical, and
                           spherical coordinates (panels of a compare frame)
    L17-unit-vectors.svg   rho-hat and phi-hat at two points: they turn with phi
    L17-position-vectors.svg  the source point r′, the field point r, and
                           the separation vector R = r − r′
    L17-step-cyl.svg, L17-step-sph.svg
                           the distance a point moves when one coordinate
                           changes (panels of a compare frame)
    L17-element-cyl.svg, L17-element-sph.svg
                           the cylindrical and spherical volume elements, with
                           the length of each edge (panels of a compare frame)
    L17-gradient.svg       level curves of f = x^2 + y^2 and the gradient, with
                           the point (1, 1) the text evaluates and a step dl
    L17-flux-box.svg       a small box, with F_x entering one face and leaving
                           the opposite face
    L17-tiling-div.svg     cells that fill a volume: a shared face cancels and
                           the outer surface remains
    L17-curl-loop.svg      a small loop in the xy plane and the field on each side
    L17-div-curl.svg       a curvilinear loop, a field with divergence, and a
                           field with curl (wide, three parts)
    L17-tiling-stokes.svg  loops that tile a surface: shared edges cancel and
                           the boundary remains
    L17-stokes-example.svg the quarter-disk contour of the worked example

Color: where a frame colors two quantities, the step equations color the same
terms. The arc a point travels when φ changes is purple and the arc when θ
changes is teal, on every frame that draws them. In the two tiling figures the
boundary that remains is purple and the shared face or edge that cancels is
teal.

Labels are plain Unicode (see CLAUDE.md); the lesson text does the explaining.

    python3 scripts/graphics/l17_figures.py   ->   book/extras/viz/img/L17-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, GRAY, INK = "#004a85", "#0067b9", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the first colored quantity on a frame
TEAL = "#0b6b7d"      # the second
FILL = "#e3edf6"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 15, "text.color": INK})

# Oblique projection: x toward the viewer (down and left), y right, z up.
EX, EY, EZ = np.array([-0.55, -0.42]), np.array([1.0, 0.0]), np.array([0.0, 1.0])


def P(x, y, z):
    return x * EX + y * EY + z * EZ


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def arrow(ax, a, b, color=INK, lw=1.6, ms=14, style="-|>"):
    ax.add_patch(FancyArrowPatch(tuple(a), tuple(b), arrowstyle=style, color=color,
                                 lw=lw, mutation_scale=ms, shrinkA=0, shrinkB=0))


def txt(ax, p, s, color=INK, size=17, ha="center", va="center", italic=True):
    ax.text(p[0], p[1], s, color=color, fontsize=size, ha=ha, va=va,
            fontstyle="italic" if italic else "normal")


def axes3(ax, L=2.6):
    for v, name in ((P(L, 0, 0), "x"), (P(0, L, 0), "y"), (P(0, 0, L), "z")):
        arrow(ax, (0, 0), v, color=GRAY, lw=1.2, ms=11)
        off = v / np.linalg.norm(v) * 0.24
        txt(ax, v + off, name, color=GRAY, size=15)


def stxt(ax, p, base, sub, rest="", color=INK, size=17, ha="center"):
    """base_sub(rest) as three pieces: Unicode has no subscript y."""
    fig = ax.figure
    r = fig.canvas.get_renderer()
    parts = [(base, size, 0.0), (sub, size * 0.7, -size * 0.3), (rest, size, 0.0)]
    ws = []
    for s, fs, _ in parts:
        t = ax.text(0, 0, s, fontsize=fs, fontstyle="italic")
        ws.append(t.get_window_extent(renderer=r).width / fig.dpi * 72 if s else 0.0)
        t.remove()
    total = sum(ws)
    x0 = {"center": -total / 2, "left": 0.0, "right": -total}[ha]
    for (s, fs, dy), w in zip(parts, ws):
        if s:
            ax.annotate(s, p, xytext=(x0, dy), textcoords="offset points", fontsize=fs,
                        color=color, ha="left", va="center", fontstyle="italic")
        x0 += w


def hat(ax, p, letter, color=INK, size=19):
    """A unit-vector symbol: the letter with a caret set above it as its own
    text, because a combining circumflex lands off the glyph in most fonts."""
    ax.text(p[0], p[1], letter, color=color, fontsize=size, ha="center", va="center",
            fontstyle="italic", fontweight="bold")
    ax.annotate("ˆ", p, xytext=(0.5, size * 0.38), textcoords="offset points", color=color,
                fontsize=size, ha="center", va="center")


def curve(ax, pts, **kw):
    q = np.array([P(*p) for p in pts])
    ax.plot(q[:, 0], q[:, 1], **kw)


def blank(ax, xl, yl):
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl)


# ---------------------------------------------------------------------------
X0, Y0, Z0 = 1.2, 1.6, 1.5          # the point P of the three coordinate panels


def coordinates():
    """One point, three ways. The distance ρ from the z axis and the angle φ
    keep their colors in the cylindrical and the spherical panel."""
    x0, y0, z0 = X0, Y0, Z0
    phi = np.arctan2(y0, x0)
    th = np.arccos(z0 / np.sqrt(x0**2 + y0**2 + z0**2))
    for k, name in enumerate(("cart", "cyl", "sph")):
        fig, ax = plt.subplots(figsize=(3.5, 3.35))
        blank(ax, (-1.7, 2.75), (-1.35, 2.85))
        axes3(ax, 2.35)
        pt = P(x0, y0, z0)
        tphi = np.linspace(0, phi, 30)
        if k == 0:
            curve(ax, [(x0, 0, 0), (x0, y0, 0)], color=BLUE, lw=2.0)
            curve(ax, [(0, y0, 0), (x0, y0, 0)], color=BLUE, lw=2.0)
            curve(ax, [(x0, y0, 0), (x0, y0, z0)], color=BLUE, lw=2.0)
            txt(ax, P(x0, y0 / 2, 0) + (0, -0.26), "y", color=NAVY)
            txt(ax, P(x0 / 2, y0, 0) + (0.2, -0.05), "x", color=NAVY, ha="left")
            txt(ax, P(x0, y0, z0 / 2) + (0.15, 0), "z", color=NAVY, ha="left")
        elif k == 1:
            curve(ax, [(0, 0, 0), (x0, y0, 0)], color=PURPLE, lw=2.6)
            curve(ax, [(x0, y0, 0), (x0, y0, z0)], color=BLUE, lw=2.0)
            curve(ax, [(0.75 * np.cos(a), 0.75 * np.sin(a), 0) for a in tphi], color=TEAL, lw=2.2)
            txt(ax, P(x0 / 2, y0 / 2, 0) + (0.12, -0.26), "ρ", color=PURPLE)
            txt(ax, P(0.95, 0.3, 0) + (-0.2, -0.24), "φ", color=TEAL)
            txt(ax, P(x0, y0, z0 / 2) + (0.15, 0), "z", color=NAVY, ha="left")
        else:
            curve(ax, [(0, 0, 0), (x0, y0, z0)], color=BLUE, lw=2.4)
            curve(ax, [(0, 0, 0), (x0, y0, 0)], color=PURPLE, lw=2.0, ls=(0, (4, 2.5)))
            curve(ax, [(x0, y0, 0), (x0, y0, z0)], color=GRAY, lw=1.2, ls="--")
            tt = np.linspace(0, th, 30)
            curve(ax, [(0.9 * np.sin(a) * np.cos(phi), 0.9 * np.sin(a) * np.sin(phi),
                        0.9 * np.cos(a)) for a in tt], color=BLUE, lw=1.8)
            curve(ax, [(0.75 * np.cos(a), 0.75 * np.sin(a), 0) for a in tphi], color=TEAL, lw=2.2)
            txt(ax, P(0.55 * x0, 0.55 * y0, 0.55 * z0) + (0.15, -0.17), "r", color=NAVY)
            txt(ax, P(0.1, 0.25, 1.15) + (0.1, 0.1), "θ", color=NAVY, ha="left")
            txt(ax, P(x0 / 2, y0 / 2, 0) + (0.12, -0.26), "ρ", color=PURPLE)
            txt(ax, P(0.95, 0.3, 0) + (-0.2, -0.24), "φ", color=TEAL)
            txt(ax, P(x0, y0, z0 / 2) + (0.15, 0), "z", color=GRAY, ha="left")
        ax.plot(*pt, "o", color=NAVY, ms=9, zorder=5)
        txt(ax, pt + (0.14, 0.24), "P", color=NAVY, ha="left")
        save(fig, f"L17-coord-{name}.svg")


def unit_vectors():
    fig, ax = plt.subplots(figsize=(5.8, 4.6))
    blank(ax, (-2.35, 2.6), (-0.6, 2.75))
    arrow(ax, (-2.1, 0), (2.4, 0), color=GRAY, lw=1.2, ms=11)
    arrow(ax, (0, -0.4), (0, 2.6), color=GRAY, lw=1.2, ms=11)
    txt(ax, (2.45, -0.27), "x", color=GRAY, size=15)
    txt(ax, (-0.24, 2.55), "y", color=GRAY, size=15)
    for phi, name in ((np.radians(30), "φ₁"), (np.radians(125), "φ₂")):
        p = 1.7 * np.array([np.cos(phi), np.sin(phi)])
        ax.plot([0, p[0]], [0, p[1]], color=GRAY, lw=1.0, ls="--")
        ax.plot(*p, "o", color=NAVY, ms=7)
        rh = 0.8 * np.array([np.cos(phi), np.sin(phi)])
        ph = 0.8 * np.array([-np.sin(phi), np.cos(phi)])
        arrow(ax, p, p + rh, color=PURPLE, lw=2.8, ms=18)
        arrow(ax, p, p + ph, color=TEAL, lw=2.8, ms=18)
        hat(ax, p + rh * 1.3, "ρ", color=PURPLE)
        hat(ax, p + ph * 1.3, "φ", color=TEAL)
        t = np.linspace(0, phi, 30)
        rr = 0.5 if phi < 1 else 0.32
        ax.plot(rr * np.cos(t), rr * np.sin(t), color=GRAY, lw=1.0)
        m = phi / 2
        txt(ax, ((rr + 0.24) * np.cos(m), (rr + 0.24) * np.sin(m)), name, color=GRAY, size=14)
    save(fig, "L17-unit-vectors.svg")


def position_vectors():
    """The source point r′, the field point r, and the separation R = r − r′."""
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    blank(ax, (-0.6, 6.3), (-0.6, 4.0))
    arrow(ax, (-0.4, 0), (6.1, 0), color=GRAY, lw=1.1, ms=10)
    arrow(ax, (0, -0.4), (0, 3.9), color=GRAY, lw=1.1, ms=10)
    txt(ax, (6.1, -0.28), "x", color=GRAY, size=15)
    txt(ax, (-0.25, 3.85), "y", color=GRAY, size=15)
    txt(ax, (-0.2, -0.25), "O", color=GRAY, size=14, italic=False)
    src, obs = np.array([1.3, 2.9]), np.array([5.2, 1.2])
    arrow(ax, (0, 0), src, color=TEAL, lw=2.4, ms=17)
    arrow(ax, (0, 0), obs, color=BLUE, lw=2.4, ms=17)
    arrow(ax, src, obs, color=PURPLE, lw=3.2, ms=22)
    ax.plot(*src, "o", color=TEAL, ms=10, zorder=5)
    ax.plot(*obs, "o", color=NAVY, ms=10, zorder=5)

    def bold(pt, s, color, ha="center"):
        ax.text(pt[0], pt[1], s, color=color, fontsize=19, ha=ha, va="center", fontweight="bold")

    bold((0.32, 1.65), "r′", TEAL)
    bold((2.9, 0.38), "r", NAVY)
    bold((3.45, 2.45), "R", PURPLE)
    txt(ax, (1.3, 3.3), "source point", color=TEAL, size=14, italic=False)
    txt(ax, (5.2, 0.8), "field point", color=NAVY, size=14, italic=False)
    save(fig, "L17-position-vectors.svg")


def step_cyl():
    """Seen from above: a change dφ moves the point along an arc of radius ρ."""
    fig, ax = plt.subplots(figsize=(4.4, 4.2))
    blank(ax, (-0.5, 3.2), (-0.5, 3.1))
    arrow(ax, (-0.3, 0), (3.1, 0), color=GRAY, lw=1.2, ms=11)
    arrow(ax, (0, -0.3), (0, 3.0), color=GRAY, lw=1.2, ms=11)
    txt(ax, (3.1, -0.26), "x", color=GRAY, size=15)
    txt(ax, (-0.24, 2.95), "y", color=GRAY, size=15)
    rho, p0, dp, dr = 2.0, np.radians(28), np.radians(30), 0.7
    e0 = np.array([np.cos(p0), np.sin(p0)]); e1 = np.array([np.cos(p0 + dp), np.sin(p0 + dp)])
    ax.plot([0, rho * e0[0]], [0, rho * e0[1]], color=GRAY, lw=1.3)
    ax.plot([0, rho * e1[0]], [0, rho * e1[1]], color=GRAY, lw=1.3, ls="--")
    t = np.linspace(p0, p0 + dp, 30)
    ax.plot(rho * np.cos(t), rho * np.sin(t), color=PURPLE, lw=3.4, solid_capstyle="round")
    ax.plot(0.75 * np.cos(t), 0.75 * np.sin(t), color=GRAY, lw=1.2)
    ax.plot([rho * e0[0], (rho + dr) * e0[0]], [rho * e0[1], (rho + dr) * e0[1]], color=BLUE, lw=3.0,
            solid_capstyle="round")
    ax.plot(*(rho * e0), "o", color=NAVY, ms=9, zorder=5)
    m = p0 + dp / 2
    txt(ax, (0.98 * np.cos(m), 0.98 * np.sin(m)), "dφ", color=GRAY, size=15)
    txt(ax, 1.05 * e0 + (0.12, -0.24), "ρ", color=GRAY)
    txt(ax, ((rho + 0.2) * np.cos(m + 0.05), (rho + 0.2) * np.sin(m + 0.05)), "ρ dφ", color=PURPLE, ha="left")
    txt(ax, (rho + dr / 2) * e0 + (0.14, -0.26), "dρ", color=NAVY)
    save(fig, "L17-step-cyl.svg")


def sph(r, th, ph):
    return (r * np.sin(th) * np.cos(ph), r * np.sin(th) * np.sin(ph), r * np.cos(th))


def step_sph():
    """A change dθ moves the point along a circle of radius r; a change dφ
    moves it along a horizontal circle of radius r sinθ."""
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    blank(ax, (-1.9, 4.9), (-1.2, 3.7))
    for v, name in ((P(2.2, 0, 0), "x"), (P(0, 2.9, 0), "y"), (P(0, 0, 3.2), "z")):
        arrow(ax, (0, 0), v, color=GRAY, lw=1.2, ms=11)
        txt(ax, v + v / np.linalg.norm(v) * 0.24, name, color=GRAY, size=15)
    r, th, ph, dth, dph, dr = 3.0, np.radians(42), np.radians(66), np.radians(26), np.radians(40), 0.75
    curve(ax, [(0, 0, 0), sph(r, th, ph)], color=GRAY, lw=1.3)
    tt = np.linspace(0, th, 30)
    curve(ax, [sph(0.9, a, ph) for a in tt], color=GRAY, lw=1.2)
    curve(ax, [(0, 0, r * np.cos(th)), sph(r, th, ph)], color=GRAY, lw=1.2, ls="--")
    curve(ax, [sph(r, a, ph) for a in np.linspace(th, th + dth, 30)], color=TEAL, lw=3.4,
          solid_capstyle="round")
    curve(ax, [sph(r, th, a) for a in np.linspace(ph, ph + dph, 30)], color=PURPLE, lw=3.4,
          solid_capstyle="round")
    curve(ax, [sph(r, th, ph), sph(r + dr, th, ph)], color=BLUE, lw=3.0, solid_capstyle="round")
    pt = P(*sph(r, th, ph))
    ax.plot(*pt, "o", color=NAVY, ms=9, zorder=5)
    txt(ax, P(*sph(1.9, th, ph)) + (-0.2, 0.14), "r", color=GRAY)
    txt(ax, P(*sph(1.15, th / 2, ph)) + (0.05, 0.12), "θ", color=GRAY, size=15)
    txt(ax, P(0, 0, r * np.cos(th)) + (-0.14, 0.02), "r sinθ", color=GRAY, size=15, ha="right")
    txt(ax, P(*sph(r + dr, th, ph)) + (-0.12, 0.2), "dr", color=NAVY, ha="right")
    txt(ax, P(*sph(r, th + dth * 0.7, ph)) + (0.2, -0.05), "r dθ", color=TEAL, ha="left")
    txt(ax, P(*sph(r, th, ph + dph)) + (0.14, 0.04), "r sinθ dφ", color=PURPLE, ha="left")
    save(fig, "L17-step-sph.svg")


def element_cyl():
    fig, ax = plt.subplots(figsize=(4.8, 4.4))
    blank(ax, (-1.75, 3.3), (-1.35, 3.2))
    axes3(ax, 2.6)
    r0, dr, p0, dp, z0, dz = 1.2, 0.9, np.radians(68), np.radians(40), 0.8, 1.0
    t = np.linspace(p0, p0 + dp, 30)

    def cyl(r, a, z):
        return (r * np.cos(a), r * np.sin(a), z)

    # The phi = p0 end face, the outer face, and the top all face the viewer.
    end = [P(*cyl(r0, p0, z0)), P(*cyl(r0 + dr, p0, z0)),
           P(*cyl(r0 + dr, p0, z0 + dz)), P(*cyl(r0, p0, z0 + dz))]
    side_outer = [P(*cyl(r0 + dr, a, z0)) for a in t] + [P(*cyl(r0 + dr, a, z0 + dz)) for a in t[::-1]]
    top = [P(*cyl(r0 + dr, a, z0 + dz)) for a in t] + [P(*cyl(r0, a, z0 + dz)) for a in t[::-1]]
    for f in (end, side_outer, top):
        ax.add_patch(Polygon(f, closed=True, fc=FILL, ec=NAVY, lw=1.4, alpha=0.95))
    curve(ax, [(0, 0, 0), cyl(r0, p0, 0)], color=GRAY, lw=0.9, ls="--")
    curve(ax, [cyl(r0, p0, 0), cyl(r0, p0, z0)], color=GRAY, lw=0.9, ls="--")
    curve(ax, [cyl(r0 + dr, a, z0) for a in t], color=PURPLE, lw=3.4, solid_capstyle="round")
    a = P(*cyl(r0 + dr / 2, p0, z0)); txt(ax, a + (-0.14, -0.26), "dρ", color=NAVY)
    a = P(*cyl(r0 + dr, p0 + dp / 2, z0)); txt(ax, a + (0.16, -0.3), "ρ dφ", color=PURPLE)
    a = P(*cyl(r0 + dr, p0 + dp, z0 + dz / 2)); txt(ax, a + (0.16, 0), "dz", color=NAVY, ha="left")
    save(fig, "L17-element-cyl.svg")


def element_sph():
    fig, ax = plt.subplots(figsize=(4.8, 4.4))
    blank(ax, (-1.75, 3.9), (-1.35, 3.5))
    axes3(ax, 2.6)
    R0, dR, t0, dt, q0, dq = 1.5, 0.8, np.radians(35), np.radians(30), np.radians(68), np.radians(40)
    tt = np.linspace(t0, t0 + dt, 30)
    qq = np.linspace(q0, q0 + dq, 30)
    outer = ([P(*sph(R0 + dR, t0, q)) for q in qq] + [P(*sph(R0 + dR, th, q0 + dq)) for th in tt]
             + [P(*sph(R0 + dR, t0 + dt, q)) for q in qq[::-1]] + [P(*sph(R0 + dR, th, q0)) for th in tt[::-1]])
    # The phi = q0 end face shows the dr and r dθ edges; it faces the viewer.
    endq = ([P(*sph(r, t0, q0)) for r in (R0, R0 + dR)] + [P(*sph(R0 + dR, th, q0)) for th in tt]
            + [P(*sph(r, t0 + dt, q0)) for r in (R0 + dR, R0)] + [P(*sph(R0, th, q0)) for th in tt[::-1]])
    for f in (endq, outer):
        ax.add_patch(Polygon(f, closed=True, fc=FILL, ec=NAVY, lw=1.4, alpha=0.95))
    curve(ax, [(0, 0, 0), sph(R0, t0 + dt, q0)], color=GRAY, lw=0.9, ls="--")
    curve(ax, [sph(R0 + dR, th, q0 + dq) for th in tt], color=TEAL, lw=3.4, solid_capstyle="round")
    curve(ax, [sph(R0 + dR, t0, q) for q in qq], color=PURPLE, lw=3.4, solid_capstyle="round")
    a = P(*sph(R0 + dR / 2, t0 + dt, q0)); txt(ax, a + (-0.06, -0.28), "dr", color=NAVY)
    a = P(*sph(R0 + dR, t0 + dt / 2, q0 + dq)); txt(ax, a + (0.22, -0.05), "r dθ", color=TEAL, ha="left")
    a = P(*sph(R0 + dR, t0, q0 + dq / 2)); txt(ax, a + (0.25, 0.42), "r sinθ dφ", color=PURPLE)
    save(fig, "L17-element-sph.svg")


def gradient():
    fig, ax = plt.subplots(figsize=(5.2, 5.0))
    blank(ax, (-2.5, 2.65), (-2.5, 2.65))
    arrow(ax, (-2.4, 0), (2.55, 0), color=GRAY, lw=1.0, ms=10)
    arrow(ax, (0, -2.4), (0, 2.55), color=GRAY, lw=1.0, ms=10)
    txt(ax, (2.55, -0.22), "x", color=GRAY, size=15)
    txt(ax, (-0.22, 2.55), "y", color=GRAY, size=15)
    for k in (1, 2):
        ax.plot([k, k], [-0.06, 0.06], color=GRAY, lw=1.0)
        ax.plot([-0.06, 0.06], [k, k], color=GRAY, lw=1.0)
        txt(ax, (k, -0.24), str(k), color=GRAY, size=12, italic=False)
        txt(ax, (-0.2, k), str(k), color=GRAY, size=12, italic=False)
    t = np.linspace(0, 2 * np.pi, 200)
    for c in (1, 2, 3, 4):                      # f = x^2 + y^2 in equal steps
        r = np.sqrt(c)
        ax.plot(r * np.cos(t), r * np.sin(t), color=GRAY, lw=1.0)
    g = np.linspace(-1.6, 1.6, 5)
    for x in g:
        for y in g:
            # the small arrows fill in the gradient field away from the three
            # marked points, which sit in three of the quadrants
            if (abs(x) < 1e-9 and abs(y) < 1e-9) or not (x < -0.5 and y < -0.5 or abs(x) < 1e-9 or abs(y) < 1e-9):
                continue
            arrow(ax, (x, y), (x + 0.16 * x, y + 0.16 * y), color=BLUE, lw=1.5, ms=10)

    # Three steps dl of equal length, each from a point on the level curve
    # f = 2, where the gradient has the same size (Neil, 2026-12-29: "why does
    # dl point in the direction it does?"). One step for each claim on the
    # slide: along the gradient (largest df), at an angle α (df falls by
    # cos α), and along the level curve (df = 0). dl is purple and the
    # gradient teal, as in Lessons 18 and 22.
    def dl_label(p, ha_split=0.0):
        ax.text(p[0], p[1], "d", color=PURPLE, fontsize=17, ha="right", va="center", fontstyle="italic")
        ax.text(p[0], p[1], "l", color=PURPLE, fontsize=17, ha="left", va="center", fontweight="bold")

    L, G = 0.85, 1.0                      # lengths of dl and of the drawn gradient
    for ang, al, note, npos in ((135, 0, "α = 0\ndf largest", (-1.2, 2.33)),
                                (45, 50, None, None),
                                (-45, 90, "α = 90°\ndf = 0", (1.6, -2.2))):
        th = np.radians(ang)
        p = np.array([np.sqrt(2) * np.cos(th), np.sqrt(2) * np.sin(th)])
        u = np.array([np.cos(th), np.sin(th)])                      # along the gradient
        d = np.array([np.cos(th + np.radians(al)), np.sin(th + np.radians(al))])
        arrow(ax, p, p + G * u, color=TEAL, lw=3.0, ms=18)
        # a step along the gradient is drawn beside it, not on top of it
        off = 0.13 * np.array([-u[1], u[0]]) if al == 0 else np.zeros(2)
        arrow(ax, p + off, p + off + L * d, color=PURPLE, lw=2.6, ms=16)
        ax.plot([p[0]], [p[1]], "o", color=NAVY, ms=8, zorder=5)
        if note:
            ax.text(npos[0], npos[1], note, color=GRAY, fontsize=12.5, ha="center", va="center",
                    linespacing=1.25)
        if al == 50:
            a = np.linspace(th, th + np.radians(al), 20)
            ax.plot(p[0] + 0.5 * np.cos(a), p[1] + 0.5 * np.sin(a), color=GRAY, lw=1.2)
            m = th + np.radians(al) / 2
            txt(ax, p + 0.7 * np.array([np.cos(m), np.sin(m)]), "α", color=GRAY, size=15)
            txt(ax, p + (G + 0.28) * u + (0.05, 0), "∇f", color=TEAL)
            dl_label(p + (L + 0.24) * d)
    save(fig, "L17-gradient.svg")


def flux_box():
    # Its own view, x to the right and y into the page, so F_x runs left to right.
    def Q(x, y, z):
        return np.array([x + 0.55 * y, 0.42 * y + z])

    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    blank(ax, (-1.9, 4.9), (-0.7, 2.5))
    a, b, c = 1.8, 1.4, 1.3
    V = [(0, 0, 0), (a, 0, 0), (a, b, 0), (0, b, 0), (0, 0, c), (a, 0, c), (a, b, c), (0, b, c)]
    for face in ([0, 3, 7, 4], [1, 2, 6, 5]):
        ax.add_patch(Polygon([Q(*V[i]) for i in face], closed=True, fc=FILL, ec="none", alpha=0.8))
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4),
                 (0, 4), (1, 5), (2, 6), (3, 7)]:
        hidden = 3 in (i, j) and not ({i, j} & {1, 5, 6})
        ax.plot(*zip(Q(*V[i]), Q(*V[j])), color=NAVY, lw=1.0 if hidden else 1.5,
                ls="--" if hidden else "-")
    y0, z0 = b / 2, c / 2
    arrow(ax, Q(-1.5, y0, z0), Q(0, y0, z0), color=TEAL, lw=3.0, ms=18)
    arrow(ax, Q(a, y0, z0), Q(a + 1.5, y0, z0), color=PURPLE, lw=3.0, ms=18)
    stxt(ax, Q(-0.85, y0, z0) + (0, 0.4), "F", "x", "(x)", color=TEAL)
    stxt(ax, Q(a + 1.3, y0, z0) + (0.25, 0.42), "F", "x", "(x + Δx)", color=PURPLE)
    txt(ax, Q(a / 2, 0, 0) + (0, -0.28), "Δx", color=NAVY)
    txt(ax, Q(a, b / 2, 0) + (0.2, -0.1), "Δy", color=NAVY, ha="left")
    txt(ax, Q(0, 0, 0.3) + (-0.15, 0), "Δz", color=NAVY, ha="right")
    save(fig, "L17-flux-box.svg")


def tiling_div():
    """Cells that fill a volume. The flux through a shared face leaves one
    cell and enters its neighbor; the faces on the outer surface S have no
    neighbor."""
    fig, ax = plt.subplots(figsize=(5.8, 4.4))
    blank(ax, (-0.9, 5.7), (-0.9, 4.1))
    w, h = 1.6, 1.6
    for i in range(3):
        for j in range(2):
            ax.add_patch(Polygon([(i * w, j * h), (i * w + w, j * h), (i * w + w, j * h + h), (i * w, j * h + h)],
                                 closed=True, fc=FILL, ec=NAVY, lw=1.2))
    ax.add_patch(Polygon([(0, 0), (3 * w, 0), (3 * w, 2 * h), (0, 2 * h)], closed=True, fc="none",
                         ec=PURPLE, lw=3.0))
    for i in range(3):
        xm = i * w + w / 2
        arrow(ax, (xm, 2 * h), (xm, 2 * h + 0.55), color=PURPLE, lw=2.2, ms=15)
        arrow(ax, (xm, 0), (xm, -0.55), color=PURPLE, lw=2.2, ms=15)
    for j in range(2):
        ym = j * h + h / 2
        arrow(ax, (0, ym), (-0.55, ym), color=PURPLE, lw=2.2, ms=15)
        arrow(ax, (3 * w, ym), (3 * w + 0.55, ym), color=PURPLE, lw=2.2, ms=15)
    ax.plot([w, w], [h, 2 * h], color=TEAL, lw=3.4)
    arrow(ax, (w - 0.5, 1.5 * h), (w + 0.5, 1.5 * h), color=TEAL, lw=2.6, ms=17)
    txt(ax, (0.42, 1.5 * h + 0.42), "1", color=NAVY, italic=False)
    txt(ax, (2 * w - 0.42, 1.5 * h + 0.42), "2", color=NAVY, italic=False)
    txt(ax, (3 * w + 0.3, 2 * h + 0.3), "S", color=PURPLE)
    save(fig, "L17-tiling-div.svg")


def tiling_stokes():
    """Loops that tile a surface, all traversed the same way. A shared edge
    is traveled once in each direction; the boundary C has no neighbor."""
    fig, ax = plt.subplots(figsize=(5.0, 4.8))
    blank(ax, (-0.5, 4.6), (-0.4, 4.3))
    s = 1.8
    for i in range(2):
        for j in range(2):
            x0, y0 = 0.2 + i * s, 0.1 + j * s
            ax.add_patch(Polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)],
                                 closed=True, fc=FILL, ec="none"))
            g = 0.2
            sq = [(x0 + g, y0 + g), (x0 + s - g, y0 + g), (x0 + s - g, y0 + s - g), (x0 + g, y0 + s - g)]
            for k in range(4):
                a, b = np.array(sq[k]), np.array(sq[(k + 1) % 4])
                inner = (k == 1 and i == 0) or (k == 3 and i == 1) or (k == 2 and j == 0) or (k == 0 and j == 1)
                arrow(ax, a + 0.2 * (b - a), a + 0.8 * (b - a), color=TEAL if inner else PURPLE,
                      lw=2.0 if inner else 2.6, ms=14)
    ax.add_patch(Polygon([(0.2, 0.1), (0.2 + 2 * s, 0.1), (0.2 + 2 * s, 0.1 + 2 * s), (0.2, 0.1 + 2 * s)],
                         closed=True, fc="none", ec=PURPLE, lw=3.0))
    txt(ax, (0.2 + 2 * s + 0.3, 0.1 + 2 * s + 0.05), "C", color=PURPLE)
    txt(ax, (0.2 + s / 2, 0.1 + s / 2), "S", color=NAVY)
    save(fig, "L17-tiling-stokes.svg")


def curl_loop():
    fig, ax = plt.subplots(figsize=(6.0, 4.9))
    blank(ax, (-0.6, 5.9), (-0.8, 3.6))
    arrow(ax, (-0.4, 0), (4.6, 0), color=GRAY, lw=1.1, ms=10)
    arrow(ax, (0, -0.6), (0, 3.4), color=GRAY, lw=1.1, ms=10)
    txt(ax, (4.6, -0.26), "x", color=GRAY, size=15)
    txt(ax, (-0.26, 3.35), "y", color=GRAY, size=15)
    x0, y0, a, b = 1.75, 0.8, 2.0, 1.7
    ax.add_patch(Polygon([(x0, y0), (x0 + a, y0), (x0 + a, y0 + b), (x0, y0 + b)], closed=True,
                         fc=FILL, ec="none"))
    sides = [((x0, y0), (x0 + a, y0), ("x", "(y)"), (0, -0.36), TEAL),
             ((x0 + a, y0), (x0 + a, y0 + b), ("y", "(x + Δx)"), (0.18, 0), PURPLE),
             ((x0 + a, y0 + b), (x0, y0 + b), ("x", "(y + Δy)"), (0, 0.36), TEAL),
             ((x0, y0 + b), (x0, y0), ("y", "(x)"), (-0.18, 0), PURPLE)]
    for (p, q, lbl, off, col) in sides:
        p, q = np.array(p), np.array(q)
        ax.plot(*zip(p, q), color=col, lw=2.6)
        arrow(ax, p + 0.35 * (q - p), p + 0.65 * (q - p), color=col, lw=2.6, ms=18)
        m = (p + q) / 2 + off
        ha = "left" if off[0] > 0 else "right" if off[0] < 0 else "center"
        stxt(ax, m, "F", lbl[0], lbl[1], color=col, size=17, ha=ha)
    txt(ax, (x0 + a / 2, y0 + b / 2), "Δs = Δx Δy", color=GRAY, size=14, italic=False)
    save(fig, "L17-curl-loop.svg")


def div_curl():
    """Three parts for the three captions under it: a loop on curved
    coordinate lines, a field that spreads, and a field that circulates."""
    fig, axs = plt.subplots(1, 3, figsize=(15.0, 2.7))
    ax = axs[0]
    blank(ax, (-0.5, 4.6), (-0.75, 2.75))
    r0, r1, a0, a1 = 2.2, 3.6, np.radians(22), np.radians(58)
    c = np.array([-1.2, -1.3])
    t = np.linspace(a0, a1, 40)

    def pol(r, a):
        return c + r * np.array([np.cos(a), np.sin(a)])

    patch = [pol(r0, a) for a in t] + [pol(r1, a) for a in t[::-1]]
    ax.add_patch(Polygon(patch, closed=True, fc=FILL, ec=NAVY, lw=2.2))
    arrow(ax, pol(r0 + 0.5, a0), pol(r1 - 0.4, a0), color=NAVY, lw=2.2, ms=16)
    arrow(ax, pol(r1, a0 + 0.22), pol(r1, a0 + 0.36) + (-0.02, 0.02), color=NAVY, lw=2.2, ms=16)
    arrow(ax, pol(r1 - 0.5, a1), pol(r0 + 0.4, a1), color=NAVY, lw=2.2, ms=16)
    arrow(ax, pol(r0, a1 - 0.22), pol(r0, a1 - 0.36), color=NAVY, lw=2.2, ms=16)
    txt(ax, pol((r0 + r1) / 2, a0) + (0.25, -0.3), "h₁Δu₁", color=NAVY)
    txt(ax, pol(r1, (a0 + a1) / 2) + (0.3, 0.22), "h₂Δu₂", color=NAVY, ha="left")
    g = np.linspace(-1.6, 1.6, 7)
    X, Y = np.meshgrid(g, g)
    for ax, (U, V), col in ((axs[1], (X, Y), PURPLE), (axs[2], (-Y, X), TEAL)):
        blank(ax, (-2.0, 2.0), (-2.0, 2.0))
        ax.quiver(X, Y, U, V, color=col, angles="xy", scale_units="xy", scale=4.2,
                  width=0.011, headwidth=4)
    fig.subplots_adjust(wspace=0.02, left=0.0, right=1.0)
    save(fig, "L17-div-curl.svg")


def stokes_example():
    fig, ax = plt.subplots(figsize=(5.4, 5.0))
    blank(ax, (-0.6, 2.95), (-0.6, 2.85))
    arrow(ax, (-0.3, 0), (2.85, 0), color=GRAY, lw=1.1, ms=10)
    arrow(ax, (0, -0.3), (0, 2.75), color=GRAY, lw=1.1, ms=10)
    txt(ax, (2.85, -0.2), "x", color=GRAY, size=15)
    txt(ax, (-0.2, 2.7), "y", color=GRAY, size=15)
    t = np.linspace(0, np.pi / 2, 60)
    ax.fill(np.r_[0, 2 * np.cos(t)], np.r_[0, 2 * np.sin(t)], color=FILL)
    ax.plot([0, 2], [0, 0], color=NAVY, lw=3.0)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=PURPLE, lw=3.0)
    ax.plot([0, 0], [0, 2], color=TEAL, lw=3.0)
    arrow(ax, (0.8, 0), (1.25, 0), color=NAVY, lw=3.0, ms=18)
    m = np.pi / 4
    arrow(ax, (2 * np.cos(m - 0.1), 2 * np.sin(m - 0.1)), (2 * np.cos(m + 0.1), 2 * np.sin(m + 0.1)),
          color=PURPLE, lw=3.0, ms=18)
    arrow(ax, (0, 1.25), (0, 0.8), color=TEAL, lw=3.0, ms=18)
    txt(ax, (1.0, 0.2), "1", color=NAVY, italic=False)
    txt(ax, (2.24 * np.cos(m), 2.24 * np.sin(m)), "2", color=PURPLE, italic=False)
    txt(ax, (-0.2, 1.0), "3", color=TEAL, italic=False)
    ax.plot([2, 2], [-0.07, 0.07], color=GRAY, lw=1.0)
    txt(ax, (2.0, -0.24), "ρ = 2", color=GRAY, size=14)
    txt(ax, (0.8, 0.75), "S", color=NAVY)
    save(fig, "L17-stokes-example.svg")


if __name__ == "__main__":
    coordinates()
    unit_vectors()
    position_vectors()
    step_cyl()
    step_sph()
    element_cyl()
    element_sph()
    gradient()
    flux_box()
    tiling_div()
    curl_loop()
    div_curl()
    tiling_stokes()
    stokes_example()
