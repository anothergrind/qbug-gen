"""
State and phase mutations: wrong starting state or lost global phase.

    InitialStateMutation  puts an H, X or Y gate on a random qubit at the very start,
                          so that qubit no longer starts in |0>
    GlobalPhaseMutation   sets a non-zero global phase to zero, modelling transpiler
                          bugs that lose phase (Qiskit #16271, #16377). Circuits already
                          at phase zero are left unchanged.

Global phase never changes measurement counts, so GlobalPhaseMutation mutants can
only be caught by comparing unitaries (Operator(a) == Operator(b)) or by using the
circuit inside a controlled operation.
"""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction
from qiskit.circuit.library import HGate, XGate, YGate

from .base import MutationOperator
from .circuit_utils import insert_at

# Z, S and T are left out because they leave |0> unchanged.
STATE_PREP_GATES = [HGate(), XGate(), YGate()]


class InitialStateMutation(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if len(qc.qubits) == 0:
            return qc.copy()

        gate = random.choice(STATE_PREP_GATES)
        qubit = random.choice(qc.qubits)
        instr = CircuitInstruction(gate, [qubit], [])
        return insert_at(qc, 0, instr)


class GlobalPhaseMutation(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        mutated = qc.copy()
        if qc.global_phase != 0:
            mutated.global_phase = 0
        return mutated
