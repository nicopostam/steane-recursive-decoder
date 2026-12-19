"""Independent Pauli noise on the seven data qubits of one Steane block."""

from random import Random


def sample_error(p: float, rng: Random) -> str:
    """Draw a pattern in q0-first order. Reuse rng across blocks."""
    if not 0 <= p <= 1:
        raise ValueError("p is in [0, 1]")
    weights = (1 - p, p / 3, p / 3, p / 3)
    return "".join(rng.choices("IXYZ", weights=weights, k=7))
