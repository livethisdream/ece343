#!/usr/bin/env python3
"""L23 figures: Laplace's equation solved between conductors.

    L23-bvp.svg             two conductors at known voltages, with the charge
                            on them and the potential between them unknown
    L23-free.svg            the same region, marked charge-free
    L23-rect.svg            flat boundaries at constant z
    L23-cyl.svg             round boundaries at constant rho
    L23-saddle.svg          V = 10(x^2 - y^2) along the x axis and the y axis
    L23-plates.svg          two plates at z = 0 and z = d with their voltages
    L23-parallel-plate.svg  the solution: equipotentials and field between the
                            plates, beside the linear V(z)
    L23-coax-setup.svg      coax cross section with a, b, and the two voltages
    L23-coax.svg            the solution: equipotential circles and the
                            radial field
    L23-rg58.svg            V and |E| across RG-58 at 10 V, with the worked
                            example's four numbers marked
    L23-wedge.svg           the example problem: two plates that meet at 30°
    L23-grid.svg            a grid point and its four neighbors
    L23-relaxation.svg      a grounded square trough with a lid at V0, solved
                            by averaging neighbors: the start, 100 sweeps, and
                            the converged equipotentials

The potential, or the one thing a frame points at, is purple, and the field
is teal, as in the steps beside the figure. A positive surface charge is red
and a negative one navy, which is the usual convention; nothing else is red.

Labels are plain Unicode (see CLAUDE.md); the lesson text does the explaining.

    python3 scripts/graphics/l23_figures.py   ->   book/extras/viz/img/L23-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch, Arc

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, RED, GRAY, INK = "#004a85", "#0067b9", "#b01e24", "#5b6573", "#15202b"
PURPLE = "#8e3a80"    # the potential, or the one thing the frame points at
TEAL = "#0b6b7d"      # the field
AXIS = "#9aa8b6"
FADE = "#b9c2cc"
FILL = "#e3edf6"
METAL = "#9aa8b6"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"

plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})


def lab(ax, x, y, base, sub="", size=15, color=INK, ha="center", va="center", italic=True, bold=False):
    """A symbol with an optional subscript, in plain text (see l03_figures.py)."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va,
                fontstyle="italic" if italic else "normal",
                fontweight="bold" if bold else "normal")
    if not sub:
        return t
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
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


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c7d2e0")
    ax.tick_params(colors=GRAY, labelsize=11)


# ---------------------------------------------------------------------------
def arrow(ax, p0, p1, color=INK, lw=1.8, ms=16, alpha=1.0, z=3):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, alpha=alpha,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0, zorder=z))


def dim(ax, p0, p1, color=GRAY, lw=1.0):
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="<|-|>", color=color, lw=lw,
                                                      shrinkA=0, shrinkB=0))


def signs(ax, pts, sign, size=13):
    for x, y in pts:
        ax.text(x, y, "+" if sign > 0 else "−", color=RED if sign > 0 else NAVY, fontsize=size,
                fontweight="bold", ha="center", va="center", zorder=6)


# ---------------------------------------------------------------------------
def _two_conductors(ax):
    """Two conductors of no special shape, and the surface charge on the
    faces that look at each other, bunched where the gap is narrow."""
    t = np.linspace(0, 2 * np.pi, 200)
    up = np.c_[3.0 + 2.3 * np.cos(t) + 0.25 * np.cos(2 * t), 3.75 + 0.62 * np.sin(t) - 0.35 * np.cos(t) * 0.6]
    lo = np.c_[3.0 + 2.7 * np.cos(t), 0.62 + 0.5 * np.sin(t) + 0.22 * np.sin(2 * t + 0.6)]
    ax.add_patch(Polygon(up, closed=True, fc=METAL, ec=INK, lw=1.2))
    ax.add_patch(Polygon(lo, closed=True, fc=METAL, ec=INK, lw=1.2))
    xs = np.array([1.3, 2.1, 2.7, 3.2, 3.65, 4.1, 4.7])
    half = len(t) // 2
    yu = np.interp(xs, up[half:, 0], up[half:, 1])            # the upper conductor's lower face
    yl = np.interp(xs, lo[:half, 0][::-1], lo[:half, 1][::-1])  # the lower conductor's upper face
    signs(ax, zip(xs, yu - 0.2), +1)
    signs(ax, zip(xs, yl + 0.2), -1)


def bvp():
    """The boundary value problem: the voltages are known, the charge and the
    potential between the conductors are not."""
    fig, ax = plt.subplots(figsize=(6.0, 4.6))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(0, 6.2); ax.set_ylim(-0.1, 4.7)
    _two_conductors(ax)
    lab(ax, 3.0, 3.85, "V = V", "0", size=17, italic=False)
    lab(ax, 3.0, 0.55, "V = 0", size=17, italic=False)
    lab(ax, 3.0, 2.15, "V = ?", size=21, italic=False, color=PURPLE)
    save(fig, "L23-bvp.svg")


def free():
    fig, ax = plt.subplots(figsize=(4.6, 2.8))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.6, 6.8); ax.set_ylim(-0.1, 4.7)
    _two_conductors(ax)
    lab(ax, 2.7, 2.15, "ρ", "v", size=20, color=PURPLE)
    lab(ax, 3.6, 2.15, "= 0", size=20, italic=False, color=PURPLE)
    save(fig, "L23-free.svg")


def rect():
    """Flat boundaries: each plate sits where z is constant."""
    fig, ax = plt.subplots(figsize=(4.6, 2.8))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.4, 5.7); ax.set_ylim(-0.7, 3.6)
    ax.add_patch(Rectangle((0.6, 2.3), 4.2, 0.2, fc=METAL, ec=INK, lw=1.0))
    ax.add_patch(Rectangle((0.6, -0.2), 4.2, 0.2, fc=METAL, ec=INK, lw=1.0))
    arrow(ax, (0.0, -0.3), (0.0, 3.3), color=PURPLE, lw=2.4, ms=18)
    lab(ax, -0.4, 3.15, "z", size=22, color=PURPLE)
    ax.plot([-0.12, 0.6], [0, 0], color=PURPLE, lw=1.2, ls=(0, (3, 3)))
    ax.plot([-0.12, 0.6], [2.3, 2.3], color=PURPLE, lw=1.2, ls=(0, (3, 3)))
    lab(ax, 2.7, 1.15, "z = constant", size=16, italic=False, color=GRAY)
    save(fig, "L23-rect.svg")


def cyl():
    """Round boundaries: each conductor sits where rho is constant."""
    fig, ax = plt.subplots(figsize=(4.6, 2.8))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-1.7, 1.7)
    ax.add_patch(Circle((0, 0), 1.62, fc=METAL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), 1.45, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), 0.42, fc=METAL, ec=INK, lw=1.0))
    u = np.array([np.cos(np.deg2rad(35)), np.sin(np.deg2rad(35))])
    arrow(ax, (0, 0), 1.45 * u, color=PURPLE, lw=2.4, ms=18, z=5)
    lab(ax, *(0.98 * u + np.array([-0.12, 0.26])), "ρ", size=22, color=PURPLE)
    lab(ax, 0, -0.82, "ρ = constant", size=14, italic=False, color=GRAY)
    save(fig, "L23-cyl.svg")


def saddle():
    """V = 10(x^2 - y^2): it curves up along x and down along y by the same
    amount, so the two second derivatives cancel."""
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    u = np.linspace(-1.5, 1.5, 200)
    ax.plot(u, 10 * u ** 2, color=PURPLE, lw=3.2)
    ax.plot(u, -10 * u ** 2, color=TEAL, lw=3.2)
    ax.axhline(0, color=AXIS, lw=1.0)
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-25, 25)
    ax.set_xticks([-1, 0, 1]); ax.set_yticks([-20, 0, 20])
    ax.set_xlabel("distance from the origin (m)", color=GRAY, fontsize=14)
    ax.set_ylabel("V (volts)", color=GRAY, fontsize=14)
    ax.text(0, 15, "along x:  V = 10x²", color=PURPLE, fontsize=17, ha="center", va="center")
    ax.text(0, -15, "along y:  V = −10y²", color=TEAL, fontsize=17, ha="center", va="center")
    style(ax)
    ax.tick_params(labelsize=13)
    save(fig, "L23-saddle.svg")


def plates():
    """The setup: two wide plates and the voltage on each."""
    fig, ax = plt.subplots(figsize=(6.0, 4.0))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.0, 6.3); ax.set_ylim(-0.75, 3.75)
    ax.add_patch(Rectangle((0.5, 0), 4.2, 2.6, fc=FILL, ec="none"))
    ax.add_patch(Rectangle((0.5, 2.6), 4.2, 0.22, fc=METAL, ec=INK, lw=1.0))
    ax.add_patch(Rectangle((0.5, -0.22), 4.2, 0.22, fc=METAL, ec=INK, lw=1.0))
    arrow(ax, (-0.2, -0.45), (-0.2, 3.5), color=GRAY, lw=1.6, ms=16)
    lab(ax, -0.52, 3.38, "z", size=19, color=GRAY)
    for z, t in ((0, "0"), (2.6, "d")):
        ax.plot([-0.3, 0.5], [z, z], color=GRAY, lw=1.0, ls=(0, (3, 3)))
        lab(ax, -0.5, z, t, size=17, color=GRAY, italic=(t == "d"), ha="right")
    lab(ax, 4.9, 2.71, "V = V", "0", size=18, ha="left", italic=False, color=PURPLE)
    lab(ax, 4.9, -0.11, "V = 0", size=18, ha="left", italic=False, color=PURPLE)
    lab(ax, 2.6, 1.3, "V(z) = ?", size=19, italic=False, color=GRAY)
    save(fig, "L23-plates.svg")


def parallel_plate():
    """The solution: equipotentials (purple) and the field (teal) between the
    plates, beside the straight-line potential."""
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw={"width_ratios": [1.45, 1]})
    a1.set_aspect("equal"); a1.axis("off")
    a1.set_xlim(-1.15, 4.3); a1.set_ylim(-0.4, 2.4)
    a1.add_patch(Rectangle((0, 0), 3.4, 2.0, fc=FILL, ec="none"))
    a1.add_patch(Rectangle((0, 2.0), 3.4, 0.16, fc=METAL, ec=INK, lw=1.0))
    a1.add_patch(Rectangle((0, -0.16), 3.4, 0.16, fc=METAL, ec=INK, lw=1.0))
    for x in np.linspace(0.4, 3.0, 5):
        arrow(a1, (x, 1.88), (x, 0.1), color=TEAL, lw=2.0, ms=15)
    for z in (0.5, 1.0, 1.5):
        a1.plot([0.05, 3.35], [z, z], color=PURPLE, lw=1.6, ls=(0, (3, 3)), zorder=4)
    lab(a1, 3.55, 2.08, "V", "0", size=19, ha="left", italic=False, color=PURPLE)
    lab(a1, 3.55, -0.08, "0", size=19, ha="left", italic=False, color=PURPLE)
    lab(a1, -0.12, 2.08, "z = d", size=17, ha="right", italic=False, color=GRAY)
    lab(a1, -0.12, -0.08, "z = 0", size=17, ha="right", italic=False, color=GRAY)
    lab(a1, 2.05, 1.26, "E", size=21, color=TEAL, italic=False, bold=True)

    z = np.linspace(0, 1, 50)
    a2.plot(z, z, color=PURPLE, lw=3.0)
    a2.set_xlim(0, 1.05); a2.set_ylim(0, 1.1)
    a2.set_xticks([0, 1]); a2.set_xticklabels(["0", "d"])
    a2.set_yticks([0, 1]); a2.set_yticklabels(["0", "V₀"])
    a2.set_xlabel("z", color=GRAY, fontstyle="italic", fontsize=19, labelpad=-10)
    a2.text(0.5, 0.74, "V(z)", color=PURPLE, fontsize=20, ha="right", va="center", fontstyle="italic")
    style(a2)
    a2.tick_params(labelsize=18)
    save(fig, "L23-parallel-plate.svg")


def coax_setup():
    """The setup, drawn large for the pen: the two radii, the two voltages,
    and a point at radius rho between the conductors."""
    fig, ax = plt.subplots(figsize=(5.4, 5.0))
    ax.set_aspect("equal"); ax.axis("off")
    A, B = 0.36, 1.0
    ax.set_xlim(-1.22, 1.5); ax.set_ylim(-1.3, 1.22)
    ax.add_patch(Circle((0, 0), 1.1, fc=METAL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), B, fc=FILL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), A, fc=METAL, ec=INK, lw=1.0))
    u = np.array([np.cos(np.deg2rad(38)), np.sin(np.deg2rad(38))])
    arrow(ax, (0, 0), 0.7 * u, color=PURPLE, lw=2.6, ms=18, z=5)
    ax.add_patch(Circle(0.7 * u, 0.028, fc=PURPLE, ec="none", zorder=6))
    lab(ax, *(0.7 * u + np.array([0.02, 0.11])), "ρ", size=20, color=PURPLE)
    dim(ax, (0, 0), (-A, 0))
    lab(ax, -A / 2, -0.09, "a", size=17, color=GRAY)
    dim(ax, (0, 0), (0, -B))
    lab(ax, 0.08, -0.68, "b", size=17, color=GRAY)
    lab(ax, -0.1, 0.17, "V", "0", size=17, italic=False)
    ax.plot([1.05 * np.cos(-0.5), 1.2], [1.05 * np.sin(-0.5), -0.62], color=GRAY, lw=1.0)
    lab(ax, 1.22, -0.72, "V = 0", size=17, italic=False, ha="left", color=GRAY)
    save(fig, "L23-coax-setup.svg")


def coax():
    """The solution: equipotential circles (purple) and the radial field
    (teal), which is strongest at the inner conductor."""
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    ax.set_aspect("equal"); ax.axis("off")
    A, B = 0.36, 1.0
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.15, 1.15)
    ax.add_patch(Circle((0, 0), 1.1, fc=METAL, ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), B, fc=FILL, ec=INK, lw=1.0))
    for frac in (0.25, 0.5, 0.75):
        r = A * (B / A) ** frac
        ax.add_patch(Circle((0, 0), r, fc="none", ec=PURPLE, lw=1.8, ls=(0, (3, 3))))
    for th in np.linspace(0, 2 * np.pi, 9)[:-1] + np.pi / 8:
        u = np.array([np.cos(th), np.sin(th)])
        arrow(ax, (A + 0.02) * u, 0.96 * u, color=TEAL, lw=2.4, ms=18)
    ax.add_patch(Circle((0, 0), A, fc=METAL, ec=INK, lw=1.0))
    lab(ax, -0.04, 0, "V", "0", size=18, italic=False)
    u = np.array([np.cos(np.pi / 8), np.sin(np.pi / 8)])
    lab(ax, *(0.74 * u + np.array([0.02, 0.13])), "E", size=20, color=TEAL, italic=False, bold=True)
    lab(ax, 0.0, -0.685, "V", size=20, color=PURPLE)
    save(fig, "L23-coax.svg")


def rg58():
    """The worked example: RG-58 with 10 V on the inner conductor. The
    potential on top, the field under it, and the four numbers we compute."""
    a, b, V0 = 0.405, 1.475, 10.0
    L = np.log(b / a)
    rho = np.linspace(a, b, 200)
    V = V0 * np.log(b / rho) / L
    E = V0 / (rho * 1e-3 * L) / 1e3            # kV/m
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.0, 5.2), sharex=True, gridspec_kw={"hspace": 0.16})
    a1.plot(rho, V, color=PURPLE, lw=3.0)
    rm = 0.94
    Vm = V0 * np.log(b / rm) / L
    a1.plot([rm, rm], [0, Vm], color=PURPLE, lw=1.0, ls=(0, (3, 3)))
    a1.plot([rm], [Vm], "o", color=PURPLE, ms=8)
    a1.text(rm + 0.05, Vm + 0.7, "3.49 V", color=PURPLE, fontsize=15, ha="left", va="center")
    a1.text(a + 0.06, 9.6, "10 V", color=PURPLE, fontsize=15, ha="left", va="center")
    a1.set_ylim(0, 11); a1.set_yticks([0, 5, 10])
    a1.set_ylabel("V (volts)", color=GRAY, fontsize=14)
    a2.plot(rho, E, color=TEAL, lw=3.0)
    a2.plot([a, b], [E[0], E[-1]], "o", color=TEAL, ms=8)
    a2.text(a + 0.07, E[0], "19.1 kV/m", color=TEAL, fontsize=15, ha="left", va="center")
    a2.text(b - 0.03, E[-1] + 3.6, "5.24 kV/m", color=TEAL, fontsize=15, ha="right", va="center")
    a2.set_ylim(0, 22); a2.set_yticks([0, 10, 20])
    a2.set_ylabel("|E| (kV/m)", color=GRAY, fontsize=14)
    a2.set_xlim(0.3, 1.56)
    a2.set_xticks([a, rm, b]); a2.set_xticklabels(["a = 0.405", "0.94", "b = 1.475"])
    a2.set_xlabel("ρ (mm)", color=GRAY, fontsize=14)
    for ax in (a1, a2):
        style(ax)
        ax.tick_params(labelsize=13)
    save(fig, "L23-rg58.svg")


def wedge():
    """The example problem: two plates in the half planes phi = 0 and
    phi = 30 degrees, seen along the z axis. Drawn plain, for the pen."""
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.5, 6.4); ax.set_ylim(-0.6, 3.3)
    u = np.array([np.cos(np.pi / 6), np.sin(np.pi / 6)])
    n = np.array([-u[1], u[0]])
    ax.plot([0.25, 5.2], [0, 0], color=GRAY, lw=5.0, solid_capstyle="butt")
    ax.plot(*zip(0.25 * u, 5.2 * u), color=GRAY, lw=5.0, solid_capstyle="butt")
    ax.add_patch(Circle((0, 0), 0.06, fc=GRAY, ec="none"))
    lab(ax, -0.1, -0.3, "z axis", size=13, italic=False, color=GRAY)
    ax.add_patch(Arc((0, 0), 2.6, 2.6, theta1=0, theta2=30, color=GRAY, lw=1.2))
    lab(ax, 1.62, 0.4, "30°", size=15, italic=False, color=GRAY)
    lab(ax, 5.35, -0.02, "0 V", size=17, italic=False, ha="left", color=GRAY)
    lab(ax, *(5.35 * u + np.array([0.0, 0.1])), "60 V", size=17, italic=False, ha="left", color=GRAY)
    save(fig, "L23-wedge.svg")


def grid():
    """A grid point and its four neighbors, a spacing h apart."""
    fig, ax = plt.subplots(figsize=(5.4, 4.2))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-2.2, 1.7)
    for k in (-1, 0, 1):
        ax.plot([-2.4, 2.4], [k, k], color=FADE, lw=1.0, zorder=0)
    for k in (-2, -1, 0, 1, 2):
        ax.plot([-2.4, 2.4], [0, 0], color=FADE, lw=1.0, zorder=0)
        ax.plot([k, k], [-1.6, 1.6], color=FADE, lw=1.0, zorder=0)
    for i in (-2, -1, 0, 1, 2):
        for j in (-1, 0, 1):
            ax.add_patch(Circle((i, j), 0.06, fc=FADE, ec="none", zorder=1))
    ax.plot([-1, 1], [0, 0], color=PURPLE, lw=2.2, zorder=2)
    ax.plot([0, 0], [-1, 1], color=PURPLE, lw=2.2, zorder=2)
    for (x, y), s, dx, dy in (((1, 0), "E", 0.3, 0.26), ((-1, 0), "W", -0.44, 0.3),
                              ((0, 1), "N", 0.3, 0.26), ((0, -1), "S", 0.3, -0.26)):
        ax.add_patch(Circle((x, y), 0.13, fc=PURPLE, ec="none", zorder=4))
        lab(ax, x + dx, y + dy, "V", s, size=20, color=PURPLE)
    ax.add_patch(Circle((0, 0), 0.14, fc=BLUE, ec="none", zorder=4))
    lab(ax, -0.6, -0.36, "V(x, y)", size=18, color=BLUE)
    dim(ax, (1, -1.75), (2, -1.75))
    lab(ax, 1.5, -2.02, "h", size=19, color=GRAY)
    ax.plot([1, 1], [-1.6, -1.9], color=GRAY, lw=0.8); ax.plot([2, 2], [-1.6, -1.9], color=GRAY, lw=0.8)
    save(fig, "L23-grid.svg")


def relaxation():
    """Three stages of the averaging loop on the trough: the boundary values
    with a zero guess inside, the potential after 100 sweeps, and the
    converged equipotentials. The lid, at V0, is purple."""
    n = 41
    x = np.linspace(0, 1, n)
    X, Y = np.meshgrid(x, x)
    levels = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]

    def sweep(count):
        V = np.zeros((n, n))
        V[-1, 1:-1] = 1.0             # the lid, at V0; the other three walls at 0
        for _ in range(count):
            V[1:-1, 1:-1] = 0.25 * (V[2:, 1:-1] + V[:-2, 1:-1] + V[1:-1, 2:] + V[1:-1, :-2])
        return V

    fig, axs = plt.subplots(1, 3, figsize=(10.0, 2.9), gridspec_kw={"wspace": 0.0})
    for ax in axs:
        ax.set_aspect("equal"); ax.axis("off")
        ax.set_xlim(-0.3, 1.5); ax.set_ylim(-0.28, 1.24)
        ax.plot([0, 0, 1, 1], [1, 0, 0, 1], color=GRAY, lw=3.0, solid_joinstyle="miter")
        ax.plot([0.02, 0.98], [1.02, 1.02], color=PURPLE, lw=4.0, solid_capstyle="butt")
        lab(ax, 0.43, 1.14, "V = V", "0", size=19, italic=False, color=PURPLE)
        lab(ax, 1.05, 0.5, "V = 0", size=19, italic=False, color=GRAY, ha="left")
    # the start: grid points, all zero inside
    g = np.linspace(0, 1, 9)[1:-1]
    for gx in g:
        for gy in g:
            axs[0].add_patch(Circle((gx, gy), 0.016, fc=AXIS, ec="none"))
    for ax, count, name in ((axs[1], 100, ""), (axs[2], 6000, "")):
        V = sweep(count)
        cs = ax.contour(X, Y, V, levels=levels, colors=BLUE, linewidths=1.5)
        if count > 1000:
            # Label each contour where it crosses the centerline. Left to itself,
            # clabel puts 0.7 in the top corner, where the contours crowd together.
            mid = V[:, n // 2]
            spots = [(0.5, float(np.interp(lv, mid, x))) for lv in (0.1, 0.25, 0.5)]
            cs2 = ax.contour(X, Y, V, levels=[0.25], colors=BLUE, linewidths=1.5)
            ax.clabel(cs, levels=[0.1], fmt=lambda v: f"{v:.2g}", fontsize=16, inline=True,
                      manual=[spots[0]])
            ax.clabel(cs2, fmt=lambda v: "0.25", fontsize=16, inline=True, manual=[spots[1]])
    for ax, name in zip(axs, ("start: zero inside", "after 100 sweeps", "no further change")):
        ax.text(0.5, -0.16, name, color=GRAY, fontsize=19, ha="center", va="center")
    save(fig, "L23-relaxation.svg")


if __name__ == "__main__":
    for f in (bvp, free, rect, cyl, saddle, plates, parallel_plate, coax_setup, coax, rg58,
              wedge, grid, relaxation):
        f()
