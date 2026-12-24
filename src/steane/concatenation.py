"""Recursive decoding of concatenated Steane blocks."""

from .decoder import logical_pauli
import math
from functools import lru_cache

from .enumeration import PAULIS, enumerate_outcomes


def recursive_decode(error: str) -> str:
    """Decode 7**L Pauli symbols ordered by consecutive child blocks.

    Depth zero is a single symbol. Reject lengths other than powers of seven.
    """
    if len(error) == 1:
        return error
    if len(error) % 7 != 0 or len(error) == 0:
        raise ValueError("Error string must contain a power of 7 of error strings each of length 7")

    if len(error) == 7:
        return logical_pauli(error)

    # Build each level in linear time even when strings cannot grow in place.
    new_error = []
    for i in range(0, len(error), 7):
        new_error.append(logical_pauli(error[i:i+7]))
    return recursive_decode("".join(new_error))


Distribution = tuple[float, float, float, float]  # I, X, Y, Z


@lru_cache(maxsize=1)
def _outcomes() -> dict[str, str]:
    """Build the single-block table once, on first use."""
    return enumerate_outcomes()


def probability_step(v: Distribution) -> Distribution:
    """Return the logical distribution for seven independent draws from v."""
    probabilities = dict(zip(PAULIS, v))
    totals = dict.fromkeys(PAULIS, 0.0)
    for error_string, pauli_map in _outcomes().items():
        prob = 1.0
        for bit in error_string:
            prob *= probabilities[bit]
        totals[pauli_map] += prob

    return totals["I"], totals["X"], totals["Y"], totals["Z"]


def exact_failure(p: float, depth: int) -> float:
    """Sum logical failure probabilities under independent depolarizing noise."""
    if not 0 <= p <= 1 or depth < 0:
        raise ValueError("Require 0 <= p <= 1 and nonnegative depth")
    v = (1 - p, p / 3, p / 3, p / 3)
    for _ in range(depth):
        v = probability_step(v)
        mass = math.fsum(v)
        if not math.isclose(mass, 1.0, rel_tol=1e-9):
            raise ArithmeticError("Logical probabilities must sum to one")
        v = tuple(value / mass for value in v)
    return math.fsum(v[1:])
