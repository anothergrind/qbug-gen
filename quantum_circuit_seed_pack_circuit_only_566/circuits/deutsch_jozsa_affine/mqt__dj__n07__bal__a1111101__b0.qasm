OPENQASM 2.0;
include "qelib1.inc";
qreg q[8];
creg c[7];
// name: dj_n7_a1111101_b0
// seed_id: mqt__dj__n07__bal__a1111101__b0
// family: deutsch_jozsa_affine
// oracle_type: exact_bitstring
x q[7];
h q[7];
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
h q[5];
h q[6];
cx q[0],q[7];
cx q[1],q[7];
cx q[2],q[7];
cx q[3],q[7];
cx q[4],q[7];
cx q[6],q[7];
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
h q[5];
h q[6];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
measure q[4] -> c[4];
measure q[5] -> c[5];
measure q[6] -> c[6];
