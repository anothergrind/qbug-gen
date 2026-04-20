OPENQASM 2.0;
include "qelib1.inc";
qreg q[2];
creg c[2];
// name: efficient_su2_mirror_n2_r1_x00
// seed_id: ibm__efficient_su2_mirror__n02__r1__ps1__x00
// family: vqe_ansatz_mirror
// oracle_type: mirror_identity_exact_bitstring
ry(-2.2973572091724623) q[0];
rz(1.6573448103607546) q[0];
ry(2.1829905511425176) q[1];
rz(-1.5389466987472471) q[1];
cx q[0],q[1];
cx q[0],q[1];
rz(1.5389466987472471) q[1];
ry(-2.1829905511425176) q[1];
rz(-1.6573448103607546) q[0];
ry(2.2973572091724623) q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
