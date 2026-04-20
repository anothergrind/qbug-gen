OPENQASM 2.0;
include "qelib1.inc";
qreg q[2];
creg c[2];
// name: real_amplitudes_mirror_n2_r2_x00
// seed_id: ibm__real_amplitudes_mirror__n02__r2__ps2__x00
// family: vqe_ansatz_mirror
// oracle_type: mirror_identity_exact_bitstring
ry(2.8653478367048724) q[0];
ry(2.8137830868424603) q[1];
cx q[0],q[1];
ry(-2.7862699307877987) q[0];
ry(-2.6083261806162397) q[1];
cx q[0],q[1];
cx q[0],q[1];
ry(2.6083261806162397) q[1];
ry(2.7862699307877987) q[0];
cx q[0],q[1];
ry(-2.8137830868424603) q[1];
ry(-2.8653478367048724) q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
