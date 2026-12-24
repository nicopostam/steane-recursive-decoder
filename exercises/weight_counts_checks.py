from math import comb

from steane.enumeration import counts_by_weight, enumerate_outcomes


def test_partial_table():
    counts = counts_by_weight({"IIIIYII": "I", "XXIIIII": "X", "YYIIIII": "Y"})
    assert counts[1] == {"I": 1, "X": 0, "Y": 0, "Z": 0}
    assert counts[2] == {"I": 0, "X": 1, "Y": 1, "Z": 0}
    assert counts[7] == dict.fromkeys("IXYZ", 0)


def test_full_table():
    counts = counts_by_weight(enumerate_outcomes())
    assert set(counts) == set(range(8))
    for w, row in counts.items():
        assert set(row) == set("IXYZ")
        assert sum(row.values()) == comb(7, w) * 3**w
    assert counts[2] == {"I": 42, "X": 63, "Y": 21, "Z": 63}
    # Check the first-level failure probability under depolarizing noise.
    p = 0.01
    failure = sum(
        row[s] * (1-p)**(7-w) * (p/3)**w
        for w, row in counts.items() for s in "XYZ"
    )
    assert abs(failure / 1.57820724e-3 - 1) < 1e-6
