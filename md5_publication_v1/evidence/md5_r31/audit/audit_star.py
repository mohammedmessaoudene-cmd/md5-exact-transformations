"""Third-party replay of the compact star sufficient for every bipartition."""
import hashlib,json,time
from pathlib import Path
from audit_certificates import forward,backward,rank_low_pivot,MASK

ROOT=Path(__file__).resolve().parents[1]
def main():
    start=time.perf_counter();p=ROOT/'structure'/'COMPACT_STAR_CERTIFICATE.json'
    cert=json.loads(p.read_text());pairs=[];rectangles=0
    assert cert['cut']==43 and cert['input_bits']==32
    for c in cert['cases']:
        assert c['i']==0 and c['j'] in range(1,32)
        rows=[];odd=[]
        for index,w in enumerate(c['witnesses']):
            base=w['base'];assert not (base&(1<<c['i']) or base&(1<<c['j']))
            xs=[base,base^(1<<c['i']),base^(1<<c['j']),base^(1<<c['i'])^(1<<c['j'])]
            assert xs==w['x']
            q=[forward(x)[43][1] for x in xs]
            b=[backward(cert['target'],x,43) for x in xs]
            assert q==w['q'] and b==w['b']
            rx=[a^bb for a,bb in zip(q,b)];ra=[(a-bb)&MASK for a,bb in zip(q,b)]
            dx=rx[0]^rx[1]^rx[2]^rx[3];da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
            assert dx==w['difference_xor'] and da==w['difference_add']
            rows.append(dx)
            if da&1:odd.append(index)
            rectangles+=1
        assert rank_low_pivot(rows)==32 and c['odd_witness_index'] in odd
        pairs.append((c['i'],c['j']))
    assert sorted(pairs)==[(0,j) for j in range(1,32)]
    # Every nonempty proper cut separates bit0 from some j; thus this
    # connected graph guarantees one crossing certified edge for every cut.
    out={'status':'PASS','target':cert['target'],'cut':43,'star_edges_replayed':len(pairs),
         'retained_rectangles_replayed':rectangles,'certificate_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
         'unordered_nontrivial_bipartitions_covered_by_theorem':2**31-1,
         'partition_count_is_not_number_of_numeric_experiments':True,
         'scope':'XOR-linear and modular-scalar residual identities only, for one target and cut43',
         'elapsed_seconds':time.perf_counter()-start}
    Path(__file__).with_name('STAR_AUDIT.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
