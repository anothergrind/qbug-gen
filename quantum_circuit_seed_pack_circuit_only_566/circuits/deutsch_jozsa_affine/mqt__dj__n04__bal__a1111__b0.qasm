OPENQASM 2.0;
include "qelib1.inc";
qreg q[5];
creg c[4];
// name: dj_n4_a1111_b0
// seed_id: mqt__dj__n04__bal__a1111__b0
// family: deutsch_jozsa_affine
// oracle_type: exact_bitstring
x q[4];
h q[4];
h q[0];
h q[1];
h q[2];
h q[3];
cx q[0],q[4];
cx q[1],q[4];
cx q[2],q[4];
cx q[3],q[4];
h q[0];
h q[1];
h q[2];
h q[3];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
