"""A small predeclared experiment, not a portfolio of many short timeouts."""
import hashlib,json,secrets,time
from pathlib import Path
from run_case import run

ROOT=Path(__file__).resolve().parent
def save(name,obj):
    (ROOT/name).write_text(json.dumps(obj,indent=2)+'\n')
def target(label,bits):
    x=secrets.randbits(bits)
    public={'label':label,'bits':bits,'length':4,'target_hex':hashlib.md5(x.to_bytes(4,'little')).hexdigest()}
    (ROOT/'private_control').mkdir(exist_ok=True)
    (ROOT/'private_control'/f'{label}.json').write_text(json.dumps({**public,'x':x},indent=2)+'\n')
    save(f'{label}_target.json',public)
    return public
def main():
    started=time.perf_counter()
    policy={'pilot_bits':16,'pilot_modes':['full64','boundary46','filter43'],'pilot_total_seconds_per_case':30,
            'fallback_mode':'boundary46','fallback_reason':'Exact full-MD5 frontier with fewer forward steps; selected a priori when all pilot modes are unknown',
            'confirmation_bits':[24,32],'confirmation_seconds_per_case':60,
            'total_expected_solver_budget_seconds':210,'all_statuses_saved':True}
    save('POLICY.json',policy)
    p=target('pilot16',16);records=[]
    for mode in policy['pilot_modes']:
        r=run(p['target_hex'],p['bits'],mode,30);r['label']='pilot16'
        save(f'pilot16_{mode}.json',r);records.append(r)
        print(json.dumps({k:r[k] for k in ['label','mode','status','total_seconds','x']}),flush=True)
    verified=[r for r in records if r['status']=='VERIFIED']
    selected=min(verified,key=lambda r:r['total_seconds'])['mode'] if verified else policy['fallback_mode']
    save('FREEZE.json',{'mode':selected,'pilot_success':bool(verified),'policy':policy,
        'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ROOT.glob('*.py'))},
        'time_unix':time.time()})
    for bits in policy['confirmation_bits']:
        p=target(f'confirm{bits}',bits)
        r=run(p['target_hex'],bits,selected,60);r['label']=p['label']
        save(f'{p["label"]}_{selected}.json',r);records.append(r)
        print(json.dumps({k:r[k] for k in ['label','mode','status','total_seconds','x']}),flush=True)
    save('SUMMARY.json',{'records':records,'selected_mode':selected,'elapsed_seconds':time.perf_counter()-started,
        'verified_preimages':sum(r['status']=='VERIFIED' for r in records),'general_inverse_found':False,
        'interpretation':'No conclusion of hardness from UNKNOWN. Solver statistics count internal decisions, not enumerated complete inputs.'})
    print('CAMPAIGN_FINISHED',flush=True)

if __name__=='__main__':main()
