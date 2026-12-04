"""Alternative compiler retaining word equalities until bit blasting.

This deliberately omits solve-eqs, whose substitutions can enlarge downstream
rewriting. It uses the same exact SMT equations as the original experiment.
"""
import time
import native_z3 as z
mk_tactic=z.bind('Z3_mk_tactic',z.P,z.P,z.S)
tinc=z.bind('Z3_tactic_inc_ref',None,z.P,z.P)
tdec=z.bind('Z3_tactic_dec_ref',None,z.P,z.P)
and_then=z.bind('Z3_tactic_and_then',z.P,z.P,z.P,z.P)
solver_from_tactic=z.bind('Z3_mk_solver_from_tactic',z.P,z.P,z.P)

class TacticSolver(z.Solver):
    def __init__(self,smt,bits):
        start=time.perf_counter();cfg=z.mkconfig();self.ctx=z.mkctx(cfg);z.delconfig(cfg)
        tactics=[]
        for name in [b'simplify',b'bit-blast',b'sat']:
            t=mk_tactic(self.ctx,name);tinc(self.ctx,t);tactics.append(t)
        t=and_then(self.ctx,tactics[0],tactics[1]);tinc(self.ctx,t);tactics.append(t)
        composed=and_then(self.ctx,tactics[3],tactics[2]);tinc(self.ctx,composed);tactics.append(composed)
        self.solver=solver_from_tactic(self.ctx,composed);z.sinc(self.ctx,self.solver)
        for t in reversed(tactics):tdec(self.ctx,t)
        z.parse(self.ctx,self.solver,smt.encode());self.bits=bits
        self.parse_seconds=time.perf_counter()-start

if __name__=='__main__':
    s=TacticSolver('(declare-fun x () (_ BitVec 16))\n(assert (= (bvmul x #x0003) #x0015))',16)
    r=s.solve(1000);assert r['x']==7;print(r);s.close()
