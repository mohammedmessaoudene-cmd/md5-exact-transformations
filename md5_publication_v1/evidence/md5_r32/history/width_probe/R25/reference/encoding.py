"""Injective Unicode-scalar integer encoding, separate from hashing UTF-8 bytes."""
BASE=1<<21

def encode(text:str)->int:
    x=1
    for c in text:
        v=ord(c)
        if 0xD800<=v<=0xDFFF:raise ValueError('isolated Unicode surrogate')
        x=x*BASE+v
    return x

def decode(value:int)->str:
    if not isinstance(value,int) or value<1:raise ValueError('invalid marked integer')
    chars=[]
    while value!=1:
        value,v=divmod(value,BASE)
        if value<1 or v>0x10FFFF or 0xD800<=v<=0xDFFF:raise ValueError('invalid scalar or marker')
        chars.append(chr(v))
    return ''.join(reversed(chars))
