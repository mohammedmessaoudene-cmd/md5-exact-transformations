"""Minimal bindings to the installed Z3 C API; no Python package required.
Source API reference: https://z3prover.github.io/api/html/group__capi.html
"""
import ctypes as C
import ctypes.util
import time

P=C.c_void_p; U=C.c_uint; S=C.c_char_p
lib=C.CDLL(ctypes.util.find_library('z3'))
def bind(name,restype,*args):
    f=getattr(lib,name);f.restype=restype;f.argtypes=list(args);return f
mkconfig=bind('Z3_mk_config',P)
delconfig=bind('Z3_del_config',None,P)
mkctx=bind('Z3_mk_context',P,P)
delctx=bind('Z3_del_context',None,P)
sym=bind('Z3_mk_string_symbol',P,P,S)
mklogic=bind('Z3_mk_solver_for_logic',P,P,P)
sinc=bind('Z3_solver_inc_ref',None,P,P)
sdec=bind('Z3_solver_dec_ref',None,P,P)
parse=bind('Z3_solver_from_string',None,P,P,S)
mkparams=bind('Z3_mk_params',P,P)
pinc=bind('Z3_params_inc_ref',None,P,P)
pdec=bind('Z3_params_dec_ref',None,P,P)
psetu=bind('Z3_params_set_uint',None,P,P,P,U)
setparams=bind('Z3_solver_set_params',None,P,P,P)
check=bind('Z3_solver_check',C.c_int,P,P)
reason=bind('Z3_solver_get_reason_unknown',S,P,P)
getmodel=bind('Z3_solver_get_model',P,P,P)
minc=bind('Z3_model_inc_ref',None,P,P)
mdec=bind('Z3_model_dec_ref',None,P,P)
bvsort=bind('Z3_mk_bv_sort',P,P,U)
const=bind('Z3_mk_const',P,P,P,P)
evalmodel=bind('Z3_model_eval',C.c_bool,P,P,P,C.c_bool,C.POINTER(P))
uint64=bind('Z3_get_numeral_uint64',C.c_bool,P,P,C.POINTER(C.c_uint64))
stats=bind('Z3_solver_get_statistics',P,P,P)
statsstr=bind('Z3_stats_to_string',S,P,P)
version=bind('Z3_get_full_version',S)

class Solver:
    def __init__(self,smt,bits):
        t=time.perf_counter();cfg=mkconfig();self.ctx=mkctx(cfg);delconfig(cfg)
        self.solver=mklogic(self.ctx,sym(self.ctx,b'QF_BV'));sinc(self.ctx,self.solver)
        parse(self.ctx,self.solver,smt.encode());self.bits=bits
        self.parse_seconds=time.perf_counter()-t
    def add(self,smt):parse(self.ctx,self.solver,smt.encode())
    def solve(self,millis):
        p=mkparams(self.ctx);pinc(self.ctx,p)
        psetu(self.ctx,p,sym(self.ctx,b'timeout'),max(1,int(millis)))
        psetu(self.ctx,p,sym(self.ctx,b'random_seed'),31)
        setparams(self.ctx,self.solver,p);pdec(self.ctx,p)
        t=time.perf_counter();status=check(self.ctx,self.solver);elapsed=time.perf_counter()-t
        result={'status':{1:'SAT',-1:'UNSAT',0:'UNKNOWN'}[status],'solver_seconds':elapsed,
                'statistics':statsstr(self.ctx,stats(self.ctx,self.solver)).decode()}
        if status==0:result['reason']=reason(self.ctx,self.solver).decode()
        if status==1:
            m=getmodel(self.ctx,self.solver);minc(self.ctx,m)
            x=const(self.ctx,sym(self.ctx,b'x'),bvsort(self.ctx,self.bits))
            val=P();assert evalmodel(self.ctx,m,x,True,C.byref(val))
            number=C.c_uint64();assert uint64(self.ctx,val,C.byref(number))
            result['x']=number.value;mdec(self.ctx,m)
        return result
    def close(self):
        sdec(self.ctx,self.solver);delctx(self.ctx)

if __name__=='__main__':
    s=Solver('(declare-fun x () (_ BitVec 16))\n(assert (= (bvmul x #x0003) #x0015))',16)
    r=s.solve(1000);assert r['x']==7;print(version().decode(),r);s.close()
