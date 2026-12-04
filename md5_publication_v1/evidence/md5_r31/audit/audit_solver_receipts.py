"""Read-only semantic and provenance checks on completed SMT receipts.

Does not rerun the solver or benchmark. Reconstructs only its exact text query,
checks the source hashes and validates any returned witness with hashlib.
"""
import hashlib,json,sys,time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOLVER=ROOT/'solver'
sys.path.insert(0,str(SOLVER))
from queries import query

def main():
    start=time.perf_counter();s=json.loads((SOLVER/'SUMMARY.json').read_text())
    freeze=json.loads((SOLVER/'FREEZE.json').read_text())
    for name,sha in freeze['source_sha256'].items():
        assert hashlib.sha256((SOLVER/name).read_bytes()).hexdigest()==sha,name
    source_hashes=[];seen_targets=set();rows=[]
    for r in s['records']:
        text=query(r['target_hex'],r['input_bits'],r['mode'])
        assert hashlib.sha256(text.encode()).hexdigest()==r['smt_sha256']
        assert len(text.encode())==r['smt_bytes']
        control=json.loads((SOLVER/'private_control'/(r['label']+'.json')).read_text())
        assert control['target_hex']==r['target_hex']
        assert 0<=control['x']<2**r['input_bits']
        assert hashlib.md5(control['x'].to_bytes(4,'little')).hexdigest()==r['target_hex']
        for attempt in r['attempts']:
            if attempt['status']=='SAT':
                x=attempt['x'];valid=hashlib.md5(x.to_bytes(4,'little')).hexdigest()==r['target_hex']
                assert valid==attempt['full_md5_valid']
        if r['status']=='VERIFIED':
            assert r['x'] is not None and hashlib.md5(r['x'].to_bytes(4,'little')).hexdigest()==r['target_hex']
        else:assert r['x'] is None
        assert r['total_seconds']>=r['prep_seconds']>=0
        rows.append({'label':r['label'],'mode':r['mode'],'status':r['status'],'budget_seconds':r['budget_seconds'],
            'actual_total_seconds':r['total_seconds'],'query_hash_verified':True,
            'input_bits':r['input_bits'],'attempts':len(r['attempts'])})
        seen_targets.add(r['target_hex'])
    assert len(s['records'])==5 and len(seen_targets)==3
    assert s['selected_mode']==freeze['mode']
    if not freeze['pilot_success']:
        assert freeze['mode']==freeze['policy']['fallback_mode']
    extra=[]
    # Adaptation receipts are intentionally separate. The caller may rerun
    # this inexpensive audit once their summary is complete.
    for filename in ['adaptive_pilot16.json','adaptive32.json']:
        p=SOLVER/filename
        if p.exists():
            r=json.loads(p.read_text());text=query(r['target_hex'],r['input_bits'],r['mode'])
            assert hashlib.sha256(text.encode()).hexdigest()==r['smt_sha256']
            assert r['x'] is None or hashlib.md5(r['x'].to_bytes(4,'little')).hexdigest()==r['target_hex']
            extra.append({'file':filename,'status':r['status'],'query_hash_verified':True,
                          'target_hex':r['target_hex'],'total_seconds':r['total_seconds']})
    adaptive_freeze=json.loads((SOLVER/'ADAPTATION_FREEZE.json').read_text())
    for name,sha in adaptive_freeze['source_sha256'].items():
        assert hashlib.sha256((SOLVER/name).read_bytes()).hexdigest()==sha,name
    all_searches=json.loads((SOLVER/'ALL_SEARCHES.json').read_text())
    all_targets=set();duration=0
    for summary in all_searches['searches']:
        r=json.loads((SOLVER/summary['record']).read_text())
        assert r['status']==summary['status'] and r['total_seconds']==summary['seconds']
        all_targets.add(r['target_hex']);duration+=r['total_seconds']
    assert len(all_searches['searches'])==all_searches['completed_searches']==7
    assert len(all_targets)==all_searches['distinct_targets']==4
    assert abs(duration-all_searches['summed_wall_seconds'])<1e-6
    baselines=json.loads((SOLVER/'ENUMERATION_BASELINE.json').read_text())
    checked_baselines=[]
    for r in baselines['runs']:
        assert r['stop_at_first'] and r['first']+1==r['visited']
        assert hashlib.md5(r['first'].to_bytes(4,'little')).hexdigest()==r['target_hex']
        assert r['target_hex'] in all_targets
        checked_baselines.append({'label':r['label'],'target_hex':r['target_hex'],
            'x':r['first'],'seconds':r['total_seconds'],'stop_at_first':True,'validated':True})
    result={'status':'PASS','initial_queries_reconstructed':len(rows),'distinct_initial_targets':len(seen_targets),
        'initial_records':rows,'frozen_source_hashes_verified':list(freeze['source_sha256']),
        'verified_preimages':sum(r['status']=='VERIFIED' for r in s['records']),
        'adaptation_receipts_seen':extra,'elapsed_seconds':time.perf_counter()-start,
        'adaptation_frozen_sources_verified':list(adaptive_freeze['source_sha256']),
        'all_searches_checked':7,'all_distinct_targets':4,'all_searches_summed_seconds':duration,
        'post_search_enumeration_baselines_rehashed':checked_baselines,
        'bounds':['No solver rerun in this audit','UNKNOWN is not UNSAT',
                  'Solver decisions are not counts of complete candidate messages',
                  'Z3 max-memory and num-allocs may be process cumulative',
                  'Reported total_seconds is sampled before solver.close()',
                  'No speed benefit asserted for a failed search']}
    Path(__file__).with_name('SOLVER_RECEIPT_AUDIT.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
