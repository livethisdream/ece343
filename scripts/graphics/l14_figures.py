#!/usr/bin/env python3
"""L14 figures: the step transient on a lossless line.

The worked example throughout L14: a 10 V step source with Rs = 25 ohm, a
50 ohm line 400 m long with v_p = 2e8 m/s (so the one-way delay T = 2 us),
and a 150 ohm load. Then V1+ = 6.67 V, Gamma_L = 0.5, Gamma_s = -1/3, and the
voltage settles to the DC divider value 10 x 150/175 = 8.57 V.

    L14-step-travel.svg    a step of voltage and its current at two instants,
                           both moving toward the load at v_p
    L14-turn-on.svg        the circuit just after the switch closes: the
                           source, its resistance, and a line that looks
                           like Z0; the load is faded
    L14-load-reflect.svg   the voltage along the line before, at, and after
                           the step reaches the load (wide)
    L14-bounce-general.svg the bounce diagram with each wave named
    L14-staircase.svg      the load voltage against time, with the first two
                           jumps marked
    L14-example.svg        the circuit of the worked example, with its values
    L14-bounce.svg         the bounce diagram of the worked example, with
                           the load voltage in each interval
    L14-load-voltage.svg   the voltage at the load and at the source against
                           time, settling to the DC value (wide)
    L14-case-matched-load.svg, L14-case-matched-source.svg, L14-case-open.svg
                           the load and source voltages for three special
                           terminations (panels of a compare frame)

Wherever a frame colors the two waves, purple is a wave traveling toward the
load and teal one traveling toward the source, as in Lessons 4 to 7. On the
plots against time, purple is the voltage at the load and teal the voltage at
the source, as in the widget.

Labels are plain Unicode (see CLAUDE.md).

    python3 scripts/graphics/l14_figures.py   ->   book/extras/viz/img/L14-*.svg
"""

from __future__ import annotations
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from l06_figures import (arrow, save,  # noqa: E402
                         NAVY, PURPLE, TEAL, GRAY, INK, RULE)
from l07_figures import rails, term, zmark, generator, FADE  # noqa: E402

VS, RS, Z0, RL = 10.0, 25.0, 50.0, 150.0
V1 = VS * Z0 / (RS + Z0)
GL = (RL - Z0) / (RL + Z0)
GS = (RS - Z0) / (RS + Z0)
VSS = VS * RL / (RL + RS)


# ---------------------------------------------------------------------------
# Drawing pieces
def rich(ax, x, y, s, size=15, color=INK, ha="left", va="center"):
    """One line of plain text with subscripts and superscripts: in
    "Γ_L V_1^+" the run after an underscore is a subscript and the run after
    a caret a superscript. A browser sets the text in its own font, so
    nothing depends on a measured width staying exact: a symbol ends at an
    anchor and its subscript and superscript start there."""
    fig = ax.figure
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()

    def width(txt, fs, style):
        t = ax.text(0, 0, txt, fontsize=fs, fontstyle=style)
        w = t.get_window_extent(renderer=rend).width / fig.dpi * 72
        t.remove()
        return w

    words, total = [], 0.0
    for k, word in enumerate(s.split(" ")):
        base, _, sup = word.partition("^")
        base, _, sub = base.partition("_")
        wb = width(base, size, "italic")
        ws = max(width(sub, size * 0.7, "normal") if sub else 0.0,
                 width(sup, size * 0.75, "normal") if sup else 0.0)
        ws += 0.8 if ws else 0.0
        total += (size * 0.3 if k else 0) + wb + ws
        words.append((base, sub, sup, wb, ws))
    dx = {"left": 0, "center": -total / 2, "right": -total}[ha]
    for k, (base, sub, sup, wb, ws) in enumerate(words):
        dx += size * 0.3 if k else 0
        kw = dict(textcoords="offset points", color=color, va=va, annotation_clip=False)
        if sub or sup:
            ax.annotate(base, (x, y), xytext=(dx + wb, 0), fontsize=size, ha="right",
                        fontstyle="italic", **kw)
            if sub:
                ax.annotate(sub, (x, y), xytext=(dx + wb + 0.8, -size * 0.32), fontsize=size * 0.7,
                            ha="left", **kw)
            if sup:
                ax.annotate(sup, (x, y), xytext=(dx + wb + 0.8, size * 0.42), fontsize=size * 0.75,
                            ha="left", **kw)
        else:
            ax.annotate(base, (x, y), xytext=(dx + wb / 2, 0), fontsize=size, ha="center",
                        fontstyle="italic", **kw)
        dx += wb + ws


def waves(n, v1=V1, gl=GL, gs=GS):
    """Amplitudes of the first n waves: forward, reflected, re-reflected, ..."""
    a = [v1]
    for k in range(1, n):
        a.append(a[-1] * (gl if k % 2 else gs))
    return a


def end_voltages(t, a):
    """The voltage at the load and at the source at the times t (in units of
    T), from the wave amplitudes a. Wave k reaches the load at k + 1 if it
    travels toward the load (k even) and leaves the load at k if it travels
    away from it (k odd); the source is the other way around."""
    vl = np.zeros_like(t)
    vs = np.zeros_like(t)
    for k, ak in enumerate(a):
        vl += ak * (t >= (k + 1 if k % 2 == 0 else k))
        vs += ak * (t >= (k if k % 2 == 0 else k + 1))
    return vl, vs


def fmt(v):
    return f"{v:+.2f} V".replace("-", "−")


def plain(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(RULE)
    ax.tick_params(colors=GRAY, length=4)


# ---------------------------------------------------------------------------
def step_travel():
    """A step of voltage (purple) and its current (teal) along the line at
    two instants. The earlier front is dashed; both fronts move toward the
    load at v_p and keep their shape."""
    fig, axs = plt.subplots(2, 1, figsize=(6.2, 4.9))
    x1, x2, h = 0.30, 0.64, 1.0
    for ax, color, name, level in ((axs[0], PURPLE, "v(z, t)", "f"), (axs[1], TEAL, "i(z, t)", "f / Z_0")):
        ax.axis("off")
        ax.plot([0, 1], [0, 0], color=RULE, lw=1.4)
        ax.plot([0, 0], [0, 1.35], color=RULE, lw=1.4)
        ax.plot([x1, x1], [0, h], color=color, lw=2.0, ls=(0, (4, 3)), alpha=0.55)
        ax.plot([0, x2, x2, 1], [h, h, 0, 0], color=color, lw=3.2, solid_joinstyle="miter")
        arrow(ax, (x1 + 0.03, 0.5), (x2 - 0.03, 0.5), GRAY, lw=1.6, ms=15)
        rich(ax, (x1 + x2) / 2, 0.7, "v_p", size=16, color=GRAY, ha="center")
        ax.text(-0.03, 1.32, name, fontsize=16, color=color, ha="left", va="bottom", fontstyle="italic")
        rich(ax, x2 + 0.04, h, level, size=16, color=color, ha="left")
        ax.set_xlim(-0.05, 1.05); ax.set_ylim(-0.25, 1.7)
    axs[1].text(0, -0.12, "z = −ℓ", fontsize=14, color=GRAY, ha="left", va="top", fontstyle="italic")
    axs[1].text(1, -0.12, "z = 0", fontsize=14, color=GRAY, ha="right", va="top", fontstyle="italic")
    fig.subplots_adjust(hspace=0.12, left=0.02, right=0.98, top=0.98, bottom=0.04)
    save(fig, "L14-step-travel.svg")


# ---------------------------------------------------------------------------
def turn_on():
    """Just after the switch closes: the source and its resistance drive a
    line whose input looks like Z0. The load is faded, because the step has
    not reached it. V1+ is purple and I1+ teal, as in the steps."""
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    ax.set_aspect("equal"); ax.axis("off")
    generator(ax, -2.3, 0.0, vg="V_s", zg="Z_s")
    # the switch, closed
    ax.plot([0.0, 0.25], [2, 2], color=INK, lw=1.6)
    ax.add_patch(Circle((0.25, 2), 0.07, fc=INK, ec=INK, zorder=4))
    ax.plot([0.25, 0.95], [2, 2], color=INK, lw=2.4)
    ax.add_patch(Circle((0.95, 2), 0.07, fc=INK, ec=INK, zorder=4))
    ax.plot([0.95, 1.3], [2, 2], color=INK, lw=1.6)
    ax.text(0.6, 2.42, "t = 0", fontsize=14, color=GRAY, ha="center", va="center", fontstyle="italic")
    ax.plot([0.0, 1.3], [0, 0], color=INK, lw=1.6)
    term(ax, 1.3, 2); term(ax, 1.3, 0)
    rails(ax, 1.39, 6.2)
    rich(ax, 4.4, 1.0, "Z_0", size=18, color=NAVY, ha="center")
    # the load, faded
    for y in (2, 0):
        ax.plot([6.2, 7.0], [y, y], color=FADE, lw=1.6)
    ax.plot([7.0, 7.0], [2, 1.5], color=FADE, lw=1.6)
    ax.plot([7.0, 7.0], [0.5, 0], color=FADE, lw=1.6)
    ax.add_patch(Rectangle((6.78, 0.5), 0.44, 1.0, fc="none", ec=FADE, lw=1.8))
    rich(ax, 7.4, 1.0, "Z_L", size=16, color=FADE, ha="left")
    # the first wave at the input
    ax.text(1.75, 1.6, "+", ha="center", va="center", fontsize=14, color=PURPLE)
    ax.text(1.75, 0.4, "−", ha="center", va="center", fontsize=16, color=PURPLE)
    rich(ax, 1.75, 1.0, "V_1^+", size=17, color=PURPLE, ha="center")
    arrow(ax, (2.3, 2.42), (3.2, 2.42), TEAL, lw=2.2, ms=16)
    rich(ax, 3.35, 2.46, "I_1^+", size=17, color=TEAL, ha="left")
    zmark(ax, 1.3, "z = −ℓ"); zmark(ax, 6.2, "z = 0")
    ax.set_xlim(-3.7, 8.3); ax.set_ylim(-1.2, 3.4)
    save(fig, "L14-turn-on.svg")


def example():
    """The circuit of the worked example, with its values."""
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.set_aspect("equal"); ax.axis("off")
    generator(ax, -1.9, 1.0, vg="10 V", zg="25 Ω")
    term(ax, 1.0, 2); term(ax, 1.0, 0)
    rails(ax, 1.09, 6.2)
    ax.text(3.65, 1.3, "50 Ω", fontsize=17, color=NAVY, ha="center", va="center")
    ax.text(3.65, 0.62, "400 m", fontsize=16, color=NAVY, ha="center", va="center")
    for y in (2, 0):
        ax.plot([6.2, 7.0], [y, y], color=INK, lw=1.6)
    ax.plot([7.0, 7.0], [2, 1.5], color=INK, lw=1.6)
    ax.plot([7.0, 7.0], [0.5, 0], color=INK, lw=1.6)
    ax.add_patch(Rectangle((6.78, 0.5), 0.44, 1.0, fc="none", ec=INK, lw=1.8))
    ax.text(7.4, 1.0, "150 Ω", fontsize=17, color=INK, ha="left", va="center")
    zmark(ax, 1.0, "z = −ℓ"); zmark(ax, 6.2, "z = 0")
    ax.set_xlim(-4.0, 9.2); ax.set_ylim(-1.2, 3.3)
    save(fig, "L14-example.svg")


# ---------------------------------------------------------------------------
def load_reflect():
    """The voltage along the line at three times: the step on its way, the
    step at the load, and the reflected wave on its way back. The incident
    wave is purple and the reflected wave, stacked on it, teal. Wide, with
    one panel over each caption."""
    fig, axs = plt.subplots(1, 3, figsize=(12.0, 2.5))
    g = 0.5
    for k, ax in enumerate(axs):
        ax.axis("off")
        ax.plot([0, 1], [0, 0], color=RULE, lw=1.4)
        ax.plot([0, 0], [0, 1.75], color=RULE, lw=1.4)
        ax.plot([1, 1], [0, 1.75], color=GRAY, lw=1.6)
        front = (0.55, 1.0, 1.0)[k]
        ax.plot([0, front, front], [1, 1, 0], color=PURPLE, lw=3.2, solid_joinstyle="miter")
        if k == 0:
            arrow(ax, (front + 0.04, 0.5), (front + 0.3, 0.5), PURPLE, lw=2.0, ms=16)
        if k < 2:
            rich(ax, 0.26, 1.2, "V_1^+", size=17, color=PURPLE, ha="center")
        if k == 2:
            back = 0.5
            ax.plot([back, back, 1], [1, 1 + g, 1 + g], color=TEAL, lw=3.2, solid_joinstyle="miter")
            arrow(ax, (back - 0.04, 1 + g / 2), (back - 0.3, 1 + g / 2), TEAL, lw=2.0, ms=16)
            rich(ax, 0.1, 1.2, "V_1^+", size=17, color=PURPLE, ha="left")
            rich(ax, 0.75, 1 + g + 0.2, "Γ_L V_1^+", size=17, color=TEAL, ha="center")
        ax.text(0.5, 2.0, ("t < T", "t = T", "T < t < 2T")[k], fontsize=16, color=GRAY, ha="center",
                va="center", fontstyle="italic")
        ax.text(0, -0.14, "z = −ℓ", fontsize=14, color=GRAY, ha="left", va="top", fontstyle="italic")
        ax.text(1, -0.14, "z = 0", fontsize=14, color=GRAY, ha="right", va="top", fontstyle="italic")
        ax.set_xlim(-0.06, 1.06); ax.set_ylim(-0.45, 2.2)
    fig.subplots_adjust(wspace=0.12, left=0.01, right=0.99, top=0.99, bottom=0.01)
    save(fig, "L14-load-reflect.svg")


# ---------------------------------------------------------------------------
def _lattice(ax, n, labels, size, values=None):
    """A bounce diagram: the source on the left, the load on the right, time
    running down. Waves toward the load are purple and waves toward the
    source teal. `values` are the load voltages written beside the load
    line, one for each interval between arrivals."""
    for k in range(n):
        x0, x1 = (0, 1) if k % 2 == 0 else (1, 0)
        color = PURPLE if k % 2 == 0 else TEAL
        arrow(ax, (x0, k), (x1, k + 1), color, lw=2.6, ms=20)
        # above its line, in the wedge the line leaves open
        rich(ax, 0.63 if k % 2 == 0 else 0.37, k + 0.2, labels[k], size=size, color=color, ha="center")
    for x in (0, 1):
        ax.plot([x, x], [0, n + 0.45], color=NAVY, lw=2.4)
    for k in range(0, n + 1):
        ax.plot([-0.035, 0], [k, k], color=GRAY, lw=1.2)
        ax.text(-0.06, k, "0" if k == 0 else ("T" if k == 1 else f"{k}T"), ha="right", va="center",
                color=GRAY, fontsize=size - 2, fontstyle="italic")
    ax.text(0, -0.28, "source", ha="center", va="bottom", fontsize=size - 1, color=NAVY)
    ax.text(1, -0.28, "load", ha="center", va="bottom", fontsize=size - 1, color=NAVY)
    ax.text(0, -0.72, "z = −ℓ", ha="center", va="bottom", fontsize=size - 2, color=GRAY, fontstyle="italic")
    ax.text(1, -0.72, "z = 0", ha="center", va="bottom", fontsize=size - 2, color=GRAY, fontstyle="italic")
    ax.text(-0.06, n + 0.52, "t", ha="right", va="center", fontsize=size, color=GRAY, fontstyle="italic")
    if values:
        for k, txt in values:
            ax.text(1.05, k, txt, ha="left", va="center", fontsize=size - 1, color=NAVY)
    ax.set_xlim(-0.2, 1.36 if values else 1.12); ax.set_ylim(n + 0.7, -1.15)
    ax.axis("off")


def bounce_general():
    """The bounce diagram with each wave named by the wave before it."""
    fig, ax = plt.subplots(figsize=(7.4, 5.2))
    _lattice(ax, 4, ["V_1^+", "V_1^− = Γ_L V_1^+", "V_2^+ = Γ_s V_1^−", "V_2^− = Γ_L V_2^+"], 17)
    save(fig, "L14-bounce-general.svg")


def bounce():
    """The worked example's bounce diagram, with the load voltage in each
    interval beside the load line."""
    n = 5
    a = waves(n + 1)
    vl = np.cumsum([a[0] + a[1], a[2] + a[3], a[4] + a[5]])
    fig, ax = plt.subplots(figsize=(7.6, 5.4))
    _lattice(ax, n, [fmt(v) for v in a[:n]], 17,
             values=[(0.5, "0 V"), (2, f"{vl[0]:.2f} V"), (4, f"{vl[1]:.2f} V"), (5.3, f"{vl[2]:.2f} V")])
    save(fig, "L14-bounce.svg")


# ---------------------------------------------------------------------------
def staircase():
    """The load voltage against time for a line whose product of reflection
    coefficients is positive, so every jump is upward: the first jump is
    purple and the second, smaller by that product, teal."""
    g = 0.45
    lv = [0, 1, 1 + g, 1 + g + g * g, 1 + g + g * g + g ** 3]
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    ts = [0, 1, 3, 5, 7, 8]
    xs, ys = [0], [0]
    for k in range(1, 5):
        xs += [ts[k], ts[k]]; ys += [lv[k - 1], lv[k]]
    xs.append(8); ys.append(lv[4])
    ax.plot(xs, ys, color=NAVY, lw=3.0, solid_joinstyle="miter")
    ax.annotate("", xy=(1.55, lv[1]), xytext=(1.55, 0),
                arrowprops=dict(arrowstyle="<|-|>", color=PURPLE, lw=2.2, mutation_scale=15, shrinkA=0, shrinkB=0))
    ax.annotate("", xy=(3.55, lv[2]), xytext=(3.55, lv[1]),
                arrowprops=dict(arrowstyle="<|-|>", color=TEAL, lw=2.2, mutation_scale=15, shrinkA=0, shrinkB=0))
    ax.plot([3, 3.9], [lv[1], lv[1]], color=TEAL, lw=1.2, ls=(0, (3, 3)))
    ax.set_xlim(0, 8); ax.set_ylim(0, 2.0)
    ax.set_xticks([1, 3, 5, 7]); ax.set_xticklabels(["T", "3T", "5T", "7T"], fontsize=15, fontstyle="italic")
    ax.set_yticks([])
    ax.text(0.15, 1.95, "voltage at the load", fontsize=15, color=NAVY, ha="left", va="top")
    plain(ax)
    save(fig, "L14-staircase.svg")


# ---------------------------------------------------------------------------
def load_voltage():
    """The worked example at both ends of the line. Wide: it takes the full
    width of its frame, with a caption row under it."""
    a = waves(14)
    tmax = 12
    t = np.linspace(0, tmax, 2401)
    vl, vs = end_voltages(t, a)
    fig, ax = plt.subplots(figsize=(12.0, 2.6))
    ax.axhline(VSS, color=GRAY, lw=1.3, ls="--")
    ax.text(tmax, VSS - 0.6, f"DC value {VSS:.2f} V", ha="right", va="top", color=GRAY, fontsize=15)
    ax.step(t, vs, where="post", color=TEAL, lw=2.4)
    ax.step(t, vl, where="post", color=PURPLE, lw=3.0)
    ax.text(1.12, 10.35, "at the load, 10.00 V", color=PURPLE, fontsize=15, ha="left", va="bottom")
    ax.text(3.12, 7.75, "8.33 V", color=PURPLE, fontsize=15, ha="left", va="top")
    ax.text(1.15, 6.1, "at the source, 6.67 V", color=TEAL, fontsize=15, ha="left", va="top")
    ax.set_xlim(0, tmax); ax.set_ylim(0, 11.8)
    ax.set_xticks(range(0, tmax + 1))
    ax.set_xticklabels(["0", "T"] + [f"{k}T" for k in range(2, tmax + 1)], fontsize=14, fontstyle="italic")
    ax.set_yticks([0, 5, 10]); ax.set_yticklabels(["0", "5 V", "10 V"], fontsize=14)
    plain(ax)
    save(fig, "L14-load-voltage.svg")


# ---------------------------------------------------------------------------
def case(kind):
    """One panel of the special-cases frame: the voltage at the load (purple)
    and at the source (teal) for a matched load, a matched source, or an
    open load. The matched cases use the worked example's other resistor;
    the open load keeps its 25 ohm source."""
    rs, rl = {"matched-load": (25.0, 50.0), "matched-source": (50.0, 150.0), "open": (25.0, 1e12)}[kind]
    v1 = VS * Z0 / (rs + Z0)
    a = waves(16, v1, (rl - Z0) / (rl + Z0), (rs - Z0) / (rs + Z0))
    tmax = 5
    t = np.linspace(0, tmax - 1e-3, 1001)
    vl, vs = end_voltages(t, a)
    fig, ax = plt.subplots(figsize=(5.2, 3.5))
    ax.step(t, vs, where="post", color=TEAL, lw=2.4)
    ax.step(t, vl, where="post", color=PURPLE, lw=3.0)
    top = max(vl.max(), vs.max())
    ax.set_xlim(0, tmax); ax.set_ylim(0, top * 1.22)
    ax.set_xticks(range(0, tmax + 1))
    ax.set_xticklabels(["0", "T"] + [f"{k}T" for k in range(2, tmax + 1)], fontsize=15, fontstyle="italic")
    ax.set_yticks([])
    for k in ((1, 2) if kind == "open" else (1,)):
        ax.plot([0, tmax], [k * v1, k * v1], color=RULE, lw=1.0, zorder=0)
        rich(ax, -0.12, k * v1, "V_1^+" if k == 1 else "2V_1^+", size=15, color=GRAY, ha="right")
    lx, ly = {"matched-load": (1.15, 0.5 * v1), "matched-source": (1.15, 1.63 * v1), "open": (1.15, 2.14 * v1)}[kind]
    ax.text(lx, ly, "load", color=PURPLE, fontsize=15, ha="left", va="center")
    ax.text(0.08, 1.13 * v1, "source", color=TEAL, fontsize=14, ha="left", va="center")
    plain(ax)
    save(fig, f"L14-case-{kind}.svg")


if __name__ == "__main__":
    step_travel()
    turn_on()
    load_reflect()
    bounce_general()
    staircase()
    example()
    bounce()
    load_voltage()
    for kind in ("matched-load", "matched-source", "open"):
        case(kind)
