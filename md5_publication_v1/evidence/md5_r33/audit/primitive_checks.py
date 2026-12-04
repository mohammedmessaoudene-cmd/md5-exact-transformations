import itertools, importlib.util, json, hashlib
from pathlib import Path
p=Path(__file__).resolve().parents[1] / 'engine/legacy_src/model.py'
assert hashlib.sha256(p.read_bytes()).hexdigest() == 'e5c257bfe0657fe598b816143f07371d14727d0f38c40a2c413b38e10a248d98'
spec=importlib.util.spec_from_file_location('model_r25',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
class Net: pass
counts={}
for typ,arity in [(0,3),(1,3),(2,3),(3,2),(4,5)]:
    total=0
    for vs in itertools.product(range(4),repeat=arity):
        variables=list(dict.fromkeys(v for v in vs if v>=2)); expected=set()
        for bits in itertools.product((0,1),repeat=len(variables)):
            d=dict(zip(variables,bits)); a=[v if v<2 else d[v] for v in vs]
            valid=(a[2]==(a[0]^a[1]) if typ==0 else a[2]==(a[0]&a[1]) if typ==1 else a[2]==(a[0]|a[1]) if typ==2 else a[1]==1-a[0] if typ==3 else (a[3]==sum(a[:3])%2 and a[4]==sum(a[:3])//2))
            if valid: expected.add(bits)
        net=Net();net.constraints=[(typ,vs)]
        try:
            f=m.canonical_factors(net)
        except ValueError:
            assert not expected,(typ,vs,expected)
        else:
            assert expected,(typ,vs,f)
            if not variables: assert not f
            else: assert len(f)==1 and f[0][0]==variables and set(f[0][1])==expected,(typ,vs,expected,f)
        total+=1
    counts[str(typ)]=total
print(json.dumps({'primitive_canonical_cases':counts,'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest()},indent=2))
