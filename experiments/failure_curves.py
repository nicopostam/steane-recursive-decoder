"""Plot exact logical failure probabilities for concatenated Steane blocks."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

from steane.concatenation import exact_failure


def graph_curves():
    p_values = np.linspace(0, 0.2, 101)
    colors = ["#404956", "#2473B5", "#008477", "#C65317", "#873D9F"]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.6), width_ratios=[1.45, 1])
    fig.subplots_adjust(left=.08, right=.97, bottom=.23, top=.80, wspace=.25)
    fig.suptitle("Logical failure by Steane encoding depth", fontsize=18, weight="bold")

    for depth, color in enumerate(colors):
        failures = [exact_failure(float(p), depth) for p in p_values]
        for ax in axes:
            ax.plot(p_values, failures, color=color, linewidth=2.2,
                    linestyle="--" if depth == 0 else "-",
                    label=f"Depth {depth}" if depth else "Unencoded")

    axes[0].set(title="Full range", xlim=(0, .2), ylim=(0, .8),
                ylabel="Logical failure probability")
    axes[0].set_xticks(np.arange(0, .201, .04))
    axes[1].set(title="Near the crossings", xlim=(.05, .11), ylim=(0, .18))
    axes[1].set_xticks(np.arange(.05, .111, .01))

    for ax in axes:
        ax.set_xlabel("Physical error probability")
        ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.grid(alpha=.22)
        ax.spines[["top", "right"]].set_visible(False)

    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               ncol=5, frameon=False, borderaxespad=1)
    output = Path(__file__).with_suffix(".png")
    fig.savefig(output, dpi=180)
    print(f"Saved {output}")
    plt.show()


if __name__ == "__main__":
    graph_curves()
