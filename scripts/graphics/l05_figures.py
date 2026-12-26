#!/usr/bin/env python3
"""L05 figures: characteristic impedance, phase velocity, wavelength, and loss.

    L05-wave-currents.svg    the current each wave carries, V0+/Z0 and V0-/Z0
    L05-z0-one-wave.svg      three panels for what Z0 means: one traveling
    L05-z0-endless.svg       wave, a source on an endless line, and the same
    L05-z0-load.svg          source on a load of Z0
    L05-phase-velocity.svg   a crest at t and at t + Δt
    L05-wavelength.svg       one wavelength is 2π of phase
    L05-lossless-beta.svg    three panels for the lossless line against
    L05-lossless-vp.svg      frequency: β rises in proportion, and vp and Z0
    L05-lossless-z0.svg      stay constant
    L05-sqrt-approx.svg      √(1 + x) against 1 + x/2 (in the reading text)
    L05-decay.svg            a wave under its envelope e^(−αz), drawn wide
    L05-coax-loss.svg        where R′ and G′ are in a coaxial cable
    L05-attenuation.svg      conductor loss, dielectric loss, and their sum, in
                             dB per 100 m, from the low-loss formula
                             alpha = R'/(2 Z0) + G' Z0 / 2
    L05-power-100mhz.svg     two panels: the fraction of the power left along
    L05-power-1ghz.svg       the cable at 100 MHz and at 1 GHz

A figure beside a step column is about 6 in wide with 13 to 17 pt type; a
panel of a `compare` frame is 4.6 in wide, and the one `figure-first` figure
is 12 in wide. Purple and teal mark the quantities the steps color (VOICE 28).

RG-58 as the course models it (project/ROADMAP.md): copper conductors,
a = 0.405 mm, b = 1.475 mm, polyethylene with eps_r = 2.25 and a loss tangent
of 2e-4. R' comes from the skin-effect formula on the equation sheet, and
G' = omega C' tan(delta). Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l05_figures.py   ->   book/extras/viz/img/L05-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, GRAY, INK = "#004a85", "#0067b9", "#5b6573", "#15202b"
PURPLE, TEAL = "#8e3a80", "#0b6b7d"     # the two colored quantities a frame may have
RULE, FADE = "#c7d2e0", "#b9c2cc"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"
plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})

A, B, ER, SIGMA, TAN_D = 0.405e-3, 1.475e-3, 2.25, 5.8e7, 2e-4
MU0, EPS0 = 4e-7 * np.pi, 8.854e-12
LN = np.log(B / A)
L_P = MU0 / (2 * np.pi) * LN
C_P = 2 * np.pi * ER * EPS0 / LN
Z0 = np.sqrt(L_P / C_P)
NP_TO_DB_PER_100M = 100 * 20 / np.log(10)          # 8.686 dB/Np, times 100 m


def save(fig, name, tight=True):
    """`tight=False` keeps the canvas as drawn, so the panels of one `compare`
    frame come out the same size and line up."""
    buf = io.StringIO()
    if tight:
        fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    else:
        fig.savefig(buf, format="svg", transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def alphas(f):
    """Conductor and dielectric attenuation in dB per 100 m at frequency f."""
    w = 2 * np.pi * f
    rs = np.sqrt(np.pi * f * MU0 / SIGMA)
    r_p = (1 / A + 1 / B) * rs / (2 * np.pi)
    g_p = w * C_P * TAN_D
    return r_p / (2 * Z0) * NP_TO_DB_PER_100M, g_p * Z0 / 2 * NP_TO_DB_PER_100M


def bare(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)


def arrow(ax, p0, p1, color=INK, lw=2.2, ms=16, style="-|>", z=3):
    ax.annotate("", xy=p1, xytext=p0, zorder=z,
                arrowprops=dict(arrowstyle=style, color=color, lw=lw, mutation_scale=ms,
                                shrinkA=0, shrinkB=0))


def sup(ax, x, y, base, power, size=15, color=INK, ha="left", va="center"):
    """`base` with `power` as a superscript, in plain text."""
    t = ax.text(x, y, base, fontsize=size, color=color, ha=ha, va=va, fontstyle="italic")
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    w = bb.width / fig.dpi * 72
    shift = {"center": w / 2, "left": w, "right": 0}[ha]
    ax.annotate(power, (x, y), xytext=(shift + 0.5, size * 0.38), textcoords="offset points",
                fontsize=size * 0.72, color=color, ha="left", va=va, fontstyle="italic")


# ---------------------------------------------------------------------------
def wave_currents():
    """The line each traveling wave is on and the current it carries: the
    incident wave in purple and the reflected wave in teal, as the steps
    color them."""
    fig, axs = plt.subplots(2, 1, figsize=(6.0, 4.6))
    rows = ((PURPLE, +1, "incident", "V₀⁺"), (TEAL, -1, "reflected", "V₀⁻"))
    for ax, (col, d, name, v0) in zip(axs, rows):
        bare(ax)
        ax.set_xlim(-0.08, 1.08)
        x0, x1 = (0.36, 0.64) if d > 0 else (0.64, 0.36)
        for y in (0.0, 1.0):
            ax.plot([0, 1], [y, y], color=INK, lw=1.8)
        ax.text(0.06, 0.78, "+", ha="center", va="center", fontsize=14, color=INK)
        ax.text(0.06, 0.2, "−", ha="center", va="center", fontsize=16, color=INK)
        ax.text(0.11, 0.5, v0, ha="left", va="center", fontsize=16, color=INK, fontstyle="italic")
        arrow(ax, (x0, 1.0), (x1, 1.0), color=col, lw=3.0, ms=20, z=4)
        arrow(ax, (x1, 0.0), (x0, 0.0), color=col, lw=3.0, ms=20, z=4)
        ax.text(0.5, 1.2, v0 + "/Z₀", ha="center", va="bottom", fontsize=17, color=col,
                fontstyle="italic")
        ax.text(1.0, 0.5, name + ",\ntravels in " + ("+z" if d > 0 else "−z"), ha="right",
                va="center", fontsize=13, color=GRAY)
        ax.set_ylim(-0.4, 1.75)
    fig.subplots_adjust(hspace=0.18)
    save(fig, "L05-wave-currents.svg")


def _source(ax):
    """A sinusoidal source and the two leads to the line's input at x = 1.4."""
    ax.add_patch(Circle((0, 0.7), 0.42, fc="none", ec=INK, lw=1.6, zorder=3))
    ax.plot(np.linspace(-0.22, 0.22, 40), 0.7 + 0.16 * np.sin(np.linspace(0, 2 * np.pi, 40)),
            color=INK, lw=1.4, zorder=4)
    ax.plot([0, 0, 1.4], [1.12, 1.4, 1.4], color=INK, lw=1.8)
    ax.plot([0, 0, 1.4], [0.28, 0.0, 0.0], color=INK, lw=1.8)


def z0_panel(k):
    """One panel of "What Z0 Means". 0: one traveling wave, with its voltage
    and its current. 1: a source on a line with no end. 2: the same source on
    a load of Z0. The three share a scale; purple marks Z0."""
    fig, ax = plt.subplots(figsize=(4.6, 1.75))
    ax.set_aspect("equal"); bare(ax)
    ax.set_xlim(-0.6, 7.4); ax.set_ylim(-0.8, 2.25)
    if k == 0:
        for y in (0.0, 1.4):
            ax.plot([-0.3, 7.1], [y, y], color=INK, lw=1.8)
        xs = np.linspace(1.5, 5.3, 200)
        ax.plot(xs, 0.7 + 0.36 * np.cos(2 * np.pi * (xs - 1.5) / 1.5), color=NAVY, lw=2.4)
        arrow(ax, (5.45, 0.7), (6.45, 0.7), color=NAVY, lw=2.4, ms=18)
        ax.text(0.15, 1.08, "+", ha="center", va="center", fontsize=14, color=INK)
        ax.text(0.15, 0.3, "−", ha="center", va="center", fontsize=16, color=INK)
        ax.text(0.45, 0.7, "V₀⁺", ha="left", va="center", fontsize=17, color=INK, fontstyle="italic")
        arrow(ax, (2.6, 1.4), (4.2, 1.4), color=NAVY, lw=3.0, ms=20, z=4)
        ax.text(3.4, 1.62, "I₀⁺", ha="center", va="bottom", fontsize=17, color=NAVY,
                fontstyle="italic")
        name = "L05-z0-one-wave.svg"
    elif k == 1:
        _source(ax)
        for y in (0.0, 1.4):
            ax.plot([1.4, 5.2], [y, y], color=INK, lw=1.8)
            ax.plot([5.2, 6.6], [y, y], color=INK, lw=1.8, ls=(0, (2.5, 2.5)))
        xs = np.linspace(2.3, 4.9, 200)
        ax.plot(xs, 0.7 + 0.36 * np.cos(2 * np.pi * (xs - 2.3) / 1.3), color=NAVY, lw=2.4)
        arrow(ax, (5.05, 0.7), (5.95, 0.7), color=NAVY, lw=2.4, ms=18)
        ax.text(6.75, 0.7, "∞", ha="left", va="center", fontsize=22, color=GRAY)
        # what the source sees, looking into the line
        ax.plot([1.4, 1.4], [-0.45, 1.85], color=PURPLE, lw=1.2, ls=":")
        arrow(ax, (1.4, -0.45), (2.3, -0.45), color=PURPLE, lw=2.0, ms=15)
        ax.text(2.45, -0.45, "Z₀", ha="left", va="center", fontsize=18, color=PURPLE,
                fontstyle="italic")
        name = "L05-z0-endless.svg"
    else:
        _source(ax)
        ax.plot([1.4, 4.4, 4.4], [1.4, 1.4, 1.15], color=INK, lw=1.8)
        ax.plot([1.4, 4.4, 4.4], [0.0, 0.0, 0.25], color=INK, lw=1.8)
        ax.add_patch(Rectangle((4.1, 0.25), 0.6, 0.9, fc="none", ec=PURPLE, lw=2.4))
        ax.text(4.95, 0.7, "Z₀", ha="left", va="center", fontsize=18, color=PURPLE,
                fontstyle="italic")
        name = "L05-z0-load.svg"
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.01, top=0.99)
    save(fig, name, tight=False)


def lossless_panel(k):
    """One panel of the lossless line against frequency. 0: β rises in
    proportion to f. 1: vp is the same at every frequency. 2: so is Z0."""
    fig, ax = plt.subplots(figsize=(4.6, 2.7))
    f = np.linspace(0, 1, 50)
    lab, y, tag, name = (
        ("β", f * 0.86, "ω√(L′C′)", "L05-lossless-beta.svg"),
        ("vₚ", 0 * f + 0.6, "1/√(L′C′)", "L05-lossless-vp.svg"),
        ("Z₀", 0 * f + 0.6, "√(L′/C′)", "L05-lossless-z0.svg"),
    )[k]
    ax.plot(f, y, color=NAVY, lw=3.2)
    if k == 0:
        ax.text(0.50, 0.56, tag, ha="right", va="bottom", fontsize=18, color=NAVY,
                fontstyle="italic")
    else:
        ax.text(0.5, 0.68, tag, ha="center", va="bottom", fontsize=18, color=NAVY,
                fontstyle="italic")
    ax.set_xlim(0, 1.04); ax.set_ylim(0, 1.0)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("f", color=GRAY, fontsize=16, fontstyle="italic", loc="right")
    ax.set_ylabel(lab, color=GRAY, fontsize=17, fontstyle="italic", rotation=0, loc="top",
                  labelpad=10)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(GRAY); ax.spines[sp].set_linewidth(1.2)
    fig.subplots_adjust(left=0.13, right=0.97, bottom=0.14, top=0.86)
    save(fig, name, tight=False)


def crest(mode="velocity"):
    """The incident wave along z. "velocity": the same crest at t and at
    t + Δt. "wavelength": one instant, with one wavelength and its 2π of phase."""
    fig, ax = plt.subplots(figsize=(6.0, 3.9))
    bare(ax)
    z = np.linspace(0, 2.6, 600)
    ax.plot([0, 2.6], [0, 0], color=RULE, lw=1.2)
    ax.text(2.66, 0, "z", ha="left", va="center", fontsize=15, color=GRAY, fontstyle="italic")
    if mode == "velocity":
        z0, dz = 1.0, 0.38
        ax.plot(z, np.cos(2 * np.pi * (z - z0)), color=NAVY, lw=2.6)
        ax.plot(z, np.cos(2 * np.pi * (z - z0 - dz)), color=BLUE, lw=2.0, ls=(0, (5, 3)), alpha=0.75)
        for zz in (z0, z0 + dz):
            ax.plot([zz, zz], [1.0, 1.32], color=PURPLE, lw=1.0, ls=":")
            ax.plot(zz, 1.0, "o", ms=9, color=PURPLE, zorder=5)
        arrow(ax, (z0, 1.32), (z0 + dz, 1.32), color=PURPLE, lw=2.4, ms=16)
        ax.text(z0 + dz / 2, 1.42, "Δz", ha="center", va="bottom", fontsize=17, color=PURPLE,
                fontstyle="italic")
        ax.text(0.33, -1.12, "at t", ha="center", va="top", fontsize=14, color=NAVY)
        ax.text(1.06, -1.12, "at t + Δt", ha="center", va="top", fontsize=14, color=BLUE)
        ax.set_ylim(-1.55, 1.85)
        name = "L05-phase-velocity.svg"
    else:
        ax.plot(z, np.cos(2 * np.pi * (z - 0.3)), color=NAVY, lw=2.6)
        for zz in (0.3, 1.3):
            ax.plot([zz, zz], [-1.45, 1.3], color=PURPLE, lw=1.0, ls=":")
        arrow(ax, (0.3, 1.3), (1.3, 1.3), color=PURPLE, lw=2.0, ms=15, style="<|-|>")
        ax.text(0.8, 1.38, "λ", ha="center", va="bottom", fontsize=18, color=PURPLE, fontstyle="italic")
        for zz, t in ((0.3, "0"), (0.8, "π"), (1.3, "2π"), (1.8, "3π"), (2.3, "4π")):
            ax.plot([zz, zz], [-1.45, -1.33], color=GRAY, lw=1.2)
            ax.text(zz, -1.52, t, ha="center", va="top", fontsize=14, color=GRAY)
        ax.plot([0, 2.6], [-1.45, -1.45], color=GRAY, lw=1.2)
        ax.text(2.66, -1.45, "βz", ha="left", va="center", fontsize=15, color=GRAY, fontstyle="italic")
        ax.set_ylim(-1.95, 1.85)
        name = "L05-wavelength.svg"
    ax.set_xlim(-0.05, 2.9)
    save(fig, name)


def sqrt_approx():
    """The first-order approximation the low-loss derivation uses."""
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    x = np.linspace(0, 1, 200)
    ax.plot(x, 1 + x / 2, color=PURPLE, lw=2.6)
    ax.plot(x, np.sqrt(1 + x), color=NAVY, lw=2.6)
    ax.text(0.62, 1.335, "1 + x/2", ha="right", va="bottom", fontsize=17, color=PURPLE,
            fontstyle="italic")
    ax.text(0.80, 1.31, "√(1 + x)", ha="left", va="top", fontsize=17, color=NAVY, fontstyle="italic")
    ax.plot([0.2, 0.2], [1.0, np.sqrt(1.2)], color=GRAY, lw=1.0, ls=":")
    ax.plot(0.2, 1.1, "o", ms=6, color=GRAY)
    ax.text(0.22, 1.045, "0.4% apart at x = 0.2", ha="left", va="center", fontsize=13, color=GRAY)
    ax.set_xlim(0, 1.02); ax.set_ylim(1.0, 1.52)
    ax.set_xticks([0, 0.2, 0.5, 1.0]); ax.set_xticklabels(["0", "0.2", "0.5", "1"])
    ax.set_yticks([1.0, 1.25, 1.5]); ax.set_yticklabels(["1", "1.25", "1.5"])
    ax.set_xlabel("x", color=GRAY, fontsize=15, fontstyle="italic")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=13)
    save(fig, "L05-sqrt-approx.svg")


def decay():
    """A wave on a lossy line at one instant, under its envelope. Drawn wide,
    for a `figure-first` frame: the amplitude at z = 0 and at z = ℓ are the
    two the loss compares."""
    fig, ax = plt.subplots(figsize=(12.0, 3.3))
    bare(ax)
    z = np.linspace(0, 1, 900)
    al, ell = 1.5, 0.8
    env = np.exp(-al * z)
    ax.plot([0, 1], [0, 0], color=RULE, lw=1.2)
    ax.plot(z, env * np.cos(2 * np.pi * 10 * z), color=NAVY, lw=2.2)
    for sgn in (1, -1):
        ax.plot(z, sgn * env, color=PURPLE, lw=2.4, ls=(0, (5, 3)))
    sup(ax, 0.215, np.exp(-al * 0.215) + 0.2, "e", "−αz", size=20, color=PURPLE)
    ax.text(1.015, 0, "z", ha="left", va="center", fontsize=16, color=GRAY, fontstyle="italic")
    for zz in (0, ell):
        ax.plot([zz, zz], [-1.36, -1.12], color=GRAY, lw=1.2)
        ax.plot([zz, zz], [-1.12, np.exp(-al * zz)], color=GRAY, lw=1.0, ls=":")
        ax.plot(zz, np.exp(-al * zz), "o", ms=8, color=PURPLE, zorder=5)
    arrow(ax, (0, -1.24), (ell, -1.24), color=GRAY, lw=1.2, ms=12, style="<|-|>")
    ax.text(ell / 2, -1.3, "ℓ", ha="center", va="top", fontsize=18, color=GRAY, fontstyle="italic")
    ax.set_xlim(-0.02, 1.05); ax.set_ylim(-1.75, 1.25)
    save(fig, "L05-decay.svg")


def coax_loss():
    """The cross section of RG-58: the conductor surfaces that set R′ in
    purple and the dielectric that sets G′ in teal."""
    fig, ax = plt.subplots(figsize=(6.0, 4.0))
    ax.set_aspect("equal"); bare(ax)
    a, b, t = 0.405, 1.475, 0.22
    ax.add_patch(Circle((0, 0), b + t, fc="#9aa8b6", ec=INK, lw=1.0))
    ax.add_patch(Circle((0, 0), b, fc="#d5e9ec", ec=PURPLE, lw=4.0))
    ax.add_patch(Circle((0, 0), a, fc="#9aa8b6", ec=PURPLE, lw=4.0))
    arrow(ax, (0, 0), (a * np.cos(0.5), a * np.sin(0.5)), color=INK, lw=1.4, ms=12, z=5)
    ax.text(0.02, -0.02, "a", ha="center", va="top", fontsize=15, color=INK, fontstyle="italic", zorder=6)
    arrow(ax, (0, 0), (b * np.cos(2.5), b * np.sin(2.5)), color=INK, lw=1.4, ms=12, z=5)
    ax.text(-0.72, 0.72, "b", ha="center", va="center", fontsize=15, color=INK, fontstyle="italic")
    ax.text(0.0, -0.98, "G′", ha="center", va="center", fontsize=19, color=TEAL, fontstyle="italic")
    ax.text(2.45, 1.3, "R′", ha="center", va="center", fontsize=19, color=PURPLE, fontstyle="italic")
    for r, th in ((b, 0.5), (a, 0.75)):
        ax.plot([2.2, r * np.cos(th)], [1.22, r * np.sin(th)], color=PURPLE, lw=1.4, zorder=6)
    ax.text(1.95, 0.4, "the current is at\nthe two surfaces", ha="left", va="top", fontsize=12.5,
            color=GRAY)
    ax.set_xlim(-1.85, 3.9); ax.set_ylim(-1.85, 1.85)
    save(fig, "L05-coax-loss.svg")


def attenuation():
    f = np.logspace(6, 10, 400)
    a_c, a_d = alphas(f)

    fig, ax = plt.subplots(figsize=(6.2, 4.5))
    ax.loglog(f, a_c + a_d, color=NAVY, lw=2.8)
    ax.loglog(f, a_c, color=PURPLE, lw=2.0, ls=(0, (5, 3)))
    ax.loglog(f, a_d, color=TEAL, lw=2.0, ls=(0, (5, 3)))
    for fm in (1e8, 1e9):
        tot = sum(alphas(fm))
        ax.plot(fm, tot, "o", color=NAVY, ms=7, zorder=3)
        ax.annotate(f"{tot:.1f}", (fm, tot), xytext=(-8, 8),
                    textcoords="offset points", ha="right", fontsize=14, color=NAVY)
    ax.text(2.2e6, 4.2, "total", ha="left", va="center", fontsize=14, color=NAVY)
    ax.text(1.3e7, 1.35, "R′/2Z₀", ha="left", va="center", fontsize=16, color=PURPLE,
            fontstyle="italic")
    ax.text(1.6e8, 0.12, "G′Z₀/2", ha="left", va="center", fontsize=16, color=TEAL,
            fontstyle="italic")
    ax.set_xlim(1e6, 1e10); ax.set_ylim(1e-3, 300)
    ax.set_xticks([1e6, 1e7, 1e8, 1e9, 1e10])
    ax.set_xticklabels(["1 MHz", "10 MHz", "100 MHz", "1 GHz", "10 GHz"])
    ax.set_ylabel("attenuation (dB per 100 m)", color=GRAY, fontsize=13)
    ax.grid(True, which="major", color="#e3edf6", lw=1.0)
    ax.minorticks_off()
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=12)
    save(fig, "L05-attenuation.svg")


def power_remaining(k):
    """One panel: the fraction of the input power left after a length of
    RG-58 at 100 MHz (k = 0) or 1 GHz (k = 1), with the lesson's case marked.
    The two share their axes so the panels compare."""
    fm, title, ell_c, col, name = (
        (1e8, "100 MHz", 2.0, PURPLE, "L05-power-100mhz.svg"),
        (1e9, "1 GHz", 30.0, TEAL, "L05-power-1ghz.svg"),
    )[k]
    fig, ax = plt.subplots(figsize=(4.6, 3.1))
    ell = np.linspace(0, 40, 300)
    db_per_m = sum(alphas(fm)) / 100
    left = lambda x: 100 * 10 ** (-db_per_m * x / 10)       # noqa: E731
    ax.plot(ell, left(ell), color=NAVY, lw=2.8)
    pc = left(ell_c)
    ax.plot([ell_c, ell_c], [0, pc], color=col, lw=1.2, ls=":")
    ax.plot(ell_c, pc, "o", ms=11, color=col, zorder=4)
    if k == 0:
        ax.text(ell_c + 1.6, 44, f"{pc:.0f}% at 2 m", ha="left", va="top", fontsize=17, color=col)
    else:
        ax.text(ell_c, pc + 8, f"{pc:.1f}% at 30 m", ha="center", va="bottom", fontsize=17,
                color=col)
    ax.text(39.5, 108, title, ha="right", va="center", fontsize=16, color=NAVY)
    ax.set_xlim(0, 40); ax.set_ylim(0, 116)
    ax.set_xticks([0, 10, 20, 30, 40]); ax.set_yticks([0, 50, 100])
    ax.set_yticklabels(["0", "50%", "100%"])
    ax.set_xlabel("length of RG-58 (m)", color=GRAY, fontsize=14)
    ax.set_ylabel("power remaining", color=GRAY, fontsize=14)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=14)
    save(fig, name)


if __name__ == "__main__":
    wave_currents()
    for k in range(3):
        z0_panel(k)
    crest("velocity")
    crest("wavelength")
    for k in range(3):
        lossless_panel(k)
    sqrt_approx()
    decay()
    coax_loss()
    attenuation()
    for k in range(2):
        power_remaining(k)
