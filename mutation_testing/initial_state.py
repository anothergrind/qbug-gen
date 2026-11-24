"""
InitialStateMutation: puts an H, X or Y gate on a random qubit at the very start
of the circuit, so that qubit no longer starts in |0> ("wrong initial state" bug).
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
