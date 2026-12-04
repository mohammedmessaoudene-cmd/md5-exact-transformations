import sys,itertools,random,json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from exact import Budget,Choice,Factor,compress_choice,contract,reconstruct,Contradiction

def budget(): return Budget(max_rows=10000,max_ops=10000000,time_seconds=30,max_resident_rows=100000)
def val(mask,c,row): return c^((mask&row).bit_count()%2)
count=0
for n in range(4):
 for outputs in itertools.product((-1,0,1),repeat=1<<n):
  rows={row:v for row,v in enumerate(outputs) if v!=-1}
  possible=any(all(val(m,c,row)==v for row,v in rows.items()) for m in range(1<<n) for c in (0,1))
  result=compress_choice(Choice(n,tuple(range(n)),rows),budget())
  assert (result.affine is not None)==possible,(n,rows,result)
  if possible:
   m,c=result.affine
   assert all(val(m,c,row)==v for row,v in rows.items())
  else: assert result.rows==rows
  count+=1
rng=random.Random(1987); reconstructed=0
for n in range(2,6):
 for _ in range(250):
  fs=[]
  for j in range(rng.randrange(1,7)):
   scope=tuple(sorted(rng.sample(range(n),rng.randrange(n+1))))
   rows=frozenset(x for x in range(1<<len(scope)) if rng.randrange(2))
   fs.append(Factor(scope,rows))
  def valid(a): return all(sum(a[v]<<i for i,v in enumerate(f.scope)) in f.rows for f in fs)
  exists=any(valid(dict(enumerate(bits))) for bits in itertools.product((0,1),repeat=n))
  try: trace=contract(fs,budget(),compress_witnesses=True)
  except Contradiction: assert not exists
  else:
   assert exists
   assignment=reconstruct(trace,variables=range(n));assert valid(assignment),(fs,trace,assignment)
   reconstructed+=1
print(json.dumps({'all_partial_boolean_functions_up_to_3_bits':count,'compressed_chain_systems':1000,'satisfiable_chains_verified':reconstructed},indent=2))
