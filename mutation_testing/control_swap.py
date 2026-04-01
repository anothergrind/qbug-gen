"""
Control-Target Swap Mutation Operator
======================================
Swaps a control and target qubit of a randomly chosen controlled gate
(two-qubit or three-qubit / Toffoli).

What this operator does:
  1. Collect all non-measurement controlled gate instructions (2-qubit or 3-qubit).
  2. Pick one at random.
  3. Randomly pick two qubit positions within that gate and swap them.
  4. Return a new circuit with that gate re-wired.

This models the bug class "wrong qubit ordering" — a common mistake when
writing quantum circuits by hand or via codegen.

  Two-qubit gates (CX, CZ):
    CX(c, t)  →  CX(t, c)   # control and target flipped
    CZ(c, t)  →  CZ(t, c)   # no-op for CZ (symmetric), but structurally mutated

  Toffoli/CCX and CCZ (c1, c2, t):
    There are three possible wrong-wiring pairs — any two of the three qubits
    can be swapped. The operator chooses one at random:
      CCX(c1, c2, t)  →  CCX(t,  c2, c1)  # swap c1 ↔ t
      CCX(c1, c2, t)  →  CCX(c1, t,  c2)  # swap c2 ↔ t
      CCX(c1, c2, t)  →  CCX(c2, c1, t)   # swap c1 ↔ c2

  This makes CX and CCX the most interesting targets because they are
  asymmetric and produce observably different output distributions.

Useful Qiskit concepts:
  - instr.operation.num_qubits — arity of the gate (2 for CX/CZ, 3 for CCX/CCZ)
  - instr.qubits — ordered tuple of Qubit objects: [control, target] or
                   [control1, control2, target]
  - CircuitInstruction(gate, qubits) — wraps a gate + its target qubits
    into an instruction you can insert into qc.data.
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - replace_at() in circuit_utils.py swaps one instruction for a list
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data

  Gate library reference:
    https://docs.quantum.ibm.com/api/qiskit/circuit_library
"""

from __future__ import annotations

import random
from itertools import combinations

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, replace_at


class ControlTargetSwap(MutationOperator):
    """Swaps two qubit positions of a randomly chosen controlled gate (CX, CZ, CCX, CCZ)."""

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        gate_instrs = get_gate_instrs(qc)

        # Include only two-qubit (CX, CZ) and three-qubit (CCX, CCZ) controlled gates.
        eligible = [
            (idx, instr) for idx, instr in gate_instrs
            if instr.operation.num_qubits in (2, 3)
            and getattr(instr.operation, "name", None) in {"cx", "cz", "ccx", "ccz"}
        ]

        if not eligible:
            # No controlled gates in the circuit — nothing to mutate.
            return qc.copy()

        # Pick one gate at random.
        idx, instr = random.choice(eligible)

        # Build a mutable list of the gate's qubit positions.
        qubits = list(instr.qubits)

        # Randomly choose any two distinct positions in the qubit list and swap them.
        # For a 2-qubit gate there is only one possible swap (positions 0 and 1).
        # For a 3-qubit gate there are three possibilities: (0,1), (0,2), (1,2).
        i, j = random.choice(list(combinations(range(len(qubits)), 2)))
        qubits[i], qubits[j] = qubits[j], qubits[i]

        swapped_instr = CircuitInstruction(instr.operation, qubits, instr.clbits)
        return replace_at(qc, idx, [swapped_instr])
