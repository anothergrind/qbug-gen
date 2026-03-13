"""
Shared utility functions for quantum circuit mutation operators.

All mutation operators should import helpers from here to avoid
duplicating circuit-traversal logic.

Key Qiskit data model:
  qc.data  — list of CircuitInstruction objects, one per gate/measurement
             in the order they were appended to the circuit.

  Each CircuitInstruction has:
    .operation  — the Gate object (e.g. HGate(), CXGate(), Measure())
    .operation.name  — string name: 'h', 'x', 'cx', 'measure', etc.
    .qubits     — tuple of Qubit objects the instruction acts on
    .clbits     — tuple of Clbit objects (non-empty only for measurements)

Qiskit docs:
  - CircuitInstruction: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - QuantumCircuit.data: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data
"""

from __future__ import annotations

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction


def get_gate_instrs(qc: QuantumCircuit) -> list[tuple[int, CircuitInstruction]]:
    """Return (index, instruction) pairs for all non-measurement instructions.

    The index is the instruction's position in qc.data, which you'll need
    when removing or replacing it.
    """
    return [
        (i, instr)
        for i, instr in enumerate(qc.data)
        if instr.operation.name != "measure"
    ]


def get_measurement_instrs(qc: QuantumCircuit) -> list[tuple[int, CircuitInstruction]]:
    """Return (index, instruction) pairs for all measurement instructions."""
    return [
        (i, instr)
        for i, instr in enumerate(qc.data)
        if instr.operation.name == "measure"
    ]


def drop_at(qc: QuantumCircuit, index: int) -> QuantumCircuit:
    """Return a copy of qc with the instruction at `index` removed."""
    mutated = qc.copy()
    mutated.data.pop(index)
    return mutated


def replace_at(
    qc: QuantumCircuit,
    index: int,
    new_instrs: list[CircuitInstruction],
) -> QuantumCircuit:
    """Return a copy of qc with the instruction at `index` replaced by
    the sequence in new_instrs.
    """
    mutated = qc.copy()
    mutated.data.pop(index)
    for offset, instr in enumerate(new_instrs):
        mutated.data.insert(index + offset, instr)
    return mutated
