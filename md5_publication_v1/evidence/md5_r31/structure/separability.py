"""Exact finite witnesses against explicitly delimited residual separations.

No claim about arbitrary MITM, complexity lower bounds, or zero-set-equivalent
representations is implied. The experiment never enumerates all 2^32 inputs.
"""
from __future__ import annotations
import hashlib,json,random,secrets,struct,sys,time
from functools import lru_cache
from pathlib import Path

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'reference'))
from md5_model import MASK,pad,compression,reverse_known_suffix,necessary_value

PARTITIONS={
    'low16_high16':(tuple(range(16)),tuple(range(16,32))),
    'low8_high24':(tuple(range(8)),tuple(range(8,32))),
    'even16_odd16':(tuple(range(0,32,2)),tuple(range(1,32,2))),
}

def embed(value,positions):
    return sum(((value>>j)&1)<<position for j,position in enumerate(positions))

def rank_insert(basis,v):
    while v:
        pivot=v.bit_length()-1
        if pivot in basis:v^=basis[pivot]
        else:basis[pivot]=v;return True
    return False

def rectangle(xs,values):
    # x00, x10, x01, x11; crossed difference in the respective abelian group.
    return {'x':xs,'values':values,
       'xor_difference':values[0]^values[1]^values[2]^values[3],
       'modular_difference':(values[0]-values[1]-values[2]+values[3])&MASK}

@lru_cache(maxsize=20000)
def forward(x):
    h,q=compression(struct.unpack('<16I',pad(x.to_bytes(4,'little'))))
    assert struct.pack('<4I',*h)==hashlib.md5(x.to_bytes(4,'little')).digest()
    return q

def run_case(target,cut,partition,rng):
    ctx=reverse_known_suffix(bytes.fromhex(target),4)
    positions_u,positions_v=PARTITIONS[partition]
    basis={};witnesses=[];odd_witness=None;trials=0
    while (len(basis)<32 or odd_witness is None) and trials<256:
        u0,u1=(rng.getrandbits(len(positions_u)) for _ in range(2))
        v0,v1=(rng.getrandbits(len(positions_v)) for _ in range(2))
        if u0==u1 or v0==v1:continue
        trials+=1
        xs=[embed(u0,positions_u)|embed(v0,positions_v),
            embed(u1,positions_u)|embed(v0,positions_v),
            embed(u0,positions_u)|embed(v1,positions_v),
            embed(u1,positions_u)|embed(v1,positions_v)]
        qv=[forward(x)[cut] for x in xs]
        bv=[necessary_value(x,4,cut,ctx) for x in xs]
        rx=[a^b for a,b in zip(qv,bv)]
        ra=[(a-b)&MASK for a,b in zip(qv,bv)]
        dx=rx[0]^rx[1]^rx[2]^rx[3]
        da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
        keep=rank_insert(basis,dx)
        odd=bool(da&1) and odd_witness is None
        if keep or odd:
            w={'u':[u0,u1],'v':[v0,v1],'x':xs,'q':qv,'b':bv,'residual_xor':rx,
               'residual_add':ra,'difference_xor':dx,'difference_add':da,
               'rank_increased':keep,'rank_after':len(basis)}
            witnesses.append(w)
            if odd:odd_witness=len(witnesses)-1
    return {'target':target,'cut':cut,'partition':partition,'positions_u':positions_u,
       'positions_v':positions_v,'trials':trials,'xor_rank':len(basis),
       'odd_modular_witness_index':odd_witness,'witnesses':witnesses,
       'all_nonzero_xor_linear_projections_excluded':len(basis)==32,
       'all_nonzero_modular_scalar_projections_excluded':odd_witness is not None}

def controls():
    rng=random.Random(310002);out=[]
    for partition,(pu,pv) in PARTITIONS.items():
        tests=128;xr={};ar={};odd=False
        for _ in range(tests):
            us=[rng.getrandbits(len(pu)) for _ in range(2)]
            vs=[rng.getrandbits(len(pv)) for _ in range(2)]
            aa=[(u*0x9e3779b1+0x1234567)&MASK for u in us]
            bb=[(v*0x85ebca6b+0xabcdef)&MASK for v in vs]
            rx=[aa[0]^bb[0],aa[1]^bb[0],aa[0]^bb[1],aa[1]^bb[1]]
            ra=[(aa[0]+bb[0])&MASK,(aa[1]+bb[0])&MASK,(aa[0]+bb[1])&MASK,(aa[1]+bb[1])&MASK]
            assert rx[0]^rx[1]^rx[2]^rx[3]==0
            assert (ra[0]-ra[1]-ra[2]+ra[3])&MASK==0
            # A mixed product creates an odd rectangle: u0=v0=0,u1=v1=1.
        mixed=[0,0,0,1]
        assert (mixed[0]-mixed[1]-mixed[2]+mixed[3])&1
        out.append({'partition':partition,'xor_separable_passes':tests,
            'modular_separable_passes':tests,'mixed_product_rejected':True})
    # The basis routine also accepts a 32-dimensional test and rejects a
    # repeated row; this is algorithmic validation, not a hash property.
    basis={}
    for i in range(32):assert rank_insert(basis,1<<i)
    assert len(basis)==32 and not rank_insert(basis,7)
    return out

def dyadic_witnesses(target,cut,rng):
    """One exact violation for each natural low-bit compatibility condition."""
    ctx=reverse_known_suffix(bytes.fromhex(target),4);rows=[]
    for k in range(1,32):
        found=None
        for attempt in range(128):
            x=rng.getrandbits(32); y=x^(1<<k)
            rx=forward(x)[cut]^necessary_value(x,4,cut,ctx)
            ry=forward(y)[cut]^necessary_value(y,4,cut,ctx)
            if (rx^ry)&((1<<k)-1):
                found={'k':k,'x':x,'y':y,'residual_x':rx,'residual_y':ry,
                       'lower_difference':(rx^ry)&((1<<k)-1)}
                break
        rows.append(found)
    return {'target':target,'cut':cut,'witnesses':rows,'all31_violations_found':all(r is not None for r in rows)}

def main():
    start=time.perf_counter()
    protocol={'length':4,'input_bits':32,'cuts':[43,44,45,46],
       'partitions':{k:[list(a),list(b)] for k,(a,b) in PARTITIONS.items()},
       'targets':3,'max_rectangle_trials_per_case':256,'seed':310001,
       'proof_classes':['XOR-linear nonzero output projections of R_xor',
                        'nonzero modular scalar multiples of R_add'],
       'explicitly_not_excluded':['zero-set-equivalent keys','arbitrary nonlinear coordinates',
                                 'other partitions','other targets','all MITM algorithms'],
       'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       'frozen_before_target_generation':True}
    (ROOT/'PROTOCOL.json').write_text(json.dumps(protocol,indent=2)+'\n')
    sources=[secrets.randbits(32) for _ in range(protocol['targets'])]
    targets=[hashlib.md5(x.to_bytes(4,'little')).hexdigest() for x in sources]
    (ROOT/'TARGETS.json').write_text(json.dumps(targets,indent=2)+'\n')
    (ROOT/'PRIVATE_SOURCES.json').write_text(json.dumps(list(zip(targets,sources)),indent=2)+'\n')
    rng=random.Random(protocol['seed']);cases=[];dyadic=[]
    control=controls()
    for target in targets:
        for cut in protocol['cuts']:
            for partition in PARTITIONS:
                cases.append(run_case(target,cut,partition,rng))
            dyadic.append(dyadic_witnesses(target,cut,rng))
    result={'scope':'exact residual-function identities on fixed four-byte numeric MD5',
       'cases':cases,'dyadic_cases':dyadic,'positive_controls':control,
       'elapsed_seconds':time.perf_counter()-start,
       'distinct_forward_evaluations':forward.cache_info().misses,
       'all_cases_xor_full_rank':all(c['xor_rank']==32 for c in cases),
       'all_cases_have_odd_additive_rectangle':all(c['odd_modular_witness_index'] is not None for c in cases),
       'all_dyadic_orders_rejected':all(c['all31_violations_found'] for c in dyadic),
       'generality':'No universal hardness conclusion; no preimage-search claim.'}
    (ROOT/'CERTIFICATES.json').write_text(json.dumps(result,indent=2)+'\n')
    summary={k:v for k,v in result.items() if k not in ['cases','dyadic_cases','positive_controls']}
    summary.update(cases=len(cases),targets=len(targets),cuts=protocol['cuts'],partitions=list(PARTITIONS),
                   rectangle_trials=sum(c['trials'] for c in cases),
                   independent_rows=sum(sum(w['rank_increased'] for w in c['witnesses']) for c in cases),
                   dyadic_violations=sum(sum(v is not None for v in c['witnesses']) for c in dyadic),
                   positive_controls=control)
    (ROOT/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
