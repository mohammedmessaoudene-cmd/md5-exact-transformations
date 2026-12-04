#!/usr/bin/env python3
"""Independent pilot consistency checks and hashlib enumeration of all cubes.

Verifies recorded provenance and results, not the internal run's instrumentation.
The private control file is read only by this audit, not passed to the solver.
"""
import hashlib
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
read = lambda p: json.loads(p.read_text())
source = read(ROOT/'engine/private_control/SOURCE.json')
cases = read(ROOT/'engine/receipts/PILOT_CASES.json')
summary = {x['case']: x for x in read(ROOT/'engine/receipts/PILOT_SUMMARY.json')}
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(ROOT/'engine/PROTOCOL.json') == cases['protocol_sha256']
assert sha(ROOT/'engine/private_control/SOURCE.json') == cases['source_file_sha256']
for rel, digest in read(ROOT/'engine/receipts/EXECUTION_SOURCES.json').items():
    if rel in ('engine/affine.py','engine/run.py'):
        rel = rel.replace('engine/', 'engine/baseline/', 1)
    assert sha(ROOT/rel) == digest, rel
x = source['source_integer']
target = source['target']
assert hashlib.md5(x.to_bytes(4, 'little')).hexdigest() == target
assert len(cases['cases']) == 6 and len(summary) == 6
for spec in cases['cases']:
    name, begin, k = spec['case'], spec['begin'], spec['free_low_bits']
    end = begin + (1 << k)
    assert begin % (1 << k) == 0 and end <= 1 << 32 and spec['target'] == target
    observed = begin <= x < end
    assert observed == source['known_contains'][name]
    data = read(ROOT/'engine/receipts'/f'{name}.json')
    audit = read(ROOT/'engine/receipts'/f'{name}-audit.json')
    sm = summary[name]
    assert data['begin'] == begin and data['target'] == target
    assert data['cube_size'] == sm['cube_size'] == 1 << k
    assert data['status'] == sm['status'] == 'UNKNOWN_BUDGET'
    assert not data['new_affine_exclusion'] and not sm['new_affine_exclusion']
    assert not data['compact_md5_exclusion_certificate']
    assert data['elapsed_process_seconds'] == sm['filter_process_seconds']
    assert audit['source_containment_check'] == observed
    # Re-evaluate every candidate independently using hashlib, including k=20.
    hits = [v for v in range(begin,end)
            if hashlib.md5(v.to_bytes(4,'little')).hexdigest() == target]
    full = audit['native_full64_audit']
    assert full['visited'] == full['full_checks'] == (1 << k)
    assert full['matches'] == sm['audit_matches'] == len(hits)
    assert full['first'] == (hits[0] if hits else None)
    assert bool(hits) == observed  # observed here, not a general collision rule
    medians = {}
    for base in audit['baselines']:
        medians[base['cut']] = statistics.median(run['total_seconds'] for run in base['runs'])
        assert base['median_seconds'] == medians[base['cut']]
        for run in base['runs']:
            assert (run['begin'],run['end'],run['target_hex']) == (begin,end,target)
            assert run['stop_at_first'] and run['first'] == (hits[0] if hits else None)
            assert run['visited'] == (hits[0]-begin+1 if hits else end-begin)
    best = min(medians, key=medians.get)
    assert best == sm['direct_best_cut'] and medians[best] == sm['direct_median_seconds']
    print(name, 'candidates=', end-begin, 'hits=', len(hits), 'status=', data['status'])
print('PASS: hashes, per-case receipts, baselines, exhaustive independent hashlib scans')
