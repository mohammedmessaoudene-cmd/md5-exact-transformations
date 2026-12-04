"""Generate comparable unrolled numeric MD5 kernels and deterministic counters.

All variants use identical RFC operations and compiler flags. Filters are
necessary conditions only: every survivor is verified using all 128 digest bits.
"""
from pathlib import Path
from md5_model import IV,K,S,G

ROOT=Path(__file__).resolve().parents[1]

def fn_phi(i,b,c,d):
    if i<16: return f'(({b}&{c}) | (~{b}&{d}))'
    if i<32: return f'(({b}&{d}) | ({c}&~{d}))'
    if i<48: return f'({b}^{c}^{d})'
    return f'({c}^({b}|~{d}))'

def q(j): return 'q'+str(j) if j>=0 else 'qm'+str(-j)

def prefix(length,cut,full=False):
    words=['0u']*16
    words[0]='x' if length==4 else f'(x+0x{0x80<<(8*length):08x}u)'
    if length==4: words[1]='128u'
    words[14]=f'{length*8}u'
    out=['uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;']
    for i in range(cut):
        out.append(f'uint32_t {q(i+1)}={q(i)}+rol({q(i-3)}+{fn_phi(i,q(i),q(i-1),q(i-2))}+{words[G[i]]}+0x{K[i]:08x}u,{S[i]});')
    if full:
        out += [f'out[0]=q61+0x{IV[0]:08x}u;',f'out[1]=q64+0x{IV[1]:08x}u;',f'out[2]=q63+0x{IV[2]:08x}u;',f'out[3]=q62+0x{IV[3]:08x}u;']
    else:
        out.append(f'return {q(cut)};')
    return '\n'.join(out)

header='''#include <stdint.h>
#include <stddef.h>
typedef struct {uint64_t visited, stage_survivors, full_checks, matches, first; uint64_t checksum;} Stats;
typedef struct {uint32_t h[4], q46,q61,c49,a48,b48,a47;} Context;
static inline uint32_t rol(uint32_t u,int s){return (u<<s)|(u>>(32-s));}
static inline int equal4(const uint32_t*a,const uint32_t*b){return a[0]==b[0]&&a[1]==b[1]&&a[2]==b[2]&&a[3]==b[3];}
'''
parts=[header]
for L in range(1,5):
    parts.append(f'__attribute__((noinline)) void full_{L}(uint32_t x,uint32_t*out){{{prefix(L,64,True)}}}')
    for cut in [43,44,45,46,61]:
        parts.append(f'static inline uint32_t prefix_{L}_{cut}(uint32_t x){{{prefix(L,cut)}}}')
        m0='x' if L==4 else f'(x+0x{0x80<<(8*L):08x}u)'
        if cut==61: expected='uint32_t want=c->q61;'
        elif cut==46: expected='uint32_t want=c->q46;'
        elif cut==45: expected=f'uint32_t want=c->c49-{m0};'
        elif cut==44: expected=f'uint32_t v45=c->c49-{m0}; uint32_t want=c->a48-(c->b48^v45);'
        else: expected=f'uint32_t v45=c->c49-{m0}; uint32_t v44=c->a48-(c->b48^v45); uint32_t want=c->a47-(c->q46^v45^v44);'
        parts.append(f'''void scan_{L}_{cut}(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){{
*r=(Stats){{0,0,0,0,UINT64_MAX,0}};
for(uint64_t n=begin;n<end;n++){{uint32_t x=(uint32_t)n; r->visited++; {expected}
uint32_t got=prefix_{L}_{cut}(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_{L}(x,h);
if(equal4(h,c->h)){{r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}}
}}
}}''')
    parts.append(f'''void scan_{L}_64(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){{
*r=(Stats){{0,0,0,0,UINT64_MAX,0}};
for(uint64_t n=begin;n<end;n++){{uint32_t h[4];r->visited++;r->full_checks++;full_{L}((uint32_t)n,h);
if(equal4(h,c->h)){{r->stage_survivors++;r->matches++;if(r->first==UINT64_MAX)r->first=n;r->checksum+=n;if(stop)break;}}
}}
}}''')
(ROOT/'src'/'kernels.c').write_text('\n\n'.join(parts)+'\n')
print('Generated src/kernels.c')
