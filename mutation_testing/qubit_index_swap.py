"""
Qubit Index Swap Mutation Operator
====================================
Picks a single gate at random and redirects one of its qubit slots to a
different qubit in the circuit.

What this operator does:
  1. Collect all non-measurement gate instructions.
  2. Pick one at random.
  3. Pick one of its qubit slots at random.
  4. Replace that slot with a qubit not currently used by the instruction
     (external redirect), or — if no outside qubit exists — swap two slots
     within the gate (internal swap, requires ≥ 2 qubits).
  5. Return the new, mutated circuit.

This models the bug class "off-by-one qubit index" — targeting the wrong
physical qubit when writing or generating a circuit.

Examples:
  Single-qubit gate:
    H(q[0])         →  H(q[2])          # slot 0 redirected to q[2]

  Two-qubit gate (non-controlled):
    SWAP(q[0], q[1])  →  SWAP(q[2], q[1])  # slot 0 redirected
    SWAP(q[0], q[1])  →  SWAP(q[0], q[2])  # slot 1 redirected

  Internal swap fallback (circuit has no outside qubit for the gate):
    SWAP(q[0], q[1])  →  SWAP(q[1], q[0])  # slots flipped

Note on parameterized gates (RX, RY, RZ, P, CP, CRX, …):
  Only the qubit wiring is mutated — gate angles/parameters are preserved.

Useful Qiskit concepts:
  - instr.operation.num_qubits — arity of the gate
  - instr.qubits — ordered tuple of Qubit objects
  - CircuitInstruction(gate, qubits, clbits) — wraps a gate + wiring
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - replace_at() in circuit_utils.py swaps one instruction for a list
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data

  Gate library reference:
    https://docs.quantum.ibm.com/api/qiskit/circuit_library
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, replace_at


class QubitIndexSwap(MutationOperator):
    """
    Redirects one qubit slot of a randomly chosen gate to a different qubit.

    For each candidate instruction the operator:
      - Prefers an *external redirect*: pick one slot, replace it with a
        qubit that is not currently wired into the gate.
      - Falls back to an *internal swap* when the circuit has no outside
        qubits available for that gate (only possible for gates with ≥ 2
        qubit slots).

    Gates with a single qubit slot that have no outside qubit available
    are skipped from the eligible set entirely (nothing to redirect to).
    """

    def _outside_qubits(self, qc: QuantumCircuit, used: list) -> list:
        """Return circuit qubits not currently wired into the gate."""
        used_set = set(used)
        return [q for q in qc.qubits if q not in used_set]

    def _mutate(
        self, qc: QuantumCircuit, idx: int, instr: CircuitInstruction
    ) -> QuantumCircuit:
        """
        Rewire one qubit slot of the instruction.

        Strategy A — external redirect (preferred):
          Pick one slot at random and replace it with a qubit from outside
          the gate's current wiring.

        Strategy B — internal swap (fallback when no outside qubit exists):
          Swap two randomly chosen slots within the gate.
          Only applicable for gates with ≥ 2 qubit slots.
        """
        qubits = list(instr.qubits)
        outside = self._outside_qubits(qc, qubits)

        if outside:
            # Strategy A: redirect one slot to an outside qubit.
            pos = random.randrange(len(qubits))
            qubits[pos] = random.choice(outside)
        else:
            # Strategy B: swap two distinct slots within the gate.
            # Caller guarantees len(qubits) >= 2 in this branch.
            i, j = random.sample(range(len(qubits)), 2)
            qubits[i], qubits[j] = qubits[j], qubits[i]

        new_instr = CircuitInstruction(instr.operation, qubits, instr.clbits)
        return replace_at(qc, idx, [new_instr])

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        gate_instrs = get_gate_instrs(qc)

        eligible = []
        for idx, instr in gate_instrs:
            qubits = list(instr.qubits)
            outside = self._outside_qubits(qc, qubits)
            # An instruction is eligible if we can either redirect externally
            # or perform an internal swap (requires ≥ 2 slots).
            if outside or len(qubits) >= 2:
                eligible.append((idx, instr))

        if not eligible:
            return qc.copy()

        idx, instr = random.choice(eligible)
        return self._mutate(qc, idx, instr)
