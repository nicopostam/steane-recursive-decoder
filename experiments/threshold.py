"""Thresholds for the ideal, separate X/Z decoder under depolarizing noise."""

from math import isclose, sqrt

from steane.concatenation import exact_failure, probability_step


def crossing(gap, low=0.07, high=0.11):
    """Bisect a negative-to-positive crossing away from the trivial root p=0."""
    if not gap(low) < 0 < gap(high):
        raise ValueError("Expected opposite signs across the bracket")
    while high - low > 1e-12:
        mid = (low + high) / 2
        if gap(mid) < 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def component_gap(p):
    """Change in the probability of an X component, counting Y as well."""
    _, x, y, _ = probability_step((1 - p, p / 3, p / 3, p / 3))
    return x + y - 2 * p / 3


def main():
    first = crossing(lambda p: exact_failure(p, 1) - p)
    threshold = crossing(component_gap)
    # For bias t = 1 - 4p/3 the nontrivial fixed point has
    # u = t**2 satisfying 3u**2 + 3u - 4 = 0.
    analytic = 0.75 * (1 - sqrt((sqrt(57) - 3) / 6))
    assert isclose(threshold, analytic, abs_tol=1e-11, rel_tol=0)
    print(f"One-level crossing:    {first:.8%}")
    print(f"Asymptotic threshold:  {threshold:.8%}")
    for p in (0.09, 0.10):
        print(f"p = {p:.0%}")
        for depth in (0, 1, 2, 4, 8, 12):
            print(f"  depth {depth:2d}    failure {exact_failure(p, depth):.8g}")


if __name__ == "__main__":
    main()
