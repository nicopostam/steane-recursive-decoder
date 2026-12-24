import pytest

from steane.concatenation import recursive_decode


@pytest.mark.parametrize("symbol", "IXYZ")
def test_depth_zero(symbol):
    assert recursive_decode(symbol) == symbol


@pytest.mark.parametrize("length", [0, 2, 8, 14])
def test_invalid_length(length):
    with pytest.raises(ValueError):
        recursive_decode("I" * length)


@pytest.mark.parametrize("depth", [1, 2, 3])
@pytest.mark.parametrize("symbol", "XYZ")
def test_nested_failure(depth, symbol):
    # Two failing children of the same type propagate that error up one level.
    pattern = symbol
    for _ in range(depth):
        pattern = pattern * 2 + "I" * (5 * len(pattern))
    assert recursive_decode(pattern) == symbol
    assert recursive_decode("I" + pattern[1:]) == "I"


def test_separate_components():
    assert recursive_decode("XXIIIII" + "ZZIIIII" + "I" * 35) == "I"
