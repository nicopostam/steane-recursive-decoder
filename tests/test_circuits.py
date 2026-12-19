from itertools import product

import numpy as np
from qiskit.quantum_info import Statevector

from steane.circuits import encoder
from steane.hamming import H


def test_support():
    state = Statevector.from_instruction(encoder())
    assert state.num_qubits == 7
    assert np.count_nonzero(abs(state.data) > 1e-10) == 8


def test_logical_zero():
    expected = np.zeros(128)
    for coefficients in product((0, 1), repeat=3):
        bits = (np.array(coefficients) @ H) % 2
        # Qiskit qubit 0 is the least significant bit of the amplitude index.
        index = sum(int(bit) << i for i, bit in enumerate(bits))
        expected[index] = 1 / np.sqrt(8)

    actual = Statevector.from_instruction(encoder())
    assert actual.equiv(Statevector(expected)), "Check bit order and relative phases"
