"""Independent certificate checker: literal MD5 steps and different elimination.

The checker imports the prior independent reference, not the author's forward
model or the simplified target expressions. It never searches for a preimage.
"""
import hashlib,json,math,struct,sys,time
from functools import lru_cache
from pathlib import Path

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'reference'))
from independent_reference import IV,MASK,trace4,words4,inverse_step,word_index

@lru_cache(maxsize=100000)
def raw_trace(x):
    digest,states=trace4(x)
    assert digest==hashlib.md5(x.to_bytes(4,'little')).digest()
    return states

def backward(target,x,cut):
    state=tuple((v-w)&MASK for v,w in zip(struct.unpack('<4I',bytes.fromhex(target)),IV))
    words=words4(x)
    for step in range(63,cut+2,-1):state=inverse_step(state,step,words[word_index(step)])
    return state[0]

def rank32(rows):
    # Row elimination on low-to-high columns, independent of construction's
    # high-pivot sparse dictionary insertion algorithm.
    a=list(rows);rank=0
    for column in range(32):
        found=next((j for j in range(rank,len(a)) if (a[j]>>column)&1),None)
        if found is None:continue
        a[rank],a[found]=a[found],a[rank]
        for j in range(rank+1,len(a)):
            if (a[j]>>column)&1:a[j]^=a[rank]
        rank+=1
    return rank

def validate_witness(w,target,cut):
    q=[raw_trace(x)[cut][1] for x in w['x']]
    b=[backward(target,x,cut) for x in w['x']]
    rx=[a^bb for a,bb in zip(q,b)]
    ra=[(a-bb)&MASK for a,bb in zip(q,b)]
    assert q==w['q'] and b==w['b']
    assert rx==w['residual_xor'] and ra==w['residual_add']
    dx=rx[0]^rx[1]^rx[2]^rx[3]
    da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
    assert dx==w['difference_xor'] and da==w['difference_add']
    return dx,da

def main():
    start=time.perf_counter();counts={'rectangles':0,'dyadic_witnesses':0,'rank32_cases':0,'odd_cases':0}
    data=json.loads((ROOT/'CERTIFICATES.json').read_text())
    for case in data['cases']:
        pu,pv=case['positions_u'],case['positions_v'];umask=sum(1<<i for i in pu);vmask=sum(1<<i for i in pv)
        assert umask^vmask==MASK and umask&vmask==0
        rows=[];odds=[]
        for w in case['witnesses']:
            x0,x1,x2,x3=w['x']
            assert x0&umask==x2&umask and x1&umask==x3&umask
            assert x0&vmask==x1&vmask and x2&vmask==x3&vmask
            dx,da=validate_witness(w,case['target'],case['cut']);rows.append(dx);odds.append(da&1)
            counts['rectangles']+=1
        assert rank32(rows)==case['xor_rank']==32
        assert odds[case['odd_modular_witness_index']]==1
        counts['rank32_cases']+=1;counts['odd_cases']+=1
    for case in data['dyadic_cases']:
        for w in case['witnesses']:
            k=w['k'];x=w['x'];y=w['y'];lo=(1<<k)-1
            assert x&lo==y&lo and x^y==1<<k
            rx=raw_trace(x)[case['cut']][1]^backward(case['target'],x,case['cut'])
            ry=raw_trace(y)[case['cut']][1]^backward(case['target'],y,case['cut'])
            assert rx==w['residual_x'] and ry==w['residual_y']
            assert (rx^ry)&lo==w['lower_difference']!=0
            counts['dyadic_witnesses']+=1
    big=json.loads((ROOT/'ALL_PARTITIONS_CERTIFICATES.json').read_text())
    observed=set()
    for case in big['cases']:
        i,j=case['i'],case['j'];assert 0<=i<j<32 and (i,j) not in observed;observed.add((i,j))
        rows=[];odds=[]
        for w in case['witnesses']:
            x0,x1,x2,x3=w['x'];assert x0==w['base']
            assert not x0&((1<<i)|(1<<j))
            assert x1==x0^(1<<i) and x2==x0^(1<<j) and x3==x0^(1<<i)^(1<<j)
            dx,da=validate_witness(w,big['target'],big['cut']);rows.append(dx);odds.append(da&1)
            counts['rectangles']+=1
        assert rank32(rows)==case['rank']==32
        assert odds[case['odd_witness_index']]==1
        counts['rank32_cases']+=1;counts['odd_cases']+=1
    assert len(observed)==496
    assert big['nontrivial_unordered_bipartitions_covered']==2**31-1
    assert big['balanced16_16_unordered_bipartitions_covered']==math.comb(32,16)//2
    for protocol_name,source_name in [('PROTOCOL.json','separability.py'),('ALL_PARTITIONS_PROTOCOL.json','all_partitions.py')]:
        protocol=json.loads((ROOT/protocol_name).read_text())
        assert hashlib.sha256((ROOT/source_name).read_bytes()).hexdigest()==protocol['source_sha256']
    result={'status':'PASS','verification':'literal independent MD5 forward/backward; independent row Gaussian elimination',
       **counts,'all_input_bit_pairs_checked':len(observed),'distinct_hashlib_trace_checks':raw_trace.cache_info().misses,
       'elapsed_seconds':time.perf_counter()-start,
       'certificate_sha256':{n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in ['CERTIFICATES.json','ALL_PARTITIONS_CERTIFICATES.json']},
       'does_not_claim':['a preimage-search success','general MD5 hardness','exclusion of alternate zero-set-equivalent keys']}
    (ROOT/'VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
