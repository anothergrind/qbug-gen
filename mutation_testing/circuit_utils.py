"""
Helpers shared by the mutation operators.

qc.data is the list of instructions in a circuit, in order. Each instruction
has .operation (the gate; .operation.name is e.g. "h" or "cx"), .qubits and .clbits.
"""

from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CZGate, HGate, SGate, TGate, XGate, YGate, ZGate

# Gates used when adding or replacing a gate (same set as qiskit_rcg.py).
SINGLE_QUBIT_GATES = [HGate(), XGate(), YGate(), ZGate(), SGate(), TGate()]
TWO_QUBIT_GATES = [CXGate(), CZGate()]


def get_gate_instrs(qc: QuantumCircuit) -> list:
    """Return (index, instruction) pairs for every instruction that isn't a measurement."""
    result = []
    for index, instr in enumerate(qc.data):
        if instr.operation.name != "measure":
            result.append((index, instr))
    return result


def get_measurement_instrs(qc: QuantumCircuit) -> list:
    """Return (index, instruction) pairs for every measurement."""
    result = []
    for index, instr in enumerate(qc.data):
        if instr.operation.name == "measure":
            result.append((index, instr))
    return result


def get_outside_qubits(qc: QuantumCircuit, used_qubits) -> list:
    """Return the circuit's qubits that are not in used_qubits."""
    outside = []
    for qubit in qc.qubits:
        if qubit not in used_qubits:
            outside.append(qubit)
    return outside


def insert_at(qc: QuantumCircuit, index: int, instr) -> QuantumCircuit:
    """Return a copy of qc with instr inserted at index."""
    mutated = qc.copy()
    mutated.data.insert(index, instr)
    return mutated


def drop_at(qc: QuantumCircuit, index: int) -> QuantumCircuit:
    """Return a copy of qc with the instruction at index removed."""
    mutated = qc.copy()
    mutated.data.pop(index)
    return mutated


def replace_at(qc: QuantumCircuit, index: int, new_instrs: list) -> QuantumCircuit:
    """Return a copy of qc with the instruction at index replaced by new_instrs."""
    mutated = qc.copy()
    mutated.data.pop(index)
    position = index
    for instr in new_instrs:
        mutated.data.insert(position, instr)
        position = position + 1
    return mutated
