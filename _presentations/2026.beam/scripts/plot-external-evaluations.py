"""Render the selected independent evaluations from their recorded snapshots."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from plot_style import FONT_FAMILY, PDF_FONT_TYPE
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
GREEN = "#1e3207"
GRAY = "#70756c"


def save(fig, name):
    out = ROOT / "build/figures"
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / (name + ".pdf"))
    plt.close(fig)


def pretraining_index(data):
    plt.rcParams["font.family"] = FONT_FAMILY
    rows = data["models"]
    fig, ax = plt.subplots(figsize=(14.8, 5.7))
    fig.subplots_adjust(left=.085, right=.995, top=.80, bottom=.46)
    # The slide adds the metric and formula using the deck's TeX typography.
    fig.legend(handles=[
        Patch(facecolor="#b8b8b8", edgecolor="#7d7d7d", linewidth=0, label="Base model"),
        Patch(facecolor="#d5d5d5", edgecolor="#7d7d7d", linewidth=0, hatch="////",
              label="Post-trained"),
    ], loc="upper left", bbox_to_anchor=(.077, .91), ncol=2, frameon=False,
        fontsize=17, labelcolor="#444444", handlelength=1.4, columnspacing=1.2)
    ax.set(xlim=(-.6, len(rows) - .4), ylim=(0, .66), yticks=[0, .2, .4, .6])
    ax.grid(axis="x", visible=False)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=16)
    ax.tick_params(axis="x", length=0, pad=8)
    ax.set_xticks(range(len(rows)), [row["name"] for row in rows],
                  rotation=55, ha="right", rotation_mode="anchor", fontsize=17)
    for x, row in enumerate(rows):
        beam = row["name"] == "Reflection Beam 1.0"
        color = GREEN if beam else "#222222"
        ax.bar(x, row["bpb"], width=.80,
               color=GREEN if beam else "#d5d5d5" if row["post_trained"] else "#b8b8b8",
               edgecolor="#839466" if beam else "#7d7d7d", linewidth=0,
               hatch="////" if row["post_trained"] else None, zorder=2)
        ax.text(x, row["bpb"] - .025, f"{row['bpb']:.3f}", fontsize=18,
                rotation=90, ha="center", va="top", color="white" if beam else "#222222",
                weight="bold" if beam else "normal")
        label = ax.get_xticklabels()[x]
        label.set_color(color)
        label.set_weight("bold" if beam else "normal")
    save(fig, "pretraining-index")


def main():
    plt.rcParams.update({"font.family": FONT_FAMILY, "font.size": 16,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "axes.edgecolor": "#a6ada0", "axes.labelcolor": GRAY,
                         "xtick.color": GRAY, "ytick.color": GRAY,
                         "axes.grid": True, "axes.axisbelow": True,
                         "grid.color": "#e9ece5", "grid.linewidth": .7, "pdf.fonttype": PDF_FONT_TYPE})
    pretraining_index(json.loads((ROOT / "figures/pretraining-index.json").read_text()))


if __name__ == "__main__":
    main()
