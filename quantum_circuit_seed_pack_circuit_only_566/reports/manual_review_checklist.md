# Manual review checklist for an undergraduate annotator

Use this checklist when manually spot-checking the seed set.

## Main question

For each sampled seed, answer:
1. Is the circuit **non-trivial**?
2. Does the metadata correctly describe the **intent**?
3. Does the metadata define a **usable oracle**?
4. Does the circuit structure actually match the claimed family?
5. Is the seed a good candidate for later **bug injection**?

## What to do for each reviewed seed

### Step 1: Open the metadata JSON
Check:
- `family`
- `intent_summary`
- `oracle_type`
- source URLs
- `why_good_seed`
- `fault_prone_regions`
- `verification`

### Step 2: Open the QASM file
Confirm that:
- it is a circuit, not Python code
- it is not empty or trivial
- the gate pattern matches the named family

Examples:
- BV should have ancilla preparation, H layers, oracle CNOTs, and final H + measure
- DJ should have the same broad skeleton but encode a constant or affine-balanced oracle
- QPE should contain controlled phase gates and inverse-QFT structure
- Grover should contain an oracle and diffusion structure
- mirror families should visibly contain a forward block and a matching inverse block

### Step 3: Check the oracle
- For `exact_bitstring`, verify that the claimed output bitstring makes sense for the family
- For `marked_state_high_probability`, verify that the claimed marked state matches the oracle encoding
- For `mirror_identity_exact_bitstring`, verify that the circuit really appears to be a circuit followed by its inverse

### Step 4: Check provenance
Make sure the source family/workflow in metadata is plausible:
- MQT Bench for benchmark-family seeds
- IBM tutorial pages for hybrid QAOA/VQE-style seeds

### Step 5: Judge seed quality
Mark **good seed** if:
- it has clear intent,
- it has a usable oracle,
- it has realistic bug-injection sites,
- and it is not merely a one-gate toy.

## What problems to flag

Flag the seed if any of the following happen:
- metadata does not match circuit structure
- oracle is vague or unusable
- circuit is trivial or duplicated in a harmful way
- provenance claim looks wrong
- gate ordering looks inconsistent with the named family
- the inverse block of a mirror seed is obviously not the reverse/inverse of the forward block

## Fast heuristics

A reviewer does **not** need to formally prove every circuit from scratch.

For manual review, it is enough to check:
- family-pattern match,
- oracle plausibility,
- source plausibility,
- and seed usefulness for future bug injection.

## Suggested sampling plan

Do not manually inspect all 566 seeds first.
Instead:
- review 5–10 seeds per family first,
- then inspect any family that shows repeated problems more deeply.

## Optional automated help

Run:
`python tools/verify_pack.py --manifest manifest.csv`

This will re-check the oracle for the QASM subset used in this pack.

