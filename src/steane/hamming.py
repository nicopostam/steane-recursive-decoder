"""Binary parity checks. Tuple index zero represents qubit 1."""

import numpy as np

Bits7 = tuple[int, int, int, int, int, int, int]
Bits3 = tuple[int, int, int]

H = np.array([
    [0, 0, 0, 1, 1, 1, 1],
    [0, 1, 1, 0, 0, 1, 1],
    [1, 0, 1, 0, 1, 0, 1],
    ])


def syndrome(error: Bits7) -> Bits3:
    """Return the three parity checks in row order, most significant first."""
    syndrome = (H @ np.array(error)) % 2

    return tuple(syndrome.tolist())


def decode(s: Bits3) -> Bits7:
    """Return the single flip matching s, or no flip for the zero syndrome."""
    sol = 4*s[0] + 2*s[1] + s[2]
    if sol == 0:
        return tuple(0 for j in range(7))
    else:
        return  tuple(0 if (j+1) != sol else 1 for j in range(7))


def correct(error: Bits7) -> Bits7:
    """Return the residual error after XOR with the decoded correction."""
    fix_indic = decode(syndrome(error))
    return tuple((np.array(error) + np.array(fix_indic)) % 2)
