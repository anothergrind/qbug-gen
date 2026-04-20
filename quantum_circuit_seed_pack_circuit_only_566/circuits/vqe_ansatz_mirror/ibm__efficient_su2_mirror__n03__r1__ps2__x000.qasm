OPENQASM 2.0;
include "qelib1.inc";
qreg q[3];
creg c[3];
// name: efficient_su2_mirror_n3_r1_x000
// seed_id: ibm__efficient_su2_mirror__n03__r1__ps2__x000
// family: vqe_ansatz_mirror
// oracle_type: mirror_identity_exact_bitstring
ry(2.8653478367048724) q[0];
rz(-2.6083261806162397) q[0];
ry(2.8137830868424603) q[1];
rz(2.1080016216381923) q[1];
ry(-2.7862699307877987) q[2];
rz(1.4826431682506733) q[2];
cx q[0],q[1];
cx q[1],q[2];
cx q[2],q[0];
cx q[2],q[0];
cx q[1],q[2];
cx q[0],q[1];
rz(-1.4826431682506733) q[2];
ry(2.7862699307877987) q[2];
rz(-2.1080016216381923) q[1];
ry(-2.8137830868424603) q[1];
rz(2.6083261806162397) q[0];
ry(-2.8653478367048724) q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
