OPENQASM 2.0;
include "qelib1.inc";
qreg q[4];
creg c[4];
// name: qaoa_mirror_star_n4_p1_x0000
// seed_id: ibm__qaoa_mirror__star__n04__p1__x0000
// family: qaoa_maxcut_mirror
// oracle_type: mirror_identity_exact_bitstring
h q[0];
h q[1];
h q[2];
h q[3];
cx q[0],q[1];
rz(2.1922000000000001) q[1];
cx q[0],q[1];
cx q[0],q[2];
rz(2.1922000000000001) q[2];
cx q[0],q[2];
cx q[0],q[3];
rz(2.1922000000000001) q[3];
cx q[0],q[3];
rx(0.7865340000000000) q[0];
rx(0.7865340000000000) q[1];
rx(0.7865340000000000) q[2];
rx(0.7865340000000000) q[3];
rx(-0.7865340000000000) q[0];
rx(-0.7865340000000000) q[1];
rx(-0.7865340000000000) q[2];
rx(-0.7865340000000000) q[3];
cx q[0],q[3];
rz(-2.1922000000000001) q[3];
cx q[0],q[3];
cx q[0],q[2];
rz(-2.1922000000000001) q[2];
cx q[0],q[2];
cx q[0],q[1];
rz(-2.1922000000000001) q[1];
cx q[0],q[1];
h q[3];
h q[2];
h q[1];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
