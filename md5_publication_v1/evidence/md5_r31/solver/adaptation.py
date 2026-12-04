"""Cost-motivated second cycle, after the original campaign has completed."""
import hashlib,json,re,secrets,time
from pathlib import Path
import run_case
from tactic_solver import TacticSolver

ROOT=Path(__file__).resolve().parent
def save(n,o):(ROOT/n).write_text(json.dumps(o,indent=2)+'\n')
def vars_of(r):
    match=re.search(r':sat-mk-var\s+(\d+)',r['attempts'][-1]['statistics'])
    return int(match.group(1)) if match else None
def main():
    policy={'motivation':'QF_BV pilot created161759SATvariables for boundary46; test omission of solve-eqs',
        'pilot':'same16bit target, boundary46,30s','fresh32_trigger':'at least2x fewer SATvariables, or verified pilot',
        'fresh32_seconds':60,'maximum_additional_budget_seconds':90}
    save('ADAPTATION_POLICY.json',policy)
    start=time.perf_counter()
    while not (ROOT/'SUMMARY.json').exists():
        if time.perf_counter()-start>120:raise RuntimeError('original campaign still running; no concurrent solver benchmark started')
        time.sleep(0.2)
    run_case.Solver=TacticSolver
    p=json.loads((ROOT/'pilot16_target.json').read_text())
    r=run_case.run(p['target_hex'],16,'boundary46',30)
    r['pipeline']='simplify -> bit-blast -> sat';save('adaptive_pilot16.json',r)
    print(json.dumps({'phase':'adaptive_pilot16','status':r['status'],'time':r['total_seconds'],'sat_variables':vars_of(r)}),flush=True)
    old=json.loads((ROOT/'pilot16_boundary46.json').read_text())
    oldvars=vars_of(old);newvars=vars_of(r)
    activate=r['status']=='VERIFIED' or (oldvars is not None and newvars is not None and newvars*2<=oldvars)
    save('ADAPTATION_FREEZE.json',{'old_vars':oldvars,'new_vars':newvars,'fresh32_activated':activate,
        'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.glob('*.py')},'time_unix':time.time()})
    records=[r]
    if activate:
        x=secrets.randbits(32);target=hashlib.md5(x.to_bytes(4,'little')).hexdigest()
        save('adaptive32_target.json',{'target_hex':target,'bits':32,'length':4})
        (ROOT/'private_control'/'adaptive32.json').write_text(json.dumps({'x':x,'target_hex':target},indent=2)+'\n')
        r=run_case.run(target,32,'boundary46',60);r['pipeline']='simplify -> bit-blast -> sat'
        save('adaptive32.json',r);records.append(r)
        print(json.dumps({'phase':'adaptive32','status':r['status'],'time':r['total_seconds'],'sat_variables':vars_of(r)}),flush=True)
    save('ADAPTATION_SUMMARY.json',{'records':records,'verified_preimages':sum(r['status']=='VERIFIED' for r in records),
        'variable_reduction_factor':oldvars/newvars if oldvars and newvars else None,
        'general_inverse_found':False,'lower_encoding_size_is_not_a_resolution_success':True})
    print('ADAPTATION_FINISHED',flush=True)

if __name__=='__main__':main()
