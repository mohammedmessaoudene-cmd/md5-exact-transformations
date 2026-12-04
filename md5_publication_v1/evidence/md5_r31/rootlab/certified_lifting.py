"""Exact witnesses for the limits of bitwise lifting of the R30 residuals.

No lower bound on general MD5 inversion is inferred. All dependency claims
are certified by explicit pairs, not statistical absence of correlation.
"""
import hashlib,json,random,secrets,struct,sys,time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'reference'))
from md5_model import MASK,compression,pad,reverse_known_suffix,necessary_value

def residual(x,cut,ctx):
    _,q=compression(struct.unpack('<16I',pad(x.to_bytes(4,'little'))))
    return (q[cut]-necessary_value(x,4,cut,ctx))&MASK

def complete_dependency(f,width=32,seed=31001,max_pairs=96):
    """Every set edge is an exact witnessed functional dependence."""
    rng=random.Random(seed);rows=[]
    full=(1<<width)-1
    calls=0
    for bit in range(width):
        covered=0;witnesses=[]
        for attempt in range(max_pairs):
            x=rng.getrandbits(width)&~(1<<bit)
            a,b=f(x),f(x^(1<<bit));calls+=2
            diff=a^b
            if diff&~covered:
                witnesses.append({'x':x,'x_prime':x^(1<<bit),'value':a,'value_prime':b,'output_xor':diff})
                covered|=diff
            if covered==full:break
        rows.append({'input_bit':bit,'covered_output_bits':covered,'witnesses':witnesses})
    return {'width':width,'all_edges_witnessed':all(r['covered_output_bits']==full for r in rows),'function_calls':calls,'rows':rows}

def lift_if_compatible(f,y,width):
    """Valid only if f(x) mod2^k is determined by x mod2^k for every k."""
    prefixes=[0];trace=[];calls=0
    for k in range(1,width+1):
        mask=(1<<k)-1;next_prefixes=[]
        for x in prefixes:
            for c in (x,x+(1<<(k-1))):
                calls+=1
                if f(c)&mask==y&mask:next_prefixes.append(c)
        prefixes=next_prefixes
        trace.append({'known_bits':k,'surviving_prefixes':prefixes[:32],'prefix_count':len(prefixes)})
        if not prefixes:break
        if len(prefixes)>10000:raise RuntimeError('control branch budget exceeded')
    return {'candidates':prefixes,'calls':calls,'trace':trace}

def feistel_f(x,r):
    u=(x*40503+0x9e37+7919*r)&0xffff
    v=((u<<5)|(u>>11))&0xffff
    return v^((x>>3)|((x<<13)&0xffff))

def easy_dense_forward(x):
    l,r=x>>16,x&0xffff
    for k in range(6):l,r=r,l^feistel_f(r,k)
    return (l<<16)|r

def easy_dense_inverse(y):
    l,r=y>>16,y&0xffff
    for k in range(5,-1,-1):l,r=r^feistel_f(l,k),l
    return (l<<16)|r

def main():
    started=time.perf_counter()
    out=ROOT/'rootlab';private=out/'private_control';private.mkdir(exist_ok=True)
    # Generate targets once; the dependence experiment sees digest and parameters.
    sources=[secrets.randbits(32) for _ in range(3)]
    targets=[{'id':f'lifting_{i}','target_hex':hashlib.md5(x.to_bytes(4,'little')).hexdigest()} for i,x in enumerate(sources)]
    (private/'sources.json').write_text(json.dumps([dict(t,x=x) for t,x in zip(targets,sources)],indent=2)+'\n')
    (out/'TARGETS.json').write_text(json.dumps(targets,indent=2)+'\n')
    controls=[]
    rng=random.Random(31002)
    for bits in [8,16,32]:
        mask=(1<<bits)-1
        for _ in range(16):
            x=rng.getrandbits(bits);f=lambda z:(3*z+1)&mask;y=f(x)
            r=lift_if_compatible(f,y,bits)
            assert r['candidates']==[x] and r['calls']==2*bits
            controls.append({'bits':bits,'x':x,'target':y,'candidate':r['candidates'][0],'function_calls':r['calls']})
    dense=complete_dependency(easy_dense_forward,seed=31003)
    assert dense['all_edges_witnessed']
    dense_checks=0
    for _ in range(2048):
        x=rng.getrandbits(32);assert easy_dense_inverse(easy_dense_forward(x))==x;dense_checks+=1
    (out/'DENSE_EASY_CONTROL.json').write_text(json.dumps({'graph':dense,'inversions_checked':dense_checks,'inverse_cost':'6 Feistel round functions; no candidate scan'},indent=2)+'\n')
    cases=[]
    for ti,target in enumerate(targets):
        ctx=reverse_known_suffix(bytes.fromhex(target['target_hex']),4)
        for cut in [43,44,45,46]:
            f=lambda x:residual(x,cut,ctx)
            cert=complete_dependency(f,seed=31100+ti*10+cut)
            assert cert['all_edges_witnessed']
            naive=lift_if_compatible(f,0,32)
            # The source is used now only as a correctness witness for exclusion.
            x=sources[ti];assert f(x)==0
            lost=[]
            for k in range(1,33):
                prefix=x&((1<<k)-1)
                v=f(prefix)&((1<<k)-1)
                if v:
                    lost.append({'k':k,'true_root':x,'truncated_prefix':prefix,'residual_low_k_bits':v})
                    break
            case={'id':target['id'],'target_hex':target['target_hex'],'cut':cut,'certificate':cert,
                  'naive_lifting':naive,'true_source_satisfies_residual':True,
                  'true_source_kept':x in naive['candidates'],'first_invalid_true_prefix':lost[0] if lost else None}
            cases.append(case)
    (out/'DEPENDENCE_CERTIFICATES.json').write_text(json.dumps(cases,indent=2)+'\n')
    (out/'POSITIVE_LIFTING_CONTROLS.json').write_text(json.dumps(controls,indent=2)+'\n')
    summary={'cases':len(cases),'fresh_targets':len(targets),'cuts':[43,44,45,46],
        'all_graphs_complete':all(c['certificate']['all_edges_witnessed'] for c in cases),
        'certified_edges_per_case':1024,'total_certified_edges':1024*len(cases),
        'naive_lifting_discards_true_preimage_cases':sum(not c['true_source_kept'] for c in cases),
        'positive_lifting_instances':len(controls),'positive32bit_lifting_function_calls':64,
        'dense_easy_control_complete_graph':True,'dense_easy_control_inverse_rounds':6,
        'dependency_certification_calls':sum(c['certificate']['function_calls'] for c in cases),
        'seconds':time.perf_counter()-started,
        'claim':'Simple bit permutation cannot make these residual maps triangular; direct modular lifting is not sound for them.',
        'not_claimed':['General lower bound','Impossibility of alternative zero-set equations','Impossibility of nonlinear coordinate transforms','MD5 inverse breakthrough']}
    (out/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
