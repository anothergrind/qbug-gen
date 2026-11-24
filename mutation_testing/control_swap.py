"""
ControlTargetSwap: rewires one controlled gate ("wrong qubit order" bug).

Two ways to rewire:
    internal swap:      CX(c, t) -> CX(t, c)      CCX(c1, c2, t) -> CCX(c1, t, c2)
    external redirect:  CX(c, t) -> CX(q, t)      where q is a qubit the gate didn't use

Gate angles (CP, CRX, ...) are kept as they are.
"""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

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
