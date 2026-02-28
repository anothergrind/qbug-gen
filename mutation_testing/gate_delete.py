"""
Gate Deletion Mutation Operator
================================
Removes a randomly chosen non-measurement gate from the circuit.

What this operator does:
  1. Collect all non-measurement instructions in the circuit.
  2. Pick one at random.
  3. Return a new circuit with that instruction removed.

This models the bug class "gate omission" from the benchmark taxonomy.

Your task:
  Implement the body of GateDeletion.mutate().
  The two helpers below do the heavy lifting — read them in circuit_utils.py first.

Useful Qiskit concepts:
  - qc.data is a list of CircuitInstruction objects, in the order gates
    were added. You can index into it, pop from it, etc.
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data

  - qc.copy() makes a deep copy of the circuit so you never mutate
    the original in place.
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#copy

  - Each CircuitInstruction has .operation.name (e.g. 'h', 'cx', 'measure')
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
"""

from __future__ import annotations

import random  # noqa: F401 — you'll use this in the TODO below

from qiskit import QuantumCircuit

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, drop_at  # noqa: F401


class GateDeletion(MutationOperator):
    """Deletes a single randomly chosen non-measurement gate."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        # Step 1: get all (index, instruction) pairs that are not measurements.
        # get_gate_instrs() is in circuit_utils.py — read it before using it.
        gate_instrs = get_gate_instrs(qc)

        # Step 2: if there are no gates to delete, return an unchanged copy.
        if not gate_instrs:
            return qc.copy()

        # TODO: delete one randomly selected non-measurement instruction.
        # Requirements:
        #   - Selection should be random across eligible gate instructions.
        #   - Use helper utilities rather than rewriting deletion logic here.
        #   - Return a new circuit object.

        # Completion check:
        #   - Output circuit has exactly one fewer non-measurement instruction.
        #   - Measurement instructions are never selected for deletion.
        raise NotImplementedError
