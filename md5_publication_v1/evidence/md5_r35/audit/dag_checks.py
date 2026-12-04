#!/usr/bin/env python3
"""Finite independent audit of shared affine normal forms and refutation."""
from itertools import product
from pathlib import Path
import random
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'engine'))
from affine import Basis, Meter, Limits, Factor, local_projection, affine_refute

rng = random.Random(350277)

def models(ids, factors, fixed):
    for values in product((0,1), repeat=len(ids)):
        val = dict(zip(ids, values))
        if not all(val[v] == bit for v,bit in fixed.items()):
            continue
        if all(sum(val[v] << i for i,v in enumerate(f.scope)) in f.rows for f in factors):
            yield val

# Compare both reductions and both local projection descriptions directly
# against independent exhaustive existential projection, using sparse bit IDs.
for case in range(2000):
    ids = sorted(rng.sample([0,1,2,5,9,31,63,64,65,129], rng.randrange(1,6)))
    chosen = rng.randrange(1 << len(ids))
    witness = sum(((chosen >> i)&1) << v for i,v in enumerate(ids))
    basis = Basis(Meter(Limits(seconds=20, work=10_000_000)))
    raw = []
    for _ in range(rng.randrange(10)):
        mask = sum((rng.randrange(2) << v) for v in ids)
        rhs = (mask & witness).bit_count() & 1
        raw.append((mask,rhs))
        basis.add(mask,rhs)
    shared = basis.shared_unit_forms(ids)
    for v in ids:
        assert shared[v] == basis.reduce(1 << v), (case, ids, v, raw, shared[v])
    scope = tuple(rng.sample(ids, rng.randrange(len(ids)+1)))
    dag_eq = local_projection(scope,basis,dict(shared),basis.meter)
    scalar_eq = local_projection(scope,basis,{},basis.meter)
    assert dag_eq == scalar_eq
    direct = set()
    for values in product((0,1), repeat=len(ids)):
        x = sum(bit << v for bit,v in zip(values,ids))
        if all(((mask & x).bit_count() & 1) == rhs for mask,rhs in raw):
            direct.add(sum(((x >> v)&1) << i for i,v in enumerate(scope)))
    actual = {r for r in range(1 << len(scope))
              if all(((mask & r).bit_count() & 1) == rhs for mask,rhs in dag_eq)}
    assert actual == direct, (case, raw, scope, actual, direct)

cases=[]
for _ in range(2500):
    ids = sorted(rng.sample([0,1,2,5,9,31,63,64,65,129],rng.randrange(1,6)))
    planted = {v:rng.randrange(2) for v in ids} if rng.randrange(2) else None
    factors=[]
    for _ in range(rng.randrange(1,7)):
        scope=tuple(rng.sample(ids,rng.randrange(min(len(ids),4)+1)))
        rows={r for r in range(1 << len(scope)) if rng.randrange(2)}
        if planted is not None:
            rows.add(sum(planted[v] << i for i,v in enumerate(scope)))
        factors.append(Factor(scope, frozenset(rows)))
    fixed={v:(planted[v] if planted is not None else rng.randrange(2))
           for v in ids if rng.randrange(3)==0}
    cases.append((ids,factors,fixed))
counts={}
for index,(ids,factors,fixed) in enumerate(cases):
    truth=list(models(ids,factors,fixed))
    scalar=affine_refute(factors,fixed,Limits(seconds=20,work=10_000_000,passes=100,normal_form_mode='scalar'),return_equations=True)
    dag=affine_refute(factors,fixed,Limits(seconds=20,work=10_000_000,passes=100,normal_form_mode='dag'),return_equations=True)
    assert dag['status'] in ('EXCLUDED','UNKNOWN_FIXPOINT','UNKNOWN_BUDGET')
    assert dag['status']==scalar['status'] and dag['rank']==scalar['rank'], (index,scalar,dag)
    assert dag['residual_factor_rows']==scalar['residual_factor_rows']
    assert dag['status']!='EXCLUDED' or not truth, (index,truth,dag)
    for mask,rhs in dag['equations']:
        for model in truth:
            value=sum(bit << v for v,bit in model.items())
            assert ((mask & value).bit_count()&1)==rhs
    counts[dag['status']]=counts.get(dag['status'],0)+1
# Tiny work budget must not be treated as a proof of inconsistency.
small=[Factor((0,1,2),frozenset(range(8)))]
assert affine_refute(small,{},Limits(work=0,normal_form_mode='dag'))['status']=='UNKNOWN_BUDGET'
print({'unit_and_projection_systems':2000,'factor_systems':len(cases),'statuses':counts,'zero_budget':'UNKNOWN_BUDGET'})
