"""Base class that every mutation operator inherits from."""

import abc

from qiskit import QuantumCircuit


class MutationOperator(abc.ABC):
    """Makes one small change (a "bug") to a copy of a circuit."""

    @abc.abstractmethod
    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        """Return one mutated copy of qc, leaving qc itself unchanged.

        If the operator can't be applied, return an unchanged copy.
        """

    def get_mutants(self, qc: QuantumCircuit, n: int = 1) -> list[QuantumCircuit]:
        """Return up to n mutants, leaving out any that came back unchanged
        so they can't be counted as surviving mutants."""
        mutants = []
        for _ in range(n):
            mutant = self.mutate(qc)
            if mutant != qc:
                mutants.append(mutant)
        return mutants
