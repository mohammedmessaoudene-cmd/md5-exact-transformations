"""Validation only: known witnesses and deliberately wrong targets.

These tests are not counted as searches or discovered preimages.
"""
import hashlib,json,random,time
from pathlib import Path
from queries import query
from native_z3 import Solver

def main():
    started=time.perf_counter();rng=random.Random(3104);records=[]
    for bits in [16,24,32]:
        x=rng.getrandbits(bits);d=hashlib.md5(x.to_bytes(4,'little')).digest()
        bad=bytes([d[0]^1])+d[1:]
        for mode in ['full64','boundary46','filter43']:
            for target,expected in [(d.hex(),'SAT'),(bad.hex(),'UNSAT')]:
                s=Solver(query(target,bits,mode,fixed_x=x),bits);r=s.solve(1000);s.close()
                assert r['status']==expected,(bits,mode,x,target,r)
                records.append({'bits':bits,'mode':mode,'known_x':x,'target':target,'expected':expected,'obtained':r['status']})
    s=Solver('(declare-fun x () (_ BitVec 16))\n(assert (= (bvand x #x000f) #x0007))',16)
    first=s.solve(1000)['x'];s.add(f'(assert (distinct x (_ bv{first} 16)))')
    second=s.solve(1000)['x'];s.close()
    assert first!=second and first&15==second&15==7
    receipt={'status':'PASS','known_witness_and_wrong_target_checks':len(records),'checks':records,
        'model_blocking_control':{'first':first,'second':second,'distinct':True},
        'elapsed_seconds':time.perf_counter()-started,
        'not_inversion_experiments':True}
    Path(__file__).with_name('MODEL_AUDIT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps({k:v for k,v in receipt.items() if k!='checks'},indent=2))

if __name__=='__main__':main()
