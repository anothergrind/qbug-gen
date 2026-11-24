"""
QubitPermutation: picks a run of consecutive instructions and shuffles which
qubits they act on, using the same mapping for every instruction in the run
("block written on the wrong qubits" bug).

Example with the mapping q0 -> q1, q1 -> q0:
    H(q0), CX(q0, q1)   ->   H(q1), CX(q1, q0)

Measurements in the run are rewired too; classical bits never change.
"""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

from .base import MutationOperator


class QubitPermutation(MutationOperator):

    def __init__(self, min_window: int = 2):
        # Smallest number of instructions in the run (less if the circuit is shorter).
        self.min_window = min_window

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        n = len(qc.data)
        if n == 0:
            return qc.copy()

        start, end = self.pick_window(n)
        qubits = self.qubits_used(qc.data[start:end])
        if len(qubits) < 2:
            return qc.copy()

        shuffled = self.shuffle_until_different(qubits)
        qubit_map = {}
        for i in range(len(qubits)):
            qubit_map[qubits[i]] = shuffled[i]

        mutated = qc.copy()
        for i in range(start, end):
            instr = mutated.data[i]
            new_qubits = []
            for qubit in instr.qubits:
                new_qubits.append(qubit_map[qubit])
            mutated.data[i] = CircuitInstruction(instr.operation, new_qubits, instr.clbits)
        return mutated

    def pick_window(self, n: int):
        """Return (start, end) of a random run of at least min_window instructions."""
        size = min(self.min_window, n)
        start = random.randrange(n - size + 1)
        end = random.randint(start + size, n)
        return start, end

    def qubits_used(self, instrs) -> list:
        """Return each qubit used by instrs once, in the order first seen."""
        qubits = []
        for instr in instrs:
            for qubit in instr.qubits:
                if qubit not in qubits:
                    qubits.append(qubit)
        return qubits

    def shuffle_until_different(self, items: list) -> list:
        """Return a shuffled copy of items that isn't in the original order (needs 2+ items)."""
        shuffled = list(items)
        while shuffled == items:
            random.shuffle(shuffled)
        return shuffled
