"""Single preregistered diagnostic extension; no support tables or solver.

Uses the initial probe's unchanged scope elimination function and same graph.
The wider caps distinguish a small budget stop from observed frontier growth.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parent / 'width_probe'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    source = PREVIOUS / 'scope_probe.py'
    initial_receipt = PREVIOUS / 'SUMMARY.json'
    original_hash = sha(initial_receipt)
    protocol = {
        'purpose_declared_before_run': 'Distinguish the initial small 2^22 dense-assignment budget stop from observed frontier growth under the same three orders.',
        'extensions_authorized': 1,
        'orders': ['creation', 'reverse', 'min_degree'],
        'frontier_cap': 64,
        'cumulative_dense_joint_assignment_cap': 1 << 256,
        'per_order_seconds': 5,
        'scope_only': True,
        'large_support_tables_allocated': False,
        'target_digest': '70f63b2fcbb454c2c87bcf42e6f15f4f',
        'target_is_historical': True,
        'same_md5_graph': 'R25 exact 64-step standard MD5, four bytes little-endian, 32 unknown input bits, 128 fixed output bits.',
        'initial_probe_source_sha256': sha(source),
        'initial_receipt_sha256': original_hash,
        'extension_source_sha256': sha(Path(__file__)),
        'memory_design': 'Only adjacency sets, heap entries, and pivot records. Before elimination any pivot with more than 64 neighbors is stopped. No dense factor table is materialized.',
        'interpretation': 'Results describe only executed prefixes of these orders. No optimality, treewidth lower bound, sparse-support cost or preimage claim.',
    }
    (HERE / 'PROTOCOL.json').write_text(json.dumps(protocol, indent=2) + '\n')
    started = time.perf_counter()
    spec = importlib.util.spec_from_file_location('initial_scope_probe', source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    graph, outs, inputs = module.build_graph(4, 'bytes', 64)
    network = module.BitNetwork(graph)
    factors = module.canonical_factors(network)
    target = bytes.fromhex(protocol['target_digest'])
    domains = network.target_domains([(out, int.from_bytes(target[4*i:4*i+4], 'little'))
                                      for i, out in enumerate(outs)])
    fixed = {v for v, d in enumerate(domains) if d in (1, 2)}
    scopes = [{v for v in scope if v not in fixed} for scope, _ in factors]
    scopes = [scope for scope in scopes if scope]
    sorted_scopes = [sorted(scope) for scope in scopes]
    scope_bytes = json.dumps(sorted_scopes, separators=(',', ':')).encode()
    (HERE / 'SCOPES.json').write_bytes(scope_bytes + b'\n')
    runs = []
    for order in protocol['orders']:
        result = module.eliminate_scopes(
            scopes, order, frontier_cap=64, state_cap=1 << 256, seconds=5)
        previous = json.loads((PREVIOUS / (order + '_order.json')).read_text())
        count = len(previous['records'])
        prefix_equal = result['records'][:count] == previous['records']
        assert prefix_equal, (order, 'Initial prefix changed')
        result['initial_prefix_length_verified'] = count
        result['initial_prefix_identical'] = prefix_equal
        result['max_process_rss_kib_after_order'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (HERE / (order + '_order.json')).write_text(json.dumps(result, indent=2) + '\n')
        runs.append({k: v for k, v in result.items() if k != 'records'})
    assert sha(initial_receipt) == original_hash
    assert sha(source) == protocol['initial_probe_source_sha256']
    summary = {
        'status': 'SINGLE_SCOPE_EXTENSION_COMPLETED',
        'original_factors': len(factors),
        'fixed_variables': len(fixed),
        'unknown_input_bits': len(network.input_bits),
        'scopes_sha256': hashlib.sha256(scope_bytes).hexdigest(),
        'initial_source_and_receipt_unchanged': True,
        'runs': runs,
        'elapsed_seconds_total': time.perf_counter() - started,
        'max_process_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'dense_assignment_counts_are_predictions_only': True,
        'joined_support_tables_built': 0,
        'solver_calls': 0,
        'preimages_searched': 0,
        'limitations': [
            'An observed frontier belongs to a prefix of one specified order, not to all orders.',
            'No lower bound on optimal treewidth is established.',
            'The simulated scopes are conservative; value-based simplification and sparse supports are not evaluated.',
            'After removing fixed variable positions, this graph does not use the values of digest bits.',
            'Dense assignment counts omit factor-count multipliers and are not measured hash evaluations or elapsed contraction cost.',
            'The 64-bit frontier cap and five-second limit stop this diagnostic only; no further extension is authorized here.',
        ],
    }
    (HERE / 'SUMMARY.json').write_text(json.dumps(summary, indent=2) + '\n')
    manifest = {p.name: sha(p) for p in HERE.iterdir() if p.is_file() and p.name != 'MANIFEST.json'}
    (HERE / 'MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
