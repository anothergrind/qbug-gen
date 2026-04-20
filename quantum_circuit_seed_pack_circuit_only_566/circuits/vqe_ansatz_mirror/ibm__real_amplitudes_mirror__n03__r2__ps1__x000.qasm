OPENQASM 2.0;
include "qelib1.inc";
qreg q[3];
creg c[3];
// name: real_amplitudes_mirror_n3_r2_x000
// seed_id: ibm__real_amplitudes_mirror__n03__r2__ps1__x000
// family: vqe_ansatz_mirror
// oracle_type: mirror_identity_exact_bitstring
ry(-2.2973572091724623) q[0];
ry(2.1829905511425176) q[1];
ry(1.6573448103607546) q[2];
cx q[0],q[1];
cx q[1],q[2];
cx q[2],q[0];
ry(-1.5389466987472471) q[0];
ry(-0.0286821937124713) q[1];
ry(-0.3173569996006864) q[2];
cx q[0],q[1];
cx q[1],q[2];
cx q[2],q[0];
cx q[2],q[0];
cx q[1],q[2];
cx q[0],q[1];
ry(0.3173569996006864) q[2];
ry(0.0286821937124713) q[1];
ry(1.5389466987472471) q[0];
cx q[2],q[0];
cx q[1],q[2];
cx q[0],q[1];
ry(-1.6573448103607546) q[2];
ry(-2.1829905511425176) q[1];
ry(2.2973572091724623) q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
