"""
GlobalPhaseMutation: adds or subtracts a random amount from the circuit's global
phase. Models transpiler bugs that add or lose phase (Qiskit #16271, #16377).

Global phase never changes measurement counts, so these mutants can only be
caught by comparing unitaries (Operator(a) == Operator(b)) or by using the
circuit inside a controlled operation. Don't count survivors against a
counts-based test suite.
"""

import random

import numpy as np
from qiskit import QuantumCircuit

from .base import MutationOperator

# 2*pi is left out: phase wraps around at 2*pi, so it would change nothing.
PHASE_SHIFTS = [np.pi / 4, np.pi / 2, np.pi, 3 * np.pi / 2]


class GlobalPhaseMutation(MutationOperator):

    def __init__(self, phase_shifts: list | None = None):
        # Candidate shifts in radians.
        if phase_shifts is None:
            phase_shifts = PHASE_SHIFTS
        self.phase_shifts = phase_shifts

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if len(qc.qubits) == 0 and len(qc.data) == 0:
            return qc.copy()

        shift = random.choice(self.phase_shifts)
        sign = random.choice([1, -1])

        mutated = qc.copy()
        mutated.global_phase = mutated.global_phase + sign * shift
        return mutated
