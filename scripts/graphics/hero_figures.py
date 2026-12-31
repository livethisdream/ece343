#!/usr/bin/env python3
"""Title-page hero figures: one picture per lesson, for the right half of the
title frame.

Neil, 2026-12-24, on what a title page is for: "should it have an image for
eye candy? I think yes", and of the three ways to get one, "Purpose-made hero
figure". A hero is drawn to be looked at while cadets walk in, so it carries
no labels, no axes, and no caption. It shows the lesson's subject in the
lesson's own drawing style and colors: blue for the thing itself, purple and
teal where two things need telling apart.

    python scripts/graphics/hero_figures.py          # all
    python scripts/graphics/hero_figures.py L02      # one

Output: book/extras/viz/img/LNN-hero.svg, transparent, so it sits on the
light and the dark page alike. Use mid-tones; a near-black or near-white
stroke disappears on one of the two.
"""
from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402
from l03_figures import resistor, inductor, capacitor  # noqa: E402

BLUE = "#2f7fc4"      # mid blue: reads on white and on the dark page
PURPLE = "#a04f93"
TEAL = "#1f8a9c"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none"})


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.02, transparent=True)
    plt.close(fig)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def l02():
    """Lesson 2, fields: the field lines of two opposite charges."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    d = 0.9
    box = 2.6

    def field(p):
        e = np.zeros(2)
        for q, cx in ((1, -d), (-1, d)):
            r = p - np.array([cx, 0.0])
            e += q * r / (np.hypot(*r) ** 3 + 1e-12)
        return e / np.hypot(*e)

    # One polyline per field line, traced from the positive charge. A stream
    # plot colored by an array writes every segment as its own path (11 MB).
    for th in np.linspace(0, 2 * np.pi, 28, endpoint=False) + np.pi / 28:
        p = np.array([-d + 0.17 * np.cos(th), 0.17 * np.sin(th)])
        pts = [p]
        for _ in range(4000):
            k1 = field(p); k2 = field(p + 0.01 * k1)
            p = p + 0.02 * k2
            pts.append(p)
            if np.hypot(p[0] - d, p[1]) < 0.17 or max(abs(p)) > box:
                break
        pts = np.array(pts)[::4]
        closed = max(abs(pts[-1])) < box
        m = len(pts) // 2 if closed else int(len(pts) * 0.45)
        # A line that leaves the picture has a mirror image that arrives at the
        # negative charge from outside; draw it too, with its arrow reversed.
        for sx in ((1,) if closed else (1, -1)):
            ax.plot(sx * pts[:, 0], pts[:, 1], color=BLUE, lw=1.5, alpha=0.75,
                    solid_capstyle="round")
            head, tail = (pts[m + 1], pts[m]) if sx == 1 else (pts[m], pts[m + 1])
            ax.annotate("", xy=(sx * head[0], head[1]), xytext=(sx * tail[0], tail[1]),
                        arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0, mutation_scale=15))
    ax.add_patch(Circle((-d, 0), 0.16, fc=PURPLE, ec="none", zorder=5))
    ax.add_patch(Circle((d, 0), 0.16, fc=TEAL, ec="none", zorder=5))
    ax.set_xlim(-box, box); ax.set_ylim(-box, box)
    save(fig, "L02-hero.svg")


def l03():
    """Lesson 3, the lumped-element model: a wave on a line that resolves,
    section by section, into a ladder of small circuits."""
    fig, ax = plt.subplots(figsize=(7.4, 5.2))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb, n, w = 2.1, 0.0, 3, 3.2
    for k in range(n):
        a = 0.5 + 0.5 * k / (n - 1)            # the ladder comes into focus
        c = to_rgba(BLUE, a)
        x0 = k * w
        # series branch: resistance, then inductance
        ax.plot([x0, x0 + 0.2], [yt, yt], color=c, lw=2.2)
        resistor(ax, x0 + 0.2, yt, x0 + 0.85, yt, n=4, amp=0.17, lw=2.2, color=to_rgba(PURPLE, a))
        ax.plot([x0 + 0.85, x0 + 1.0], [yt, yt], color=c, lw=2.2)
        inductor(ax, x0 + 1.0, x0 + 1.7, yt, n=4, lw=2.2, color=to_rgba(TEAL, a))
        ax.plot([x0 + 1.7, x0 + w], [yt, yt], color=c, lw=2.2)
        ax.plot([x0, x0 + w], [yb, yb], color=c, lw=2.2)
        # shunt branches: conductance, then capacitance
        xg, xc = x0 + 2.1, x0 + 2.8
        ax.plot([xg, xg], [yt, yt - 0.55], color=c, lw=2.2)
        ax.plot([xg, xg], [yb, yb + 0.55], color=c, lw=2.2)
        resistor(ax, xg, yb + 0.55, xg, yt - 0.55, n=4, amp=0.17, lw=2.2, color=to_rgba(PURPLE, a))
        capacitor(ax, xc, yb, yt, gap=0.18, w=0.22, lw=2.2, color=to_rgba(TEAL, a))
    # the traveling wave the ladder carries, fading the other way
    xs = np.linspace(0, n * w, 601)
    ys = yt + 2.3 + 1.2 * np.sin(2 * np.pi * xs / 4.8)
    for i in range(0, 600, 15):                 # 40 short runs, each a shade fainter
        a = 1.0 - 0.6 * xs[i] / (n * w)
        ax.plot(xs[i:i + 16], ys[i:i + 16], color=to_rgba(BLUE, a), lw=3.6, solid_capstyle="butt")
    ax.set_xlim(-0.15, n * w + 0.15); ax.set_ylim(-0.4, yt + 3.7)
    save(fig, "L03-hero.svg")


def l04():
    """Lesson 4, the wave equation: its two solutions. Each row is one instant.
    The upper wave travels toward the load and the lower one back toward the
    source, and each decays in its own direction of travel."""
    fig, ax = plt.subplots(figsize=(6.6, 6.0))
    ax.axis("off")
    z = np.linspace(0, 3, 240)
    rows, gap = 6, 1.0
    for k in range(rows):
        a = 0.5 + 0.5 * k / (rows - 1)          # later instants are stronger
        t = 0.09 * k
        fwd = np.exp(-0.42 * z) * np.cos(2 * np.pi * (t - z))
        bwd = np.exp(-0.42 * (3 - z)) * np.cos(2 * np.pi * (t + z))
        ax.plot(z, 0.62 * fwd + (2 * rows - k) * gap, color=to_rgba(PURPLE, a), lw=3.2,
                solid_capstyle="round")
        ax.plot(z, 0.62 * bwd + (rows - k) * gap, color=to_rgba(TEAL, a), lw=3.2,
                solid_capstyle="round")
    # one crest of each wave, followed from row to row
    ks = np.arange(rows)
    zf = 0.35 + 0.09 * ks
    ax.plot(zf, 0.62 * np.exp(-0.42 * zf) + (2 * rows - ks) * gap, "o", ms=7, color=BLUE)
    zb = 2.65 - 0.09 * ks
    ax.plot(zb, 0.62 * np.exp(-0.42 * (3 - zb)) + (rows - ks) * gap, "o", ms=7, color=BLUE)
    ax.set_xlim(-0.05, 3.05); ax.set_ylim(0.2, 2 * rows * gap + 0.8)
    save(fig, "L04-hero.svg")


def l05():
    """Lesson 5, wave propagation: one decaying wave at successive instants,
    each row a little later, so the crests run down the page at the phase
    velocity."""
    fig, ax = plt.subplots(figsize=(6.4, 6.0))
    ax.axis("off")
    z = np.linspace(0, 1, 260)
    rows, cycles, step = 13, 2.6, 0.085
    env = np.exp(-1.1 * z)
    for k in range(rows):
        y0 = -k
        ph = 2 * np.pi * (cycles * z - step * k)
        ax.plot(z, y0 + 0.95 * env * np.cos(ph), color=to_rgba(BLUE, 0.55 + 0.45 * k / (rows - 1)),
                lw=2.2, solid_capstyle="round")
    # two crests followed from row to row, and the envelope on the last row
    for n, col in ((0, PURPLE), (1, TEAL)):
        zc = np.array([(n + step * k) / cycles for k in range(rows)])
        yc = -np.arange(rows) + 0.95 * np.exp(-1.1 * zc)
        ax.plot(zc, yc, color=col, lw=2.4, alpha=0.9, solid_capstyle="round")
        ax.plot(zc, yc, "o", ms=6.5, color=col)
    ax.set_xlim(-0.02, 1.02); ax.set_ylim(-rows - 0.1, 1.2)
    save(fig, "L05-hero.svg")


def l06():
    """Lesson 6, reflection and VSWR: a wave on a line and its reflection from
    the load add to a standing wave. Snapshots of the voltage through one
    period fill the envelope they never leave."""
    fig, ax = plt.subplots(figsize=(7.0, 5.4))
    ax.axis("off")
    g = 0.5                                   # |Γ|, a real load larger than Z0
    z = np.linspace(-1.5, 0, 400)             # wavelengths; the load is at 0
    bz = 2 * np.pi * z
    v = np.exp(-1j * bz) + g * np.exp(1j * bz)
    for k, wt in enumerate(np.linspace(0, 2 * np.pi, 16, endpoint=False)):
        ax.plot(z, (v * np.exp(1j * wt)).real, color=to_rgba(BLUE, 0.3 + 0.035 * k), lw=1.6)
    env = np.abs(v)
    ax.plot(z, env, color=PURPLE, lw=3.4, solid_capstyle="round")
    ax.plot(z, -env, color=PURPLE, lw=3.4, solid_capstyle="round")
    ax.plot([0.012, 0.012], [-1.85, 1.85], color=TEAL, lw=7, solid_capstyle="round")   # the load
    ax.set_xlim(-1.52, 0.04); ax.set_ylim(-1.95, 1.95)
    save(fig, "L06-hero.svg")


def l07():
    """Lesson 7, terminated lines: the input impedance along a line. The
    resistance and the reactance a source would see swing as the input moves
    away from the load, and repeat every half wavelength."""
    fig, ax = plt.subplots(figsize=(7.0, 5.6))
    ax.axis("off")
    d = np.linspace(0, 1.25, 900)                 # wavelengths back from the load
    t = np.tan(2 * np.pi * d)
    z = (3 + 1j * t) / (1 + 3j * t)               # a 150 ohm load on a 50 ohm line
    x = -d
    ax.plot([x[-1], 0], [0, 0], color=to_rgba(BLUE, 0.35), lw=1.4)
    ax.plot(x, z.real, color=PURPLE, lw=3.6, solid_capstyle="round")
    ax.plot(x, z.imag, color=TEAL, lw=3.6, solid_capstyle="round")
    # the line itself, and its load
    for y in (-2.2, -2.75):
        ax.plot([x[-1], 0], [y, y], color=BLUE, lw=4.2, solid_capstyle="butt")
    ax.plot([0.012, 0.012], [-2.95, -2.0], color=BLUE, lw=9, solid_capstyle="round")
    for k in range(6):                            # every quarter wavelength
        ax.plot([-0.25 * k] * 2, [-1.85, 3.15], color=to_rgba(BLUE, 0.28), lw=1.2)
    ax.set_xlim(-1.27, 0.05); ax.set_ylim(-3.05, 3.25)
    save(fig, "L07-hero.svg")



def l09():
    """Lesson 9, stub matching: a stub across the line cancels the reflection.
    Between the stub and the load the voltage is a standing wave; on the
    source side of the stub it is one traveling wave of constant amplitude."""
    fig, ax = plt.subplots(figsize=(7.0, 5.6))
    ax.set_aspect("equal"); ax.axis("off")
    lam, g = 2.0, 0.5                         # wavelength; |Γ| of a real load above Z0
    xe = 8.0                                  # the load
    xs = xe - lam * (1 / 6 + 1.5)             # a point where y = 1 + jb
    beta = 2 * np.pi / lam
    x = np.linspace(0, xe, 500)
    right = np.exp(-1j * beta * (x - xe)) + g * np.exp(1j * beta * (x - xe))
    vj = np.exp(-1j * beta * (xs - xe)) + g * np.exp(1j * beta * (xs - xe))
    v = np.where(x < xs, vj * np.exp(-1j * beta * (x - xs)), right) / abs(vj)
    y0, a = 3.1, 0.95
    for k, wt in enumerate(np.linspace(0, 2 * np.pi, 12, endpoint=False)):
        ax.plot(x, y0 + a * (v * np.exp(1j * wt)).real, color=to_rgba(BLUE, 0.3 + 0.04 * k), lw=1.5)
    for s in (1, -1):
        ax.plot(x, y0 + s * a * np.abs(v), color=PURPLE, lw=3.2, solid_capstyle="round")
    # the line, the load, and the shorted stub
    for y in (0.0, 0.7):
        ax.plot([0, xe], [y, y], color=BLUE, lw=4.5, solid_capstyle="butt")
    ax.plot([xe, xe], [-0.15, 0.85], color=BLUE, lw=9, solid_capstyle="round")
    for dx in (-0.35, 0.35):
        ax.plot([xs + dx, xs + dx], [0.0 if dx > 0 else -0.0, -2.6], color=TEAL, lw=4.5,
                solid_capstyle="butt")
    ax.plot([xs - 0.41, xs + 0.41], [-2.6, -2.6], color=TEAL, lw=4.5, solid_capstyle="butt")
    ax.set_xlim(-0.1, xe + 0.3); ax.set_ylim(-2.9, y0 + 1.9)
    save(fig, "L09-hero.svg")



def l08():
    """Lesson 8, impedance matching: the reflection coefficient of a load
    turns around the origin as we move down the line, until it meets the
    curve on which the resistance equals that of the line."""
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 241)
    for r, a in ((0.2, 0.28), (0.4, 0.34), (0.8, 0.46), (1.0, 0.9)):
        ax.plot(r * np.cos(t), r * np.sin(t), color=to_rgba(BLUE, a), lw=3.2 if r == 1.0 else 1.6)
    ax.plot([-1, 1], [0, 0], color=to_rgba(BLUE, 0.4), lw=1.6)
    g = 0.6
    ax.plot(g * np.cos(t), g * np.sin(t), color=to_rgba(PURPLE, 0.45), lw=2.2)
    ax.plot(0.5 + 0.5 * np.cos(t), 0.5 * np.sin(t), color=TEAL, lw=3.4)
    # from the load, clockwise, to the first point with a resistance of 1
    a0, a1 = np.radians(152), np.arccos(g)
    arc = np.linspace(a0, a1, 80)
    ax.plot(g * np.cos(arc), g * np.sin(arc), color=PURPLE, lw=5.0, solid_capstyle="round")
    ax.plot(g * np.cos(a0), g * np.sin(a0), "o", ms=13, color=PURPLE)
    for a in (a1, -a1):
        ax.plot(g * np.cos(a), g * np.sin(a), "o", ms=13, color=BLUE)
    ax.set_xlim(-1.06, 1.06); ax.set_ylim(-1.06, 1.06)
    save(fig, "L08-hero.svg")


def l10():
    """Lesson 10, the Smith chart: the grid of resistance circles and
    reactance arcs, with one circle and one arc picked out where they cross
    at a load."""
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 181)
    u = np.linspace(0, 1, 90) ** 2 * 400          # resistance along an arc, 0 to 400

    def g(z):
        return (z - 1) / (z + 1)

    def r_circle(r, color, lw):
        ax.plot(r / (1 + r) + np.cos(t) / (1 + r), np.sin(t) / (1 + r), color=color, lw=lw)

    def x_arc(x, color, lw):
        p = g(u + 1j * x)
        ax.plot(p.real, p.imag, color=color, lw=lw, solid_capstyle="round")

    for r in (0.2, 0.5, 1, 2, 5):
        r_circle(r, to_rgba(BLUE, 0.42), 1.6)
    for x in (0.2, 0.5, 1, 2, 5):
        for s in (1, -1):
            x_arc(s * x, to_rgba(BLUE, 0.42), 1.6)
    ax.plot([-1, 1], [0, 0], color=to_rgba(BLUE, 0.6), lw=1.6)
    r_circle(0, to_rgba(BLUE, 0.9), 3.2)
    r_circle(0.5, PURPLE, 4.2)
    x_arc(1, TEAL, 4.2)
    p = g(0.5 + 1j)
    ax.plot(p.real, p.imag, "o", ms=15, color=BLUE)
    ax.set_xlim(-1.06, 1.06); ax.set_ylim(-1.06, 1.06)
    save(fig, "L10-hero.svg")



def l11():
    """Lesson 11, moving along the line: on the Smith chart a length of line
    is a clockwise turn around the center, and half a turn lands on the
    point opposite."""
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 241)
    ax.plot(np.cos(t), np.sin(t), color=to_rgba(BLUE, 0.9), lw=3.2)
    ax.plot([-1, 1], [0, 0], color=to_rgba(BLUE, 0.4), lw=1.6)
    for r in (0.3, 1.0, 3.0):                       # circles of constant resistance
        c, rad = r / (1 + r), 1 / (1 + r)
        ax.plot(c + rad * np.cos(t), rad * np.sin(t), color=to_rgba(BLUE, 0.34), lw=1.6)
    for x in (1.0, -1.0):                           # arcs of constant reactance
        z = np.concatenate([np.linspace(0, 12, 200), np.logspace(1.1, 4, 60)]) + 1j * x
        g = (z - 1) / (z + 1)
        ax.plot(g.real, g.imag, color=to_rgba(BLUE, 0.34), lw=1.6)
    m, a0 = 0.62, np.radians(128)
    ax.plot(m * np.cos(t), m * np.sin(t), color=to_rgba(PURPLE, 0.4), lw=2.2)
    arc = np.linspace(a0, a0 - np.pi, 120)          # half a turn, clockwise
    ax.plot(m * np.cos(arc), m * np.sin(arc), color=PURPLE, lw=5.0, solid_capstyle="round")
    ax.plot([m * np.cos(a0), -m * np.cos(a0)], [m * np.sin(a0), -m * np.sin(a0)],
            color=to_rgba(TEAL, 0.55), lw=2.0, dashes=(2, 3))
    ax.plot(m * np.cos(a0), m * np.sin(a0), "o", ms=13, color=PURPLE)
    ax.plot(-m * np.cos(a0), -m * np.sin(a0), "o", ms=13, color=TEAL)
    ax.set_xlim(-1.06, 1.06); ax.set_ylim(-1.06, 1.06)
    save(fig, "L11-hero.svg")



def l12():
    """Lesson 12, matching on the Smith chart: a length of line turns the
    load around the center until it meets the circle through the center, and
    one element slides it along that circle to the match."""
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 241)

    def gam(z):
        return (z - 1) / (z + 1)

    ax.plot(np.cos(t), np.sin(t), color=to_rgba(BLUE, 0.9), lw=3.2)
    ax.plot([-1, 1], [0, 0], color=to_rgba(BLUE, 0.4), lw=1.6)
    for r in (0.2, 0.5, 2, 5):                      # circles of constant resistance
        ax.plot(r / (1 + r) + np.cos(t) / (1 + r), np.sin(t) / (1 + r), color=to_rgba(BLUE, 0.3), lw=1.5)
    rr = np.concatenate(([0], np.logspace(-2, 2.5, 120)))
    for x in (0.2, 0.5, 1, 2, 5):                   # arcs of constant reactance
        for s in (1, -1):
            g = gam(rr + 1j * s * x)
            ax.plot(g.real, g.imag, color=to_rgba(BLUE, 0.3), lw=1.5)
    ax.plot(0.5 + 0.5 * np.cos(t), 0.5 * np.sin(t), color=to_rgba(BLUE, 0.85), lw=2.6)
    m = 0.62
    ax.plot(m * np.cos(t), m * np.sin(t), color=to_rgba(PURPLE, 0.4), lw=2.0)
    a0, a1 = np.radians(100), -np.arccos(m)         # the load, and the lower crossing
    arc = np.linspace(a0, a1, 120)                  # clockwise, toward the source
    ax.plot(m * np.cos(arc), m * np.sin(arc), color=PURPLE, lw=5.0, solid_capstyle="round")
    x1 = -2 * m / np.sqrt(1 - m * m)
    g = gam(1 + 1j * np.linspace(x1, 0, 80))
    ax.plot(g.real, g.imag, color=TEAL, lw=5.0, solid_capstyle="round")
    ax.plot(m * np.cos(a0), m * np.sin(a0), "o", ms=13, color=PURPLE)
    ax.plot(0, 0, "o", ms=13, color=TEAL)
    ax.set_xlim(-1.06, 1.06); ax.set_ylim(-1.06, 1.06)
    save(fig, "L12-hero.svg")


def l13():
    """Lesson 13, stub matching: a stub turns around the rim of the chart from
    the short to the susceptance the match needs, while the line turns the
    load to the circle through the center."""
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 241)

    def gam(z):
        return (z - 1) / (z + 1)

    ax.plot(np.cos(t), np.sin(t), color=to_rgba(BLUE, 0.9), lw=3.2)
    ax.plot([-1, 1], [0, 0], color=to_rgba(BLUE, 0.4), lw=1.6)
    for r in (0.2, 0.5, 2, 5):                      # circles of constant conductance
        ax.plot(r / (1 + r) + np.cos(t) / (1 + r), np.sin(t) / (1 + r), color=to_rgba(BLUE, 0.3), lw=1.5)
    rr = np.concatenate(([0], np.logspace(-2, 2.5, 120)))
    for x in (0.2, 0.5, 1, 2, 5):                   # arcs of constant susceptance
        for s in (1, -1):
            g = gam(rr + 1j * s * x)
            ax.plot(g.real, g.imag, color=to_rgba(BLUE, 0.3), lw=1.5)
    ax.plot(0.5 + 0.5 * np.cos(t), 0.5 * np.sin(t), color=to_rgba(BLUE, 0.85), lw=2.6)
    m = 0.55
    ax.plot(m * np.cos(t), m * np.sin(t), color=to_rgba(PURPLE, 0.4), lw=2.0)
    a0, a1 = np.radians(-150), -np.radians(360) + np.arccos(m)   # the load admittance, the upper crossing
    arc = np.linspace(a0, a1, 120)                  # clockwise, toward the source
    ax.plot(m * np.cos(arc), m * np.sin(arc), color=PURPLE, lw=5.0, solid_capstyle="round")
    b = 2 * m / np.sqrt(1 - m * m)
    end = np.angle(gam(-1j * b))                    # the stub's susceptance, on the rim
    arc = np.linspace(0, end, 120)                  # the stub, clockwise from the short
    ax.plot(1.07 * np.cos(arc), 1.07 * np.sin(arc), color=TEAL, lw=6.0, solid_capstyle="round")
    ax.plot(m * np.cos(a0), m * np.sin(a0), "o", ms=13, color=PURPLE)
    ax.plot(m * np.cos(a1), m * np.sin(a1), "o", ms=13, color=PURPLE)
    ax.plot(np.cos(end), np.sin(end), "o", ms=13, color=TEAL)
    ax.plot(1, 0, "o", ms=13, color=TEAL)
    ax.set_xlim(-1.12, 1.12); ax.set_ylim(-1.12, 1.12)
    save(fig, "L13-hero.svg")



def l14():
    """Lesson 14, transients: a step bouncing between the two ends of a line,
    each wave smaller than the one before it."""
    fig, ax = plt.subplots(figsize=(6.0, 6.4))
    ax.axis("off")
    n = 7
    for x in (0, 1):
        ax.plot([x, x], [-0.15, n + 0.15], color=to_rgba(BLUE, 0.9), lw=3.2, solid_capstyle="round")
    for k in range(n):
        x0, x1 = (0, 1) if k % 2 == 0 else (1, 0)
        ax.plot([x0, x1], [k, k + 1], color=PURPLE if k % 2 == 0 else TEAL,
                lw=9.0 * 0.72 ** k + 1.2, solid_capstyle="round")
    for k in range(1, n + 1):
        ax.plot(1 if k % 2 else 0, k, "o", ms=11 * 0.85 ** k + 3, color=to_rgba(BLUE, 0.9))
    ax.set_xlim(-0.08, 1.08); ax.set_ylim(n + 0.3, -0.3)
    save(fig, "L14-hero.svg")


def l15():
    """Lesson 15, the reflection lab: a handheld network analyzer whose screen
    shows a Smith chart, with the trace of a load running along the rim, and
    the cable that carries the wave out and back."""
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 181)

    def rounded(x0, y0, w, h, r, color, lw):
        c = np.linspace(0, np.pi / 2, 16)
        xs, ys = [], []
        for cx, cy, a0 in ((x0 + w - r, y0 + h - r, 0), (x0 + r, y0 + h - r, np.pi / 2),
                           (x0 + r, y0 + r, np.pi), (x0 + w - r, y0 + r, 3 * np.pi / 2)):
            xs += list(cx + r * np.cos(a0 + c)); ys += list(cy + r * np.sin(a0 + c))
        ax.plot(xs + xs[:1], ys + ys[:1], color=color, lw=lw, solid_joinstyle="round")

    rounded(-1.5, -1.15, 2.6, 2.3, 0.22, to_rgba(BLUE, 0.9), 3.2)        # the case
    rounded(-1.32, -0.97, 2.24, 1.94, 0.1, to_rgba(BLUE, 0.5), 1.8)      # the screen
    # the chart on the screen
    cx, rad = -0.2, 0.84
    ax.plot(cx + rad * np.cos(t), rad * np.sin(t), color=to_rgba(BLUE, 0.8), lw=2.2)
    ax.plot([cx - rad, cx + rad], [0, 0], color=to_rgba(BLUE, 0.4), lw=1.4)
    for r in (0.4, 1.0, 2.5):
        ax.plot(cx + rad * (r / (1 + r) + np.cos(t) / (1 + r)), rad * np.sin(t) / (1 + r),
                color=to_rgba(BLUE, 0.36), lw=1.4)
    u = np.linspace(0, 1, 70) ** 2 * 300
    for x in (1.0, -1.0):
        z = u + 1j * x
        g = (z - 1) / (z + 1)
        ax.plot(cx + rad * g.real, rad * g.imag, color=to_rgba(BLUE, 0.36), lw=1.4)
    arc = np.linspace(0, -np.radians(74), 60)                            # the trace
    ax.plot(cx + rad * np.cos(arc), rad * np.sin(arc), color=PURPLE, lw=5.0, solid_capstyle="round")
    ax.plot(cx + rad * np.cos(arc[-1]), rad * np.sin(arc[-1]), "o", ms=12, color=PURPLE)
    # the two ports and the cable to the load
    for y in (0.55, -0.55):
        ax.plot([1.1, 1.3], [y, y], color=to_rgba(BLUE, 0.9), lw=7.0, solid_capstyle="butt")
    s = np.linspace(0, 1, 80)
    ax.plot(1.3 + 0.75 * np.sin(np.pi * s) + 0.05 * s, 0.55 + 1.05 * s ** 1.3 + 0.0 * s,
            color=TEAL, lw=3.2, solid_capstyle="round")
    ax.plot(1.35, 1.6, "o", ms=12, color=TEAL)
    ax.set_xlim(-1.62, 2.2); ax.set_ylim(-1.5, 2.0)
    save(fig, "L15-hero.svg")
def l16():
    """Lesson 16, the two-port lab: what a filter passes and what it sends
    back, as the two traces on the analyzer's screen."""
    fig, ax = plt.subplots(figsize=(6.4, 5.6))
    ax.axis("off")
    for x in np.linspace(0, 1, 9):
        ax.plot([x, x], [0, 1], color=to_rgba(BLUE, 0.32), lw=1.3)
    for y in np.linspace(0, 1, 7):
        ax.plot([0, 1], [y, y], color=to_rgba(BLUE, 0.32), lw=1.3)
    ax.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=to_rgba(BLUE, 0.9), lw=3.0, solid_joinstyle="round")
    f = np.logspace(-0.45, 0.45, 240)
    t = 1 / (1 + f ** 6)
    x = np.linspace(0.03, 0.97, f.size)

    def y(p):
        return 0.88 + 10 * np.log10(p) / 27 * 0.76

    ax.plot(x, y(1 - t), color=PURPLE, lw=5.0, solid_capstyle="round")
    ax.plot(x, y(t), color=TEAL, lw=5.0, solid_capstyle="round")
    ax.set_xlim(-0.03, 1.03); ax.set_ylim(-0.03, 1.03)
    save(fig, "L16-hero.svg")


def l17():
    """Lesson 17, vector analysis: a sphere drawn by its coordinate curves,
    with one patch of its surface and the radius that reaches it."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    tilt = np.radians(24)

    def proj(th, ph):
        x, y, z = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)
        return y, z * np.cos(tilt) - x * np.sin(tilt), x * np.cos(tilt) + z * np.sin(tilt)

    def line(th, ph, **kw):
        u, v, d = proj(th, ph)
        u = np.where(d >= 0, u, np.nan); v = np.where(d >= 0, v, np.nan)   # the near side only
        ax.plot(u, v, **kw)

    t = np.linspace(0, 2 * np.pi, 361)
    for th in np.radians(np.arange(15, 180, 15)):          # circles of constant theta
        line(np.full_like(t, th), t, color=to_rgba(BLUE, 0.32), lw=1.5)
    for ph in np.radians(np.arange(0, 360, 15)):           # half circles of constant phi
        line(np.linspace(0, np.pi, 181), np.full(181, ph), color=to_rgba(BLUE, 0.32), lw=1.5)
    ax.plot(np.cos(t), np.sin(t), color=to_rgba(BLUE, 0.9), lw=3.2)
    t0, t1, p0, p1 = np.radians(45), np.radians(75), np.radians(15), np.radians(45)
    a = np.linspace(0, 1, 40)
    th = np.concatenate([t0 + (t1 - t0) * a, np.full(40, t1), t1 + (t0 - t1) * a, np.full(40, t0)])
    ph = np.concatenate([np.full(40, p0), p0 + (p1 - p0) * a, np.full(40, p1), p1 + (p0 - p1) * a])
    u, v, _ = proj(th, ph)
    ax.fill(u, v, color=to_rgba(PURPLE, 0.3), lw=0)
    ax.plot(np.r_[u, u[0]], np.r_[v, v[0]], color=PURPLE, lw=4.0, solid_joinstyle="round")
    u, v, _ = proj((t0 + t1) / 2, (p0 + p1) / 2)
    ax.plot([0, u], [0, v], color=TEAL, lw=4.5, solid_capstyle="round")
    ax.plot(0, 0, "o", ms=12, color=TEAL)
    ax.plot(u, v, "o", ms=12, color=TEAL)
    ax.set_xlim(-1.06, 1.06); ax.set_ylim(-1.06, 1.06)
    save(fig, "L17-hero.svg")



def l18():
    """Lesson 18, Coulomb's law: the field lines of three unequal point
    charges, the arrangement of the lesson's worked example."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    charges = ((-3.0, (-1.9, 2.2)), (1.0, (-1.9, -2.6)), (2.0, (2.0, -0.4)))
    box, r0 = 4.6, 0.2

    def field(p):
        e = np.zeros(2)
        for q, c in charges:
            r = p - np.array(c)
            e += q * r / (np.hypot(*r) ** 3 + 1e-12)
        return e / np.hypot(*e)

    # One polyline per field line: forward from each positive charge, and
    # backward from the negative one, keeping only the lines that arrive
    # from outside the picture. Each charge gets lines in proportion to it.
    for q, c in charges:
        n = int(round(6 * abs(q)))
        sgn = 1.0 if q > 0 else -1.0
        for th in np.linspace(0, 2 * np.pi, n, endpoint=False) + np.pi / n:
            p = np.array(c) + r0 * np.array([np.cos(th), np.sin(th)])
            pts, hit = [p], False
            for _ in range(3000):
                k1 = field(p); k2 = field(p + sgn * 0.015 * k1)
                p = p + sgn * 0.03 * k2
                pts.append(p)
                if max(abs(p)) > box:
                    break
                if any(q2 * q < 0 and np.hypot(*(p - np.array(c2))) < r0 for q2, c2 in charges):
                    hit = True
                    break
            if sgn < 0 and hit:
                continue                # already drawn from the positive end
            pts = np.array(pts)[::3]
            if len(pts) < 4:
                continue
            ax.plot(pts[:, 0], pts[:, 1], color=BLUE, lw=1.5, alpha=0.75, solid_capstyle="round")
            m = min(len(pts) - 2, max(1, int(len(pts) * 0.4)))
            a, b = (pts[m], pts[m + 1]) if sgn > 0 else (pts[m + 1], pts[m])
            ax.annotate("", xy=b, xytext=a,
                        arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0, mutation_scale=15))
    for q, c in charges:
        ax.add_patch(Circle(c, 0.13 + 0.05 * abs(q), fc=PURPLE if q > 0 else TEAL, ec="none", zorder=5))
    ax.set_xlim(-box, box); ax.set_ylim(-box, box)
    save(fig, "L18-hero.svg")





def l19():
    """Lesson 19, charge distributions: a disk of charge as a stack of
    rings, one of them picked out, and the field it sets up on the axis."""
    fig, ax = plt.subplots(figsize=(6.0, 6.4))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 181)
    k = 0.34                                         # the disk seen from above its edge

    def ell(r):
        return r * np.cos(t), k * r * np.sin(t)

    h = 1.75
    ax.plot([0, 0], [-0.75, h + 0.75], color=to_rgba(BLUE, 0.4), lw=1.6)
    for r in (0.25, 0.5, 0.75, 1.25, 1.5):
        ax.plot(*ell(r), color=to_rgba(BLUE, 0.35 + 0.35 * r / 1.5), lw=2.4)
    ax.plot(*ell(1.0), color=PURPLE, lw=5.0)
    for ang in np.radians([200, 250, 290, 340]):     # elements of the ring, and their R
        x, y = np.cos(ang), k * np.sin(ang)
        ax.plot([x, 0], [y, h], color=to_rgba(PURPLE, 0.45), lw=1.6)
        ax.plot(x, y, "o", ms=10, color=PURPLE)
    ax.plot([0, 0], [h, h + 0.5], color=TEAL, lw=6.0, solid_capstyle="butt")
    ax.fill([-0.13, 0.13, 0], [h + 0.48, h + 0.48, h + 0.8], color=TEAL, lw=0)
    ax.plot(0, h, "o", ms=13, color=TEAL)
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-0.85, h + 0.9)
    save(fig, "L19-hero.svg")


def l21():
    """Lesson 21, Gauss's law at a point: a closed surface shrinking onto one
    point, and the flux that leaves the smallest one."""
    fig, ax = plt.subplots(figsize=(6.0, 6.0))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 181)

    def blob(s):
        r = s * (1 + 0.13 * np.cos(3 * t + 0.6) + 0.08 * np.sin(2 * t))
        return r * np.cos(t), r * np.sin(t)

    for s, a in ((2.3, 0.3), (1.75, 0.45), (1.25, 0.65)):
        ax.plot(*blob(s), color=to_rgba(BLUE, a), lw=2.4)
    x, y = blob(0.72)
    ax.fill(x, y, color=to_rgba(TEAL, 0.25), lw=0)
    ax.plot(x, y, color=PURPLE, lw=5.0)
    for i in range(8, 180, 22):
        u = np.array([x[i], y[i]]); n = u / np.hypot(*u)
        p, q = u + 0.1 * n, u + 0.52 * n
        ax.plot([p[0], q[0]], [p[1], q[1]], color=BLUE, lw=4.0, solid_capstyle="butt")
        w = 0.11 * np.array([-n[1], n[0]])
        ax.fill(*zip(q + w, q - w, q + 0.26 * n), color=BLUE, lw=0)
    ax.plot(0, 0, "o", ms=12, color=TEAL)
    ax.set_xlim(-2.75, 2.75); ax.set_ylim(-2.75, 2.75)
    save(fig, "L21-hero.svg")

def l20():
    """Lesson 20, Gauss's law: the field lines of a point charge crossing a
    closed surface drawn around it."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    R = 1.25
    t = np.linspace(0, 2 * np.pi, 181)
    for th in np.linspace(0, 2 * np.pi, 16, endpoint=False):
        u = np.array([np.cos(th), np.sin(th)])
        nrm = np.array([-u[1], u[0]])
        ax.plot(*zip(0.2 * u, 1.95 * u), color=to_rgba(BLUE, 0.6), lw=2.4, solid_capstyle="butt")
        tip, base = 2.15 * u, 1.93 * u
        ax.fill(*zip(tip, base + 0.075 * nrm, base - 0.075 * nrm), color=BLUE, lw=0)
        ax.plot(*(R * u), "o", ms=8, color=TEAL)
    ax.plot(R * np.cos(t), R * np.sin(t), color=TEAL, lw=5.0)
    half = t[t >= np.pi]
    ax.plot(R * np.cos(half), 0.3 * R * np.sin(half), color=to_rgba(TEAL, 0.6), lw=2.0)
    ax.plot(0, 0, "o", ms=20, color=PURPLE)
    ax.set_xlim(-2.25, 2.25); ax.set_ylim(-2.25, 2.25)
    save(fig, "L20-hero.svg")




def l22():
    """Lesson 22, electric potential: the equipotentials of two unequal
    opposite charges, purple where the potential is positive and teal where
    it is negative, with the zero equipotential in blue."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    box = 3.2
    cp, cm, qp, qm = np.array([-0.9, -0.5]), np.array([1.1, 0.7]), 2.0, -1.0
    g = np.linspace(-box - 0.7, box + 0.7, 281)
    X, Y = np.meshgrid(g, g)
    V = qp / np.hypot(X - cp[0], Y - cp[1]).clip(1e-3) + qm / np.hypot(X - cm[0], Y - cm[1]).clip(1e-3)
    pos = [0.28, 0.42, 0.6, 0.85, 1.25, 1.9, 3.0, 5.0]
    neg = [-3.0, -1.7, -1.0, -0.55, -0.28, -0.12]
    ax.contour(X, Y, V, levels=pos, colors=[PURPLE], linewidths=1.7, alpha=0.8)
    ax.contour(X, Y, V, levels=neg, colors=[TEAL], linewidths=1.7, alpha=0.8, linestyles="solid")
    ax.contour(X, Y, V, levels=[0.0], colors=[BLUE], linewidths=2.4)
    ax.add_patch(Circle(cp, 0.2, fc=PURPLE, ec="none", zorder=5))
    ax.add_patch(Circle(cm, 0.15, fc=TEAL, ec="none", zorder=5))
    ax.set_xlim(-box + 0.5, box + 0.5); ax.set_ylim(-box + 0.4, box + 0.4)
    save(fig, "L22-hero.svg")


def l23():
    """Lesson 23, boundary value problems: the equipotentials between a
    grounded box and two electrodes inside it, found by averaging neighbors.
    Purple where the potential is positive, teal where it is negative."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    n = 121
    g = np.linspace(-1, 1, n)
    X, Y = np.meshgrid(g, g)
    plus = np.hypot(X + 0.38, Y - 0.3) < 0.2
    minus = (np.abs(X - 0.42) < 0.09) & (np.abs(Y + 0.25) < 0.42)
    V = np.zeros((n, n))
    for _ in range(4000):
        V[1:-1, 1:-1] = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
        V[plus] = 1.0
        V[minus] = -1.0
    lev = [0.08, 0.2, 0.35, 0.5, 0.65, 0.82]
    ax.contour(X, Y, V, levels=lev, colors=[PURPLE], linewidths=1.7, alpha=0.8)
    ax.contour(X, Y, V, levels=[-v for v in lev[::-1]], colors=[TEAL], linewidths=1.7, alpha=0.8,
               linestyles="solid")
    ax.add_patch(Circle((-0.38, 0.3), 0.2, fc=PURPLE, ec="none", zorder=5))
    ax.add_patch(plt.Rectangle((0.33, -0.67), 0.18, 0.84, fc=TEAL, ec="none", zorder=5))
    ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color=BLUE, lw=2.6, solid_joinstyle="miter")
    ax.set_xlim(-1.04, 1.04); ax.set_ylim(-1.04, 1.04)
    save(fig, "L23-hero.svg")


def l24():
    """Lesson 24, electric boundary conditions: field lines that bend where
    they cross from one dielectric into another. The lines are purple above
    the boundary and teal below it, and the boundary is blue."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    box = 3.0
    th1, ratio = np.radians(24), 3.0
    th2 = np.arctan(ratio * np.tan(th1))
    far = 3 * box
    for x in np.arange(-4 * box, 4 * box, 0.62):
        ax.plot([x - far * np.sin(th1), x], [far * np.cos(th1), 0], color=PURPLE, lw=1.9, alpha=0.85,
                solid_capstyle="round")
        ax.plot([x, x + far * np.sin(th2)], [0, -far * np.cos(th2)], color=TEAL, lw=1.9, alpha=0.85,
                solid_capstyle="round")
    ax.plot([-box, box], [0, 0], color=BLUE, lw=3.0, solid_capstyle="round")
    ax.set_xlim(-box, box); ax.set_ylim(-box, box)
    save(fig, "L24-hero.svg")



def l25():
    """Lesson 25, capacitance: two charged plates and the field between them,
    straight in the gap and bulging outward at the edges."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    w, h = 1.6, 0.62
    for x in np.linspace(-w + 0.2, w - 0.2, 9):
        ax.plot([x, x], [h - 0.12, -h + 0.3], color=to_rgba(BLUE, 0.7), lw=2.4, solid_capstyle="butt")
        ax.fill([x - 0.075, x + 0.075, x], [-h + 0.32, -h + 0.32, -h + 0.1], color=BLUE, lw=0)
    t = np.linspace(-np.pi / 2, np.pi / 2, 61)
    for k, bulge in enumerate((0.38, 0.85, 1.4)):
        yy = (h + 0.16 + 0.34 * k) * np.sin(t)
        xx = w + 0.1 * k + bulge * np.cos(t)
        for sgn in (1, -1):
            ax.plot(sgn * xx, -yy, color=to_rgba(BLUE, 0.75 - 0.15 * k), lw=2.2)
    ax.plot([-w, w], [h, h], color=PURPLE, lw=9.0, solid_capstyle="round")
    ax.plot([-w, w], [-h, -h], color=TEAL, lw=9.0, solid_capstyle="round")
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.2, 3.2)
    save(fig, "L25-hero.svg")


def l26():
    """Lesson 26, the electrostatics lab: the field of two opposite charges,
    computed at every point of a grid. Teal for the field; purple for the
    positive charge and blue for the negative one."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    g = np.linspace(-1, 1, 14)
    X, Y = np.meshgrid(g, g)
    ex, ey = np.zeros_like(X), np.zeros_like(Y)
    for xq, q in ((-0.4, 1.0), (0.4, -1.0)):
        r3 = np.hypot(X - xq, Y) ** 3
        ex += q * (X - xq) / r3; ey += q * Y / r3
    mag = np.hypot(ex, ey)
    L = 0.115
    for x, y, u, v in zip(X.ravel(), Y.ravel(), (ex / mag).ravel(), (ey / mag).ravel()):
        if min(np.hypot(x + 0.4, y), np.hypot(x - 0.4, y)) < 0.12:
            continue
        a, b = np.array([x - 0.5 * L * u, y - 0.5 * L * v]), np.array([x + 0.5 * L * u, y + 0.5 * L * v])
        n = np.array([-v, u])
        ax.plot(*zip(a, b), color=TEAL, lw=1.7, alpha=0.85, solid_capstyle="round")
        for s in (1, -1):
            ax.plot(*zip(b, b - 0.38 * L * np.array([u, v]) + s * 0.2 * L * n), color=TEAL, lw=1.7,
                    alpha=0.85, solid_capstyle="round")
    ax.add_patch(Circle((-0.4, 0), 0.075, fc=PURPLE, ec="none", zorder=5))
    ax.add_patch(Circle((0.4, 0), 0.075, fc=BLUE, ec="none", zorder=5))
    ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1)
    save(fig, "L26-hero.svg")


def l27():
    """Lesson 27, current density: a free electron drifting through a lattice
    of ions. The ions are blue, the path of the electron purple, and the
    field that drives it teal."""
    from l27_figures import drift_path
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    for xi in np.arange(0.45, 8.0, 1.0):
        for yi in np.arange(-3.0, 3.1, 1.0):
            ax.add_patch(Circle((xi, yi), 0.15, fc=to_rgba(BLUE, 0.45), ec="none"))
    pts, hits = drift_path(seed=11, start=(7.3, -0.9), stop=0.9, clip=2.4)
    pts = pts * np.array([1.0, 1.9])
    ax.plot(pts[:, 0], pts[:, 1], color=PURPLE, lw=2.6, solid_joinstyle="round", solid_capstyle="round")
    ax.add_patch(Circle(tuple(pts[-1]), 0.17, fc=PURPLE, ec="none", zorder=5))
    for y in (-3.55, 3.55):
        ax.plot([1.4, 6.0], [y, y], color=TEAL, lw=3.0, solid_capstyle="round")
        ax.fill([6.0, 6.0, 6.55], [y - 0.2, y + 0.2, y], color=TEAL, lw=0)
    ax.set_xlim(-0.1, 7.9); ax.set_ylim(-4.0, 4.0)
    save(fig, "L27-hero.svg")


def l28():
    """Lesson 28, magnetic fields: a current loop and the closed field lines
    that thread it."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    n = 181
    x = np.linspace(-2.6, 2.6, n); z = np.linspace(-2.6, 2.6, n)
    X, Z = np.meshgrid(x, z)
    ph = (np.arange(360) + 0.5) * 2 * np.pi / 360
    rho = np.abs(X)
    r = np.sqrt(rho[..., None] ** 2 + 1 + Z[..., None] ** 2 - 2 * rho[..., None] * np.cos(ph))
    psi = rho * (np.cos(ph) / r).sum(-1) * 2 * np.pi / 360     # the flux function of the loop
    for lv, al in ((0.3, 0.45), (0.6, 0.55), (1.0, 0.7), (1.5, 0.8), (2.2, 0.9), (3.2, 1.0)):
        ax.contour(X, Z, psi, levels=[lv], colors=[to_rgba(TEAL, al)], linewidths=2.2)
    ax.plot([0, 0], [-2.6, 2.6], color=to_rgba(TEAL, 0.9), lw=2.2)
    t = np.linspace(0, 2 * np.pi, 181)
    ax.plot(np.cos(t), 0.26 * np.sin(t), color=BLUE, lw=6.0)                  # the loop, seen from above its edge
    ax.fill([-0.2, -0.2, 0.16], [-0.14, -0.38, -0.26], color=BLUE, lw=0)      # the current's direction
    ax.fill([-0.14, 0.14, 0], [1.25, 1.25, 1.62], color=TEAL, lw=0)           # the field's direction
    ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6)
    save(fig, "L28-hero.svg")


def l29():
    """Lesson 29, Ampere's law: a current out of the page, the field circling
    it, and one closed path of any shape around it."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 241)
    for k, r in enumerate((0.55, 1.05, 1.6, 2.2, 2.85)):
        ax.plot(r * np.cos(t), r * np.sin(t), color=to_rgba(TEAL, 0.8 - 0.14 * k), lw=2.6 - 0.3 * k)
        for a in (0.5 + 0.9 * k, 0.5 + 0.9 * k + np.pi):
            x, y = r * np.cos(a), r * np.sin(a)
            ax.fill([x + 0.1 * np.cos(a), x - 0.1 * np.cos(a), x - 0.2 * np.sin(a)],
                    [y + 0.1 * np.sin(a), y - 0.1 * np.sin(a), y + 0.2 * np.cos(a)],
                    color=to_rgba(TEAL, 0.85 - 0.14 * k), lw=0)
    rr = 1.9 + 0.42 * np.cos(2 * t + 0.3) + 0.26 * np.sin(3 * t)
    ax.plot(rr * np.cos(t), rr * np.sin(t), color=PURPLE, lw=5.0, solid_capstyle="round")
    ax.fill(0.2 * np.cos(t), 0.2 * np.sin(t), color=BLUE, lw=0)
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.2, 3.2)
    save(fig, "L29-hero.svg")


def l30():
    """Lesson 30, Ampere's law applied: a solenoid cut along its axis, the
    field lines that run through it and return outside, and the rectangular
    path that gives the field inside."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    n = 161
    z = np.linspace(-3.4, 3.4, n); y = np.linspace(-3.4, 3.4, n)
    Z, Y = np.meshgrid(z, y)
    ph = (np.arange(180) + 0.5) * 2 * np.pi / 180
    rho = np.abs(Y)
    zs = np.linspace(-1.8, 1.8, 10)                      # the turns
    psi = np.zeros_like(Z)
    for z0 in zs:                                        # the flux function of each turn
        r = np.sqrt(rho[..., None] ** 2 + 1 + (Z[..., None] - z0) ** 2 - 2 * rho[..., None] * np.cos(ph))
        psi += rho * (np.cos(ph) / r).sum(-1) * 2 * np.pi / 180
    top = psi[n // 2 + 8, n // 2]
    for f, al in ((0.12, 0.5), (0.3, 0.6), (0.55, 0.75), (0.85, 0.9), (1.25, 1.0), (1.8, 1.0)):
        ax.contour(Z, Y, psi, levels=[f * top], colors=[to_rgba(TEAL, al)], linewidths=2.2)
    ax.plot([-3.4, 3.4], [0, 0], color=to_rgba(TEAL, 0.9), lw=2.2)
    ax.fill([1.0, 1.0, 1.36], [-0.14, 0.14, 0], color=TEAL, lw=0)           # the field's direction
    ax.plot([-0.6, 0.6, 0.6, -0.6, -0.6], [0.45, 0.45, 1.75, 1.75, 0.45], color=PURPLE, lw=5.0,
            solid_joinstyle="round")
    for z0 in zs:
        ax.add_patch(Circle((z0, 1.0), 0.13, fc=BLUE, ec="none", zorder=5))
        ax.add_patch(Circle((z0, -1.0), 0.13, fc=BLUE, ec="none", zorder=5))
    ax.set_xlim(-3.4, 3.4); ax.set_ylim(-3.4, 3.4)
    save(fig, "L30-hero.svg")


def l31():
    """Lesson 31, magnetic boundary conditions: lines of B drawn into an iron
    cylinder. They are purple in the air, where they bend to meet the surface
    almost along the normal, and teal in the iron, where they run straight.
    The lines are contours of the flux function of the exact solution (see
    l31_figures.py, iron())."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    box, a, mur = 3.0, 1.45, 1000.0
    alpha = (1 - mur) / (1 + mur)
    x, y = np.meshgrid(np.linspace(-box, box, 241), np.linspace(-box, box, 241))
    r = np.maximum(np.hypot(x, y), 1e-9)
    out = (r - alpha * a**2 / r) * y / r
    ins = 2 * mur / (1 + mur) * y
    levels = np.arange(-2.8, 2.81, 0.4)
    ax.contour(x, y, np.where(r >= a, out, np.nan), levels=levels, colors=[PURPLE], linewidths=2.2, alpha=0.9, linestyles="solid")
    ax.contour(x, y, np.where(r <= a, ins, np.nan), levels=levels, colors=[TEAL], linewidths=2.2, alpha=0.9, linestyles="solid")
    t = np.linspace(0, 2 * np.pi, 181)
    ax.plot(a * np.cos(t), a * np.sin(t), color=BLUE, lw=3.0)
    ax.set_xlim(-box, box); ax.set_ylim(-box, box)
    save(fig, "L31-hero.svg")


def l32():
    """Lesson 32, the magnetostatics lab: a wound coil seen from the side,
    its field along the axis falling with distance, and the points where the
    Hall sensor reads it."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 121)
    for k, x0 in enumerate(np.linspace(-2.6, -1.9, 6)):                    # the turns
        ax.plot(x0 + 0.34 * np.cos(t), 1.5 * np.sin(t) - 1.2, color=to_rgba(BLUE, 0.5 + 0.1 * k), lw=3.2)
    ax.plot([-3.1, 3.3], [-1.2, -1.2], color=to_rgba(TEAL, 0.5), lw=1.8, dashes=(5, 4))   # the axis
    z = np.linspace(0, 5.2, 120)
    b = 3.6 / (1 + (z / 1.5) ** 2) ** 1.5                                   # the loop's field on its axis
    ax.plot(z - 1.9, b - 1.2, color=TEAL, lw=4.0, solid_capstyle="round")
    for zk in np.arange(0, 5.2, 0.75):
        bk = 3.6 / (1 + (zk / 1.5) ** 2) ** 1.5
        ax.plot([zk - 1.9, zk - 1.9], [-1.2, bk - 1.2], color=to_rgba(PURPLE, 0.4), lw=1.6)
        ax.add_patch(Circle((zk - 1.9, bk - 1.2), 0.13, fc=PURPLE, ec="none", zorder=5))
    ax.set_xlim(-3.2, 3.4); ax.set_ylim(-3.3, 3.3)
    save(fig, "L32-hero.svg")


def l33():
    """Lesson 33, Faraday's law: a changing field threading a loop, and the
    current it drives around the loop."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    a, b = 2.3, 0.8
    th = np.linspace(0, np.pi, 121)
    # the far half of the loop, behind the field lines
    ax.plot(a * np.cos(th), b * np.sin(th), color=to_rgba(PURPLE, 0.55), lw=4.0, solid_capstyle="round")
    y = np.linspace(-2.9, 2.9, 121)
    for k, x0 in enumerate((-1.5, -0.75, 0.0, 0.75, 1.5)):
        x = x0 * (1 + 0.16 * y ** 2)
        al = 0.9 - 0.12 * abs(k - 2)
        ax.plot(x, y, color=to_rgba(TEAL, al), lw=2.6)
        for i in (88, 30):
            dx, dy = x[i + 1] - x[i], y[i + 1] - y[i]
            n = np.hypot(dx, dy); dx, dy = dx / n, dy / n
            ax.fill([x[i] + 0.22 * dx, x[i] - 0.11 * dy, x[i] + 0.11 * dy],
                    [y[i] + 0.22 * dy, y[i] + 0.11 * dx, y[i] - 0.11 * dx], color=to_rgba(TEAL, al), lw=0)
    # the near half, in front, with the direction of the induced current
    ax.plot(a * np.cos(-th), b * np.sin(-th), color=PURPLE, lw=5.5, solid_capstyle="round")
    ax.fill([-0.3, 0.12, 0.12], [-b, -b + 0.24, -b - 0.24], color=PURPLE, lw=0)
    ax.set_xlim(-3.9, 3.9); ax.set_ylim(-3.9, 3.9)
    save(fig, "L33-hero.svg")


def l34():
    """Lesson 34, Maxwell's equations: a chain of linked loops, electric and
    magnetic by turns, each one curling around the next."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    r, d, n = 1.25, 1.5, 5
    al = np.arccos(d / (2 * r))                  # where neighboring rings cross
    g = np.radians(11)                           # half the gap where a ring passes under
    rot = np.radians(24)
    c, s = np.cos(rot), np.sin(rot)
    for k in range(n):
        cx = (k - (n - 1) / 2) * d
        col = TEAL if k % 2 == 0 else PURPLE
        gaps = []
        if k < n - 1:
            gaps.append(al)                      # under the next ring at the upper crossing
        if k > 0:
            gaps.append(np.pi + al)              # under the previous ring at the lower one
        edges = sorted(gaps)
        arcs = [(e + g, nxt - g) for e, nxt in zip(edges, edges[1:] + [edges[0] + 2 * np.pi])]
        for a0, a1 in arcs:
            th = np.linspace(a0, a1, 90)
            x, y = cx + r * np.cos(th), r * np.sin(th)
            ax.plot(c * x - s * y, s * x + c * y, color=col, lw=5.0, solid_capstyle="round")
        # one arrowhead a ring, counterclockwise, midway between the two crossings
        a = al + np.pi / 2
        p0 = np.array([cx + r * np.cos(a), r * np.sin(a)])
        u, v = np.array([-np.sin(a), np.cos(a)]), np.array([np.cos(a), np.sin(a)])
        tri = np.array([p0 + 0.26 * u, p0 - 0.14 * u + 0.22 * v, p0 - 0.14 * u - 0.22 * v])
        ax.fill(c * tri[:, 0] - s * tri[:, 1], s * tri[:, 0] + c * tri[:, 1], color=col, lw=0)
    ax.set_xlim(-4.6, 4.6); ax.set_ylim(-4.6, 4.6)
    save(fig, "L34-hero.svg")
def l35():
    """Lesson 35, the source-free equations: loops of H and E linked like a
    chain, each field curling around the other, fading as they go."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    th = np.linspace(0, np.pi, 91)
    full = np.linspace(0, 2 * np.pi, 181)
    c, s = np.cos(np.radians(28)), np.sin(np.radians(28))

    def put(x, y, x0):
        """Place a link of the chain along a line that climbs to the right."""
        return (x0 + x) * c - y * s, (x0 + x) * s + y * c

    flat = [(-4.5, 0.95), (-1.5, 0.75), (1.5, 0.55), (4.5, 0.35)]
    up = [(-3.0, 0.85), (0.0, 0.65), (3.0, 0.45)]
    a, b, ex, ey = 1.12, 0.4, 1.0, 1.4
    for x0, al in flat:
        ax.plot(*put(a * np.cos(th), b * np.sin(th), x0), color=to_rgba(PURPLE, 0.55 * al), lw=3.0,
                solid_capstyle="round")
    for x0, al in up:
        ax.plot(*put(ex * np.cos(full), ey * np.sin(full), x0), color=to_rgba(TEAL, al), lw=4.6)
    for x0, al in flat:
        ax.plot(*put(a * np.cos(th), -b * np.sin(th), x0), color=to_rgba(PURPLE, al), lw=5.0,
                solid_capstyle="round")
    ax.set_xlim(-5.6, 5.6); ax.set_ylim(-5.6, 5.6)
    save(fig, "L35-hero.svg")
def l36():
    """Lesson 36, plane waves in lossy media: a wave that decays as it
    travels, inside the envelope that sets its skin depth."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.axis("off")
    z = np.linspace(0, 3.2, 900)
    env = np.exp(-z / 1.25)
    ax.plot(z, env, color=PURPLE, lw=2.2, ls=(0, (6, 4)))
    ax.plot(z, -env, color=PURPLE, lw=2.2, ls=(0, (6, 4)))
    ax.plot(z, env * np.cos(2 * np.pi * z / 0.62), color=TEAL, lw=4.0,
            solid_capstyle="round")
    ax.plot([0, 3.2], [0, 0], color=BLUE, lw=1.2, alpha=0.5)
    ax.set_xlim(-0.05, 3.25); ax.set_ylim(-1.7, 1.7)
    save(fig, "L36-hero.svg")


def l37():
    """Lesson 37, plane waves and polarization: the tip of E on a circularly
    polarized wave traces a helix along the direction of travel."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    z = np.linspace(0, 3.0, 721)
    ph = 2 * np.pi * z
    yv = np.array([-0.42, -0.34])                # the drawn direction of the axis out of the page

    def put(x, y, zz):
        """Oblique view, turned so the wave climbs to the right."""
        px, py = 3.4 * zz + y * yv[0] - 5.1, x + y * yv[1]
        c, s = np.cos(np.radians(24)), np.sin(np.radians(24))
        return px * c - py * s, px * s + py * c

    r = 1.9
    ax.plot(*put(0 * z, 0 * z, np.linspace(-0.08, 3.08, 721)), color=to_rgba(PURPLE, 0.9), lw=2.0)
    for zz in np.arange(0, 3.0001, 1 / 24):
        a = 2 * np.pi * zz
        x0, y0 = put(0, 0, zz)
        x1, y1 = put(r * np.cos(a), r * np.sin(a), zz)
        ax.plot([x0, x1], [y0, y1], color=to_rgba(TEAL, 0.4), lw=1.3, solid_capstyle="round")
    ax.plot(*put(r * np.cos(ph), r * np.sin(ph), z), color=TEAL, lw=4.2, solid_capstyle="round")
    ax.set_xlim(-5.6, 5.6); ax.set_ylim(-5.6, 5.6)
    save(fig, "L37-hero.svg")
def l38():
    """Lesson 38, normal incidence: a wave meets a boundary. The field on the
    left is the incident wave plus a weaker reflected one, drawn at several
    instants; past the boundary a shorter, smaller wave travels on."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.axis("off")
    n = 2.2                                          # medium 2's index
    g = (1 - n) / (1 + n)
    z1 = np.linspace(-2.6, 0, 700)
    z2 = np.linspace(0, 1.6, 500)
    ax.fill_between([0, 1.6], -1.7, 1.7, color=to_rgba(BLUE, 0.13), lw=0)
    for ph, al, lw in ((2.2, 0.22, 2.0), (1.5, 0.4, 2.4), (0.8, 0.65, 3.0), (0.1, 1.0, 4.0)):
        e1 = np.cos(ph - 2 * np.pi * z1) + g * np.cos(ph + 2 * np.pi * z1)
        e2 = (1 + g) * np.cos(ph - 2 * np.pi * n * z2)
        ax.plot(np.r_[z1, z2], np.r_[e1, e2], color=to_rgba(TEAL, al), lw=lw,
                solid_capstyle="round", solid_joinstyle="round")
    ax.plot([0, 0], [-1.7, 1.7], color=PURPLE, lw=3.0, solid_capstyle="round")
    ax.set_xlim(-2.65, 1.65); ax.set_ylim(-2.15, 2.15)
    save(fig, "L38-hero.svg")
def l39():
    """Lesson 39, oblique incidence: wavefronts meet a boundary at an angle
    and bend, with the incident, reflected, and transmitted rays."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    n2 = 1.49
    ti = np.radians(50)
    tt = np.arcsin(np.sin(ti) / n2)
    box = 3.0
    ax.plot([-box, box], [0, 0], color=BLUE, lw=3.0, solid_capstyle="round")
    d = 0.62 / np.sin(ti)
    ui = np.array([np.cos(ti), np.sin(ti)])
    ut = np.array([np.cos(tt), np.sin(tt)])
    for x0 in np.arange(-4, 4.01) * d:
        if abs(x0) > box:
            continue
        # each front runs from its crossing to the edge of the square
        a = min((box - x0) / ui[0], box / ui[1])
        ax.plot([x0, x0 + a * ui[0]], [0, a * ui[1]], color=TEAL, lw=1.6, alpha=0.75,
                solid_capstyle="round")
        b = min((x0 + box) / ut[0], box / ut[1])
        ax.plot([x0, x0 - b * ut[0]], [0, -b * ut[1]], color=TEAL, lw=1.6, alpha=0.75,
                solid_capstyle="round")
    L = 2.7
    for (x0, y0, x1, y1) in ((-L * np.sin(ti), L * np.cos(ti), 0, 0),
                             (0, 0, L * np.sin(ti), L * np.cos(ti)),
                             (0, 0, L * np.sin(tt), -L * np.cos(tt))):
        ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=4.0,
                                                           mutation_scale=30, shrinkA=0, shrinkB=0))
    ax.set_xlim(-box - 0.1, box + 0.1); ax.set_ylim(-box - 0.1, box + 0.1)
    save(fig, "L39-hero.svg")
def l40():
    """Lesson 40, the critical angle: rays from a point inside the denser
    material. Those near the normal leave, bent away from it; those past the
    critical angle reflect back from the surface."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    n = 1.49
    src = np.array([0.0, -2.6])
    ax.plot([-5.5, 5.5], [0, 0], color=PURPLE, lw=3.2, solid_capstyle="round")
    for deg in (-62, -52, -36, -24, -12, 0, 12, 24, 36, 52, 62):
        a = np.radians(deg)
        hit = np.array([-src[1] * np.tan(a), 0.0])
        ax.plot([src[0], hit[0]], [src[1], hit[1]], color=TEAL, lw=3.0, solid_capstyle="round")
        s = n * np.sin(a)
        if abs(s) < 1:
            b = np.arcsin(s)
            end = hit + 2.6 * np.array([np.sin(b), np.cos(b)])
            ax.plot([hit[0], end[0]], [hit[1], end[1]], color=to_rgba(BLUE, 0.95 - 0.5 * abs(s)),
                    lw=3.0, solid_capstyle="round")
        else:
            end = hit + 1.5 * np.array([np.sin(a), -np.cos(a)])
            ax.plot([hit[0], end[0]], [hit[1], end[1]], color=TEAL, lw=3.0, solid_capstyle="round")
    ax.add_patch(Circle(src, 0.16, fc=TEAL, ec="none"))
    ax.set_xlim(-5.6, 5.6); ax.set_ylim(-3.2, 3.0)
    save(fig, "L40-hero.svg")


def l41():
    """Lesson 41, the incidence lab: a beam meets a boundary on a grid of
    nodes, and reflected and transmitted beams leave it."""
    fig, ax = plt.subplots(figsize=(6.2, 6.2))
    ax.set_aspect("equal"); ax.axis("off")
    g = np.arange(-3.5, 3.6, 0.5)
    X, Y = np.meshgrid(g, g)
    ax.plot(X.ravel(), Y.ravel(), "o", color=to_rgba(BLUE, 0.5), ms=3.6, mew=0)
    ax.plot([-3.7, 3.7], [0, 0], color=PURPLE, lw=3.2, solid_capstyle="round")

    def beam(ang, n, lam, r0, w, a0, a1):
        """Wavefronts of a beam along the direction at `ang` from the +y
        axis, starting r0 from the origin, fading from a0 to a1."""
        d = np.array([np.sin(ang), np.cos(ang)])
        p = np.array([d[1], -d[0]])
        for i in range(n):
            c = d * (r0 + i * lam)
            a, b = c - w * p, c + w * p
            al = a0 + (a1 - a0) * i / (n - 1)
            ax.plot([a[0], b[0]], [a[1], b[1]], color=to_rgba(TEAL, al), lw=3.0, solid_capstyle="round")

    ti = np.radians(45)
    tt = np.arcsin(np.sin(ti) / 1.49)
    beam(-ti, 7, 0.5, 1.35, 1.05, 0.95, 0.95)             # incident, from the upper left
    beam(ti, 7, 0.5, 1.35, 1.05, 0.5, 0.5)                # reflected, the weaker beam
    beam(np.pi - tt, 9, 0.5 / 1.49, 0.75, 1.05, 0.9, 0.6)  # transmitted, bent toward the normal
    ax.set_xlim(-3.9, 3.9); ax.set_ylim(-3.9, 3.9)
    save(fig, "L41-hero.svg")


FIGS = {"L02": l02, "L03": l03, "L04": l04, "L05": l05, "L06": l06, "L07": l07, "L09": l09, "L08": l08, "L10": l10, "L11": l11, "L12": l12, "L13": l13, "L14": l14, "L15": l15, "L16": l16, "L17": l17, "L18": l18, "L19": l19, "L21": l21, "L20": l20, "L22": l22, "L23": l23, "L24": l24, "L25": l25, "L26": l26, "L27": l27, "L28": l28, "L29": l29, "L30": l30, "L31": l31, "L32": l32, "L33": l33, "L34": l34, "L35": l35, "L36": l36, "L37": l37, "L38": l38, "L39": l39, "L40": l40, "L41": l41}


if __name__ == "__main__":
    for key in (sys.argv[1:] or FIGS):
        FIGS[key.upper()]()
