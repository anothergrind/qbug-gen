OPENQASM 2.0;
include "qelib1.inc";
qreg q[7];
creg c[6];
// name: bv_n6_s111011
// seed_id: mqt__bv__n06__s111011
// family: bernstein_vazirani
// oracle_type: exact_bitstring
x q[6];
h q[6];
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
h q[5];
cx q[0],q[6];
cx q[1],q[6];
cx q[2],q[6];
cx q[4],q[6];
cx q[5],q[6];
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
h q[5];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
measure q[4] -> c[4];
measure q[5] -> c[5];
