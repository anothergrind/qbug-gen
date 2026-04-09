"""
Qubit Permutation Mutation Operator
=====================================
Selects a contiguous region of the circuit and applies a single random
qubit permutation consistently to every instruction in that region.

What this operator does:
  1. Pick a random contiguous window [start, end) of instructions.
  2. Collect all distinct qubits that appear anywhere in the window.
  3. Generate a random non-identity permutation of those qubits.
  4. Re-wire every instruction in the window using the permutation.
  5. Return the new, mutated circuit.

This models the bug class "wrong qubit layout" — where an entire sub-block
of a circuit was written or generated targeting the wrong set of qubits.
The consistent remapping distinguishes this from QubitIndexSwap, which
changes only a single instruction.

Example (two-instruction window, qubits q0/q1/q2):
  Original region:
    H(q[0])
    CX(q[0], q[1])
    RZ(q[1])

  Permutation applied: {q[0] → q[1], q[1] → q[0], q[2] → q[2]}

  Mutated region:
    H(q[1])
    CX(q[1], q[0])
    RZ(q[0])

Note on parameterized gates (RZ, RX, RY, CP, CRX, …):
  Only the qubit wiring is mutated — gate angles/parameters are preserved.

Note on measurements:
  Measurement instructions inside the window are also re-wired so that the
  permutation is applied consistently.  Classical bits are never changed.

Useful Qiskit concepts:
  - qc.data — list of CircuitInstruction, one per gate/measurement
  - instr.qubits — ordered tuple of Qubit objects
  - CircuitInstruction(gate, qubits, clbits) — wraps a gate + wiring
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - QuantumCircuit.data is a mutable QuantumCircuitData sequence;
    individual entries can be replaced via index assignment on a copy.

  Gate library reference:
    https://docs.quantum.ibm.com/api/qiskit/circuit_library
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

from .base import MutationOperator


class QubitPermutation(MutationOperator):
    """
    Remaps qubit wiring across a randomly chosen contiguous region.

    The same permutation is applied to every instruction in the window,
    so relative connectivity within the region is consistently shifted.

    Parameters
    ----------
    min_window : int
        Minimum number of instructions the region must span.  Default 2
        (ensures the permutation touches more than one instruction when
        the circuit is large enough).
    """

    def __init__(self, min_window: int = 2):
        self.min_window = min_window

    def _pick_window(self, n: int) -> tuple[int, int]:
        """
        Return a random [start, end) window into qc.data.

        Tries to honour self.min_window, but falls back to a smaller
        window when the circuit is too short.
        """
        effective_min = min(self.min_window, n)
        start = random.randrange(n - effective_min + 1)
        end = random.randint(start + effective_min, n)
        return start, end

    @staticmethod
    def _collect_qubits(instrs: list[CircuitInstruction]) -> list:
        """Return the distinct qubits that appear in the instruction list,
        in first-seen order."""
        seen: set = set()
        result = []
        for instr in instrs:
            for q in instr.qubits:
                if q not in seen:
                    seen.add(q)
                    result.append(q)
        return result

    @staticmethod
    def _random_nonidentity_permutation(items: list) -> list:
        """Return a shuffled copy of items that differs from the original."""
        permuted = items[:]
        if len(permuted) < 2:
            return permuted   # cannot permute — caller handles this
        # Keep shuffling until we get something that actually moves at least
        # one qubit (avoids returning the trivial identity).
        for _ in range(100):          # guard against astronomically bad luck
            random.shuffle(permuted)
            if permuted != items:
                return permuted
        # Fallback: deterministic swap of the first two elements.
        permuted[0], permuted[1] = permuted[1], permuted[0]
        return permuted

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        n = len(qc.data)
        if n == 0:
            return qc.copy()

        start, end = self._pick_window(n)
        window = list(qc.data[start:end])

        original_qubits = self._collect_qubits(window)
        if len(original_qubits) < 2:
            # Only one distinct qubit in the window — nothing to permute.
            return qc.copy()

        permuted_qubits = self._random_nonidentity_permutation(original_qubits)
        qubit_map: dict = dict(zip(original_qubits, permuted_qubits))

        mutated = qc.copy()
        for i in range(start, end):
            instr = mutated.data[i]
            new_qubits = tuple(qubit_map.get(q, q) for q in instr.qubits)
            mutated.data[i] = CircuitInstruction(
                instr.operation, new_qubits, instr.clbits
            )

        return mutated
