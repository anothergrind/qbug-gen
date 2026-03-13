"""
Base class for quantum circuit mutation operators.

All mutation operators in this project inherit from MutationOperator.
Each operator implements mutate(), which takes a QuantumCircuit and
returns a single mutated copy.

Qiskit docs:
  - QuantumCircuit:  https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit
  - qc.copy():       https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#copy
"""

import abc
from qiskit import QuantumCircuit


class MutationOperator(abc.ABC):
    """Abstract base class for all quantum circuit mutation operators."""

    @abc.abstractmethod
    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        """Return a single mutated copy of the circuit.

        The original circuit must not be modified in place.
        If the operator cannot be applied (e.g. no eligible instructions),
        return qc.copy() unchanged.
        """
        ...

    def get_mutants(self, qc: QuantumCircuit, n: int = 1) -> list[QuantumCircuit]:
        """Generate n independently mutated copies of the circuit."""
        return [self.mutate(qc) for _ in range(n)]
