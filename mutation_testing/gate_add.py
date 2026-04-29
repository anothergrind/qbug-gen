"""
Gate Addition Mutation Operator
================================
Inserts a randomly chosen gate into the circuit at a random position.

What this operator does:
  1. Pick a random gate from the candidate set (single- or two-qubit).
  2. Apply it to a random qubit (or qubit pair for 2-qubit gates).
  3. Pick a random insertion point in qc.data.
  4. Return a new circuit with that gate spliced in.

This models bugs like "extra gate applied" or "incorrect gate ordering"
from the benchmark taxonomy.

Relevant Qiskit docs:
  - qc.qubits:          https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#qubits
  - CircuitInstruction: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - qc.data / insert:   https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data
  - Gate library:       https://docs.quantum.ibm.com/api/qiskit/circuit_library
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction
from qiskit.circuit.library import (
    HGate, XGate, YGate, ZGate, SGate, TGate,  # single-qubit
    CXGate, CZGate,                              # two-qubit
)

from .base import MutationOperator

# Candidate gates to insert — matches the gate set used in qiskit_rcg.py.
# Add more from qiskit.circuit.library as needed.
SINGLE_QUBIT_GATES = [HGate(), XGate(), YGate(), ZGate(), SGate(), TGate()]
TWO_QUBIT_GATES    = [CXGate(), CZGate()]


class GateAddition(MutationOperator):
    """Inserts a single randomly chosen gate at a random position."""

    def __init__(self, include_two_qubit: bool = True):
        # Setting include_two_qubit=False limits insertion to single-qubit
        # gates only — a simpler first pass.
        self.include_two_qubit = include_two_qubit


    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if not qc.qubits:
            return qc.copy()

        # Build the gate pool: always include single-qubit gates; add
        # two-qubit gates only when enabled and the circuit is large enough.
        gate_pool = list(SINGLE_QUBIT_GATES)

        if self.include_two_qubit and len(qc.qubits) >= 2:
            gate_pool += TWO_QUBIT_GATES

        gate = random.choice(gate_pool)

        # Build a CircuitInstruction for the chosen gate.
        # Two-qubit gates need two *distinct* qubits; single-qubit gates pick any one.
        if gate.num_qubits == 1:
            qubit = random.choice(qc.qubits)
            instruction = CircuitInstruction(gate, [qubit], [])
        else:
            qubits = random.sample(qc.qubits, 2)
            instruction = CircuitInstruction(gate, qubits, [])

        # Insert the instruction at a random position (0 = before all gates,
        # len(data) = after all gates) without touching the original circuit.
        qc_copy = qc.copy()

        insert_position = random.randint(0, len(qc_copy.data))
        qc_copy.data.insert(insert_position, instruction)

        return qc_copy

