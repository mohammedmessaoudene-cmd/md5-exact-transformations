#!/usr/bin/env python3
"""Audit adapted receipts against independently checked pilot truths.

Does not rerun the earlier exhaustive hashlib scans or trust scalar UNKNOWN as
an exclusion. Old executable files are preserved under engine/baseline/.
"""
import hashlib
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
rec = ROOT/'engine'/'receipts'
for rel, digest in read(rec/'EXECUTION_SOURCES.json').items():
    if rel in ('engine/affine.py','engine/run.py'):
        rel = rel.replace('engine/', 'engine/baseline/', 1)
    assert sha(ROOT/rel) == digest, rel
for rel, digest in read(rec/'ADAPTATION_SOURCES.json').items():
    assert sha(ROOT/rel) == digest, rel
assert sha(ROOT/'engine/baseline/PROTOCOL.json') == read(rec/'PILOT_CASES.json')['protocol_sha256']
cases = read(rec/'PILOT_CASES.json')['cases']
old = {r['case']:r for r in read(rec/'PILOT_SUMMARY.json')}
new = {r['case']:r for r in read(rec/'ADAPTATION_SUMMARY.json')}
assert len(cases)==len(old)==len(new)==6
for case in cases:
    name=case['case']
    initial=read(rec/f'{name}.json')
    adapted=read(rec/f'dag-{name}.json')
    truth=read(rec/f'{name}-audit.json')['native_full64_audit']['matches']
    sm=new[name]
    assert adapted['normal_form_mode']=='dag'
    assert (adapted['case'],adapted['begin'],adapted['free_low_bits'],adapted['target']) == (name,case['begin'],case['free_low_bits'],case['target'])
    assert adapted['reduced']==initial['reduced']
    assert adapted['preprocess_metrics']==initial['preprocess_metrics']
    assert sm['audit_matches']==old[name]['audit_matches']==truth
    assert sm['status']==adapted['status']
    assert sm['new_affine_exclusion']==adapted['new_affine_exclusion']
    assert sm['filter_process_seconds']==adapted['elapsed_process_seconds']
    assert sm['direct_median_seconds']==old[name]['direct_median_seconds']
    assert sm['direct_best_cut']==old[name]['direct_best_cut']
    assert sm['cube_size']==old[name]['cube_size']==(1 << case['free_low_bits'])
    assert adapted['status'] in ('UNKNOWN_FIXPOINT','UNKNOWN_BUDGET')
    assert not adapted['new_affine_exclusion'] and not adapted['compact_md5_exclusion_certificate']
    if truth: assert not adapted['affine']['excluded']
    print(name, 'matches=',truth,'status=',adapted['status'],'passes=',adapted['affine']['stats'].get('passes_completed',0))
print('PASS: prior frozen sources, adaptation sources and six receipt comparisons')
