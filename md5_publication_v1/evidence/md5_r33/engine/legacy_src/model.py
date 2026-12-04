"""Exact MD5 factor construction; no target-source messages used by inference."""
from __future__ import annotations
import sys,hashlib,json,itertools
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'reference'))
from wordgraph import Graph
from hash_models import padding,evaluate_family,scalar_hash
from bitnetwork import BitNetwork

def build_graph(length:int,mode:str='nibble',steps:int=64):
    if not 0 <= length <= 125: raise ValueError('Declared bounded experiment length')
    if mode not in ('nibble','bytes'):raise ValueError(mode)
    op=Graph(32);base=bytes([64 if mode=='nibble' else 0])*length
    p=padding(base,'md5');inputs=[];blocks=[]
    for off in range(0,len(p),64):
        block=[]
        for j in range(off,off+64,4):
            v=int.from_bytes(p[j:j+4],'little')
            free=sum(((15 if mode=='nibble' else 255) if j+k<length else 0) << (8*k) for k in range(4))
            if free:
                name=f'm{j//4}';x=op.var(name,free,v);inputs.append((name,j))
            else:x=op.const(v)
            block.append(x)
        blocks.append(block)
    outs=evaluate_family('md5',op,blocks,length,steps)
    return op,outs,inputs

def values_for(message:bytes,inputs):
    p=padding(message,'md5')
    return {name:int.from_bytes(p[off:off+4],'little') for name,off in inputs}

def message_for(bits,net,inputs,length,mode):
    vals=net.values_from_bits(bits)
    out=bytearray([64 if mode=='nibble' else 0]*length)
    for name,pos in inputs:
        b=vals[name].to_bytes(4,'little');out[pos:min(pos+4,length)]=b[:max(0,min(4,length-pos))]
    return bytes(out)

def primitive_rows(t):
    if t==3:return [(a,1-a) for a in (0,1)]
    if t==4:return [(a,b,c,(a+b+c)&1,(a+b+c)>>1) for a,b,c in itertools.product((0,1),repeat=3)]
    return [(a,b,(a^b) if t==0 else (a&b) if t==1 else (a|b)) for a,b in itertools.product((0,1),repeat=2)]

def canonical_factors(net):
    """Merge repeated variables inside each factor, substitute constants exactly.
    Keep unique assignments only; no repeated weighting of the same assignment.
    """
    factors=[]
    for t,vs in net.constraints:
        if t>=10:raise ValueError('No redundant factors in this study')
        unique=list(dict.fromkeys(v for v in vs if v>=2))
        poss=[]
        for row in primitive_rows(t):
            d={};ok=True
            for v,b in zip(vs,row):
                if v<2 and b!=v:ok=False;break
                if v in d and d[v]!=b:ok=False;break
                d[v]=b
            if ok:poss.append(tuple(d[v] for v in unique))
        poss=sorted(set(poss))
        if not poss:raise ValueError('Empty constant factor')
        if unique:factors.append((unique,poss))
    return factors

def save_network(path,net,outs,target:bytes,extra_fixed=None):
    domains=net.target_domains([(o,int.from_bytes(target[4*j:4*j+4],'little')) for j,o in enumerate(outs)])
    if extra_fixed:
        for v,b in extra_fixed.items():domains[v]&=1<<int(b)
    factors=canonical_factors(net)
    write_factors(path,len(domains),net.input_bits,factors,domains)
    return {'variables':len(domains),'factors':len(factors),'incidences':sum(len(v) for v,_ in factors),'unknown_input_bits':len(net.input_bits),'bytes':Path(path).stat().st_size}

def write_factors(path,nvars,input_bits,factors,domains):
    fixed=[-1 if x==3 else 0 if x==1 else 1 if x==2 else 2 for x in domains]
    with open(path,'w') as f:
        f.write(f'R25FG1 {nvars} {len(factors)} {len(input_bits)}\n')
        f.write(' '.join(map(str,fixed))+'\n');f.write(' '.join(map(str,input_bits))+'\n')
        for vs,rows in factors:
            enc=[sum(b<<j for j,b in enumerate(row)) for row in rows]
            f.write(f'{len(vs)} {len(rows)} '+' '.join(map(str,vs))+' '+' '.join(map(str,enc))+'\n')

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('length',type=int);p.add_argument('digest');p.add_argument('output');p.add_argument('--mode',default='nibble');a=p.parse_args()
    g,o,i=build_graph(a.length,a.mode);n=BitNetwork(g);print(save_network(a.output,n,o,bytes.fromhex(a.digest)))
