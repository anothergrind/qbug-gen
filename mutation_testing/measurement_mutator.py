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
    - "measurement omitted"      → MeasurementDeletion
    - "premature measurement"    → MeasurementInsertion
    - "wrong qubit measured"     → deletion + insertion on different qubit

Important for MeasurementInsertion:
  In Qiskit, every measurement needs a target classical bit (Clbit).
  The circuit is created with a fixed classical register (qc.clbits).
  The easiest approach is to add a new single-bit classical register
  to the copied circuit before inserting the measurement.

Useful Qiskit docs:
  - Measure gate:       https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.library.Measure
  - ClassicalRegister:  https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.ClassicalRegister
  - CircuitInstruction: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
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

        # TODO: delete one randomly selected measurement instruction.
        # Requirements:
        #   - Selection should be random across existing measurements.
        #   - Preserve all non-measurement instructions.
        #   - Return a copied circuit, never mutate input in place.

        # Completion check:
        #   - Output has one fewer measurement instruction than input.
        #   - If input has no measurements, output is an unchanged copy.

        delete_position = random.choice(meas_instrs)[0]
        return drop_at(qc, delete_position)


class MeasurementInsertion(MutationOperator):
    """Inserts a new measurement on a randomly chosen qubit."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if not qc.qubits:
            return qc.copy()

      # TODO (1): choose a random target qubit and work on a copied circuit.

      # TODO (2): create a fresh classical destination bit for the inserted
      # measurement (avoid overwriting existing measurement destinations).

      # TODO (3): construct a measurement instruction and insert it at a
      # random location in qc.data, then return the mutated copy.

      # Completion check:
      #   - Output has one additional measurement instruction.
      #   - Output has one additional classical bit/register element.
      #   - Works for both circuits with and without pre-existing measures.

        raise NotImplementedError
