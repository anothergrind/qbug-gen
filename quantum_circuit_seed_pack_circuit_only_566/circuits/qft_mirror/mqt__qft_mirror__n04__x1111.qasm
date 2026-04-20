OPENQASM 2.0;
include "qelib1.inc";
qreg q[4];
creg c[4];
// name: qft_mirror_n4_x1111
// seed_id: mqt__qft_mirror__n04__x1111
// family: qft_mirror
// oracle_type: mirror_identity_exact_bitstring
x q[0];
x q[1];
x q[2];
x q[3];
h q[0];
cu1(1.5707963267948966) q[1],q[0];
cu1(0.7853981633974483) q[2],q[0];
cu1(0.3926990816987241) q[3],q[0];
h q[1];
cu1(1.5707963267948966) q[2],q[1];
cu1(0.7853981633974483) q[3],q[1];
h q[2];
cu1(1.5707963267948966) q[3],q[2];
h q[3];
swap q[0],q[3];
swap q[1],q[2];
swap q[0],q[3];
swap q[1],q[2];
h q[3];
cu1(-1.5707963267948966) q[3],q[2];
h q[2];
cu1(-0.7853981633974483) q[3],q[1];
cu1(-1.5707963267948966) q[2],q[1];
h q[1];
cu1(-0.3926990816987241) q[3],q[0];
cu1(-0.7853981633974483) q[2],q[0];
cu1(-1.5707963267948966) q[1],q[0];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
