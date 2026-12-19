import pytest
from qiskit.quantum_info import Statevector

from steane.circuits import (
    inject_error, logic_bit_maker, measure_syndrome, recover, syndrome_circuit,
)


@pytest.mark.parametrize("error", ["IIIIIII", "XZIIIII", "IIIXXXX", "XXIIIII"] + [
    "I" * i + symbol + "I" * (6 - i) for i in range(7) for symbol in "XYZ"
])
def test_recover(error):
    alpha, beta = 0.6, 0.8j
    data = logic_bit_maker(alpha, beta)
    inject_error(data, error)
    sx, sz, state = measure_syndrome(syndrome_circuit(data))
    ancillas = Statevector.from_label("".join(map(str, reversed(sx + sz))))

    # Two X errors leave a logical X, which swaps the amplitudes.
    if error == "XXIIIII":
        alpha, beta = beta, alpha
    expected = ancillas.tensor(Statevector(logic_bit_maker(alpha, beta)))
    assert recover(state, sx, sz).equiv(expected)
