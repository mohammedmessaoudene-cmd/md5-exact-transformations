"""Exact MD5 model and inverse-step identities. All arithmetic is modulo 2**32.
The 16-step construction below is an explicitly reduced variant, NOT full MD5.
"""
from __future__ import annotations
import math, struct

MASK=(1<<32)-1
IV=(0x67452301,0xefcdab89,0x98badcfe,0x10325476)
K=tuple(int(abs(math.sin(i+1))*(1<<32)) & MASK for i in range(64))
S=tuple([7,12,17,22]*4+[5,9,14,20]*4+[4,11,16,23]*4+[6,10,15,21]*4)
BASE=1<<21

def encode(text: str) -> int:
    x=1
    for c in text:
        n=ord(c)
        if 0xd800<=n<=0xdfff: raise ValueError('Isolated surrogate excluded')
        x=x*BASE+n
    return x

def decode(x: int) -> str:
    if not isinstance(x,int) or x<1: raise ValueError('Invalid canonical integer')
    out=[]
    while x>=BASE:
        x,n=divmod(x,BASE)
        if n>0x10ffff or 0xd800<=n<=0xdfff: raise ValueError('Invalid Unicode scalar')
        out.append(chr(n))
    if x!=1: raise ValueError('Missing length-preserving marker')
    return ''.join(reversed(out))

def rol(x: int,s: int)->int:
    x &= MASK
    return ((x<<s)|(x>>(32-s)))&MASK

def ror(x: int,s: int)->int:
    x &= MASK
    return ((x>>s)|(x<<(32-s)))&MASK

def phi(t: int,b: int,c: int,d: int)->int:
    if t<16: return ((b&c)|(~b&d))&MASK
    if t<32: return ((b&d)|(c&~d))&MASK
    if t<48: return b^c^d
    return (c^(b|~d))&MASK

def index(t: int)->int:
    return t if t<16 else ((5*t+1)%16 if t<32 else ((3*t+5)%16 if t<48 else (7*t)%16))

def step(st: tuple[int,int,int,int],w: int,t: int)->tuple[int,int,int,int]:
    a,b,c,d=st
    return d,(b+rol(a+phi(t,b,c,d)+w+K[t],S[t]))&MASK,b,c

def unstep(after: tuple[int,int,int,int],w: int,t: int)->tuple[int,int,int,int]:
    ap,bp,cp,dp=after
    b,c,d=cp,dp,ap
    a=(ror(bp-cp,S[t])-phi(t,b,c,d)-w-K[t])&MASK
    return a,b,c,d

def recover_word(before: tuple[int,int,int,int],next_b: int,t: int)->int:
    a,b,c,d=before
    return (ror(next_b-b,S[t])-a-phi(t,b,c,d)-K[t])&MASK

def padded(message: bytes)->bytes:
    bitlength=(8*len(message)) % (1<<64)
    return message+b'\x80'+b'\0'*((55-len(message))%64)+struct.pack('<Q',bitlength)

def md5_bytes(message: bytes,steps: int=64)->bytes:
    if not 1<=steps<=64: raise ValueError('steps must be in 1..64')
    h=IV
    data=padded(message)
    for off in range(0,len(data),64):
        w=struct.unpack('<16I',data[off:off+64]); st=h
        for t in range(steps): st=step(st,w[index(t)],t)
        h=tuple((a+b)&MASK for a,b in zip(h,st))
    return struct.pack('<4I',*h)

def inverse_reduced16(target: bytes,length: int)->bytes | None:
    """Recover any message of known length 0..16 bytes from the FULL 128-bit
    output of the 16-step variant, with feed-forward and ordinary padding.
    Inputs: digest and length only. No forward evaluations or tables.
    Return None for output inconsistent with padding/length.
    """
    if len(target)!=16 or not 0<=length<=16: raise ValueError('Invalid input')
    template=padded(b'\0'*length)
    words=list(struct.unpack('<16I',template))
    st=tuple((a-b)&MASK for a,b in zip(struct.unpack('<4I',target),IV))
    # Message words W4..W15 are fixed by known length and padding.
    for t in range(15,3,-1): st=unstep(st,words[t],t)
    # After four steps: (B1,B4,B3,B2).
    a4,b4,c4,d4=st
    bs=[a4,d4,c4,b4]
    st=IV
    for t,bnext in enumerate(bs):
        words[t]=recover_word(st,bnext,t)
        # Update without invoking a hash or a forward round.
        st=st[3],bnext,st[1],st[2]
    candidate=struct.pack('<16I',*words)
    msg=candidate[:length]
    return msg if padded(msg)==candidate else None
