#!/usr/bin/env python3
"""Independent arithmetic audit; controls are not blind preimage searches."""
import hashlib
import json
import random
import struct
from pathlib import Path

MASK = (1 << 32) - 1
IV = (0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476)
K = [
0xd76aa478,0xe8c7b756,0x242070db,0xc1bdceee,0xf57c0faf,0x4787c62a,0xa8304613,0xfd469501,
0x698098d8,0x8b44f7af,0xffff5bb1,0x895cd7be,0x6b901122,0xfd987193,0xa679438e,0x49b40821,
0xf61e2562,0xc040b340,0x265e5a51,0xe9b6c7aa,0xd62f105d,0x02441453,0xd8a1e681,0xe7d3fbc8,
0x21e1cde6,0xc33707d6,0xf4d50d87,0x455a14ed,0xa9e3e905,0xfcefa3f8,0x676f02d9,0x8d2a4c8a,
0xfffa3942,0x8771f681,0x6d9d6122,0xfde5380c,0xa4beea44,0x4bdecfa9,0xf6bb4b60,0xbebfbc70,
0x289b7ec6,0xeaa127fa,0xd4ef3085,0x04881d05,0xd9d4d039,0xe6db99e5,0x1fa27cf8,0xc4ac5665,
0xf4292244,0x432aff97,0xab9423a7,0xfc93a039,0x655b59c3,0x8f0ccc92,0xffeff47d,0x85845dd1,
0x6fa87e4f,0xfe2ce6e0,0xa3014314,0x4e0811a1,0xf7537e82,0xbd3af235,0x2ad7d2bb,0xeb86d391]
S = [7,12,17,22]*4 + [5,9,14,20]*4 + [4,11,16,23]*4 + [6,10,15,21]*4

def rol(x,n):
    x &= MASK
    return ((x << n) | (x >> (32-n))) & MASK

def ror(x,n):
    return rol(x,32-n)

def index(t):
    if t < 16: return t
    if t < 32: return (5*t+1)%16
    if t < 48: return (3*t+5)%16
    return (7*t)%16

def phi(t,b,c,d):
    if t < 16: return (b&c) | (~b&d)
    if t < 32: return (b&d) | (c&~d)
    if t < 48: return b^c^d
    return (c ^ (b|~d)) & MASK

def words(msg):
    assert len(msg) <= 55
    pad = msg + b'\x80'
    pad += b'\x00'*(56-len(pad)) + struct.pack('<Q',8*len(msg))
    return struct.unpack('<16I',pad)

def trace(m):
    q = {-3:IV[0], -2:IV[3], -1:IV[2], 0:IV[1]}
    for i in range(1,65):
        t=i-1
        q[i] = (q[i-1]+rol(q[i-4]+phi(t,q[i-1],q[i-2],q[i-3])+m[index(t)]+K[t],S[t]))&MASK
    result = struct.pack('<4I',*( (x+y)&MASK for x,y in zip(IV,[q[61],q[64],q[63],q[62]]) ))
    return q,result

def backward(digest,m,ell):
    out=struct.unpack('<4I',digest)
    q={i:(x-y)&MASK for i,x,y in zip([61,64,63,62],out,IV)}
    for i in range(64,ell,-1):
        t=i-1
        q[i-4]=(ror(q[i]-q[i-1],S[t])-phi(t,q[i-1],q[i-2],q[i-3])-m[index(t)]-K[t])&MASK
    return q

def main():
    rng=random.Random(0xA1300626)
    n=0
    local43=0
    rows=[]
    for length in range(1,56):
        variable_words=set(range((length+3)//4))
        ell=max(i for i in range(1,65) if index(i-1) in variable_words)
        for _ in range(32):
            msg=rng.randbytes(length)
            m=words(msg)
            fwd,digest=trace(m)
            assert digest==hashlib.md5(msg).digest()
            rev=backward(digest,m,ell)
            assert all(fwd[i]==rev[i] for i in range(ell-3,ell+1))
            t=ell-1
            c=(ror(rev[ell]-rev[ell-1],S[t])-phi(t,rev[ell-1],rev[ell-2],rev[ell-3])-K[t])&MASK
            assert ((fwd[ell-4]+m[index(t)])&MASK)==c
            if length<=4:
                c49=(ror(rev[49]-rev[48],6)-phi(48,rev[48],rev[47],rev[46])-K[48])&MASK
                a48=(ror(rev[48]-rev[47],23)-m[2]-K[47])&MASK
                b48=rev[47]^rev[46]
                a47=(ror(rev[47]-rev[46],16)-m[15]-K[46])&MASK
                b45=(c49-m[0])&MASK
                b44=(a48-(b48^b45))&MASK
                b43=(a47-(rev[46]^b45^b44))&MASK
                assert [fwd[43],fwd[44],fwd[45]]==[b43,b44,b45]
                local43+=1
            n+=1
        rows.append({'length_bytes':length,'last_variable_step':ell,'boundary_first_check':ell-3,'affine_first_check':ell-4})
    result={
        'purpose':'Independent arithmetic audit, not blind preimage experiment',
        'seed_hex':'0xA1300626',
        'random_messages_full_digest_matches_hashlib':n,
        'boundary_matches':n,
        'last_variable_step_affine_relations':n,
        'formulas_43_44_45_checked':local43,
        'last_occurrence_by_message_word':[max(i for i in range(1,65) if index(i-1)==j) for j in range(16)],
        'domains':rows,
        'source':'RFC1321 and arithmetic derivation in suffix_theory.txt',
        'passed':True,
    }
    target=Path(__file__).with_name('THEORY_AUDIT.json')
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='domains'},ensure_ascii=False))

if __name__=='__main__': main()
