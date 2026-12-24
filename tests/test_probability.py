import pytest

from steane.concatenation import exact_failure, probability_step


@pytest.mark.parametrize("index", range(4))
def test_deterministic_pauli(index):
    v = tuple(float(i == index) for i in range(4))
    assert probability_step(v) == v


def test_asymmetric_noise():
    # Complementing every bit swaps logical I and X at equal probability.
    v = probability_step((0.5, 0.5, 0, 0))
    assert v == pytest.approx((0.5, 0.5, 0, 0))


@pytest.mark.parametrize("depth,expected", list(enumerate([
    0.01, 1.57820724e-3, 3.30946738e-5, 1.22759987e-8,
])))
def test_exact_failure(depth, expected):
    assert exact_failure(0.01, depth) == pytest.approx(expected, rel=1e-6, abs=0)


def test_rare_failures():
    assert exact_failure(1e-10, 1) == pytest.approx(49 / 3 * 1e-20, rel=1e-6, abs=0)
