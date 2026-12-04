import json,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'engine'; receipts=root/'receipts'
public=json.loads((receipts/'PILOT_TARGETS.json').read_text()); raw=(root/'private_control/PILOT_SOURCES.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()==public['source_file_sha256']
assert hashlib.sha256((root/'PROTOCOL.json').read_bytes()).hexdigest()==public['protocol_sha256']
sources=json.loads(raw)
for case in public['cases']:
    target=case['target']; assert hashlib.md5(bytes.fromhex(sources[target])).hexdigest()==target
    r=json.loads((receipts/(case['case']+'.json')).read_text())
    assert r['target']==target and r['protocol_sha256']==public['protocol_sha256']
    assert r['status']=='STOP_SIZE' and r['outcome']=='UNKNOWN' and r['reconstructed_message'] is None and not r['hashlib_verified']
    assert r['stopped']['resident_entries']>r['stopped']['resident_entry_limit']
    assert r['simplified']['fixed_input_bits']==0
    assert r['r30_suffix_comparison']['known_word_bits']==608
    assert r['charged_counters']['buckets_completed']>0
p=json.loads((receipts/'POSITIVE_CONTROL.json').read_text())
assert p['status']=='PASS' and p['full_valuations_compared']==512 and p['exact_frontier_support_rows']==128 and p['budget_negative_materialized_rows']==0
print(json.dumps({'case_count':len(public['cases']),'source_digests_rehashed':True,'protocol_and_private_sha_verified':True,'pilot_statuses':['STOP_SIZE/UNKNOWN']*len(public['cases']),'positive_control':'PASS'}))
manifest=json.loads((receipts/'ADAPTATION_EXECUTION_SOURCES.json').read_text())
for name,key in [('exact.py','exact_py_sha256'),('run.py','run_py_sha256'),('ADAPTATION_PROTOCOL.json','adaptation_protocol_sha256')]:
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==manifest[key]
for idx,case in enumerate(public['cases'],1):
    r=json.loads((receipts/f'affine-{idx}.json').read_text()); c=r['charged_counters']; stop=r['stopped']
    assert r['target']==case['target'] and r['status']=='STOP_OPS' and r['outcome']=='UNKNOWN'
    assert not r['hashlib_verified'] and r['reconstructed_message'] is None
    assert stop['charged_operations']+stop['requested_next_operations']>stop['limit']
    assert c['witness_affine_rows_replaced']-2*c['witness_affine_tables']>0
    engaged=r['simplified']['variables']-c['current_active_variables']
    assert engaged==c['witness_affine_tables']+c['witness_nonaffine_tables']
    print(json.dumps({'case':idx,'engaged_pivots':engaged,'affine_witnesses':c['witness_affine_tables'],'saved_entries_on_engaged_choices':c['witness_affine_rows_replaced']-2*c['witness_affine_tables'],'status':'STOP_OPS/UNKNOWN'}))
