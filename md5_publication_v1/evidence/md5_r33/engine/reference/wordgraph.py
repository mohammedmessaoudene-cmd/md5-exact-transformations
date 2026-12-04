"""Exact word-level SSA graph with conservative bidirectional constant propagation.
All rules are consequences of bijective unary/add/xor operations. Not a hash inverse.
"""
from __future__ import annotations
from dataclasses import dataclass
from collections import deque
from functools import reduce

@dataclass(frozen=True)
class W:
    g: 'Graph'
    i: int
    def __add__(self,b):return self.g.op('add',self,self.g.coerce(b))
    __radd__=__add__
    def __sub__(self,b):return self.g.op('sub',self,self.g.coerce(b))
    def __rsub__(self,b):return self.g.coerce(b).__sub__(self)
    def __xor__(self,b):return self.g.op('xor',self,self.g.coerce(b))
    __rxor__=__xor__
    def __and__(self,b):return self.g.op('and',self,self.g.coerce(b))
    __rand__=__and__
    def __or__(self,b):return self.g.op('or',self,self.g.coerce(b))
    __ror__=__or__
    def __invert__(self):return self.g.op('not',self)

class Graph:
    def __init__(self,width:int):
        self.width=width;self.mask=(1<<width)-1
        self.nodes=[];self.cache={};self.variables={};self.known={};self.domains={};self.chi_rows=[]
    def const(self,v):
        v=int(v)&self.mask;key=('const',v)
        if key not in self.cache:
            i=len(self.nodes);self.nodes.append(('const',(),v));self.cache[key]=i;self.known[i]=v
        return W(self,self.cache[key])
    def coerce(self,v):
        if isinstance(v,W):
            if v.g is not self:raise ValueError('mixed graphs')
            return v
        return self.const(v)
    def var(self,name:str,free_mask=None,fixed=0):
        if name in self.variables:raise ValueError('duplicate variable')
        i=len(self.nodes);self.nodes.append(('var',(),name));self.variables[name]=i
        if free_mask is not None:self.domains[i]=(int(free_mask),int(fixed))
        return W(self,i)
    def calc(self,op,v,p=0):
        m=self.mask;w=self.width
        if op=='add':return (v[0]+v[1])&m
        if op=='sub':return (v[0]-v[1])&m
        if op=='xor':return v[0]^v[1]
        if op=='and':return v[0]&v[1]
        if op=='or':return v[0]|v[1]
        if op=='not':return (~v[0])&m
        if op=='shr':return v[0]>>p
        if op=='rol':return ((v[0]<<p)|(v[0]>>(w-p)))&m if p else v[0]
        raise ValueError(op)
    def op(self,op,*args,p=0):
        ids=tuple(self.coerce(a).i for a in args)
        if all(i in self.known for i in ids):return self.const(self.calc(op,[self.known[i] for i in ids],p))
        if op in ('add','xor','and','or'):ids=tuple(sorted(ids))
        if len(ids)==2:
            a,b=ids
            if a==b:
                if op in ('xor','sub'):return self.const(0)
                if op in ('and','or'):return W(self,a)
            for j,k in ((a,b),(b,a)):
                if j in self.known:
                    v=self.known[j]
                    if op in ('add','xor','or') and v==0:return W(self,k)
                    if op=='and' and v==self.mask:return W(self,k)
                    if op=='and' and v==0:return self.const(0)
                    if op=='or' and v==self.mask:return self.const(self.mask)
        key=(op,ids,p)
        if key not in self.cache:
            self.cache[key]=len(self.nodes);self.nodes.append(key)
        return W(self,self.cache[key])
    def rol(self,x,s):return self.op('rol',self.coerce(x),p=s%self.width)
    def ror(self,x,s):return self.rol(x,-s)
    def shr(self,x,s):return self.op('shr',self.coerce(x),p=s)
    def evaluate(self,inputs:dict[str,int]):
        vals=[]
        for op,args,p in self.nodes:
            if op=='const':v=p
            elif op=='var':v=inputs[p]&self.mask
            else:v=self.calc(op,[vals[i] for i in args],p)
            vals.append(v)
        return vals
    def propagate(self,outputs:list[tuple[W,int]]):
        vals=dict(self.known); rules={}; q=deque(); depend=[[] for _ in self.nodes]
        def put(i,v,rule):
            v&=self.mask
            if i in vals:
                if vals[i]!=v:raise ValueError('Contradiction in exact propagation')
            else:vals[i]=v;rules[rule]=rules.get(rule,0)+1;q.append(i)
        for j,(op,args,p) in enumerate(self.nodes):
            if args:
                depend[j].append(j)
                for k in set(args):depend[k].append(j)
        for o,v in outputs:put(o.i,v,'target')
        q.extend(self.known.keys());checks=0
        for ins,outs in self.chi_rows:
            for j in outs:depend[j].append(('chi',ins,outs))
        while q:
            node=q.popleft()
            for i in depend[node]:
                if isinstance(i,tuple):
                    _,ins,outs=i
                    if all(j in vals for j in outs):
                        c=[vals[j] for j in outs];a=list(c)
                        for t in range(6):
                            x=3*t%5;a[x]=(c[x]^(a[(x+2)%5]&~c[(x+1)%5]))&self.mask
                        for j,v in zip(ins,a):put(j,v,'inverse_chi')
                    continue
                op,args,p=self.nodes[i];checks+=1
                missing=[k for k in set(args) if k not in vals]
                if not missing:
                    put(i,self.calc(op,[vals[k] for k in args],p),'forward')
                elif i in vals and len(missing)==1:
                    u=missing[0];y=vals[i]
                    if op=='rol':put(u,self.calc('rol',[y],(-p)%self.width),'inverse_rotation')
                    elif op=='not':put(u,y^self.mask,'inverse_not')
                    elif len(args)==2 and args[0]!=args[1]:
                        a,b=args;other=b if u==a else a
                        if op=='add':put(u,y-vals[other],'inverse_add')
                        elif op=='sub':put(u,y+vals[b] if u==a else vals[a]-y,'inverse_sub')
                        elif op=='xor':put(u,y^vals[other],'inverse_xor')
        return vals,dict(rules=rules,checks=checks,inferred=len(vals)-len(self.known),known_initial=len(self.known),total_nodes=len(self.nodes))
    def smt(self,outputs:list[tuple[W,int]],opt:bool=False):
        vals,stats=self.propagate(outputs) if opt else (dict(self.known),{})
        root_domains={};root_receipts=[]
        if opt:
            from rotation_plugin import discover
            root_domains,root_receipts=discover(self,vals)
            singles=[(W(self,i),vv[0]) for i,vv in root_domains.items() if len(vv)==1]
            if singles:vals,stats=self.propagate(outputs+singles)
        stats['rotation_plugin']=root_receipts
        w=self.width;lines=['(set-logic QF_BV)'];eq=0
        def lit(x):return f'(_ bv{x&self.mask} {w})'
        def nm(i):return lit(vals[i]) if i in vals else f'n{i}'
        for i,(op,args,p) in enumerate(self.nodes):
            if i in vals:
                # A known OUTPUT does not erase the equation constraining its unknown inputs!
                if not args or all(j in vals for j in args):continue
            else:
                lines.append(f'(declare-const n{i} (_ BitVec {w}))')
            if op=='var':continue
            a=[nm(k) for k in args]
            if op=='rol':ex=f'((_ rotate_left {p}) {a[0]})'
            elif op=='shr':ex=f'(bvlshr {a[0]} {lit(p)})'
            elif op=='not':ex=f'(bvnot {a[0]})'
            else:ex=f'(bv{op} {a[0]} {a[1]})'
            lines.append(f'(assert (= {nm(i)} {ex}))');eq+=1
        for i,(free,fixed) in self.domains.items():
            lines.append(f'(assert (= (bvand {nm(i)} {lit(self.mask^free)}) {lit(fixed)}))')
        for i,rr in root_domains.items():
            literals=[f'(= {nm(i)} {lit(v)})' for v in rr]
            lines.append('(assert '+('false' if not rr else literals[0] if len(rr)==1 else '(or '+' '.join(literals)+')')+')')
        for out,val in outputs:lines.append(f'(assert (= {nm(out.i)} {lit(val)}))')
        # Explicit aliases expose only user-level variables in the parsed model.
        for name,i in self.variables.items():
            lines.append(f'(declare-const {name} (_ BitVec {w}))')
            lines.append(f'(assert (= {name} {nm(i)}))')
        return '\n'.join(lines)+'\n',dict(stats,live_equations=eq,live_nodes=len(self.nodes)-len(vals))

class Numeric:
    def __init__(self,width):self.width=width;self.mask=(1<<width)-1
    def const(self,v):return v&self.mask
    def rol(self,x,s):
        s%=self.width;x&=self.mask
        return ((x<<s)|(x>>(self.width-s)))&self.mask if s else x
    def ror(self,x,s):return self.rol(x,-s)
    def shr(self,x,s):return (x&self.mask)>>s

def word(x,op):return x&op.mask if isinstance(x,int) else x
