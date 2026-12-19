from itertools import product

import pytest

from steane.decoder import logical_bit
from steane.hamming import syndrome


# For this code, stabilizers have even weight and their logical
# complements have odd weight. Use parity as an independent test oracle.
@pytest.mark.parametrize(
    "residual",
    [r for r in product((0, 1), repeat=7) if syndrome(r) == (0, 0, 0)],
    ids=lambda r: "".join(map(str, r)),
)
def test_logical_bit(residual):
    assert logical_bit(residual) == sum(residual) % 2
