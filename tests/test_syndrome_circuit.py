import pytest
from qiskit.quantum_info import Statevector

from steane.circuits import inject_error, logic_bit_maker, syndrome_circuit
from steane.hamming import syndrome
from steane.pauli import split_pauli


@pytest.mark.parametrize("error", ["IIIIIII", "XZIIIII", "IXYIIZI"] + [
    "I" * i + symbol + "I" * (6 - i) for i in range(7) for symbol in "XYZ"
])
def test_syndrome_circuit(error):
    data = logic_bit_maker(0.6, 0.8j)
    inject_error(data, error)
    original = data.copy()
    x, z = split_pauli(error)
    bits = syndrome(x) + syndrome(z)
    # Qiskit labels run from q12 down to q7.
    ancillas = Statevector.from_label("".join(map(str, reversed(bits))))
    expected = ancillas.tensor(Statevector(data))

    result = syndrome_circuit(data)
    assert data == original
    assert result.num_qubits == 13
    assert Statevector(result).equiv(expected)
