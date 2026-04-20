OPENQASM 2.0;
include "qelib1.inc";
qreg q[8];
creg c[8];
// name: ghz_mirror_n8_x11111111
// seed_id: mqt__ghz_mirror__n08__x11111111
// family: ghz_mirror
// oracle_type: mirror_identity_exact_bitstring
x q[0];
x q[1];
x q[2];
x q[3];
x q[4];
x q[5];
x q[6];
x q[7];
h q[0];
cx q[0],q[1];
cx q[0],q[2];
cx q[0],q[3];
cx q[0],q[4];
cx q[0],q[5];
cx q[0],q[6];
cx q[0],q[7];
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
