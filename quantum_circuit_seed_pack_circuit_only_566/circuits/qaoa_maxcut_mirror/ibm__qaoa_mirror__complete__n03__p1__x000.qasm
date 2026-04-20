OPENQASM 2.0;
include "qelib1.inc";
qreg q[3];
creg c[3];
// name: qaoa_mirror_complete_n3_p1_x000
// seed_id: ibm__qaoa_mirror__complete__n03__p1__x000
// family: qaoa_maxcut_mirror
// oracle_type: mirror_identity_exact_bitstring
h q[0];
h q[1];
h q[2];
cx q[0],q[1];
rz(0.6454160000000000) q[1];
cx q[0],q[1];
cx q[0],q[2];
rz(0.6454160000000000) q[2];
cx q[0],q[2];
cx q[1],q[2];
rz(0.6454160000000000) q[2];
cx q[1],q[2];
rx(0.3521200000000000) q[0];
rx(0.3521200000000000) q[1];
rx(0.3521200000000000) q[2];
rx(-0.3521200000000000) q[0];
rx(-0.3521200000000000) q[1];
rx(-0.3521200000000000) q[2];
cx q[1],q[2];
rz(-0.6454160000000000) q[2];
cx q[1],q[2];
cx q[0],q[2];
rz(-0.6454160000000000) q[2];
cx q[0],q[2];
cx q[0],q[1];
rz(-0.6454160000000000) q[1];
cx q[0],q[1];
h q[2];
h q[1];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
