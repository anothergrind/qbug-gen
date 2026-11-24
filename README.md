# AI for Quantum Software Engineering

Quantum software is increasingly used in research and emerging applications, yet systematic testing support remains immature. Unlike classical software, quantum programs exhibit probabilistic behavior, rely on entanglement, and combine classical and quantum control logic. Existing quantum benchmarks focus on algorithms, performance, or hardware characterization, but they are not designed to evaluate testing effectiveness or bug detectability. There is currently no large-scale, testing-oriented benchmark analogous to Defects4J for quantum software.

Overview
--------
This project explores applying AI and machine learning techniques to improve software testing for quantum software engineers. The focus is on distinguishing real errors from hardware noise and generating test circuits (including intentionally buggy circuits) to help evaluate and harden quantum programs.

Supervised by: Jiyuan Wang and Soneya Hossain

The goal of this project is to create a large-scale benchmark for quantum software testing, grounded in realistic bug taxonomies and explicit oracle assumptions.

### Benchmark Design Overview
The benchmark is designed as a structured space rather than a flat dataset. Each benchmark instance is defined along four key dimensions:
1. **Circuit Intent**
	Benchmark programs are organized by intent, ensuring that bugs represent meaningful deviations from expected behavior. Circuit families include: - Algorithmic circuits (e.g., Grover, QFT, teleportation) 
	- Reusable subroutines (entanglement preparation, arithmetic blocks) 
	- Template-based circuits with known semantic properties 
	- Structured random circuits with controlled parameters

2. **Bug Taxonomy**
	Each program is associated with an explicitly labeled software-level bug. 
	Bug classes include: 
	- Quantum logic bugs (gate omission, incorrect gate ordering) 
	- Entanglement-related bugs (missing or broken entanglement) 
	- Measurement bugs (wrong qubit, premature measurement) etc.

3. **Oracle Model**
	Bug injection is systematic and mutation-based, ensuring realism and reproducibility.
	Each benchmark family specifies the oracle assumptions required for fault detection: 
	- Exact oracles (simulation-based, small circuits) 
	- Statistical oracles (distributional comparisons) 
	- Metamorphic oracles (input or circuit transformations) 
	- Invariant-based oracles (symmetry, conservation properties)
	
	This dimension makes oracle strength explicit and central to evaluation.

4. **Scale Knobs**   
	Scalability is achieved through controlled variation of: 
	- Number of qubits 
	- Circuit depth 
	- Entanglement density 
	- Noisefree vs noisy execution 
	- Single vs multiple interacting bugs?
	
	These knobs enable systematic stress testing of quantum testing techniques.

### Expected Outcomes
The project will deliver: 
- A reproducible circuit generator with structured randomness 
- A principled bug taxonomy for quantum software 
- Hundreds to thousands of labeled buggy quantum programs 
- Documentation enabling fair comparison of testing tools

#### Impact
This benchmark will enable rigorous evaluation of quantum software testing techniques, clarify which bug classes are detectable under which oracle models, and provide a foundation for future research on automated testing, debugging, and repair of quantum programs.

Goals
-----
- Improve testing workflows for quantum software (QSE).
- Large scale benchmark for quantum software testing, grounded in realistic bug taxonomies and explicit oracle assumptions
- Use ML/QML to analyze intent from the quantum circuit and separate noise from bugs.

What has been built so far
--------------------------
The pipeline maps directly onto the benchmark design: start from **correct seed circuits**, apply a **mutation operator** to inject a single labeled bug, then evaluate whether a testing technique catches the resulting defect under a known **oracle**. The three pieces below cover the seed corpus, the bug-injection engine, and the early circuit-generation experiments that seeded the project.

### 1. Mutation testing framework (`mutation_testing/`)
A pluggable Qiskit-based engine for injecting single, labeled software bugs into a circuit. Every operator subclasses `MutationOperator` ([base.py](mutation_testing/base.py)) and implements `mutate(qc) -> QuantumCircuit`, returning a mutated **copy** so the seed is never modified in place. Shared circuit-traversal helpers live in [circuit_utils.py](mutation_testing/circuit_utils.py).

Twelve operators are implemented, grouped into five sections with one file each (see [mutations.csv](mutation_testing/mutations.csv) for the authoritative registry):

| Section | Operator | Bug class modeled |
|---|---|---|
| Gates ([gates.py](mutation_testing/gates.py)) | `GateAddition` | extra / misordered gate |
| | `GateDeletion` | gate omission |
| | `ReplaceGateSubstitution` | wrong gate of the same arity |
| | `EquivalentGateSubstitution` | structural change, identical behavior (stresses oracle strength) |
| Controlled gates ([controlled.py](mutation_testing/controlled.py)) | `ControlTargetSwap` | wrong control/target wiring |
| | `ControlState` | gate fires on the wrong control state (e.g. \|0⟩ instead of \|1⟩) |
| Qubit wiring ([wiring.py](mutation_testing/wiring.py)) | `QubitIndexSwap` | off-by-one qubit index |
| | `QubitPermutation` | wrong qubit layout across a region |
| Measurement ([measurement.py](mutation_testing/measurement.py)) | `MeasurementDeletion` | measurement omitted |
| | `MeasurementInsertion` | premature measurement |
| State and phase ([state.py](mutation_testing/state.py)) | `InitialStateMutation` | wrong initial state |
| | `GlobalPhaseMutation` | lost global phase (only detectable by comparing unitaries) |

- [demo.ipynb](mutation_testing/demo.ipynb) — runnable walkthrough exercising each operator on a base circuit.
- [TEAM_STARTER_GUIDE.md](mutation_testing/TEAM_STARTER_GUIDE.md) — onboarding / scoping notes for contributors.

### 2. Quantum circuit seed pack (`quantum_circuit_seed_pack_circuit_only_566/`)
A **circuit-only corpus of 566 verified seed circuits** to mutate against, drawn from documented public benchmark families (MQT Bench) and official IBM Quantum hybrid-workflow tutorials. Each seed is an OpenQASM 2.0 file with a per-seed metadata sidecar and a row in a dataset-wide manifest. See the pack's own [README.md](quantum_circuit_seed_pack_circuit_only_566/README.md) for full detail.

Families (count): bernstein_vazirani (120), deutsch_jozsa_affine (96), ghz_mirror (40), graphstate_mirror (60), grover_search (30), qaoa_maxcut_mirror (40), qft_mirror (60), quantum_phase_estimation_exact (60), vqe_ansatz_mirror (60).

Each seed carries an explicit oracle so correctness is checkable after a bug is injected:
- `exact_bitstring` (276) — measured register must equal the expected bitstring
- `mirror_identity_exact_bitstring` (260) — mirrorized circuit must return to the prepared input basis state
- `marked_state_high_probability` (30) — the marked state must dominate the output distribution

Layout:
- `circuits/<family>/<seed_id>.qasm` — the seed circuit
- `metadata/<family>/<seed_id>.json` — provenance, intent, oracle, parameters, verification
- [manifest.csv](quantum_circuit_seed_pack_circuit_only_566/manifest.csv) — one row per retained seed
- `reports/` — family/oracle/source summaries, collection methodology, manual-review checklist
- `tools/verify_pack.py` — lightweight exact statevector verifier for the QASM subset used here

Several families have been manually verified seed-by-seed and marked PASS in the manifest (bernstein_vazirani, deutsch_jozsa_affine, grover_search, graphstate_mirror, qft_mirror, quantum_phase_estimation_exact).

### 3. Random circuit generators (RCGs)
Early experiments in generating circuits (optionally with injected bugs), used to bootstrap the project before the structured seed pack:
- [qiskit_rcg.py](qiskit_rcg.py) — Qiskit-based generator; injects simple artificial bugs and compares ideal vs noisy simulation via Qiskit Aer.
- [cirq_rcg.py](cirq_rcg.py) — Cirq-based task-agnostic generator (random gate/qubit sampling).
- [llm_rcgs/](llm_rcgs/) — LLM-driven generation experiments and prompts across five models (Gemini 3, Perplexity Sonar, DeepSeek V3, Claude Sonnet 4.5, GPT 5.2). See [LLM.md](llm_rcgs/LLM.md) and [Understanding LLM RCG Code.md](llm_rcgs/Understanding%20LLM%20RCG%20Code.md).
- [lm_modified_random_circuit_generator.ipynb](lm_modified_random_circuit_generator.ipynb) — notebook exploring LM-modified circuit generation.

Repository structure
--------------------
```
qse/
├── mutation_testing/                          # bug-injection engine (Qiskit)
│   ├── base.py                                # MutationOperator abstract base
│   ├── circuit_utils.py                       # shared circuit-traversal helpers
│   ├── gates.py                               # add / delete / replace / equivalent gate
│   ├── controlled.py                          # control/target swap, control state
│   ├── wiring.py                              # qubit index swap, qubit permutation
│   ├── measurement.py                         # measurement insert / delete
│   ├── state.py                               # initial state, global phase
│   ├── test_mutations.py                      # equivalent-mutant checks (pytest)
│   ├── mutations.csv                          # registry of supported operators
│   ├── demo.ipynb                             # runnable demo, one section per file
│   └── TEAM_STARTER_GUIDE.md
├── quantum_circuit_seed_pack_circuit_only_566/  # 566 verified seed circuits
│   ├── circuits/<family>/*.qasm
│   ├── metadata/<family>/*.json
│   ├── manifest.csv
│   ├── reports/
│   ├── tools/verify_pack.py
│   └── README.md
├── llm_rcgs/                                   # LLM-driven circuit generation
│   ├── chatgpt_rcg.py / claude_rcg.py / deepseek_rcg.py
│   ├── gemini_rcg.py / perplexity_rcg.py
│   └── LLM.md
├── qiskit_rcg.py                               # Qiskit random circuit generator
├── cirq_rcg.py                                 # Cirq random circuit generator
├── lm_modified_random_circuit_generator.ipynb
└── LICENSE
```

Abbreviations
-------------
- QSE: Quantum Software Engineering
- QRCG: Quantum Random Circuit Generation
- RCG: Random Circuit Generator

Getting started
---------------
1. Create/activate a virtual environment and install the quantum SDKs used here (Qiskit + Qiskit Aer for the mutation framework and `qiskit_rcg.py`; Cirq for `cirq_rcg.py`). The notebooks list any additional dependencies.
2. Explore the mutation engine: open [mutation_testing/demo.ipynb](mutation_testing/demo.ipynb) to see each operator applied to a base circuit.
3. Browse the seed corpus: circuits live under `quantum_circuit_seed_pack_circuit_only_566/circuits/`, with per-seed details in `manifest.csv`. Run `tools/verify_pack.py` to re-verify seeds.
4. Try the generators: run `python qiskit_rcg.py` or `python cirq_rcg.py` for interactive circuit generation.

Contributing
------------
Contributions and experiment results are welcome. New mutation operators should subclass `MutationOperator`, register themselves in `mutations.csv`, and be exercised in the demo notebook. Please open an issue or submit a pull request with a clear description of changes and any new dependencies.

License
-------
This project is licensed under the MIT License. See the LICENSE file for details.
</content>
</invoke>
