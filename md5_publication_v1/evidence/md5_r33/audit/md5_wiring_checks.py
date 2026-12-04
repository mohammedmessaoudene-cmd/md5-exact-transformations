import sys,hashlib,json,struct,pathlib
root=pathlib.Path(__file__).resolve().parents[1]
workspace=root.parent
sys.path.insert(0,str(root/'engine'))
import run
from r30_md5_model import pad,compression
from exact import Budget,satisfies
p=root/'engine/reference/PROVENANCE.json'
prov=json.loads(p.read_text())
originals_compared=0
for dst,details in prov.items():
    copy=(root/'engine'/dst).read_bytes()
    assert hashlib.sha256(copy).hexdigest()==details['sha256']
    original=workspace/details['source_relative_to_project_workspace']
    if original.exists():
        assert original.read_bytes()==copy
        originals_compared+=1
b=Budget(time_seconds=30,max_ops=50000000,max_rows=200000,max_resident_rows=1000000)
graph,net,outs,factors=run.build_md5(b)
values=[0,1,0x12345678,0xffffffff]; checked=0
for value in values:
    message=value.to_bytes(4,'little'); target=hashlib.md5(message).digest()
    numeric,qs=compression(struct.unpack('<16I',pad(message)))
    assert struct.pack('<4I',*numeric)==target
    nodes=graph.evaluate({'m0':value}); bits=net.evaluate({'m0':value})
    assert b''.join(nodes[o.i].to_bytes(4,'little') for o in outs)==target
    reverse=run.r30_suffix(target); assert list(sorted(reverse))==list(range(46,65))
    for i,q in reverse.items():
        assert q==qs[i]==nodes[graph.native_records[i-1][2][5]]
        checked+=1
    assert all(satisfies(f,bits) for f in factors)
    assert all(bits[v]==x for v,x in run.target_fixed(net,outs,target).items())
print(json.dumps({'copied_source_hashes_verified':len(prov),'original_sources_available_and_compared':originals_compared,'messages':len(values),'q46_q64_checks':checked,'factor_memberships':len(factors)*len(values)},indent=2))
