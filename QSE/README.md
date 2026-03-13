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

3. **Scale Knobs**   
	Scalability is achieved through controlled variation of: 
	- Number of qubits 
	- Circuit depth 
	- Entanglement density 
	- Noisefree vs noisy execution 
	- Single vs multiple interacting bugs?
	
	These knobs enable systematic stress testing of quantum testing techniques.
	
3. **Expected Outcomes**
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

Repository structure (high level)
-------------------------------
- `qiskit_rcg.py`, `cirq_rcg.py` — written rcg's
- `llm_rcgs/` — experiments and prompts for LLM-driven circuit test generation.

Abbreviations
-------------
- QSE: Quantum Software Engineering
- QRCG: Quantum Random Circuit Generation
- RCG: Random Circuit Generator

Getting started
---------------
1. Install dependencies used by the notebooks and scripts (see individual notebooks for specifics).
2. Run the example generators or open the notebooks to explore circuit generation and ML analysis workflows.

Contributing
------------
Contributions and experiment results are welcome. Please open an issue or submit a pull request with a clear description of changes and any new dependencies.

License
-------
This project is licensed under the MIT License. See the LICENSE file for details.
