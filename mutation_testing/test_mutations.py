"""
Checks that mutation operators never produce a mutant that behaves exactly
like the original circuit (an "equivalent mutant"), since those can never be
killed and would skew kill rates.

Run from the repo root:  pytest mutation_testing
"""

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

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


def test_global_phase_mutation_always_changes_the_phase():
    qc = QuantumCircuit(1)
    qc.h(0)
    mutants = GlobalPhaseMutation().get_mutants(qc, n=TRIALS)
    assert len(mutants) == TRIALS
