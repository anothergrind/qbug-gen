"""
GlobalPhaseMutation: sets a non-zero global phase to zero, modelling transpiler
bugs that lose phase (Qiskit #16271, #16377).

Circuits whose global phase is already zero are left unchanged, since there is
no phase to lose. Global phase never changes measurement counts, so these
mutants can only be caught by comparing unitaries (Operator(a) == Operator(b))
or by using the circuit inside a controlled operation.
"""

from qiskit import QuantumCircuit

from .base import MutationOperator


class GlobalPhaseMutation(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        mutated = qc.copy()
        if qc.global_phase != 0:
            mutated.global_phase = 0
        return mutated
