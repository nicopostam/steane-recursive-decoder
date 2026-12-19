import pytest

from steane.decoder import logical_pauli


@pytest.mark.parametrize("symbol", "XYZ")
@pytest.mark.parametrize("position", range(7))
def test_single_qubit(position, symbol):
    error = "I" * position + symbol + "I" * (6 - position)
    assert logical_pauli(error) == "I"


@pytest.mark.parametrize("error,expected", [
    ("IIIIIII", "I"),
    ("IIIXXXX", "I"),
    ("XXIIIII", "X"),
    ("ZZIIIII", "Z"),
    ("YYIIIII", "Y"),
    ("XZIIIII", "I"),
    ("XYIIIII", "X"),
    ("ZYIIIII", "Z"),
])
def test_logical_outcome(error, expected):
    assert logical_pauli(error) == expected
