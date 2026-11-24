"""
Gate mutations: wrong, missing or extra gates.

    GateAddition                inserts a random gate at a random position
    GateDeletion                removes a random gate (not a measurement)
    ReplaceGateSubstitution     swaps a gate for a different gate on the same qubits
    EquivalentGateSubstitution  swaps a gate for gates that do exactly the same thing,
                                which tests how strict the oracle is:
                                X -> H Z H, Z -> H X H, S -> T T,
                                CX(c, t) -> H(t) CZ(c, t) H(t), CZ(c, t) -> H(t) CX(c, t) H(t)
"""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction
from qiskit.circuit.library import CXGate, CZGate, HGate, TGate, XGate, ZGate

from .base import MutationOperator
from .circuit_utils import (
    SINGLE_QUBIT_GATES,
    TWO_QUBIT_GATES,
    drop_at,
    get_gate_instrs,
    insert_at,
    replace_at,
)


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


class GateDeletion(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        gate_instrs = get_gate_instrs(qc)
        if len(gate_instrs) == 0:
            return qc.copy()

        index, instr = random.choice(gate_instrs)
        return drop_at(qc, index)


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
