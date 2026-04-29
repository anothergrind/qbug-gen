"""
Gate Deletion Mutation Operator
================================
Removes a randomly chosen non-measurement gate from the circuit.

What this operator does:
  1. Collect all non-measurement instructions in the circuit.
  2. Pick one at random.
  3. Return a new circuit with that instruction removed.

This models the bug class "gate omission" from the benchmark taxonomy.
The heavy lifting is delegated to helpers in circuit_utils.py.

Relevant Qiskit docs:
  - qc.data:            https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data
  - qc.copy():          https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#copy
  - CircuitInstruction: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
"""

from __future__ import annotations

import random
from qiskit import QuantumCircuit

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, drop_at  # noqa: F401


class GateDeletion(MutationOperator):
    """Deletes a single randomly chosen non-measurement gate."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        # Collect all non-measurement (index, instruction) pairs.
        gate_instrs = get_gate_instrs(qc)

        if not gate_instrs:
            return qc.copy()

        # Pick one gate at random and remove it from a copied circuit.
        delete_position = random.choice(gate_instrs)[0]
        return drop_at(qc, delete_position)