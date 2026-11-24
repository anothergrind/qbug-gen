"""
Control-Target Swap Mutation Operator
======================================
Rewires a randomly chosen controlled gate by swapping its control and target
qubits, or redirecting one qubit to an entirely different qubit in the circuit.

What this operator does:
  1. Collect all non-measurement controlled gate instructions (2-qubit or 3-qubit).
  2. Pick one at random.
  3. Apply a rewiring strategy — internal swap or external redirect.
  4. Return the new, mutated circuit.

This models the bug class "wrong qubit ordering" — a common mistake when
writing quantum circuits by hand or via codegen.

  Two-qubit gates (CX, CY, CZ, CH, CP, CRX, CRY, CRZ):
    Internal swap (default):
      CX(c, t)  →  CX(t, c)      # control and target flipped
    External redirect (optional, probability-controlled):
      CX(c, t)  →  CX(q2, t)     # control replaced with a different circuit qubit

  Three-qubit gates (CCX / Toffoli, CCZ):
    Internal swap — target with one control:
      CCX(c1, c2, t)  →  CCX(t,  c2, c1)  # swap c1 ↔ t
      CCX(c1, c2, t)  →  CCX(c1, t,  c2)  # swap c2 ↔ t
      (c1 ↔ c2 is skipped: the controls are interchangeable, so it's a no-op)
    External redirect:
      CCX(c1, c2, t)  →  CCX(q3, c2, t)   # one position replaced by outside qubit

Note on parameterized gates (CP, CRX, CRY, CRZ):
  Only the qubit wiring is mutated — gate angles/parameters are preserved.

Note on `cr` / `cph`:
  `cph` is not a standard Qiskit gate; use `cp` (CPhaseGate) as controlled-phase.
  `cr` has no standard Qiskit equivalent; CRX/CRY/CRZ are the standard forms.

Useful Qiskit concepts:
  - instr.operation.num_qubits — arity of the gate
  - instr.qubits — ordered tuple of Qubit objects
  - CircuitInstruction(gate, qubits, clbits) — wraps a gate + wiring
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.CircuitInstruction
  - replace_at() in circuit_utils.py swaps one instruction for a list
    Docs: https://docs.quantum.ibm.com/api/qiskit/qiskit.circuit.QuantumCircuit#data

  Gate library reference:
    https://docs.quantum.ibm.com/api/qiskit/circuit_library
"""

from __future__ import annotations

import random

from qiskit import QuantumCircuit
from qiskit.circuit import CircuitInstruction

from .base import MutationOperator
from .circuit_utils import get_gate_instrs, replace_at


# All supported controlled gate names, split by arity.
TWO_QUBIT_CONTROLLED = {
    "cx",   # CNOT
    "cy",   # Controlled-Y
    "cz",   # Controlled-Z
    "ch",   # Controlled-Hadamard
    "cp",   # Controlled-Phase  (angle parameter preserved)
    "crx",  # Controlled-RX     (angle parameter preserved)
    "cry",  # Controlled-RY     (angle parameter preserved)
    "crz",  # Controlled-RZ     (angle parameter preserved)
}

THREE_QUBIT_CONTROLLED = {
    "ccx",  # Toffoli (CCX)
    "ccz",  # Controlled-Controlled-Z
}

ALL_CONTROLLED = TWO_QUBIT_CONTROLLED | THREE_QUBIT_CONTROLLED

# Gates unchanged by swapping their qubits (CZ(a,b) == CZ(b,a)); an internal
# swap would be an equivalent mutant, so these only get an external redirect.
SYMMETRIC_CONTROLLED = {"cz", "cp", "ccz"}


class ControlTargetSwap(MutationOperator):
    """
    Rewires a randomly chosen controlled gate.

    Parameters
    ----------
    external_qubit_prob : float
        Probability (0.0–1.0) that the mutation redirects one qubit slot to a
        qubit *outside* the gate's current wiring instead of doing an internal
        swap.  Default 0.25 (25%).
    """

    def __init__(self, external_qubit_prob: float = 0.25):
        self.external_qubit_prob = external_qubit_prob

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _outside_qubits(self, qc: QuantumCircuit, used: list) -> list:
        """Return circuit qubits not currently wired into the gate."""
        used_set = set(used)
        return [q for q in qc.qubits if q not in used_set]

    def _should_redirect_externally(self, instr: CircuitInstruction, outside: list) -> bool:
        """Decide between Strategy A (external redirect) and B (internal swap)."""
        if len(outside) == 0:
            return False

        # For a symmetric gate an internal swap changes nothing, so always redirect.
        if instr.operation.name in SYMMETRIC_CONTROLLED:
            return True

        return random.random() < self.external_qubit_prob

    def _mutate_two_qubit(
        self, qc: QuantumCircuit, idx: int, instr: CircuitInstruction
    ) -> QuantumCircuit:
        """
        Rewire a two-qubit controlled gate.

        Strategy A — external redirect (if outside qubits exist and probability fires):
          Replace one qubit slot (control or target, chosen at random) with a
          qubit from the rest of the circuit.

        Strategy B — internal swap (default):
          Swap control and target.
        """
        qubits = list(instr.qubits)
        outside = self._outside_qubits(qc, qubits)
        use_external = self._should_redirect_externally(instr, outside)

        if use_external:
            # Strategy A: redirect one slot to an outside qubit.
            pos = random.randrange(len(qubits))        # 0 = control, 1 = target
            qubits[pos] = random.choice(outside)
        else:
            # Strategy B: simply flip control ↔ target.
            qubits[0], qubits[1] = qubits[1], qubits[0]

        new_instr = CircuitInstruction(instr.operation, qubits, instr.clbits)
        return replace_at(qc, idx, [new_instr])

    def _mutate_three_qubit(
        self, qc: QuantumCircuit, idx: int, instr: CircuitInstruction
    ) -> QuantumCircuit:
        """
        Rewire a three-qubit controlled gate (Toffoli / CCZ).

        Strategy A — external redirect (if outside qubits exist and probability fires):
          Replace one qubit slot (c1, c2, or target, chosen at random) with a
          qubit from the rest of the circuit.

        Strategy B — internal swap (default):
          Randomly swap any two of the three qubit positions.
          Possible pairs: (c1↔c2), (c1↔target), (c2↔target).
        """
        qubits = list(instr.qubits)
        outside = self._outside_qubits(qc, qubits)
        use_external = self._should_redirect_externally(instr, outside)

        if use_external:
            # Strategy A: redirect one slot to an outside qubit.
            pos = random.randrange(len(qubits))        # 0=c1, 1=c2, 2=target
            qubits[pos] = random.choice(outside)
        else:
            # Strategy B: swap the target with one control. c1<->c2 is skipped
            # because CCX(c1, c2, t) == CCX(c2, c1, t).
            control_pos = random.choice([0, 1])
            target_pos = 2
            qubits[control_pos], qubits[target_pos] = qubits[target_pos], qubits[control_pos]

        new_instr = CircuitInstruction(instr.operation, qubits, instr.clbits)
        return replace_at(qc, idx, [new_instr])

    # ------------------------------------------------------------------
    # MutationOperator interface
    # ------------------------------------------------------------------

    def mutate(self, qc: QuantumCircuit) -> QuantumCircuit:
        gate_instrs = get_gate_instrs(qc)

        eligible = []
        for idx, instr in gate_instrs:
            name = instr.operation.name
            if name not in ALL_CONTROLLED:
                continue

            # A symmetric gate can only be redirected to an outside qubit,
            # so skip it when every qubit in the circuit is already in use.
            if name in SYMMETRIC_CONTROLLED:
                outside = self._outside_qubits(qc, list(instr.qubits))
                if len(outside) == 0:
                    continue

            eligible.append((idx, instr))

        if not eligible:
            return qc.copy()

        idx, instr = random.choice(eligible)
        name = instr.operation.name

        if name in TWO_QUBIT_CONTROLLED:
            return self._mutate_two_qubit(qc, idx, instr)
        else:
            return self._mutate_three_qubit(qc, idx, instr)
