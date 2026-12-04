"""Exact factor network for full inherited hash graphs.
No targets or source messages are consulted during circuit construction.
Boolean domains use bit masks 1={0}, 2={1}, 3={0,1}.
"""
from __future__ import annotations
import sys, json, hashlib, struct, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'inherited'))
from hash_models import graph_hash,spec,model_message,scalar_hash,FAMILIES

class BitNetwork:
    def __init__(self,g):
        self.g=g; self.dom=[1,2]; self.constraints=[]; self.words=[];self.fused_tables={};self.fused_provenance=[]
        self.input_bits=[]; self.input_map=[]
        self.const={0:0,1:1}
        for i,(op,args,p) in enumerate(g.nodes):
            if op=='const': arr=[(p>>b)&1 for b in range(g.width)]
            elif op=='var':
                free,fixed=g.domains.get(i,(g.mask,0)); arr=[]
                for b in range(g.width):
                    if (free>>b)&1:
                        v=self.new();self.input_bits.append(v);self.input_map.append((p,b));arr.append(v)
                    else:arr.append((fixed>>b)&1)
            elif op=='rol':
                a=self.words[args[0]];arr=[a[(b-p)%g.width] for b in range(g.width)]
            elif op=='shr':
                a=self.words[args[0]];arr=[a[b+p] if b+p<g.width else 0 for b in range(g.width)]
            elif op=='not':arr=[self.gate(3,[x]) for x in self.words[args[0]]]
            elif op in ('and','or','xor'):
                typ={'xor':0,'and':1,'or':2}[op]
                arr=[self.gate(typ,[a,b]) for a,b in zip(self.words[args[0]],self.words[args[1]])]
            elif op in ('add','sub'):
                a=self.words[args[0]]; b=self.words[args[1]]
                c=0
                if op=='sub':b=[self.gate(3,[x]) for x in b];c=1
                arr=[]
                for x,y in zip(a,b):
                    s=self.new();nc=self.new();self.constraints.append((4,[x,y,c,s,nc]));arr.append(s);c=nc
            else:raise ValueError(op)
            self.words.append(arr)
    def new(self):
        v=len(self.dom);self.dom.append(3);return v
    def gate(self,t,aa):
        if t==3:
            if aa[0]<2:return 1-aa[0]
        else:
            a,b=aa
            if a<2 and b<2:
                return (a^b) if t==0 else (a&b) if t==1 else (a|b)
            if t==0:
                if a==0:return b
                if b==0:return a
                if a==b:return 0
            if t==1:
                if a==0 or b==0:return 0
                if a==1:return b
                if b==1 or a==b:return a
            if t==2:
                if a==1 or b==1:return 1
                if a==0:return b
                if b==0 or a==b:return a
        z=self.new();self.constraints.append((t,aa+[z]));return z
    def target_domains(self,outputs):
        d=list(self.dom)
        for o,v in outputs:
            for b,n in enumerate(self.words[o.i]):
                d[n]&=1<<((v>>b)&1)
        return d
    def save(self,path,outputs):
        d=self.target_domains(outputs)
        with open(path,'w') as f:
            f.write(f'R13CSP1 {len(d)} {len(self.constraints)} {len(self.input_bits)}\n')
            f.write(' '.join(map(str,d))+'\n')
            f.write(' '.join(map(str,self.input_bits))+'\n')
            for ci,(t,vs) in enumerate(self.constraints):
                f.write(f'{t} {len(vs)} '+' '.join(map(str,vs)))
                if t>=10:
                    rows=self.fused_tables[ci];f.write(' '+str(len(rows))+' '+' '.join(map(str,rows)))
                f.write('\n')
        return dict(variables=len(d),constraints=len(self.constraints),input_bits=len(self.input_bits),bytes=Path(path).stat().st_size)
    def evaluate(self,values):
        """Independent primitive forward evaluation, including all carry bits."""
        v=[None]*len(self.dom);v[0]=0;v[1]=1
        for n,(name,b) in zip(self.input_bits,self.input_map):v[n]=(values[name]>>b)&1
        for t,ns in self.constraints:
            if t>=10:continue
            a=[v[n] for n in ns]
            if t==0:r=[a[0]^a[1]]
            elif t==1:r=[a[0]&a[1]]
            elif t==2:r=[a[0]|a[1]]
            elif t==3:r=[1^a[0]]
            elif t==4:
                z=sum(a[:3]);r=[z&1,z>>1]
            else:raise ValueError(t)
            for n,x in zip(ns[-len(r):],r):
                if v[n] is not None and v[n]!=x:raise AssertionError('Forward inconsistency')
                v[n]=x
        assert all(x in (0,1) for x in v)
        return v
    def fuse_native(self):
        """Add exact redundant truth-table relations, independent of target.
        Chi rows are 5->5 permutations. Boolean word expressions with <=3
        frontier words are compressed to their exact local relation.
        """
        g=self.g
        for ins,outs in g.chi_rows:
            table=[]
            for a in range(32):
                out=0
                for j in range(5):
                    z=((a>>j)&1)^((1^((a>>((j+1)%5))&1))&((a>>((j+2)%5))&1))
                    out|=z<<j
                table.append(a|(out<<5))
            for b in range(g.width):
                ids=[self.words[i][b] for i in (*ins,*outs)]
                ci=len(self.constraints);self.constraints.append((10,ids));self.fused_tables[ci]=table
            self.fused_provenance.append(dict(kind='chi5',inputs=list(ins),outputs=list(outs),rows=table))
        for ni,(op,args,p) in enumerate(g.nodes):
            if op not in ('xor','and','or'):continue
            leaves=set();ng=[0]
            def walk(i,depth):
                o,aa,pp=g.nodes[i]
                if o in ('xor','and','or','not') and depth>0:
                    ng[0]+=1;return (o,tuple(walk(k,depth-1) for k in aa))
                leaves.add(i);return ('leaf',i)
            tree=walk(ni,3)
            if not (2<=len(leaves)<=3 and ng[0]>=2):continue
            leaves=sorted(leaves);index={n:i for i,n in enumerate(leaves)}
            def calc(t,a):
                o,b=t
                if o=='leaf':return (a>>index[b])&1
                vals=[calc(q,a) for q in b]
                return (1^vals[0]) if o=='not' else (vals[0]^vals[1]) if o=='xor' else (vals[0]&vals[1]) if o=='and' else (vals[0]|vals[1])
            table=[a|(calc(tree,a)<<len(leaves)) for a in range(1<<len(leaves))]
            for b in range(g.width):
                ids=[self.words[i][b] for i in leaves]+[self.words[ni][b]]
                ci=len(self.constraints);self.constraints.append((10,ids));self.fused_tables[ci]=table
            self.fused_provenance.append(dict(kind='boolean_expression',inputs=leaves,output=ni,rows=table))
        return len(self.fused_tables)

    def values_from_bits(self,s):
        if len(s)!=len(self.input_bits):raise ValueError('Invalid model bit count')
        out={name:self.g.domains[i][1] for name,i in self.g.variables.items()}
        for bit,(name,b) in zip(s,self.input_map):out[name]|=int(bit)<<b
        return out

def build_target(row,path,fused=False):
    g,outs,inputs=graph_hash(row['family'],row['length']);w,endian,_=spec(row['family']);target=bytes.fromhex(row['target'])
    if len(target)!=len(outs)*(w//8):raise ValueError('Digest width mismatch')
    outputs=[(o,int.from_bytes(target[j*w//8:(j+1)*w//8],endian)) for j,o in enumerate(outs)]
    net=BitNetwork(g)
    if fused:net.fuse_native()
    meta=net.save(path,outputs);meta['fused_constraints']=len(net.fused_tables)
    return net,g,outs,inputs,outputs,meta
