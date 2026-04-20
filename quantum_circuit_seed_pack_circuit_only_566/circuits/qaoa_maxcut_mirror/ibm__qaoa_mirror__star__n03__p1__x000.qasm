OPENQASM 2.0;
include "qelib1.inc";
qreg q[3];
creg c[3];
// name: qaoa_mirror_star_n3_p1_x000
// seed_id: ibm__qaoa_mirror__star__n03__p1__x000
// family: qaoa_maxcut_mirror
// oracle_type: mirror_identity_exact_bitstring
h q[0];
h q[1];
h q[2];
cx q[0],q[1];
rz(0.7964440000000000) q[1];
cx q[0],q[1];
cx q[0],q[2];
rz(0.7964440000000000) q[2];
cx q[0],q[2];
rx(1.2444219999999999) q[0];
rx(1.2444219999999999) q[1];
rx(1.2444219999999999) q[2];
rx(-1.2444219999999999) q[0];
rx(-1.2444219999999999) q[1];
rx(-1.2444219999999999) q[2];
cx q[0],q[2];
rz(-0.7964440000000000) q[2];
cx q[0],q[2];
cx q[0],q[1];
rz(-0.7964440000000000) q[1];
cx q[0],q[1];
h q[2];
h q[1];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
