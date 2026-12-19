"""Pauli errors on one Steane block, ignoring global phase."""

from .hamming import Bits7



def split_pauli(error: str) -> tuple[Bits7, Bits7]:
    """Split seven I/X/Y/Z characters into X and Z masks, qubit 1 first."""
    x, z = [], []
    for transform in error:
        x.append(1) if transform == "X" or transform == "Y" else x.append(0)
        z.append(1) if transform == "Z" or transform == "Y" else z.append(0)

    return (tuple(x), tuple(z))

