"""Target-only solver runner. Source preimage is not accepted or read."""
import hashlib,json,sys,time
from pathlib import Path
from queries import query
from native_z3 import Solver,version

def run(target,bits,mode,budget_seconds):
    start=time.perf_counter();smt=query(target,bits,mode)
    solver=Solver(smt,bits)
    prep=time.perf_counter()-start
    attempts=[];found=None;status='UNKNOWN';reason=None
    # Full budget includes query construction, parsing and all refinements.
    while time.perf_counter()-start<budget_seconds:
        millis=1000*(budget_seconds-(time.perf_counter()-start))
        result=solver.solve(millis);attempts.append(result)
        if result['status']!='SAT':status=result['status'];reason=result.get('reason');break
        x=result['x'];valid=hashlib.md5(x.to_bytes(4,'little')).hexdigest()==target
        result['full_md5_valid']=valid
        if valid:found=x;status='VERIFIED';break
        if mode!='filter43':raise RuntimeError('Invalid model for equivalent full-MD5 constraints')
        solver.add(f'(assert (distinct x (_ bv{x} {bits})))')
        if len(attempts)>=32:reason='refinement cap32';break
    elapsed=time.perf_counter()-start;solver.close()
    return {'target_hex':target,'input_bits':bits,'input_bytes':4,'mode':mode,'budget_seconds':budget_seconds,
        'prep_seconds':prep,'total_seconds':elapsed,'status':status,'reason':reason,'x':found,
        'attempts':attempts,'smt_sha256':hashlib.sha256(smt.encode()).hexdigest(),'smt_bytes':len(smt.encode()),
        'z3_version':version().decode(),'enumeration_loop':False}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('target');p.add_argument('--bits',type=int,required=True)
    p.add_argument('--mode',choices=['full64','boundary46','filter43'],required=True)
    p.add_argument('--seconds',type=float,default=60);p.add_argument('--output')
    a=p.parse_args();r=run(a.target,a.bits,a.mode,a.seconds)
    if a.output:Path(a.output).write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
