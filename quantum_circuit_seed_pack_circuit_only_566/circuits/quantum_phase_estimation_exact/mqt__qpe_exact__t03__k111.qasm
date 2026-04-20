OPENQASM 2.0;
include "qelib1.inc";
qreg q[4];
creg c[3];
// name: qpe_exact_t3_k7
// seed_id: mqt__qpe_exact__t03__k111
// family: quantum_phase_estimation_exact
// oracle_type: exact_bitstring
x q[3];
h q[0];
h q[1];
h q[2];
cu1(21.9911485751285518) q[0],q[3];
cu1(10.9955742875642759) q[1],q[3];
cu1(5.4977871437821380) q[2],q[3];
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
