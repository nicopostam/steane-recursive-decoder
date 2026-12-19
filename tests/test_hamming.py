import pytest
import steane
from steane.hamming import correct, decode, syndrome

ZERO = (0, 0, 0, 0, 0, 0, 0)
SINGLES = [
    ((1, 0, 0, 0, 0, 0, 0), (0, 0, 1)),
    ((0, 1, 0, 0, 0, 0, 0), (0, 1, 0)),
    ((0, 0, 1, 0, 0, 0, 0), (0, 1, 1)),
    ((0, 0, 0, 1, 0, 0, 0), (1, 0, 0)),
    ((0, 0, 0, 0, 1, 0, 0), (1, 0, 1)),
    ((0, 0, 0, 0, 0, 1, 0), (1, 1, 0)),
    ((0, 0, 0, 0, 0, 0, 1), (1, 1, 1)),
]
CASES = [(ZERO, (0, 0, 0)), *SINGLES]
IDS = ["zero", *[f"q{i}" for i in range(1, 8)]]
DOUBLE = (1, 1, 0, 0, 0, 0, 0)
RESIDUAL = (1, 1, 1, 0, 0, 0, 0)


@pytest.mark.parametrize("error,expected", CASES + [
    (DOUBLE, (0, 1, 1)), (RESIDUAL, (0, 0, 0))
], ids=IDS + ["q1-q2", "residual"])
def test_syndrome(error, expected):
    assert syndrome(error) == expected


# Errors on qubits 1 and 2 share the q3 syndrome, so this covers both.
@pytest.mark.parametrize("expected,s", CASES, ids=IDS)
def test_decode(expected, s):
    assert decode(s) == expected


@pytest.mark.parametrize("error,expected", [
    *((error, ZERO) for error, _ in CASES),
    (DOUBLE, RESIDUAL),
], ids=IDS + ["q1-q2"])
def test_correct(error, expected):
    assert correct(error) == expected
