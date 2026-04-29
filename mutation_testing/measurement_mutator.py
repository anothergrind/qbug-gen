"""
Measurement Mutation Operators
================================
Two operators live here:
  - MeasurementDeletion  — removes a randomly chosen measurement.
  - MeasurementInsertion — adds a new measurement on a random qubit.

Why measurements are special:
  Unlike unitary gates, measurements are irreversible — they collapse
  the quantum state and write a classical bit. Deleting one means a
  qubit's value is never read; inserting one mid-circuit forces an
  early collapse. Both are realistic bug classes:
    - "measurement omitted"   → MeasurementDeletion
    - "premature measurement" → MeasurementInsertion
    - "wrong qubit measured"  → deletion + insertion on a different qubit

Implementation note for MeasurementInsertion:
  Every Qiskit measurement requires a target classical bit (Clbit).
  Rather than reusing an existing Clbit (which would overwrite a prior
  result), we add a fresh single-bit ClassicalRegister to the copied
  circuit before inserting the measurement instruction.

Relevant Qiskit docs:
  - Measure gate:        https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.library.Measure
  - ClassicalRegister:   https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.ClassicalRegister
  - CircuitInstruction:  https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - QuantumCircuit.data: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import ClassicalRegister, CircuitInstruction
from qiskit.circuit.library import Measure

from .base import MutationOperator
from .circuit_utils import get_measurement_instrs, drop_at


class MeasurementDeletion(MutationOperator):
    """Removes a single randomly chosen measurement."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        meas_instrs = get_measurement_instrs(qc)

        if not meas_instrs:
            return qc.copy()

        # Pick one measurement at random and remove it from a copied circuit.
        delete_position = random.choice(meas_instrs)[0]
        return drop_at(qc, delete_position)


class MeasurementInsertion(MutationOperator):
    """Inserts a new measurement on a randomly chosen qubit."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if not qc.qubits:
            return qc.copy()

        mutated_qc = qc.copy()

        # Choose a random qubit to measure and a random insertion point.
        target = random.choice(mutated_qc.qubits)
        point = random.randint(0, len(mutated_qc.data))

        # Add a fresh classical register so the new measurement result is
        # stored independently and does not overwrite any existing Clbit.
        creg = ClassicalRegister(1, name=f"mut_m_{point}")
        mutated_qc.add_register(creg)
        clbit = creg[0]

        meas_instr = CircuitInstruction(operation=Measure(), qubits=[target], clbits=[clbit])
        mutated_qc.data.insert(point, meas_instr)
        return mutated_qc
