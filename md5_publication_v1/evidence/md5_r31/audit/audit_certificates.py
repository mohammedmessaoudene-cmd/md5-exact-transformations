"""Independent replay of retained R31 residual witnesses.

The MD5 step and inverse are imported from the independent R30 auditor, not
from the R31 structure implementation. Every predicted backward word is
recovered by literal inverse steps, not by R30's simplified b43 formulas.
"""
from __future__ import annotations
import hashlib,json,struct,sys,time
from functools import lru_cache
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
R30=ROOT.parent/'md5_r30'
sys.path.insert(0,str(R30/'audit'))
from independent_reference import IV,MASK,trace4,inverse_step,words4,word_index

def rank_low_pivot(rows):
    rows=list(rows);rank=0
    for col in range(32):
        pivot=next((i for i in range(rank,len(rows)) if rows[i]>>col&1),None)
        if pivot is None:continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        for i in range(rank+1,len(rows)):
            if rows[i]>>col&1:rows[i]^=rows[rank]
        rank+=1
    return rank

def embed(v,positions):
    result=0
    for index,position in enumerate(positions):
        if v & (1<<index):result|=1<<position
    return result

@lru_cache(maxsize=None)
def forward(x):
    digest,states=trace4(x)
    assert digest==hashlib.md5(x.to_bytes(4,'little')).digest()
    return states

@lru_cache(maxsize=None)
def backward(target,x,cut):
    digest=bytes.fromhex(target)
    state=tuple((a-b)&MASK for a,b in zip(struct.unpack('<4I',digest),IV))
    w=words4(x)
    for i in range(63,cut-1,-1):
        state=inverse_step(state,i,w[word_index(i)])
    return state[1]

def easy_zero_set(u,v):
    # Deliberately nonlinear residual representation of the simple predicate u=v.
    if u==v:return 0
    if 1<=u<=32 and v==u+32:return 1<<(u-1)
    return 1

def zero_set_control():
    # Every off-diagonal branch is nonzero by construction. No exhaustive
    # evaluation of all 2^32 pairs is needed to establish the zero-set theorem.
    rows=[];witnesses=[]
    for i in range(32):
        u=i+1;v=i+33
        vals=[easy_zero_set(0,0),easy_zero_set(u,0),easy_zero_set(0,v),easy_zero_set(u,v)]
        dx=vals[0]^vals[1]^vals[2]^vals[3]
        da=(vals[0]-vals[1]-vals[2]+vals[3])&MASK
        assert dx==1<<i
        rows.append(dx);witnesses.append({'u':u,'v':v,'values':vals,'xor_difference':dx,'additive_difference':da})
    assert rank_low_pivot(rows)==32 and witnesses[0]['additive_difference']&1
    for u in range(65536):assert easy_zero_set(u,u)==0
    return {'xor_mixed_rank':32,'has_odd_additive_rectangle':True,
        'zero_set':'exactly u=v by inspection of all three definition branches',
        'cheap_equivalent_key':'A(u)=u, B(v)=v',
        'matching_pairs':65536,'diagonal_checks':65536,'witnesses':witnesses,
        'purpose':'Residual nonseparability does not imply zero-set nonseparability or hardness.'}

def main():
    start=time.perf_counter();p=ROOT/'structure'/'CERTIFICATES.json'
    data=json.loads(p.read_text());replayed=0;cases=[]
    for c in data['cases']:
        rows=[];odd=[]
        pu,pv=c['positions_u'],c['positions_v']
        assert sorted(pu+pv)==list(range(32)) and set(pu).isdisjoint(pv)
        for i,w in enumerate(c['witnesses']):
            u0,u1=w['u'];v0,v1=w['v']
            xs=[embed(u0,pu)|embed(v0,pv),embed(u1,pu)|embed(v0,pv),embed(u0,pu)|embed(v1,pv),embed(u1,pu)|embed(v1,pv)]
            assert xs==w['x']
            q=[forward(x)[c['cut']][1] for x in xs]
            b=[backward(c['target'],x,c['cut']) for x in xs]
            assert q==w['q'] and b==w['b']
            rx=[a^b for a,b in zip(q,b)]
            ra=[(a-b)&MASK for a,b in zip(q,b)]
            dx=rx[0]^rx[1]^rx[2]^rx[3]
            da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
            assert rx==w['residual_xor'] and ra==w['residual_add']
            assert dx==w['difference_xor'] and da==w['difference_add']
            rows.append(dx)
            if da&1:odd.append(i)
            replayed+=1
        rank=rank_low_pivot(rows)
        assert rank==c['xor_rank']==32 and c['odd_modular_witness_index'] in odd
        cases.append({'target':c['target'],'cut':c['cut'],'partition':c['partition'],'rank':rank,'odd_witnesses':len(odd)})
    dyadic=0
    for c in data['dyadic_cases']:
        for w in c['witnesses']:
            k,x,y=w['k'],w['x'],w['y'];mask=(1<<k)-1
            assert x&mask==y&mask
            rx=forward(x)[c['cut']][1]^backward(c['target'],x,c['cut'])
            ry=forward(y)[c['cut']][1]^backward(c['target'],y,c['cut'])
            assert rx==w['residual_x'] and ry==w['residual_y']
            assert (rx^ry)&mask==w['lower_difference']!=0
            dyadic+=1
    control=zero_set_control()
    receipt={'status':'PASS','certificate_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
        'retained_rectangles_replayed':replayed,'cases_replayed':len(cases),
        'dyadic_counterexamples_replayed':dyadic,'independent_forward_inputs':forward.cache_info().misses,
        'independent_backward_evaluations':backward.cache_info().misses,'case_results':cases,
        'zero_set_countercontrol':control,'elapsed_seconds':time.perf_counter()-start,
        'scope':'Listed residual representations, targets and partitions only; no all-MITM exclusion.'}
    out=Path(__file__).with_name('CERTIFICATE_AUDIT.json');out.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({k:v for k,v in receipt.items() if k not in ['case_results','zero_set_countercontrol']},indent=2))

if __name__=='__main__':main()
