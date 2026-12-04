"""Adaptive pilot, source freeze, then fresh target confirmation.

Only the generator and final validator read private_control. The search engine
accepts target digest/public domain only. This is not an external blind trial.
"""
import hashlib,json,os,platform,random,secrets,statistics,subprocess,sys,time
from pathlib import Path
from engine import run,ROOT

RES=ROOT/'results'; PRIVATE=ROOT/'private_control'
def save(name,obj):
    p=RES/name;p.write_text(json.dumps(obj,indent=2)+'\n');return p
def targets(name,specs):
    public=[];private=[]
    for i,(L,n) in enumerate(specs):
        x=secrets.randbits(n)
        item={'id':f'{name}_{i}_L{L}_n{n}','length':L,'bits':n,
              'target_hex':hashlib.md5(x.to_bytes(L,'little')).hexdigest()}
        public.append(item);private.append({**item,'x':x,'message_hex':x.to_bytes(L,'little').hex()})
    save(name+'_targets.json',public)
    (PRIVATE/(name+'_sources.json')).write_text(json.dumps(private,indent=2)+'\n')
    return public
def schedule(items,cuts,reps,seed):
    rng=random.Random(seed); plan=[]
    for rep in range(reps):
        shuffled=list(items);rng.shuffle(shuffled)
        for item in shuffled:
            cc=list(cuts);rng.shuffle(cc)
            for cut in cc:plan.append((item,cut,rep))
    return plan
def execute(name,items,cuts,reps,seed):
    records=[];p=RES/(name+'_raw.jsonl')
    with p.open('w') as stream:
        for item,cut,rep in schedule(items,cuts,reps,seed):
            r=run(item['target_hex'],item['length'],item['bits'],cut)
            r.update(id=item['id'],repeat=rep)
            assert r['matches']>=1
            assert hashlib.md5(r['first'].to_bytes(item['length'],'little')).hexdigest()==item['target_hex']
            records.append(r);stream.write(json.dumps(r)+'\n');stream.flush()
            print(json.dumps({'phase':name,'id':item['id'],'rep':rep,'cut':cut,'seconds':r['total_seconds'],'matches':r['matches']}),flush=True)
    return records
def aggregate(records):
    rows=[]
    for identity in dict.fromkeys(r['id'] for r in records):
        rr=[r for r in records if r['id']==identity]
        row={'id':identity,'bits':rr[0]['bits'],'length':rr[0]['length'],'target_hex':rr[0]['target_hex'],'methods':{}}
        for cut in dict.fromkeys(r['cut'] for r in rr):
            values=[r for r in rr if r['cut']==cut]
            counts={tuple(r[k] for k in ['visited','stage_survivors','full_checks','matches','first','checksum']) for r in values}
            assert len(counts)==1
            med=statistics.median(r['total_seconds'] for r in values)
            row['methods'][str(cut)]={'median_seconds':med,'min_seconds':min(r['total_seconds'] for r in values),
                'max_seconds':max(r['total_seconds'] for r in values),'repeats':len(values),
                'median_prep_seconds':statistics.median(r['prep_seconds'] for r in values),
                **{k:values[0][k] for k in ['visited','stage_survivors','full_checks','matches','first','forward_step_calls','candidate_backward_word_ops']}}
        rows.append(row)
    return rows
def main():
    started=time.time()
    try:
        affinity=sorted(os.sched_getaffinity(0))
        os.sched_setaffinity(0,{affinity[0]})
        pinned_cpu=affinity[0]
    except (AttributeError,OSError):affinity=None;pinned_cpu=None
    save('environment.json',{'python':sys.version,'platform':platform.platform(),'cpu_affinity_available':affinity,
        'sequential_pinned_cpu':pinned_cpu,'cpu_count':os.cpu_count(),'compiler':subprocess.check_output(['gcc','--version'],text=True).splitlines()[0],
        'compile_command':'gcc -O3 -fno-tree-vectorize -std=c11 -shared -fPIC -Wall -Wextra src/kernels.c -o src/kernels.so',
        'timing':'time.perf_counter; preparation + C scan + in-C full128bit survivor validation',
        'additional_python_hashlib_audit':'outside timing, oracle only',
        'host_isolated':False,'vectorization':'disabled equally for scalar comparison; no claim against best SIMD implementation'})
    # Sources and the pilot/confirmation policy are fixed before confirmation targets.
    pilot=targets('pilot',[(4,20)]*3)
    rec=execute('pilot',pilot,[64,61,46,45,44,43],3,3001)
    rows=aggregate(rec);save('pilot_summary.json',rows)
    scores={cut:statistics.median([r['methods'][str(cut)]['median_seconds'] for r in rows]) for cut in [46,45,44,43]}
    selected=min(scores,key=scores.get)
    policy={'selected_cut':selected,'selection':'minimum median of three per-target pilot medians, full-domain scans',
        'pilot_scores_seconds':scores,'confirmation_repeats':5,'confirmation_specs':[(3,24)]*3+[(4,24)]*3,
        'source_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'src').glob('*')) if p.suffix in ['.py','.c']},
        'frozen_unix_time':time.time()}
    save('frozen_policy.json',policy)
    confirm=targets('confirmation',policy['confirmation_specs'])
    rec=execute('confirmation',confirm,[64,61,selected],policy['confirmation_repeats'],3002)
    rows=aggregate(rec)
    for row in rows:
        sm=row['methods'][str(selected)]['median_seconds']
        row['ratio_optimized61_to_selected']=row['methods']['61']['median_seconds']/sm
        row['ratio_naive64_to_selected']=row['methods']['64']['median_seconds']/sm
    save('confirmation_summary.json',rows)
    save('experiment_status.json',{'completed':True,'selected_cut':selected,'pilot_runs':54,'confirmation_runs':90,
        'confirmation_targets':6,'elapsed_wall_seconds':time.time()-started,'general_inverse_found':False})
    print('EXPERIMENT_COMPLETE',flush=True)

if __name__=='__main__':main()
