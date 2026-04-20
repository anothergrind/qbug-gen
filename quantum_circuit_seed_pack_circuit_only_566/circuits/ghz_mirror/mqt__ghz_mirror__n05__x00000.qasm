OPENQASM 2.0;
include "qelib1.inc";
qreg q[5];
creg c[5];
// name: ghz_mirror_n5_x00000
// seed_id: mqt__ghz_mirror__n05__x00000
// family: ghz_mirror
// oracle_type: mirror_identity_exact_bitstring
h q[0];
cx q[0],q[1];
cx q[0],q[2];
cx q[0],q[3];
cx q[0],q[4];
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
