"""Binary parity checks. Tuple index zero represents qubit 1."""

Bits7 = tuple[int, int, int, int, int, int, int]
Bits3 = tuple[int, int, int]

H = (
    (0, 0, 0, 1, 1, 1, 1),
    (0, 1, 1, 0, 0, 1, 1),
    (1, 0, 1, 0, 1, 0, 1),
)


def syndrome(error: Bits7) -> Bits3:
    """Return the three parity checks in row order, most significant first."""
    raise NotImplementedError


def decode(s: Bits3) -> Bits7:
    """Return the single flip matching s, or no flip for the zero syndrome."""
    raise NotImplementedError


def correct(error: Bits7) -> Bits7:
    """Return the residual error after XOR with the decoded correction."""
    raise NotImplementedError
