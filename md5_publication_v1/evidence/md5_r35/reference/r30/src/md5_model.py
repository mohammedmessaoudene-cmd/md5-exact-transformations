"""Independent readable MD5 model; numeric inputs have fixed byte length.

This is an original implementation of the algorithm specified in RFC 1321.
The hashlib implementation is used separately as the validation oracle.
"""
import struct

MASK = 2**32 - 1
IV = (0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476)
K = tuple(int(s, 16) for s in '''
d76aa478 e8c7b756 242070db c1bdceee f57c0faf 4787c62a a8304613 fd469501
698098d8 8b44f7af ffff5bb1 895cd7be 6b901122 fd987193 a679438e 49b40821
f61e2562 c040b340 265e5a51 e9b6c7aa d62f105d 02441453 d8a1e681 e7d3fbc8
21e1cde6 c33707d6 f4d50d87 455a14ed a9e3e905 fcefa3f8 676f02d9 8d2a4c8a
fffa3942 8771f681 6d9d6122 fde5380c a4beea44 4bdecfa9 f6bb4b60 bebfbc70
289b7ec6 eaa127fa d4ef3085 04881d05 d9d4d039 e6db99e5 1fa27cf8 c4ac5665
f4292244 432aff97 ab9423a7 fc93a039 655b59c3 8f0ccc92 ffeff47d 85845dd1
6fa87e4f fe2ce6e0 a3014314 4e0811a1 f7537e82 bd3af235 2ad7d2bb eb86d391
'''.split())
S = (7,12,17,22)*4 + (5,9,14,20)*4 + (4,11,16,23)*4 + (6,10,15,21)*4
G = tuple(i if i < 16 else (5*i+1)%16 if i < 32 else (3*i+5)%16 if i < 48 else (7*i)%16 for i in range(64))

def rol(x, s):
    x &= MASK
    return ((x << s) | (x >> (32-s))) & MASK

def ror(x, s):
    return rol(x, 32-s)

def phi(i, b, c, d):
    if i < 16: return (b & c) | ((~b & MASK) & d)
    if i < 32: return (b & d) | (c & (~d & MASK))
    if i < 48: return b ^ c ^ d
    return c ^ (b | (~d & MASK))

def pad(data):
    return data + b'\x80' + b'\x00' * ((55-len(data)) % 64) + struct.pack('<Q', len(data)*8 % 2**64)

def compression(words, iv=IV):
    q = {-3:iv[0], 0:iv[1], -1:iv[2], -2:iv[3]}
    for i in range(64):
        q[i+1] = (q[i] + rol(q[i-3] + phi(i,q[i],q[i-1],q[i-2]) + words[G[i]] + K[i],S[i])) & MASK
    state = (q[61],q[64],q[63],q[62])
    return tuple((a+b)&MASK for a,b in zip(iv,state)), q

def digest(data):
    padded = pad(data)
    h = IV
    for start in range(0,len(padded),64):
        h,_ = compression(struct.unpack('<16I',padded[start:start+64]),h)
    return struct.pack('<4I',*h)

def reverse_known_suffix(target, length):
    """For 1..4 bytes, recover Q46..Q64 using only digest and public padding."""
    if length not in range(1,5): raise ValueError('numeric domain is 1..4 bytes')
    words = struct.unpack('<16I',pad(bytes(length)))
    h = struct.unpack('<4I',target)
    q = {61:(h[0]-IV[0])&MASK,64:(h[1]-IV[1])&MASK,63:(h[2]-IV[2])&MASK,62:(h[3]-IV[3])&MASK}
    for i in range(64,49,-1):
        assert G[i-1] != 0
        q[i-4] = (ror(q[i]-q[i-1],S[i-1]) - phi(i-1,q[i-1],q[i-2],q[i-3]) - words[G[i-1]] - K[i-1]) & MASK
    c49 = (ror(q[49]-q[48],6) - phi(48,q[48],q[47],q[46]) - K[48]) & MASK
    a48 = (ror(q[48]-q[47],23) - words[2] - K[47]) & MASK
    a47 = (ror(q[47]-q[46],16) - words[15] - K[46]) & MASK
    return {'q46':q[46],'q61':q[61],'c49':c49,'a48':a48,'b48':q[47]^q[46],'a47':a47}

def necessary_value(x,length,cut,ctx):
    m0 = x if length == 4 else x + (0x80 << (8*length))
    if cut == 61: return ctx['q61']
    if cut == 46: return ctx['q46']
    q45 = (ctx['c49']-m0)&MASK
    if cut == 45: return q45
    q44 = (ctx['a48']-(ctx['b48']^q45))&MASK
    if cut == 44: return q44
    if cut == 43: return (ctx['a47']-(ctx['q46']^q45^q44))&MASK
    raise ValueError(cut)
