"""A scalar zero equation exactly equivalent to the full four-byte MD5 target.

The coordinate change is bijective. This encoding does not claim to solve the
equation or to reduce its unknown domain.
"""
import hashlib,json,random,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'reference'))
from md5_model import MASK,IV,K,S,G,rol,phi,reverse_known_suffix,necessary_value
from nonlinear_coordinates import encode,decode

def equation(z,target,coordinate='q1'):
    x=decode(z,coordinate)
    q={-3:IV[0],-2:IV[3],-1:IV[2],0:IV[1]}
    if coordinate=='q1':q[1]=z;start=1
    else:start=0
    words=[x,128]+[0]*12+[32,0]
    for i in range(start,46):
        q[i+1]=(q[i]+rol(q[i-3]+phi(i,q[i],q[i-1],q[i-2])+words[G[i]]+K[i],S[i]))&MASK
    ctx=reverse_known_suffix(bytes.fromhex(target),4)
    return sum((q[i]^necessary_value(x,4,i,ctx))<<(32*(i-43)) for i in range(43,47))

def main():
    rng=random.Random(320321);checks=0;positives=0
    for target,source in json.loads((ROOT/'PRIVATE_SOURCES.json').read_text()):
        for name in ['q1','translated','rotated_sum','affine_rotate']:
            for x in [source]+[rng.getrandbits(32) for _ in range(256)]:
                value=equation(encode(x,name),target,name)
                actual=hashlib.md5(x.to_bytes(4,'little')).hexdigest()==target
                assert (value==0)==actual
                checks+=1;positives+=actual
    out={'status':'PASS','full_MD5_equivalence_checks':checks,'planted_positive_checks':positives,
      'domain':'exactly four bytes, unsigned32 little-endian',
      'logical_proof':'Four state words at step46 agree; all later fixed-message steps are bijections on the state.',
      'equation_is_a_solver':False,'input_domain_reduced':False}
    (ROOT/'EQUATION_AUDIT.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
