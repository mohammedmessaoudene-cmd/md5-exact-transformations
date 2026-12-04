"""Exact invertible input coordinates beyond the R31 bit-permutation class.

Certificates concern a named residual's values, not arbitrary alternative
representations of its zero set and not general inversion hardness.
"""
import hashlib,json,random,secrets,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'reference'))
from md5_model import MASK,IV,K,S,G,rol,ror,phi,pad,compression,reverse_known_suffix,necessary_value

C1=0xd76aa477
A=0x9e3779b1;B=0x31415927;AINV=pow(A,-1,2**32)

def encode(x,name):
    if name=='q1':return (IV[1]+rol(x+C1,7))&MASK
    if name=='translated':return (x+C1)&MASK
    if name=='rotated_sum':return rol(x+C1,7)
    if name=='affine_rotate':return rol(A*x+B,11)
    raise ValueError(name)

def decode(z,name):
    if name=='q1':return (ror(z-IV[1],7)-C1)&MASK
    if name=='translated':return (z-C1)&MASK
    if name=='rotated_sum':return (ror(z,7)-C1)&MASK
    if name=='affine_rotate':return (AINV*(ror(z,11)-B))&MASK
    raise ValueError(name)

def forward_from_coordinate(z,name,cut=43):
    x=decode(z,name)
    q={-3:IV[0],-2:IV[3],-1:IV[2],0:IV[1]}
    if name=='q1':q[1]=z;start=1
    else:start=0
    w=[x,128]+[0]*12+[32,0]
    for i in range(start,cut):
        q[i+1]=(q[i]+rol(q[i-3]+phi(i,q[i],q[i-1],q[i-2])+w[G[i]]+K[i],S[i]))&MASK
    return x,q[cut]

def rank_insert(basis,v):
    while v:
        p=v.bit_length()-1
        if p in basis:v^=basis[p]
        else:basis[p]=v;return True
    return False

def certify_star(target,name,seed):
    ctx=reverse_known_suffix(bytes.fromhex(target),4)
    rng=random.Random(seed);edges=[];calls=0
    for j in range(1,32):
        basis={};rows=[];odd_index=None
        for attempt in range(256):
            z=rng.getrandbits(32)&~(1|(1<<j))
            zs=[z,z^1,z^(1<<j),z^1^(1<<j)]
            pairs=[forward_from_coordinate(t,name) for t in zs];calls+=4
            xs=[p[0] for p in pairs];qs=[p[1] for p in pairs]
            bs=[necessary_value(x,4,43,ctx) for x in xs]
            rx=[q^b for q,b in zip(qs,bs)];ra=[(q-b)&MASK for q,b in zip(qs,bs)]
            dx=rx[0]^rx[1]^rx[2]^rx[3];da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
            increased=rank_insert(basis,dx);newodd=odd_index is None and da&1
            if increased or newodd:
                rows.append({'z':zs,'x':xs,'q43':qs,'b43':bs,'xor_difference':dx,'additive_difference':da,'rank_increased':increased})
                if newodd:odd_index=len(rows)-1
            if len(basis)==32 and odd_index is not None:break
        edges.append({'bits':[0,j],'rank':len(basis),'odd_index':odd_index,'trials':attempt+1,'rows':rows})
    return {'target':target,'coordinate':name,'cut':43,'edges':edges,'forward_evaluations':calls,
            'certified_all_bipartitions':all(e['rank']==32 and e['odd_index'] is not None for e in edges)}

def word_prefix(x,steps):
    w=[x,128]+[0]*12+[32,0]
    q={-3:IV[0],-2:IV[3],-1:IV[2],0:IV[1]}
    for i in range(steps):q[i+1]=(q[i]+rol(q[i-3]+phi(i,q[i],q[i-1],q[i-2])+w[G[i]]+K[i],S[i]))&MASK
    return q[steps]

def collision_query(steps):
    def bv(v):return f'#x{v&_MASK:08x}'
    def ff(i,b,c,d):
        if i<16:return f'(bvor (bvand {b} {c}) (bvand (bvnot {b}) {d}))'
        raise ValueError('this small internal collision test is only for first-round steps')
    _MASK=MASK
    lines=['(set-logic QF_BV)','(declare-fun x () (_ BitVec 64))',
       '(define-fun mA () (_ BitVec 32) ((_ extract 31 0) x))',
       '(define-fun mB () (_ BitVec 32) ((_ extract 63 32) x))','(assert (distinct mA mB))']
    finals=[]
    for side in ['A','B']:
        q={-3:bv(IV[0]),-2:bv(IV[3]),-1:bv(IV[2]),0:bv(IV[1])}
        w=['m'+side,bv(128)]+[bv(0)]*12+[bv(32),bv(0)]
        for i in range(steps):
            qi=f'q{side}{i+1}'
            a=f'(bvadd (bvadd (bvadd {q[i-3]} {ff(i,q[i],q[i-1],q[i-2])}) {w[G[i]]}) {bv(K[i])})'
            exp=f'(bvadd {q[i]} ((_ rotate_left {S[i]}) {a}))'
            lines.append(f'(define-fun {qi} () (_ BitVec 32) {exp})');q[i+1]=qi
        finals.append(q[steps])
    lines.append(f'(assert (= {finals[0]} {finals[1]}))')
    return '\n'.join(lines)+'\n'

def main():
    begin=time.perf_counter();names=['q1','translated','rotated_sum','affine_rotate']
    protocol={'coordinates':names,'targets':2,'cut':43,'edges_per_case':31,'max_trials_per_edge':256,
      'scope':'nonlinear bijections of all32bit inputs; exact residual-identity separation only',
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'PROTOCOL.json').write_text(json.dumps(protocol,indent=2)+'\n')
    rng=random.Random(32001);checks=0;tracechecks=0
    for name in names:
        for x in [0,1,2**32-1,2**31]+[rng.getrandbits(32) for _ in range(1024)]:
            z=encode(x,name);assert decode(z,name)==x
            zz=rng.getrandbits(32);assert encode(decode(zz,name),name)==zz
            xx,q43=forward_from_coordinate(z,name)
            _,q=compression(struct.unpack('<16I',pad(x.to_bytes(4,'little'))))
            assert xx==x and q43==q[43]
            if name=='q1':assert z==q[1]
            checks+=2;tracechecks+=1
    sources=[secrets.randbits(32) for _ in range(2)]
    targets=[hashlib.md5(x.to_bytes(4,'little')).hexdigest() for x in sources]
    (ROOT/'PRIVATE_SOURCES.json').write_text(json.dumps(list(zip(targets,sources)),indent=2)+'\n')
    (ROOT/'TARGETS.json').write_text(json.dumps(targets,indent=2)+'\n')
    cases=[]
    for i,target in enumerate(targets):
        for j,name in enumerate(names):
            case=certify_star(target,name,32200+10*i+j);assert case['certified_all_bipartitions']
            cases.append(case)
    (ROOT/'CERTIFICATES.json').write_text(json.dumps(cases,indent=2)+'\n')
    from native_z3 import Solver,version
    collisions=[]
    for step in [2,3,4]:
        smt=collision_query(step);p=ROOT/f'collision_Q{step}.smt2';p.write_text(smt)
        s=Solver(smt,64);r=s.solve(3000);s.close()
        rec={'step':step,'status':r['status'],'seconds':r['solver_seconds'],'query_sha256':hashlib.sha256(smt.encode()).hexdigest()}
        if r['status']=='SAT':
            a=r['x']&MASK;b=r['x']>>32
            va,vb=word_prefix(a,step),word_prefix(b,step)
            assert a!=b and va==vb
            rec.update(x=a,x_prime=b,internal_word=va,verified=True,
              message_md5=hashlib.md5(a.to_bytes(4,'little')).hexdigest(),
              other_message_md5=hashlib.md5(b.to_bytes(4,'little')).hexdigest())
        collisions.append(rec)
    (ROOT/'INTERNAL_NONBIJECTIONS.json').write_text(json.dumps(collisions,indent=2)+'\n')
    summary={'coordinate_inverse_checks':checks,'prefix_trace_checks':tracechecks,'fresh_targets':2,'coordinate_cases':len(cases),
      'all_cases_separation_excluded_in_declared_classes':all(c['certified_all_bipartitions'] for c in cases),
      'certified_star_edges':sum(len(c['edges']) for c in cases),'independent_rectangle_rows':sum(e['rank'] for c in cases for e in c['edges']),
      'forward_evaluations':sum(c['forward_evaluations'] for c in cases),
      'Q1_exact_bijection':True,'Q1_steps_saved_before_residual43':1,
      'unknown_input_bits_before':32,'unknown_coordinate_bits_after':32,
      'collision_results':collisions,'z3_version':version().decode(),'elapsed_seconds':time.perf_counter()-begin,
      'general_inverse_found':False,'inversion_speedup_measured':False,
      'scope_limit':'Excludes stated separable identities after four explicit coordinate maps, for two targets. No all-coordinate or zero-set impossibility claim.'}
    (ROOT/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
