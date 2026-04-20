OPENQASM 2.0;
include "qelib1.inc";
qreg q[5];
creg c[5];
// name: real_amplitudes_mirror_n5_r1_x00000
// seed_id: ibm__real_amplitudes_mirror__n05__r1__ps2__x00000
// family: vqe_ansatz_mirror
// oracle_type: mirror_identity_exact_bitstring
ry(2.8653478367048724) q[0];
ry(2.8137830868424603) q[1];
ry(-2.7862699307877987) q[2];
ry(-2.6083261806162397) q[3];
ry(2.1080016216381923) q[4];
cx q[0],q[1];
cx q[1],q[2];
cx q[2],q[3];
cx q[3],q[4];
cx q[4],q[0];
cx q[4],q[0];
cx q[3],q[4];
cx q[2],q[3];
cx q[1],q[2];
cx q[0],q[1];
ry(-2.1080016216381923) q[4];
ry(2.6083261806162397) q[3];
ry(2.7862699307877987) q[2];
ry(-2.8137830868424603) q[1];
ry(-2.8653478367048724) q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
measure q[4] -> c[4];
