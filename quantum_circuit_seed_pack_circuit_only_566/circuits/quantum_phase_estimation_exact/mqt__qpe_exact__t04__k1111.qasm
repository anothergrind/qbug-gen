OPENQASM 2.0;
include "qelib1.inc";
qreg q[5];
creg c[4];
// name: qpe_exact_t4_k15
// seed_id: mqt__qpe_exact__t04__k1111
// family: quantum_phase_estimation_exact
// oracle_type: exact_bitstring
x q[4];
h q[0];
h q[1];
h q[2];
h q[3];
cu1(47.1238898038468932) q[0],q[4];
cu1(23.5619449019234466) q[1],q[4];
cu1(11.7809724509617233) q[2],q[4];
cu1(5.8904862254808616) q[3],q[4];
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
