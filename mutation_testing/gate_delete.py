"""GateDeletion: removes one random gate that isn't a measurement ("missing gate" bug)."""

import random

from qiskit import QuantumCircuit

from .base import MutationOperator
from .circuit_utils import drop_at, get_gate_instrs


class GateDeletion(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        gate_instrs = get_gate_instrs(qc)
        if len(gate_instrs) == 0:
            return qc.copy()

        index, instr = random.choice(gate_instrs)
        return drop_at(qc, index)
