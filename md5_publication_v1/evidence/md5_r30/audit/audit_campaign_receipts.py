"""Read-only audit of finished pilot/confirmation receipts; no new search."""
import hashlib
import json
from pathlib import Path
import statistics

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / 'results'


def rows(name):
    return [json.loads(line) for line in (R / name).read_text().splitlines() if line.strip()]


def load(name):
    return json.loads((R / name).read_text())


def main():
    policy = load('frozen_policy.json')
    pilot = rows('pilot_raw.jsonl')
    confirm = rows('confirmation_raw.jsonl')
    public = load('confirmation_targets.json')
    pilot_public = load('pilot_targets.json')
    private = json.loads((ROOT / 'private_control' / 'confirmation_sources.json').read_text())
    summary = load('confirmation_summary.json')
    status = load('experiment_status.json')
    assert status['completed'] and status['general_inverse_found'] is False
    assert len(pilot) == 54 and len(confirm) == 90
    selected = policy['selected_cut']
    assert selected in (43, 44, 45, 46)
    source_checks = {}
    for relative, expected in policy['source_sha256'].items():
        actual = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        assert actual == expected, relative
        source_checks[relative] = actual
    original_audit = json.loads((ROOT / 'audit' / 'c_kernel_audit_receipt.json').read_text())
    for name, expected in original_audit['code_sha256'].items():
        assert hashlib.sha256((ROOT / 'src' / name).read_bytes()).hexdigest() == expected

    # Verify the selection using raw pilot rows rather than its precomputed summary.
    ids = [v['id'] for v in pilot_public]
    scores = {}
    for cut in (43, 44, 45, 46):
        scores[cut] = statistics.median(statistics.median(r['total_seconds'] for r in pilot if r['id'] == identity and r['cut'] == cut) for identity in ids)
        assert scores[cut] == policy['pilot_scores_seconds'][str(cut)]
    assert selected == min(scores, key=scores.get)
    assert len({p['target_hex'] for p in public}) == 6
    assert not ({p['target_hex'] for p in public} & {p['target_hex'] for p in pilot_public})
    assert all('x' not in p and 'message_hex' not in p for p in public)
    assert sorted((p['length'], p['bits']) for p in public) == sorted(map(tuple, policy['confirmation_specs']))
    assert (R / 'confirmation_targets.json').stat().st_mtime >= policy['frozen_unix_time']

    per_target = []
    for target in public:
        identity = target['id']
        rr = [r for r in confirm if r['id'] == identity]
        assert len(rr) == 15
        domain = 1 << target['bits']
        original = next(p for p in private if p['id'] == identity)
        assert hashlib.md5(original['x'].to_bytes(target['length'], 'little')).hexdigest() == target['target_hex']
        medians = {}
        ranges = {}
        for cut in (64, 61, selected):
            group = [r for r in rr if r['cut'] == cut]
            assert sorted(r['repeat'] for r in group) == list(range(5))
            for item in group:
                assert item['target_hex'] == target['target_hex']
                assert item['length'] == target['length'] and item['bits'] == target['bits']
                assert item['begin'] == 0 and item['end'] == domain and item['visited'] == domain
                assert item['stop_at_first'] is False
                assert item['matches'] == 1 and item['first'] == original['x']
                assert item['checksum'] == item['first']
                assert hashlib.md5(item['first'].to_bytes(target['length'], 'little')).hexdigest() == target['target_hex']
                assert abs(item['total_seconds'] - item['prep_seconds'] - item['scan_seconds']) < 1e-9
                assert item['full_checks'] == (domain if cut == 64 else item['stage_survivors'])
            medians[cut] = statistics.median(r['total_seconds'] for r in group)
            ranges[cut] = [min(r['total_seconds'] for r in group), max(r['total_seconds'] for r in group)]
        reported = next(s for s in summary if s['id'] == identity)
        for cut, median in medians.items():
            assert reported['methods'][str(cut)]['median_seconds'] == median
        ratio = medians[61] / medians[selected]
        assert reported['ratio_optimized61_to_selected'] == ratio
        assert reported['ratio_naive64_to_selected'] == medians[64] / medians[selected]
        per_target.append({'id': identity, 'length': target['length'], 'domain_size': domain,
                           'median_selected_seconds': medians[selected], 'median_reference61_seconds': medians[61],
                           'ratio_reference61_to_selected': ratio,
                           'time_reduction_fraction': 1 - medians[selected] / medians[61],
                           'max_selected_below_min_reference61': ranges[selected][1] < ranges[61][0]})

    ratios = [r['ratio_reference61_to_selected'] for r in per_target]
    receipt = {'status': 'PASS', 'selected_cut': selected, 'pilot_runs_checked': len(pilot),
               'confirmation_runs_checked': len(confirm), 'fresh_target_count': len(public),
               'selection_recomputed_from_raw_pilot': True,
               'no_target_digest_reused_from_pilot': True,
               'source_hashes_match_frozen_policy': source_checks,
               'core_binary_matches_earlier_audit': True,
               'public_targets_mtime_after_freeze': True,
               'freshness_limit': 'Code order, saved files and modification time support internal generation after freeze; no external blinded trial or independent trusted timestamp',
               'ratio_min': min(ratios), 'ratio_max': max(ratios), 'ratio_median': statistics.median(ratios),
               'all_six_time_ranges_nonoverlapping_against61': all(r['max_selected_below_min_reference61'] for r in per_target),
               'per_target': per_target,
               'interpretation': 'A repeated constant-factor reduction in work per candidate, not a reduction in candidates visited or a general MD5 preimage method'}
    out = ROOT / 'audit' / 'campaign_receipt_audit.json'
    out.write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({k:v for k,v in receipt.items() if k not in ('source_hashes_match_frozen_policy','per_target')}, indent=2))


if __name__ == '__main__':
    main()
