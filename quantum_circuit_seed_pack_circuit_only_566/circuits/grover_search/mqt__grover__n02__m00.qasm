OPENQASM 2.0;
include "qelib1.inc";
qreg q[2];
creg c[2];
// name: grover_n2_m00
// seed_id: mqt__grover__n02__m00
// family: grover_search
// oracle_type: marked_state_high_probability
h q[0];
h q[1];
x q[0];
x q[1];
cz q[0],q[1];
x q[0];
x q[1];
h q[0];
x q[0];
h q[1];
x q[1];
cz q[0],q[1];
x q[0];
h q[0];
x q[1];
h q[1];
measure q[0] -> c[0];
measure q[1] -> c[1];
