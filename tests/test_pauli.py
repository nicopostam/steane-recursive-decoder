import pytest

from steane.pauli import split_pauli


def test_identity():
    assert split_pauli("IIIIIII") == ((0,) * 7, (0,) * 7)


@pytest.mark.parametrize("position", range(7))
@pytest.mark.parametrize("symbol,x,z", [("X", 1, 0), ("Y", 1, 1), ("Z", 0, 1)])
def test_single(position, symbol, x, z):
    error = "I" * position + symbol + "I" * (6 - position)
    expected_x = (0,) * position + (x,) + (0,) * (6 - position)
    expected_z = (0,) * position + (z,) + (0,) * (6 - position)
    assert split_pauli(error) == (expected_x, expected_z)


def test_mixed():
    assert split_pauli("IXYZIZX") == (
        (0, 1, 1, 0, 0, 0, 1),
        (0, 0, 1, 1, 0, 1, 0),
    )
