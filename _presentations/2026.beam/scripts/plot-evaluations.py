"""Render the public report benchmark table in the deck's chart style."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from plot_style import FONT_FAMILY, PDF_FONT_TYPE
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch


ROOT = Path(__file__).resolve().parents[1]
GREEN = "#1e3207"
GRAY = "#70756c"
GRID = "#e4e7e0"


def appearance(name):
    return (GREEN, "bold") if name == "Beam" else (GRAY, "normal")


def save(fig, name):
    output = ROOT / "build/figures"
    preview = ROOT / "previews/evaluations"
    output.mkdir(parents=True, exist_ok=True)
    preview.mkdir(parents=True, exist_ok=True)
    for extension in ("pdf", "svg"):
        fig.savefig(output / f"{name}.{extension}")
    fig.savefig(preview / f"{name}.png", dpi=150)
    plt.close(fig)


def benchmark_summary(data):
    """Compare scores within each benchmark; missing results have no color."""
    models = data["models"]
    benchmarks = data["benchmarks"]
    fig, ax = plt.subplots(figsize=(16, 6.6))
    fig.subplots_adjust(left=0.005, right=0.995, top=0.995, bottom=0.005)
    ax.set_xlim(0, 16)
    ax.axis("off")
    start_x, column_width = 4.22, 1.46
    row_height, group_gap = 0.83, 0.43
    # Match the latest AdvGame overview; retain the original report data.
    palette = LinearSegmentedColormap.from_list("beam", ["#f1f5e9", "#95ab70", GREEN])

    ax.text(0.08, 0.25, "Within each row", fontsize=11, color=GRAY, va="center")
    ax.text(0.08, 0.83, "Low", fontsize=11, color=GRAY, va="center")
    for i in range(5):
        ax.add_patch(FancyBboxPatch((0.65 + i * 0.25, 0.65), 0.25, 0.36,
                                   boxstyle="round,pad=0,rounding_size=0.03",
                                   facecolor=palette(i / 4), linewidth=0))
    ax.text(2.02, 0.83, "High", fontsize=11, color=GRAY, va="center")
    ax.text(1.2, 1.75, "Total / active", fontsize=11, color=GRAY, va="center")
    headers = {
        "Nemotron 3 Ultra": "Nemotron\n3 Ultra",
        "Qwen 3.8 Max": "Qwen\n3.8 Max",
        "DeepSeek V4.1 Flash": "DeepSeek\nV4.1 Flash",
    }
    for column, model in enumerate(models):
        x = start_x + (column + 0.5) * column_width
        color, weight = appearance(model["name"])
        ax.text(x, 0.65, headers.get(model["name"], model["name"]),
                ha="center", va="center", fontsize=13, color=color,
                fontweight=weight, linespacing=1.12)
        total = model["parameters"]
        size = f"{total / 1000:g}T" if total >= 1000 else f"{total:g}B"
        ax.text(x, 1.75, f'{size} / {model["active_parameters"]:g}B',
                ha="center", va="center", fontsize=11.5, color=color,
                fontweight=weight)

    y = 2.3
    groups = list(dict.fromkeys(row["group"] for row in benchmarks))
    group_labels = {"Math & science": "Math &\nscience", "Tools & search": "Tools &\nsearch"}
    for group in groups:
        rows = [row for row in benchmarks if row["group"] == group]
        middle = y + len(rows) * row_height / 2
        ax.text(0.08, middle, group_labels.get(group, group), fontsize=11.5,
                color=GRAY, va="center", linespacing=1.2)
        ax.plot([1.03, 1.03], [y + 0.05, y + len(rows) * row_height - 0.1],
                color=GRID, linewidth=1)
        for row in rows:
            values = [m[row["key"]] for m in models if m[row["key"]] is not None]
            low, high = min(values), max(values)
            ax.text(1.2, y + row_height / 2, row["label"], fontsize=13,
                    color="#252525", va="center")
            for column, model in enumerate(models):
                value = model[row["key"]]
                if value is None:
                    fill, ink, label = "#f4f5f6", "#a2a6a9", "—"
                else:
                    fraction = (value - low) / (high - low) if high > low else 1.0
                    if not row["higher_is_better"]:
                        fraction = 1 - fraction
                    fill = palette(float(fraction))
                    luminance = sum(c * w for c, w in zip(fill[:3], (0.2126, 0.7152, 0.0722)))
                    ink = "white" if luminance < 0.49 else "#17232b"
                    label = f"{value:.1f}"
                x = start_x + column * column_width
                ax.add_patch(FancyBboxPatch((x + 0.025, y + 0.035),
                                           column_width - 0.05, row_height - 0.07,
                                           boxstyle="round,pad=0,rounding_size=0.07",
                                           facecolor=fill, linewidth=0))
                ax.text(x + column_width / 2, y + row_height / 2, label,
                        ha="center", va="center", fontsize=13.3, color=ink,
                        fontweight="bold" if model["name"] == "Beam" else "normal")
            y += row_height
        y += group_gap
    bottom = y - group_gap
    beam_column = next(i for i, model in enumerate(models) if model["name"] == "Beam")
    ax.add_patch(FancyBboxPatch((start_x + beam_column * column_width - 0.025, 0.04),
                               column_width + 0.05, bottom + 0.01,
                               boxstyle="round,pad=0,rounding_size=0.10",
                               fill=False, edgecolor=GREEN, linewidth=1.7))
    ax.set_ylim(bottom + 0.13, -0.08)
    save(fig, "benchmark-summary")


def main():
    plt.rcParams.update({
        "font.family": FONT_FAMILY, "font.size": 19,
        "svg.fonttype": "none", "pdf.fonttype": PDF_FONT_TYPE,
        "axes.edgecolor": GRAY, "axes.labelcolor": GRAY,
        "axes.linewidth": 1.0, "xtick.color": GRAY, "ytick.color": GRAY,
        "figure.facecolor": "white", "axes.facecolor": "white",
        "text.color": GRAY,
    })
    data = json.loads((ROOT / "figures/evaluations.json").read_text())
    models = data["models"]
    benchmark_summary(data)
    print("Rendered the benchmark summary.")


if __name__ == "__main__":
    main()
