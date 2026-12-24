"""Compare exact logical failure rates with the predicted low-noise law."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from steane.concatenation import exact_failure

OUTPUT = Path(__file__)
COLORS = ["#404956", "#2473B5", "#008477", "#C65317", "#873D9F"]


def leading_coefficient(depth: int) -> float:
    """Both component marginals and their overlap start with 21 times a square."""
    power = 2**depth
    return (2 * 14**power - 7**power) / 21


def failure_curves():
    rows = []
    # Ten intervals per decade. Even at depth four all outputs stay above zero.
    for depth in range(5):
        power = 2**depth
        coefficient = leading_coefficient(depth)
        for p in np.logspace(-6, -2, 41):
            failure = exact_failure(float(p), depth)
            leading = coefficient * p**power
            rows.append(dict(depth=depth, p=p, failure=failure, power=power,
                             coefficient=coefficient, leading=leading, ratio=failure / leading))
    return rows


def plot_scaling(rows):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.6))
    fig.subplots_adjust(left=.085, right=.98, top=.80, bottom=.22, wspace=.24)
    fig.suptitle("Suppression of logical errors at low noise", fontsize=17, weight="bold")
    for depth, color in enumerate(COLORS):
        group = [r for r in rows if r["depth"] == depth]
        p = np.array([r["p"] for r in group])
        failure = np.array([r["failure"] for r in group])
        ratio = [r["ratio"] for r in group]
        fit = p <= 1e-5
        slope = np.polyfit(np.log10(p[fit]), np.log10(failure[fit]), 1)[0]
        print(f"L={depth}: slope {slope:.8f}, expected {2**depth}, ratio at p=1e-6 {ratio[0]:.8f}")
        axes[0].loglog(p, failure, color=color, linewidth=2, label=f"Depth {depth}")
        axes[1].semilogx(p, ratio, color=color, linewidth=2)
    axes[0].set(title="Log–log slopes", ylabel="Logical failure probability")
    axes[0].axvspan(1e-6, 1e-5, color="#dbe8f4", alpha=.65, zorder=0)
    axes[0].text(3.16e-6, 1e-80, "Fit range", ha="center", color="#284765")
    axes[1].set(title="Accuracy of the leading term",
                ylabel=r"$P_L(p)\,/\,(A_L\,p^{2^L})$")
    for ax in axes:
        ax.set(xlabel="Physical error probability p", xlim=(1e-6, 1e-2))
        ax.grid(alpha=.22)
        ax.spines[["top", "right"]].set_visible(False)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=5,
               frameon=False, borderaxespad=1)
    for extension in (".png", ".pdf"):
        fig.savefig(OUTPUT.with_suffix(extension), dpi=180)
    plt.close(fig)


def main():
    rows = failure_curves()
    with OUTPUT.with_suffix(".csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    plot_scaling(rows)


if __name__ == "__main__":
    main()
