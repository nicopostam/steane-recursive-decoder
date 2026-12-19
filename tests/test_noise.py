from collections import Counter
from random import Random

import pytest

from steane.noise import sample_error


def test_endpoints():
    rng = Random(12)
    assert sample_error(0, rng) == "IIIIIII"
    assert set(sample_error(1, rng)) <= set("XYZ")


@pytest.mark.parametrize("p", [-0.01, 1.01, float("nan")])
def test_bad_probability(p):
    with pytest.raises(ValueError):
        sample_error(p, Random(1))


def test_replay():
    a, b = Random(42), Random(42)
    patterns = [sample_error(0.3, a) for _ in range(20)]
    assert patterns == [sample_error(0.3, b) for _ in range(20)]
    assert len(set(patterns)) > 1


def test_seeded_distribution():
    rng = Random(7)
    patterns = [sample_error(0.3, rng) for _ in range(10000)]
    assert all(len(pattern) == 7 for pattern in patterns)
    counts = Counter("".join(patterns))
    for symbol, probability in zip("IXYZ", (0.7, 0.1, 0.1, 0.1)):
        assert counts[symbol] / 70000 == pytest.approx(probability, abs=0.01)
    assert patterns.count("IIIIIII") / 10000 == pytest.approx(0.7**7, abs=0.015)
