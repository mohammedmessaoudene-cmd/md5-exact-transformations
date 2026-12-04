"""Independent replay of the root branch's dependency and pruning witnesses."""
import hashlib,json,time
from pathlib import Path
from audit_certificates import forward,backward,MASK

ROOT=Path(__file__).resolve().parents[1]

def residual(target,x,cut):
    return (forward(x)[cut][1]-backward(target,x,cut))&MASK

def lift(f,width,target=0):
    active={0};calls=0
    for k in range(1,width+1):
        possible=active|{a+(1<<(k-1)) for a in active}
        active={a for a in possible if f(a)%2**k==target%2**k}
        calls+=len(possible)
        if not active:break
    return sorted(active),calls

def independent_feistel(x):
    a,b=divmod(x,65536)
    for round_index in range(6):
        t=(40503*b+0x9e37+7919*round_index)%65536
        r1=(32*t+t//2048)%65536
        r2=(b//8+8192*b)%65536
        a,b=b,a^(r1^r2)
    return 65536*a+b

def verify_graph(cert,fn):
    pairs=0;edges=0
    for row in cert['rows']:
        bit=row['input_bit'];cover=0
        for w in row['witnesses']:
            x,y=w['x'],w['x_prime']
            assert x^y==1<<bit
            a,b=fn(x),fn(y)
            assert a==w['value'] and b==w['value_prime']
            assert a^b==w['output_xor']
            cover|=a^b;pairs+=1
        assert cover==row['covered_output_bits']==MASK
        edges+=cover.bit_count()
    assert edges==1024
    return pairs,edges

def main():
    start=time.perf_counter();p=ROOT/'rootlab'/'DEPENDENCE_CERTIFICATES.json'
    cases=json.loads(p.read_text());rows=[]
    for c in cases:
        f=lambda x:residual(c['target_hex'],x,c['cut'])
        pairs,edges=verify_graph(c['certificate'],f)
        w=c['first_invalid_true_prefix'];x=w['true_root'];k=w['k']
        assert hashlib.md5(x.to_bytes(4,'little')).hexdigest()==c['target_hex']
        assert f(x)==0
        assert w['truncated_prefix']==x%2**k
        assert f(x%2**k)%2**k==w['residual_low_k_bits']!=0
        assert all(f(x%2**j)%2**j==0 for j in range(1,k))
        candidates,calls=lift(f,32)
        assert candidates==c['naive_lifting']['candidates']
        assert calls==c['naive_lifting']['calls'] and x not in candidates
        rows.append({'target':c['target_hex'],'cut':c['cut'],'pairs_replayed':pairs,'edges':edges,
                     'first_invalid_prefix_bits':k,'naive_calls':calls,'true_preimage_lost':True})
    controls=json.loads((ROOT/'rootlab'/'POSITIVE_LIFTING_CONTROLS.json').read_text())
    for c in controls:
        width=c['bits'];f=lambda z:(3*z+1)%2**width
        candidates,calls=lift(f,width,c['target'])
        assert candidates==[c['x']] and calls==c['function_calls']==2*width
    dense=json.loads((ROOT/'rootlab'/'DENSE_EASY_CONTROL.json').read_text())
    dense_pairs,dense_edges=verify_graph(dense['graph'],independent_feistel)
    # Invertibility of Feistel is algebraic: (a,b)->(b,a xor F(b)) has
    # inverse (c,d)->(d xor F(c),c), whatever the round function.
    receipt={'status':'PASS','certificate_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
        'md5_cases_replayed':len(rows),'dependency_edges_replayed':sum(r['edges'] for r in rows),
        'retained_dependency_pairs_replayed':sum(r['pairs_replayed'] for r in rows),
        'known_true_preimages_discarded_by_unsound_lifting':sum(r['true_preimage_lost'] for r in rows),
        'positive_lifting_cases_replayed':len(controls),'dense_easy_control_edges':dense_edges,
        'dense_easy_control_retained_pairs':dense_pairs,'results':rows,
        'elapsed_seconds':time.perf_counter()-start,
        'scope':'Excludes direct prefix lifting and triangularity by bit permutations for these residual functions; no general hardness bound.'}
    Path(__file__).with_name('LIFTING_AUDIT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({k:v for k,v in receipt.items() if k!='results'},indent=2))

if __name__=='__main__':main()
