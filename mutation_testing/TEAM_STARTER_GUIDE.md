# Mutation Testing Starter Guide (Friday Scope)

This version is intentionally narrow: the only required demo outcome is **gate add + gate remove**.

## Scope lock (what is in / out)

### In scope

- `GateAddition.mutate()` in `gate_add.py`
- `GateDeletion.mutate()` in `gate_delete.py`
- One demo run showing the same base circuit, then:
  - one add mutant
  - one remove mutant

### Out of scope for Friday

- Equivalent substitution (`equivalent_gate.py`)
- Measurement insertion/deletion (`measurement_mutator.py`)
- Full mutation framework polish or advanced reporting

## Team split (3 people, low overhead)

### Huzzaifa

- Own `MeasurementDeletion.mutate()` in `measurement_mutator.py` end-to-end.
- Verify behavior on:
  - circuit with one or more measurements
  - edge case with no measurements

### Akshaj

- Own `EquivalentGateSubstitution.mutate()` in `equivalent_gate.py` end-to-end.
- Verify behavior on:
  - circuit with eligible gates (x, z, s, cx, cz)
  - edge case with no eligible gates

### Kamsi

- Own `MeasurementInsertion.mutate()` in `measurement_mutator.py` end-to-end.
- Verify behavior on:
  - circuit with and without pre-existing measurements
  - confirm output has one extra measurement and one extra classical bit

## Deliverable definition (Friday)

- Demo runs without crashing.
- Add and remove each produce a visibly changed circuit.
- Original circuit remains unchanged (mutations are on copies).
- Team can explain, in plain language, what was added and what was removed.

## Practical completion checklist

- `GateDeletion` implemented and exercised at least once.
- `GateAddition` implemented and exercised at least once.
- Single command/cell to run the demo from start to finish.
- No work blocked by out-of-scope operators.
