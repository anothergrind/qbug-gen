"""
EquivalentGateSubstitution: replaces a gate with gates that do exactly the same
thing. The circuit's behaviour doesn't change, so this tests how strict the
test oracle is (see Nielsen & Chuang 4.2):
    X -> H Z H     Z -> H X H     S -> T T
    CX(c, t) -> H(t) CZ(c, t) H(t)     CZ(c, t) -> H(t) CX(c, t) H(t)

ReplaceGateSubstitution: replaces a gate with a different gate on the same
qubits ("wrong gate" bug).
"""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction
from qiskit.circuit.library import CXGate, CZGate, HGate, TGate, XGate, ZGate

from .base import MutationOperator
from .circuit_utils import SINGLE_QUBIT_GATES, TWO_QUBIT_GATES, get_gate_instrs, replace_at


def equivalent_sequence(instr):
    """Return a list of instructions that does the same as instr, or None if there isn't one."""
    name = instr.operation.name

    if name == "x":
        q = instr.qubits[0]
        return [
            CircuitInstruction(HGate(), [q]),
            CircuitInstruction(ZGate(), [q]),
            CircuitInstruction(HGate(), [q]),
        ]

    if name == "z":
        q = instr.qubits[0]
        return [
            CircuitInstruction(HGate(), [q]),
            CircuitInstruction(XGate(), [q]),
            CircuitInstruction(HGate(), [q]),
        ]

    if name == "s":
        q = instr.qubits[0]
        return [
            CircuitInstruction(TGate(), [q]),
            CircuitInstruction(TGate(), [q]),
        ]

    if name == "cx":
        control = instr.qubits[0]
        target = instr.qubits[1]
        return [
            CircuitInstruction(HGate(), [target]),
            CircuitInstruction(CZGate(), [control, target]),
            CircuitInstruction(HGate(), [target]),
        ]

    if name == "cz":
        control = instr.qubits[0]
        target = instr.qubits[1]
        return [
            CircuitInstruction(HGate(), [target]),
            CircuitInstruction(CXGate(), [control, target]),
            CircuitInstruction(HGate(), [target]),
        ]

    return None


def other_gates_of_same_size(instr) -> list:
    """Return the gates from our pools that act on as many qubits as instr, except instr's own gate."""
    num_qubits = instr.operation.num_qubits
    if num_qubits == 1:
        pool = SINGLE_QUBIT_GATES
    elif num_qubits == 2:
        pool = TWO_QUBIT_GATES
    else:
        return []

    others = []
    for gate in pool:
        if gate.name != instr.operation.name:
            others.append(gate)
    return others


class EquivalentGateSubstitution(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        eligible = []
        for index, instr in get_gate_instrs(qc):
            if equivalent_sequence(instr) is not None:
                eligible.append((index, instr))

        if len(eligible) == 0:
            return qc.copy()

        index, instr = random.choice(eligible)
        return replace_at(qc, index, equivalent_sequence(instr))


class ReplaceGateSubstitution(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        eligible = []
        for index, instr in get_gate_instrs(qc):
            replacements = other_gates_of_same_size(instr)
            if len(replacements) > 0:
                eligible.append((index, instr, replacements))

        if len(eligible) == 0:
            return qc.copy()

        index, instr, replacements = random.choice(eligible)
        new_gate = random.choice(replacements)
        new_instr = CircuitInstruction(new_gate, instr.qubits, instr.clbits)
        return replace_at(qc, index, [new_instr])
