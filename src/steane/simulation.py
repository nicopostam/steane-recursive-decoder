"""Monte Carlo estimates for the recursive Steane decoder."""

from random import Random

from .concatenation import recursive_decode
from .noise import sample_error


def estimate_failure(p: float, depth: int, trials: int, seed: int) -> float:
    """Return the fraction of trials whose final logical Pauli is X, Y or Z."""
    if depth < 0 or trials < 1:
        raise ValueError("depth must be nonnegative and trials must be positive")
    rng = Random(seed)
    tot = 0
    for n in range(trials):
        error = sample_error(p, rng, size=7**depth)
        tot += 1 if recursive_decode(error) != "I" else 0

    return tot / trials
