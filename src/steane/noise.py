"""Independent Pauli noise on independent data qubits."""

from random import Random


def sample_error(p: float, rng: Random, *, size: int = 7) -> str:
    """Draw a pattern in q0-first order. Reuse rng across blocks."""
    if not 0 <= p <= 1:
        raise ValueError("p is in [0, 1]")
    if size < 1:
        raise ValueError("size must be positive")
    weights = (1 - p, p / 3, p / 3, p / 3)
    return "".join(rng.choices("IXYZ", weights=weights, k=size))
