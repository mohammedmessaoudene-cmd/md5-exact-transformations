import sys, random, itertools, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from exact import Factor, Budget, Contradiction, BudgetStop, normalize_factor, simplify, eliminate, reconstruct, contract, join

def budget(): return Budget(max_rows=10000,max_ops=10000000,time_seconds=20,max_resident_rows=100000)
def valid(factors,a):
    return all(sum(a[v]<<i for i,v in enumerate(f.scope)) in f.rows for f in factors)
def valuations(n): return [dict(enumerate(bits)) for bits in itertools.product((0,1),repeat=n)]
def generate(rng,n):
    fs=[]
    for _ in range(rng.randrange(1,6)):
        scope=tuple(sorted(rng.sample(range(n),rng.randrange(n+1))))
        rows=frozenset(row for row in range(1<<len(scope)) if rng.randrange(2))
        fs.append(Factor(scope,rows))
    return fs
rng=random.Random(33); checked=0; projections=0; reconstructed=0
for n in range(1,5):
  for case in range(350):
    fs=generate(rng,n); all_a=valuations(n); original=[a for a in all_a if valid(fs,a)]
    fixed={v:rng.randrange(2) for v in range(n) if rng.randrange(5)==0}
    expected=[a for a in original if all(a[v]==b for v,b in fixed.items())]
    try: sf,sfix,aliases=simplify(fs,fixed,budget())
    except Contradiction:
      assert not expected,(n,fs,fixed)
    else:
      residual=[a for a in all_a if valid(sf,a) and all(a[v]==b for v,b in sfix.items()) and all(a[v]==(a[root]^p) for batch in aliases for v,(root,p) in batch.items())]
      assert residual==expected,(n,fs,fixed,sf,sfix,aliases,expected,residual)
      try: tr=contract(sf,budget())
      except Contradiction: assert not expected,(n,fs,fixed)
      else:
        assert expected,(n,fs,fixed,sf,sfix,aliases)
        a=reconstruct(tr,sfix,aliases,range(n))
        assert valid(fs,a) and all(a[v]==b for v,b in fixed.items()),(n,fs,fixed,a)
        reconstructed+=1
    pivot=rng.randrange(n)
    try: ef,ch=eliminate(fs,pivot,budget())
    except Contradiction: assert not original,(n,fs,pivot)
    else:
      for a in all_a:
        possible=any(valid(fs,dict(a,**{} ) | {pivot:b}) for b in (0,1))
        assert valid(ef,a)==possible,(fs,pivot,a)
        if possible:
          a2=reconstruct([ch],variables=range(n),seed={v:b for v,b in a.items() if v!=pivot})
          assert valid(fs,a2),(fs,pivot,a,a2)
        projections+=1
    checked+=1
# Exhaust every pair of binary relations on two variables: all 16 x 16 support pairs.
for left in range(16):
  for right in range(16):
    fs=[Factor((0,1),frozenset(i for i in range(4) if (mask>>i)&1)) for mask in (left,right)]
    truth=[a for a in valuations(2) if valid(fs,a)]
    try: sf,sfix,aliases=simplify(fs,{},budget())
    except Contradiction: assert not truth
    else:
      actual=[a for a in valuations(2) if valid(sf,a) and all(a[v]==b for v,b in sfix.items()) and all(a[v]==(a[root]^p) for batch in aliases for v,(root,p) in batch.items())]
      assert actual==truth,(fs,actual,truth)
# Three-row OR has full affine envelope and must not be replaced by it.
or_factor=Factor((0,1),frozenset({1,2,3}))
sf,sfix,aliases=simplify([or_factor],{},budget())
assert not valid(sf,{0:0,1:0}) and not sfix and not aliases
assert normalize_factor((2,2),[0,1,2,3])==Factor((2,),frozenset({0,1}))
assert eliminate([],9,budget())[1].rows=={0:0}
for factor in [Factor((),frozenset()),Factor((0,),frozenset())]:
    try: contract([factor],budget()); assert False
    except Contradiction: pass
assert contract([Factor((),frozenset({0}))],budget())==[]
try:
    join(Factor((0,),frozenset({0,1})),Factor((1,),frozenset({0,1})),Budget(max_rows=1,max_ops=10000,time_seconds=1,max_resident_rows=10000))
    assert False
except BudgetStop as e: assert e.status=='STOP_SIZE'
print(json.dumps({'seed':33,'small_systems':checked,'all_binary_relation_pairs':256,'projected_assignments':projections,'contract_reconstructions':reconstructed,'constant_and_budget_controls':'PASS'},indent=2))
