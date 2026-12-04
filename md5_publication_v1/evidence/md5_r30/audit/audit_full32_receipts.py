"""Audit full-domain scan receipts without repeating any expensive scan."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / 'results'


def read(name):
    return json.loads((R / name).read_text())


def main():
    summary = read('full32_summary.json')
    records = read('full32_results.json')
    public = read('full32_target.json')
    policy = read('frozen_policy.json')
    source = json.loads((ROOT / 'private_control' / 'full32_source.json').read_text())
    assert summary['completed'] and summary['domain_size'] == 2**32
    assert len(records) == 2 and [r['cut'] for r in records] == [policy['selected_cut'], 61]
    assert public['generation_unix_time'] >= policy['frozen_unix_time']
    assert 'x' not in public
    assert public['target_hex'] == summary['target_hex'] == source['target_hex']
    assert hashlib.md5(source['x'].to_bytes(4, 'little')).hexdigest() == public['target_hex']
    assert public['target_hex'] not in {t['target_hex'] for t in read('confirmation_targets.json') + read('pilot_targets.json')}
    verified = []
    for record in records:
        parts = sorted(record['parts'], key=lambda r: r['begin'])
        assert len(parts) == record['shards'] == 16
        next_begin = 0
        checksums = 0
        for part in parts:
            assert part['begin'] == next_begin
            assert part['end'] > part['begin']
            next_begin = part['end']
            assert part['end'] - part['begin'] == part['visited']
            assert part['stop_at_first'] is False
            assert part['target_hex'] == public['target_hex']
            assert part['cut'] == record['cut'] and part['length'] == 4 and part['bits'] == 32
            assert part['stage_survivors'] == part['full_checks']
            assert part['forward_step_calls'] == part['visited'] * record['cut'] + 64 * part['full_checks']
            assert abs(part['total_seconds'] - part['prep_seconds'] - part['scan_seconds']) < 1e-9
            if part['matches']:
                # This concrete run has at most one match in each shard.  Do
                # not treat first-per-shard as a complete list otherwise.
                assert part['matches'] == 1
                assert part['begin'] <= part['first'] < part['end']
                assert part['checksum'] == part['first']
                assert hashlib.md5(part['first'].to_bytes(4, 'little')).hexdigest() == public['target_hex']
            else:
                assert part['first'] is None and part['checksum'] == 0
            checksums += part['checksum']
        assert next_begin == 2**32
        for key in ('visited', 'stage_survivors', 'full_checks', 'matches', 'forward_step_calls', 'target_suffix_reverse_steps', 'candidate_backward_word_ops'):
            assert record[key] == sum(p[key] for p in parts)
        assert record['visited'] == 2**32 and record['matches'] == 1
        assert record['preimages'] == [source['x']] == summary['preimages']
        assert checksums == source['x']
        assert record['sum_worker_total_seconds'] == sum(p['total_seconds'] for p in parts)
        reported = next(r for r in summary['methods'] if r['cut'] == record['cut'])
        assert reported == {k:v for k,v in record.items() if k != 'parts'}
        verified.append({'cut': record['cut'], 'visited': record['visited'],
                         'survivors': record['stage_survivors'], 'matches': record['matches'],
                         'wall_seconds': record['wall_seconds_including_process_pool'],
                         'sum_task_wall_seconds': record['sum_worker_total_seconds'],
                         'shards_disjoint_and_complete': True})
    assert summary['single_run_ratio_61_to_selected'] == records[1]['wall_seconds_including_process_pool'] / records[0]['wall_seconds_including_process_pool']
    receipt = {'status': 'PASS', 'new_search_performed_by_auditor': False,
               'methods': verified, 'input_x': source['x'], 'message_hex': source['x'].to_bytes(4, 'little').hex(),
               'target_hex': public['target_hex'],
               'ratio_single_parallel_run': summary['single_run_ratio_61_to_selected'],
               'total_visited_across_methods': 2 * 2**32,
               'fresh_digest_distinct_from_earlier_R30_targets': True,
               'interpretation': 'Exhaustive correctness demonstration on one 32-bit domain. Parallel, fixed-order, single-run timings are not independent statistical evidence.',
               'timing_units': 'sum_task_wall_seconds is summed elapsed wall time, not CPU time'}
    (ROOT / 'audit' / 'full32_receipt_audit.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
