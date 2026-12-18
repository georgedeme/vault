"""Generate the PNG figures for Public/2026-2027/1st Semester/ΜΑΣ012.

Run:  python mas012_figures.py            (all figures)
      python mas012_figures.py c2-04      (only names starting with the prefix)

Output: <chapter>/99 - Σχήματα/<name>.png (200 dpi), embedded in the notes as
![[<name>.png|W]], where W (CSS px) is the figure's natural size, i.e.
pixel width / 200 * 96. PNG, not SVG: the published Quartz site renders
.svg embeds as <object> with a broken path, so they show blank.
Palette: slots 1-4 of the validated dataviz reference palette (light mode),
on a white surface so the figures read the same in light and dark site themes.
"""
import os
import sys

import matplotlib as mpl

mpl.use("agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

BASE = r"C:\Users\demet\Documents\Obsidian Vault\Public\2026-2027\1st Semester\ΜΑΣ012"
CHAPTERS = {
    "c1": "01 - Εισαγωγή",
    "c2": "02 - Συναρτήσεις",
    "c3": "03 - Όρια και Συνέχεια",
    "c4": "04 - Παράγωγος",
    "c5": "05 - Εφαρμογές των Παραγώγων",
    "c6": "06 - Ολοκλήρωμα",
    "c7": "07 - Τεχνικές Ολοκλήρωσης",
    "c8": "08 - Εφαρμογές Ορισμένου Ολοκληρώματος",
}
FIG_DIR = "99 - Σχήματα"
DPI = 200

# palette ---------------------------------------------------------------
C1, C2, C3, C4 = "#2a78d6", "#eb6834", "#1baf7a", "#4a3aa7"
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#8a8984", "#e9e8e3"
PI = np.pi

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "cm",
    "font.size": 10,
    "axes.edgecolor": INK2,
    "axes.labelcolor": INK,
    "axes.titlesize": 10.5,
    "axes.titlecolor": INK,
    "axes.titlepad": 10,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "text.color": INK,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "svg.fonttype": "path",
    "svg.hashsalt": "mas012",
    "lines.linewidth": 2,
    "lines.solid_capstyle": "round",
    "legend.frameon": False,
    "legend.fontsize": 9,
    "legend.handlelength": 1.8,
})

REGISTRY = []


def figure(name):
    def deco(fn):
        REGISTRY.append((name, fn))
        return fn
    return deco


def save(fig, name):
    folder = os.path.join(BASE, CHAPTERS[name[:2]], FIG_DIR)
    os.makedirs(folder, exist_ok=True)
    fig.savefig(os.path.join(folder, name + ".png"), format="png", dpi=DPI,
                bbox_inches="tight", pad_inches=0.1, metadata={"Software": None})
    plt.close(fig)


# helpers ---------------------------------------------------------------
def maxes(ax, xlim, ylim, xticks=(), yticks=(), xtl=None, ytl=None,
          equal=False, grid=True, xlabel="$x$", ylabel="$y$"):
    """Math-style axes crossing at the origin (or at the lower-left edge)."""
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    if equal:
        ax.set_aspect("equal")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    x0 = 0 if xlim[0] <= 0 <= xlim[1] else xlim[0]
    y0 = 0 if ylim[0] <= 0 <= ylim[1] else ylim[0]
    ax.spines["left"].set_position(("data", x0))
    ax.spines["bottom"].set_position(("data", y0))
    for s in ("left", "bottom"):
        ax.spines[s].set_linewidth(0.9)
        ax.spines[s].set_zorder(1.5)
    ax.plot(1, y0, ">", color=INK2, ms=4.5, transform=ax.get_yaxis_transform(), clip_on=False)
    ax.plot(x0, 1, "^", color=INK2, ms=4.5, transform=ax.get_xaxis_transform(), clip_on=False)
    if xlabel:
        ax.text(1.012, y0, xlabel, transform=ax.get_yaxis_transform(), ha="left", va="center")
    if ylabel:
        ax.annotate(ylabel, xy=(x0, 1), xycoords=ax.get_xaxis_transform(), xytext=(6, -2),
                    textcoords="offset points", ha="left", va="top")
    ax.set_xticks(list(xticks))
    ax.set_yticks(list(yticks))
    if xtl is not None:
        ax.set_xticklabels(xtl)
    if ytl is not None:
        ax.set_yticklabels(ytl)
    ax.tick_params(length=3, width=0.8, pad=2)
    for t in ax.get_xticklabels() + ax.get_yticklabels():
        t.set_bbox(dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.85))
    if grid:
        for v in xticks:
            ax.axvline(v, color=GRID, lw=0.7, zorder=0)
        for v in yticks:
            ax.axhline(v, color=GRID, lw=0.7, zorder=0)
    return ax


def curve(ax, x, y, color=C1, label=None, jump=None, **kw):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    if jump is not None:
        bad = np.abs(np.diff(y)) > jump
        y = y.copy()
        y[1:][bad] = np.nan
    kw.setdefault("lw", 2)
    return ax.plot(x, y, color=color, label=label, **kw)


def dot(ax, x, y, open_=False, color=C1, ms=6.5, z=6, label=None):
    ax.plot([x], [y], "o", ms=ms, mfc="white" if open_ else color, mec=color,
            mew=1.7, zorder=z, clip_on=False, label=label)


def vline(ax, x, color=MUTED, ls=(0, (4, 3)), lw=1.1, **kw):
    ax.axvline(x, color=color, ls=ls, lw=lw, zorder=1, **kw)


def hline(ax, y, color=MUTED, ls=(0, (4, 3)), lw=1.1, **kw):
    ax.axhline(y, color=color, ls=ls, lw=lw, zorder=1, **kw)


def seg(ax, p, q, color=MUTED, ls=(0, (2, 2)), lw=1.1, **kw):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=color, ls=ls, lw=lw, **kw)


def note(ax, xy, text, xytext, ha="left", va="center", fs=9, color=INK2):
    ax.annotate(text, xy=xy, xytext=xytext, ha=ha, va=va, fontsize=fs, color=color,
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=0.9,
                                shrinkA=2, shrinkB=4, mutation_scale=8))


def label(ax, x, y, text, ha="left", va="center", fs=9.5, color=INK, **kw):
    ax.text(x, y, text, ha=ha, va=va, fontsize=fs, color=color, **kw)


def pi_ticks(lo, hi, step=0.5):
    """Ticks at multiples of step*pi with nice labels."""
    names = {0: "0"}
    out_v, out_l = [], []
    k = int(np.ceil(lo / (step * PI) - 1e-9))
    while k * step * PI <= hi + 1e-9:
        v = k * step
        from fractions import Fraction
        f = Fraction(v).limit_denominator(4)
        if f == 0:
            s = names[0]
        else:
            n, d = f.numerator, f.denominator
            sign = "-" if n < 0 else ""
            n = abs(n)
            num = r"\pi" if n == 1 else rf"{n}\pi"
            s = rf"${sign}{num}$" if d == 1 else rf"${sign}{num}/{d}$"
        out_v.append(v * PI)
        out_l.append(s)
        k += 1
    return out_v, out_l


def numberline(ax, y, x0, x1, color=MUTED):
    ax.plot([x0, x1], [y, y], color=color, lw=0.9, zorder=1)
    ax.plot([x1], [y], ">", color=color, ms=4, zorder=1)


def interval(ax, y, a, b, a_open, b_open, color, lw=4.5, a_inf=False, b_inf=False):
    ax.plot([a, b], [y, y], color=color, lw=lw, solid_capstyle="butt", zorder=3)
    if a_inf:
        ax.plot([a], [y], "<", color=color, ms=7, zorder=3)
    else:
        dot(ax, a, y, a_open, color)
    if b_inf:
        ax.plot([b], [y], ">", color=color, ms=7, zorder=3)
    else:
        dot(ax, b, y, b_open, color)


def right_angle(ax, p, u, v, s, color=INK2):
    p, u, v = map(np.asarray, (p, u, v))
    u = u / np.linalg.norm(u) * s
    v = v / np.linalg.norm(v) * s
    pts = np.array([p + u, p + u + v, p + v])
    ax.plot(pts[:, 0], pts[:, 1], color=color, lw=1)


def arc(ax, r, t0, t1, center=(0, 0), color=INK2, lw=1.2, arrow=True):
    t = np.linspace(t0, t1, 60)
    ax.plot(center[0] + r * np.cos(t), center[1] + r * np.sin(t), color=color, lw=lw)
    if arrow:
        ax.annotate("", xy=(center[0] + r * np.cos(t1), center[1] + r * np.sin(t1)),
                    xytext=(center[0] + r * np.cos(t[-4]), center[1] + r * np.sin(t[-4])),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=8))


def legend_below(ax, ncol=2, y=-0.12, fs=8.5, **kw):
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, y), ncol=ncol, fontsize=fs, **kw)


def X(a, b, n=1200):
    return np.linspace(a, b, n)


# =======================================================================
# Chapter 1 — Εισαγωγή
# =======================================================================
@figure("c1-01-intervals")
def _():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    rows = [
        ("$[1, 4]$", [(1, 4, False, False)], C1),
        ("$(2, 5)$", [(2, 5, True, True)], C2),
        (r"$[1,4] \cup (2,5) = [1, 5)$", [(1, 5, False, True)], C3),
        (r"$[1,4] \cap (2,5) = (2, 4]$", [(2, 4, True, False)], C4),
        (r"$(0,2) \cup (2,5) \neq (0,5)$", [(0, 2, True, True), (2, 5, True, True)], C1),
    ]
    ax.set_xlim(-0.7, 5.8)
    ax.set_ylim(-0.9, 4.5)
    ax.axis("off")
    for k in range(6):
        ax.plot([k, k], [-0.3, 4.3], color=GRID, lw=0.8, zorder=0)
        label(ax, k, -0.6, str(k), ha="center", color=INK2, fs=9)
    for i, (lab, segs, c) in enumerate(rows):
        y = 4 - i
        numberline(ax, y, -0.6, 5.6)
        label(ax, -0.8, y, lab, ha="right")
        for a, b, ao, bo in segs:
            interval(ax, y, a, b, ao, bo, c)
    save(fig, "c1-01-intervals")


@figure("c1-01-sign-chart")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.5))
    x = X(-3, 3)
    ax = axs[0]
    maxes(ax, (-3.1, 3.1), (-6.5, 6.5), xticks=[-2, 0, 2], yticks=[-4, 4])
    y = x**3 - 4 * x
    ax.fill_between(x, y, 0, where=y <= 0, color=C2, alpha=0.13, lw=0)
    curve(ax, x, y, C1, label="$y = x^3 - 4x$")
    interval(ax, 0, -3.05, -2, False, False, C2, a_inf=True)
    interval(ax, 0, 0, 2, False, False, C2)
    ax.plot([], [], color=C2, lw=4.5, label=r"λύση: $y \leq 0$")
    ax.legend(loc="upper left")
    ax.set_title(r"$x^3 \leq 4x \Leftrightarrow x \in (-\infty, -2] \cup [0, 2]$", fontsize=10)

    ax = axs[1]
    maxes(ax, (-3.1, 3.1), (-6.5, 8.5), xticks=[-2, 1], yticks=[-4, 4])
    y = (x - 1) ** 2 * (x + 2)
    ax.fill_between(x, y, 0, where=y <= 0, color=C2, alpha=0.13, lw=0)
    curve(ax, x, y, C1, label="$y = (x-1)^2(x+2)$")
    interval(ax, 0, -3.05, -2, False, True, C2, a_inf=True)
    dot(ax, 1, 0, False, INK2, ms=5.5)
    note(ax, (1, 0.1), "διπλή ρίζα: η καμπύλη\nαγγίζει, δεν αλλάζει πρόσημο", (0.15, -4.6), ha="left")
    ax.legend(loc="upper left")
    ax.set_title(r"$(x-1)^2(x+2) < 0 \Leftrightarrow x \in (-\infty, -2)$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c1-01-sign-chart")


@figure("c1-02-neighborhood")
def _():
    fig, ax = plt.subplots(figsize=(6.2, 1.9))
    ax.set_xlim(-2.8, 2.6)
    ax.set_ylim(-0.75, 1.75)
    ax.axis("off")
    for y, lab, hole in [(1.2, r"$|x - a| < \delta$", False), (0, r"$0 < |x - a| < \delta$", True)]:
        numberline(ax, y, -2.1, 2.3)
        interval(ax, y, -1, 1, True, True, C1)
        if hole:
            dot(ax, 0, y, True, C1)
        else:
            dot(ax, 0, y, False, INK2, ms=4.5)
        label(ax, -2.25, y, lab, ha="right")
    for xv, t in [(-1, r"$a-\delta$"), (0, "$a$"), (1, r"$a+\delta$")]:
        label(ax, xv, -0.45, t, ha="center", color=INK2)
    ax.annotate("", xy=(1, 1.55), xytext=(0, 1.55),
                arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.9, mutation_scale=8))
    label(ax, 0.5, 1.66, r"$\delta$", ha="center", va="bottom", color=INK2)
    save(fig, "c1-02-neighborhood")


@figure("c1-02-sum-abs")
def _():
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    x = X(-4.6, 3.6)
    maxes(ax, (-4.7, 3.8), (-0.2, 8), xticks=[-3, -2, 1, 2], yticks=[2, 3, 5])
    curve(ax, x, np.abs(x - 1) + np.abs(x + 2), C1, label=r"$y = |x-1| + |x+2|$")
    ax.plot([-4.7, 3.8], [5, 5], color=C2, lw=1.4, ls=(0, (5, 3)), label="$y = 5$: δύο λύσεις")
    ax.plot([-4.7, 3.8], [3, 3], color=C3, lw=1.4, ls=(0, (5, 3)), label=r"$y = 3$: όλο το $[-2, 1]$")
    ax.plot([-2, 1], [3, 3], color=C3, lw=4.5, solid_capstyle="butt", zorder=4)
    ax.plot([-4.7, 3.8], [2, 2], color=C4, lw=1.4, ls=(0, (1.5, 2.5)), label="$y = 2$: καμία λύση")
    dot(ax, -3, 5, False, C2)
    dot(ax, 2, 5, False, C2)
    ax.legend(loc="upper center", ncol=2, fontsize=8.5, bbox_to_anchor=(0.5, -0.1))
    save(fig, "c1-02-sum-abs")


@figure("c1-03-polar")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.4, 4.0))
    ax = axs[0]
    maxes(ax, (-2.6, 2.7), (-2.4, 2.6), xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], equal=True)
    t = PI / 3
    P = (2 * np.cos(t), 2 * np.sin(t))
    Q = (-P[0], -P[1])
    ax.plot([0, 2.7], [0, 0], color=INK, lw=2.2, zorder=2)
    seg(ax, Q, (2.6 * np.cos(t), 2.6 * np.sin(t)), MUTED, lw=1)
    ax.plot([0, P[0]], [0, P[1]], color=C1, lw=2.2)
    ax.plot([0, Q[0]], [0, Q[1]], color=C2, lw=2.2, ls=(0, (4, 2.5)))
    arc(ax, 0.55, 0, t)
    label(ax, 0.62, 0.32, r"$\theta = \frac{\pi}{3}$", fs=10)
    dot(ax, *P, color=C1)
    dot(ax, *Q, color=C2)
    label(ax, P[0] + 0.12, P[1], r"$(2, \frac{\pi}{3})$")
    label(ax, Q[0] - 0.12, Q[1] - 0.05, r"$(-2, \frac{\pi}{3})$", ha="right")
    label(ax, 0.68, 1.2, "$r = 2$", ha="right", color=INK2, fs=9)
    label(ax, 1.4, -0.28, "πολικός άξονας", fs=8.5, color=INK2)
    ax.set_title(r"αρνητικό $r$: αντίθετη κατεύθυνση", fontsize=10)

    ax = axs[1]
    maxes(ax, (-1.8, 1.8), (-1.7, 1.8), xticks=[-1, 1], yticks=[-1, 1], equal=True)
    seg(ax, (0, 0), (1, 1), C2, ls=(0, (4, 2.5)), lw=1.8)
    dot(ax, 1, 1, True, C2)
    label(ax, 1.05, 1.22, r"$\tan^{-1}(1) = \frac{\pi}{4}$" + "\nδίνει αυτό (λάθος)", ha="center", fs=8.5, color=INK2)
    ax.plot([0, -1], [0, -1], color=C1, lw=2.2)
    dot(ax, -1, -1, False, C1)
    arc(ax, 0.42, 0, 5 * PI / 4, color=C1)
    label(ax, -0.05, 0.55, r"$\theta = \frac{5\pi}{4}$", ha="right", fs=10)
    label(ax, -1.08, -1.2, "$(-1, -1)$", ha="right")
    ax.set_title("παγίδα τεταρτημορίου: ίδιο $y/x$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c1-03-polar")


@figure("c1-03-polar-circles")
def _():
    fig, ax = plt.subplots(figsize=(4.6, 4.6))
    maxes(ax, (-2.7, 4.8), (-2.7, 4.8), xticks=[-2, 2, 4], yticks=[-2, 2, 4], equal=True)
    t = X(0, 2 * PI, 400)
    ax.plot(2 * np.cos(t), 2 * np.sin(t), color=C1, label="$r = 2$")
    r = 4 * np.cos(t)
    ax.plot(r * np.cos(t), r * np.sin(t), color=C2, ls=(0, (5, 2.5)), label=r"$r = 4\cos\theta$")
    r = 4 * np.sin(t)
    ax.plot(r * np.cos(t), r * np.sin(t), color=C3, ls=(0, (1.5, 2)), label=r"$r = 4\sin\theta$")
    dot(ax, 2, 0, False, C2, ms=4)
    dot(ax, 0, 2, False, C3, ms=4)
    ax.legend(loc="upper right", fontsize=8.5)
    save(fig, "c1-03-polar-circles")


@figure("c1-04-slopes")
def _():
    fig, axs = plt.subplots(1, 4, figsize=(9.6, 2.6))
    x = X(-2, 2, 50)
    titles = ["$m > 0$: ανεβαίνει", "$m < 0$: κατεβαίνει", "$m = 0$: οριζόντια", "κατακόρυφη: χωρίς κλίση"]
    for ax, ttl, k in zip(axs, titles, range(4)):
        maxes(ax, (-2, 2), (-2, 2), equal=True, grid=False)
        ax.set_title(ttl, fontsize=9.5)
        if k == 0:
            curve(ax, x, 0.7 * x + 0.3, C1)
            ax.plot([-0.8, 1.0], [0.7 * -0.8 + 0.3] * 2, color=C2, lw=1.2)
            ax.plot([1.0, 1.0], [0.7 * -0.8 + 0.3, 0.7 + 0.3], color=C2, lw=1.2)
            label(ax, 0.1, -0.52, r"$\Delta x$", ha="center", va="top", fs=9)
            label(ax, 1.08, 0.2, r"$\Delta y$", fs=9)
        elif k == 1:
            curve(ax, x, -0.8 * x + 0.2, C1)
        elif k == 2:
            curve(ax, x, 0 * x + 1, C1)
        else:
            ax.plot([1, 1], [-2, 2], color=C1)
    fig.tight_layout(w_pad=1.5)
    save(fig, "c1-04-slopes")


@figure("c1-04-circle-tangent")
def _():
    fig, ax = plt.subplots(figsize=(4.8, 4.6))
    maxes(ax, (-6, 9.3), (-6, 8.3), xticks=[-5, 3, 5], yticks=[-5, 4, 5], equal=True)
    t = X(0, 2 * PI, 300)
    ax.plot(5 * np.cos(t), 5 * np.sin(t), color=C1, label=r"$x^2 + y^2 = 25$")
    x = X(-1, 9, 10)
    ax.plot(x, (25 - 3 * x) / 4, color=C2, label=r"εφαπτομένη $3x + 4y = 25$")
    ax.plot([0, 3], [0, 4], color=INK2, lw=1.4, label=r"ακτίνα, κλίση $\frac{4}{3}$")
    right_angle(ax, (3, 4), (-3, -4), (4, -3), 0.55)
    dot(ax, 3, 4, False, INK)
    label(ax, 3.2, 4.35, "$(3, 4)$")
    ax.legend(loc="upper right", fontsize=8.5)
    save(fig, "c1-04-circle-tangent")


@figure("c1-04-parabola-focus")
def _():
    fig, ax = plt.subplots(figsize=(5.4, 3.9))
    maxes(ax, (-5, 5.2), (-2, 6), xticks=[-4, -2, 2, 4], yticks=[-1, 1, 2, 4], equal=True)
    x = X(-4.8, 4.8)
    ax.plot(x, x**2 / 4, color=C1, label=r"$x^2 = 4py$ ($p = 1$)")
    ax.plot([-5, 5.2], [-1, -1], color=C3, label=r"διευθετούσα $y = -p$")
    P = (3, 2.25)
    dot(ax, 0, 1, False, C2, label=r"εστία $F(0, p)$")
    seg(ax, P, (0, 1), C2, ls=(0, (4, 2)), lw=1.4)
    seg(ax, P, (3, -1), C3, ls=(0, (4, 2)), lw=1.4)
    dot(ax, *P, False, INK, ms=5.5)
    dot(ax, 3, -1, False, C3, ms=4.5)
    label(ax, 3.2, 2.35, "$P$")
    label(ax, 1.35, 1.95, "$PF$", ha="center", fs=9, color=INK2)
    label(ax, 3.12, 0.55, "$PD$", fs=9, color=INK2)
    label(ax, 3.2, -1.35, "$D$", fs=9, color=INK2)
    ax.legend(loc="upper center", fontsize=8.5)
    save(fig, "c1-04-parabola-focus")


@figure("c1-04-line-parabola")
def _():
    fig, ax = plt.subplots(figsize=(5.2, 3.8))
    maxes(ax, (-2.5, 3.3), (-2, 7), xticks=[-1, 1, 2], yticks=[1, 4])
    x = X(-2.4, 3.2)
    curve(ax, x, x**2, C1, label="$y = x^2$")
    curve(ax, x, x + 2, C2, ls=(0, (5, 2.5)), label="$y = x + 2$: τέμνει σε 2 σημεία")
    curve(ax, x, 2 * x - 1, C3, ls=(0, (1.5, 2)), label="$y = 2x - 1$: εφάπτεται (διπλή ρίζα)")
    dot(ax, -1, 1, False, C2)
    dot(ax, 2, 4, False, C2)
    dot(ax, 1, 1, False, C3)
    ax.legend(loc="upper left", fontsize=8.5)
    save(fig, "c1-04-line-parabola")


# =======================================================================
# Chapter 2 — Συναρτήσεις
# =======================================================================
@figure("c2-01-vertical-line-test")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3))
    t = X(0, 2 * PI, 300)
    for k, ax in enumerate(axs):
        maxes(ax, (-1.6, 1.6), (-1.5, 1.5), xticks=[-1, 1], yticks=[-1, 1], equal=True)
        ax.axvline(0.5, color=C2, lw=1.4, ls=(0, (5, 2.5)))
        if k == 0:
            ax.plot(np.cos(t), np.sin(t), color=C1)
            dot(ax, 0.5, np.sqrt(0.75), False, C2)
            dot(ax, 0.5, -np.sqrt(0.75), False, C2)
            ax.set_title("$x^2 + y^2 = 1$: 2 σημεία ⇒ όχι συνάρτηση", fontsize=9.5)
        else:
            x = X(-1, 1)
            ax.plot(x, np.sqrt(1 - x**2), color=C1)
            dot(ax, 0.5, np.sqrt(0.75), False, C2)
            ax.set_title(r"$y = \sqrt{1 - x^2}$: 1 σημείο ⇒ συνάρτηση", fontsize=9.5)
    fig.tight_layout(w_pad=2)
    save(fig, "c2-01-vertical-line-test")


@figure("c2-01-hole")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.0))
    x = X(-1.2, 4)
    for k, ax in enumerate(axs):
        maxes(ax, (-1.3, 4.2), (-0.5, 6.6), xticks=[2], yticks=[4])
        curve(ax, x, x + 2, C1)
        seg(ax, (2, 0), (2, 4))
        seg(ax, (0, 4), (2, 4))
        if k == 0:
            dot(ax, 2, 4, True, C1)
            ax.set_title(r"$f(x) = \frac{x^2 - 4}{x - 2}$: τρύπα στο $(2, 4)$", fontsize=10)
        else:
            dot(ax, 2, 4, False, C1)
            ax.set_title(r"$g(x) = x + 2$: ορίζεται παντού", fontsize=10)
    fig.tight_layout(w_pad=2)
    save(fig, "c2-01-hole")


@figure("c2-01-abs-piecewise")
def _():
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    maxes(ax, (-0.3, 8.3), (-3, 3), xticks=[3, 4, 5], yticks=[-2, 2])
    x = X(-0.3, 8.2)
    curve(ax, x, np.abs(x - 5) - np.abs(x - 3), C1, label=r"$f(x) = |x - 5| - |x - 3|$")
    for p in [(3, 2), (5, -2), (4, 0)]:
        dot(ax, *p, False, C1, ms=5)
    ax.legend(loc="upper right")
    save(fig, "c2-01-abs-piecewise")


@figure("c2-01-sign-fn")
def _():
    fig, ax = plt.subplots(figsize=(5.0, 2.6))
    maxes(ax, (-1.2, 5.2), (-1.7, 1.7), xticks=[2], yticks=[-1, 1])
    ax.plot([-1.2, 2], [-1, -1], color=C1)
    ax.plot([2, 5.2], [1, 1], color=C1, label=r"$f(x) = \frac{|x - 2|}{x - 2}$")
    dot(ax, 2, -1, True, C1)
    dot(ax, 2, 1, True, C1)
    note(ax, (2, 0.02), "το $f(2)$ δεν ορίζεται:\nκανένα σημείο εδώ", (2.6, -0.75))
    ax.legend(loc="upper left", bbox_to_anchor=(0.2, 1.0))
    save(fig, "c2-01-sign-fn")


@figure("c2-01-floor")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.2))
    ax = axs[0]
    maxes(ax, (-2.6, 3.3), (-3.3, 2.6), xticks=[-2, -1, 1, 2, 3], yticks=[-3, -2, 1, 2], equal=True)
    for k in range(-3, 3):
        a, b = max(k, -2.6), k + 1
        ax.plot([a, b], [k, k], color=C1)
        if k >= -2:
            dot(ax, k, k, False, C1, ms=5.5)
        dot(ax, b, k, True, C1, ms=5.5)
    dot(ax, -0.4, -1, False, C2, ms=5)
    note(ax, (-0.4, -1.05), "$[-0.4] = -1$", (-1.6, -2.4), ha="center")
    ax.set_title("$y = [x]$: σκαλοπάτια", fontsize=10)

    ax = axs[1]
    maxes(ax, (-2.6, 3.3), (-0.6, 1.5), xticks=[-2, -1, 1, 2, 3], yticks=[1])
    for k in range(-3, 3):
        a, b = max(k, -2.6), k + 1
        ax.plot([a, b], [a - k, 1], color=C1)
        if k >= -2:
            dot(ax, k, 0, False, C1, ms=5.5)
        dot(ax, b, 1, True, C1, ms=5.5)
    hline(ax, 1)
    ax.set_title("$y = x - [x]$: περιοδική, περίοδος 1", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c2-01-floor")


@figure("c2-01-even-odd")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.0, 3.3))
    x = X(-2.1, 2.1)
    ax = axs[0]
    maxes(ax, (-2.3, 2.3), (-0.6, 4.6), xticks=[-1.5, 1.5], yticks=[], xtl=["$-a$", "$a$"])
    curve(ax, x, x**2, C1, label="$y = x^2$")
    seg(ax, (-1.5, 2.25), (1.5, 2.25), C2, lw=1.4, ls=(0, (4, 2)))
    dot(ax, 1.5, 2.25, False, C2)
    dot(ax, -1.5, 2.25, False, C2)
    label(ax, 0.12, 2.55, "$f(-a) = f(a)$", fs=9)
    ax.set_title("άρτια: συμμετρία ως προς τον άξονα $y$", fontsize=10)
    ax.legend(loc="upper left")
    ax = axs[1]
    maxes(ax, (-2.3, 2.3), (-3.2, 3.2), xticks=[-1.3, 1.3], yticks=[], xtl=["$-a$", "$a$"])
    curve(ax, x, x**3 - x, C1, label="$y = x^3 - x$")
    a = 1.3
    seg(ax, (-a, -(a**3 - a)), (a, a**3 - a), C2, lw=1.4, ls=(0, (4, 2)))
    dot(ax, a, a**3 - a, False, C2)
    dot(ax, -a, -(a**3 - a), False, C2)
    label(ax, 0.2, -1.6, "$f(-a) = -f(a)$", fs=9)
    ax.set_title("περιττή: συμμετρία ως προς την αρχή", fontsize=10)
    ax.legend(loc="upper left")
    fig.tight_layout(w_pad=3)
    save(fig, "c2-01-even-odd")


@figure("c2-01-powers")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.0, 3.4))
    x = X(-1.7, 1.7)
    styles = [dict(color=C1), dict(color=C2, ls=(0, (5, 2.5))), dict(color=C3, ls=(0, (1.5, 2)))]
    ax = axs[0]
    maxes(ax, (-1.7, 1.7), (-0.4, 2.8), xticks=[-1, 1], yticks=[1])
    for n, st in zip([2, 4, 6], styles):
        curve(ax, x, x**n, label=f"$x^{n}$", **st)
    dot(ax, 1, 1, False, INK, ms=4.5)
    dot(ax, -1, 1, False, INK, ms=4.5)
    ax.set_title("άρτιο $n$: σχήμα «U»", fontsize=10)
    ax.legend(loc="lower right")
    ax = axs[1]
    maxes(ax, (-1.7, 1.7), (-2.8, 2.8), xticks=[-1, 1], yticks=[-1, 1])
    for n, st in zip([1, 3, 5], styles):
        curve(ax, x, x**n, label=f"$x^{n}$" if n > 1 else "$x$", **st)
    dot(ax, 1, 1, False, INK, ms=4.5)
    dot(ax, -1, -1, False, INK, ms=4.5)
    ax.set_title("περιττό $n$: σχήμα «S»", fontsize=10)
    ax.legend(loc="upper left")
    fig.tight_layout(w_pad=3)
    save(fig, "c2-01-powers")


@figure("c2-01-periodic")
def _():
    fig, ax = plt.subplots(figsize=(7.2, 2.9))
    xt, xl = pi_ticks(0, 3 * PI, 0.5)
    maxes(ax, (-0.2, 3 * PI + 0.3), (-1.25, 1.55), xticks=xt[1:], xtl=xl[1:], yticks=[-1, 1])
    x = X(-0.2, 3 * PI + 0.2)
    curve(ax, x, np.sin(x), MUTED, lw=1.4, ls=(0, (4, 2.5)), label=r"$\sin x$ (περίοδος $2\pi$)")
    curve(ax, x, np.abs(np.sin(x)), C1, label=r"$|\sin x|$ (περίοδος $\pi$)")
    curve(ax, x, np.sin(x) ** 2, C2, ls=(0, (5, 2.5)), label=r"$\sin^2 x$ (περίοδος $\pi$)")
    ax.annotate("", xy=(2 * PI, 1.3), xytext=(PI, 1.3),
                arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.9, mutation_scale=8))
    label(ax, 1.5 * PI, 1.38, r"$T = \pi$", ha="center", va="bottom", fs=9, color=INK2)
    legend_below(ax, ncol=3)
    save(fig, "c2-01-periodic")


@figure("c2-02-transformations")
def _():
    fig, axs = plt.subplots(2, 2, figsize=(8.6, 6.4))
    base = dict(color=MUTED, lw=1.5, ls=(0, (4, 2.5)))
    ax = axs[0, 0]
    maxes(ax, (-3, 4.2), (-0.8, 6), xticks=[2], yticks=[1])
    x = X(-3, 4.2)
    curve(ax, x, x**2, label="$f(x) = x^2$", **base)
    curve(ax, x, (x - 2) ** 2, C1, label="$f(x - 2)$: δεξιά κατά 2")
    curve(ax, x, x**2 + 1, C2, label="$f(x) + 1$: πάνω κατά 1")
    legend_below(ax, ncol=1)
    ax.set_title("μετατοπίσεις", fontsize=10)

    ax = axs[0, 1]
    maxes(ax, (-4.5, 4.5), (-2.5, 2.8), xticks=[-4, 4], yticks=[-2, 2])
    x = X(0, 4.5)
    curve(ax, x, np.sqrt(x), label=r"$f(x) = \sqrt{x}$", **base)
    curve(ax, x, -np.sqrt(x), C1, label=r"$-f(x)$: ως προς τον άξονα $x$")
    curve(ax, -x, np.sqrt(x), C2, label=r"$f(-x)$: ως προς τον άξονα $y$")
    legend_below(ax, ncol=1)
    ax.set_title("ανακλάσεις", fontsize=10)

    ax = axs[1, 0]
    xt, xl = pi_ticks(0, 2 * PI, 0.5)
    maxes(ax, (0, 2 * PI + 0.2), (-2.4, 3.0), xticks=xt[1:], xtl=xl[1:], yticks=[-2, -1, 1, 2])
    x = X(0, 2 * PI + 0.1)
    curve(ax, x, np.sin(x), label=r"$f(x) = \sin x$", **base)
    curve(ax, x, 2 * np.sin(x), C1, label=r"$2f(x)$: κατακόρυφο τέντωμα")
    curve(ax, x, np.sin(2 * x), C2, label=r"$f(2x)$: οριζόντια συμπίεση")
    legend_below(ax, ncol=1)
    ax.set_title("τέντωμα και συμπίεση", fontsize=10)

    ax = axs[1, 1]
    maxes(ax, (-3.6, 2.6), (-4, 5), xticks=[-1], yticks=[2])
    x = X(-3.6, 2.6)
    curve(ax, x, x**2, label="$x^2$", **base)
    curve(ax, x, 2 - (x + 1) ** 2, C1, label="$2 - (x + 1)^2$")
    dot(ax, -1, 2, False, C1)
    label(ax, -0.85, 2.45, "κορυφή $(-1, 2)$", fs=9)
    legend_below(ax, ncol=1)
    ax.set_title("συνδυασμός (Παράδειγμα 4)", fontsize=10)
    fig.tight_layout(h_pad=1.5, w_pad=3)
    save(fig, "c2-02-transformations")


@figure("c2-02-abs")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.3))
    x = X(-4.2, 4.6)
    f = x**2 - 2 * x - 3
    base = dict(color=MUTED, lw=1.5, ls=(0, (4, 2.5)))
    ax = axs[0]
    maxes(ax, (-4.2, 4.6), (-4.6, 6.5), xticks=[-1, 1, 3], yticks=[-4, 4])
    curve(ax, x, f, label="$f(x) = x^2 - 2x - 3$", **base)
    curve(ax, x, np.abs(f), C1, label="$|f(x)|$")
    legend_below(ax)
    ax.set_title("$|f(x)|$: ό,τι είναι κάτω από τον $x$ ανεβαίνει", fontsize=10)
    ax = axs[1]
    maxes(ax, (-4.2, 4.6), (-4.6, 6.5), xticks=[-3, -1, 1, 3], yticks=[-4, 4])
    curve(ax, x, f, label="$f(x)$", **base)
    curve(ax, x, np.abs(x) ** 2 - 2 * np.abs(x) - 3, C1, label="$f(|x|)$")
    legend_below(ax)
    ax.set_title("$f(|x|)$: το δεξί μισό καθρεφτίζεται αριστερά", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c2-02-abs")


@figure("c2-03-hline-test")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.1))
    x = X(-2.6, 2.6)
    ax = axs[0]
    maxes(ax, (-2.7, 2.7), (-1, 6.5), xticks=[-2, 2], yticks=[4])
    curve(ax, x, x**2, C1)
    hline(ax, 4, C2, lw=1.4, ls=(0, (5, 2.5)))
    dot(ax, -2, 4, False, C2)
    dot(ax, 2, 4, False, C2)
    ax.set_title("$x^2$: 2 σημεία ⇒ όχι 1-1", fontsize=10)
    ax = axs[1]
    maxes(ax, (-2.2, 2.2), (-6, 6), xticks=[-1, 1], yticks=[3])
    x = X(-2.2, 2.2)
    curve(ax, x, x**3, C1)
    hline(ax, 3, C2, lw=1.4, ls=(0, (5, 2.5)))
    dot(ax, 3 ** (1 / 3), 3, False, C2)
    ax.set_title("$x^3$: πάντα 1 σημείο ⇒ 1-1", fontsize=10)
    fig.tight_layout(w_pad=2)
    save(fig, "c2-03-hline-test")


@figure("c2-03-reflection")
def _():
    fig, ax = plt.subplots(figsize=(5.0, 4.7))
    maxes(ax, (-3, 7.6), (-1.2, 7.6), xticks=[2, 4, 6], yticks=[2, 4, 6], equal=True)
    ax.plot([-1.2, 7.4], [-1.2, 7.4], color=INK2, lw=1, ls=(0, (1.5, 2)), label="$y = x$")
    x = X(2 / 3, 7.4)
    curve(ax, x, np.sqrt(3 * x - 2), C1, label=r"$f(x) = \sqrt{3x - 2}$")
    x = X(0, np.sqrt(3 * 7.4 - 2))
    curve(ax, x, (x**2 + 2) / 3, C2, label=r"$f^{-1}(x) = \frac{x^2 + 2}{3},\ x \geq 0$")
    x = X(-3, 0)
    curve(ax, x, (x**2 + 2) / 3, MUTED, lw=1.4, ls=(0, (4, 2.5)), label="όχι μέρος της $f^{-1}$")
    dot(ax, 2 / 3, 0, False, C1, ms=5)
    dot(ax, 0, 2 / 3, False, C2, ms=5)
    dot(ax, 6, 4, False, C1, ms=5)
    dot(ax, 4, 6, False, C2, ms=5)
    seg(ax, (6, 4), (4, 6), INK2)
    label(ax, 6.15, 3.75, "$(6, 4)$", fs=9)
    label(ax, 3.85, 6.25, "$(4, 6)$", ha="right", fs=9)
    legend_below(ax, y=-0.08)
    save(fig, "c2-03-reflection")


@figure("c2-03-restrict")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.0, 3.9))
    for k, ax in enumerate(axs):
        maxes(ax, (-2.6, 4.4), (-2.6, 4.4), xticks=[-2, 2, 4], yticks=[-2, 2, 4], equal=True)
        ax.plot([-2.6, 4.2], [-2.6, 4.2], color=INK2, lw=1, ls=(0, (1.5, 2)))
        xa = X(-2.1, 2.1)
        curve(ax, xa, xa**2, MUTED, lw=1.3, ls=(0, (4, 2.5)))
        xs = X(0, 2.1) if k == 0 else X(-2.1, 0)
        curve(ax, xs, xs**2, C1, label="$x^2$, $x \\geq 0$" if k == 0 else "$x^2$, $x \\leq 0$")
        xr = X(0, 4.4)
        if k == 0:
            curve(ax, xr, np.sqrt(xr), C2, label=r"$f^{-1}(x) = \sqrt{x}$")
            ax.set_title(r"περιορισμός στο $[0, \infty)$", fontsize=10)
        else:
            curve(ax, xr, -np.sqrt(xr), C2, label=r"$f^{-1}(x) = -\sqrt{x}$")
            ax.set_title(r"περιορισμός στο $(-\infty, 0]$", fontsize=10)
        ax.legend(loc="lower right", fontsize=8.5)
    fig.tight_layout(w_pad=3)
    save(fig, "c2-03-restrict")


@figure("c2-04-unit-circle")
def _():
    fig, ax = plt.subplots(figsize=(5.0, 4.9))
    maxes(ax, (-1.55, 1.95), (-1.5, 1.75), xticks=[-1, 1], yticks=[-1, 1], equal=True)
    t = X(0, 2 * PI, 300)
    ax.plot(np.cos(t), np.sin(t), color=INK2, lw=1.3)
    th = 0.85
    c, s, tn = np.cos(th), np.sin(th), np.tan(th)
    ax.plot([1, 1], [-1.5, 1.75], color=MUTED, lw=1, ls=(0, (4, 2.5)))
    seg(ax, (0, 0), (1, tn), MUTED, lw=1)
    ax.plot([0, c], [0, s], color=INK, lw=1.6)
    ax.plot([0, c], [0, 0], color=C1, lw=3, solid_capstyle="butt", label=r"$\cos\theta$")
    ax.plot([c, c], [0, s], color=C2, lw=3, solid_capstyle="butt", label=r"$\sin\theta$")
    ax.plot([1, 1], [0, tn], color=C3, lw=3, solid_capstyle="butt", label=r"$\tan\theta$")
    arc(ax, 0.3, 0, th)
    label(ax, 0.33, 0.13, r"$\theta$", fs=10)
    dot(ax, c, s, False, INK, ms=5.5)
    label(ax, c - 0.06, s + 0.12, r"$P(\cos\theta, \sin\theta)$", ha="center", fs=9)
    dot(ax, 1, tn, False, C3, ms=5)
    label(ax, 1.06, tn + 0.08, "$T$", fs=9)
    for (xq, yq, txt) in [(0.95, 1.55, "Ι: όλες +"), (-0.95, 1.55, r"ΙΙ: $\sin$ +"),
                          (-0.95, -1.35, r"ΙΙΙ: $\tan$ +"), (0.95, -1.35, r"IV: $\cos$ +")]:
        label(ax, xq, yq, txt, ha="center", fs=8.5, color=INK2)
    legend_below(ax, ncol=3, y=-0.04)
    save(fig, "c2-04-unit-circle")


@figure("c2-04-graphs")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(10.2, 3.2), gridspec_kw={"width_ratios": [1.45, 1]})
    ax = axs[0]
    xt, xl = pi_ticks(-2 * PI, 2 * PI, 0.5)
    maxes(ax, (-2 * PI - 0.2, 2 * PI + 0.3), (-1.4, 1.6), xticks=xt, xtl=xl, yticks=[-1, 1])
    ax.tick_params(axis="x", labelsize=7.5)
    x = X(-2 * PI - 0.2, 2 * PI + 0.2)
    curve(ax, x, np.sin(x), C1, label=r"$\sin x$")
    curve(ax, x, np.cos(x), C2, ls=(0, (5, 2.5)), label=r"$\cos x$")
    ax.legend(loc="upper right", ncol=2, bbox_to_anchor=(1.0, 1.08))
    ax.set_title(r"$\sin$, $\cos$: περίοδος $2\pi$, τιμές στο $[-1, 1]$", fontsize=10, loc="left")
    ax = axs[1]
    xt, xl = pi_ticks(-1.5 * PI, 1.5 * PI, 0.5)
    maxes(ax, (-1.5 * PI - 0.1, 1.5 * PI + 0.2), (-4.2, 4.2), xticks=xt, xtl=xl, yticks=[-1, 1])
    ax.tick_params(axis="x", labelsize=7.5)
    for a in (-1.5, -0.5, 0.5, 1.5):
        vline(ax, a * PI)
    for k in (-2, -1, 0, 1):
        x = X(k * PI - PI / 2 + 0.02, k * PI + PI / 2 - 0.02, 400)
        x = x[(x > -1.5 * PI) & (x < 1.5 * PI)]
        curve(ax, x, np.tan(x), C1, label=r"$\tan x$" if k == 0 else None)
    ax.legend(loc="upper left")
    ax.set_title(r"$\tan$: περίοδος $\pi$, ασύμπτωτες $x = \frac{\pi}{2} + k\pi$", fontsize=10, loc="left")
    fig.tight_layout(w_pad=2.5)
    save(fig, "c2-04-graphs")


@figure("c2-04-inverse-trig")
def _():
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.9))
    idl = dict(color=INK2, lw=1, ls=(0, (1.5, 2)))
    ax = axs[0]
    maxes(ax, (-1.9, 1.9), (-1.9, 1.9), xticks=[-1, 1], yticks=[-PI / 2, PI / 2],
          ytl=[r"$-\pi/2$", r"$\pi/2$"], equal=True)
    ax.plot([-1.9, 1.9], [-1.9, 1.9], **idl)
    x = X(-PI / 2, PI / 2)
    curve(ax, x, np.sin(x), C2, lw=1.6, ls=(0, (4, 2)), label=r"$\sin x$, $|x| \leq \frac{\pi}{2}$")
    x = X(-1, 1)
    curve(ax, x, np.arcsin(x), C1, label=r"$\sin^{-1}x$")
    dot(ax, -1, -PI / 2, False, C1, ms=4.5)
    dot(ax, 1, PI / 2, False, C1, ms=4.5)
    ax.legend(loc="upper left", fontsize=8.5)

    ax = axs[1]
    maxes(ax, (-1.6, 3.5), (-1.6, 3.5), xticks=[-1, 1, PI], xtl=["$-1$", "$1$", r"$\pi$"],
          yticks=[PI / 2, PI], ytl=[r"$\pi/2$", r"$\pi$"], equal=True)
    ax.plot([-1.6, 3.4], [-1.6, 3.4], **idl)
    x = X(0, PI)
    curve(ax, x, np.cos(x), C2, lw=1.6, ls=(0, (4, 2)), label=r"$\cos x$, $0 \leq x \leq \pi$")
    x = X(-1, 1)
    curve(ax, x, np.arccos(x), C1, label=r"$\cos^{-1}x$")
    dot(ax, -1, PI, False, C1, ms=4.5)
    dot(ax, 1, 0, False, C1, ms=4.5)
    ax.legend(loc="upper right", fontsize=8.5)

    ax = axs[2]
    maxes(ax, (-4.2, 4.2), (-4.2, 4.2), xticks=[-2, 2], yticks=[-PI / 2, PI / 2],
          ytl=[r"$-\pi/2$", r"$\pi/2$"], equal=True)
    ax.plot([-4.2, 4.2], [-4.2, 4.2], **idl)
    hline(ax, PI / 2)
    hline(ax, -PI / 2)
    x = X(-1.33, 1.33)
    curve(ax, x, np.tan(x), C2, lw=1.6, ls=(0, (4, 2)), label=r"$\tan x$, $|x| < \frac{\pi}{2}$")
    x = X(-4.2, 4.2)
    curve(ax, x, np.arctan(x), C1, label=r"$\tan^{-1}x$")
    ax.legend(loc="upper left", fontsize=8.5)
    fig.tight_layout(w_pad=2)
    save(fig, "c2-04-inverse-trig")


@figure("c2-04-arcsin-sin")
def _():
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    xt, xl = pi_ticks(-2 * PI, 2 * PI, 0.5)
    maxes(ax, (-2 * PI - 0.2, 2 * PI + 0.3), (-2.3, 2.3), xticks=xt, xtl=xl,
          yticks=[-PI / 2, PI / 2], ytl=[r"$-\pi/2$", r"$\pi/2$"])
    ax.tick_params(axis="x", labelsize=7.5)
    ax.axvspan(-PI / 2, PI / 2, color=C3, alpha=0.1, lw=0)
    x = X(-2 * PI - 0.2, 2 * PI + 0.2, 2000)
    curve(ax, x, x, C2, lw=1.4, ls=(0, (5, 2.5)), label="$y = x$")
    curve(ax, x, np.arcsin(np.sin(x)), C1, label=r"$y = \sin^{-1}(\sin x)$")
    dot(ax, 5 * PI / 6, PI / 6, False, C1, ms=5)
    note(ax, (5 * PI / 6, PI / 6), r"$\sin^{-1}(\sin\frac{5\pi}{6}) = \frac{\pi}{6}$", (3.6, 1.75), fs=8.5)
    label(ax, 0, -2.05, r"ίσες μόνο στο $[-\frac{\pi}{2}, \frac{\pi}{2}]$", ha="center", fs=8.5, color=INK2)
    ax.legend(loc="upper left", fontsize=8.5)
    save(fig, "c2-04-arcsin-sin")


@figure("c2-05-exp")
def _():
    fig, ax = plt.subplots(figsize=(5.4, 3.5))
    maxes(ax, (-3, 3), (-0.4, 6.2), xticks=[-2, -1, 1, 2], yticks=[1, 2, 4])
    x = X(-3, 3)
    curve(ax, x, 2**x, C1, label="$2^x$")
    curve(ax, x, np.exp(x), C2, ls=(0, (5, 2.5)), label="$e^x$")
    curve(ax, x, 0.5**x, C3, ls=(0, (1.5, 2)), label=r"$(\frac{1}{2})^x$")
    dot(ax, 0, 1, False, INK, ms=5)
    legend_below(ax, ncol=3)
    save(fig, "c2-05-exp")


@figure("c2-05-exp-ln")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 4.0))
    ax = axs[0]
    maxes(ax, (-3, 4.6), (-3, 4.6), xticks=[1, 2, 3], yticks=[1, 2, 3], equal=True)
    ax.plot([-3, 4.5], [-3, 4.5], color=INK2, lw=1, ls=(0, (1.5, 2)), label="$y = x$")
    x = X(-3, 1.5)
    curve(ax, x, np.exp(x), C1, label="$e^x$")
    x = X(0.04, 4.6)
    curve(ax, x, np.log(x), C2, ls=(0, (5, 2.5)), label=r"$\ln x$")
    dot(ax, 0, 1, False, C1, ms=5)
    dot(ax, 1, 0, False, C2, ms=5)
    legend_below(ax, ncol=3)
    ax.set_title("αντίστροφες: συμμετρικές ως προς $y = x$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-3, 3), (-0.4, 6.2), xticks=[-1, 1], yticks=[1])
    x = X(-3, 3)
    curve(ax, x, np.exp(x), C1, label="$e^x$")
    curve(ax, x, np.exp(-x), C2, ls=(0, (5, 2.5)), label="$e^{-x}$")
    dot(ax, 0, 1, False, INK, ms=5)
    legend_below(ax)
    ax.set_title("$e^x$, $e^{-x}$: συμμετρικές ως προς τον άξονα $y$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c2-05-exp-ln")


@figure("c2-06-hyperbolic")
def _():
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.4))
    half = dict(lw=1.3, ls=(0, (4, 2)))
    x = X(-2.6, 2.6)
    ax = axs[0]
    maxes(ax, (-2.7, 2.7), (-0.5, 5.5), xticks=[-2, 2], yticks=[1])
    curve(ax, x, np.cosh(x), C1, label=r"$\cosh x$")
    curve(ax, x, np.exp(x) / 2, C2, label=r"$\frac{1}{2}e^x$", **half)
    curve(ax, x, np.exp(-x) / 2, C3, label=r"$\frac{1}{2}e^{-x}$", **half)
    dot(ax, 0, 1, False, C1, ms=5)
    legend_below(ax, ncol=3)
    ax.set_title(r"$\cosh x = \frac{1}{2}e^x + \frac{1}{2}e^{-x}$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-2.7, 2.7), (-4.5, 4.5), xticks=[-2, 2], yticks=[-2, 2])
    curve(ax, x, np.sinh(x), C1, label=r"$\sinh x$")
    curve(ax, x, np.exp(x) / 2, C2, label=r"$\frac{1}{2}e^x$", **half)
    curve(ax, x, -np.exp(-x) / 2, C3, label=r"$-\frac{1}{2}e^{-x}$", **half)
    legend_below(ax, ncol=3)
    ax.set_title(r"$\sinh x = \frac{1}{2}e^x - \frac{1}{2}e^{-x}$", fontsize=10)
    ax = axs[2]
    maxes(ax, (-4, 4), (-1.6, 1.6), xticks=[-2, 2], yticks=[-1, 1])
    hline(ax, 1)
    hline(ax, -1)
    curve(ax, X(-4, 4), np.tanh(X(-4, 4)), C1, label=r"$\tanh x$")
    legend_below(ax, ncol=1)
    ax.set_title(r"$\tanh x$: ασύμπτωτες $y = \pm 1$", fontsize=10)
    fig.tight_layout(w_pad=2)
    save(fig, "c2-06-hyperbolic")


@figure("c2-06-hyperbola")
def _():
    fig, ax = plt.subplots(figsize=(5.0, 4.0))
    maxes(ax, (-1.6, 4.0), (-2.7, 2.7), xticks=[1, 2, 3], yticks=[-2, -1, 1, 2], equal=True)
    for sgn in (1, -1):
        ax.plot([-1.6, 2.7], [sgn * -1.6, sgn * 2.7], color=MUTED, lw=1, ls=(0, (4, 2.5)))
    t = X(0, 2 * PI, 300)
    ax.plot(np.cos(t), np.sin(t), color=C2, ls=(0, (5, 2.5)), label=r"$x^2 + y^2 = 1$: $(\cos t, \sin t)$")
    u = X(-1.85, 1.85)
    ax.plot(np.cosh(u), np.sinh(u), color=C1, label=r"$x^2 - y^2 = 1$: $(\cosh t, \sinh t)$")
    t0 = 0.9
    dot(ax, np.cos(t0), np.sin(t0), False, C2, ms=5)
    dot(ax, np.cosh(t0), np.sinh(t0), False, C1, ms=5)
    label(ax, np.cosh(t0) + 0.15, np.sinh(t0) - 0.12, r"$(\cosh t, \sinh t)$", fs=9)
    ax.legend(loc="lower right", fontsize=8.5, bbox_to_anchor=(1.03, -0.03))
    save(fig, "c2-06-hyperbola")


# =======================================================================
# Chapter 3 — Όρια και Συνέχεια
# =======================================================================
@figure("c3-01-limit-not-value")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.0))
    ax = axs[0]
    maxes(ax, (-1.2, 3.2), (-0.4, 4.4), xticks=[1], yticks=[2])
    x = X(-1.2, 3.1)
    curve(ax, x, x + 1, C1)
    seg(ax, (1, 0), (1, 2))
    seg(ax, (0, 2), (1, 2))
    dot(ax, 1, 2, True, C1)
    ax.set_title(r"$\frac{x^2 - 1}{x - 1}$: $f(1)$ δεν ορίζεται, $\lim_{x \to 1} = 2$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-0.6, 3.0), (-0.4, 7.5), xticks=[2], yticks=[1, 4])
    x = X(-0.6, 2.7)
    curve(ax, x, x**2, C1)
    seg(ax, (2, 0), (2, 4))
    seg(ax, (0, 4), (2, 4))
    dot(ax, 2, 4, True, C1)
    dot(ax, 2, 1, False, C2)
    label(ax, 2.15, 1.0, "$f(2) = 1$", fs=9)
    ax.set_title(r"$f(2) = 1$, αλλά $\lim_{x \to 2} f(x) = 4$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-01-limit-not-value")


@figure("c3-01-one-sided")
def _():
    fig, ax = plt.subplots(figsize=(5.4, 3.1))
    maxes(ax, (-0.6, 4.6), (-1.7, 3.0), xticks=[2], yticks=[1, 1.5, 2], ytl=["1", "1.5", "2"])
    ax.plot([-0.6, 2], [-0.6, 2], color=C1)
    ax.plot([2, 4.6], [1, -1.6], color=C1)
    dot(ax, 2, 2, True, C1)
    dot(ax, 2, 1, True, C1)
    dot(ax, 2, 1.5, False, C2)
    note(ax, (1.95, 2.02), r"$\lim_{x \to 2^-} f = 2$", (0.3, 2.65), ha="left")
    note(ax, (2.05, 0.97), r"$\lim_{x \to 2^+} f = 1$", (3.0, 1.9), ha="left")
    label(ax, 2.18, 1.5, "$f(2) = 1.5$", fs=9)
    save(fig, "c3-01-one-sided")


@figure("c3-01-infinite")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 3.1))
    for k, ax in enumerate(axs):
        lo = 0 if k == 0 else -8
        maxes(ax, (-3, 3), (lo - 0.5, 8.5), xticks=[-2, -1, 1, 2], yticks=[4] if k == 0 else [-4, 4])
        for s in (-1, 1):
            x = s * X(0.05, 3)
            y = 1 / x**2 if k == 0 else 1 / x
            curve(ax, x, np.clip(y, -9, 9), C1)
    axs[0].set_title(r"$\frac{1}{x^2}$: $+\infty$ και από τις δύο πλευρές", fontsize=10)
    axs[1].set_title(r"$\frac{1}{x}$: $-\infty$ αριστερά, $+\infty$ δεξιά", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-01-infinite")


@figure("c3-01-oscillation")
def _():
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    maxes(ax, (-0.02, 1.25), (-1.35, 1.6), xticks=[0.2, 0.5, 1], yticks=[-1, 1])
    t = np.concatenate([X(1 / 1.25, 40, 40000)])
    x = 1 / t
    ax.plot(x, np.sin(PI * t), color=C1, lw=1.1, label=r"$\sin\frac{\pi}{x}$")
    ks = np.arange(1, 9)
    ax.plot(1 / ks, 0 * ks, "o", ms=6, mfc=C2, mec=C2, zorder=6,
            label=r"$x = 1, \frac{1}{2}, \frac{1}{3}, \dots$: πάντα $0$")
    xs = 2 / (4 * np.arange(0, 6) + 1)
    ax.plot(xs, 0 * xs + 1, "o", ms=6, mfc="white", mec=C3, mew=1.8, zorder=6,
            label=r"$x = \frac{2}{4k + 1}$: πάντα $1$")
    ax.legend(loc="upper right", fontsize=8.5, bbox_to_anchor=(1.0, 1.1), ncol=1)
    save(fig, "c3-01-oscillation")


@figure("c3-02-hole-vs-asymptote")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.8, 3.1))
    ax = axs[0]
    maxes(ax, (-1.2, 4.2), (-0.5, 6.6), xticks=[2], yticks=[4])
    x = X(-1.2, 4.1)
    curve(ax, x, x + 2, C1)
    dot(ax, 2, 4, True, C1)
    ax.set_title(r"$\frac{x^2 - 4}{x - 2}$: ο παράγοντας φεύγει ⇒ τρύπα", fontsize=10)
    ax = axs[1]
    maxes(ax, (-2, 4), (-5, 5), xticks=[1], yticks=[-2, 2])
    vline(ax, 1)
    for a, b in [(-2, 0.97), (1.03, 4)]:
        x = X(a, b)
        curve(ax, x, 1 / (x - 1), C1)
    ax.set_title(r"$\frac{x - 1}{(x - 1)^2}$: μένει κάτω ⇒ ασύμπτωτη", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-02-hole-vs-asymptote")


@figure("c3-02-k-over-zero")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.8, 3.2))
    ax = axs[0]
    maxes(ax, (-2, 8), (-10, 12), xticks=[3], yticks=[1])
    vline(ax, 3)
    for a, b in [(-2, 2.85), (3.15, 8)]:
        x = X(a, b)
        curve(ax, x, (x + 1) / (x - 3), C1)
    label(ax, 2.8, -8.5, r"$-\infty$", ha="right", fs=10)
    label(ax, 3.2, 10.5, r"$+\infty$", fs=10)
    ax.set_title(r"$\frac{x + 1}{x - 3}$: πλευρικά $\mp\infty$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-2, 6), (-16, 3), xticks=[2, 5], yticks=[-10])
    vline(ax, 2)
    for a, b in [(-2, 1.9), (2.1, 6)]:
        x = X(a, b)
        curve(ax, x, (x - 5) / (x - 2) ** 2, C1)
    label(ax, 2.15, -14.5, r"$-\infty$ και από τις δύο", fs=9)
    ax.set_title(r"$\frac{x - 5}{(x - 2)^2}$: $\lim_{x \to 2} = -\infty$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-02-k-over-zero")


@figure("c3-03-sinx-over-x")
def _():
    fig, ax = plt.subplots(figsize=(7.4, 2.8))
    xt, xl = pi_ticks(-6 * PI, 6 * PI, 2)
    maxes(ax, (-6 * PI - 0.5, 6 * PI + 0.8), (-0.4, 1.2), xticks=xt, xtl=xl, yticks=[1])
    x = X(-6 * PI, 6 * PI, 3000)
    x = x[np.abs(x) > 1e-3]
    env = dict(lw=1, ls=(0, (4, 2.5)))
    xp = X(1.1, 6 * PI)
    ax.plot(xp, 1 / xp, color=MUTED, label=r"$\pm\frac{1}{x}$", **env)
    ax.plot(xp, -1 / xp, color=MUTED, **env)
    ax.plot(-xp, 1 / xp, color=MUTED, **env)
    ax.plot(-xp, -1 / xp, color=MUTED, **env)
    curve(ax, x, np.sin(x) / x, C1, label=r"$\frac{\sin x}{x}$")
    dot(ax, 0, 1, True, C1, ms=5)
    ax.legend(loc="upper right", fontsize=9)
    save(fig, "c3-03-sinx-over-x")


@figure("c3-03-two-asymptotes")
def _():
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    maxes(ax, (-14, 14), (-2.6, 2.6), xticks=[-12, 2, 12], yticks=[-1 / 3, 1 / 3],
          ytl=["$-1/3$", "$1/3$"])
    hline(ax, 1 / 3, C2)
    hline(ax, -1 / 3, C3)
    vline(ax, 2)
    for a, b in [(-14, 1.6), (2.4, 14)]:
        x = X(a, b, 2000)
        curve(ax, x, np.sqrt(x**2 + 2) / (3 * x - 6), C1,
              label=r"$\frac{\sqrt{x^2 + 2}}{3x - 6}$" if a < 0 else None)
    label(ax, 13.8, 1.0, r"$y = \frac{1}{3}$ για $x \to +\infty$", ha="right", fs=9)
    label(ax, -13.8, -0.8, r"$y = -\frac{1}{3}$ για $x \to -\infty$", ha="left", fs=9)
    ax.legend(loc="upper left", fontsize=9.5)
    save(fig, "c3-03-two-asymptotes")


@figure("c3-03-oblique")
def _():
    fig, ax = plt.subplots(figsize=(4.8, 4.0))
    maxes(ax, (-5, 5), (-6.5, 6.5), xticks=[-4, -2, 2, 4], yticks=[-4, -2, 2, 4])
    x = X(-5, 5)
    ax.plot(x, x, color=C2, lw=1.4, ls=(0, (5, 2.5)), label="πλάγια ασύμπτωτη $y = x$")
    for a, b in [(-5, -0.16), (0.16, 5)]:
        x = X(a, b)
        curve(ax, x, (x**2 + 1) / x, C1, label=r"$\frac{x^2 + 1}{x} = x + \frac{1}{x}$" if a < 0 else None)
    ax.legend(loc="lower right", fontsize=8.5)
    save(fig, "c3-03-oblique")


@figure("c3-04-epsilon-delta")
def _():
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    a, L, eps = 2, 5, 2
    lo, hi = np.sqrt(L - eps - 1), np.sqrt(L + eps - 1)  # sqrt2, sqrt6
    d = min(a - lo, hi - a)
    xt = [lo, a - d, a, a + d]
    maxes(ax, (0.5, 3.05), (1.0, 10.2), xticks=xt,
          xtl=[r"$\sqrt{2}$", r"$a - \delta$", "$a = 2$", r"$a + \delta$"],
          yticks=[L - eps, L, L + eps],
          ytl=[r"$L - \varepsilon$", "$L = 5$", r"$L + \varepsilon$"], grid=False)
    ax.axhspan(L - eps, L + eps, color=C2, alpha=0.12, lw=0, label=r"ζώνη $|f(x) - L| < \varepsilon$")
    ax.axvspan(a - d, a + d, color=C1, alpha=0.14, lw=0, label=r"$|x - a| < \delta$")
    for yv in (L - eps, L + eps):
        hline(ax, yv, C2, lw=1)
    for xv in (a - d, a + d):
        vline(ax, xv, C1, lw=1)
    x = X(0.6, 3.0)
    curve(ax, x, x**2 + 1, INK, lw=2, label="$f(x) = x^2 + 1$")
    seg(ax, (lo, 1.0), (lo, L - eps), INK2)
    dot(ax, lo, L - eps, False, INK2, ms=4)
    dot(ax, hi, L + eps, False, INK2, ms=4)
    dot(ax, a, L, True, INK, ms=5.5)
    ax.annotate("", xy=(a - d, 9.2), xytext=(a, 9.2),
                arrowprops=dict(arrowstyle="<->", color=C1, lw=1, mutation_scale=8))
    ax.annotate("", xy=(a + d, 9.2), xytext=(a, 9.2),
                arrowprops=dict(arrowstyle="<->", color=C1, lw=1, mutation_scale=8))
    label(ax, a - d / 2, 9.35, r"$\delta$", ha="center", va="bottom", fs=10)
    label(ax, a + d / 2, 9.35, r"$\delta$", ha="center", va="bottom", fs=10)
    note(ax, (lo + 0.02, 1.6), "αριστερά χωράει\nπερισσότερο, αλλά το $\\delta$\nτο ορίζει η στενή πλευρά",
         (0.62, 7.6), ha="left", fs=8.5)
    legend_below(ax, ncol=3, y=-0.1)
    save(fig, "c3-04-epsilon-delta")


@figure("c3-05-discontinuities")
def _():
    fig, axs = plt.subplots(1, 4, figsize=(10.6, 2.8))
    ax = axs[0]
    maxes(ax, (-0.5, 4), (-0.5, 6.5), xticks=[2], yticks=[4], grid=False)
    x = X(-0.5, 4)
    curve(ax, x, x + 2, C1)
    dot(ax, 2, 4, True, C1)
    ax.set_title("άρση ασυνέχειας\n(διορθώσιμη)", fontsize=9.5)
    ax = axs[1]
    maxes(ax, (-2, 2), (-1.6, 1.6), xticks=[], yticks=[-1, 1], grid=False)
    ax.plot([-2, 0], [-1, -1], color=C1)
    ax.plot([0, 2], [1, 1], color=C1)
    dot(ax, 0, -1, True, C1)
    dot(ax, 0, 1, True, C1)
    ax.set_title("άλμα\n(πεπερασμένο πήδημα)", fontsize=9.5)
    ax = axs[2]
    maxes(ax, (-2, 2), (-6, 6), xticks=[], yticks=[], grid=False)
    for s in (-1, 1):
        x = s * X(0.17, 2)
        curve(ax, x, 1 / x, C1)
    ax.set_title("άπειρη\n(δευτέρου είδους)", fontsize=9.5)
    ax = axs[3]
    maxes(ax, (-0.6, 0.6), (-1.4, 1.4), xticks=[], yticks=[], grid=False)
    t = X(1 / 0.6, 60, 30000)
    ax.plot(1 / t, np.sin(t), color=C1, lw=0.8)
    ax.plot(-1 / t, -np.sin(t), color=C1, lw=0.8)
    ax.set_title("ταλάντωση\n(δευτέρου είδους)", fontsize=9.5)
    fig.tight_layout(w_pad=1.5)
    save(fig, "c3-05-discontinuities")


@figure("c3-05-ivt")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.3))
    ax = axs[0]
    maxes(ax, (0.75, 2.2), (-2, 6), xticks=[1, 1.5, 2], xtl=["1", "1.5", "2"], yticks=[-1, 5])
    x = X(0.75, 2.15)
    curve(ax, x, x**3 - x - 1, C1, label="$f(x) = x^3 - x - 1$")
    dot(ax, 1, -1, False, C1)
    dot(ax, 2, 5, False, C1)
    seg(ax, (1, 0), (1, -1))
    seg(ax, (2, 0), (2, 5))
    r = 1.324718
    dot(ax, r, 0, False, C2, label=r"ρίζα $\approx 1.3247$")
    for m in (1.5, 1.25):
        dot(ax, m, m**3 - m - 1, True, C3, ms=5)
    ax.plot([], [], "o", mfc="white", mec=C3, mew=1.7, label="βήματα διχοτόμησης")
    ax.legend(loc="lower right", fontsize=8.5)
    ax.set_title("$f(1) < 0 < f(2)$ ⇒ ρίζα στο $(1, 2)$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-1.3, 1.3), (-5, 5), xticks=[-1, 1], yticks=[-1, 1])
    for s in (-1, 1):
        x = s * X(0.2, 1)
        curve(ax, x, 1 / x, C1)
    dot(ax, -1, -1, False, C1)
    dot(ax, 1, 1, False, C1)
    ax.set_title(r"$\frac{1}{x}$ στο $[-1, 1]$: όχι συνεχής ⇒ καμία ρίζα", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-05-ivt")


@figure("c3-06-squeeze")
def _():
    fig, ax = plt.subplots(figsize=(6.0, 3.3))
    maxes(ax, (-0.42, 0.42), (-0.18, 0.18), xticks=[-0.4, -0.2, 0.2, 0.4], yticks=[-0.1, 0.1])
    x = X(-0.41, 0.41, 400)
    curve(ax, x, x**2, C2, lw=1.4, ls=(0, (5, 2.5)), label="$x^2$")
    curve(ax, x, -(x**2), C3, lw=1.4, ls=(0, (1.5, 2)), label="$-x^2$")
    t = X(1 / 0.41, 400, 60000)
    xs = np.concatenate([-1 / t, 1 / t[::-1]])
    ax.plot(xs, xs**2 * np.sin(1 / xs), color=C1, lw=1.0, label=r"$x^2\sin\frac{1}{x}$")
    legend_below(ax, ncol=3, y=-0.1)
    save(fig, "c3-06-squeeze")


@figure("c3-06-sin-proof")
def _():
    fig, ax = plt.subplots(figsize=(5.2, 3.9))
    ax.set_aspect("equal")
    ax.axis("off")
    x0 = 0.75
    c, s, tn = np.cos(x0), np.sin(x0), np.tan(x0)
    tt = X(0, x0, 80)
    ax.fill([0, 1, c], [0, 0, s], color=C1, alpha=0.32, lw=0,
            label=r"τρίγωνο $OAP = \frac{\sin x}{2}$")
    ax.fill(np.cos(tt), np.sin(tt), color=C2, alpha=0.35, lw=0,
            label=r"+ κυκλικό τμήμα $=$ τομέας $\frac{x}{2}$")
    ax.fill(np.r_[1, 1, np.cos(tt[::-1])], np.r_[0, tn, np.sin(tt[::-1])], color=C3, alpha=0.3, lw=0,
            label=r"+ υπόλοιπο $=$ τρίγωνο $OAT = \frac{\tan x}{2}$")
    t = X(-0.05, PI / 2 + 0.05, 200)
    ax.plot(np.cos(t), np.sin(t), color=INK2, lw=1.2)
    ax.plot([0, 1.25], [0, 0], color=INK2, lw=1)
    ax.plot([0, 1.08], [0, 1.08 * tn], color=INK2, lw=1)
    ax.plot([1, 1], [0, tn], color=INK2, lw=1)
    ax.plot([c, c], [0, s], color=INK2, lw=1, ls=(0, (3, 2)))
    ax.plot([1, c], [0, s], color=INK2, lw=1)
    arc(ax, 0.2, 0, x0, arrow=False)
    label(ax, 0.23, 0.08, "$x$", fs=10)
    for (px, py, t_, ha) in [(0, 0, "$O$", "right"), (1, 0, "$A$", "left"), (c, s, "$P$", "right"),
                             (1, tn, "$T$", "left")]:
        dot(ax, px, py, False, INK, ms=4)
        label(ax, px + (0.04 if ha == "left" else -0.04), py + 0.04, t_, ha=ha, va="bottom")
    label(ax, c - 0.03, s / 2, r"$\sin x$", ha="right", fs=9, color=INK2)
    label(ax, 1.04, tn / 2, r"$\tan x$", fs=9, color=INK2)
    ax.set_xlim(-0.12, 1.75)
    ax.set_ylim(-0.08, 1.12)
    legend_below(ax, ncol=1, y=0.0)
    save(fig, "c3-06-sin-proof")


@figure("c3-06-e-limit")
def _():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    maxes(ax, (-30, 30), (0, 4.6), xticks=[-20, -10, 10, 20], yticks=[1, np.e], ytl=["1", "$e$"])
    hline(ax, np.e, C3)
    hline(ax, 1, MUTED, ls=(0, (1.5, 2.5)))
    x = X(0.05, 30, 2000)
    curve(ax, x, (1 + 1 / x) ** x, C1, label=r"$x \to +\infty$: ανεβαίνει προς το $e$")
    x = X(-30, -1.27, 2000)
    curve(ax, x, (1 + 1 / x) ** x, C2, ls=(0, (5, 2.5)), label=r"$x \to -\infty$: κατεβαίνει προς το $e$")
    label(ax, 29.5, 0.75, "όχι 1, παρόλο που η βάση → 1", ha="right", fs=8.5, color=INK2)
    legend_below(ax, ncol=2, y=-0.1)
    ax.set_title(r"$\left(1 + \frac{1}{x}\right)^x$", fontsize=10, loc="left")
    save(fig, "c3-06-e-limit")


@figure("c3-06-growth")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.2))
    ax = axs[0]
    maxes(ax, (0, 6.2), (0, 260), xticks=[2, 4, 6], yticks=[100, 200])
    x = X(0, 6.1)
    curve(ax, x, x**3, C2, ls=(0, (5, 2.5)), label="$x^3$")
    curve(ax, x, np.exp(x), C1, label="$e^x$")
    dot(ax, 4.5364, 4.5364**3, False, INK, ms=5)
    note(ax, (4.5364, 93.4), r"$x \approx 4.54$: η $e^x$ περνά μπροστά", (0.3, 170), fs=8.5)
    ax.legend(loc="upper left", fontsize=9, bbox_to_anchor=(0.06, 1.0))
    ax.set_title(r"$x^n \ll e^x$: τελικά κερδίζει η $e^x$", fontsize=10)
    ax = axs[1]
    maxes(ax, (0, 40), (-2.5, 7), xticks=[10, 20, 30], yticks=[2, 4, 6])
    x = X(0.03, 40, 2000)
    curve(ax, x, np.sqrt(x), C2, ls=(0, (5, 2.5)), label=r"$\sqrt{x}$")
    curve(ax, x, np.log(x), C1, label=r"$\ln x$")
    ax.legend(loc="upper left", fontsize=9, bbox_to_anchor=(0.06, 1.0))
    ax.set_title(r"$\ln x \ll x^n$: ακόμη και $\ln x < \sqrt{x}$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-06-growth")


# =======================================================================
# Chapter 4 — Παράγωγος
# =======================================================================
@figure("c4-01-secants")
def _():
    fig, ax = plt.subplots(figsize=(5.8, 4.0))
    maxes(ax, (-0.6, 3.4), (-1.5, 9.8), xticks=[1, 1.4, 2, 3], xtl=["1", "1.4", "2", "3"], yticks=[1])
    x = X(-0.6, 3.3)
    curve(ax, x, x**2, C1, label="$y = x^2$")
    shades = ["#c9c8c2", "#a6a59f", "#77766f"]
    for q, col in zip([3, 2, 1.4], shades):
        m = q + 1
        ax.plot(x, 1 + m * (x - 1), color=col, lw=1.3)
        dot(ax, q, q**2, True, col, ms=5)
    ax.plot([], [], color=shades[1], lw=1.3, label=r"τέμνουσες $PQ$ καθώς $Q \to P$")
    curve(ax, x, 2 * x - 1, C2, lw=2.2, label="εφαπτομένη $y = 2x - 1$")
    dot(ax, 1, 1, False, INK)
    label(ax, 0.92, 1.45, "$P$", ha="right")
    label(ax, 3.06, 8.6, "$Q$", fs=9, color=INK2)
    ax.legend(loc="lower right", fontsize=8.5)
    save(fig, "c4-01-secants")


@figure("c4-01-tangent-traps")
def _():
    fig, axs = plt.subplots(1, 3, figsize=(10.4, 3.3))
    ax = axs[0]
    maxes(ax, (-2.6, 2.1), (-10, 6), xticks=[-2, 1], yticks=[-8, 1])
    x = X(-2.6, 2.05)
    curve(ax, x, x**3, C1, label="$y = x^3$")
    curve(ax, x, 3 * x - 2, C2, lw=1.5, ls=(0, (5, 2.5)), label="εφ. στο $(1, 1)$")
    dot(ax, 1, 1, False, C2, ms=5)
    dot(ax, -2, -8, True, C2, ms=5)
    note(ax, (-2, -8), "ξανατέμνει\nστο $(-2, -8)$", (-1.7, -3.2), fs=8.5)
    ax.legend(loc="upper left", fontsize=8.5)
    ax.set_title("τέμνει την καμπύλη και αλλού", fontsize=10)
    ax = axs[1]
    maxes(ax, (-2.2, 2.2), (-1.8, 1.8), xticks=[-1, 1], yticks=[-1, 1])
    x = X(-2.2, 2.2, 2000)
    curve(ax, x, np.cbrt(x), C1, label=r"$y = \sqrt[3]{x}$")
    ax.plot([0, 0], [-1.8, 1.8], color=C2, lw=2.2, label="εφαπτομένη $x = 0$", zorder=4)
    ax.legend(loc="upper left", fontsize=8.5)
    ax.set_title("κατακόρυφη εφαπτομένη", fontsize=10)
    ax = axs[2]
    maxes(ax, (-2, 2), (-0.8, 2.2), xticks=[-1, 1], yticks=[1])
    x = X(-2, 2)
    curve(ax, x, np.abs(x), C1, label="$y = |x|$")
    dot(ax, 0, 0, False, C2, ms=5)
    note(ax, (0.03, 0.05), "γωνία: καμία\nεφαπτομένη", (0.55, 1.75), fs=8.5)
    ax.legend(loc="upper left", fontsize=8.5)
    ax.set_title("δεν υπάρχει εφαπτομένη", fontsize=10)
    fig.tight_layout(w_pad=2)
    save(fig, "c4-01-tangent-traps")


@figure("c4-02-nondiff")
def _():
    fig, axs = plt.subplots(1, 4, figsize=(10.6, 2.9))
    specs = [
        ("γωνία: $|x|$", lambda x: np.abs(x), (-1.6, 1.8)),
        ("ακίδα: $x^{2/3}$", lambda x: np.cbrt(x**2), (-0.5, 1.8)),
        (r"κατακόρυφη εφ.: $\sqrt[3]{x}$", np.cbrt, (-1.6, 1.6)),
    ]
    for ax, (ttl, f, yl) in zip(axs, specs):
        maxes(ax, (-1.6, 1.6), yl, xticks=[], yticks=[], grid=False)
        x = X(-1.6, 1.6, 3000)
        curve(ax, x, f(x), C1)
        dot(ax, 0, 0, False, C2, ms=5)
        ax.set_title(ttl, fontsize=9.5)
    ax = axs[3]
    maxes(ax, (-1.6, 2.4), (-1.8, 2.4), xticks=[-1, 1, 2], yticks=[], grid=False)
    for k in range(-1, 3):
        a, b = max(k, -1.6), min(k + 1, 2.4)
        ax.plot([a, b], [k, k], color=C1)
        if k >= -1:
            dot(ax, k, k, False, C1, ms=4.5)
        if k + 1 <= 2.4:
            dot(ax, k + 1, k, True, C1, ms=4.5)
    ax.set_title("ασυνέχεια: $[x]$", fontsize=9.5)
    fig.tight_layout(w_pad=1.5)
    save(fig, "c4-02-nondiff")


@figure("c4-02-piecewise")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.3))
    ax = axs[0]
    maxes(ax, (-1.6, 2.6), (-1, 4.4), xticks=[1], yticks=[1])
    x = X(-1.6, 1)
    curve(ax, x, x**2, C1, label=r"$x^2$, $x \leq 1$")
    x = X(1, 2.6)
    curve(ax, x, 2 * x - 1, C2, label=r"$2x - 1$, $x > 1$")
    dot(ax, 1, 1, False, INK, ms=5)
    ax.legend(loc="upper left", fontsize=8.5)
    ax.set_title("συνεχής + ίσες πλευρικές ⇒ παραγωγίσιμη", fontsize=10)
    ax = axs[1]
    maxes(ax, (-0.6, 2.4), (0, 6), xticks=[1], yticks=[3])
    x = X(-0.6, 1)
    curve(ax, x, x**2 + 2, C1, label=r"$x^2 + 2$, $x \leq 1$")
    x = X(1, 2.4)
    curve(ax, x, x + 2, C2, label=r"$x + 2$, $x > 1$")
    curve(ax, X(1, 2.0), 2 * X(1, 2.0) + 1, C1, lw=1.2, ls=(0, (4, 2)))
    label(ax, 2.02, 5.0, "κλίση 2", fs=8.5, color=INK2)
    label(ax, 2.38, 3.95, "κλίση 1", ha="right", fs=8.5, color=INK2)
    dot(ax, 1, 3, False, INK, ms=5)
    ax.legend(loc="lower right", fontsize=8.5)
    ax.set_title("συνεχής, αλλά γωνία ⇒ όχι παραγωγίσιμη", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c4-02-piecewise")


@figure("c4-02-xsin")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.0))
    t = X(1 / 0.34, 300, 60000)
    xs = np.concatenate([-1 / t, 1 / t[::-1]])
    env = dict(lw=1.2, ls=(0, (4, 2.5)), color=MUTED)
    ax = axs[0]
    maxes(ax, (-0.35, 0.35), (-0.36, 0.36), xticks=[-0.2, 0.2], yticks=[-0.2, 0.2])
    x = X(-0.34, 0.34)
    ax.plot(x, np.abs(x), **env, label=r"$\pm|x|$")
    ax.plot(x, -np.abs(x), **env)
    ax.plot(xs, xs * np.sin(1 / xs), color=C1, lw=0.9, label=r"$x\sin\frac{1}{x}$")
    legend_below(ax)
    ax.set_title("συνεχής, όχι παραγωγίσιμη στο 0", fontsize=10)
    ax = axs[1]
    maxes(ax, (-0.35, 0.35), (-0.12, 0.12), xticks=[-0.2, 0.2], yticks=[-0.1, 0.1])
    ax.plot(x, x**2, **env, label=r"$\pm x^2$")
    ax.plot(x, -(x**2), **env)
    ax.plot(xs, xs**2 * np.sin(1 / xs), color=C1, lw=0.9, label=r"$x^2\sin\frac{1}{x}$")
    legend_below(ax)
    ax.set_title("παραγωγίσιμη στο 0, $f'(0) = 0$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c4-02-xsin")


@figure("c4-03-sin-derivative")
def _():
    fig, axs = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=False)
    xt, xl = pi_ticks(0, 2 * PI, 0.5)
    pts = [0, PI / 2, PI, 3 * PI / 2, 2 * PI]
    ax = axs[0]
    maxes(ax, (-0.3, 2 * PI + 0.4), (-1.5, 1.5), xticks=xt[1:], xtl=xl[1:], yticks=[-1, 1])
    x = X(-0.3, 2 * PI + 0.3)
    curve(ax, x, np.sin(x), C1, label=r"$f(x) = \sin x$")
    for p in pts:
        m = np.cos(p)
        h = 0.45
        ax.plot([p - h, p + h], [np.sin(p) - m * h, np.sin(p) + m * h], color=C2, lw=1.6)
        dot(ax, p, np.sin(p), False, C2, ms=4.5)
    ax.plot([], [], color=C2, lw=1.6, label="εφαπτομένες: κλίσεις $1, 0, -1, 0, 1$")
    ax.legend(loc="upper right", fontsize=8.5)
    ax = axs[1]
    maxes(ax, (-0.3, 2 * PI + 0.4), (-1.5, 1.5), xticks=xt[1:], xtl=xl[1:], yticks=[-1, 1])
    curve(ax, x, np.cos(x), C2, label=r"$f'(x) = \cos x$")
    for p in pts:
        dot(ax, p, np.cos(p), False, C2, ms=4.5)
    ax.legend(loc="lower right", fontsize=8.5)
    for p in pts:
        for a in axs:
            a.axvline(p, color=GRID, lw=1.0, zorder=0)
    fig.tight_layout(h_pad=1.5)
    save(fig, "c4-03-sin-derivative")


@figure("c4-05-circle-implicit")
def _():
    fig, ax = plt.subplots(figsize=(5.2, 4.6))
    maxes(ax, (-7, 10), (-7.5, 7.5), xticks=[-5, 3, 5], yticks=[-5, -4, 4, 5], equal=True)
    t = X(0, 2 * PI, 300)
    ax.plot(5 * np.cos(t), 5 * np.sin(t), color=C1, label=r"$x^2 + y^2 = 25$")
    x = X(-0.5, 9)
    ax.plot(x, 4 - 0.75 * (x - 3), color=C2, lw=1.6, label=r"στο $(3, 4)$: $y' = -\frac{3}{4}$")
    ax.plot(x, -4 + 0.75 * (x - 3), color=C3, lw=1.6, ls=(0, (5, 2.5)), label=r"στο $(3, -4)$: $y' = \frac{3}{4}$")
    dot(ax, 3, 4, False, C2, ms=5)
    dot(ax, 3, -4, False, C3, ms=5)
    for p, horiz in [((0, 5), True), ((0, -5), True), ((5, 0), False), ((-5, 0), False)]:
        if horiz:
            ax.plot([p[0] - 1.6, p[0] + 1.6], [p[1], p[1]], color=C4, lw=1.4)
        else:
            ax.plot([p[0], p[0]], [p[1] - 1.6, p[1] + 1.6], color=C4, lw=1.4)
        dot(ax, *p, False, C4, ms=4.5)
    ax.plot([], [], color=C4, lw=1.4, label="οριζόντιες / κατακόρυφες εφ.")
    legend_below(ax, ncol=2, y=-0.04)
    save(fig, "c4-05-circle-implicit")


@figure("c4-05-folium")
def _():
    fig, ax = plt.subplots(figsize=(4.8, 4.6))
    maxes(ax, (-3, 3.2), (-3, 3.2), xticks=[-2, 1.5, 3], xtl=["$-2$", "$3/2$", "$3$"],
          yticks=[-2, 1.5, 3], ytl=["$-2$", "$3/2$", "$3$"], equal=True)
    g = np.linspace(-3.2, 3.4, 900)
    Xg, Yg = np.meshgrid(g, g)
    ax.contour(Xg, Yg, Xg**3 + Yg**3 - 3 * Xg * Yg, levels=[0], colors=[C1], linewidths=2)
    ax.plot([], [], color=C1, label=r"$x^3 + y^3 = 3xy$")
    x = X(-1, 3.2)
    ax.plot(x, 3 - x, color=C2, lw=1.6, label=r"εφ. στο $(\frac{3}{2}, \frac{3}{2})$: $y' = -1$")
    x = X(-3, 2)
    ax.plot(x, -1 - x, color=MUTED, lw=1.1, ls=(0, (4, 2.5)), label="ασύμπτωτη $x + y + 1 = 0$")
    dot(ax, 1.5, 1.5, False, C2, ms=5)
    ax.legend(loc="lower left", fontsize=8, bbox_to_anchor=(-0.02, -0.02))
    save(fig, "c4-05-folium")


@figure("c4-06-inverse-slopes")
def _():
    fig, ax = plt.subplots(figsize=(5.0, 4.8))
    maxes(ax, (-3, 5.4), (-3, 5.4), xticks=[1, 3], yticks=[1, 3], equal=True)
    ax.plot([-3, 5.3], [-3, 5.3], color=INK2, lw=1, ls=(0, (1.5, 2)), label="$y = x$")
    t = X(-1.65, 1.5)
    f = t**3 + t + 1
    curve(ax, t, f, C1, label="$f(x) = x^3 + x + 1$")
    curve(ax, f, t, C2, ls=(0, (5, 2.5)), label="$f^{-1}$")
    h = 0.45
    ax.plot([1 - h, 1 + h], [3 - 4 * h, 3 + 4 * h], color=C1, lw=1.3, zorder=3)
    ax.plot([3 - 4 * h, 3 + 4 * h], [1 - h, 1 + h], color=C2, lw=1.3, zorder=3)
    dot(ax, 1, 3, False, C1, ms=5)
    dot(ax, 3, 1, False, C2, ms=5)
    label(ax, 1.25, 3.0, "κλίση $f'(1) = 4$", fs=8.5)
    label(ax, 3.3, 1.55, r"κλίση $(f^{-1})'(3) = \frac{1}{4}$", fs=8.5, ha="center", va="bottom")
    ax.legend(loc="upper left", fontsize=8.5)
    save(fig, "c4-06-inverse-slopes")


# =======================================================================
# Ασκήσεις Φυλλαδίων (09) — Κεφάλαια 2 και 3
# =======================================================================
@figure("c2-09-abs-graphs")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.8, 3.3))
    ax = axs[0]
    maxes(ax, (-3, 2.2), (-6, 9.5), xticks=[-1, 1], yticks=[1, 5])
    x = X(-3, 2.1)
    curve(ax, x, np.abs(x) + 3 * x + 1, C1)
    dot(ax, 0, 1, False, C1, ms=5)
    dot(ax, -0.5, 0, False, C2, ms=5)
    label(ax, -2.9, 7.9, "$x < 0$: $2x + 1$\n$x \\geq 0$: $4x + 1$", fs=8.5, va="center")
    note(ax, (0.02, 1.05), "γωνία στο $(0, 1)$", (0.35, -2.3), fs=8.5)
    note(ax, (-0.52, 0.1), r"ρίζα $-\frac{1}{2}$", (-2.6, 2.6), fs=8.5)
    ax.set_title(r"(α) $f(x) = |x| + 3x + 1$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-3, 6.2), (-4.5, 13.5), xticks=[-1, 2, 5], yticks=[-3, 9])
    x = X(-3, 6.1)
    curve(ax, x, 3 * np.abs(x - 2) - np.abs(x + 1), C1)
    dot(ax, -1, 9, False, C1, ms=5)
    dot(ax, 2, -3, False, C1, ms=5)
    for r in (1.25, 3.5):
        dot(ax, r, 0, False, C2, ms=5)
    label(ax, -0.7, 9.6, "$(-1, 9)$", fs=8.5, va="bottom")
    label(ax, 2.25, -3.3, "ελάχιστο $(2, -3)$", fs=8.5, va="top")
    label(ax, -2.8, 7.2, "$7 - 2x$", fs=8.5)
    label(ax, 0.95, 3.2, "$5 - 4x$", fs=8.5)
    label(ax, 4.3, -2.0, "$2x - 7$", fs=8.5)
    ax.set_title(r"(β) $g(x) = 3|x - 2| - |x + 1|$", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c2-09-abs-graphs")


@figure("c2-09-sin-sum")
def _():
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    xt, xl = pi_ticks(-2 * PI, 2 * PI, 0.5)
    maxes(ax, (-2 * PI - 0.2, 2 * PI + 0.3), (-2.3, 2.9), xticks=xt, xtl=xl, yticks=[-1, 1])
    x = X(-2 * PI - 0.2, 2 * PI + 0.2, 2000)
    curve(ax, x, np.sin(x) + np.sin(2 * x), C1, label=r"$f(x) = \sin x + \sin 2x$")
    for z in (0, 2 * PI / 3, PI, 4 * PI / 3, 2 * PI):
        dot(ax, z, 0, False, C2, ms=4.5)
    dot(ax, PI / 2, 1, False, C3, ms=5.5)
    dot(ax, 3 * PI / 2, -1, False, C3, ms=5.5)
    note(ax, (PI / 2 + 0.05, 1.0), r"$f(\frac{\pi}{2}) = 1$", (2.4, 1.95), fs=8.5)
    note(ax, (3 * PI / 2, -1.05), r"$f(\frac{\pi}{2} + \pi) = -1$", (3.2, -2.05), fs=8.5)
    ax.annotate("", xy=(2 * PI, 2.6), xytext=(0, 2.6),
                arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.9, mutation_scale=8))
    label(ax, 1.25 * PI, 2.65, r"$T = 2\pi$", ha="center", va="bottom", fs=9, color=INK2)
    legend_below(ax, ncol=1, y=-0.09)
    save(fig, "c2-09-sin-sum")


@figure("c3-09-rational")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(7.8, 3.3))
    ax = axs[0]
    maxes(ax, (-5, 5), (-4, 4), xticks=[-2, 2], yticks=[-2, 2])
    vline(ax, -2)
    vline(ax, 2)
    for a, b in [(-5, -2.03), (-1.97, 1.97), (2.03, 5)]:
        x = X(a, b)
        curve(ax, x, x / (x**2 - 4), C1)
    label(ax, 2.2, 3.4, r"$2^+$: $+\infty$", fs=8.5)
    label(ax, 1.8, -3.4, r"$2^-$: $-\infty$", fs=8.5, ha="right")
    ax.set_title(r"$\frac{x}{x^2 - 4}$: ασύμπτωτες $x = \pm 2$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-9, 10), (-1.2, 1.2), xticks=[-6, 6], yticks=[-1, 1], xlabel="$y$", ylabel="")
    vline(ax, 6)
    for a, b in [(-9, 5.2), (6.8, 10)]:
        x = X(a, b)
        curve(ax, x, 1 / (x - 6), C1)
    dot(ax, -6, -1 / 12, True, C1)
    note(ax, (-6, -0.06), r"τρύπα $(-6, -\frac{1}{12})$", (-8.6, 0.65), fs=8.5)
    ax.set_title(r"$\frac{y + 6}{y^2 - 36} = \frac{1}{y - 6}$ ($y \neq -6$)", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-09-rational")


@figure("c3-09-piecewise")
def _():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    maxes(ax, (-3.5, 4.3), (-0.6, 5.2), xticks=[-1, 2], yticks=[1, 2])
    vline(ax, 2)
    ax.plot([-3.5, -1], [2, 2], color=C1)
    dot(ax, -1, 2, False, C1)
    ax.plot([-1, 0], [1, 0], color=C1)
    dot(ax, -1, 1, True, C1)
    x = X(0, 1.62)
    curve(ax, x, x / (2 - x), C1)
    dot(ax, 0, 0, True, C1)
    ax.plot([2, 4.3], [1, 1], color=C1)
    dot(ax, 2, 1, False, C1)
    note(ax, (-1, 1.95), r"$x \to -1^-$: $2$", (-3.3, 3.4), fs=8.5)
    note(ax, (-1, 1.0), r"$x \to -1^+$: $1$", (-3.3, 0.6), fs=8.5)
    note(ax, (0.03, 0.06), "όριο $0$, αλλά\n$f(0)$ δεν ορίζεται", (0.55, 2.4), fs=8.5)
    label(ax, 2.25, 4.6, r"$x \to 2^-$: $+\infty$", fs=8.5)
    label(ax, 2.25, 1.35, r"$x \to 2^+$: $1$", fs=8.5)
    save(fig, "c3-09-piecewise")


@figure("c3-09-squeeze-cos")
def _():
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    xt, xl = pi_ticks(-PI / 2, PI / 2, 0.5)
    maxes(ax, (-PI / 2 - 0.1, PI / 2 + 0.15), (-1.7, 1.4), xticks=xt, xtl=xl, yticks=[1])
    x = X(-PI / 2 + 0.001, PI / 2 - 0.001, 1500)
    lo, hi = 1 - x**2, np.cos(x)
    ax.fill_between(x, lo, hi, color=C1, alpha=0.12, lw=0)
    curve(ax, x, hi, C2, lw=1.5, ls=(0, (5, 2.5)), label=r"$\cos x$")
    curve(ax, x, lo, C3, lw=1.5, ls=(0, (1.5, 2)), label=r"$1 - x^2$")
    curve(ax, x, lo + (hi - lo) * (0.5 + 0.5 * np.sin(14 * x)), C1, lw=1.3, label="μια πιθανή $f$")
    dot(ax, 0, 1, False, INK2, ms=5)
    note(ax, (-0.04, 1.0), r"και τα δύο φράγματα $\to 1$", (-1.55, 1.24), fs=8.5)
    legend_below(ax, ncol=3, y=-0.1)
    save(fig, "c3-09-squeeze-cos")


@figure("c3-09-c4-jump")
def _():
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    maxes(ax, (-2.3, 2.3), (-3.2, 3.2), xticks=[-1, 1], yticks=[])
    hline(ax, 1, color=GRID, ls="-", lw=0.7)
    hline(ax, -1, color=GRID, ls="-", lw=0.7)
    x = X(0.0, 2.3)
    curve(ax, x[1:], x[1:]**2 - 1, C1)
    x = X(-2.3, 0.0)
    curve(ax, x[:-1], 1 - x[:-1]**2, C1)
    dot(ax, 0, -1, True, C1)
    dot(ax, 0, 1, True, C1)
    dot(ax, 1, 0, False, C1, ms=4.5)
    dot(ax, -1, 0, False, C1, ms=4.5)
    note(ax, (0.06, 1.0), r"$x \to 0^-$: $1$", (0.45, 2.2), fs=8.5)
    note(ax, (0.06, -1.0), r"$x \to 0^+$: $-1$", (0.55, -2.3), fs=8.5)
    label(ax, 1.3, -1.4, r"$x^2 - 1$ ($x > 0$)", fs=9, color=C1)
    label(ax, -0.9, 2.2, r"$1 - x^2$ ($x < 0$)", fs=9, color=C1, ha="right")
    save(fig, "c3-09-c4-jump")


@figure("c3-09-c4-types")
def _():
    fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.0))
    ax = axs[0]
    maxes(ax, (-0.5, 4.5), (-4, 4.5), xticks=[2], yticks=[3])
    vline(ax, 2)
    for a, b in [(-0.5, 1.75), (2.25, 4.5)]:
        x = X(a, b)
        curve(ax, x, 1 / (x - 2), C1)
    dot(ax, 2, 3, False, C1)
    ax.set_title(r"(i) $g$: άπειρη (δευτέρου είδους)", fontsize=9.5)
    ax = axs[1]
    maxes(ax, (-1.2, 3.4), (-0.5, 5), xticks=[1], yticks=[2, 4])
    ax.plot([-1.2, 1], [1.8, 4], color=C1)
    ax.plot([1, 3.4], [2, -0.4], color=C1)
    dot(ax, 1, 4, False, C1)
    dot(ax, 1, 2, True, C1)
    seg(ax, (1, 2.15), (1, 3.85))
    label(ax, 1.15, 3.0, "πήδημα $2$", fs=8.5, color=INK2)
    ax.set_title(r"(ii) $h$: πεπερασμένο πήδημα", fontsize=9.5)
    ax = axs[2]
    maxes(ax, (-0.5, 6), (-0.5, 3.6), xticks=[3], yticks=[2])
    x = X(-0.5, 6)
    curve(ax, x, np.abs(x - 3), C1)
    dot(ax, 3, 0, True, C1)
    dot(ax, 3, 2, False, C1)
    ax.set_title(r"(iii) $F$: διορθώσιμη", fontsize=9.5)
    fig.tight_layout(w_pad=2.5)
    save(fig, "c3-09-c4-types")


# =======================================================================
# Mock midterm (Δοκιμαστική Ενδιάμεση Εξέταση) — names c?-mt-*
# =======================================================================
@figure("c1-mt-circle")
def _():
    fig, ax = plt.subplots(figsize=(4.8, 4.6))
    maxes(ax, (-2.2, 5.3), (-4.2, 3.3), xticks=[2, 4], yticks=[-2, 2], equal=True)
    t = X(0, 2 * PI, 300)
    r = np.sqrt(5)
    ax.plot(2 + r * np.cos(t), -1 + r * np.sin(t), color=C1,
            label=r"$(x - 2)^2 + (y + 1)^2 = 5$")
    x = X(-1.6, 1.6, 10)
    ax.plot(x, 2 * x, color=C2, label=r"εφαπτομένη $y = 2x$")
    ax.plot([0, 2], [0, -1], color=INK2, lw=1.4, label=r"ακτίνα, κλίση $-\frac{1}{2}$")
    right_angle(ax, (0, 0), (2, -1), (1, 2), 0.32)
    dot(ax, 2, -1, False, INK, ms=5)
    label(ax, 2.15, -1.3, r"$K(2, -1)$", fs=9)
    dot(ax, 0, 0, False, INK, ms=5)
    ax.legend(loc="upper right", fontsize=8.5)
    save(fig, "c1-mt-circle")


@figure("c3-mt-xsin")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.3))
    ax = axs[0]
    maxes(ax, (-0.42, 0.42), (-0.45, 0.45), xticks=[-0.2, 0.2], yticks=[-0.3, 0.3])
    x = X(-0.42, 0.42, 6000)
    x = x[np.abs(x) > 1e-4]
    curve(ax, x, np.abs(x), C2, lw=1.3, ls=(0, (5, 2.5)), label=r"$\pm|x|$")
    curve(ax, x, -np.abs(x), C2, lw=1.3, ls=(0, (5, 2.5)))
    curve(ax, x, x * np.sin(1 / x), C1, lw=1.2, label=r"$x\sin\frac{1}{x}$")
    ax.set_title(r"$x \to 0$: παρεμβολή, όριο $0$", fontsize=10)
    legend_below(ax, ncol=2, y=-0.08)
    ax = axs[1]
    maxes(ax, (0, 20.5), (0, 1.25), xticks=[5, 10, 15, 20], yticks=[0.5, 1])
    hline(ax, 1)
    x = X(0.16, 20.5, 4000)
    curve(ax, x, x * np.sin(1 / x), C1, label=r"$x\sin\frac{1}{x} = \frac{\sin(1/x)}{1/x}$")
    ax.set_title(r"$x \to +\infty$: $\frac{\sin t}{t}$ με $t = \frac{1}{x} \to 0$, όριο $1$", fontsize=10)
    legend_below(ax, ncol=1, y=-0.08)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-mt-xsin")


@figure("c3-mt-jump-hole")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.2))
    ax = axs[0]
    maxes(ax, (-3.3, 3.3), (-1.5, 1.5), xticks=[], yticks=[-1, 1])
    x = X(0.0, 3.3)[1:]
    curve(ax, x, np.cos(x), C1)
    x = X(-3.3, 0.0)[:-1]
    curve(ax, x, -np.cos(x), C1)
    dot(ax, 0, 1, True, C1)
    dot(ax, 0, -1, True, C1)
    note(ax, (0.06, 1.0), r"$x \to 0^+$: $1$", (0.7, 1.32), fs=8.5)
    note(ax, (0.06, -1.0), r"$x \to 0^-$: $-1$", (0.7, -1.3), fs=8.5)
    ax.set_title(r"$h_1 = \frac{|x|}{x}\cos x$: πήδημα μήκους $2$", fontsize=10)
    ax = axs[1]
    maxes(ax, (-3.3, 3.3), (-0.4, 1.9), xticks=[], yticks=[1])
    x = X(-3.3, 3.3)
    curve(ax, x, np.sin(np.abs(x)), C1)
    dot(ax, 0, 0, True, C1)
    note(ax, (0.05, 0.03), "τρύπα: όριο $0$ και\nαπό τις δύο πλευρές", (0.45, 1.6), fs=8.5)
    ax.set_title(r"$h_2 = \frac{|x|}{x}\sin x = \sin|x|$: διορθώσιμη", fontsize=10)
    fig.tight_layout(w_pad=3)
    save(fig, "c3-mt-jump-hole")


# -- 08 - Ασκήσεις, Μέρος Λ: σύνολο τιμών σε περιορισμένο πεδίο --------
def vbar(ax, x, a, b, a_open, b_open, color, lw=4.5, a_inf=False, b_inf=False,
         ls="-"):
    """Vertical interval [a, b] drawn at abscissa x (a range on the y-axis)."""
    ax.plot([x, x], [a, b], color=color, lw=lw, ls=ls, solid_capstyle="butt",
            zorder=3, clip_on=False)
    for v, op, inf, mk in ((a, a_open, a_inf, "v"), (b, b_open, b_inf, "^")):
        if inf:
            ax.plot([x], [v], mk, color=color, ms=7, zorder=3, clip_on=False)
        else:
            dot(ax, x, v, op, color)


@figure("c2-08-pole-range")
def _():
    fig, ax = plt.subplots(figsize=(6.0, 4.2))
    maxes(ax, (-2.2, 5.0), (-6.5, 7.5), xticks=[2, 4], yticks=[-0.5, 1, 2.5],
          ytl=["", "$1$", r"$\frac{5}{2}$"])
    vline(ax, 2)
    hline(ax, 1)
    xa = X(-2.2, 5.0)
    g = lambda x: (x + 1) / (x - 2)
    x = X(4, 5.0)
    curve(ax, x, g(x), MUTED, lw=1.2, ls=(0, (4, 2.5)))
    for a, b in [(0, 1.985), (2.015, 4)]:
        x = X(a, b)
        curve(ax, x, g(x), C1)
    dot(ax, 0, -0.5, False, C1)
    dot(ax, 4, 2.5, False, C1)
    vbar(ax, -0.75, -6.5, -0.5, False, False, C2, a_inf=True)
    vbar(ax, -0.75, 2.5, 7.5, False, False, C2, b_inf=True)
    vbar(ax, -1.6, -0.5, 2.5, False, False, MUTED, lw=2.2)
    label(ax, -1.6, 3.2, "$[g(0), g(4)]$\nλάθος", ha="center", va="bottom", fs=8.5,
          color=INK2)
    label(ax, -0.62, 5.6, "$R$", fs=10, color=C2)
    label(ax, 2.12, -6.0, "$x = 2$", fs=8.5, color=INK2)
    label(ax, 4.95, 1.35, "$y = 1$", ha="right", fs=8.5, color=INK2)
    label(ax, 4.1, 2.5, r"$(4, \frac{5}{2})$", fs=8.5, va="bottom")
    label(ax, 0.12, -0.75, r"$(0, -\frac{1}{2})$", fs=8.5, va="top")
    ax.set_title(r"$g(x) = \frac{x + 1}{x - 2}$ στο $[0, 4]$, $x \neq 2$", fontsize=10)
    save(fig, "c2-08-pole-range")


@figure("c2-08-sin-range")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.4))
    cases = [
        (PI / 6, 3 * PI / 4, False, False, (0.5, 1, False, False),
         r"(α) $\sin x$ στο $[\frac{\pi}{6}, \frac{3\pi}{4}]$",
         [0.5, np.sqrt(2) / 2, 1], [r"$\frac{1}{2}$", r"$\frac{\sqrt{2}}{2}$", "$1$"]),
        (PI / 3, 7 * PI / 6, True, True, (-0.5, 1, True, False),
         r"(β) $\sin x$ στο $(\frac{\pi}{3}, \frac{7\pi}{6})$",
         [-0.5, np.sqrt(3) / 2, 1], [r"$-\frac{1}{2}$", "", "$1$"]),
    ]
    for ax, (a, b, ao, bo, rng, title, yt, ytl) in zip(axs, cases):
        xt, xl = [a, PI / 2, b], None
        names = {PI / 6: r"$\frac{\pi}{6}$", 3 * PI / 4: r"$\frac{3\pi}{4}$",
                 PI / 3: r"$\frac{\pi}{3}$", 7 * PI / 6: r"$\frac{7\pi}{6}$",
                 PI / 2: r"$\frac{\pi}{2}$"}
        xl = [names[v] for v in xt]
        maxes(ax, (-0.75, 4.3), (-1.3, 1.45), xticks=xt, xtl=xl, yticks=yt, ytl=ytl)
        x = X(-0.3, 4.2)
        curve(ax, x, np.sin(x), MUTED, lw=1.2, ls=(0, (4, 2.5)))
        x = X(a, b)
        curve(ax, x, np.sin(x), C1)
        dot(ax, a, np.sin(a), ao, C1)
        dot(ax, b, np.sin(b), bo, C1)
        dot(ax, PI / 2, 1, False, C3, ms=5.5)
        lo, hi, lo_o, hi_o = rng
        vbar(ax, -0.4, lo, hi, lo_o, hi_o, C2)
        label(ax, -0.62, (lo + hi) / 2, "$R$", ha="right", fs=10, color=C2)
        ax.set_title(title, fontsize=10)
    note(axs[0], (PI / 2, 1.0), "μέγιστο μέσα\nστο διάστημα", (2.35, 1.25), fs=8.5)
    note(axs[1], (7 * PI / 6, -0.5), r"$-\frac{1}{2}$ δεν πιάνεται", (2.35, -1.1), fs=8.5)
    fig.tight_layout(w_pad=3)
    save(fig, "c2-08-sin-range")


@figure("c2-08-piecewise-range")
def _():
    fig, ax = plt.subplots(figsize=(5.6, 3.9))
    maxes(ax, (-2.9, 2.5), (-0.6, 4.6), xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4])
    x = X(-2, -1)
    curve(ax, x, -x, C1)
    x = X(-1, 1)
    curve(ax, x, x**2, C1)
    x = X(1, 2)
    curve(ax, x, x + 2, C1)
    dot(ax, -2, 2, False, C1)
    dot(ax, -1, 1, False, C1)
    dot(ax, 1, 1, False, C1)
    dot(ax, 1, 3, True, C1)
    dot(ax, 2, 4, True, C1)
    for yv in (2, 3, 4):
        hline(ax, yv, lw=0.9)
    vbar(ax, -2.55, 0, 2, False, False, C2)
    vbar(ax, -2.55, 3, 4, True, True, C2)
    label(ax, -2.4, 2.55, "$R$", fs=10, color=C2)
    label(ax, -2.4, 0.9, "$[0, 2]$", fs=8.5, color=INK2)
    label(ax, -2.4, 3.5, "$(3, 4)$", fs=8.5, color=INK2)
    note(ax, (1.0, 3.0), "το $3$ δεν πιάνεται", (1.25, 2.3), fs=8.5)
    label(ax, -1.45, 1.8, "$-x$", fs=9)
    label(ax, 0.05, 0.45, "$x^2$", fs=9)
    label(ax, 1.62, 3.15, "$x + 2$", fs=9)
    save(fig, "c2-08-piecewise-range")


# =======================================================================
# CHAPTER 5 — Εφαρμογές των Παραγώγων
# =======================================================================

@figure("c5-02-linapprox")
def _():
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    maxes(ax, (-0.3, 4.4), (-0.3, 2.7), xticks=[1, 3], xtl=["$a$", "$a + dx$"],
          yticks=[1, 2], ytl=["$f(a)$", "$L(a+dx)$"])
    x = X(0.05, 4.2)
    curve(ax, x, np.sqrt(x), C1)
    # tangent at a=1: L(x) = 1 + 0.5*(x-1)
    xt = X(0.1, 4.1)
    curve(ax, xt, 1 + 0.5 * (xt - 1), C2, lw=1.7)
    a, b = 1.0, 3.0
    fa, fb, lb = np.sqrt(a), np.sqrt(b), 1 + 0.5 * (b - a)
    seg(ax, (a, 0), (a, fa))
    seg(ax, (b, 0), (b, lb))
    seg(ax, (a, fa), (b, fa))
    dot(ax, a, fa, False, C1)
    dot(ax, b, fb, False, C1)
    dot(ax, b, lb, False, C2)
    # dy and Delta y brackets
    ax.annotate("", xy=(b + 0.14, fa), xytext=(b + 0.14, fb),
                arrowprops=dict(arrowstyle="<->", color=C1, lw=1.3))
    label(ax, b + 0.22, (fa + fb) / 2, r"$\Delta y$", color=C1, fs=9.5)
    ax.annotate("", xy=(b + 0.55, fa), xytext=(b + 0.55, lb),
                arrowprops=dict(arrowstyle="<->", color=C2, lw=1.3))
    label(ax, b + 0.63, (fa + lb) / 2, r"$dy$", color=C2, fs=9.5)
    label(ax, (a + b) / 2, fa - 0.14, r"$dx = \Delta x$", ha="center", fs=9, color=INK2)
    label(ax, 3.68, np.sqrt(3.68) - 0.14, r"$y = f(x)$", color=C1, fs=9.5)
    label(ax, 1.18, 1.50, r"$L(x) = f(a) + f'(a)(x-a)$", color=C2, fs=8.8, rotation=16)
    note(ax, (b, (fb + lb) / 2), "σφάλμα (κοίλη ⇒\nυπερεκτίμηση)", (1.45, 2.25), fs=8.5)
    save(fig, "c5-02-linapprox")


@figure("c5-04-rolle-mvt")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.5))
    # Left: Rolle
    ax = axs[0]
    maxes(ax, (-0.3, 4.3), (-0.3, 3.2), xticks=[0.6, 2.0, 3.4], xtl=["$a$", "$c$", "$b$"],
          yticks=[1.0], ytl=["$f(a)=f(b)$"])
    x = X(0.4, 3.6)
    y = 2.5 - 0.765 * (x - 2.0) ** 2
    curve(ax, x, y, C1)
    a, c, b = 0.6, 2.0, 3.4
    fa = 2.5 - 0.765 * (a - 2.0) ** 2
    seg(ax, (a, 0), (a, fa))
    seg(ax, (b, 0), (b, fa))
    seg(ax, (c, 0), (c, 2.5))
    seg(ax, (a, fa), (b, fa), MUTED, ls=(0, (3, 2.5)))
    ax.plot([1.1, 2.9], [2.5, 2.5], color=C2, lw=1.7)
    dot(ax, a, fa, False, C1)
    dot(ax, b, fa, False, C1)
    dot(ax, c, 2.5, False, C2)
    label(ax, 2.0, 2.75, r"$f'(c) = 0$", ha="center", color=C2, fs=9.5)
    ax.set_title("Θεώρημα Rolle", fontsize=10)

    # Right: MVT
    ax = axs[1]
    maxes(ax, (-0.3, 4.3), (-0.3, 3.4), xticks=[0.6, 2.0, 3.5], xtl=["$a$", "$c$", "$b$"],
          yticks=[])
    x = X(0.4, 3.7)
    # y = 0.5 + 0.9*x - 0.14*(x-2)^2 -> smooth concave down rising
    f = lambda t: 0.45 + 0.65 * t + 0.75 * np.sin(0.85 * (t - 0.6))
    df = lambda t: 0.65 + 0.75 * 0.85 * np.cos(0.85 * (t - 0.6))
    a, b = 0.6, 3.5
    m = (f(b) - f(a)) / (b - a)
    # solve df(c) = m
    c = 0.6 + np.arccos((m - 0.65) / (0.75 * 0.85)) / 0.85
    curve(ax, x, f(x), C1)
    seg(ax, (a, 0), (a, f(a)))
    seg(ax, (b, 0), (b, f(b)))
    seg(ax, (c, 0), (c, f(c)))
    curve(ax, X(a, b), f(a) + m * (X(a, b) - a), C3, lw=1.6, ls="--")
    curve(ax, X(c - 0.95, c + 0.95), f(c) + m * (X(c - 0.95, c + 0.95) - c), C2, lw=1.7)
    dot(ax, a, f(a), False, C1)
    dot(ax, b, f(b), False, C1)
    dot(ax, c, f(c), False, C2)
    ax.set_xticks([a, c, b])
    ax.set_xticklabels(["$a$", "$c$", "$b$"])
    label(ax, 2.45, 1.35, "τέμνουσα", color=C3, fs=8.8)
    label(ax, 1.05, 2.85, r"εφαπτομένη $\parallel$ τέμνουσα", color=C2, fs=8.8)
    ax.set_title("Θεώρημα Μέσης Τιμής (Lagrange)", fontsize=10)
    fig.tight_layout(w_pad=2.5)
    save(fig, "c5-04-rolle-mvt")


@figure("c5-05-extrema-inflection")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.6))
    # Left: x^3 - 3x showing max, inflection, min
    ax = axs[0]
    maxes(ax, (-2.3, 2.3), (-2.8, 2.8), xticks=[-1, 1], yticks=[-2, 2])
    x = X(-2.05, 2.05)
    curve(ax, x, x**3 - 3 * x, C1)
    dot(ax, -1, 2, False, C2)
    dot(ax, 0, 0, False, C3)
    dot(ax, 1, -2, False, C4)
    ax.plot([-1.55, -0.45], [2.0, 2.0], color=C2, lw=1.4, ls="--")
    ax.plot([0.45, 1.55], [-2.0, -2.0], color=C4, lw=1.4, ls="--")
    note(ax, (-1, 2), "τοπ. μέγιστο\n$f'=0, f''<0$", (-2.2, 1.15), fs=8)
    note(ax, (0, 0), "σημείο καμπής\n$f''$ αλλάζει πρόσημο", (0.25, 1.55), fs=8)
    note(ax, (1, -2), "τοπ. ελάχιστο\n$f'=0, f''>0$", (-0.35, -2.35), fs=8)
    ax.set_title(r"$f(x) = x^3 - 3x$: ακρότατα & καμπή", fontsize=10)

    # Right: trap x^4 vs |x|
    ax = axs[1]
    maxes(ax, (-1.8, 1.8), (-0.4, 2.4), xticks=[-1, 1], yticks=[1, 2])
    x = X(-1.3, 1.3)
    curve(ax, x, x**4, C1, label=r"$x^4$ ($f''(0)=0$, ελάχιστο)")
    x2 = X(-1.5, 1.5)
    curve(ax, x2, np.abs(x2) + 0.55, C2, label=r"$|x|+0.55$ ($\nexists f'(0)$, ελάχιστο)")
    dot(ax, 0, 0, False, C1)
    dot(ax, 0, 0.55, False, C2)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.02), fontsize=8.3, frameon=True, facecolor="white", edgecolor="none", framealpha=0.92)
    ax.set_title("Παγίδες: $f''(0)=0$ και γωνία", fontsize=10)
    fig.tight_layout(w_pad=2.5)
    save(fig, "c5-05-extrema-inflection")


@figure("c5-07-newton")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.6))
    # Left: convergence on x^2 - 2
    ax = axs[0]
    maxes(ax, (0.4, 2.6), (-1.4, 3.2), xticks=[np.sqrt(2), 1.5, 2.2],
          xtl=[r"$r$", r"$x_1$", r"$x_0$"], yticks=[])
    x = X(0.5, 2.45)
    f = lambda t: t**2 - 2
    df = lambda t: 2 * t
    curve(ax, x, f(x), C1)
    x0 = 2.2
    x1 = x0 - f(x0) / df(x0)
    x2 = x1 - f(x1) / df(x1)
    seg(ax, (x0, 0), (x0, f(x0)))
    curve(ax, X(x1 - 0.1, x0 + 0.15), f(x0) + df(x0) * (X(x1 - 0.1, x0 + 0.15) - x0), C2, lw=1.6)
    seg(ax, (x1, 0), (x1, f(x1)))
    curve(ax, X(x2 - 0.1, x1 + 0.15), f(x1) + df(x1) * (X(x2 - 0.1, x1 + 0.15) - x1), C3, lw=1.6)
    dot(ax, x0, f(x0), False, C2)
    dot(ax, x1, 0, False, C2, ms=5)
    dot(ax, x1, f(x1), False, C3, ms=5)
    dot(ax, np.sqrt(2), 0, False, C1, ms=5.5)
    label(ax, 1.95, 2.5, r"$f(x)=x^2-2$", color=C1, fs=9)
    ax.set_title(r"Γρήγορη σύγκλιση ($x_0 \to x_1 \to r$)", fontsize=10)

    # Right: failure on x^(1/3)
    ax = axs[1]
    maxes(ax, (-2.3, 2.3), (-1.6, 1.6), xticks=[-1, 0.5, 2], xtl=["$x_1$", "$x_0$", "$x_2$"], yticks=[])
    x = X(-2.2, 2.2)
    y = np.cbrt(x)
    curve(ax, x, y, C1)
    x0 = 0.5
    x1 = -2 * x0
    x2 = -2 * x1
    seg(ax, (x0, 0), (x0, np.cbrt(x0)))
    curve(ax, X(x1 - 0.15, x0 + 0.35), np.cbrt(x0) + (1 / (3 * x0**(2/3))) * (X(x1 - 0.15, x0 + 0.35) - x0), C2, lw=1.5)
    seg(ax, (x1, 0), (x1, np.cbrt(x1)))
    curve(ax, X(x1 - 0.2, x2 + 0.1), np.cbrt(x1) + (1 / (3 * abs(x1)**(2/3))) * (X(x1 - 0.2, x2 + 0.1) - x1), C4, lw=1.5)
    dot(ax, x0, np.cbrt(x0), False, C2, ms=5)
    dot(ax, x1, np.cbrt(x1), False, C4, ms=5)
    dot(ax, 0, 0, False, C1, ms=5)
    label(ax, 1.2, 1.35, r"$f(x)=\sqrt[3]{x}$", color=C1, fs=9)
    label(ax, -2.1, -1.35, r"$x_{n+1} = -2x_n$ (αποκλίνει!)", color=C4, fs=8.5)
    ax.set_title("Αποτυχία: απόκλιση σε κατακόρυφη εφαπτομένη", fontsize=10)
    fig.tight_layout(w_pad=2.5)
    save(fig, "c5-07-newton")


# =======================================================================
# CHAPTER 6 — Ολοκλήρωμα
# =======================================================================

@figure("c6-02-riemann")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.5))
    # Left: lower and upper Darboux sums on x^2/2 + 0.4
    ax = axs[0]
    maxes(ax, (-0.3, 3.4), (-0.3, 3.2), xticks=[0.5, 2.5], xtl=["$a$", "$b$"], yticks=[])
    f = lambda t: 0.35 * t**2 + 0.5
    x = X(0.2, 2.8)
    curve(ax, x, f(x), C1)
    xs = np.linspace(0.5, 2.5, 5)
    for i in range(4):
        w = xs[i + 1] - xs[i]
        ax.add_patch(plt.Rectangle((xs[i], 0), w, f(xs[i + 1]), fc=C2, alpha=0.18, ec=C2, lw=1.0))
        ax.add_patch(plt.Rectangle((xs[i], 0), w, f(xs[i]), fc=C1, alpha=0.28, ec=C1, lw=1.1))
    label(ax, 0.7, 2.65, r"$L_4 \leq \int_a^b f \leq U_4$", fs=9.5, color=INK)
    ax.set_title("Κάτω ($L_n$) και άνω ($U_n$) αθροίσματα", fontsize=10)

    # Right: signed area for sin(x)
    ax = axs[1]
    maxes(ax, (-0.3, 2 * PI + 0.4), (-1.45, 1.45), xticks=[PI, 2 * PI], xtl=[r"$\pi$", r"$2\pi$"], yticks=[-1, 1])
    x1 = X(0, PI)
    x2 = X(PI, 2 * PI)
    curve(ax, X(0, 2 * PI), np.sin(X(0, 2 * PI)), C1)
    ax.fill_between(x1, 0, np.sin(x1), color=C3, alpha=0.25)
    ax.fill_between(x2, 0, np.sin(x2), color=C2, alpha=0.25)
    label(ax, PI / 2, 0.45, "$+A_1$", ha="center", color=C3, fs=10)
    label(ax, 3 * PI / 2, -0.45, "$-A_2$", ha="center", color=C2, fs=10)
    ax.set_title(r"Προσημασμένο εμβαδόν: $\int_0^{2\pi}\sin x\,dx = 0$", fontsize=10)
    fig.tight_layout(w_pad=2.5)
    save(fig, "c6-02-riemann")


@figure("c6-03-ftc")
def _():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    maxes(ax, (-0.3, 4.5), (-0.3, 2.9), xticks=[0.6, 2.7, 3.2], xtl=["$a$", "$x$", "$x+h$"], yticks=[])
    f = lambda t: 1.5 + 0.55 * np.sin(1.1 * t) + 0.1 * t
    t = X(0.3, 4.1)
    curve(ax, t, f(t), C1)
    t1 = X(0.6, 2.7)
    t2 = X(2.7, 3.2)
    ax.fill_between(t1, 0, f(t1), color=C1, alpha=0.18)
    ax.fill_between(t2, 0, f(t2), color=C2, alpha=0.35)
    seg(ax, (0.6, 0), (0.6, f(0.6)), C1, ls="-")
    seg(ax, (2.7, 0), (2.7, f(2.7)), C2, ls="-")
    seg(ax, (3.2, 0), (3.2, f(3.2)), C2, ls="-")
    label(ax, 1.65, 0.85, r"$A(x) = \int_a^x f(t)\,dt$", ha="center", color=C1, fs=9.5)
    note(ax, (2.95, 0.9), r"$\Delta A \approx f(x)\cdot h$", (3.35, 2.35), fs=9, color=C2)
    label(ax, 3.85, f(3.85) + 0.15, "$f(t)$", color=C1, fs=9.5)
    ax.set_title(r"ΘΘΟΛ (Μέρος 1): $A'(x) = \lim_{h\to 0}\frac{\Delta A}{h} = f(x)$", fontsize=10)
    save(fig, "c6-03-ftc")


@figure("c6-04-mvt-int")
def _():
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    maxes(ax, (-0.3, 4.3), (-0.3, 3.2), xticks=[0.6, 3.6], xtl=["$a$", "$b$"], yticks=[])
    f = lambda t: 1.3 + 0.85 * np.sin(1.15 * (t - 0.6)) + 0.25 * (t - 0.6)
    a, b = 0.6, 3.6
    t = X(a, b)
    favg = np.trapezoid(f(t), t) / (b - a)
    # find c where f(c) == favg
    idx = np.argmin(np.abs(f(t) - favg))
    c = t[idx]
    curve(ax, X(0.3, 3.9), f(X(0.3, 3.9)), C1)
    ax.fill_between(t, 0, f(t), color=C1, alpha=0.15)
    ax.add_patch(plt.Rectangle((a, 0), b - a, favg, fc=C2, alpha=0.18, ec=C2, lw=1.6, ls="--"))
    seg(ax, (c, 0), (c, favg), C2)
    dot(ax, c, favg, False, C2)
    ax.set_xticks([a, c, b])
    ax.set_xticklabels(["$a$", "$c$", "$b$"])
    ax.set_yticks([favg])
    ax.set_yticklabels([r"$f_{\mathrm{avg}}=f(c)$"])
    label(ax, 2.4, favg + 0.65, "ίσο εμβαδόν με\nτο ορθογώνιο", color=INK2, fs=8.8)
    ax.set_title(r"Θεώρημα Μέσης Τιμής για Ολοκληρώματα: $\int_a^b f = f(c)(b-a)$", fontsize=9.8)
    save(fig, "c6-04-mvt-int")


# =======================================================================
# CHAPTER 7 — Τεχνικές Ολοκλήρωσης
# =======================================================================

@figure("c7-03-trigsub")
def _():
    fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.1))
    specs = [
        (r"$\sqrt{a^2 - x^2}$" + "\n" + r"$x = a\sin\theta$", "$a$", "$x$", r"$\sqrt{a^2-x^2}$", C1),
        (r"$\sqrt{a^2 + x^2}$" + "\n" + r"$x = a\tan\theta$", r"$\sqrt{a^2+x^2}$", "$x$", "$a$", C2),
        (r"$\sqrt{x^2 - a^2}$" + "\n" + r"$x = a\sec\theta$", "$x$", r"$\sqrt{x^2-a^2}$", "$a$", C3),
    ]
    for ax, (title, hyp, opp, adj, col) in zip(axs, specs):
        ax.set_xlim(-0.3, 3.4)
        ax.set_ylim(-0.55, 2.35)
        ax.set_aspect("equal")
        ax.axis("off")
        pts = np.array([[0.2, 0.2], [2.8, 0.2], [2.8, 1.85], [0.2, 0.2]])
        ax.plot(pts[:, 0], pts[:, 1], color=col, lw=2.1)
        ax.fill(pts[:3, 0], pts[:3, 1], color=col, alpha=0.08)
        # right angle square
        ax.plot([2.55, 2.55, 2.8], [0.2, 0.45, 0.45], color=INK2, lw=1.0)
        # angle theta arc
        ang = np.linspace(0, np.arctan2(1.65, 2.6), 30)
        ax.plot(0.2 + 0.55 * np.cos(ang), 0.2 + 0.55 * np.sin(ang), color=INK2, lw=1.1)
        label(ax, 0.9, 0.42, r"$\theta$", fs=10, color=INK)
        label(ax, 1.5, -0.08, adj, ha="center", va="top", fs=9.8, color=INK)
        label(ax, 2.95, 1.02, opp, ha="left", va="center", fs=9.8, color=INK)
        label(ax, 1.25, 1.22, hyp, ha="right", va="bottom", fs=9.8, color=col)
        ax.set_title(title, fontsize=9.8, pad=4)
    fig.tight_layout(w_pad=1.5)
    save(fig, "c7-03-trigsub")


@figure("c7-04-partial-fractions")
def _():
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    maxes(ax, (-3.4, 3.4), (-3.2, 3.2), xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2])
    for xlo, xhi in [(-3.3, -1.08), (-0.92, 0.92), (1.08, 3.3)]:
        x = X(xlo, xhi)
        curve(ax, x, 1.0 / (x**2 - 1), C1, label=r"$\frac{1}{x^2-1}$" if xlo < -2 else None)
    for xlo, xhi in [(-3.3, 0.92), (1.08, 3.3)]:
        x = X(xlo, xhi)
        curve(ax, x, 0.5 / (x - 1), C2, lw=1.3, ls="--", label=r"$\frac{1/2}{x-1}$" if xlo < 0 else None)
    for xlo, xhi in [(-3.3, -1.08), (-0.92, 3.3)]:
        x = X(xlo, xhi)
        curve(ax, x, -0.5 / (x + 1), C3, lw=1.3, ls=":", label=r"$-\frac{1/2}{x+1}$" if xlo < -2 else None)
    vline(ax, -1, MUTED)
    vline(ax, 1, MUTED)
    ax.legend(loc="lower right", fontsize=8.8, frameon=True, facecolor="white", edgecolor="none", framealpha=0.92)
    ax.set_title(r"Ανάλυση σε απλούς πόλους: $\frac{1}{x^2-1} = \frac{1/2}{x-1} - \frac{1/2}{x+1}$", fontsize=9.8)
    save(fig, "c7-04-partial-fractions")


# =======================================================================
# CHAPTER 8 — Εφαρμογές Ορισμένου Ολοκληρώματος
# =======================================================================

@figure("c8-01-area-between")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.6))
    # Left: vertical strip dx (y = x vs y = x^2)
    ax = axs[0]
    maxes(ax, (-0.25, 1.35), (-0.25, 1.35), xticks=[1], yticks=[1])
    x = X(0, 1.2)
    curve(ax, x, x, C1)
    curve(ax, x, x**2, C2)
    xf = X(0, 1)
    ax.fill_between(xf, xf**2, xf, color=C1, alpha=0.14)
    # sample vertical strip
    xs = 0.55
    ax.add_patch(plt.Rectangle((xs - 0.04, xs**2), 0.08, xs - xs**2, fc=C3, alpha=0.5, ec=C3, lw=1.2))
    dot(ax, 0, 0, False, INK, ms=4.5)
    dot(ax, 1, 1, False, INK, ms=4.5)
    label(ax, 0.25, 0.65, "$y=x$", color=C1, fs=9)
    label(ax, 0.78, 0.35, "$y=x^2$", color=C2, fs=9)
    label(ax, xs, 0.08, "$dx$", ha="center", color=C3, fs=8.8)
    ax.set_title("Κάθετες λωρίδες ($dx$): πάνω $-$ κάτω", fontsize=9.8)

    # Right: horizontal strip dy (x = y^2 vs x = y + 2)
    ax = axs[1]
    maxes(ax, (-0.5, 4.6), (-1.4, 2.5), xticks=[1, 4], yticks=[-1, 2])
    y = X(-1.3, 2.3)
    curve(ax, y**2, y, C2)
    curve(ax, y + 2, y, C1)
    yf = X(-1, 2)
    ax.fill_betweenx(yf, yf**2, yf + 2, color=C1, alpha=0.14)
    ys = 0.7
    ax.add_patch(plt.Rectangle((ys**2, ys - 0.09), (ys + 2) - ys**2, 0.18, fc=C3, alpha=0.5, ec=C3, lw=1.2))
    dot(ax, 1, -1, False, INK, ms=4.5)
    dot(ax, 4, 2, False, INK, ms=4.5)
    label(ax, 3.0, 0.1, "$x=y+2$", color=C1, fs=9)
    label(ax, 0.55, 1.5, "$x=y^2$", color=C2, fs=9)
    label(ax, 1.5, ys + 0.24, "$dy$", ha="center", color=C3, fs=8.8)
    ax.set_title("Οριζόντιες λωρίδες ($dy$): δεξιά $-$ αριστερά", fontsize=9.8)
    fig.tight_layout(w_pad=2.5)
    save(fig, "c8-01-area-between")


@figure("c8-02-washer-shell")
def _():
    fig, axs = plt.subplots(1, 2, figsize=(9.2, 3.6))
    # Left: Washer perpendicular to x-axis
    ax = axs[0]
    maxes(ax, (-0.3, 1.4), (-1.2, 1.3), xticks=[1], yticks=[1])
    xf = X(0, 1)
    curve(ax, xf, np.sqrt(xf), C1)
    curve(ax, xf, xf**2, C2)
    curve(ax, xf, -np.sqrt(xf), C1, lw=1.1, ls=":")
    curve(ax, xf, -xf**2, C2, lw=1.1, ls=":")
    ax.fill_between(xf, xf**2, np.sqrt(xf), color=C1, alpha=0.14)
    xs = 0.55
    R, r = np.sqrt(xs), xs**2
    ax.add_patch(plt.Rectangle((xs - 0.035, r), 0.07, R - r, fc=C3, alpha=0.55, ec=C3, lw=1.2))
    ax.annotate("", xy=(xs + 0.1, R), xytext=(xs + 0.1, 0), arrowprops=dict(arrowstyle="<->", color=C1, lw=1.1))
    label(ax, xs + 0.14, R * 0.72, "$R$", color=C1, fs=9)
    ax.annotate("", xy=(xs - 0.08, r), xytext=(xs - 0.08, 0), arrowprops=dict(arrowstyle="<->", color=C2, lw=1.1))
    label(ax, xs - 0.18, r * 0.5, "$r$", color=C2, fs=9)
    ax.set_title(r"Ροδέλα ($\perp$ άξονα $x$): $\pi(R^2-r^2)\,dx$", fontsize=9.6)

    # Right: Cylindrical shell parallel to y-axis
    ax = axs[1]
    maxes(ax, (-1.2, 1.3), (-0.2, 0.42), xticks=[0.6, 1], xtl=["$x$", "$1$"], yticks=[0.25])
    xf = X(0, 1)
    curve(ax, xf, xf - xf**2, C1)
    curve(ax, -xf, xf - xf**2, C1, lw=1.1, ls=":")
    ax.fill_between(xf, 0, xf - xf**2, color=C1, alpha=0.14)
    xs = 0.6
    h = xs - xs**2
    ax.add_patch(plt.Rectangle((xs - 0.03, 0), 0.06, h, fc=C3, alpha=0.55, ec=C3, lw=1.2))
    ax.add_patch(plt.Rectangle((-xs - 0.03, 0), 0.06, h, fc=C3, alpha=0.22, ec=C3, lw=1.0, ls="--"))
    ax.annotate("", xy=(xs, h + 0.05), xytext=(0, h + 0.05), arrowprops=dict(arrowstyle="<->", color=C2, lw=1.2))
    label(ax, xs / 2, h + 0.08, "$r = x$", ha="center", color=C2, fs=9)
    label(ax, xs + 0.08, h / 2, "$h(x)$", color=C3, fs=9)
    ax.set_title(r"Κυλινδρικός φλοιός ($\parallel$ άξονα $y$): $2\pi x h(x)\,dx$", fontsize=9.6)
    fig.tight_layout(w_pad=2.5)
    save(fig, "c8-02-washer-shell")


@figure("c8-02-shell-steps")
def _():
    from matplotlib.patches import Ellipse, Polygon
    fig, axs = plt.subplots(1, 3, figsize=(11.6, 3.9),
                            gridspec_kw=dict(width_ratios=[1, 1.05, 1.25]))

    # 1. region + one strip parallel to the y-axis
    ax = axs[0]
    maxes(ax, (-0.15, 1.2), (-0.08, 0.36), xticks=[0.6, 1], xtl=["$x$", "$1$"], yticks=[])
    xf = X(0, 1)
    curve(ax, xf, xf - xf**2, C1)
    ax.fill_between(xf, 0, xf - xf**2, color=C1, alpha=0.12)
    xs, w = 0.6, 0.05
    h = xs - xs**2
    ax.add_patch(plt.Rectangle((xs - w / 2, 0), w, h, fc=C3, alpha=0.75, ec=C3, lw=1.2, zorder=3))
    ax.annotate("", xy=(xs, h + 0.045), xytext=(0, h + 0.045),
                arrowprops=dict(arrowstyle="<->", color=C2, lw=1.2))
    label(ax, xs / 2, h + 0.075, "ακτίνα $r = x$", ha="center", color=C2, fs=8.8)
    ax.annotate("", xy=(xs - 0.07, h), xytext=(xs - 0.07, 0),
                arrowprops=dict(arrowstyle="<->", color=C3, lw=1.1))
    label(ax, xs - 0.1, h / 2, "ύψος\n$h = f(x)$", ha="right", color=C3, fs=8.5)
    note(ax, (xs, 0.012), "πάχος $dx$", (0.12, -0.055), fs=8.5, color=INK2)
    ax.set_title("1. Μία λωρίδα $\\parallel$ στον άξονα $y$", fontsize=9.8)

    # 2. the strip swept around the y-axis -> hollow tube
    ax = axs[1]
    ax.set_aspect("equal", adjustable="datalim")
    ax.axis("off")
    k, r, dr, H = 0.3, 1.0, 0.13, 0.9
    ro, ri = r + dr / 2, r - dr / 2
    ax.plot([0, 0], [-0.55, H + 0.85], color=INK2, lw=1.0, ls=(0, (5, 3)), zorder=2)
    label(ax, 0.06, H + 0.86, "άξονας $y$", fs=8.5, va="bottom", color=INK2)
    xb = X(-ro, ro)
    ax.fill_between(xb, -k * np.sqrt(np.clip(ro**2 - xb**2, 0, None)), H,
                    color=C3, alpha=0.20, lw=0, zorder=2)
    t = np.linspace(0, 2 * PI, 400)
    front, back = np.sin(t) <= 0, np.sin(t) > 0
    ex, ey = ro * np.cos(t), k * ro * np.sin(t)
    ax.plot(np.where(front, ex, np.nan), np.where(front, ey, np.nan), color=C3, lw=1.4, zorder=3)
    ax.plot(np.where(back, ex, np.nan), np.where(back, ey, np.nan), color=C3, lw=1.0, ls="--", zorder=3)
    ax.fill_between(ro * np.cos(t), H + k * ro * np.sin(t), H, color="white", zorder=3.5)
    ax.add_patch(Ellipse((0, H), 2 * ro, 2 * k * ro, fc=C3, alpha=0.7, ec=C3, lw=1.3, zorder=4))
    ax.add_patch(Ellipse((0, H), 2 * ri, 2 * k * ri, fc="white", ec=C3, lw=1.0, zorder=4.2))
    for sg in (1, -1):
        ax.plot([sg * ro, sg * ro], [0, H], color=C3, lw=1.4, zorder=3)
    ax.add_patch(plt.Rectangle((ri, 0), dr, H, fc=C3, alpha=0.85, ec=C3, lw=1.0, zorder=4.4))
    ax.annotate("", xy=(r, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="<->", color=C2, lw=1.2), zorder=5)
    label(ax, r / 2, -0.13, "$r$", ha="center", color=C2, fs=9.5, zorder=5)
    ax.annotate("", xy=(ro + 0.16, H), xytext=(ro + 0.16, 0),
                arrowprops=dict(arrowstyle="<->", color=C3, lw=1.1))
    label(ax, ro + 0.22, H / 2, "$h$", color=C3, fs=9.5)
    # rotation arrow around the axis
    ta = np.linspace(-0.25 * PI, 1.15 * PI, 120)
    ra, ya = 0.38, H + 0.6
    ax.plot(ra * np.cos(ta), ya - 0.3 * ra * np.sin(ta), color=INK2, lw=1.1, zorder=6)
    ax.annotate("", xy=(ra * np.cos(ta[-1]), ya - 0.3 * ra * np.sin(ta[-1])),
                xytext=(ra * np.cos(ta[-4]), ya - 0.3 * ra * np.sin(ta[-4])),
                arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.1), zorder=6)
    label(ax, ra + 0.08, ya - 0.05, "περιστροφή", fs=8.3, color=INK2)
    ax.set_xlim(-ro - 0.3, ro + 0.55)
    ax.set_ylim(-0.6, H + 1.05)
    ax.set_title("2. Γυρίζει → κούφιος σωλήνας (φλοιός)", fontsize=9.8)

    # 3. cut along the height and unroll -> thin box
    ax = axs[2]
    ax.set_aspect("equal", adjustable="datalim")
    ax.axis("off")
    W, Hb, dx_, dy_ = 3.4, 0.9, 0.22, 0.14
    front_ = Polygon([(0, 0), (W, 0), (W, Hb), (0, Hb)], fc=C3, alpha=0.55, ec=C3, lw=1.3)
    top_ = Polygon([(0, Hb), (W, Hb), (W + dx_, Hb + dy_), (dx_, Hb + dy_)], fc=C3, alpha=0.3, ec=C3, lw=1.1)
    side_ = Polygon([(W, 0), (W + dx_, dy_), (W + dx_, Hb + dy_), (W, Hb)], fc=C3, alpha=0.85, ec=C3, lw=1.1)
    for p in (front_, top_, side_):
        ax.add_patch(p)
    ax.annotate("", xy=(W, -0.16), xytext=(0, -0.16), arrowprops=dict(arrowstyle="<->", color=C2, lw=1.2))
    label(ax, W / 2, -0.32, "μήκος $2\\pi r$ (= περίμετρος του κύκλου)", ha="center", color=C2, fs=8.6)
    ax.annotate("", xy=(W + dx_ + 0.16, Hb + dy_), xytext=(W + dx_ + 0.16, dy_),
                arrowprops=dict(arrowstyle="<->", color=C3, lw=1.1))
    label(ax, W + dx_ + 0.24, Hb / 2 + dy_, "ύψος $h$", color=C3, fs=8.8)
    note(ax, (W + dx_ / 2, Hb + dy_ / 2 + 0.02), "πάχος $dx$", (W - 0.9, Hb + 0.48), fs=8.6, color=INK2)
    label(ax, W / 2, -0.68, "$dV = 2\\pi r\\cdot h\\cdot dx$", ha="center", fs=11.5)
    ax.set_xlim(-0.2, W + 1.3)
    ax.set_ylim(-0.95, Hb + 0.75)
    ax.set_title("3. Κόψε & ξετύλιξε → λεπτό «κουτί»", fontsize=9.8)

    fig.tight_layout(w_pad=1.5)
    save(fig, "c8-02-shell-steps")


@figure("c8-03-arclength")
def _():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    maxes(ax, (-0.3, 4.3), (-0.3, 2.9), xticks=[0.5, 3.8], xtl=["$a$", "$b$"], yticks=[])
    f = lambda t: 0.6 + 0.45 * t + 0.55 * np.sin(1.2 * t)
    t = X(0.5, 3.8)
    curve(ax, t, f(t), C1)
    pts = np.linspace(0.5, 3.8, 6)
    ax.plot(pts, f(pts), color=C2, lw=1.5, ls="--", marker="o", ms=4.5, mfc=C2)
    # zoom triangle on steep first segment
    x1, x2 = pts[0], pts[1]
    y1, y2 = f(x1), f(x2)
    seg(ax, (x1, y1), (x2, y1), C3, ls="-", lw=1.5)
    seg(ax, (x2, y1), (x2, y2), C3, ls="-", lw=1.5)
    label(ax, (x1 + x2) / 2, y1 - 0.16, r"$\Delta x_i$", ha="center", color=C3, fs=9.2)
    label(ax, x2 + 0.08, (y1 + y2) / 2, r"$\Delta y_i$", color=C3, fs=9.2)
    note(ax, ((x1 + x2) / 2, (y1 + y2) / 2), r"$\Delta s_i = \sqrt{(\Delta x_i)^2 + (\Delta y_i)^2}$",
         (0.65, 2.35), fs=9, color=C2)
    ax.set_title(r"Μήκος τόξου: $L = \int_a^b \sqrt{1 + [f'(x)]^2}\,dx$", fontsize=10)
    save(fig, "c8-03-arclength")


# =======================================================================
if __name__ == "__main__":
    prefix = sys.argv[1] if len(sys.argv) > 1 else ""
    for name, fn in REGISTRY:
        if name.startswith(prefix):
            fn()
            print("ok", name)
