"""The search layer takes only target digest and a public numeric domain."""
import ctypes as C
import time
import struct
from pathlib import Path
from md5_model import reverse_known_suffix

ROOT=Path(__file__).resolve().parents[1]

class Stats(C.Structure):
    _fields_=[(k,C.c_uint64) for k in ['visited','stage_survivors','full_checks','matches','first','checksum']]
class Context(C.Structure):
    _fields_=[('h',C.c_uint32*4)]+[(k,C.c_uint32) for k in ['q46','q61','c49','a48','b48','a47']]

lib=C.CDLL(str(ROOT/'src'/'kernels.so'))
for L in range(1,5):
    f=getattr(lib,f'full_{L}')
    f.argtypes=[C.c_uint32,C.POINTER(C.c_uint32)]
    f.restype=None
    for cut in [43,44,45,46,61,64]:
        f=getattr(lib,f'scan_{L}_{cut}')
        f.argtypes=[C.c_uint64,C.c_uint64,C.POINTER(Context),C.c_int,C.POINTER(Stats)]
        f.restype=None

def run(target_hex,length,bits,cut,stop=False,begin=0,end=None):
    if length not in range(1,5) or not 1<=bits<=8*length: raise ValueError('invalid public domain')
    t0=time.perf_counter()
    target=bytes.fromhex(target_hex)
    if len(target)!=16: raise ValueError('full128bit digest required')
    c=Context()
    c.h[:]=struct.unpack('<4I',target)
    if cut!=64:
        if cut==61:
            c.q61=(c.h[0]-0x67452301)&0xffffffff
        else:
            ctx=reverse_known_suffix(target,length)
            for k,v in ctx.items():setattr(c,k,v)
    t1=time.perf_counter()
    r=Stats()
    end=(1<<bits) if end is None else end
    if not 0<=begin<=end<=1<<bits:raise ValueError('invalid range')
    getattr(lib,f'scan_{length}_{cut}')(begin,end,C.byref(c),int(stop),C.byref(r))
    t2=time.perf_counter()
    result={k:int(getattr(r,k)) for k,_ in r._fields_}
    result.update(length=length,bits=bits,cut=cut,target_hex=target_hex,begin=begin,end=end,stop_at_first=stop,
                  prep_seconds=t1-t0,scan_seconds=t2-t1,total_seconds=t2-t0)
    if result['first']==2**64-1:result['first']=None
    result['forward_step_calls']=result['visited']*cut+ (0 if cut==64 else result['full_checks']*64)
    result['target_suffix_reverse_steps']=15 if cut in [43,44,45,46] else 0
    result['candidate_backward_word_ops']={43:6,44:3,45:1,46:0,61:0,64:0}[cut]*result['visited']
    return result

def c_digest(x,L):
    out=(C.c_uint32*4)()
    getattr(lib,f'full_{L}')(x,out)
    return struct.pack('<4I',*out)

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser()
    p.add_argument('target_hex');p.add_argument('--length',type=int,default=4)
    p.add_argument('--bits',type=int,default=24);p.add_argument('--cut',type=int,default=45)
    p.add_argument('--stop',action='store_true')
    a=p.parse_args();print(json.dumps(run(a.target_hex,a.length,a.bits,a.cut,a.stop),indent=2))
