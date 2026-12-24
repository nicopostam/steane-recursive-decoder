from collections import Counter
from math import comb

from steane.enumeration import enumerate_outcomes


def expected_bit(error, symbols):
    # XOR of one-based error positions gives the binary syndrome as an integer.
    # A nonzero syndrome toggles one bit, reversing the component's parity.
    position = 0
    parity = 0
    for i, symbol in enumerate(error, 1):
        if symbol in symbols:
            position ^= i
            parity ^= 1
    return parity ^ int(position != 0)


def test_enumerate_outcomes():
    outcomes = enumerate_outcomes()
    assert len(outcomes) == 4**7
    counts = [Counter() for _ in range(8)]
    for error, logical in outcomes.items():
        assert isinstance(error, str) and len(error) == 7 and set(error) <= set("IXYZ")
        counts[7 - error.count("I")][logical] += 1

    for weight, row in enumerate(counts):
        assert sum(row.values()) == comb(7, weight) * 3**weight
    assert counts[0] == {"I": 1}
    assert counts[1] == {"I": 21}
    assert counts[2] == {"I": 42, "X": 63, "Y": 21, "Z": 63}

    for error, logical in outcomes.items():
        x = expected_bit(error, "XY")
        z = expected_bit(error, "ZY")
        assert logical == "IXZY"[x + 2*z], error
