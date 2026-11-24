"""
Controlled-gate mutations: wrong control wiring or polarity.

    ControlTargetSwap  rewires one controlled gate:
                         internal swap:      CX(c, t) -> CX(t, c)    CCX(c1, c2, t) -> CCX(c1, t, c2)
                         external redirect:  CX(c, t) -> CX(q, t)    q is a qubit the gate didn't use
    ControlState       changes which control state a gate fires on:
                         CX fires on |1> -> |0>,   CCX fires on |11> -> |00>, |01> or |10>

Gate angles (CP, CRX, ...) are kept as they are.
"""

import random

import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction, ControlledGate
from qiskit.quantum_info import Operator

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, get_outside_qubits, replace_at

CONTROLLED_GATES = {"cx", "cy", "cz", "ch", "cp", "crx", "cry", "crz", "ccx", "ccz"}

# Swapping the qubits of these gates changes nothing (CZ(a, b) == CZ(b, a)),
# so they only get an external redirect.
SYMMETRIC_GATES = {"cz", "cp", "ccz"}


class ControlTargetSwap(MutationOperator):

    def __init__(self, external_qubit_prob: float = 0.25):
        # Chance of an external redirect instead of an internal swap.
        self.external_qubit_prob = external_qubit_prob

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        eligible = []
        for index, instr in get_gate_instrs(qc):
            name = instr.operation.name
            if name not in CONTROLLED_GATES:
                continue
            # A symmetric gate needs a spare qubit to be redirected to.
            if name in SYMMETRIC_GATES and len(get_outside_qubits(qc, instr.qubits)) == 0:
                continue
            eligible.append((index, instr))

        if len(eligible) == 0:
            return qc.copy()

        index, instr = random.choice(eligible)
        qubits = list(instr.qubits)
        outside = get_outside_qubits(qc, qubits)

        if self.should_redirect(instr, outside):
            slot = random.randrange(len(qubits))
            qubits[slot] = random.choice(outside)
        else:
            # Swap the target (last slot) with one control. Two controls are
            # never swapped with each other because CCX(c1, c2, t) == CCX(c2, c1, t).
            target_slot = len(qubits) - 1
            control_slot = random.randrange(target_slot)
            control_qubit = qubits[control_slot]
            qubits[control_slot] = qubits[target_slot]
            qubits[target_slot] = control_qubit

        new_instr = CircuitInstruction(instr.operation, qubits, instr.clbits)
        return replace_at(qc, index, [new_instr])

    def should_redirect(self, instr, outside: list) -> bool:
        """Return True for an external redirect, False for an internal swap."""
        if len(outside) == 0:
            return False
        if instr.operation.name in SYMMETRIC_GATES:
            return True
        return random.random() < self.external_qubit_prob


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
