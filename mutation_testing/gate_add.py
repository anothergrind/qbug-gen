"""GateAddition: inserts one random gate at a random position ("extra gate" bug)."""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

from .base import MutationOperator
from .circuit_utils import SINGLE_QUBIT_GATES, TWO_QUBIT_GATES, insert_at


class GateAddition(MutationOperator):

    def __init__(self, include_two_qubit: bool = True):
        # Set to False to only insert single-qubit gates.
        self.include_two_qubit = include_two_qubit

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if len(qc.qubits) == 0:
            return qc.copy()

        gate_pool = list(SINGLE_QUBIT_GATES)
        if self.include_two_qubit and len(qc.qubits) >= 2:
            gate_pool = gate_pool + TWO_QUBIT_GATES

        gate = random.choice(gate_pool)
        if gate.num_qubits == 1:
            qubits = [random.choice(qc.qubits)]
        else:
            qubits = random.sample(qc.qubits, 2)  # two different qubits

        instr = CircuitInstruction(gate, qubits, [])
        position = random.randint(0, len(qc.data))  # 0 = start, len(qc.data) = end
        return insert_at(qc, position, instr)
