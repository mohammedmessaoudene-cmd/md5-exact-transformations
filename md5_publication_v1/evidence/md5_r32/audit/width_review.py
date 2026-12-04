"""Check the scope-probe bookkeeping and a known target's factor membership.

No supports are contracted and no preimage search is performed here.
"""
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROBE = HERE.parent / 'history/width_probe'
model_path = PROBE / 'R25/src/model.py'
spec = importlib.util.spec_from_file_location('r32_width_audit_model', model_path)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def main():
    protocol = json.loads((PROBE / 'PROTOCOL.json').read_text())
    summary = json.loads((PROBE / 'SUMMARY.json').read_text())
    cap, budget = protocol['frontier_cap'], protocol['cumulative_dense_joint_assignment_cap']
    checked = []
    initial_records = {}
    for declared in summary['runs']:
        run = json.loads((PROBE / (declared['order'] + '_order.json')).read_text())
        assert declared == {k: v for k, v in run.items() if k != 'records'}
        records = run['records']
        initial_records[run['order']] = records
        assert len(records) == run['eliminated_before_stop']
        assert len(records) + run['remaining_variables'] == run['initial_variables']
        running = 0
        for rec in records:
            assert rec['joint_states'] == 1 << (rec['frontier_bits'] + 1)
            assert rec['frontier_bits'] <= cap
            running += rec['joint_states']
            assert running <= budget
        assert running == run['sum_dense_joint_assignments']
        assert max(r['frontier_bits'] for r in records) == run['max_completed_frontier_bits']
        stop = run['stopped_bucket']
        assert stop['joint_bits'] == stop['frontier_bits'] + 1
        assert stop['joint_states'] == 1 << stop['joint_bits']
        if run['status'] == 'STOP_FRONTIER':
            assert stop['frontier_bits'] > cap
        elif run['status'] == 'STOP_DENSE_STATE_BUDGET':
            assert stop['frontier_bits'] <= cap and running + stop['joint_states'] > budget
        else:
            raise AssertionError(run['status'])
        checked.append({'order': run['order'], 'simulated_pivots': len(records),
                        'dense_assignments_count': running,
                        'next_dense_assignments': stop['joint_states'], 'status': run['status']})

    # A disclosed old witness is used only as a correctness control, never an
    # input to the scope-order probe and never a new inversion result.
    message = bytes.fromhex('9b924c84')
    target = bytes.fromhex(summary['target'])
    assert hashlib.md5(message).digest() == target
    graph, outs, inputs = model.build_graph(4, 'bytes', 64)
    net = model.BitNetwork(graph)
    values = model.values_for(message, inputs)
    actual = graph.evaluate(values)
    assert b''.join(actual[o.i].to_bytes(4, 'little') for o in outs) == target
    bits = net.evaluate(values)
    factors = model.canonical_factors(net)
    for scope, rows in factors:
        assert tuple(bits[v] for v in scope) in rows
    domains = net.target_domains([(o, int.from_bytes(target[4*i:4*i+4], 'little')) for i, o in enumerate(outs)])
    fixed = {i for i, domain in enumerate(domains) if domain in (1, 2)}
    assert all(domains[v] == 1 << bits[v] for v in fixed)
    assert len(net.input_bits) == 32 and len(fixed) == 130
    assert len(factors) == summary['original_factors']
    extension = PROBE.parent / 'width_probe_extension'
    ext_protocol = json.loads((extension / 'PROTOCOL.json').read_text())
    ext_summary = json.loads((extension / 'SUMMARY.json').read_text())
    assert ext_protocol['extensions_authorized'] == 1
    assert ext_protocol['frontier_cap'] == 64 and ext_protocol['per_order_seconds'] == 5
    assert ext_protocol['cumulative_dense_joint_assignment_cap'] == 1 << 256
    assert ext_protocol['initial_receipt_sha256'] == hashlib.sha256((PROBE / 'SUMMARY.json').read_bytes()).hexdigest()
    assert ext_protocol['initial_probe_source_sha256'] == hashlib.sha256((PROBE / 'scope_probe.py').read_bytes()).hexdigest()
    for name, expected in json.loads((extension / 'MANIFEST.json').read_text()).items():
        assert hashlib.sha256((extension / name).read_bytes()).hexdigest() == expected
    scopes = [sorted(set(scope) - fixed) for scope, _ in factors if set(scope) - fixed]
    assert scopes == json.loads((extension / 'SCOPES.json').read_text())
    assert hashlib.sha256(json.dumps(scopes, separators=(',', ':')).encode()).hexdigest() == ext_summary['scopes_sha256']
    extension_checked = []
    for declared in ext_summary['runs']:
        run = json.loads((extension / (declared['order'] + '_order.json')).read_text())
        assert declared == {k: v for k, v in run.items() if k != 'records'}
        records = run['records']
        original = initial_records[run['order']]
        assert records[:len(original)] == original
        assert len(records) == run['eliminated_before_stop']
        assert len(records) + run['remaining_variables'] == run['initial_variables']
        assert all(r['joint_states'] == 1 << (r['frontier_bits'] + 1) for r in records)
        assert all(r['frontier_bits'] <= 64 for r in records)
        assert sum(r['joint_states'] for r in records) == run['sum_dense_joint_assignments'] < 1 << 256
        assert max(r['frontier_bits'] for r in records) == run['max_completed_frontier_bits']
        stop = run['stopped_bucket']
        assert run['status'] == 'STOP_FRONTIER' and stop['frontier_bits'] > 64
        assert stop['joint_bits'] == stop['frontier_bits'] + 1
        assert stop['joint_states'] == 1 << stop['joint_bits']
        extension_checked.append({'order': run['order'], 'simulated_pivots': len(records),
                                  'next_frontier_bits': stop['frontier_bits'],
                                  'next_dense_joint_bits': stop['joint_bits'],
                                  'initial_prefix_reproduced': True})
    out = {
        'status': 'PASS', 'checked_orders': checked,
        'single_scope_extension_checked': extension_checked,
        'old_target_factor_membership_checks': len(factors),
        'old_target_fixed_assignments_checked': len(fixed),
        'known_R30_witness_replayed_only': True,
        'scope_limits': [
            'Simulated pivots do not count actual support contractions or input candidates eliminated.',
            'The frontier and cumulative-assignment thresholds are implementation budgets.',
            'The observed heuristic widths are not lower bounds on optimum treewidth.',
            'Dense assignment counts omit factor multiplicities and are not CPU measurements.',
            'Target bit values do not influence this scope-only fill simulation after the fixed variables are removed.',
            'Sparse supports, additional propagation, different factorizations and other orders remain outside the conclusion.',
            'The extension observes growth above 64 frontier bits for these orders only; its huge assignment counts were never enumerated.',
        ],
        'new_preimage_searches': 0, 'general_success': False,
        'sha256': {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in [PROBE / 'SUMMARY.json', PROBE / 'scope_probe.py', model_path,
                             extension / 'SUMMARY.json', extension / 'extend_scopes.py',
                             HERE.parent / 'NEXT_CRITICAL_EXPERIMENT.txt']},
    }
    (HERE / 'WIDTH_REVIEW.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
