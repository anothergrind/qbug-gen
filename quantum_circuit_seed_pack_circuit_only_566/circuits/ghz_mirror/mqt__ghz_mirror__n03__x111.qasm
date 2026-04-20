OPENQASM 2.0;
include "qelib1.inc";
qreg q[3];
creg c[3];
// name: ghz_mirror_n3_x111
// seed_id: mqt__ghz_mirror__n03__x111
// family: ghz_mirror
// oracle_type: mirror_identity_exact_bitstring
x q[0];
x q[1];
x q[2];
h q[0];
cx q[0],q[1];
cx q[0],q[2];
cx q[0],q[2];
cx q[0],q[1];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
