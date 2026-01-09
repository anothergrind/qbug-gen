# AI for Quantum Software Engineering

Overview
--------
This project explores applying AI and machine learning techniques to improve software testing for quantum software engineers. The focus is on distinguishing real errors from hardware noise and generating test circuits (including intentionally buggy circuits) to help evaluate and harden quantum programs.

Supervised by: Jiyuan Wang and Soneya Hossain

Goals
-----
- Improve testing workflows for quantum software (QSE).
- Generate randomized quantum circuits (QRCG) for testing and benchmarking.
- Use ML/QML to analyze outcomes and separate noise from bugs.

Repository structure (high level)
-------------------------------
- `quantum_circuit_generator.py`, `random_circuit_generator.py` — circuit generators and helpers.
- `sonya_cirq_rcg.py`, `sonya_qiskit_rcg.py` — examples from Professor Hossain.
- `AI/LLMs/` — experiments and prompts for LLM-driven circuit generation.
- Notebooks (`*.ipynb`) — interactive exploration and demos.

Abbreviations
-------------
- QSE: Quantum Software Engineering
- QRCG: Quantum Random Circuit Generation
- QML: Quantum Machine Learning

Getting started
---------------
1. Install dependencies used by the notebooks and scripts (see individual notebooks for specifics).
2. Run the example generators or open the notebooks to explore circuit generation and ML analysis workflows.

Contributing
------------
Contributions and experiment results are welcome. Please open an issue or submit a pull request with a clear description of changes and any new dependencies.

License
-------
Add a license file if you plan to publish or share this work publicly.
