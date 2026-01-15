"""
Random circuit generators (Cirq)
There are simple random circuit generators that build circuits by sampling gates and qubits at random (with some bias toward 1-qubit vs 2-qubit gates). 
They are basic, task-agnostic generators and sit at the very bottom of the ecosystem: they do not use any specification (truth table, unitary, task objective), 
only random choices. They are useful for benchmarks, noise studies, and ML datasets, but they do not leverage any of the structured methods discussed in the 
automated synthesis literature.
"""

# Inspiration from Soneya
# TODO: Flesh out the Cirq RCG with bugs (similar to what I have on qiskit_rcg.py)

import sys
import cirq
import random

"""
Purpose: get and validate user inputs for the quantum circuit parameters
"""
def get_user_input():
    try:
        num_qubits = int(input("Enter the number of qubits: "))
        if num_qubits <= 0:
            raise ValueError("Number of qubits must be positive.")
    except ValueError as e:
        print(f"Invalid input for number of qubits: {e}")
        sys.exit(1)

    one_qubit_gates = [cirq.H, cirq.X, cirq.Y, cirq.Z]
    two_qubit_gates = [cirq.CNOT, cirq.CZ, cirq.SWAP]
    
    print(f"Available gates: {','.join(one_qubit_gates)}")
    selected_one_gates = input(
        "Enter the one qubit gates to include (comma-separated): "
    ).split(",")

    selected_one_gates = [gate.strip() for gate in selected_one_gates]
    for gate in selected_one_gates:
        if gate not in one_qubit_gates:
            print(f"Invalid gate selected: {gate}")
            sys.exit(1)

    print(f"Available gates: {','.join(two_qubit_gates) }")
    selected_two_gates = input(
        "Enter the two qubit gates to include (comma-separated): "
    ).split(",")

    selected_two_gates = [gate.strip() for gate in selected_two_gates]
    for gate in selected_two_gates:
        if gate not in two_qubit_gates:
            print(f"Invaid gate selected: {gate}")
            sys.exit(1)

    try:
        circuit_depth = int(
            input("Enter the circuit depth (number of layers): ")
        )
        if circuit_depth <= 0:
            raise ValueError("Circuit depth must be positive")
    except ValueError as e:
        print(f"Invalid input for circuit depth: {e}")
        sys.exit(1)

    return(
        num_qubits,
        selected_one_gates,
        selected_two_gates,
        circuit_depth,
    )

def random_cirq_circuit(n_qubits, depth):
    qubits = cirq.LineQubit.range(n_qubits)
    circuit = cirq.Circuit()
    one_qubit_gates = [cirq.X, cirq.Y, cirq.Z, cirq.H]
    two_qubit_gates = [cirq.CNOT, cirq.CZ, cirq.SWAP]
    for _ in range(depth):
        if random.random() < 0.7:
            gate = random.choice(one_qubit_gates)
            q = random.choice(qubits)
            circuit.append(gate(q))
        else:
            gate = random.choice(two_qubit_gates)
            q1, q2 = random.sample(qubits, 2)
            circuit.append(gate(q1, q2))
    return circuit
c = random_cirq_circuit(n_qubits=5, depth=20)
print(c)