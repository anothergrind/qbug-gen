# LLM-driven Quantum Random Circuit Generator (QRCG)

Purpose
-------
Notes and prompts used to generate and refine a random quantum circuit generator, including options to introduce controlled "bugs" for testing QSE workflows.

Example prompt
--------------
I want a program that generates random quantum circuits. It should support multiple backends (Cirq, Qiskit) and include an option to inject deterministic or probabilistic bugs into circuits for testing error-detection and noise-separation techniques.

LLMs used
---------
- Gemini 3 (Google)
- Sonar (Perplexity)
- Deepseek 3.2 (Deepseek)
- Sonnet 4.5 (Claude, Anthropic)
- GPT 5.2 (ChatGPT)

Usage notes
-----------
- Keep prompts focused: specify target backend, qubit counts, gate sets, and bug types (e.g., gate omission, wrong angle, qubit swap).
- Use generated circuits in the repository's generator scripts and notebooks to validate ML-based noise/error classification.

Ideas / next prompts
-------------------
- Request synthetic datasets: run large batches of randomized circuits with and without injected bugs to train classifiers.
- Ask the LLM to produce minimal reproducible examples for each backend.
