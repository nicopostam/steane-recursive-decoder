from random import Random

import pytest
from qiskit.quantum_info import Pauli, Statevector

from steane.circuits import inject_error, logic_bit_maker
from steane.noise import sample_error


@pytest.mark.parametrize("error", ["IIIIIII", "IXYIIZI", sample_error(0.5, Random(42))] + [
    "I" * i + symbol + "I" * (6 - i) for i in range(7) for symbol in "XYZ"
])
def test_injection(error):
    circuit = logic_bit_maker(0.6, 0.8j)
    # Qiskit's Pauli labels put qubit zero on the right.
    expected = Statevector(circuit).evolve(Pauli(error[::-1]))
    inject_error(circuit, error)
    assert Statevector(circuit).equiv(expected)
