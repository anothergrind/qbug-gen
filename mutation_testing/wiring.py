"""
Qubit wiring mutations: gates acting on the wrong qubits.

    QubitIndexSwap    moves one qubit of a random gate onto a different qubit,
                      e.g. H(q0) -> H(q2). If the circuit has no spare qubit for
                      that gate, two of the gate's own qubits are swapped instead.
    QubitPermutation  picks a run of consecutive instructions and shuffles which
                      qubits they act on, using the same mapping for all of them,
                      e.g. with q0 <-> q1:  H(q0), CX(q0, q1) -> H(q1), CX(q1, q0).
                      Measurements in the run are rewired too; classical bits never change.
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
