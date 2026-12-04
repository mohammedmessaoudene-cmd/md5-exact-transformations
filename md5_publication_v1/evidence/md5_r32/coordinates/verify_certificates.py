"""Independent replay: actual MD5 state transitions, not R30 necessary_value."""
import hashlib,json,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'reference'))
from independent_reference import MASK,IV,trace4,inverse_step,word_index,words4

def decode(z,name):
    def rotate(v,n):
        v&=MASK
        return ((v>>n)|(v<<(32-n)))&MASK
    if name=='q1':return (rotate(z-IV[1],7)-0xd76aa477)&MASK
    if name=='translated':return (z-0xd76aa477)&MASK
    if name=='rotated_sum':return (rotate(z,7)-0xd76aa477)&MASK
    if name=='affine_rotate':return (pow(0x9e3779b1,-1,1<<32)*(rotate(z,11)-0x31415927))&MASK
    raise ValueError(name)

def matrix_rank(rows):
    a=list(rows);r=0
    for bit in range(32):
        pivot=next((j for j in range(r,len(a)) if (a[j]>>bit)&1),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r]
        for j in range(r+1,len(a)):
            if (a[j]>>bit)&1:a[j]^=a[r]
        r+=1
    return r

def main():
    begin=time.perf_counter();traces={};rows_count=0;edges_count=0;word_checks=0
    cases=json.loads((ROOT/'CERTIFICATES.json').read_text())
    for case in cases:
        final=tuple((a-b)&MASK for a,b in zip(struct.unpack('<4I',bytes.fromhex(case['target'])),IV))
        for edge in case['edges']:
            diffs=[];odds=[]
            for row in edge['rows']:
                z=row['z'];j=edge['bits'][1]
                assert edge['bits']==[0,j] and not (z[0]&1) and not ((z[0]>>j)&1)
                assert z==[z[0],z[0]^1,z[0]^(1<<j),z[0]^1^(1<<j)]
                xs=[decode(v,case['coordinate']) for v in z]
                assert xs==row['x'];q43=[];b43=[]
                for x in xs:
                    if x not in traces:
                        digest,st=trace4(x)
                        assert digest==hashlib.md5(x.to_bytes(4,'little')).digest()
                        traces[x]=st
                    q43.append(traces[x][43][1])
                    st=final;words=words4(x)
                    for i in range(63,42,-1):st=inverse_step(st,i,words[word_index(i)])
                    b43.append(st[1]);word_checks+=1
                assert q43==row['q43'] and b43==row['b43']
                rx=[a^b for a,b in zip(q43,b43)];ra=[(a-b)&MASK for a,b in zip(q43,b43)]
                dx=rx[0]^rx[1]^rx[2]^rx[3]
                da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
                assert dx==row['xor_difference'] and da==row['additive_difference']
                diffs.append(dx);odds.append(da&1);rows_count+=1
            assert matrix_rank(diffs)==32 and any(odds)
            assert odds[edge['odd_index']]==1;edges_count+=1
    internal=[]
    for record in json.loads((ROOT/'INTERNAL_NONBIJECTIONS.json').read_text()):
        if record['status']!='SAT':continue
        d1,s1=trace4(record['x']);d2,s2=trace4(record['x_prime'])
        assert record['x']!=record['x_prime']
        assert s1[record['step']][1]==s2[record['step']][1]==record['internal_word']
        assert d1.hex()==record['message_md5'] and d2.hex()==record['other_message_md5']
        assert d1!=d2
        internal.append(record['step'])
    out={'status':'PASS','implementation':'independent state-tuple MD5 and literal backward steps, independent matrix rank',
      'cases':len(cases),'edges':edges_count,'certificate_rows':rows_count,'backward_word_checks':word_checks,
      'distinct_hashlib_checked_traces':len(traces),'confirmed_noninjective_internal_steps':internal,
      'Q4':'UNKNOWN is not a noninjectivity certificate','elapsed_seconds':time.perf_counter()-begin}
    (ROOT/'INDEPENDENT_AUDIT.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
