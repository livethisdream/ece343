#!/usr/bin/env python3
"""L05 figures: characteristic impedance, phase velocity, wavelength, and loss.

    L05-two-waves.svg        the incident and reflected voltage waves
    L05-wave-currents.svg    the current each wave carries, V0+/Z0 and V0-/Z0
    L05-infinite-line.svg    a source on an endless line sees Z0
    L05-phase-velocity.svg   a crest at t and at t + Δt
    L05-wavelength.svg       one wavelength is 2π of phase
    L05-sqrt-approx.svg      √(1 + x) against 1 + x/2
    L05-decay.svg            a wave under its envelope e^(−αz)
    L05-coax-loss.svg        where R′ and G′ are in a coaxial cable
    L05-attenuation.svg      conductor loss, dielectric loss, and their sum, in
                             dB per 100 m, from the low-loss formula
                             alpha = R'/(2 Z0) + G' Z0 / 2
    L05-power-remaining.svg  the fraction of the power left along the cable

The figures sit beside step columns, so they are about 6 in wide with 13 to
17 pt type. Purple and teal mark the quantities the steps color (VOICE 28).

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


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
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
def waves(mode="voltage"):
    """The two traveling waves, incident in purple and reflected in teal, as
    the steps color them. "voltage" draws each voltage wave along the line;
    "current" draws the line each wave is on and the current it carries."""
    fig, axs = plt.subplots(2, 1, figsize=(6.0, 4.6))
    z = np.linspace(0, 1, 500)
    rows = ((PURPLE, +1, "incident", "V₀⁺", "−γz"), (TEAL, -1, "reflected", "V₀⁻", "+γz"))
    for ax, (col, d, name, v0, ex) in zip(axs, rows):
        bare(ax)
        ax.set_xlim(-0.08, 1.08)
        x0, x1 = (0.36, 0.64) if d > 0 else (0.64, 0.36)
        if mode == "voltage":
            # each wave decays in the direction it travels
            env = np.exp(-0.55 * z) if d > 0 else np.exp(-0.55 * (1 - z))
            ax.plot([0, 1], [0, 0], color=RULE, lw=1.2)
            ax.plot(z, env * np.cos(2 * np.pi * 2.5 * z - 0.6), color=col, lw=2.6)
            arrow(ax, (x0, 1.42), (x1, 1.42), color=col, lw=2.0)
            sup(ax, 0.0, 1.45, v0 + "e", ex, size=17, color=col)
            ax.text(1.0, 1.45, name, ha="right", va="center", fontsize=13, color=GRAY)
            ax.set_ylim(-1.25, 1.85)
        else:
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
    ax = axs[1]
    if mode == "voltage":
        arrow(ax, (0.0, -1.1), (1.0, -1.1), color=GRAY, lw=1.2, ms=12)
        ax.text(0.0, -1.22, "source", ha="left", va="top", fontsize=13, color=GRAY)
        ax.text(1.0, -1.22, "load", ha="right", va="top", fontsize=13, color=GRAY)
        ax.text(0.5, -1.22, "z", ha="center", va="top", fontsize=15, color=GRAY, fontstyle="italic")
        ax.set_ylim(-1.75, 1.85)
    fig.subplots_adjust(hspace=0.18)
    save(fig, "L05-two-waves.svg" if mode == "voltage" else "L05-wave-currents.svg")


def infinite_line():
    """A source on a line with no end, and the impedance it sees."""
    fig, axs = plt.subplots(2, 1, figsize=(6.0, 4.4))
    for ax in axs:
        ax.set_aspect("equal"); bare(ax)
        ax.set_xlim(-0.6, 8.2); ax.set_ylim(-0.75, 2.15)
        ax.add_patch(Circle((0, 0.7), 0.42, fc="white", ec=INK, lw=1.6, zorder=3))
        ax.plot(np.linspace(-0.22, 0.22, 40), 0.7 + 0.16 * np.sin(np.linspace(0, 2 * np.pi, 40)),
                color=INK, lw=1.4, zorder=4)
        ax.plot([0, 0, 1.4], [1.12, 1.4, 1.4], color=INK, lw=1.8)
        ax.plot([0, 0, 1.4], [0.28, 0.0, 0.0], color=INK, lw=1.8)
    ax = axs[0]
    for y in (0.0, 1.4):
        ax.plot([1.4, 5.8], [y, y], color=INK, lw=1.8)
        ax.plot([5.8, 7.4], [y, y], color=INK, lw=1.8, ls=(0, (2.5, 2.5)))
    xs = np.linspace(1.7, 5.4, 200)
    ax.plot(xs, 0.7 + 0.36 * np.cos(2 * np.pi * (xs - 1.7) / 1.5), color=PURPLE, lw=2.4)
    arrow(ax, (5.55, 0.7), (6.55, 0.7), color=PURPLE, lw=2.4, ms=18)
    ax.text(7.55, 0.7, "∞", ha="left", va="center", fontsize=22, color=GRAY)
    ax.text(3.6, 1.62, "no reflected wave", ha="center", va="bottom", fontsize=13, color=GRAY)
    ax = axs[1]
    ax.plot([1.4, 3.6, 3.6], [1.4, 1.4, 1.15], color=INK, lw=1.8)
    ax.plot([1.4, 3.6, 3.6], [0.0, 0.0, 0.25], color=INK, lw=1.8)
    ax.add_patch(Rectangle((3.3, 0.25), 0.6, 0.9, fc="white", ec=PURPLE, lw=2.2))
    ax.text(4.15, 0.7, "Z₀", ha="left", va="center", fontsize=18, color=PURPLE, fontstyle="italic")
    ax.text(5.1, 0.7, "the source sees\nthe same impedance", ha="left", va="center", fontsize=13,
            color=GRAY)
    fig.subplots_adjust(hspace=0.05)
    save(fig, "L05-infinite-line.svg")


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
    """A wave on a lossy line at one instant, under its envelope."""
    fig, ax = plt.subplots(figsize=(6.0, 4.0))
    bare(ax)
    z = np.linspace(0, 1, 600)
    al, ell = 1.5, 0.8
    env = np.exp(-al * z)
    ax.plot([0, 1], [0, 0], color=RULE, lw=1.2)
    ax.plot(z, env * np.cos(2 * np.pi * 6 * z), color=NAVY, lw=2.2)
    for sgn in (1, -1):
        ax.plot(z, sgn * env, color=PURPLE, lw=2.2, ls=(0, (5, 3)))
    sup(ax, 0.30, np.exp(-al * 0.30) + 0.17, "e", "−αz", size=18, color=PURPLE)
    ax.text(1.03, 0, "z", ha="left", va="center", fontsize=15, color=GRAY, fontstyle="italic")
    for zz in (0, ell):
        ax.plot([zz, zz], [-1.28, -1.08], color=GRAY, lw=1.2)
    arrow(ax, (0, -1.18), (ell, -1.18), color=GRAY, lw=1.2, ms=12, style="<|-|>")
    ax.text(ell / 2, -1.26, "ℓ", ha="center", va="top", fontsize=17, color=GRAY, fontstyle="italic")
    ax.plot([ell, ell], [-np.exp(-al * ell), np.exp(-al * ell)], color=GRAY, lw=1.0, ls=":")
    ax.set_xlim(-0.03, 1.09); ax.set_ylim(-1.6, 1.2)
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


def power_remaining():
    """The fraction of the input power left after a length of RG-58, at the
    two frequencies of the lesson, with its two cases marked."""
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    ell = np.linspace(0, 40, 300)
    cases = []
    for fm, name, ell_c in ((1e8, "100 MHz", 2.0), (1e9, "1 GHz", 30.0)):
        db_per_m = sum(alphas(fm)) / 100
        ax.plot(ell, 100 * 10 ** (-db_per_m * ell / 10), color=NAVY, lw=2.6)
        cases.append((ell_c, 100 * 10 ** (-db_per_m * ell_c / 10), db_per_m, name))
    (l1, p1, d1, n1), (l2, p2, d2, n2) = cases
    ax.text(26, 100 * 10 ** (-d1 * 26 / 10) + 4, n1, ha="center", va="bottom", fontsize=14, color=NAVY)
    ax.text(8.5, 100 * 10 ** (-d2 * 8.5 / 10) + 2, n2, ha="left", va="bottom", fontsize=14, color=NAVY)
    ax.plot(l1, p1, "o", ms=10, color=PURPLE, zorder=4)
    ax.text(l1 + 1.2, p1 + 2, f"2 m: {p1:.0f}%", ha="left", va="bottom", fontsize=15, color=PURPLE)
    ax.plot(l2, p2, "o", ms=10, color=TEAL, zorder=4)
    ax.text(l2, p2 + 6, f"30 m: {p2:.1f}%", ha="center", va="bottom", fontsize=15, color=TEAL)
    ax.set_xlim(0, 40); ax.set_ylim(0, 112)
    ax.set_xticks([0, 10, 20, 30, 40]); ax.set_yticks([0, 50, 100])
    ax.set_yticklabels(["0", "50%", "100%"])
    ax.set_xlabel("length of RG-58 (m)", color=GRAY, fontsize=13)
    ax.set_ylabel("power remaining", color=GRAY, fontsize=13)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, labelsize=13)
    save(fig, "L05-power-remaining.svg")


if __name__ == "__main__":
    waves("voltage")
    waves("current")
    infinite_line()
    crest("velocity")
    crest("wavelength")
    sqrt_approx()
    decay()
    coax_loss()
    attenuation()
    power_remaining()
