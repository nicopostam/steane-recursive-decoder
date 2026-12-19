from math import sqrt

import pytest
from qiskit.quantum_info import Statevector, partial_trace, state_fidelity

from steane.circuits import (
    inject_error, inverse_encode, logic_bit_maker, measure_syndrome,
    recover, syndrome_circuit,
)


def round_trip(amplitudes, error):
    data = logic_bit_maker(*amplitudes)
    inject_error(data, error)
    sx, sz, measured = measure_syndrome(syndrome_circuit(data))
    output = inverse_encode(recover(measured, sx, sz))
    return output, sx, sz


@pytest.mark.parametrize("amplitudes", [
    (1, 0), (0, 1), (1 / sqrt(2), 1 / sqrt(2)), (1 / sqrt(2), 1j / sqrt(2)),
], ids=["zero", "one", "plus", "plus_i"])
@pytest.mark.parametrize("error", ["IIIIIII"] + [
    "I" * i + symbol + "I" * (6 - i) for i in range(7) for symbol in "XYZ"
])
def test_round_trip(amplitudes, error):
    output, sx, sz = round_trip(amplitudes, error)
    target = Statevector(list(amplitudes))
    qubit = partial_trace(output, list(range(1, 13)))
    assert state_fidelity(target, qubit) == pytest.approx(1, abs=1e-10)
    # Ancillas retain the syndrome and q1..q6 return to zero.
    label = "".join(map(str, reversed(sx + sz))) + "000000"
    assert output.equiv(Statevector.from_label(label).tensor(target))


@pytest.mark.parametrize("amplitudes,expected", [
    ((1, 0), 0), ((1 / sqrt(2), 1 / sqrt(2)), 1),
], ids=["zero", "plus"])
def test_logical_x_fidelity(amplitudes, expected):
    output, _, _ = round_trip(amplitudes, "XXIIIII")
    qubit = partial_trace(output, list(range(1, 13)))
    assert state_fidelity(Statevector(list(amplitudes)), qubit) == pytest.approx(expected, abs=1e-10)
