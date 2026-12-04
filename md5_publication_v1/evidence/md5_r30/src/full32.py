"""Full 2^32-domain confirmation, with public disjoint shards and 4 workers.

This driver creates a fresh target after the selected policy is frozen. Source
value is written only to private_control and never submitted to worker().
Every shard is fully traversed; this is not a lucky low-index stop benchmark.
"""
import concurrent.futures,hashlib,json,multiprocessing,os,secrets,statistics,time
from pathlib import Path
from engine import run,ROOT

RES=ROOT/'results'

def worker(item):
    target,cut,begin,end,cpu=item
    try:os.sched_setaffinity(0,{cpu})
    except (OSError,AttributeError):pass
    return run(target,4,32,cut,False,begin,end)

def main():
    policy=json.loads((RES/'frozen_policy.json').read_text())
    selected=policy['selected_cut']
    x=secrets.randbits(32)
    target=hashlib.md5(x.to_bytes(4,'little')).hexdigest()
    (ROOT/'private_control'/'full32_source.json').write_text(json.dumps({'x':x,'message_hex':x.to_bytes(4,'little').hex(),'target_hex':target},indent=2)+'\n')
    (RES/'full32_target.json').write_text(json.dumps({'target_hex':target,'length':4,'bits':32,'selected_cut':selected,'generation_unix_time':time.time()},indent=2)+'\n')
    del x
    try:cpus=sorted(os.sched_getaffinity(0))[:4]
    except AttributeError:cpus=list(range(4))
    workers=len(cpus);shards=16;width=2**32//shards
    records=[]
    # Strong sequential timing is in confirmation. This is one large validation
    # with a same-layout comparison, not a statistical performance claim.
    order=[selected,61]
    for cut in order:
        started=time.perf_counter()
        futures=[];parts=[]
        with concurrent.futures.ProcessPoolExecutor(max_workers=workers,mp_context=multiprocessing.get_context('spawn')) as pool:
            for i in range(shards):
                futures.append(pool.submit(worker,(target,cut,i*width,(i+1)*width,cpus[i%workers])))
            for future in concurrent.futures.as_completed(futures):
                r=future.result();parts.append(r)
                print(json.dumps({'cut':cut,'completed_shards':len(parts),'shards':shards,'matches_so_far':sum(v['matches'] for v in parts)}),flush=True)
        elapsed=time.perf_counter()-started
        parts.sort(key=lambda r:r['begin'])
        assert [r['begin'] for r in parts]==list(range(0,2**32,width))
        assert sum(r['visited'] for r in parts)==2**32
        result={'cut':cut,'workers':workers,'cpus':cpus,'shards':shards,'wall_seconds_including_process_pool':elapsed,
            'sum_worker_total_seconds':sum(r['total_seconds'] for r in parts),'parts':parts,
            **{k:sum(r[k] for r in parts) for k in ['visited','stage_survivors','full_checks','matches','forward_step_calls','target_suffix_reverse_steps','candidate_backward_word_ops']},
            'preimages':[r['first'] for r in parts if r['first'] is not None]}
        assert result['matches']>=1
        for v in result['preimages']:
            assert hashlib.md5(v.to_bytes(4,'little')).hexdigest()==target
        records.append(result)
        (RES/'full32_results.json').write_text(json.dumps(records,indent=2)+'\n')
    assert records[0]['preimages']==records[1]['preimages']
    summary={'completed':True,'target_hex':target,'bits':32,'length':4,'domain_size':2**32,'selected_cut':selected,
        'preimages':records[0]['preimages'],'methods':[{k:v for k,v in r.items() if k!='parts'} for r in records],
        'single_run_ratio_61_to_selected':records[1]['wall_seconds_including_process_pool']/records[0]['wall_seconds_including_process_pool'],
        'limitations':['one fresh target only','one run per method in fixed order','parallel timing not primary speed evidence','all2^32candidates visited']}
    (RES/'full32_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('FULL32_COMPLETE',flush=True)

if __name__=='__main__':main()
