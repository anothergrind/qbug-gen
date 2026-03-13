"""
Gate Addition Mutation Operator
================================
Inserts a randomly chosen gate into the circuit at a random position.

What this operator does:
  1. Pick a random gate from the candidate set below.
  2. Apply it to a random qubit (or qubit pair for 2-qubit gates).
  3. Pick a random insertion point in qc.data.
  4. Return a new circuit with that gate spliced in.

This models bugs like "extra gate applied" or "incorrect gate ordering"
from the benchmark taxonomy.

Design decisions you'll need to make:
  - Should 2-qubit gates (cx) be included? They require two distinct qubits.
  - Should the gate always act on a qubit already in the circuit?
    (Simplest answer: yes — use random.choice(qc.qubits).)

Useful Qiskit concepts:
  - qc.qubits — list of Qubit objects in the circuit.
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#qubits

  - CircuitInstruction(gate, qubits) — wraps a gate + its target qubits
    into an instruction you can insert into qc.data.
    Example:
      from qiskit.circuit import CircuitInstruction
      from qiskit.circuit.library import HGate
      instr = CircuitInstruction(HGate(), [qubit])
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction

  - qc.data.insert(i, instr) — inserts instr at position i in the
    instruction list (0 = before everything, len(qc.data) = after everything).
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data

  - Gate library reference:
    https://docs.quantum.ibm.com/api/qiskit/circuit_library
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction
from qiskit.circuit.library import (
    HGate, XGate, YGate, ZGate, SGate, TGate,  # single-qubit
    CXGate, CZGate,                              # two-qubit
)

from .base import MutationOperator

# Candidate gates to insert — matches the gate set used in qiskit_rcg.py.
# Add more from qiskit.circuit.library as needed.
SINGLE_QUBIT_GATES = [HGate(), XGate(), YGate(), ZGate(), SGate(), TGate()]
TWO_QUBIT_GATES    = [CXGate(), CZGate()]


class GateAddition(MutationOperator):
    """Inserts a single randomly chosen gate at a random position."""

    def __init__(self, include_two_qubit: bool = True):
        # Setting include_two_qubit=False limits insertion to single-qubit
        # gates only — a simpler first pass.
        self.include_two_qubit = include_two_qubit


    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        if not qc.qubits:
            return qc.copy()

        # TODO (1): choose a gate pool based on the configuration.
        # Requirements:
        #   - Always allow single-qubit gates.
        #   - Allow two-qubit gates only when include_two_qubit=True and
        #     the circuit has at least two qubits.
        #   - Randomly select one gate from the resulting pool.
        
        # create a copy of gate pool
        gate_pool = list(SINGLE_QUBIT_GATES)

        if self.include_two_qubit and len(qc.qubits) >= 2:
            gate_pool += TWO_QUBIT_GATES

        gate = random.choice(gate_pool)

        
        # TODO (2): build a valid CircuitInstruction for the chosen gate.
        # Requirements:
        #   - Respect gate arity (1-qubit vs 2-qubit).
        #   - For 2-qubit gates, choose two distinct qubits.
        #   - Use circuit qubits only (do not create new qubits).
        
        # build instruction
        if gate.num_qubits == 1:
            qubit = random.choice(qc.qubits)
            instruction = CircuitInstruction(gate, [qubit], [])
        else:
            qubits = random.sample(qc.qubits, 2)
            instruction = CircuitInstruction(gate, qubits, [])

        # TODO (3): insert that instruction into a copied circuit.
        # Requirements:
        #   - Do not mutate the input circuit in place.
        #   - Insertion position should be random and can be anywhere
        #     from start to end of qc.data.
        #   - Return the mutated copy.
        
        # copy circuit
        qc_copy = qc.copy()

        insert_position = random.randint(0, len(qc_copy.data))
        qc_copy.data.insert(insert_position, instruction)

        return qc_copy

