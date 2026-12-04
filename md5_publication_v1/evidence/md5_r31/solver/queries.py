"""Exact SMT models of fixed-four-byte standard MD5, plus R30 filter models."""
import sys,struct
from pathlib import Path
R30=Path(__file__).resolve().parents[2]/'md5_r30'/'src'
sys.path.insert(0,str(R30))
from md5_model import K,S,G,IV,reverse_known_suffix

def bv(x):return f'#x{x&0xffffffff:08x}'
def add(*x):
    z=x[0]
    for a in x[1:]:z=f'(bvadd {z} {a})'
    return z
def op(o,*x):
    z=x[0]
    for a in x[1:]:z=f'({o} {z} {a})'
    return z
def phi(i,b,c,d):
    if i<16:return f'(bvor (bvand {b} {c}) (bvand (bvnot {b}) {d}))'
    if i<32:return f'(bvor (bvand {b} {d}) (bvand {c} (bvnot {d})))'
    if i<48:return op('bvxor',b,c,d)
    return f'(bvxor {c} (bvor {b} (bvnot {d})))'

def query(target,bits,mode,fixed_x=None):
    if mode not in ('full64','boundary46','filter43'):raise ValueError(mode)
    if bits not in range(1,33):raise ValueError(bits)
    q={-3:bv(IV[0]),-2:bv(IV[3]),-1:bv(IV[2]),0:bv(IV[1])}
    lines=['(set-logic QF_BV)',f'(declare-fun x () (_ BitVec {bits}))']
    m0='x' if bits==32 else f'((_ zero_extend {32-bits}) x)'
    words=[m0,bv(128)]+[bv(0)]*12+[bv(32),bv(0)]
    stop={'full64':64,'boundary46':46,'filter43':43}[mode]
    for i in range(stop):
        name=f'q{i+1}'
        value=add(q[i-3],phi(i,q[i],q[i-1],q[i-2]),words[G[i]],bv(K[i]))
        value=add(q[i],f'((_ rotate_left {S[i]}) {value})')
        lines += [f'(declare-fun {name} () (_ BitVec 32))',f'(assert (= {name} {value}))']
        q[i+1]=name
    if mode=='full64':
        h=struct.unpack('<4I',bytes.fromhex(target))
        for qi,hv,iv in zip([61,64,63,62],h,IV):lines.append(f'(assert (= q{qi} {bv(hv-iv)}))')
    else:
        c=reverse_known_suffix(bytes.fromhex(target),4)
        b45=f'(bvsub {bv(c["c49"])} {m0})'
        b44=f'(bvsub {bv(c["a48"])} (bvxor {bv(c["b48"])} {b45}))'
        b43=f'(bvsub {bv(c["a47"])} {op("bvxor",bv(c["q46"]),b45,b44)})'
        values={43:b43,44:b44,45:b45,46:bv(c['q46'])}
        for i in ([43] if mode=='filter43' else [43,44,45,46]):lines.append(f'(assert (= q{i} {values[i]}))')
    if fixed_x is not None:lines.append(f'(assert (= x (_ bv{fixed_x} {bits})))')
    return '\n'.join(lines)+'\n'
