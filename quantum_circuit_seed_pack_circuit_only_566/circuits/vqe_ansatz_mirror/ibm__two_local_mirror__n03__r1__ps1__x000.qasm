OPENQASM 2.0;
include "qelib1.inc";
qreg q[3];
creg c[3];
// name: two_local_mirror_n3_r1_x000
// seed_id: ibm__two_local_mirror__n03__r1__ps1__x000
// family: vqe_ansatz_mirror
// oracle_type: mirror_identity_exact_bitstring
rx(-2.2973572091724623) q[0];
rz(-1.5389466987472471) q[0];
rx(2.1829905511425176) q[1];
rz(-0.0286821937124713) q[1];
rx(1.6573448103607546) q[2];
rz(-0.3173569996006864) q[2];
cx q[0],q[1];
cx q[1],q[2];
cx q[1],q[2];
cx q[0],q[1];
rz(0.3173569996006864) q[2];
rx(-1.6573448103607546) q[2];
rz(0.0286821937124713) q[1];
rx(-2.1829905511425176) q[1];
rz(1.5389466987472471) q[0];
rx(2.2973572091724623) q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
