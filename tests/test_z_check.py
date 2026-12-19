import pytest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

from steane.circuits import extract_z_check, inject_error, logic_bit_maker
from steane.hamming import H, syndrome
from steane.pauli import split_pauli


@pytest.mark.parametrize("row_index", range(3))
@pytest.mark.parametrize("error", ["IIIIIII", "IIIIXII", "ZIIIIII", "IIYIIII", "XXIIIII"])
def test_z_check(error, row_index):
    data = logic_bit_maker(0.6, 0.8j)
    inject_error(data, error)
    x, _ = split_pauli(error)
    bit = syndrome(x)[row_index]

    # q7 is the most significant qubit in Qiskit's statevector.
    expected = Statevector.from_label(str(bit)).tensor(Statevector(data))
    circuit = QuantumCircuit(8)
    circuit.compose(data, qubits=range(7), inplace=True)
    extract_z_check(circuit, H[row_index], ancilla=7)
    assert Statevector(circuit).equiv(expected)
