OPENQASM 2.0;
include "qelib1.inc";
qreg q[6];
creg c[5];
// name: qpe_exact_t5_k27
// seed_id: mqt__qpe_exact__t05__k11011
// family: quantum_phase_estimation_exact
// oracle_type: exact_bitstring
x q[5];
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
cu1(84.8230016469244106) q[0],q[5];
cu1(42.4115008234622053) q[1],q[5];
cu1(21.2057504117311026) q[2],q[5];
cu1(10.6028752058655513) q[3],q[5];
cu1(5.3014376029327757) q[4],q[5];
swap q[0],q[4];
swap q[1],q[3];
h q[4];
cu1(-1.5707963267948966) q[4],q[3];
h q[3];
cu1(-0.7853981633974483) q[4],q[2];
cu1(-1.5707963267948966) q[3],q[2];
h q[2];
cu1(-0.3926990816987241) q[4],q[1];
cu1(-0.7853981633974483) q[3],q[1];
cu1(-1.5707963267948966) q[2],q[1];
h q[1];
cu1(-0.1963495408493621) q[4],q[0];
cu1(-0.3926990816987241) q[3],q[0];
cu1(-0.7853981633974483) q[2],q[0];
cu1(-1.5707963267948966) q[1],q[0];
h q[0];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
measure q[4] -> c[4];
