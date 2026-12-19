"""Steane circuits. Tuple index i maps to Qiskit qubit i."""

from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Statevector
from .hamming import Bits3, H, decode

STEALE_CNOT_MAPPINGS = {0: (3, 5, 6), 1: (3, 4, 6), 2: (3,4, 5)}


def encoder() -> QuantumCircuit:
    """Prepare the Steane logical zero from seven zeros without measurement."""
    circuit = QuantumCircuit(7)
    # Create the three coefficient bits in superposition.
    # Compute the remaining four bits using controlled XORs.
    circuit.cx(6, 4)
    circuit.cx(6, 5)

    for n in range(3):
        circuit.h(n)
        for k in STEALE_CNOT_MAPPINGS[n]:
            circuit.cx(n, k)

    
    return circuit.reverse_bits()

def logic_bit_maker(alpha: complex, beta: complex) -> QuantumCircuit:
    circuit = QuantumCircuit(7)
    circuit.prepare_state([alpha, beta], 0)
    circuit.compose(encoder(), inplace = True)
    return circuit


def inject_error(circuit: QuantumCircuit, error: str) -> None:
    """Apply a seven-character Pauli pattern in place, starting at q0."""
    for qbit, unitary in enumerate(error):
        if unitary == "X" or unitary == "Y":
            circuit.x(qbit)
        if unitary == "Z" or unitary == "Y":
            circuit.z(qbit)

def extract_z_check(circuit: QuantumCircuit, row, ancilla: int) -> None:
    """Accumulate one Z check into a fresh |0> ancilla in place, without measuring."""
    for n, num in enumerate(row):
        if num == 1:
            circuit.cx(n, ancilla)
    
    
        

def extract_x_check(circuit: QuantumCircuit, row, ancilla: int) -> None:
    """Write one X stabilizer's syndrome bit to a fresh |0> ancilla in place."""
    circuit.h(ancilla)
    for n, num in enumerate(row):
        if num == 1:
            circuit.cx(ancilla, n)

    circuit.h(ancilla)
    


def syndrome_circuit(data: QuantumCircuit) -> QuantumCircuit:
    """Return a new unmeasured 13-qubit circuit for seven prepared data wires.

    Store Hx on q7..q9 and Hz on q10..q12, each in row order.
    """
    circuit = QuantumCircuit(13)
    circuit.compose(data, list(range(7)), inplace = True)
    for k in range(3):
        extract_z_check(circuit, H[k], 7+k)
        extract_x_check(circuit, H[k], 10+k)

    return circuit


def measure_syndrome(circuit: QuantumCircuit) -> tuple[Bits3, Bits3, Statevector]:
    """Measure q7 through q12 of syndrome_circuit's output in simulation.

    Return (Hx, Hz, post_measurement_state), keeping all 13 qubits.
    """
    state = Statevector.from_instruction(circuit)
    outcome, post_state = state.measure(list(range(7, 13)))
    bits = tuple(int(bit) for bit in outcome[::-1])
    return bits[:3], bits[3:], post_state


def recover(state: Statevector, s_x: Bits3, s_z: Bits3) -> Statevector:
    """Apply syndrome-based corrections to q0..q6, preserving q7..q12."""
    correction = QuantumCircuit(7)
    fix_map_x, fix_map_z = decode(s_x), decode(s_z)

    for i in range(7):
        if fix_map_x[i] == 1:
            correction.x(i)
        if fix_map_z[i] == 1:
            correction.z(i)

    return state.evolve(correction, list(range(7)))


def inverse_encode(state: Statevector) -> Statevector:
    """Undo encoding on q0..q6, returning all 13 wires with the output on q0."""
    inverse_circuit = encoder().inverse()
    return state.evolve(inverse_circuit, list(range(7)))
