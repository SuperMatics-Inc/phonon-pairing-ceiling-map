"""Render the two figures from the model descriptions and crossover equation.

Run with SOURCE_DATE_EPOCH set to the value in BUILD.md. The paper uses the
vector exports; the README uses the PNG export of the crossover map.
"""

from datetime import datetime, timezone
import math
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Patch
from matplotlib.ticker import LogLocator, NullFormatter

OUT = Path(__file__).resolve().parent
BLUE, ORANGE, INK = "#12638b", "#a14a13", "#172b3a"
PALE_BLUE, PALE_ORANGE = "#dceef7", "#f8e5d7"


def argument_map():
    fig = plt.figure(figsize=(7.0, 2.67))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set(xlim=(0, 7), ylim=(0, 2.67))
    ax.axis("off")

    def box(x, y, w, h, heading, lines, color, fill):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04",
                                    facecolor=fill, edgecolor=color, linewidth=0.8))
        ax.text(x + w/2, y + h*0.67, heading, ha="center", va="center",
                color=color, weight="bold", fontsize=11)
        ax.text(x + w/2, y + h*0.29, lines, ha="center", va="center", fontsize=9.4)

    for x, title, setup, result, meaning, color, fill in (
        (0.12, "Linearized Eliashberg", "Specified normal branch",
         "Glue-moment ceiling", "Bounds linear pairing onset", BLUE, PALE_BLUE),
        (3.62, "Lattice Hamiltonians", "Full electron-phonon Gibbs state",
         "Clustering thresholds", "Bound local electronic pair correlations", ORANGE, PALE_ORANGE),
    ):
        box(x, 1.82, 3.26, 0.68, title, setup, color, fill)
        ax.add_patch(FancyArrowPatch((x + 1.63, 1.78), (x + 1.63, 1.44),
                                    arrowstyle="-|>", mutation_scale=11, color=color))
        box(x, 0.72, 3.26, 0.68, result, meaning, color, fill)
    ax.text(3.5, 0.31, "Two different pairing diagnostics; neither is a measured transition.",
            ha="center", va="center", fontsize=9.8, weight="bold")
    return fig


def crossover_map():
    fig, ax = plt.subplots(figsize=(7.0, 3.66))
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.21, top=0.96)
    # paper/main.tex, Eq. (eq:crossover), on the paper's original plot window.
    xs = [10**(-5 + 2*i/400) for i in range(401)]
    ys = [2**28*x*x / math.sqrt(1 + math.log1p(1/(2**27*x))) for x in xs]
    ax.set(xscale="log", yscale="log", xlim=(1e-5, 1e-3), ylim=(1e-4, 1e3),
           xlabel=r"Hopping / relaxation energy, $t/U$",
           ylabel=r"Phonon energy / hopping, $\Omega/t$")
    ax.xaxis.set_major_locator(LogLocator(base=10, numticks=4))
    ax.yaxis.set_major_locator(LogLocator(base=10, numticks=9))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.fill_between(xs, 1e-4, ys, color=PALE_BLUE)
    ax.fill_between(xs, ys, 1e3, color=PALE_ORANGE)
    ax.grid(which="major", color=INK, linewidth=0.5, alpha=0.18)
    ax.plot(xs, ys, color=INK, linewidth=1.8)
    for spine in ax.spines.values():
        spine.set_color(INK)
        spine.set_linewidth(0.7)
    ax.legend(handles=[Patch(facecolor=PALE_BLUE, edgecolor=BLUE,
                             label="Two-thirds ceiling tighter"),
                       Patch(facecolor=PALE_ORANGE, edgecolor=ORANGE,
                             label="Strong-coupling ceiling tighter"),
                       Line2D([], [], color=INK, linewidth=1.8, label="Equal ceilings")],
              loc="upper center", bbox_to_anchor=(0.50, -0.155),
              ncol=3, fontsize=8.7, frameon=False, columnspacing=1.35)
    return fig


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK,
                         "pdf.fonttype": 42})
    epoch = datetime.fromtimestamp(int(os.environ["SOURCE_DATE_EPOCH"]), timezone.utc)
    for name, figure in (("pairing-argument", argument_map), ("holstein-crossover", crossover_map)):
        fig = figure()
        fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": epoch})
        if name == "holstein-crossover":
            fig.savefig(OUT / f"{name}.png", dpi=190)
        plt.close(fig)


if __name__ == "__main__":
    main()
