#!/usr/bin/env python3
import argparse
import csv
import json
import math
import cmath
import os
import re
from pathlib import Path

import numpy as np

TARGET_FAMILY = "deutsch_jozsa_affine"

# ---------- lightweight simulator ----------

X = np.array([[0, 1], [1, 0]], dtype=complex)
H = (1 / math.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
S = np.array([[1, 0], [0, 1j]], dtype=complex)
SDG = np.array([[1, 0], [0, -1j]], dtype=complex)
T = np.array([[1, 0], [0, cmath.exp(1j * math.pi / 4)]], dtype=complex)
TDG = np.array([[1, 0], [0, cmath.exp(-1j * math.pi / 4)]], dtype=complex)

def RX(theta):
    return np.array(
        [[math.cos(theta / 2), -1j * math.sin(theta / 2)],
         [-1j * math.sin(theta / 2), math.cos(theta / 2)]],
        dtype=complex,
    )

def RY(theta):
    return np.array(
        [[math.cos(theta / 2), -math.sin(theta / 2)],
         [math.sin(theta / 2), math.cos(theta / 2)]],
        dtype=complex,
    )

def RZ(theta):
    return np.array(
        [[cmath.exp(-1j * theta / 2), 0],
         [0, cmath.exp(1j * theta / 2)]],
        dtype=complex,
    )

def U1(theta):
    return np.array([[1, 0], [0, cmath.exp(1j * theta)]], dtype=complex)

def apply_single(state, U, q, n):
    state = state.reshape([2] * n)
    axes = list(range(n))
    axes[0], axes[q] = axes[q], axes[0]
    tmp = np.transpose(state, axes).reshape(2, -1)
    tmp = U @ tmp
    tmp = tmp.reshape([2] + [2] * (n - 1))
    inv = np.argsort(axes)
    return np.transpose(tmp, inv).reshape(-1)

def apply_two(state, U4, q1, q2, n):
    state = state.reshape([2] * n)
    axes = [q1, q2] + [i for i in range(n) if i not in {q1, q2}]
    tmp = np.transpose(state, axes).reshape(4, -1)
    tmp = U4 @ tmp
    tmp = tmp.reshape([2, 2] + [2] * (n - 2))
    inv = np.argsort(axes)
    return np.transpose(tmp, inv).reshape(-1)

def apply_cx(state, c, t, n):
    U = np.array(
        [[1, 0, 0, 0],
         [0, 1, 0, 0],
         [0, 0, 0, 1],
         [0, 0, 1, 0]],
        dtype=complex,
    )
    return apply_two(state, U, c, t, n)

def apply_cz(state, a, b, n):
    return apply_two(state, np.diag([1, 1, 1, -1]).astype(complex), a, b, n)

def apply_swap(state, a, b, n):
    U = np.array(
        [[1, 0, 0, 0],
         [0, 0, 1, 0],
         [0, 1, 0, 0],
         [0, 0, 0, 1]],
        dtype=complex,
    )
    return apply_two(state, U, a, b, n)

def apply_cu1(state, theta, c, t, n):
    return apply_two(state, np.diag([1, 1, 1, cmath.exp(1j * theta)]).astype(complex), c, t, n)

def apply_ccx(state, a, b, c, n):
    state = state.reshape([2] * n)
    axes = [a, b, c] + [i for i in range(n) if i not in {a, b, c}]
    tmp = np.transpose(state, axes).reshape(8, -1)
    U = np.eye(8, dtype=complex)
    U[6, 6] = 0
    U[7, 7] = 0
    U[6, 7] = 1
    U[7, 6] = 1
    tmp = U @ tmp
    tmp = tmp.reshape([2, 2, 2] + [2] * (n - 3))
    inv = np.argsort(axes)
    return np.transpose(tmp, inv).reshape(-1)

def simulate(n_qubits, ops):
    state = np.zeros(2 ** n_qubits, dtype=complex)
    state[0] = 1
    for op in ops:
        name = op[0]
        if name == "x":
            state = apply_single(state, X, op[1], n_qubits)
        elif name == "h":
            state = apply_single(state, H, op[1], n_qubits)
        elif name == "z":
            state = apply_single(state, Z, op[1], n_qubits)
        elif name == "s":
            state = apply_single(state, S, op[1], n_qubits)
        elif name == "sdg":
            state = apply_single(state, SDG, op[1], n_qubits)
        elif name == "t":
            state = apply_single(state, T, op[1], n_qubits)
        elif name == "tdg":
            state = apply_single(state, TDG, op[1], n_qubits)
        elif name == "rx":
            state = apply_single(state, RX(op[1]), op[2], n_qubits)
        elif name == "ry":
            state = apply_single(state, RY(op[1]), op[2], n_qubits)
        elif name == "rz":
            state = apply_single(state, RZ(op[1]), op[2], n_qubits)
        elif name == "u1":
            state = apply_single(state, U1(op[1]), op[2], n_qubits)
        elif name == "cx":
            state = apply_cx(state, op[1], op[2], n_qubits)
        elif name == "cz":
            state = apply_cz(state, op[1], op[2], n_qubits)
        elif name == "swap":
            state = apply_swap(state, op[1], op[2], n_qubits)
        elif name == "cu1":
            state = apply_cu1(state, op[1], op[2], op[3], n_qubits)
        elif name == "ccx":
            state = apply_ccx(state, op[1], op[2], op[3], n_qubits)
        elif name == "barrier":
            continue
        else:
            raise ValueError(f"Unsupported op: {name}")
    return state

def probs_for_measured_qubits(state, measured_qubits, n):
    probs = {}
    for idx, amp in enumerate(state):
        bits = format(idx, f"0{n}b")  # q[0]..q[n-1]
        out = "".join(bits[q] for q in measured_qubits)
        probs[out] = probs.get(out, 0.0) + abs(amp) ** 2
    return probs

# ---------- minimal parser for the pack's QASM subset ----------

RE_QREG = re.compile(r"qreg\s+q\[(\d+)\];")
RE_CREG = re.compile(r"creg\s+c\[(\d+)\];")
RE_1Q = re.compile(r"(x|h|z|s|sdg|t|tdg)\s+q\[(\d+)\];")
RE_ROT = re.compile(r"(rx|ry|rz|u1)\(([^)]+)\)\s+q\[(\d+)\];")
RE_2Q = re.compile(r"(cx|cz|swap)\s+q\[(\d+)\],q\[(\d+)\];")
RE_CU1 = re.compile(r"cu1\(([^)]+)\)\s+q\[(\d+)\],q\[(\d+)\];")
RE_CCX = re.compile(r"ccx\s+q\[(\d+)\],q\[(\d+)\],q\[(\d+)\];")
RE_MEASURE = re.compile(r"measure\s+q\[(\d+)\]\s+->\s+c\[(\d+)\];")
RE_BARRIER_ALL = re.compile(r"barrier\s+q;")
RE_BARRIER_SOME = re.compile(r"barrier\s+(.+);")

def parse_qasm_pack_subset(path):
    n_qubits = None
    n_clbits = 0
    ops = []
    measures = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("//"):
                continue
            if line in {"OPENQASM 2.0;", 'include "qelib1.inc";'}:
                continue
            m = RE_QREG.fullmatch(line)
            if m:
                n_qubits = int(m.group(1))
                continue
            m = RE_CREG.fullmatch(line)
            if m:
                n_clbits = int(m.group(1))
                continue
            m = RE_1Q.fullmatch(line)
            if m:
                ops.append((m.group(1), int(m.group(2))))
                continue
            m = RE_ROT.fullmatch(line)
            if m:
                ops.append((m.group(1), float(m.group(2)), int(m.group(3))))
                continue
            m = RE_2Q.fullmatch(line)
            if m:
                ops.append((m.group(1), int(m.group(2)), int(m.group(3))))
                continue
            m = RE_CU1.fullmatch(line)
            if m:
                ops.append(("cu1", float(m.group(1)), int(m.group(2)), int(m.group(3))))
                continue
            m = RE_CCX.fullmatch(line)
            if m:
                ops.append(("ccx", int(m.group(1)), int(m.group(2)), int(m.group(3))))
                continue
            m = RE_MEASURE.fullmatch(line)
            if m:
                measures.append((int(m.group(1)), int(m.group(2))))
                continue
            if RE_BARRIER_ALL.fullmatch(line):
                ops.append(("barrier",))
                continue
            m = RE_BARRIER_SOME.fullmatch(line)
            if m:
                qs = []
                for part in m.group(1).split(","):
                    qs.append(int(re.match(r"q\[(\d+)\]", part.strip()).group(1)))
                ops.append(("barrier", *qs))
                continue
            raise ValueError(f"Cannot parse line in {path}: {line}")
    if n_qubits is None:
        raise ValueError(f"No qreg found in {path}")
    return n_qubits, n_clbits, ops, measures

# ---------- verification ----------

def verify_one(root: Path, row: dict):
    meta_path = root / row["metadata_path"]
    qasm_path = root / row["qasm_path"]
    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)
    n_qubits, n_clbits, ops, measures = parse_qasm_pack_subset(qasm_path)
    state = simulate(n_qubits, ops)

    if meta["oracle_type"] in {"exact_bitstring", "mirror_identity_exact_bitstring"}:
        measured = meta["measured_qubits"]
        probs = probs_for_measured_qubits(state, measured, n_qubits)
        expected = meta["expected_bitstring"]
        top_outcome, top_prob = max(probs.items(), key=lambda kv: kv[1])
        return {
            "seed_id": meta["seed_id"],
            "pass": top_outcome == expected and probs.get(expected, 0.0) > 0.999,
            "top_outcome": top_outcome,
            "top_probability": float(top_prob),
            "expected": expected,
        }
    elif meta["oracle_type"] == "marked_state_high_probability":
        measured = meta["measured_qubits"]
        probs = probs_for_measured_qubits(state, measured, n_qubits)
        expected = meta["expected_top_bitstring"]
        top_outcome, top_prob = max(probs.items(), key=lambda kv: kv[1])
        return {
            "seed_id": meta["seed_id"],
            "pass": top_outcome == expected and probs.get(expected, 0.0) >= 0.90,
            "top_outcome": top_outcome,
            "top_probability": float(top_prob),
            "expected": expected,
        }
    else:
        raise ValueError(f"Unsupported oracle type: {meta['oracle_type']}")

def main():
    parser = argparse.ArgumentParser(description="Verify the circuit-only quantum seed pack.")
    parser.add_argument("--manifest", default="manifest.csv", help="Path to manifest.csv")
    parser.add_argument("--seed-id", default=None, help="Optional seed_id to verify only one seed")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).resolve()
    root = manifest_path.parent

    results = []
    with open(manifest_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["family"] != TARGET_FAMILY:
                continue
            if args.seed_id and row["seed_id"] != args.seed_id:
                continue
            results.append(verify_one(root, row))

    passed = sum(1 for r in results if r["pass"])
    total = len(results)
    print(f"Verified {passed}/{total} seeds successfully.")
    if total == 0:
        print("No seeds matched.")
        return

    failed = [r for r in results if not r["pass"]]
    if failed:
        print("\nFailures:")
        for r in failed[:20]:
            print(f"- {r['seed_id']}: expected={r['expected']} top={r['top_outcome']} p={r['top_probability']:.6f}")
    else:
        print("All checked seeds passed.")

if __name__ == "__main__":
    main()
