# Collection methodology for the circuit-only rebuild

## Goal

Assemble at least 500 **fresh, correct, circuit-only seeds** suitable for automatic bug injection.

## Selection rule

A seed is retained only if it is:
1. non-trivial,
2. represented as a circuit artifact,
3. paired with at least one usable correctness oracle,
4. grounded in a public benchmark/tutorial family with explicit provenance.

## Why many seeds are mirrorized

For some circuit families, the native oracle is expensive, distributional, or tied to a larger hybrid workflow. To keep the seed useful for bug injection while retaining circuit structure, this rebuild uses **mirrorized variants** for several families.

A mirror seed preserves the forward circuit block, appends the inverse block, and checks that the final measured basis state matches the prepared input basis state. This is a strong and cheap oracle.

Mirrorized families in this pack:
- qft_mirror
- ghz_mirror
- graphstate_mirror
- qaoa_maxcut_mirror
- vqe_ansatz_mirror

## Source strategy

This pack prioritizes:
- currently documented **MQT Bench** benchmark families
- currently documented **IBM Quantum** tutorial workflows for hybrid examples

The resulting seeds are **normalized family instantiations** rather than raw copied source files. That is deliberate and recorded per seed in `collection_mode`.

## Included families and rationale

- `bernstein_vazirani`: exact hidden-string oracle
- `deutsch_jozsa_affine`: exact affine-mask oracle within a standard DJ structure
- `quantum_phase_estimation_exact`: exact phase-bit oracle
- `grover_search`: strong distributional oracle on the marked state
- `qft_mirror`: phase-rotation structure plus exact mirror oracle
- `ghz_mirror`: entanglement fan-out plus exact mirror oracle
- `graphstate_mirror`: topology-rich CZ structure plus exact mirror oracle
- `qaoa_maxcut_mirror`: hybrid ansatz structure plus exact mirror oracle
- `vqe_ansatz_mirror`: VQE ansatz structure plus exact mirror oracle

## Verification

Each seed was checked using a lightweight exact statevector engine over the gate subset used in this dataset:
- x, h, z, s, sdg, t, tdg
- rx, ry, rz
- cx, cz, swap, cu1, ccx
- final measurements

For deterministic seeds, the expected outcome had probability > 0.999.  
For Grover seeds, the marked state was verified as the top-probability output and exceeded the acceptance threshold.

## Why this pack is a good seed corpus for bug injection

The seeds intentionally span:
- algorithmic circuits with exact classical oracles,
- entangling families with strong structural semantics,
- phase-sensitive transforms,
- search and estimation circuits,
- hybrid ansatz structures from QAOA/VQE workflows.

This gives you realistic fault targets such as:
- wrong control/target wiring,
- incorrect phase/rotation angles,
- inverse-block corruption,
- missing entanglers,
- measurement-order mistakes,
- layer-order bugs in hybrid ansätze.

## Freshness

Source pages were checked on **2026-04-13** and recorded in per-seed metadata.

