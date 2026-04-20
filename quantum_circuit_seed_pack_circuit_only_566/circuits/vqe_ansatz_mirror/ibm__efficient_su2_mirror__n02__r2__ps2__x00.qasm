OPENQASM 2.0;
include "qelib1.inc";
qreg q[2];
creg c[2];
// name: efficient_su2_mirror_n2_r2_x00
// seed_id: ibm__efficient_su2_mirror__n02__r2__ps2__x00
// family: vqe_ansatz_mirror
// oracle_type: mirror_identity_exact_bitstring
ry(2.8653478367048724) q[0];
rz(-2.7862699307877987) q[0];
ry(2.8137830868424603) q[1];
rz(-2.6083261806162397) q[1];
cx q[0],q[1];
ry(2.1080016216381923) q[0];
rz(1.0664475645108888) q[0];
ry(1.4826431682506733) q[1];
rz(-1.2055141906593165) q[1];
cx q[0],q[1];
cx q[0],q[1];
rz(1.2055141906593165) q[1];
ry(-1.4826431682506733) q[1];
rz(-1.0664475645108888) q[0];
ry(-2.1080016216381923) q[0];
cx q[0],q[1];
rz(2.6083261806162397) q[1];
ry(-2.8137830868424603) q[1];
rz(2.7862699307877987) q[0];
ry(-2.8653478367048724) q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
