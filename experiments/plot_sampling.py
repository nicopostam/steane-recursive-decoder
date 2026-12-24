"""Plot saved sampling results without rerunning the Monte Carlo trials."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


def main():
    path = Path(__file__).with_name("compare_sampling.csv")
    with path.open() as file:
        rows = list(csv.DictReader(file))
    rates = sorted({float(row["p"]) for row in rows})
    fig, axes = plt.subplots(1, len(rates), figsize=(11, 4.6), sharex=True)
    fig.subplots_adjust(left=.07, right=.98, bottom=.26, top=.77, wspace=.32)
    fig.suptitle("Sampled and exact logical failure rates", fontsize=17, weight="bold")
    for ax, p in zip(axes, rates):
        group = [r for r in rows if float(r["p"]) == p]
        depth = [int(r["depth"]) for r in group]
        exact = [float(r["exact"]) for r in group]
        estimates = [float(r["estimate"]) for r in group]
        ax.plot(depth, exact, color="#2261a4", marker="o", label="Exact prediction")
        ax.errorbar([d+.09 for d in depth], estimates,
                    yerr=[[abs(float(r[k])-v) for r,v in zip(group, estimates)]
                          for k in ("lower95", "upper95")],
                    color="#bc4815", fmt="s", capsize=4, label="Monte Carlo · 95% Wilson interval")
        ax.set(title=f"Physical error {p:.0%}", xlabel="Depth", xticks=depth, xlim=(-.25, 3.32))
        ax.set_ylim(bottom=0)
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=.25)
    axes[0].set_ylabel("Logical failure probability")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=2, frameon=False)
    fig.savefig(path.with_suffix(".png"), dpi=180)


if __name__ == "__main__":
    main()
