#!/usr/bin/env python3
"""L03 figures: what a transmission line is, and the lumped-element model.

    L03-roadmap.svg            the lesson in three pictures: a wire, a chain of
                               sections, one section (wide, for a caption row)
    L03-line-coax.svg          cross section of a coaxial cable
    L03-line-two-wire.svg      cross section of a two-wire line
    L03-line-microstrip.svg    cross section of a microstrip line
    L03-length-short.svg       the voltage along a line λ/20 long, at one instant
    L03-length-long.svg        the same for a line 1.5λ long
    L03-two-port.svg           source, line, and load, with the z axis
    L03-chain.svg              the line cut into sections of length Δz (wide)
    L03-lumped-cell.svg        one section of length Δz: R′, L′, G′, C′
    L03-cell-kvl.svg           the section with the series elements colored
    L03-cell-kcl.svg           the section with the shunt elements colored
    L03-cell-pairs.svg         the series pair in purple, the shunt pair in teal
    L03-cell-lossless.svg      the section with R′ and G′ removed

Labels are minimal; the lesson text does the explaining. A figure that sits
beside a step column is drawn on a canvas about 6 in wide; the roadmap and
the chain take the full width of a figure-first frame, and the two length
figures are panels of a compare frame.

    python3 scripts/graphics/l03_figures.py   ->   book/extras/viz/img/L03-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, PURPLE, GRAY, INK = "#004a85", "#0067b9", "#8e3a80", "#5b6573", "#15202b"
TEAL = "#0b6b7d"   # the second colored quantity on a frame
FILL = "#e3edf6"      # dielectric
METAL = "#9aa8b6"     # conductor
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def lab(ax, x, y, base, sub="", size=15, color=INK, ha="center", va="center", italic=True):
    """A symbol with an optional subscript, in plain text: an SVG with
    svg.fonttype 'none' cannot carry matplotlib's math fonts into a browser."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va,
                fontstyle="italic" if italic else "normal")
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72                     # base width in points
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(sub, (x, y), xytext=(shift + 0.5, -size * 0.32), textcoords="offset points",
                fontsize=size * 0.7, color=color, ha="left", va=va)
    return t


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


# ---------------------------------------------------------------------------
def line_types(k):
    """One cross section a panel of the compare frame: coaxial (k = 0),
    two-wire (k = 1), microstrip (k = 2). The step above each names it."""
    fig, ax = plt.subplots(figsize=(4.4, 3.5))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-1.85, 1.85)
    if k == 0:                                          # coaxial
        ax.add_patch(Circle((0, 0), 1.7, fc=METAL, ec=INK, lw=1.2))
        ax.add_patch(Circle((0, 0), 1.48, fc=FILL, ec=INK, lw=1.0))
        ax.add_patch(Circle((0, 0), 0.42, fc=METAL, ec=INK, lw=1.2))
        ax.annotate("", xy=(0.42 * np.cos(0.6), 0.42 * np.sin(0.6)), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.6))
        lab(ax, 0.55, -0.1, "a", size=20, color=NAVY, ha="left", va="top")
        ax.annotate("", xy=(1.48 * np.cos(2.4), 1.48 * np.sin(2.4)), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.6))
        lab(ax, -0.5, 0.82, "b", size=20, color=NAVY)
    elif k == 1:                                        # two-wire
        ax.add_patch(Rectangle((-2.1, -0.7), 4.2, 1.4, fc=FILL, ec="none"))
        for x in (-1.2, 1.2):
            ax.add_patch(Circle((x, 0), 0.52, fc=METAL, ec=INK, lw=1.2))
        ax.annotate("", xy=(1.2, -1.1), xytext=(-1.2, -1.1),
                    arrowprops=dict(arrowstyle="<|-|>", color=NAVY, lw=1.4))
        lab(ax, 0, -1.25, "D", size=20, color=NAVY, va="top")
    else:                                               # microstrip
        ax.add_patch(Rectangle((-2.2, -1.0), 4.4, 0.2, fc=METAL, ec=INK, lw=1.0))
        ax.add_patch(Rectangle((-2.2, -0.8), 4.4, 1.1, fc=FILL, ec=INK, lw=1.0))
        ax.add_patch(Rectangle((-0.75, 0.3), 1.5, 0.2, fc=METAL, ec=INK, lw=1.0))
        ax.annotate("", xy=(0.75, 0.85), xytext=(-0.75, 0.85),
                    arrowprops=dict(arrowstyle="<|-|>", color=NAVY, lw=1.4))
        lab(ax, 0, 0.98, "W", size=20, color=NAVY, va="bottom")
        ax.annotate("", xy=(1.6, 0.3), xytext=(1.6, -0.8),
                    arrowprops=dict(arrowstyle="<|-|>", color=NAVY, lw=1.4))
        lab(ax, 1.78, -0.25, "h", size=20, color=NAVY, ha="left")
        ax.text(0, -1.15, "ground plane", color=GRAY, fontsize=15, ha="center", va="top")
    save(fig, ("L03-line-coax.svg", "L03-line-two-wire.svg", "L03-line-microstrip.svg")[k])


# ---------------------------------------------------------------------------
def electrical_length(k):
    """One panel of the compare frame: the voltage along a line λ/20 long
    (k = 0) or 1.5λ long (k = 1) at the instant the source is at its peak."""
    lam_frac, label, name = ((1 / 20, "ℓ = λ/20", "L03-length-short.svg"),
                             (1.5, "ℓ = 1.5λ", "L03-length-long.svg"))[k]
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    z = np.linspace(0, 1, 600)                       # position along the line, 0 = source
    v = np.cos(2 * np.pi * lam_frac * z)             # forward wave at t = 0
    ax.axhline(0, color="#c7d2e0", lw=1.0)
    ax.plot(z, v, color=NAVY, lw=3.0)
    ax.plot([0, 1], [v[0], v[-1]], "o", color=NAVY, ms=8, zorder=3)
    ax.set_xlim(-0.04, 1.04); ax.set_ylim(-1.3, 1.75)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["source", "load"])
    ax.set_yticks([])
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color("#c7d2e0")
    ax.tick_params(colors=GRAY, length=0, labelsize=15)
    ax.text(0.5, 1.72, label, fontsize=20, color=INK, ha="center", va="top", fontstyle="italic")
    save(fig, name)


# ---------------------------------------------------------------------------
def resistor(ax, x0, y0, x1, y1, n=6, amp=0.16, lw=1.6, color=INK):
    """Zigzag between two points (horizontal or vertical)."""
    t = np.linspace(0, 1, 2 * n + 1)
    off = np.zeros_like(t); off[1:-1:2] = amp; off[2:-1:2] = -amp
    if y0 == y1:
        ax.plot(x0 + (x1 - x0) * t, y0 + off, color=color, lw=lw, solid_joinstyle="miter")
    else:
        ax.plot(x0 + off, y0 + (y1 - y0) * t, color=color, lw=lw, solid_joinstyle="miter")


def inductor(ax, x0, x1, y, n=4, r=None, lw=1.6, color=INK):
    r = r or (x1 - x0) / (2 * n)
    for k in range(n):
        c = x0 + r + 2 * r * k
        th = np.linspace(np.pi, 0, 40)
        ax.plot(c + r * np.cos(th), y + r * np.sin(th), color=color, lw=lw)


def capacitor(ax, x, y0, y1, gap=0.14, w=0.34, lw=1.6, color=INK):
    ym = (y0 + y1) / 2
    ax.plot([x, x], [y0, ym + gap / 2], color=color, lw=lw)
    ax.plot([x, x], [ym - gap / 2, y1], color=color, lw=lw)
    ax.plot([x - w, x + w], [ym + gap / 2] * 2, color=color, lw=2.4)
    ax.plot([x - w, x + w], [ym - gap / 2] * 2, color=color, lw=2.4)


def terminal(ax, x, y):
    ax.add_patch(Circle((x, y), 0.08, fc="white", ec=INK, lw=1.4, zorder=4))


FADE = "#b9c2cc"   # elements a frame is not about


def lumped_cell(name="L03-lumped-cell.svg", mode="all"):
    """One section of the line, drawn to sit beside a step column. `mode`
    picks what the frame is talking about:

    "all"       every element, for the frame that introduces the section
    "kvl"       the series elements and the loop Kirchhoff's voltage law runs around
    "kcl"       the shunt elements and the node Kirchhoff's current law is written at
    "pairs"     the series pair in purple and the shunt pair in teal, for
                the frame that sets the two telegrapher's equations side by side
    "lossless"  R' and G' removed: the section of a lossless line
    """
    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb, xe = 3.6, 0.0, 11.2           # rails, and the output terminals
    ym = (yt + yb) / 2
    big = 18                               # label size: read from the back of the room
    lossless = mode == "lossless"
    # On a Kirchhoff frame the two elements in the equation take the two
    # colors their terms have in the steps (purple, then teal), and the other
    # pair fades. Nothing else on the section is colored.
    kvl, kcl = mode == "kvl", mode == "kcl"
    r_c = PURPLE if kvl else (FADE if kcl else INK)
    l_c = TEAL if kvl else (FADE if kcl else INK)
    g_c = PURPLE if kcl else (FADE if kvl else INK)
    c_c = TEAL if kcl else (FADE if kvl else INK)
    if mode == "pairs":
        r_c = l_c = PURPLE
        g_c = c_c = TEAL
    lab_c = lambda col: NAVY if col == INK else col
    # top rail: terminal, R'dz, L'dz, junction, terminal
    if lossless:
        ax.plot([0, 3.5], [yt, yt], color=INK, lw=1.6)
    else:
        ax.plot([0, 1.5], [yt, yt], color=INK, lw=1.6)
        resistor(ax, 1.5, yt, 3.1, yt, color=r_c, lw=1.9)
        ax.plot([3.1, 3.5], [yt, yt], color=INK, lw=1.6)
    inductor(ax, 3.5, 5.1, yt, color=l_c, lw=1.9)
    ax.plot([5.1, xe], [yt, yt], color=INK, lw=1.6)
    ax.plot([0, xe], [yb, yb], color=INK, lw=1.6)
    # shunt G'dz and C'dz
    xg, xc = 6.6, 7.8
    if not lossless:
        ax.plot([xg, xg], [yt, ym + 0.7], color=g_c, lw=1.6)
        resistor(ax, xg, ym + 0.7, xg, ym - 0.7, color=g_c, lw=1.9)
        ax.plot([xg, xg], [ym - 0.7, yb], color=g_c, lw=1.6)
    capacitor(ax, xc, yt, yb, color=c_c, lw=1.9)
    for x in ((xc,) if lossless else (xg, xc)):
        for y in (yt, yb):
            ax.add_patch(Circle((x, y), 0.06, fc=INK, ec=INK, zorder=3))
    for x in (0, xe):
        for y in (yt, yb):
            terminal(ax, x, y)
    # element labels
    if not lossless:
        lab(ax, 2.3, yt + 0.36, "R′Δz", size=big, color=lab_c(r_c), va="bottom")
        lab(ax, xg - 0.36, ym, "G′Δz", size=big, color=lab_c(g_c), ha="right")
    lab(ax, 4.3, yt + 0.52, "L′Δz", size=big, color=lab_c(l_c), va="bottom")
    lab(ax, xc + 0.5, ym, "C′Δz", size=big, color=lab_c(c_c), ha="left")
    # Port voltages, written along the gap between each pair of terminals: a
    # label set level would take a third of the width, and the drawing has to
    # fill a narrow column with room inside it to write.
    for x, txt, side in ((0, "v(z, t)", -1), (xe, "v(z + Δz, t)", 1)):
        ax.text(x + side * 0.8, ym, txt, fontsize=big - 1, color=INK, fontstyle="italic",
                rotation=90, ha="center", va="center")
        ax.text(x, yt - 0.55, "+", ha="center", va="center", fontsize=15, color=INK)
        ax.text(x, yb + 0.5, "−", ha="center", va="center", fontsize=17, color=INK)
    # port currents
    ax.add_patch(FancyArrowPatch((0.2, yt), (1.0, yt), arrowstyle="-|>",
                                 mutation_scale=16, color=INK, lw=1.6))
    lab(ax, -0.35, yt + 0.36, "i(z, t)", size=big - 1, ha="left", va="bottom")
    ax.add_patch(FancyArrowPatch((xe - 1.0, yt), (xe - 0.2, yt), arrowstyle="-|>",
                                 mutation_scale=16, color=INK, lw=1.6))
    ax.text(xe + 0.35, yt + 0.36, "i(z + Δz, t)", fontsize=big - 1, color=INK, fontstyle="italic",
            ha="right", va="bottom")
    if mode == "kvl":
        # the direction Kirchhoff's voltage law runs around the section: up
        # the input terminals, through the series elements, down the output
        # terminals, and back along the return conductor
        t = np.radians(np.linspace(215, -100, 90))
        cx, cy, r = 3.3, ym, 1.0
        ax.plot(cx + r * np.cos(t), cy + r * np.sin(t), color=GRAY, lw=1.8, zorder=4)
        ax.add_patch(FancyArrowPatch((cx + r * np.cos(t[-5]), cy + r * np.sin(t[-5])),
                                     (cx + r * np.cos(t[-1]), cy + r * np.sin(t[-1])),
                                     arrowstyle="-|>", mutation_scale=18, color=GRAY, lw=1.8, zorder=4))
        ax.text(cx, cy, "loop", ha="center", va="center", fontsize=15, color=GRAY)
    if mode == "kcl":
        # the node the shunt elements hang from
        ax.add_patch(Circle(((xg + xc) / 2, yt), 0.85, fc="none", ec=GRAY, lw=1.6,
                            ls=(0, (5, 3)), zorder=4))
        ax.text((xg + xc) / 2, yt + 0.95, "node", ha="center", va="bottom", fontsize=15, color=GRAY)
    # length bracket
    ax.annotate("", xy=(xe, -0.6), xytext=(0, -0.6),
                arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.2))
    lab(ax, xe / 2, -0.78, "Δz", size=big, color=GRAY, va="top")
    ax.set_xlim(-1.3, xe + 1.3)
    ax.set_ylim(-1.5, yt + (1.8 if mode == "kcl" else 1.3))
    save(fig, name)


def chain():
    """The line cut into sections of length Δz, each one a small circuit.
    Wide, for a figure-first frame. The one section the steps talk about has
    a purple outline, the color of Δz ≪ λ in the first step; nothing is a
    dark fill."""
    fig, ax = plt.subplots(figsize=(12.4, 3.3))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb, n, w = 1.2, 0.0, 9, 1.5
    hot_k = 4
    ax.plot([-0.9, n * w + 0.9], [yt, yt], color=INK, lw=1.6)
    ax.plot([-0.9, n * w + 0.9], [yb, yb], color=INK, lw=1.6)
    for k in range(n):
        hot = k == hot_k
        ax.add_patch(Rectangle((k * w + 0.12, yb - 0.22), w - 0.24, yt - yb + 0.44,
                               fc="#f4ecf3" if hot else FILL, ec=PURPLE if hot else "#9db7d1",
                               lw=2.4 if hot else 1.1, zorder=3))
        ax.text(k * w + w / 2, (yt + yb) / 2, "R′ L′\nG′ C′", ha="center", va="center",
                fontsize=14, color=INK if hot else GRAY, fontstyle="italic", zorder=4,
                linespacing=1.35)
    ax.text(-1.0, (yt + yb) / 2, "source", ha="right", va="center", fontsize=15, color=GRAY)
    ax.text(n * w + 1.0, (yt + yb) / 2, "load", ha="left", va="center", fontsize=15, color=GRAY)
    x0, x1 = hot_k * w + 0.12, (hot_k + 1) * w - 0.12
    ax.annotate("", xy=(x1, yb - 0.55), xytext=(x0, yb - 0.55),
                arrowprops=dict(arrowstyle="<|-|>", color=PURPLE, lw=1.4))
    ax.text((x0 + x1) / 2, yb - 0.72, "Δz ≪ λ", ha="center", va="top", fontsize=19, color=PURPLE,
            fontstyle="italic")
    ax.annotate("", xy=(n * w, yt + 0.62), xytext=(0, yt + 0.62),
                arrowprops=dict(arrowstyle="<|-|>", color=GRAY, lw=1.2))
    ax.text(n * w / 2, yt + 0.76, "ℓ, many wavelengths", ha="center", va="bottom",
            fontsize=16, color=GRAY)
    ax.set_xlim(-2.4, n * w + 2.0); ax.set_ylim(-1.5, 2.6)
    save(fig, "L03-chain.svg")


def roadmap():
    """The lesson in three pictures, one above each caption of a figure-first
    frame: the voltage along a long wire, the wire as a chain of sections,
    and one section with its four elements. No labels: the captions name
    each part."""
    fig, axs = plt.subplots(1, 3, figsize=(12.4, 2.7))
    for ax in axs:
        ax.axis("off"); ax.set_xlim(-0.6, 10.0); ax.set_ylim(-0.7, 3.1)
    yt, yb = 2.0, 0.0

    ax = axs[0]                                         # a wire that is not short
    ax.plot([0, 9.4], [yt, yt], color=INK, lw=1.6)
    ax.plot([0, 9.4], [yb, yb], color=INK, lw=1.6)
    x = np.linspace(0, 9.4, 400)
    ax.plot(x, 1.0 + 0.62 * np.cos(2 * np.pi * 1.5 * x / 9.4), color=NAVY, lw=2.8)
    for xx in (0, 9.4):
        for y in (yt, yb):
            terminal(ax, xx, y)

    ax = axs[1]                                         # a chain of sections
    ax.plot([0, 9.4], [yt, yt], color=INK, lw=1.6)
    ax.plot([0, 9.4], [yb, yb], color=INK, lw=1.6)
    n, w = 5, 9.4 / 5
    for k in range(n):
        ax.add_patch(Rectangle((k * w + 0.16, yb - 0.3), w - 0.32, yt - yb + 0.6,
                               fc=FILL, ec="#9db7d1", lw=1.2, zorder=3))
    for xx in (0, 9.4):
        for y in (yt, yb):
            terminal(ax, xx, y)

    ax = axs[2]                                         # one section
    ax.plot([0, 0.9], [yt, yt], color=INK, lw=1.6)
    resistor(ax, 0.9, yt, 2.5, yt)
    ax.plot([2.5, 2.9], [yt, yt], color=INK, lw=1.6)
    inductor(ax, 2.9, 4.5, yt)
    ax.plot([4.5, 9.4], [yt, yt], color=INK, lw=1.6)
    ax.plot([0, 9.4], [yb, yb], color=INK, lw=1.6)
    ax.plot([5.9, 5.9], [yt, 1.65], color=INK, lw=1.6)
    resistor(ax, 5.9, 1.65, 5.9, 0.35)
    ax.plot([5.9, 5.9], [0.35, yb], color=INK, lw=1.6)
    capacitor(ax, 7.6, yt, yb)
    for xx in (0, 9.4):
        for y in (yt, yb):
            terminal(ax, xx, y)
    fig.subplots_adjust(wspace=0.06, left=0.01, right=0.99)
    save(fig, "L03-roadmap.svg")


def two_port():
    """Source, line, and load, drawn for the narrow track beside a step
    column, with room around the line to write on."""
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.set_aspect("equal"); ax.axis("off")
    yt, yb = 2.0, 0.0
    xa, xb = 1.9, 6.2                      # the two ends of the line
    # source: circle with a sine, series Zs
    ax.plot([0, 0], [yb, 0.55], color=INK, lw=1.6)
    ax.plot([0, 0], [1.45, yt], color=INK, lw=1.6)
    ax.add_patch(Circle((0, 1.0), 0.45, fc="white", ec=INK, lw=1.6))
    s = np.linspace(-0.25, 0.25, 50)
    ax.plot(s, 1.0 + 0.14 * np.sin(2 * np.pi * s / 0.5), color=INK, lw=1.4)
    lab(ax, -1.0, 1.0, "V", "s", size=18, ha="right")
    ax.plot([0, 0.4], [yt, yt], color=INK, lw=1.6)
    ax.add_patch(Rectangle((0.4, yt - 0.22), 1.0, 0.44, fc="white", ec=INK, lw=1.6))
    lab(ax, 0.82, yt + 0.38, "Z", "s", size=18, va="bottom")
    ax.plot([1.4, xa], [yt, yt], color=INK, lw=1.6)
    ax.plot([0, xa], [yb, yb], color=INK, lw=1.6)
    # the line: two thick conductors
    ax.plot([xa, xb], [yt, yt], color=NAVY, lw=5.0, solid_capstyle="butt")
    ax.plot([xa, xb], [yb, yb], color=NAVY, lw=5.0, solid_capstyle="butt")
    lab(ax, (xa + xb) / 2 - 0.1, 1.0, "Z", "0", size=20, color=NAVY)
    # load
    xl = xb + 0.8
    ax.plot([xb, xl], [yt, yt], color=INK, lw=1.6)
    ax.plot([xb, xl], [yb, yb], color=INK, lw=1.6)
    ax.plot([xl, xl], [yt, 1.5], color=INK, lw=1.6)
    ax.plot([xl, xl], [0.5, yb], color=INK, lw=1.6)
    ax.add_patch(Rectangle((xl - 0.22, 0.5), 0.44, 1.0, fc="white", ec=INK, lw=1.6))
    lab(ax, xl + 0.45, 1.0, "Z", "L", size=18, ha="left")
    # z axis
    for x, txt in ((xa, "z = −ℓ"), (xb, "z = 0")):
        ax.plot([x, x], [-0.38, -0.66], color=GRAY, lw=1.2)
        lab(ax, x, -0.8, txt, size=17, color=GRAY, va="top")
    ax.annotate("", xy=(xl + 0.7, -0.52), xytext=(1.1, -0.52),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.2))
    lab(ax, xl + 0.8, -0.52, "z", size=17, color=GRAY, ha="left")
    ax.set_xlim(-1.9, xl + 1.4); ax.set_ylim(-1.6, 3.0)
    save(fig, "L03-two-port.svg")


if __name__ == "__main__":
    roadmap()
    for k in range(3):
        line_types(k)
    electrical_length(0)
    electrical_length(1)
    two_port()
    lumped_cell()
    lumped_cell("L03-cell-kvl.svg", "kvl")
    lumped_cell("L03-cell-kcl.svg", "kcl")
    lumped_cell("L03-cell-pairs.svg", "pairs")
    lumped_cell("L03-cell-lossless.svg", "lossless")
    chain()
