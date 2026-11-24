"""
ControlState: changes which control state a controlled gate fires on
("wrong control polarity" bug).

    CX fires on |1>    ->  fires on |0>
    CCX fires on |11>  ->  fires on a random other state: |00>, |01> or |10>
"""

import random

import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction, ControlledGate
from qiskit.quantum_info import Operator

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, replace_at


def target_does_nothing(gate: ControlledGate) -> bool:
    """True if the gate's target part is exactly the identity, e.g. CU1 with angle 2*pi.
    Changing the control state of such a gate would change nothing."""
    base = gate.base_gate
    if base.is_parameterized():
        return False
    identity = np.identity(2 ** base.num_qubits)
    return Operator(base) == Operator(identity)


class ControlState(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        eligible = []
        for index, instr in get_gate_instrs(qc):
            gate = instr.operation
            if isinstance(gate, ControlledGate) and not target_does_nothing(gate):
                eligible.append((index, instr))

        if len(eligible) == 0:
            return qc.copy()

        index, instr = random.choice(eligible)
        old_gate = instr.operation

        # A gate with n controls has 2^n possible control states, numbered 0 to 2^n - 1.
        other_states = []
        for state in range(2 ** old_gate.num_ctrl_qubits):
            if state != old_gate.ctrl_state:
                other_states.append(state)

        # to_mutable() gives a copy, so the original circuit's gate is untouched.
        new_gate = old_gate.to_mutable()
        new_gate.ctrl_state = random.choice(other_states)

        new_instr = CircuitInstruction(new_gate, instr.qubits, instr.clbits)
        return replace_at(qc, index, [new_instr])
