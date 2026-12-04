"""Same target-only runner, replacing only the Z3 compilation pipeline."""
import json,argparse
from pathlib import Path
import run_case
from tactic_solver import TacticSolver
run_case.Solver=TacticSolver

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('target');p.add_argument('--bits',type=int,required=True)
    p.add_argument('--mode',choices=['full64','boundary46','filter43'],default='boundary46')
    p.add_argument('--seconds',type=float,default=30);p.add_argument('--output',required=True)
    a=p.parse_args();r=run_case.run(a.target,a.bits,a.mode,a.seconds)
    r['pipeline']='simplify -> bit-blast -> sat; no solve-eqs'
    Path(a.output).write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
