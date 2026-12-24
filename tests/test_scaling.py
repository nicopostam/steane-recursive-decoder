"""Check the low-noise law and count work independently of machine speed."""

import pytest

import steane.concatenation as decoder


@pytest.mark.parametrize("depth", range(5))
def test_minimum_weight_term(depth):
    # Each internal node selects two failing children. On the leaves,
    # all symbols must share an X or a Z component (all-Y counted once).
    weight = 2**depth
    patterns = 21**(weight - 1) * (2**(weight + 1) - 1)
    p = 1e-6
    leading = patterns * (p / 3)**weight
    actual = decoder.exact_failure(p, depth)
    assert actual / leading == pytest.approx(1, abs=3e-5)


@pytest.mark.parametrize("depth", range(6))
def test_block_count(monkeypatch, depth):
    blocks = 0

    def count_block(error):
        nonlocal blocks
        assert len(error) == 7
        blocks += 1
        return "I"

    monkeypatch.setattr(decoder, "logical_pauli", count_block)
    decoder.recursive_decode("I" * 7**depth)
    assert blocks == (7**depth - 1) // 6


@pytest.mark.parametrize("depth", [0, 1, 4, 16])
def test_probability_updates(monkeypatch, depth):
    updates = 0

    def count_update(v):
        nonlocal updates
        updates += 1
        return v

    monkeypatch.setattr(decoder, "probability_step", count_update)
    decoder.exact_failure(0.1, depth)
    assert updates == depth
