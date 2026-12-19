import pytest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

from steane.circuits import extract_x_check, inject_error, logic_bit_maker
from steane.hamming import H, syndrome
from steane.pauli import split_pauli


@pytest.mark.parametrize("row_index", range(3))
@pytest.mark.parametrize("error", ["IIIIIII", "IIIIZII", "XIIIIII", "IIYIIII", "ZZIIIII"])
def test_x_check(error, row_index):
    data = logic_bit_maker(0.6, 0.8j)
    inject_error(data, error)
    _, z = split_pauli(error)
    bit = syndrome(z)[row_index]

    # q7 is the most significant qubit in Qiskit's statevector.
    expected = Statevector.from_label(str(bit)).tensor(Statevector(data))
    circuit = QuantumCircuit(8)
    circuit.compose(data, qubits=range(7), inplace=True)
    extract_x_check(circuit, H[row_index], ancilla=7)
    assert Statevector(circuit).equiv(expected)
