Purpose of this file is to understand how these various AI/LLM tools generate random quantum circuits, through the code outputted.

Wrote in obsidian but uploading here

**Relevant GitHub repository:** https://github.com/anothergrind/random-qc-generator
### Claude
File name: `claude_rcg.py`
Doesn't use any popular Python libraries for quantum computing, just uses general python libraries, in this case: random, List, Tuple, Dict, and json

#### Structure 
- QuantumCircuit class
	- __init__ method
	  **Takes in**
		- gates: defines a list of gates (List)
		- num_qubits: defines the number of qubits (int)
		**Outputs**
		- updated parameters from above
	- add_gate method
		**Takes in**
		- gate_type: defines the type of quantum gate you are adding (str)
		- qubits: defines a list of integers that contain existing qubits (List)
		- params: defines a dictionary of parameters (Dict)
		**Outputs**
		- updated version of gates list
	- __str__ method
		**Takes in**
		- nothing
		**Outputs**
		- string of qubits & parameters
	- to_qasm method
		**Takes in**
		- nothing
		**Output**
		- string of gates & parameters in the OpenQASM format
- QuantumCircuitGenerator class
	- generate method
		**Takes in**
		- num_qubits: number of qubits in the circuit (int)
		- num_gates: number of gates to add (int)
		- use_parametric: Whether to use parametric gates (RX, RY, RZ) (bool)
		**Outputs**
		- randomized quantum circuit
- Bug Injector class
	- inject_invalid_qubit method
		**Takes in**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- Tuple(QuantumCircuit, str)
	- inject_duplicate_control_target method
		**Takes in**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- Tuple(QuantumCircuit, str)
	- inject_missing_parameter method
		**Takes in**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- Tuple(QuantumCircuit, str)
	- inject_wrong_gate_arity method
		**Takes in**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- Tuple(QuantumCircuit, str)
	- inject_invalid_gate_name method
		**Takes in**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- Tuple(QuantumCircuit, str)
	- inject_random_bug method
		**Takes in**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- Tuple(QuantumCircuit, str)
	  
**Note:** QuantumCircuitGenerator is built on top of QuantumCircuit


#### Sample output
**Note:** Removed the ======
python claude_rcg.py 

QUANTUM CIRCUIT GENERATOR WITH BUG INJECTION


1. CLEAN CIRCUIT
------------------------------------------------------------
Quantum Circuit (4 qubits)

1. RX(q1) {'theta': 1.2547345371918401}
2. RX(q0) {'theta': 6.1576719794317505}
3. T(q0)
4. RZ(q0) {'theta': 2.480379657419438}
5. H(q0)
6. X(q1)
7. CZ(q1, q2)
8. X(q0)


9. BUGGY CIRCUIT
------------------------------------------------------------
Injected: Bug: Gate 4 changed from RY to INVALID_GATE_41

Quantum Circuit (4 qubits)

1. H(q2)
2. Z(q3)
3. RY(q2) {'theta': 3.3748362142030297}
4. INVALID_GATE_41(q0) {'theta': 0.2499101331840231}
5. T(q2)
6. H(q0)
7. CZ(q1, q2)
8. X(q2)


9. QASM EXPORT (Clean Circuit)
------------------------------------------------------------
OPENQASM 2.0;
include "qelib1.inc";
qreg q[4];
creg c[4];

rx(1.2547345371918401) q[1];
rx(6.1576719794317505) q[0];
t q[0];
rz(2.480379657419438) q[0];
h q[0];
x q[1];
cz q[1],q[2];
x q[0];


4. MULTIPLE BUG INJECTION
------------------------------------------------------------
Injected bugs:
  - Bug: Single-qubit gate 5 given 2 qubits
  - Bug: Gate 6 changed from RZ to INVALID_GATE_54
  - Bug: Gate 4 has same control and target qubit

Quantum Circuit (3 qubits)
1. S(q1)
2. Z(q1)
3. H(q0)
4. CZ(q0, q0)
5. S(q0, q0)
6. INVALID_GATE_54(q1) {'theta': 1.1879212744009677}


### Gemini
File name: `gemini_rcg.py`
Libraries: Qiskit, numpy, and random
#### Structure
- QuantumCircuitLab class
	- generate_random_circuit
		**Takes in**
		- depth: how many layers deep a quantum circuit goes (int)
		**Outputs**
		- random quantum circuit
	- inject_bug method
		**Takes in**
		- circuit: a randomized quantum circuit (QuantumCircuit)
		- bug_type: swap (str)
		**Outputs**
		- buggy quantum circuit
	- run_simulation method
		**Takes in**
		- qc: a randomized quantum circuit (QuantumCircuit)
		**Outputs**
		- a number of counts

#### Sample Output
python gemini_rcg.py
Generating clean circuit...
Injecting bugs...
[!] Bug Injected: Unintended RZ rotation on Qubit 2.

Running simulations...

--- RESULTS COMPARISON ---
State      | Golden     | Buggy

001        | 498        | 519
110        | 526        | 505

Note: Differences in counts indicate the impact of the injected bug.
### ChatGPT
File name: `chatgpt_rcg.py`
Libraries: argparse, random, and Qiskit

#### Structure
- Initialize and classify types of qubit gates
	- Single
	- Two
	- Three
	- Valid
- Initialize bug types
- parse_gate_list method
  **Takes In**
	-  gates_str: string of gates (str)
  **Outputs**
	- string of valid supported gates
- parse_bug_types method
	**Takes In**
	-  bug_types_str: string of bug types (str)
	**Outputs**
	- string of valid supported bug types
- pick_gate method
  **Takes In**
	-  selected_gates: specified gates (Any)
	- strategy: a string representing the existing strategy (Any)
	- layer_idx: number that tells us how deep in the quantum circuit we currently are (Any)
	- rng: ??? (Any)
  **Outputs**
	- a selected gate
- apply_gate method
  **Takes In**
	-  qc: a randomized quantum circuit (Any)
	- gate: Specified gate from pick_gate (Any)
	- qubit: 
	- num_qubits: number of qubits (Any)
	- bug_action: what the bug is doing (Any)
	- rng: ???
  **Outputs**
	- updated gate with bug
- build_quantum_circuit method
  **Takes In**
	-  num_qubits: number of qubits (Any)
	- selected_gates: specified gates (Any)
	- circuit_depth: how deep the circuit goes (Any)
	- gate_application: how the gate is applied (Any)
	- bug_rate: ??? (Any)
	- bug_types:  specific type of bug (Any)
	- seed: ??? (Any)
	- measure: ??? (Any)
  **Outputs**
	- string of valid supported gates
- simulate_circuit method
  **Takes In**
	-  qc: a randomized quantum circuit (Any)
	- shots: number of times the backend is run (Any)
  **Outputs**
	- count of the result
- build_arg_parser method
  **Takes In**
	-  nothing
  **Outputs**
	- argument parser
#### Sample Output
python chatgpt_rcg.py --num-qubits=2 --depth=3

Generated circuit:
          ┌───┐          ┌─┐   
q_0: ──■──┤ X ├──■───────┤M├───
     ┌─┴─┐├───┤┌─┴─┐┌───┐└╥┘┌─┐
q_1: ┤ X ├┤ X ├┤ X ├┤ H ├─╫─┤M├
     └───┘└───┘└───┘└───┘ ║ └╥┘
c: 2/═════════════════════╩══╩═
                          0  1 
### Perplexity
File name: `perplexity_rcg.py`
Libraries: math, random, List, Optional, Dict, Any, Tuple

#### Structure
- Initializing single & double qubit gates
- RandomCircuitGenerator Class
	- __init__ method
	  **Takes In**
		-  num_qubits: number of qubits (int)
		- depth: how many layers the quantum circuit has (int)
		- single_qubit_gates: List of single qubit gates Optional(int)
		- two_qubit_gates: List of two qubit gates Optional(int)
		- seed: number that impacts the randomness of the circuit Optional(int)
	  **Outputs**
		- updated variables + new variable rng which is a random(seed)
	- _random_angle_ method
	  **Takes In**
		-  nothing
	  **Outputs**
		- a random angle, used to calculate other values (float)
	- _apply_single_qubit_gate_ method
	  **Takes In**
		-  qc: a random quantum circuit (QuantumCircuit)
		- gate: a specific gate (str)
		- qubit: referencing a specific qubit (int)
	  **Outputs**
		- string of valid supported gates
		- generate method
	- _apply_two_qubit_gate_ method
	  **Takes In**
		-  qc: a random quantum circuit (QuantumCircuit)
		- gate: a specific gate (str)
		- q0: reference qubit (int)
		- q1: target qubit (int)
	  **Outputs**
		- string of valid supported gates
		- generate method
	- generate method
		**Takes In**
		- nothing
		**Outputs**
		- a random quantum circuit (QuantumCircuit)
- BugInjector Class
	- __init__ method
		**Takes In**
		- seed: number used to generate random value Optional(int)
		**Outputs**
		- nothing, just updates the rng variable
	- inject_bugs method
		**Takes In**
		- circuit: a quantum circuit (QuantumCircuit)
		- bug_types: type of bug formatted in a string (Optional(List(str)))
		- num_bugs: number of bugs, limited to 1 in this case (int)
		**Outputs**
		- new circuit with randomly injected bugs
		- Tuple(QuantumCircuit, List(Dict(str, Any)))
	- _choose_instruction_index_ method
		**Takes In**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- random index within the quantum circuit Optional(int)
	- _bug_gate_replacement_ method
		**Takes In**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- data for old & new bug gate Optional(Dict(str, Any))
	- _bug_angle_perturbation_ method
		**Takes In**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- data for old and new bug angle Optional(Dict(str, Any))
	- _bug_gate_deletion_ method
		**Takes In**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- data that will get deleted Optional(Dict(str, Any))
	- _bug_gate_insertion_ method
		**Takes In**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- data that will get added Optional(Dict(str, Any))
	- _bug_swap_control_target_ method
		**Takes In**
		- circuit: a quantum circuit (QuantumCircuit)
		**Outputs**
		- data that's getting swapped Optional(Dict(str, Any))

#### Sample Output
python perplexity_rcg.py
=== Random circuit generator + bug injector demo ===

Original circuit:
      ┌────────────┐                         ┌────────────┐
q_0: ─┤ Rx(0.1997) ├───────────────■───────■─┤ Ry(3.3692) ├───────■──
      └───┬───┬────┘    ┌───┐      │ ┌───┐ │ └────────────┘┌───┐  │
q_1: ─────┤ X ├─────────┤ H ├──────┼─┤ X ├─┼───────■───────┤ X ├──┼──
          └─┬─┘     ┌───┴───┴────┐ │ └─┬─┘ │       │       ├───┤  │
q_2: ───────■───────┤ Rz(2.6359) ├─┼───■───┼───────■───────┤ T ├──┼──
     ┌─────────────┐└────────────┘ │       │     ┌───┐     └───┘┌─┴─┐
q_3: ┤ Rz(0.54625) ├───────────────■───────■─────┤ H ├──────────┤ X ├
     └─────────────┘                             └───┘          └───┘
### Deepseek
File name: `deepseek_rcg.py`
Libraries: numpy, random, itertools, List, Dict, Tuple, Optional, Union
#### Structure  
 - QuantumBugInjector class  
	- **`__init__` method**  
	  **Takes In**  
	  - `bug_probability`: probability that a bug will be injected when generation is enabled (float)  
	  **Outputs**  
	  - updates `bug_probability` and initializes an empty `injected_bugs` list
	
	- **`inject_bug` method**  
	  **Takes In**  
	  - `circuit`: a circuit represented as a dictionary with fields like `n_qubits`, `gates`, `measurements` (Dict)  
	  - `bug_type`: specific bug type string, or `None` to choose randomly from supported types (Optional(str))  
	  **Outputs**  
	  - a shallow-copied circuit dictionary with one bug injected  
	  - appends a bug info entry into `injected_bugs`
	
	- **`_inject_gate_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - updated circuit and a bug info dict describing a wrong single- or two-qubit gate replacement (Tuple(Dict, Dict)) 
	
	- **`_inject_parameter_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - updated circuit and bug info where a rotation gate's parameter is perturbed by a random error (Tuple(Dict, Dict)) 
	
	- **`_inject_qubit_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - updated circuit and bug info showing gates applied to the wrong qubit(s) (Tuple(Dict, Dict))  
	
	- **`_inject_control_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - updated circuit and bug info where the control qubit is changed incorrectly (Tuple(Dict, Dict))
	
	- **`_inject_missing_gate` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - updated circuit with one gate removed and a bug info record describing the removed gate (Tuple(Dict, Dict)) 
	
	- **`_inject_extra_gate` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - updated circuit with a new random single- or two-qubit gate inserted and bug info describing that gate (Tuple(Dict, Dict)) 
	
	- **`_inject_measurement_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - ensures a `measurements` list exists, flips one measurement basis (X/Y/Z), and returns circuit plus bug info (Tuple(Dict, Dict)) 
	
	- **`_inject_timing_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - swaps the order of two consecutive gates and returns circuit plus bug info (Tuple(Dict, Dict)) 
	
	- **`_inject_decoherence_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - annotates the circuit with decoherence parameters (T1, T2) and marks some gates as decoherence-affected, plus bug info (Tuple(Dict, Dict)) 
	
	- **`_inject_crosstalk_error` method**  
	  **Takes In**  
	  - `circuit`: a circuit dictionary (Dict)  
	  **Outputs**  
	  - adds a symmetric crosstalk matrix, marks affected two-qubit gates, and returns circuit plus bug info (Tuple(Dict, Dict)) 

-  RandomQuantumCircuitGenerator class  
	- **`__init__` method**  
	  **Takes In**  
	  - `n_qubits`: number of qubits (int)  
	  - `depth`: number of circuit layers (int)  
	  **Outputs**  
	  - initializes generator settings, available gates, and a `QuantumBugInjector` instance 
	
	- **`generate_circuit` method**  
	  **Takes In**  
	  - `add_bugs`: whether to inject bugs into the generated circuit (bool)  
	  - `bug_types`: list of bug type strings to restrict injection, or `None` for all (Optional(List(str)))  
	  **Outputs**  
	  - a circuit dictionary with fields like `id`, `n_qubits`, `depth`, `gates`, `measurements`, and optional bug annotations 
	
	- **`generate_multiple_circuits` method**  
	  **Takes In**  
	  - `n_circuits`: how many circuits to generate (int)  
	  - `bug_ratio`: fraction of circuits that should contain bugs (float)  
	  **Outputs**  
	  - list of circuit dictionaries (List(Dict)) 

#### Sample Output
python deepseek_rcg.py
Quantum Circuit Generator with Bug Injection


1. Generating a clean circuit (no bugs):

QUANTUM CIRCUIT (ID: N/A)

Qubits: 4, Depth: 8

Gate Sequence:

  0. H      on q[1]
  1. T      on q[1]
  2. H      on q[1]
  3. H      on q[3]
  4. T      on q[0]
  5. Y      on q[1]
  6. SWAP   on q[1, 2]
  7. Y      on q[3]

Measurements:

q0: Y-basis
q1: X-basis
q2: Y-basis
q3: X-basis



2. Generating a circuit with random bugs:


QUANTUM CIRCUIT (ID: N/A)

Qubits: 4, Depth: 8

Gate Sequence:

  0. RZ     on q[1] (θ=1.407)
  1. S      on q[1]
  2. Y      on q[0]
  3. RY     on q[0] (θ=1.729)
  4. X      on q[1]
  5. S      on q[3]
  6. RY     on q[3] (θ=0.157)
  7. Y      on q[3]

Measurements:

q0: Y-basis
q1: X-basis
q2: X-basis
q3: Y-basis



3. Generating multiple circuits with varying bugs:


QUANTUM CIRCUIT (ID: circuit_000)

Qubits: 4, Depth: 8
⚠️  CONTAINS BUGS ⚠️

Gate Sequence:

  0. SWAP   on q[1, 2]
  1. T      on q[0]
  2. CNOT   on q[0, 3]
  3. X      on q[0]
  4. S      on q[2]
  5. X      on q[2]
  6. CPHASE on q[0, 2] (θ=4.389)
  7. T      on q[0]

Measurements:

q0: X-basis
q1: Z-basis
q2: X-basis
q3: Y-basis



QUANTUM CIRCUIT (ID: circuit_001)

Qubits: 4, Depth: 8

Gate Sequence:

  0. S      on q[1]
  1. S      on q[1]
  2. RX     on q[0] (θ=5.990)
  3. X      on q[0]
  4. X      on q[3]
  5. X      on q[2]
  6. S      on q[2]
  7. Z      on q[1]

Measurements:

q0: X-basis
q1: X-basis
q2: X-basis
q3: Y-basis



QUANTUM CIRCUIT (ID: circuit_002)

Qubits: 4, Depth: 8
⚠️  CONTAINS BUGS ⚠️

Gate Sequence:

  0. RX     on q[0] (θ=4.257)
  1. RX     on q[2] (θ=4.220)
  2. CPHASE on q[2, 0] (θ=6.093)
  3. CNOT   on q[0, 2]
  4. SWAP   on q[0, 1]
  5. CPHASE on q[2, 0] (θ=3.906)
  6. RY     on q[3] (θ=1.583)
  7. RY     on q[2] (θ=1.634)

Measurements:

q0: X-basis
q1: X-basis
q2: X-basis
q3: Z-basis



4. Injecting specific bug types:


QUANTUM CIRCUIT (ID: specific_bugs)

Qubits: 4, Depth: 8
⚠️  CONTAINS BUGS ⚠️
Injected bugs: 3
  1. gate_error: Gate H replaced with H
  2. parameter_error: Parameter error of -0.723 added to CPHASE gate
  3. qubit_error: Gate applied to wrong qubit(s)

Gate Sequence:

  0. H      on q[1]
  1. CNOT   on q[0, 1]
  2. H      on q[1] (θ=1.916)
  3. SWAP   on q[3, 2]
  4. RY     on q[3] (θ=0.135)
  5. CPHASE on q[0, 2] (θ=2.288)
  6. X      on q[0]
  7. X      on q[2]

Measurements:

q0: Y-basis
q1: Z-basis
q2: X-basis
q3: Z-basis



5. Bug Type Statistics:

Bug frequency:
  gate_error: 1 times
  parameter_error: 1 times
  qubit_error: 1 times



