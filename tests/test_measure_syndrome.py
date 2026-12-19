import pytest
from qiskit.quantum_info import Statevector

from steane.circuits import (
    inject_error, logic_bit_maker, measure_syndrome, syndrome_circuit,
)
from steane.hamming import decode


@pytest.mark.parametrize("x_index", range(8))
@pytest.mark.parametrize("z_index", range(8))
def test_measure_syndrome(x_index, z_index):
    # Zero means absent. Indices 1..7 are mathematical qubit numbers.
    error = "".join("IXZY"[(i == x_index) + 2 * (i == z_index)] for i in range(1, 8))
    data = logic_bit_maker(0.6, 0.8j)
    inject_error(data, error)
    circuit = syndrome_circuit(data)
    before = Statevector(circuit)
    sx, sz, after = measure_syndrome(circuit)
    assert sx == tuple(map(int, f"{x_index:03b}"))
    assert sz == tuple(map(int, f"{z_index:03b}"))
    assert decode(sx) == tuple(int(i == x_index) for i in range(1, 8))
    assert decode(sz) == tuple(int(i == z_index) for i in range(1, 8))
    assert after.equiv(before)
