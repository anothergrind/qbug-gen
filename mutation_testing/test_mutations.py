"""
Checks that mutation operators never produce a mutant that behaves exactly
like the original circuit (an "equivalent mutant"), since those can never be
killed and would skew kill rates.

Run from the repo root:  pytest mutation_testing
"""

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

from mutation_testing.control_state import ControlState
from mutation_testing.control_swap import ControlTargetSwap
from mutation_testing.global_phase import GlobalPhaseMutation

TRIALS = 200


def assert_never_equivalent(operator, qc):
    """Mutate qc many times and fail if any mutant has the same unitary."""
    original = Operator(qc)
    for _ in range(TRIALS):
        mutant = operator.mutate(qc)
        assert not Operator(mutant).equiv(original)


def test_cz_without_outside_qubit_is_not_mutated():
    # CZ is symmetric and there is no spare qubit, so no real mutation exists.
    qc = QuantumCircuit(2)
    qc.cz(0, 1)
    mutants = ControlTargetSwap().get_mutants(qc, n=20)
    assert mutants == []


def test_cz_is_always_really_mutated():
    qc = QuantumCircuit(4)
    qc.cz(0, 1)
    assert_never_equivalent(ControlTargetSwap(), qc)


def test_cp_is_always_really_mutated():
    qc = QuantumCircuit(4)
    qc.cp(0.3, 0, 1)
    assert_never_equivalent(ControlTargetSwap(), qc)


def test_ccz_is_always_really_mutated():
    qc = QuantumCircuit(4)
    qc.ccz(0, 1, 2)
    assert_never_equivalent(ControlTargetSwap(), qc)


def test_ccx_internal_swap_never_swaps_the_two_controls():
    # Only 3 qubits, so the operator must use an internal swap every time.
    qc = QuantumCircuit(3)
    qc.ccx(0, 1, 2)
    assert_never_equivalent(ControlTargetSwap(), qc)


def test_global_phase_mutation_sets_phase_to_zero():
    qc = QuantumCircuit(1, global_phase=np.pi / 2)
    qc.h(0)
    mutant = GlobalPhaseMutation().mutate(qc)
    assert mutant.global_phase == 0
    assert qc.global_phase == np.pi / 2  # original unchanged


def test_global_phase_mutation_skips_zero_phase():
    qc = QuantumCircuit(1)
    qc.h(0)
    assert GlobalPhaseMutation().get_mutants(qc, n=20) == []


def test_control_state_makes_cx_fire_on_zero():
    qc = QuantumCircuit(2)
    qc.cx(0, 1)
    mutant = ControlState().mutate(qc)

    # A CX that fires on |0> is the same as: X, CX, X on the control.
    expected = QuantumCircuit(2)
    expected.x(0)
    expected.cx(0, 1)
    expected.x(0)
    assert Operator(mutant).equiv(Operator(expected))

    # The original circuit must not change.
    assert qc.data[0].operation.ctrl_state == 1


def test_control_state_picks_a_different_state_for_ccx():
    qc = QuantumCircuit(3)
    qc.ccx(0, 1, 2)
    seen_states = set()
    for _ in range(TRIALS):
        mutant = ControlState().mutate(qc)
        seen_states.add(mutant.data[0].operation.ctrl_state)
    # CCX normally fires on |11> (state 3); every other state should come up.
    assert seen_states == {0, 1, 2}
    assert_never_equivalent(ControlState(), qc)


def test_control_state_skips_circuits_without_controlled_gates():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.x(1)
    assert ControlState().get_mutants(qc, n=20) == []


def test_control_state_skips_gates_that_do_nothing():
    # A controlled phase of 2*pi is the identity whatever the control state.
    qc = QuantumCircuit(2)
    qc.cp(2 * np.pi, 0, 1)
    assert ControlState().get_mutants(qc, n=20) == []
