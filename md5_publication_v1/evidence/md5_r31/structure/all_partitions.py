"""One full certificate covering every bipartition of 32 original input bits.

This certifies absence of a separable identity for the specified residual and
its output homomorphisms. It says nothing about other zero-set representations.
"""
import hashlib,json,random,secrets,time
from pathlib import Path
from separability import ROOT,MASK,forward,reverse_known_suffix,necessary_value,rank_insert

def main():
    t0=time.perf_counter()
    protocol={'cut':43,'length':4,'input_bits':32,'input_bit_pairs':496,
      'rectangle_trial_limit_per_pair':256,'seed':310003,
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'target_generation':'one fresh random32bit source after this policy file is written',
      'scope':'all bipartitions of the original32bit positions; residual identity only'}
    (ROOT/'ALL_PARTITIONS_PROTOCOL.json').write_text(json.dumps(protocol,indent=2)+'\n')
    source=secrets.randbits(32);target=hashlib.md5(source.to_bytes(4,'little')).hexdigest()
    (ROOT/'ALL_PARTITIONS_TARGET.json').write_text(json.dumps({'target':target,'length':4,'cut':43},indent=2)+'\n')
    (ROOT/'ALL_PARTITIONS_PRIVATE_SOURCE.json').write_text(json.dumps({'target':target,'source':source},indent=2)+'\n')
    del source
    ctx=reverse_known_suffix(bytes.fromhex(target),4);rng=random.Random(protocol['seed'])
    cases=[]
    for i in range(32):
        for j in range(i+1,32):
            basis={};witnesses=[];odd_index=None;trials=0
            while (len(basis)<32 or odd_index is None) and trials<256:
                trials+=1
                base=rng.getrandbits(32)&~((1<<i)|(1<<j))
                xs=[base,base^(1<<i),base^(1<<j),base^(1<<i)^(1<<j)]
                q=[forward(x)[43] for x in xs]
                b=[necessary_value(x,4,43,ctx) for x in xs]
                rx=[a^bb for a,bb in zip(q,b)]
                ra=[(a-bb)&MASK for a,bb in zip(q,b)]
                dx=rx[0]^rx[1]^rx[2]^rx[3]
                da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
                increased=rank_insert(basis,dx)
                odd=(da&1) and odd_index is None
                if increased or odd:
                    witnesses.append({'base':base,'x':xs,'q':q,'b':b,'residual_xor':rx,
                      'residual_add':ra,'difference_xor':dx,'difference_add':da,
                      'rank_increased':increased,'rank_after':len(basis)})
                    if odd:odd_index=len(witnesses)-1
            cases.append({'i':i,'j':j,'trials':trials,'rank':len(basis),
              'odd_witness_index':odd_index,'witnesses':witnesses})
    full=all(c['rank']==32 and c['odd_witness_index'] is not None for c in cases)
    result={'target':target,'cut':43,'input_bits':32,'cases':cases,'certified':full,
      'elapsed_seconds':time.perf_counter()-t0,'forward_evaluations':forward.cache_info().misses,
      'nontrivial_unordered_bipartitions_covered':(2**31-1) if full else None,
      'balanced16_16_unordered_bipartitions_covered':300540195 if full else None,
      'scope':'only separability identities of the named residual under XOR-linear or modular-scalar output maps',
      'not_proved':'no arbitrary MITM exclusion, no zero-set-equivalent key exclusion, no MD5 hardness theorem'}
    (ROOT/'ALL_PARTITIONS_CERTIFICATES.json').write_text(json.dumps(result,indent=2)+'\n')
    summary={k:v for k,v in result.items() if k!='cases'}
    summary.update(input_bit_pairs=len(cases),full_rank_pairs=sum(c['rank']==32 for c in cases),
       pairs_with_odd_rectangle=sum(c['odd_witness_index'] is not None for c in cases),
       trials=sum(c['trials'] for c in cases),independent_rows=sum(c['rank'] for c in cases))
    (ROOT/'ALL_PARTITIONS_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
