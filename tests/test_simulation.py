from random import Random

import pytest

from steane.noise import sample_error
from steane.simulation import estimate_failure


@pytest.mark.parametrize("depth", range(4))
def test_sample_size(depth):
    assert len(sample_error(0.1, Random(1), size=7**depth)) == 7**depth


@pytest.mark.parametrize("depth", range(4))
def test_no_noise(depth):
    assert estimate_failure(0, depth, 10, 42) == 0


def test_unencoded():
    assert estimate_failure(1, 0, 20, 42) == 1
    assert estimate_failure(0.2, 0, 5000, 42) == pytest.approx(0.2, abs=0.025)


def test_replay():
    first = estimate_failure(0.1, 2, 200, 42)
    assert 0 < first < 1
    assert first == estimate_failure(0.1, 2, 200, 42)


def test_two_levels(monkeypatch):
    import steane.simulation as sim

    # A single failed child is corrected. Two X failures propagate.
    bad = "XXIIIII"
    patterns = iter(["I"*49, bad+"I"*42, bad*2+"I"*35])
    def draw(p, rng, *, size):
        assert size == 49
        return next(patterns)

    monkeypatch.setattr(sim, "sample_error", draw)
    assert estimate_failure(0.1, 2, 3, 42) == pytest.approx(1/3)
