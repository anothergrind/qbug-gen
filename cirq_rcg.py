"""
Random circuit generators (Cirq)
There are simple random circuit generators that build circuits by sampling gates and qubits at random (with some bias toward 1-qubit vs 2-qubit gates). 
They are basic, task-agnostic generators and sit at the very bottom of the ecosystem: they do not use any specification (truth table, unitary, task objective), 
only random choices. They are useful for benchmarks, noise studies, and ML datasets, but they do not leverage any of the structured methods discussed in the 
automated synthesis literature.
"""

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

    available_one_qubit_gates = ["h", "x", "y", "z"]
    available_two_qubit_gates = ["cnot", "cz", "swap"]
    
    print(f"Available one-qubit gates: {', '.join(available_one_qubit_gates)}")
    selected_one_gates = input(
        "Enter the one-qubit gates to include (comma-separated): "
    ).split(",")

    selected_one_gates = [gate.strip().lower() for gate in selected_one_gates]
    for gate in selected_one_gates:
        if gate not in available_one_qubit_gates:
            print(f"Invalid gate selected: {gate}")
            sys.exit(1)

    print(f"Available two-qubit gates: {', '.join(available_two_qubit_gates)}")
    selected_two_gates = input(
        "Enter the two-qubit gates to include (comma-separated): "
    ).split(",")

    selected_two_gates = [gate.strip().lower() for gate in selected_two_gates]
    for gate in selected_two_gates:
        if gate not in available_two_qubit_gates:
            print(f"Invalid gate selected: {gate}")
            sys.exit(1)

    try:
        circuit_depth = int(
            input("Enter the circuit depth (number of layers): ")
        )
        if circuit_depth <= 0:
            raise ValueError("Circuit depth must be positive.")
    except ValueError as e:
        print(f"Invalid input for circuit depth: {e}")
        sys.exit(1)

    return num_qubits, selected_one_gates, selected_two_gates, circuit_depth

""" Build a random quantum circuit with user-selected gates 
"""
def build_circuit(num_qubits, selected_one_gates, selected_two_gates, circuit_depth):
    qubits = cirq.LineQubit.range(num_qubits)
    circuit = cirq.Circuit()
    
    # map names -> gates
    gate_map = {
        "h": cirq.H,
        "x": cirq.X,
        "y": cirq.Y,
        "z": cirq.Z,
        "cnot": cirq.CNOT,
        "cz": cirq.CZ,
        "swap": cirq.SWAP,
    }
    
    one_qubit_gates = [gate_map[g] for g in selected_one_gates]
    two_qubit_gates = [gate_map[g] for g in selected_two_gates]
    
    # circuit with 60% single, 40% double
    for _ in range(circuit_depth):
        if random.random() < 0.6:
            gate = random.choice(one_qubit_gates)
            q = random.choice(qubits)
            circuit.append(gate(q))
        else:
            if num_qubits >= 2:
                gate = random.choice(two_qubit_gates)
                q1, q2 = random.sample(qubits, 2)
                circuit.append(gate(q1, q2))
            else:
                # go back to single if there's only one
                gate = random.choice(one_qubit_gates)
                circuit.append(gate(qubits[0]))

    return circuit

"""
Purpose: Add bugs to an initial quantum circuit
"""
def add_bugs(circuit, bug_flip_gate=True, bug_wrong_target=True):
    buggy_circuit = cirq.Circuit()

    for moment in circuit:
        for operation in moment:
            if bug_flip_gate and random.random() < 0.1:
                qbit = list(operation.qubits)[0]
                buggy_circuit.append(cirq.X(qbit))
            elif bug_wrong_target and len(operation.qubits) == 2: 
                if random.random() < 0.1:
                    q0, q1 = operation.qubits
                    buggy_circuit.append(operation.gate(q1, q0)) # swapping order for selected_two_gates
                else:
                    buggy_circuit.append(operation)
            else:
                buggy_circuit.append(operation)

    return buggy_circuit

def main():
    num_qubits, selected_one_gates, selected_two_gates, circuit_depth = get_user_input()
    circuit = build_circuit(num_qubits, selected_one_gates, selected_two_gates, circuit_depth)
    print("\nGenerated Initial Circuit:")
    print(circuit)

    buggy_circuit = add_bugs(circuit)
    print("\nGenerated Buggy Circuit")
    print(buggy_circuit)


if __name__ == "__main__":
    main()