# Quantum Mutation Testing

Quantum programs are hard to test. They behave probabilistically, rely on entanglement and phase, and mix classical and quantum control logic, so many bugs never show up as a single wrong output. Mutation testing measures how good a test suite or oracle is by injecting small, labeled bugs (mutants) into a correct program and checking whether the tests catch them.

This project is a Qiskit-based mutation testing tool for quantum circuits. It builds on earlier quantum mutation tools such as Muskit and QMutPy, which mostly mutate gates and measurements (inserting, deleting or replacing them). We reimplement those operators as a baseline and add new operators for bug classes they do not cover: wrong control/target wiring, wrong control state, wrong qubit indices and layouts, corrupted initial states, and lost global phase.

Supervised by: Jiyuan Wang and Soneya Hossain

Contributions
-------------
- **New mutation operators.** Seven operators go beyond the gate and measurement mutations of prior work: `EquivalentGateSubstitution`, `ControlTargetSwap`, `ControlState`, `QubitIndexSwap`, `QubitPermutation`, `InitialStateMutation` and `GlobalPhaseMutation`. Each models a realistic programming mistake in quantum code, such as an off-by-one qubit index or a controlled gate that fires on |0⟩ instead of |1⟩.
- **Baseline operators from prior work.** Gate insertion, deletion and replacement, and measurement insertion and deletion, are reimplemented on the same interface, so new and existing operators can be compared on the same circuits.
- **No equivalent mutants by construction.** A mutant that behaves exactly like the original can never be killed, and it makes a test suite look weaker than it is. Operators skip changes that would leave the circuit unchanged (for example swapping the two qubits of a symmetric `CZ`, or zeroing a phase that is already zero), `get_mutants` drops unchanged circuits, and [test_mutations.py](mutation_testing/test_mutations.py) checks these cases.
- **Explicit oracle requirements.** Some mutants are only detectable under a strong oracle. `GlobalPhaseMutation` changes nothing in measurement counts and is only visible when comparing unitaries, while `EquivalentGateSubstitution` changes structure without changing behavior. Recording this makes it clear which oracle each bug class needs.

Mutation operators (`mutation_testing/`)
----------------------------------------
Every operator subclasses `MutationOperator` ([base.py](mutation_testing/base.py)) and implements `mutate(qc) -> QuantumCircuit`, returning a mutated **copy** so the original circuit is never changed in place. Shared circuit-traversal helpers live in [circuit_utils.py](mutation_testing/circuit_utils.py), and [mutations.csv](mutation_testing/mutations.csv) is the registry of supported operators.

| Section | Operator | Bug class modeled | Origin |
|---|---|---|---|
| Gates ([gates.py](mutation_testing/gates.py)) | `GateAddition` | extra or misplaced gate | prior work |
| | `GateDeletion` | gate omission | prior work |
| | `ReplaceGateSubstitution` | wrong gate of the same arity | prior work |
| | `EquivalentGateSubstitution` | structural change with identical behavior (tests oracle strength) | new |
| Controlled gates ([controlled.py](mutation_testing/controlled.py)) | `ControlTargetSwap` | wrong control/target wiring | new |
| | `ControlState` | gate fires on the wrong control state (e.g. \|0⟩ instead of \|1⟩) | new |
| Qubit wiring ([wiring.py](mutation_testing/wiring.py)) | `QubitIndexSwap` | off-by-one qubit index | new |
| | `QubitPermutation` | wrong qubit layout across a region | new |
| Measurement ([measurement.py](mutation_testing/measurement.py)) | `MeasurementDeletion` | measurement omitted | prior work |
| | `MeasurementInsertion` | premature measurement | prior work |
| State and phase ([state.py](mutation_testing/state.py)) | `InitialStateMutation` | wrong initial state | new |
| | `GlobalPhaseMutation` | lost global phase (only detectable by comparing unitaries) | new |

[demo.ipynb](mutation_testing/demo.ipynb) walks through every operator on a base circuit, one section per file.

Random circuit generators
-------------------------
Random and LLM-driven circuit generators, useful for producing circuits to mutate:
- [qiskit_rcg.py](qiskit_rcg.py): Qiskit generator that injects simple bugs and compares ideal vs noisy simulation with Qiskit Aer.
- [cirq_rcg.py](cirq_rcg.py): Cirq generator with random gate and qubit sampling.
- [llm_rcgs/](llm_rcgs/): LLM-driven generation across five models (Gemini 3, Perplexity Sonar, DeepSeek V3, Claude Sonnet 4.5, GPT 5.2). See [LLM.md](llm_rcgs/LLM.md) and [Understanding LLM RCG Code.md](llm_rcgs/Understanding%20LLM%20RCG%20Code.md).
- [lm_modified_random_circuit_generator.ipynb](lm_modified_random_circuit_generator.ipynb): LM-modified circuit generation.

Repository structure
--------------------
```
qse/
├── mutation_testing/                          # mutation operators (Qiskit)
│   ├── base.py                                # MutationOperator abstract base
│   ├── circuit_utils.py                       # shared circuit-traversal helpers
│   ├── gates.py                               # add / delete / replace / equivalent gate
│   ├── controlled.py                          # control/target swap, control state
│   ├── wiring.py                              # qubit index swap, qubit permutation
│   ├── measurement.py                         # measurement insert / delete
│   ├── state.py                               # initial state, global phase
│   ├── test_mutations.py                      # equivalent-mutant checks (pytest)
│   ├── mutations.csv                          # registry of supported operators
│   └── demo.ipynb                             # runnable demo, one section per file
├── llm_rcgs/                                   # LLM-driven circuit generation
├── qiskit_rcg.py                               # Qiskit random circuit generator
├── cirq_rcg.py                                 # Cirq random circuit generator
├── lm_modified_random_circuit_generator.ipynb
└── LICENSE
```

Getting started
---------------
1. Create and activate a virtual environment, then install Qiskit and Qiskit Aer (and Cirq if you want `cirq_rcg.py`). The notebooks list any extra dependencies.
2. Open [mutation_testing/demo.ipynb](mutation_testing/demo.ipynb) to see each operator applied to a base circuit.
3. Run `pytest mutation_testing/test_mutations.py` to check the operators do not produce equivalent mutants.

Adding an operator
------------------
New operators subclass `MutationOperator`, go in the section file they belong to, get a row in `mutations.csv`, and get a cell in the demo notebook. If an operator can produce a mutant identical to the original, add a test for that case in `test_mutations.py`.

License
-------
This project is licensed under the MIT License. See the LICENSE file for details.
