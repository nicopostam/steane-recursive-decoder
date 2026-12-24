"""Time the classical decoder, Monte Carlo, and the cached probability update."""

import csv
import platform
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter

import matplotlib.pyplot as plt
import numpy as np

from steane.concatenation import _outcomes, exact_failure, recursive_decode
from steane.noise import sample_error
from steane.simulation import estimate_failure

OUTPUT = Path(__file__)
P = 0.10
SEED = 42
REPEATS = 7


def measure(method, depth, trials, function, *args):
    """Report seconds per call. Batch short calls to reduce clock noise."""
    # Warm up and choose a batch of at least about 20 ms for fast functions.
    start = perf_counter()
    function(*args)
    elapsed = perf_counter() - start
    calls = min(10000, max(1, round(0.02 / max(elapsed, 1e-9))))

    times = []
    for _ in range(REPEATS):
        if method == "setup":
            _outcomes.cache_clear()
            calls = 1
        start = perf_counter()
        for _ in range(calls):
            function(*args)
        times.append((perf_counter() - start) / calls)

    row = dict(method=method, depth=depth, qubits=7**depth, trials=trials,
               p=P, seed=SEED, calls_per_batch=calls, median_s=median(times))
    for i, seconds in enumerate(times, 1):
        row[f"batch_{i}_s"] = seconds
    print(f"{method:12} L={depth:2} M={trials:3}  {median(times)*1000:10.4f} ms", flush=True)
    return row


def benchmark():
    rows = [measure("setup", 1, 0, _outcomes)]
    # Setup leaves the table populated. The warm measurements exclude its build.
    for depth in (1, 2, 3, 4, 5, 6, 8, 10, 12, 16):
        rows.append(measure("exact", depth, 0, exact_failure, P, depth))

    for depth in range(1, 7):
        error = sample_error(P, Random(SEED), size=7**depth)
        rows.append(measure("decode", depth, 1, recursive_decode, error))

    for depth in range(1, 5):
        rows.append(measure("mc_depth", depth, 32, estimate_failure, P, depth, 32, SEED))
    for trials in (1, 4, 16, 64, 256):
        rows.append(measure("mc_trials", 3, trials, estimate_failure, P, 3, trials, SEED))
    return rows


def plot_times(rows):
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6))
    fig.subplots_adjust(left=.07, right=.98, bottom=.17, top=.77, wspace=.32)
    fig.suptitle("Runtime of the recursive Steane decoder", fontsize=17, weight="bold")

    for ax, method, key, label, color in [
        (axes[0], "decode", "qubits", "One pattern", "#2261a4"),
        (axes[0], "mc_depth", "qubits", "32 trials", "#bd5116"),
        (axes[1], "mc_trials", "trials", "Depth 3", "#bd5116"),
        (axes[2], "exact", "depth", "Table cached", "#008477"),
    ]:
        group = [r for r in rows if r["method"] == method]
        x = np.array([r[key] for r in group])
        y = np.array([r["median_s"] * 1000 for r in group])
        samples = [[r[f"batch_{i}_s"] * 1000 for i in range(1, REPEATS + 1)] for r in group]
        ax.vlines(x, np.min(samples, axis=1), np.max(samples, axis=1), color=color, alpha=.55)
        ax.plot(x, y, "o-", color=color, label=label, markersize=5)
        if key == "depth":
            slope = np.polyfit(x, y, 1)[0]
            print(f"Exact update: {slope:.4f} ms per additional level")
        else:
            slope = np.polyfit(np.log(x), np.log(y), 1)[0]
            print(f"{method} log-log slope: {slope:.4f}")

    for ax, title, xlabel in zip(axes,
            ["Decoding and sampling", "Monte Carlo", "Exact probability"],
            ["Data qubits N", "Trials M", "Depth L"]):
        ax.set(title=title, xlabel=xlabel)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(alpha=.2)
        ax.legend(frameon=False, loc="upper left")
    for ax in axes[:2]:
        ax.set(xscale="log", yscale="log")
    axes[0].set_ylabel("Median runtime (ms)")
    axes[1].set_xticks([1, 4, 16, 64, 256], ["1", "4", "16", "64", "256"])
    axes[2].set(xlim=(0, 17), xticks=[0, 4, 8, 12, 16])
    axes[2].set_ylim(bottom=0)
    for extension in (".png", ".pdf"):
        fig.savefig(OUTPUT.with_suffix(extension), dpi=180)
    plt.close(fig)


def main():
    print(platform.platform(), "Python", platform.python_version(), "NumPy", np.__version__)
    rows = benchmark()
    with OUTPUT.with_suffix(".csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    plot_times(rows)


if __name__ == "__main__":
    main()
