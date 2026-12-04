#!/usr/bin/env python3
"""Independent finite checks of R35; exhaustive enumeration is an audit oracle.

Run from any directory. This file never treats a consistent fixpoint as SAT.
"""
from itertools import product, combinations
from pathlib import Path
import importlib.util
import random
import sys

ROOT = Path(__file__).resolve().parents[1]


def assignments(n):
    return product((0, 1), repeat=n)


def solutions(n, factors, equations=()):
    """factors = (ordered distinct variable indices, set of allowed tuples).
    equations = (indices, rhs); xor of indexed bits equals rhs.
    Independent exhaustive semantic definition, not engine propagation.
    """
    for x in assignments(n):
        if all(tuple(x[i] for i in scope) in rows for scope, rows in factors) and all(
            sum(x[i] for i in scope) % 2 == rhs for scope, rhs in equations
        ):
            yield x


def positive_control():
    """Evaluate the documented F/G/P/majority circuit directly for m=3."""
    m = 3
    witnesses = {0: 0, 1: 0}
    for bits in assignments(3 * m + 4):
        x, u, v = bits[:m], bits[m:2*m], bits[2*m:3*m]
        a, b, c, s = bits[3*m:]
        f = [x[i] ^ x[(i+1) % m] ^ u[i] ^ ((a ^ s) if i == 0 else 0) for i in range(m)]
        g = [u[i] ^ v[i] ^ v[(i+1) % m] for i in range(m)]
        p = a ^ b ^ c
        maj = int(a + b + c >= 2)
        if not any(f + g + [p, maj]):
            assert a == s
            witnesses[s] += 1
    assert witnesses[0] > 0 and witnesses[1] == 0, witnesses
    # After s=1 and outputs=0, F0 has parity 1; all other F, G, P
    # have parity 0; majority's exact support has Hamming weight <= 1.
    supports = [
        [t for t in assignments(4) if sum(t) % 2 == 1],
        [t for t in assignments(3) if sum(t) % 2 == 0],
        [t for t in assignments(3) if sum(t) <= 1],
    ]
    for support in supports[:2]:
        for i, j in combinations(range(len(support[0])), 2):
            assert {(t[i], t[j]) for t in support} == set(assignments(2))
    for i, j in combinations(range(3), 2):
        assert {(t[i], t[j]) for t in supports[-1]} == {(0,0), (0,1), (1,0)}
    # Majority's four rows affinely span F_2^3: 000, 100, 010, 001.
    assert set(supports[-1]) == {(0,0,0), (1,0,0), (0,1,0), (0,0,1)}
    # For s=1, a=b=1, c=0 and all x/u/v=0 satisfy all initial
    # affine equations, while the exact majority factor rejects this tuple.
    assert (1 ^ 1 ^ 0) == 0 and (1 ^ 1) == 0 and 1 + 1 + 0 >= 2
    return witnesses


def as_engine_factors(factors, Factor):
    return [Factor(tuple(scope), frozenset(sum(bit << i for i, bit in enumerate(row))
                                            for row in rows))
            for scope, rows in factors]


def engine_checks():
    sys.path.insert(0, str(ROOT / 'engine'))
    from affine import Factor, Limits, affine_refute
    rng = random.Random(3501907)
    cases = []
    # All 256 relations on three variables, including constants, full and empty.
    all_rows = list(assignments(3))
    for truth_table in range(256):
        rows = {row for j, row in enumerate(all_rows) if truth_table & (1 << j)}
        cases.append((3, [((0, 1, 2), rows)], {}))
    # All pairs of binary relations, including disjoint scopes in a larger system.
    for a in range(16):
        for b in range(16):
            rows_a = {t for j, t in enumerate(assignments(2)) if (a >> j) & 1}
            rows_b = {t for j, t in enumerate(assignments(2)) if (b >> j) & 1}
            cases.append((3, [((0, 1), rows_a), ((1, 2), rows_b)], {}))
    # Mixed arities, factors, row subsets and cube constraints: all actual
    # assignments (at most 32) are enumerated for every constructed system.
    for _ in range(3000):
        n = rng.randrange(1, 6)
        factors = []
        for _ in range(rng.randrange(1, 8)):
            arity = rng.randrange(0, min(n, 4) + 1)
            scope = tuple(rng.sample(range(n), arity))
            rows = {t for t in assignments(arity) if rng.randrange(2)}
            factors.append((scope, rows))
        fixed = {i: rng.randrange(2) for i in range(n) if rng.randrange(3) == 0}
        cases.append((n, factors, fixed))
    # Planted witnesses stress false exclusions rather than only trivial UNSAT.
    for _ in range(600):
        n = rng.randrange(1, 6)
        witness = tuple(rng.randrange(2) for _ in range(n))
        factors = []
        for _ in range(rng.randrange(1, 8)):
            arity = rng.randrange(0, min(n, 4) + 1)
            scope = tuple(rng.sample(range(n), arity))
            rows = {t for t in assignments(arity) if rng.randrange(2)}
            rows.add(tuple(witness[i] for i in scope))
            factors.append((scope, rows))
        fixed = {i: witness[i] for i in range(n) if rng.randrange(3) == 0}
        cases.append((n, factors, fixed))
    excluded = witnesses = unknown = 0
    for case, (n, factors, fixed) in enumerate(cases):
        eqs = [((i,), value) for i, value in fixed.items()]
        truth = list(solutions(n, factors, eqs))
        out = affine_refute(as_engine_factors(factors, Factor), fixed,
                            Limits(seconds=20, work=1000000, passes=100), return_equations=True)
        for mask, rhs in out['equations']:
            for witness in truth:
                packed = sum(bit << i for i, bit in enumerate(witness))
                assert ((mask & packed).bit_count() & 1) == rhs, (case, mask, rhs, witness)
        status = out['status']
        assert status in {'EXCLUDED', 'UNKNOWN_FIXPOINT', 'UNKNOWN_BUDGET'}, (case, out)
        if status == 'EXCLUDED':
            assert not truth, (case, n, factors, fixed, truth, out)
            excluded += 1
        else:
            unknown += 1
        witnesses += bool(truth)
    # A factor omitting a different assignment for each possible tuple.
    # Each individual support has full affine hull; the intersection is empty.
    all_three = set(assignments(3))
    hidden_contradiction = [((0, 1, 2), all_three - {row}) for row in all_three]
    assert not list(solutions(3, hidden_contradiction))
    out = affine_refute(as_engine_factors(hidden_contradiction, Factor), {},
                        Limits(seconds=20, work=1000000, passes=100))
    assert out['status'] == 'UNKNOWN_FIXPOINT', out
    # A limit must never become a contradiction or a witness.
    out = affine_refute(as_engine_factors(hidden_contradiction, Factor), {},
                        Limits(seconds=20, work=0, passes=100))
    assert out['status'] == 'UNKNOWN_BUDGET', out
    # Exhaustively compare each computed projection to direct existential
    # projection of the complete affine system, for seeded systems up to 5 bits.
    from affine import Basis, Meter, local_projection
    for case in range(1000):
        n = rng.randrange(1, 6)
        planted = rng.randrange(1 << n)
        raw = []
        basis = Basis(Meter(Limits(seconds=20, work=1000000)))
        for _ in range(rng.randrange(9)):
            mask = rng.randrange(1 << n)
            rhs = (mask & planted).bit_count() & 1
            raw.append((mask, rhs))
            basis.add(mask, rhs)
        scope = tuple(rng.sample(range(n), rng.randrange(n + 1)))
        derived = local_projection(scope, basis, {}, basis.meter)
        direct = set()
        for x in range(1 << n):
            if all(((mask & x).bit_count() & 1) == rhs for mask, rhs in raw):
                direct.add(sum(((x >> v) & 1) << i for i, v in enumerate(scope)))
        projected = {row for row in range(1 << len(scope))
                     if all(((mask & row).bit_count() & 1) == rhs for mask, rhs in derived)}
        assert direct == projected, (case, raw, scope, direct, projected)
    return {'projection_systems': 1000, 'systems': len(cases), 'excluded': excluded, 'satisfiable': witnesses,
            'unknown': unknown, 'hidden_contradiction': 'UNKNOWN_FIXPOINT',
            'zero_budget': 'UNKNOWN_BUDGET'}


if __name__ == '__main__':
    print('positive_control:', positive_control())
    print('engine_checks:', engine_checks())
