OPENQASM 2.0;
include "qelib1.inc";
qreg q[3];
creg c[3];
// name: qft_mirror_n3_x111
// seed_id: mqt__qft_mirror__n03__x111
// family: qft_mirror
// oracle_type: mirror_identity_exact_bitstring
x q[0];
x q[1];
x q[2];
h q[0];
cu1(1.5707963267948966) q[1],q[0];
cu1(0.7853981633974483) q[2],q[0];
h q[1];
cu1(1.5707963267948966) q[2],q[1];
h q[2];
swap q[0],q[2];
swap q[0],q[2];
h q[2];
cu1(-1.5707963267948966) q[2],q[1];
h q[1];
cu1(-0.7853981633974483) q[2],q[0];
cu1(-1.5707963267948966) q[1],q[0];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
