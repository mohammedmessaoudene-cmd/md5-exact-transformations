"""Scalar / word-graph implementations of seven STANDARD complete hashes.
Restricted symbolic search supports one padded block; scalar processing is multiblock.
Sources: RFC 1321, RFC 6234, RFC 7693, Keccak team specifications summary.
Written for research verification, not production cryptography.
"""
from __future__ import annotations
import math,hashlib
from wordgraph import Graph,Numeric,word
from md5_math import K as MK,S as MS,IV as MIV,index as mi

def primes(n):
    a=[];v=2
    while len(a)<n:
        if all(v%p for p in a if p*p<=v):a.append(v)
        v+=1
    return a

def icbrt(n):
    x=1<<((n.bit_length()+2)//3)
    while True:
        y=(2*x+n//(x*x))//3
        if y>=x:
            while (x+1)**3<=n:x+=1
            while x**3>n:x-=1
            return x
        x=y
P=primes(80)
SIV={w:tuple(math.isqrt(p<<(2*w))&((1<<w)-1) for p in P[:8]) for w in (32,64)}
SK={w:tuple(icbrt(p<<(3*w))&((1<<w)-1) for p in P[:(64 if w==32 else 80)]) for w in (32,64)}
SHA1IV=tuple(int(t,16) for t in '67452301 efcdab89 98badcfe 10325476 c3d2e1f0'.split())
SIGMA=[list(map(int,l.split())) for l in '''0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
14 10 4 8 9 15 13 6 1 12 0 2 11 7 5 3
11 8 12 0 5 2 15 13 10 14 3 6 7 1 9 4
7 9 3 1 13 12 11 14 2 6 5 10 4 0 15 8
9 0 5 7 2 4 10 15 14 1 11 12 6 8 3 13
2 12 6 10 0 11 8 3 4 13 7 5 15 14 1 9
12 5 1 15 14 13 4 10 0 7 6 3 9 2 8 11
13 11 7 14 12 1 3 9 5 0 15 4 8 6 2 10
6 15 14 9 11 3 0 8 12 2 13 7 1 4 10 5
10 2 8 4 7 6 1 5 15 11 9 14 3 12 13 0'''.splitlines()]
RC=tuple(int(x,16) for x in '''0000000000000001 0000000000008082 800000000000808a 8000000080008000
000000000000808b 0000000080000001 8000000080008081 8000000000008009
000000000000008a 0000000000000088 0000000080008009 000000008000000a
000000008000808b 800000000000008b 8000000000008089 8000000000008003
8000000000008002 8000000000000080 000000000000800a 800000008000000a
8000000080008081 8000000000008080 0000000080000001 8000000080008008'''.split())
RHO=[[0,36,3,41,18],[1,44,10,45,2],[62,6,43,15,61],[28,55,25,21,56],[27,20,39,8,14]]
FAMILIES=['md5','sha1','sha256','sha512','blake2s','blake2b','sha3_256']

def phi(op,t,b,c,d):
    if t<16:return (b&c)|((~b)&d)
    if t<32:return (b&d)|(c&(~d))
    if t<48:return b^c^d
    return c^(b|(~d))

def md5_block(op,h,m,steps=64):
    a,b,c,d=h
    for t in range(steps):
        old=(a,b,c,d)
        st=(d,word(b+op.rol(a+phi(op,t,b,c,d)+m[mi(t)]+MK[t],MS[t]),op),b,c)
        if isinstance(op,Graph):
            if not hasattr(op,'native_records'):op.native_records=[]
            vals=[a,b,phi(op,t,b,c,d),m[mi(t)],MK[t],st[1]]
            op.native_records.append(('md5',t,tuple(op.coerce(v).i for v in vals),MS[t]))
        a,b,c,d=st
    return [word(x+y,op) for x,y in zip(h,(a,b,c,d))]

def sha1_step(op,st,m,t):
    a,b,c,d,e=st
    f=(b&c)|((~b)&d) if t<20 else b^c^d if t<40 else (b&c)|(b&d)|(c&d) if t<60 else b^c^d
    k=[0x5a827999,0x6ed9eba1,0x8f1bbcdc,0xca62c1d6][t//20]
    result=(word(op.rol(a,5)+f+e+k+m,op),a,op.rol(b,30),c,d)
    if isinstance(op,Graph):
        if not hasattr(op,'native_records'):op.native_records=[]
        vals=[op.rol(a,5),f,e,k,m,result[0]]
        op.native_records.append(('sha1',t,tuple(op.coerce(v).i for v in vals),0))
    return result

def sha1_block(op,h,m,steps=80):
    m=list(m)
    for t in range(16,steps):m.append(op.rol(m[t-3]^m[t-8]^m[t-14]^m[t-16],1))
    st=h
    for t in range(steps):st=sha1_step(op,st,m[t],t)
    return [word(x+y,op) for x,y in zip(h,st)]

def bigsigma(op,x,which):
    rot=((2,13,22),(6,11,25)) if op.width==32 else ((28,34,39),(14,18,41))
    a,b,c=rot[which];return op.ror(x,a)^op.ror(x,b)^op.ror(x,c)

def smallsigma(op,x,which):
    rot=((7,18,3),(17,19,10)) if op.width==32 else ((1,8,7),(19,61,6))
    a,b,c=rot[which];return op.ror(x,a)^op.ror(x,b)^op.shr(x,c)

def sha2_step(op,st,m,t):
    a,b,c,d,e,f,g,h=st
    t1=word(h+bigsigma(op,e,1)+((e&f)^((~e)&g))+SK[op.width][t]+m,op)
    t2=word(bigsigma(op,a,0)+((a&b)^(a&c)^(b&c)),op)
    result=(word(t1+t2,op),a,b,c,word(d+t1,op),e,f,g)
    if isinstance(op,Graph):
        if not hasattr(op,'native_records'):op.native_records=[]
        vals=[t2,h,bigsigma(op,e,1),((e&f)^((~e)&g)),SK[op.width][t],m,result[0]]
        op.native_records.append(('sha2',t,tuple(op.coerce(v).i for v in vals),0))
    return result

def sha2_block(op,h,m,steps=None):
    steps=steps or (64 if op.width==32 else 80);m=list(m)
    for t in range(16,steps):m.append(word(smallsigma(op,m[t-2],1)+m[t-7]+smallsigma(op,m[t-15],0)+m[t-16],op))
    st=h
    for t in range(steps):st=sha2_step(op,st,m[t],t)
    return [word(x+y,op) for x,y in zip(h,st)]

def blake_g(op,st,x,y):
    initial=tuple(st)
    a,b,c,d=st;r=(16,12,8,7) if op.width==32 else (32,24,16,63)
    a=word(a+b+x,op);d=op.ror(d^a,r[0]);c=word(c+d,op);b=op.ror(b^c,r[1])
    a=word(a+b+y,op);d=op.ror(d^a,r[2]);c=word(c+d,op);b=op.ror(b^c,r[3])
    if isinstance(op,Graph):
        if not hasattr(op,'native_records'):op.native_records=[]
        vals=[*initial,x,y,a,b,c,d]
        op.native_records.append(('blake',len(op.native_records),tuple(op.coerce(v).i for v in vals),r))
    return (a,b,c,d)

def blake_block(op,h,m,count,last=True):
    v=list(h)+[op.const(x) for x in SIV[op.width]]
    v[12]=v[12]^(count&op.mask);v[13]=v[13]^(count>>op.width)
    if last:v[14]=~v[14];v[14]=word(v[14],op)
    cols=[(0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)]
    for t in range(10 if op.width==32 else 12):
        s=SIGMA[t%10]
        for j,idx in enumerate(cols):
            st=blake_g(op,[v[k] for k in idx],m[s[2*j]],m[s[2*j+1]])
            for k,x in zip(idx,st):v[k]=x
    return [h[i]^v[i]^v[i+8] for i in range(8)]

def chi(op,row):
    res=[word(row[x]^((~row[(x+1)%5])&row[(x+2)%5]),op) for x in range(5)]
    if isinstance(op,Graph):op.chi_rows.append((tuple(v.i for v in row),tuple(v.i for v in res)))
    return res

def keccak(op,a):
    a=list(a)
    for rc in RC:
        c=[a[x]^a[x+5]^a[x+10]^a[x+15]^a[x+20] for x in range(5)]
        d=[c[(x-1)%5]^op.rol(c[(x+1)%5],1) for x in range(5)]
        b=[op.const(0) for _ in range(25)]
        for x in range(5):
            for y in range(5):b[y+5*((2*x+3*y)%5)]=op.rol(a[x+5*y]^d[x],RHO[x][y])
        a=sum((chi(op,b[5*y:5*y+5]) for y in range(5)),[]);a[0]=a[0]^rc
    return a

def spec(family):
    w=64 if family in ('sha512','blake2b','sha3_256') else 32
    endian='little' if family in ('md5','blake2s','blake2b','sha3_256') else 'big'
    block=136 if family=='sha3_256' else (128 if w==64 else 64)
    return w,endian,block

def padding(data,family):
    w,endian,block=spec(family)
    if family.startswith('blake2'):return data+b'\0'*((-len(data))%block) if data else bytes(block)
    if family=='sha3_256':
        q=block-len(data)%block
        return data+(b'\x86' if q==1 else b'\x06'+bytes(q-2)+b'\x80')
    ll=16 if w==64 else 8
    return data+b'\x80'+bytes((block-ll-1-len(data))%block)+(8*len(data)).to_bytes(ll,endian)

def evaluate_family(family,op,blocks,nbytes,steps=None):
    if family=='md5':h=[op.const(x) for x in MIV]
    elif family=='sha1':h=[op.const(x) for x in SHA1IV]
    elif family=='sha3_256':h=[op.const(0) for _ in range(25)]
    else:
        h=[op.const(x) for x in SIV[op.width]]
        if family.startswith('blake2'):h[0]=h[0]^(0x01010000+op.width)
    count=0;blockbytes=spec(family)[2]
    for j,m in enumerate(blocks):
        if family=='md5':h=md5_block(op,h,m,steps or 64)
        elif family=='sha1':h=sha1_block(op,h,m,steps or 80)
        elif family in ('sha256','sha512'):h=sha2_block(op,h,m,steps)
        elif family.startswith('blake2'):
            count=min(nbytes,count+blockbytes);h=blake_block(op,h,m,count,j==len(blocks)-1)
        elif family=='sha3_256':
            for i,x in enumerate(m):h[i]=h[i]^x
            h=keccak(op,h)
    return h[:4] if family=='sha3_256' else h

def scalar_hash(data:bytes,family:str,steps=None):
    w,endian,block=spec(family);op=Numeric(w);p=padding(data,family);wb=w//8
    blocks=[[int.from_bytes(p[i+j:i+j+wb],endian) for j in range(0,block,wb)] for i in range(0,len(p),block)]
    return b''.join((x&op.mask).to_bytes(wb,endian) for x in evaluate_family(family,op,blocks,len(data),steps))

def graph_hash(family:str,length:int,steps=None):
    """Message bytes all in @..O; exactly 4*length unknown bits. No known prefix."""
    w,endian,block=spec(family);op=Graph(w);wb=w//8
    p=padding(b'@'*length,family)
    if len(p)!=block:raise ValueError('Symbolic full-hash search only one block here')
    m=[];inputs=[]
    for j in range(0,block,wb):
        v=int.from_bytes(p[j:j+wb],endian);free_bytes=bytes(15 if j+k<length else 0 for k in range(wb));free=int.from_bytes(free_bytes,endian)
        if free:
            name=f'm{len(inputs)}';x=op.var(name,free,v);inputs.append((name,j))
        else:x=op.const(v)
        m.append(x)
    outs=evaluate_family(family,op,[m],length,steps)
    return op,outs,inputs

def model_message(values,inputs,family,length):
    w,endian,_=spec(family);p=bytearray(padding(b'@'*length,family))
    for name,pos in inputs:p[pos:pos+w//8]=values[name].to_bytes(w//8,endian)
    return bytes(p[:length])
