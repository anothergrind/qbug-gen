"""
QubitIndexSwap: moves one qubit of a random gate onto a different qubit,
e.g. H(q0) -> H(q2) ("off-by-one qubit index" bug).

If the circuit has no spare qubit for that gate, two of the gate's own qubits
are swapped instead, e.g. SWAP(q0, q1) -> SWAP(q1, q0).
"""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, get_outside_qubits, replace_at


class QubitIndexSwap(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        # A gate can be mutated if there is a spare qubit to move onto,
        # or if it has at least two qubits to swap.
        eligible = []
        for index, instr in get_gate_instrs(qc):
            outside = get_outside_qubits(qc, instr.qubits)
            if len(outside) > 0 or len(instr.qubits) >= 2:
                eligible.append((index, instr))

        if len(eligible) == 0:
            return qc.copy()

        index, instr = random.choice(eligible)
        qubits = list(instr.qubits)
        outside = get_outside_qubits(qc, qubits)

        if len(outside) > 0:
            slot = random.randrange(len(qubits))
            qubits[slot] = random.choice(outside)
        else:
            slots = random.sample(range(len(qubits)), 2)
            first_qubit = qubits[slots[0]]
            qubits[slots[0]] = qubits[slots[1]]
            qubits[slots[1]] = first_qubit

        new_instr = CircuitInstruction(instr.operation, qubits, instr.clbits)
        return replace_at(qc, index, [new_instr])
