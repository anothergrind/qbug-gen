OPENQASM 2.0;
include "qelib1.inc";
qreg q[7];
creg c[7];
// name: graphstate_mirror_cycle_n7_x0000000
// seed_id: mqt__graphstate_mirror__cycle__n07__x0000000
// family: graphstate_mirror
// oracle_type: mirror_identity_exact_bitstring
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
h q[5];
h q[6];
cz q[0],q[1];
cz q[1],q[2];
cz q[2],q[3];
cz q[3],q[4];
cz q[4],q[5];
cz q[5],q[6];
cz q[6],q[0];
cz q[6],q[0];
cz q[5],q[6];
cz q[4],q[5];
cz q[3],q[4];
cz q[2],q[3];
cz q[1],q[2];
cz q[0],q[1];
h q[0];
h q[1];
h q[2];
h q[3];
h q[4];
h q[5];
h q[6];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
measure q[4] -> c[4];
measure q[5] -> c[5];
measure q[6] -> c[6];
