"""
Global Phase Mutation Operator
==============================
Mutates the circuit's global_phase by adding or subtracting a random phase shift.

What this operator does:
  1. Randomly choose a phase shift (π/4, π/2, π, 3π/2)
  2. Either add or subtract it from the current global_phase
  3. Return the mutated circuit

This models bugs like:
  - Transpiler passes incorrectly modifying global_phase (Qiskit #16271, #16377)
  - DAG composition / layer recomposition losing or duplicating phase
  - Phase corrections applied incorrectly in optimization passes

Why it matters:
  Global phase is semantically crucial for controlled operations and
  when circuits are composed. Transpiler passes must preserve it, but
  many incorrectly add spurious phase or accumulate duplicate phase during
  composition.

Oracle note:
  Global phase never changes measurement counts, so these mutants can only be
  killed by a unitary-level oracle (e.g. Operator(a) == Operator(b), which is
  phase-sensitive) or by using the circuit as a controlled sub-circuit. Don't
  count survivors against a counts-based test suite.

Relevant Qiskit docs:
  - QuantumCircuit.global_phase:
    https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#global_phase
  - Operator.equiv() / Operator.data:
    https://docs.quantum.ibm.com/api/qiskit/qiskit.quantum_info.Operator
"""

from __future__ import annotations

import random
import numpy as np

from qiskit import QuantumCircuit
from .base import MutationOperator


# Phase shift candidates (in units of π)
PHASE_SHIFTS = [
    np.pi / 4,
    np.pi / 2,
    np.pi,
    3 * np.pi / 2,  # 2π is omitted: phase wraps mod 2π, so it would be a no-op
]


class GlobalPhaseMutation(MutationOperator):
    """Adds or subtracts a random phase shift to the circuit's global_phase."""

    def __init__(self, phase_shifts: list[float] | None = None):
        """
        Args:
            phase_shifts: List of candidate phase values to apply (in radians).
                         Defaults to PHASE_SHIFTS if None.
        """
        self.phase_shifts = phase_shifts or PHASE_SHIFTS

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        """Return a copy of qc with a random global phase shift applied."""
        if not qc.qubits and len(qc.data) == 0:
            # Empty circuit: no-op
            return qc.copy()

        qc_copy = qc.copy()

        # Choose a random phase shift and a random operation
        phase_shift = random.choice(self.phase_shifts)
        operation = random.choice([1, -1])  # Add or subtract

        # Apply the phase mutation
        qc_copy.global_phase += operation * phase_shift

        return qc_copy
