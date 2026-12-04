"""Budgeted campaign. The solver command receives targets without source messages."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import resource
import secrets
import struct
import subprocess
import sys
from collections import Counter
from pathlib import Path
from time import perf_counter

from exact import (
    Budget, BudgetStop, Contradiction, contract, eliminate, normalize_factor, reconstruct,
    satisfies, simplify,
)


ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "reference"))
from bitnetwork import BitNetwork
from hash_models import evaluate_family, padding
from md5_math import index as md5_index
from r30_md5_model import G, IV, K, MASK, S, pad, phi, reverse_known_suffix, ror
from wordgraph import Graph


def digest_json(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def primitive_rows(kind):
    if kind == 3:
        return [(a, 1 - a) for a in range(2)]
    if kind == 4:
        return [(a, b, c, (a + b + c) & 1, (a + b + c) >> 1)
                for a, b, c in itertools.product(range(2), repeat=3)]
    if kind not in (0, 1, 2):
        raise ValueError(f"unsupported primitive {kind}")
    return [(a, b, (a ^ b, a & b, a | b)[kind]) for a, b in itertools.product(range(2), repeat=2)]


def build_md5(budget):
    graph = Graph(32)
    message = graph.var("m0", (1 << 32) - 1, 0)
    padded_words = struct.unpack("<16I", padding(bytes(4), "md5"))
    words = [message] + [graph.const(v) for v in padded_words[1:]]
    outputs = evaluate_family("md5", graph, [words], 4, 64)
    net = BitNetwork(graph)
    schedule = [i + 1 for i in range(64) if md5_index(i) == 0]
    if schedule != [1, 20, 42, 49] or any(
        graph.native_records[i - 1][2][3] != message.i for i in schedule
    ):
        raise AssertionError("M0 uses must share a single variable word")
    factors = []
    row_count = 0
    for kind, scope in net.constraints:
        variants = primitive_rows(kind)
        budget.spend("factor_construction", 1 + len(variants) * (1 + 2 * len(scope)))
        indices = tuple(i for i, v in enumerate(scope) if v >= 2)
        projected = [
            tuple(row[i] for i in indices)
            for row in variants
            if all(v >= 2 or v == row[i] for i, v in enumerate(scope))
        ]
        factor = normalize_factor(tuple(scope[i] for i in indices), projected)
        if factor.scope or 0 not in factor.rows:
            row_count += len(factor.rows)
            budget.table("factor_construction", len(factor.rows), row_count)
            factors.append(factor)
    if len(net.input_bits) != 32 or len(set(net.input_bits)) != 32:
        raise AssertionError("four-byte MD5 needs exactly 32 shared input bits")
    return graph, net, outputs, factors


def target_fixed(net, outputs, digest):
    masks = net.target_domains(list(zip(outputs, struct.unpack("<4I", digest))))
    if 0 in masks:
        raise Contradiction("target makes a network domain empty")
    return {i: mask >> 1 for i, mask in enumerate(masks) if mask in (1, 2)}


def describe(factors):
    variables = set(itertools.chain.from_iterable(f.scope for f in factors))
    return {
        "factors": len(factors),
        "variables": len(variables),
        "support_rows": sum(len(f.rows) for f in factors),
        "maximum_scope_bits": max((len(f.scope) for f in factors), default=0),
        "scope_width_histogram": dict(sorted(Counter(len(f.scope) for f in factors).items())),
    }


def r30_suffix(target):
    words = struct.unpack("<16I", pad(bytes(4)))
    a, b, c, d = ((value - iv) & MASK for value, iv in zip(struct.unpack("<4I", target), IV))
    q = {61: a, 64: b, 63: c, 62: d}
    for i in range(64, 49, -1):
        t = i - 1
        if G[t] == 0:
            raise AssertionError("unknown message word in the R30 common suffix")
        q[i - 4] = (ror(q[i] - q[i - 1], S[t]) - phi(t, q[i - 1], q[i - 2], q[i - 3])
                    - words[G[t]] - K[t]) & MASK
    check = reverse_known_suffix(target, 4)
    if q[46] != check["q46"] or q[61] != check["q61"]:
        raise AssertionError("independent R30 suffix markers disagree")
    return q


def propagated_fixed(fixed, aliases):
    result = dict(fixed)
    for batch in reversed(aliases):
        for variable, (root, parity) in batch.items():
            if root in result:
                result[variable] = result[root] ^ parity
    return result


def suffix_comparison(graph, net, target, known):
    markers = r30_suffix(target)
    q_bits = set()
    words = []
    for step, value in sorted(markers.items()):
        actual_bits = net.words[graph.native_records[step - 1][2][5]]
        q_bits.update(actual_bits)
        known_columns = [(i, known[v]) for i, v in enumerate(actual_bits) if v in known]
        for i, bit in known_columns:
            if bit != ((value >> i) & 1):
                raise AssertionError("fixed network bit disagrees with R30 exact suffix")
        words.append({"step": step, "known_bits": len(known_columns)})
    return {
        "r30_prepared_q_words": len(markers),
        "r30_suffix_steps_reversed": 15,
        "known_word_bits": sum(word["known_bits"] for word in words),
        "total_word_bits": 32 * len(words),
        "known_bits_by_step": words,
        "fixed_outside_suffix_words_excluding_constant_nodes": len(set(known) - q_bits - {0, 1}),
        "comparison": "Q46 through Q64 word bits only; other fixed bits include intermediate carries and gates.",
    }


def budget_from_protocol(protocol):
    limits = protocol["pilot"]["limits"]
    return Budget(
        max_rows=limits["max_rows_per_relation"],
        max_ops=limits["max_charged_work_units"],
        time_seconds=limits["internal_seconds_per_configuration"],
        max_resident_rows=limits["max_accounted_resident_support_entries"],
    )


def solve(target, protocol, order="min_degree", initial_boundary="full", witness_storage="table"):
    budget = budget_from_protocol(protocol)
    result = {
        "target": target.hex(), "order": order, "initial_boundary": initial_boundary,
        "witness_storage": witness_storage,
        "status": "UNKNOWN", "outcome": "UNKNOWN",
        "reconstructed_message": None, "hashlib_verified": False,
        "source_messages_provided_to_solver": 0, "phase_wall_seconds": {},
    }
    phases = result["phase_wall_seconds"]
    phase_start = perf_counter()
    try:
        graph, net, outputs, factors = build_md5(budget)
        fixed = target_fixed(net, outputs, target)
        if initial_boundary == "r30_q46_q49":
            boundary = [(graph.native_records[step - 1][2][5], value)
                        for step, value in r30_suffix(target).items() if step <= 49]
            for word, value in boundary:
                for bit, v in enumerate(net.words[word]):
                    state = (value >> bit) & 1
                    if v in fixed and fixed[v] != state:
                        raise Contradiction("R30 exact frontier makes a network domain empty")
                    fixed[v] = state
        elif initial_boundary != "full":
            raise ValueError(initial_boundary)
        result["original"] = describe(factors)
        result["original"].update({
            "input_bits": len(net.input_bits), "constant_node_bits": 2,
            "target_or_boundary_bits_fixed": len(fixed) - 2,
            "scope_variables_after_fixed_columns_only": len(
                set(itertools.chain.from_iterable(f.scope for f in factors)) - set(fixed)
            ),
        })
        phases["build"] = perf_counter() - phase_start
        phase_start = perf_counter()
        reduced, assigned, aliases = simplify(factors, fixed, budget)
        known = propagated_fixed(assigned, aliases)
        result["simplified"] = describe(reduced)
        result["simplified"].update({
            "fixed_network_bits_excluding_constant_nodes": len(known) - 2,
            "new_fixed_network_bits_after_initial_domains": len(set(known) - set(fixed)),
            "fixed_input_bits": len(set(known).intersection(net.input_bits)),
            "aliased_input_variables": len(set(net.input_bits).intersection(v for batch in aliases for v in batch)),
        })
        # Full original factors are kept only if a complete result needs validation.
        # During core search retain them in the resident support accounting below.
        phases["simplify"] = perf_counter() - phase_start
        phase_start = perf_counter()
        result["r30_suffix_comparison"] = suffix_comparison(graph, net, target, known)
        phases["r30_comparison"] = perf_counter() - phase_start
        phase_start = perf_counter()
        trace = contract(reduced, budget, order, retained_factors=factors,
                         compress_witnesses=witness_storage == "affine")
        phases["contraction"] = perf_counter() - phase_start
        phase_start = perf_counter()
        budget.spend("reconstruction", len(net.dom) + sum(1 + len(c.scope) for c in trace))
        assignment = reconstruct(trace, assigned, aliases, range(len(net.dom)))
        if any(assignment[v] != value for v, value in fixed.items()):
            raise AssertionError("reconstruction violates a target domain")
        if any(not satisfies(factor, assignment) for factor in factors):
            raise AssertionError("reconstruction violates an original factor")
        message = sum(assignment[v] << i for i, v in enumerate(net.input_bits)).to_bytes(4, "little")
        budget.spend("verification", sum(1 + len(f.scope) for f in factors))
        if hashlib.md5(message).digest() != target:
            raise AssertionError("complete MD5 verification failed")
        result.update(status="COMPLETE", outcome="SAT", reconstructed_message=message.hex(), hashlib_verified=True)
        phases["reconstruction_and_verification"] = perf_counter() - phase_start
    except BudgetStop as stop:
        result["status"] = stop.status
        result["stopped"] = {"phase": stop.phase, **stop.detail, "bucket": budget.active_bucket}
        phases["incomplete_phase"] = perf_counter() - phase_start
    except Contradiction as error:
        result["status"] = "EXACT_CONTRADICTION"
        result["outcome"] = "UNSAT"
        result["contradiction"] = str(error)
    result["charged_counters"] = dict(budget.metrics)
    result["elapsed_seconds"] = perf_counter() - budget.start
    result["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return result


def run_control(protocol):
    budget = budget_from_protocol(protocol)
    scopes = [tuple(range(5)), (0, 5, 6, 7, 8)]
    f1 = normalize_factor(scopes[0], ((f, a, b, c, d)
                                     for f, a, b, c, d in itertools.product(range(2), repeat=5)
                                     if f == ((a & b) ^ c ^ d)))
    f2 = normalize_factor(scopes[1], ((f, a, b, c, d)
                                     for f, a, b, c, d in itertools.product(range(2), repeat=5)
                                     if f == ((a | b) ^ c ^ d)))
    originals = (f1, f2)
    reduced, choice = eliminate(originals, 0, budget)
    size = 0
    full_truth = []
    for values in itertools.product(range(2), repeat=8):
        assignment = dict(enumerate(values, 1))
        roots = []
        for z in (0, 1):
            assignment[0] = z
            expected = (z == ((values[0] & values[1]) ^ values[2] ^ values[3])
                        and z == ((values[4] | values[5]) ^ values[6] ^ values[7]))
            assert all(satisfies(f, assignment) for f in originals) == expected
            if expected:
                roots.append(z)
                full_truth.append(tuple(assignment[i] for i in range(9)))
        assert all(satisfies(f, assignment) for f in reduced) == bool(roots)
        if roots:
            assert reconstruct([choice], seed=assignment)[0] in roots
            size += 1
    more = contract(reduced, budget)
    solution = reconstruct([choice, *more], variables=range(9))
    assert tuple(solution[i] for i in range(9)) in full_truth

    same = normalize_factor((0, 1), (0, 3))
    contradict = normalize_factor((0, 1), (1, 2))
    try:
        eliminate((same, contradict), 0, budget)
    except Contradiction:
        contradiction = "EXACT_CONTRADICTION"
    else:
        raise AssertionError("empty join was not detected")
    limited = Budget(max_rows=31)
    try:
        eliminate(originals, 0, limited)
    except BudgetStop as stop:
        assert stop.status == "STOP_SIZE"
        assert limited.active_bucket["stages"][0]["exact_matching_pairs"] == 128
        assert limited.metrics["join_emitted_rows"] == 0
    else:
        raise AssertionError("row budget did not stop the control join")

    graph, net, outputs, factors = build_md5(budget)
    memberships = 0
    for value in (0, 1, 0x12345678):
        bits = net.evaluate({"m0": value})
        words = graph.evaluate({"m0": value})
        digest = b"".join(words[o.i].to_bytes(4, "little") for o in outputs)
        assert digest == hashlib.md5(value.to_bytes(4, "little")).digest()
        for factor in factors:
            assert satisfies(factor, bits)
            memberships += 1
        assert all(bits[v] == bit for v, bit in target_fixed(net, outputs, digest).items())
    return {
        "status": "PASS", "full_valuations_compared": 512, "frontier_valuations_compared": 256,
        "exact_frontier_support_rows": size, "initial_joint_scope_bits": 9,
        "matching_pairs_first_join": 128, "reconstructed_valuation": solution,
        "exact_negative_control": contradiction, "budget_negative_control": "STOP_SIZE",
        "budget_negative_exact_pairs": limited.active_bucket["stages"][0]["exact_matching_pairs"],
        "budget_negative_materialized_rows": limited.metrics["join_emitted_rows"],
        "hashlib_wiring_checks": 3, "factor_memberships_checked": memberships,
        "elapsed_seconds": perf_counter() - budget.start,
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "counters": dict(budget.metrics),
    }


def start_worker(target, protocol_path, args=()):
    protocol = json.loads(protocol_path.read_text())
    hard_seconds = protocol["pilot"]["limits"]["hard_subprocess_seconds_per_configuration"]
    start = perf_counter()
    try:
        child = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).resolve()), "solve", target,
             "--protocol", str(protocol_path.resolve()), *args],
            cwd=ROOT, capture_output=True, text=True, timeout=hard_seconds, check=False,
        )
    except subprocess.TimeoutExpired:
        return {
            "target": target, "status": "HARD_STOP_TIME", "outcome": "UNKNOWN",
            "wall_seconds_including_subprocess": perf_counter() - start,
        }
    elapsed = perf_counter() - start
    if child.returncode:
        raise RuntimeError(f"worker rc={child.returncode}: {child.stderr}")
    result = json.loads(child.stdout)
    result["wall_seconds_including_subprocess"] = elapsed
    return result


def run_pilot(protocol, protocol_path):
    public_path = ROOT / "receipts/PILOT_TARGETS.json"
    private_path = ROOT / "private_control/PILOT_SOURCES.json"
    public_path.parent.mkdir(parents=True, exist_ok=True)
    private_path.parent.mkdir(parents=True, exist_ok=True)
    if public_path.exists() or private_path.exists():
        raise FileExistsError("existing pilot campaign is preserved; replay the individual target command")
    write_json(ROOT / "receipts/POSITIVE_CONTROL.json", run_control(protocol))
    sources = {}
    for i in range(protocol["pilot"]["fresh_targets"]):
        message = secrets.token_bytes(4)
        while hashlib.md5(message).hexdigest() in sources:
            message = secrets.token_bytes(4)
        sources[hashlib.md5(message).hexdigest()] = message.hex()
    private_path.touch(mode=0o600, exist_ok=False)
    write_json(private_path, sources)
    public = {
        "protocol_sha256": digest_json(protocol_path),
        "source_file_sha256": digest_json(private_path),
        "cases": [{"case": f"pilot-{i}", "target": t} for i, t in enumerate(sources, 1)],
    }
    write_json(public_path, public)
    del sources
    receipts = []
    for case in public["cases"]:
        receipt = start_worker(case["target"], protocol_path)
        receipt["case"] = case["case"]
        receipt["protocol_sha256"] = public["protocol_sha256"]
        write_json(ROOT / "receipts" / (case["case"] + ".json"), receipt)
        if receipt["outcome"] == "UNSAT":
            raise AssertionError("a generated target cannot be UNSAT")
        receipts.append({
            "case": case["case"], "target": case["target"], "status": receipt["status"],
            "outcome": receipt["outcome"], "elapsed_seconds": receipt["wall_seconds_including_subprocess"],
        })
    write_json(ROOT / "receipts/PILOT_SUMMARY.json", receipts)
    return receipts


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("command", choices=("control", "pilot", "solve"))
    cli.add_argument("target", nargs="?")
    cli.add_argument("--protocol", type=Path, default=ROOT / "PROTOCOL.json")
    cli.add_argument("--order", choices=("min_degree", "creation", "reverse"), default="min_degree")
    cli.add_argument("--initial-boundary", choices=("full", "r30_q46_q49"), default="full")
    cli.add_argument("--witness-storage", choices=("table", "affine"), default="table")
    args = cli.parse_args()
    protocol = json.loads(args.protocol.read_text())
    if args.command == "solve":
        if args.target is None or len(args.target) != 32:
            cli.error("solve requires a 128-bit hexadecimal target")
        cap = protocol["pilot"]["limits"]["address_space_bytes_per_configuration"]
        resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
        result = solve(bytes.fromhex(args.target), protocol, args.order, args.initial_boundary,
                       args.witness_storage)
    elif args.command == "control":
        result = run_control(protocol)
    else:
        result = run_pilot(protocol, args.protocol)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
