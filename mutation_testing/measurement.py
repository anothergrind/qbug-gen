"""
Measurement mutations: missing or premature measurements.

    MeasurementDeletion   removes a random measurement
    MeasurementInsertion  measures a random qubit at a random point
"""

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction, ClassicalRegister
from qiskit.circuit.library import Measure

from .base import MutationOperator
from .circuit_utils import drop_at, get_measurement_instrs


class MeasurementDeletion(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        measurements = get_measurement_instrs(qc)
        if len(measurements) == 0:
            return qc.copy()

        index, instr = random.choice(measurements)
        return drop_at(qc, index)


class MeasurementInsertion(MutationOperator):

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if len(qc.qubits) == 0:
            return qc.copy()

        mutated = qc.copy()
        qubit = random.choice(mutated.qubits)
        position = random.randint(0, len(mutated.data))

        # Store the result in a new 1-bit register so no existing result is overwritten.
        register = ClassicalRegister(1, name=f"mut_m_{position}")
        mutated.add_register(register)

        instr = CircuitInstruction(Measure(), [qubit], [register[0]])
        mutated.data.insert(position, instr)
        return mutated
