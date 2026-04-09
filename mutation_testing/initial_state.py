"""
Initial State Mutation Operator
================================
Corrupts the initial state of a randomly chosen qubit by inserting a
state-preparation gate at the very beginning of the circuit (position 0).

What this operator does:
  1. Pick a random qubit from qc.qubits.
  2. Pick a random gate from the STATE_PREP_GATES pool (see below).
  3. Build a CircuitInstruction wrapping that gate and the chosen qubit.
  4. Insert it at position 0 in qc.data — before all other gates.
  5. Return the mutated copy.

In Qiskit, all qubits start in |0⟩ by default. This operator models the
bug class "wrong initial state" — where a qubit is inadvertently prepared
in a different state before the rest of the circuit executes.

Examples:
  Insert H(q)  →  qubit starts in |+⟩ = (|0⟩ + |1⟩)/√2  (superposition)
  Insert X(q)  →  qubit starts in |1⟩                     (bit-flip)
  Insert Y(q)  →  qubit starts in i|1⟩  ≈  |1⟩ up to global phase

Design decisions:
  - Gate pool is intentionally restricted to STATE_PREP_GATES — only gates
    that nontrivially transform |0⟩. Z, S and T all satisfy Z|0⟩ = |0⟩,
    S|0⟩ = |0⟩, T|0⟩ = |0⟩, so including them would silently produce
    a zero-effect mutation and are therefore excluded.
  - Insertion is always at index 0 (unlike GateAddition, which inserts at a
    random position). This is intentional: the bug is specifically about the
    starting state, not an extra mid-circuit gate.
  - Only one qubit's initial state is changed per call.

Useful Qiskit concepts:
  - qc.qubits — list of Qubit objects in the circuit.
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#qubits

  - CircuitInstruction(gate, qubits) — wraps a gate + its target qubits
    into an instruction you can insert into qc.data.
    Example:
      from qiskit.circuit import CircuitInstruction
      from qiskit.circuit.library import HGate
      instr = CircuitInstruction(HGate(), [qubit])
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction

  - qc.data.insert(0, instr) — inserts instr at position 0, i.e., before
    every other gate in the circuit.
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data

  - Gate library reference:
    https://docs.quantum.ibm.com/api/qiskit/circuit_library
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction
from qiskit.circuit.library import HGate, XGate, YGate  # only gates that change |0⟩

from .base import MutationOperator

# Z|0⟩ = |0⟩, S|0⟩ = |0⟩, T|0⟩ = |0⟩ are excluded as they don't change the initial state
STATE_PREP_GATES = [HGate(), XGate(), YGate()]


class InitialStateMutation(MutationOperator):
    """Inserts a state-preparation gate at position 0 on a random qubit."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if not qc.qubits:
            return qc.copy()

        # randomly chooses a gate from the state-preparation pool
        gate = random.choice(STATE_PREP_GATES)

        # randomly chooses a qubit
        qubit = random.choice(qc.qubits)
        instruction = CircuitInstruction(gate, [qubit], [])

        # inserts the gate at the beginning of the circuit
        qc_copy = qc.copy()
        qc_copy.data.insert(0, instruction)
        return qc_copy
