OPENQASM 2.0;
include "qelib1.inc";
qreg q[11];
creg c[11];
// name: ghz_mirror_n11_x10101010101
// seed_id: mqt__ghz_mirror__n11__x10101010101
// family: ghz_mirror
// oracle_type: mirror_identity_exact_bitstring
x q[0];
x q[2];
x q[4];
x q[6];
x q[8];
x q[10];
h q[0];
cx q[0],q[1];
cx q[0],q[2];
cx q[0],q[3];
cx q[0],q[4];
cx q[0],q[5];
cx q[0],q[6];
cx q[0],q[7];
cx q[0],q[8];
cx q[0],q[9];
cx q[0],q[10];
cx q[0],q[10];
cx q[0],q[9];
cx q[0],q[8];
cx q[0],q[7];
cx q[0],q[6];
cx q[0],q[5];
cx q[0],q[4];
cx q[0],q[3];
cx q[0],q[2];
cx q[0],q[1];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
measure q[4] -> c[4];
measure q[5] -> c[5];
measure q[6] -> c[6];
measure q[7] -> c[7];
measure q[8] -> c[8];
measure q[9] -> c[9];
measure q[10] -> c[10];
