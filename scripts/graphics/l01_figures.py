#!/usr/bin/env python3
"""L01 figures: where electromagnetics shows up on the spectrum.

    L01-spectrum.svg   frequency on a log axis, wavelength on the axis above
                       it, and a handful of systems a cadet will meet, from a
                       60 Hz power line to visible light

Wavelengths are free-space, lambda = c/f with c = 3e8 m/s. Labels are plain
Unicode (see CLAUDE.md).

    python3 scripts/graphics/l01_figures.py   ->   book/extras/viz/img/L01-*.svg
"""

from __future__ import annotations
import io
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from svg_font_stack import apply_font_stack  # noqa: E402

NAVY, BLUE, AMBER, GRAY, INK = "#004a85", "#0067b9", "#8a5a00", "#5b6573", "#15202b"
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/extras/viz/img"
plt.rcParams.update({"svg.fonttype": "none", "font.size": 13, "text.color": INK})
C = 3e8

# (frequency in Hz, label, label height) -- positive above the axis, negative
# below; X-band sits on a higher tier so it clears FM radio
SYSTEMS = [
    (60, "power grid\n60 Hz", 0.75),
    (1e6, "AM radio\n1 MHz", -0.75),
    (1e8, "FM radio\n100 MHz", 0.75),
    (1.57542e9, "GPS L1\n1.575 GHz", -0.75),
    (1e10, "X-band radar\n10 GHz", 1.75),
    (5e14, "visible light\n500 THz", -0.75),
]


def save(fig, name):
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=0.08, transparent=True)
    plt.close(fig)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(apply_font_stack(buf.getvalue()), encoding="utf-8")
    print("wrote", OUT / name)


def fmt_len(m):
    if m >= 1e3:
        return f"{m/1e3:g} km"
    if m >= 1:
        return f"{m:g} m"
    if m >= 1e-2:
        return f"{m*100:.3g} cm"
    if m >= 1e-6:
        return f"{m*1e6:g} µm"
    return f"{m*1e9:g} nm"


def spectrum():
    fig, ax = plt.subplots(figsize=(9.6, 3.6))
    ax.set_xscale("log")
    ax.set_xlim(10, 1e16)
    ax.set_ylim(-1.6, 2.6)
    ax.axhline(0, color=NAVY, lw=2.4)
    ax.set_yticks([])
    for s in ("left", "right", "top"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c7d2e0")
    ax.set_xticks([1e2, 1e4, 1e6, 1e8, 1e10, 1e12, 1e14, 1e16])
    ax.set_xticklabels(["100 Hz", "10 kHz", "1 MHz", "100 MHz", "10 GHz", "1 THz", "100 THz", "10 PHz"])
    ax.tick_params(colors=GRAY, labelsize=10.5)
    ax.set_xlabel("frequency", color=GRAY, fontsize=12)

    top = ax.secondary_xaxis("top", functions=(lambda f: C / np.maximum(f, 1e-30), lambda lam: C / np.maximum(lam, 1e-30)))
    top.set_xticks([1e6, 1e4, 1e2, 1, 1e-2, 1e-4, 1e-6, 1e-8])
    top.set_xticklabels(["1000 km", "10 km", "100 m", "1 m", "1 cm", "100 µm", "1 µm", "10 nm"])
    top.tick_params(colors=GRAY, labelsize=10.5)
    top.set_xlabel("wavelength", color=GRAY, fontsize=12)
    top.spines["top"].set_color("#c7d2e0")

    for f, label, y in SYSTEMS:
        ax.plot([f, f], [0, y - 0.12 * np.sign(y)], color=AMBER, lw=1.2)
        ax.plot(f, 0, "o", color=AMBER, ms=6, zorder=3)
        name, freq = label.split("\n")
        ax.text(f, y, f"{name}\n{freq}, λ = {fmt_len(C / f)}", ha="center",
                va="bottom" if y > 0 else "top", fontsize=10.5, color=INK, linespacing=1.25)
    save(fig, "L01-spectrum.svg")


# ---- the four demonstrations -------------------------------------------------
# Purple marks the one thing each demonstration watches; teal is the part we
# add or change between the two runs.
PURPLE, TEAL, PALE = "#8e3a80", "#0b6b7d", "#e8eef5"


def _demo_axes(w, h):
    fig, ax = plt.subplots(figsize=(6.2, 6.2 * h / w))
    ax.set_xlim(0, w); ax.set_ylim(0, h)
    ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def _arrow(ax, p, q, color, lw=2.0, ls="-"):
    ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                          linestyle=ls, mutation_scale=16))


def demo_can():
    """A phone in a metal can, the lid about to go on, a signal arriving."""
    from matplotlib.patches import FancyBboxPatch, Rectangle
    fig, ax = _demo_axes(10, 6.4)
    ax.add_patch(Rectangle((5.2, 0.6), 3.4, 3.9, fc=PALE, ec=NAVY, lw=2.2))
    ax.text(6.9, 0.15, "metal can", ha="center", va="center", fontsize=15, color=NAVY)
    ax.add_patch(Rectangle((5.0, 5.3), 3.8, 0.28, fc=TEAL, ec=TEAL, lw=1.5))
    ax.text(9.0, 5.44, "lid", ha="left", va="center", fontsize=15, color=TEAL)
    _arrow(ax, (6.9, 5.2), (6.9, 4.65), TEAL)
    ax.add_patch(FancyBboxPatch((6.3, 1.1), 1.2, 2.4, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc="white", ec=PURPLE, lw=2.2))
    ax.text(6.9, 2.3, "phone", ha="center", va="center", fontsize=14, color=PURPLE, rotation=90)
    x = np.linspace(0.5, 4.3, 300)
    ax.plot(x, 2.6 + 0.45 * np.sin(2 * np.pi * (x - 0.5) / 0.95), color=GRAY, lw=2.0)
    _arrow(ax, (4.3, 2.6), (5.0, 2.6), GRAY)
    ax.text(2.4, 3.55, "cell signal", ha="center", va="center", fontsize=15, color=GRAY)
    save(fig, "L01-demo-can.svg")


def demo_polarizers():
    """Two crossed polarizers and a third, turned 45 degrees, slid between."""
    from matplotlib.patches import Rectangle
    fig, ax = _demo_axes(10, 5.6)

    def sheet(x0, angle, color, ls, label):
        ax.add_patch(Rectangle((x0, 1.4), 1.9, 2.6, fc="white", ec=color, lw=2.2, ls=ls))
        t = np.deg2rad(angle)
        for d in np.linspace(-1.8, 1.8, 11):
            # hatch lines along the transmission axis, spaced across it
            cx, cy = x0 + 0.95 + d * np.cos(t), 2.7 - d * np.sin(t)
            px = np.array([-3, 3]) * np.sin(t) + cx
            py = np.array([-3, 3]) * np.cos(t) + cy
            line, = ax.plot(px, py, color=color, lw=1.1, alpha=0.75)
            line.set_clip_path(Rectangle((x0, 1.4), 1.9, 2.6, transform=ax.transData))
        ax.text(x0 + 0.95, 0.85, label, ha="center", va="center", fontsize=15, color=color)

    sheet(2.0, 0, NAVY, "-", "0°")
    sheet(4.45, 45, TEAL, (0, (5, 3)), "45°, added")
    sheet(6.9, 90, NAVY, "-", "90°")
    _arrow(ax, (0.3, 2.7), (1.8, 2.7), GRAY, lw=2.4)
    ax.text(1.0, 3.25, "light", ha="center", va="center", fontsize=15, color=GRAY)
    _arrow(ax, (8.95, 2.7), (9.75, 2.7), PURPLE, lw=2.4, ls=(0, (3, 2)))
    ax.text(9.35, 3.3, "?", ha="center", va="center", fontsize=22, color=PURPLE)
    save(fig, "L01-demo-polarizers.svg")


def demo_pipe():
    """The same magnet dropped through a copper pipe and a plastic pipe."""
    from matplotlib.patches import Rectangle
    fig, ax = _demo_axes(10, 7.0)
    for x0, fc, ec, name in ((2.2, "#f1e3d3", "#9a5a1f", "copper pipe"), (6.4, PALE, GRAY, "plastic pipe")):
        ax.add_patch(Rectangle((x0, 0.9), 0.28, 4.6, fc=fc, ec=ec, lw=1.8))
        ax.add_patch(Rectangle((x0 + 1.12, 0.9), 0.28, 4.6, fc=fc, ec=ec, lw=1.8))
        ax.text(x0 + 0.7, 0.35, name, ha="center", va="center", fontsize=15, color=ec)
        ax.add_patch(Rectangle((x0 + 0.42, 5.75), 0.56, 0.6, fc=PURPLE, ec=PURPLE, lw=1.5))
        _arrow(ax, (x0 + 0.7, 5.6), (x0 + 0.7, 4.5), PURPLE)
    ax.text(4.75, 6.05, "same magnet", ha="center", va="center", fontsize=15, color=PURPLE)
    save(fig, "L01-demo-pipe.svg")


def demo_cable():
    """A pulse sent down a long cable with an open far end; the scope watches the near end."""
    from matplotlib.patches import Rectangle
    fig, ax = _demo_axes(10, 5.2)
    ax.add_patch(Rectangle((0.1, 2.9), 2.7, 1.1, fc="white", ec=NAVY, lw=2.0))
    ax.text(1.45, 3.45, "pulse\ngenerator", ha="center", va="center", fontsize=13, color=NAVY, linespacing=1.15)
    ax.add_patch(Rectangle((0.1, 0.5), 2.7, 1.1, fc="white", ec=NAVY, lw=2.0))
    ax.text(1.45, 1.05, "oscilloscope", ha="center", va="center", fontsize=13, color=NAVY)
    ax.plot([2.8, 3.3, 3.3, 2.8], [3.45, 3.45, 1.05, 1.05], color=INK, lw=1.8)
    ax.plot([3.3, 6.2], [2.25, 2.25], color=INK, lw=3.2)
    ax.plot([6.8, 9.3], [2.25, 2.25], color=INK, lw=3.2)
    for x0 in (6.2, 6.6):                       # the break that stands for the long run
        ax.plot([x0, x0 + 0.2], [2.0, 2.5], color=INK, lw=1.6)
    ax.plot(9.3, 2.25, "o", mfc="white", mec=INK, ms=9, mew=2)
    ax.text(6.5, 1.45, "a long cable", ha="center", va="center", fontsize=15, color=INK)
    ax.text(9.3, 1.45, "open\nend", ha="center", va="center", fontsize=13, color=INK, linespacing=1.15)
    ax.plot([4.0, 4.3, 4.3, 4.8, 4.8, 5.1], [3.0, 3.0, 3.7, 3.7, 3.0, 3.0], color=PURPLE, lw=2.4)
    _arrow(ax, (5.2, 3.35), (6.0, 3.35), PURPLE)
    ax.text(4.55, 4.2, "pulse", ha="center", va="center", fontsize=15, color=PURPLE)
    _arrow(ax, (8.6, 3.35), (7.5, 3.35), TEAL, ls=(0, (3, 2)))
    ax.text(8.05, 4.0, "?", ha="center", va="center", fontsize=22, color=TEAL)
    save(fig, "L01-demo-cable.svg")


if __name__ == "__main__":
    spectrum()
    demo_can()
    demo_polarizers()
    demo_pipe()
    demo_cable()
