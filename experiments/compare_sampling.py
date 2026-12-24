"""Compare physical-pattern sampling with the exact one-block recurrence."""
import csv
from math import sqrt
from pathlib import Path
from statistics import NormalDist

from steane.concatenation import exact_failure
from steane.simulation import estimate_failure

OUTPUT = Path(__file__).with_suffix(".csv")


def wilson(failures, n):
    """Pointwise 95% Wilson score interval for independent Bernoulli trials."""
    z = NormalDist().inv_cdf(0.975)
    rate = failures / n
    center = failures + z**2 / 2
    half = z * sqrt(n * rate * (1 - rate) + z**2 / 4)
    scale = n + z**2
    return max(0, (center - half) / scale), min(1, (center + half) / scale)


def main():
    trials = 10_000
    rows = []
    for percent in (5, 9, 10):
        for depth in range(4):
            p = percent / 100
            seed = 42000 + percent * 10 + depth
            exact = exact_failure(p, depth)
            estimate = estimate_failure(p, depth, trials, seed)
            failures = round(estimate * trials)
            low, high = wilson(failures, trials)
            rows.append(dict(p=p, depth=depth, seed=seed, trials=trials,
                             failures=failures, estimate=estimate, exact=exact,
                             lower95=low, upper95=high, covered=low <= exact <= high))
            print(f"{p:.0%} L{depth}: {failures} failures, {estimate:.2%} "
                  f"[{low:.3%}, {high:.3%}], exact {exact:.4%}", flush=True)
    with OUTPUT.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
