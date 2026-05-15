# Quantum Circuit Seed Pack (circuit-only)

This pack contains **566 circuit-only quantum seeds** intended for research on realistic bug injection and evaluation of testing/debugging methods.

## What is inside

Each seed is delivered as:
- an OpenQASM 2.0 circuit file under `circuits/`
- a per-seed metadata sidecar under `metadata/`
- a dataset-wide `manifest.csv`

The pack excludes Python wrapper files as primary seeds. The primary artifact is the **circuit**.

## Why this pack looks different from the earlier `.py`-heavy pack

You asked for **circuit seed data**, not SDK scripts. This rebuild therefore keeps the seed as a circuit artifact and moves intent, oracle, provenance, and review notes into metadata sidecars and the manifest.

A second important design choice is that many public quantum benchmark ecosystems are **generator-backed**. In particular, MQT Bench documents benchmark families and mirror-circuit generation rather than shipping one canonical raw circuit per family/size combination. Because of that, this pack is a **normalized circuit-only instantiation corpus**:
- each circuit is instantiated from a currently documented public benchmark/tutorial family
- provenance points to the public family/workflow it came from
- redistribution notes make clear that these are normalized instances, not verbatim copies of upstream tutorial code

## Family counts

- bernstein_vazirani: 120
- deutsch_jozsa_affine: 96
- ghz_mirror: 40
- graphstate_mirror: 60
- grover_search: 30
- qaoa_maxcut_mirror: 40
- qft_mirror: 60
- quantum_phase_estimation_exact: 60
- vqe_ansatz_mirror: 60

## Verified Family Counts

- bernstein_vazirani: 120
- deutsch_jozsa_affine: 96
- grover_search: 30
- graphstate_mirror: 60
- qft_mirror: 60
- quantum_phase_estimation_exact: 60

## Oracle counts

- exact_bitstring: 276
- marked_state_high_probability: 30
- mirror_identity_exact_bitstring: 260

## Source buckets used

1. **Public benchmark families (MQT Bench)**  
   Base docs: https://mqt.readthedocs.io/projects/bench/en/latest/  
   Usage / mirror-circuit docs: https://mqt.readthedocs.io/projects/bench/en/latest/usage.html  
   Repository: https://github.com/cda-tum/mqt-bench

2. **Official hybrid workflow tutorials (IBM Quantum)**  
   QAOA tutorial: https://quantum.cloud.ibm.com/docs/en/tutorials/quantum-approximate-optimization-algorithm  
   Spin-chain VQE tutorial: https://quantum.cloud.ibm.com/docs/en/tutorials/spin-chain-vqe  
   Tutorials index: https://quantum.cloud.ibm.com/docs/en/tutorials

## Oracle philosophy

This pack only retains seeds with a usable correctness handle:
- `exact_bitstring`: the measured register should equal the expected bitstring exactly
- `marked_state_high_probability`: the named marked state should dominate the output distribution
- `mirror_identity_exact_bitstring`: the circuit is a mirrorized benchmark/tutorial seed whose ideal output returns to the prepared input basis state exactly

Mirror circuits are especially useful for bug injection because they preserve realistic circuit structure while making correctness easy to check.

## File layout

- `manifest.csv` — one row per retained seed
- `circuits/<family>/<seed_id>.qasm` — the seed circuit
- `metadata/<family>/<seed_id>.json` — provenance, intent, oracle, parameters, verification, and seed rationale
- `reports/family_counts.csv` — counts by family
- `reports/oracle_counts.csv` — counts by oracle kind
- `reports/source_summary.csv` — source mapping by family
- `reports/manual_review_checklist.md` — what to tell an undergraduate reviewer
- `reports/collection_methodology.md` — how these circuit-only seeds were assembled
- `tools/verify_pack.py` — lightweight verifier for the QASM subset used in this pack

## Bit ordering

Unless otherwise noted in a sidecar JSON, expected bitstrings are written in **qubit index order**:
`q[0] q[1] ... q[n-1]`

This is made explicit in each metadata file under `oracle_bit_order`.

## Verification status

Every seed in this pack was validated with a lightweight exact statevector checker over the gate subset used here:
- deterministic-oracle seeds passed by exact-top-outcome check
- Grover seeds passed by marked-state dominance check
- mirror seeds passed by exact return-to-input check

See `verification` in each sidecar JSON.

## Intended use

This pack is designed for research workflows where you:
- start from a **correct** circuit seed
- inject realistic bugs learned from bug corpora
- evaluate whether tools can detect, localize, or repair the resulting defects
- need metadata about intent/oracle/provenance for downstream analysis

## Important limitation

This is a **circuit-only normalized seed corpus**, not a byte-for-byte scrape of hundreds of raw upstream files. That choice is intentional: it gives you circuit artifacts with explicit oracles and provenance, which is what a bug-injection pipeline typically needs.

