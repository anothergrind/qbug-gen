"""
Equivalent Gate Substitution Mutation Operator
================================================
Replaces a gate with a semantically equivalent sequence of gates.

The mutated circuit produces the same output distribution as the
original on all inputs — the bug is purely structural. This makes it
the hardest operator for a test suite to catch, and the most
research-relevant: it stress-tests oracle strength (see README).

Gate equivalences used here (all exact, no global-phase issues):

  Single-qubit:
    X(q)  →  H(q), Z(q), H(q)      because HZH = X
    Z(q)  →  H(q), X(q), H(q)      because HXH = Z
    S(q)  →  T(q), T(q)            because T² = S = Z^0.5

  Two-qubit:
    CX(c,t)  →  H(t), CZ(c,t), H(t)
    CZ(c,t)  →  H(t), CX(c,t), H(t)

  Reference: Nielsen & Chuang §4.2
  Gate library: https://docs.quantum.ibm.com/api/qiskit/circuit_library

Useful Qiskit concepts:
  - instr.operation.name — string gate name ('h', 'x', 'cx', etc.)
  - instr.qubits — tuple of Qubit objects the instruction acts on
  - CircuitInstruction(gate, qubits) — wraps a gate into an instruction
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - replace_at() in circuit_utils.py swaps one instruction for a list
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction
from qiskit.circuit.library import (
    HGate,
    XGate,
    YGate,
    ZGate,
    SGate,
    TGate,
    CXGate,
    CZGate,
)

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, replace_at


SINGLE_QUBIT_GATES = [HGate(), XGate(), YGate(), ZGate(), SGate(), TGate()]
TWO_QUBIT_GATES = [CXGate(), CZGate()]


def _equivalences(instr: CircuitInstruction) -> list[list[CircuitInstruction]]:
    """Return all known equivalent sequences for instr, or None if unsupported.

    Each entry is a list of CircuitInstructions that together are
    semantically equivalent to instr.
    """
    name   = instr.operation.name
    qubits = instr.qubits

    if name == "x":
        q = qubits[0]
        return [[CircuitInstruction(HGate(), [q]),
                 CircuitInstruction(ZGate(), [q]),
                 CircuitInstruction(HGate(), [q])]]

    if name == "z":
        q = qubits[0]
        return [[CircuitInstruction(HGate(), [q]),
                 CircuitInstruction(XGate(), [q]),
                 CircuitInstruction(HGate(), [q])]]

    if name == "s":
        q = qubits[0]
        return [[CircuitInstruction(TGate(), [q]),
                 CircuitInstruction(TGate(), [q])]]

    if name == "cx":
        c, t = qubits
        return [[CircuitInstruction(HGate(),  [t]),
                 CircuitInstruction(CZGate(), [c, t]),
                 CircuitInstruction(HGate(),  [t])]]

    if name == "cz":
        c, t = qubits
        return [[CircuitInstruction(HGate(),  [t]),
                 CircuitInstruction(CXGate(), [c, t]),
                 CircuitInstruction(HGate(),  [t])]]

    return None


class EquivalentGateSubstitution(MutationOperator):
    """Replaces one gate with a semantically equivalent gate sequence."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        gate_instrs = get_gate_instrs(qc)

        # Filter to only instructions that have a known equivalence.
        eligible = [
            (idx, instr) for idx, instr in gate_instrs
            if _equivalences(instr) is not None
        ]

        if not eligible:
            return qc.copy()

        # TODO (1): randomly choose one eligible instruction to mutate.
        idx, instr = random.choice(eligible)

        # TODO (2): obtain the equivalent replacement candidates for that
        # instruction and randomly choose one replacement sequence.
        candidates = _equivalences(instr)
        replacement = random.choice(candidates)

        # TODO (3): replace the selected instruction in a copied circuit
        # and return the result.
        return replace_at(qc, idx, replacement)

class ReplaceGateSubstitution(MutationOperator):
    """Replace one random non-measurement gate with a different gate of the same arity."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        # (index, CircuitInstruction) pairs for every non-measurement gate
        gate_instrs = get_gate_instrs(qc)

        # list of gates we can change (must have a valid replacement)
        eligible = []
        for idx, instr in gate_instrs:
            arity = instr.operation.num_qubits
            pool = []

            if arity == 1:
                # Add every 1-qubit gate that isn't the current gate
                for g in SINGLE_QUBIT_GATES:
                    if g.name != instr.operation.name:
                        pool.append(g)
            elif arity == 2:
                # Add every 2-qubit gate that isn't the current gate
                for g in TWO_QUBIT_GATES:
                    if g.name != instr.operation.name:
                        pool.append(g)
            # We don't care about qubits that are greater than 2, so the pool stays empty

            if pool:
                eligible.append((idx, instr, pool))

        if not eligible:
            return qc.copy()

        # Pick a random gate to replace and a random substitute from its pool
        idx, instr, replacement_pool = random.choice(eligible)
        new_gate = random.choice(replacement_pool)

        replacement = [CircuitInstruction(new_gate, instr.qubits, instr.clbits)]

        return replace_at(qc, idx, replacement)
