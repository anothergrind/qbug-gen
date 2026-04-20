OPENQASM 2.0;
include "qelib1.inc";
qreg q[6];
creg c[5];
// name: qpe_exact_t5_k13
// seed_id: mqt__qpe_exact__t05__k01101
// family: quantum_phase_estimation_exact
// oracle_type: exact_bitstring
x q[5];
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
cu1(40.8407044966673141) q[0],q[5];
cu1(20.4203522483336570) q[1],q[5];
cu1(10.2101761241668285) q[2],q[5];
cu1(5.1050880620834143) q[3],q[5];
cu1(2.5525440310417071) q[4],q[5];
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
