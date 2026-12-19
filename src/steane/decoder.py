"""Classify residual errors on a single Steane block."""
import numpy as np
import itertools
from .hamming import Bits7, H, correct, syndrome
from .pauli import split_pauli


def logical_bit(residual: Bits7) -> int:
    """Given a zero-syndrome component, return 0 for a stabilizer and 1 otherwise."""
    symptoms = list(itertools.product([0, 1], repeat = 3))
    for triple in symptoms:
        if tuple((np.array(triple) @ H) % 2) == residual:
            return 0

    return 1


def logical_pauli(error: str) -> str:
    """Return I, X, Y, or Z after recovery of a seven-qubit Pauli error."""
    components = split_pauli(error)
    x, z = correct(components[0]), correct(components[1])
    x_result, z_result = logical_bit(x), logical_bit(z)

    if x_result == 1:
        if z_result == 1:
            return "Y"
        else:
            return "X"
    else:
        if z_result == 1:
            return "Z"
        else:
            return "I"
    
