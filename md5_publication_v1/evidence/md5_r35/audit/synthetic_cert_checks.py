#!/usr/bin/env python3
"""Replay the constructive synthetic certificate, independent of engine code."""
import json
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]


def verify(path):
    start = perf_counter()
    cert = json.loads(path.read_text())
    m = cert['m']
    assert isinstance(m, int) and m >= 3
    a, b, c, s = range(3*m, 3*m+4)
    assert cert['cube_fixed'] == {str(s): 1}
    assert len(cert['pair_sums']) == m
    # F_i and G_i are rebuilt from their published formulas, not from the
    # generator or its tables. Sets implement addition over F_2.
    current = set()
    for i, node in enumerate(cert['pair_sums']):
        assert node['left_factor'] == i and node['right_factor'] == m+i
        f = {i, (i+1) % m, m+i}
        if i == 0:
            f ^= {a, s}
        g = {m+i, 2*m+i, 2*m+(i+1) % m}
        current ^= f ^ g
        expected = sum(1 << bit for bit in current)
        assert int(node['sum_mask_hex'], 16) == expected
    assert current == {a, s}
    assert cert['derived_a'] == 1 and cert['derived_b_xor_c'] == 1
    # Enumerate majority's complete table, then apply a=1 and P=0.
    exact = {a0 | (b0 << 1) | (c0 << 2)
             for a0 in (0, 1) for b0 in (0, 1) for c0 in (0, 1)
             if a0+b0+c0 < 2}
    assert set(cert['majority_zero_rows']) == exact
    assert not any((row & 1) == 1 and (((row >> 1) ^ (row >> 2)) & 1) == 1
                   for row in exact)
    assert cert['excluded_inputs'] == 1 << (3*m+3)
    # Zero input: F=G=P=majority=0, so s=0 retains a witness.
    assert cert['independent_zero_witness_at_s_zero'] is True
    return {'m':m, 'valid':True, 'bytes':path.stat().st_size,
            'replay_seconds_including_read':perf_counter()-start}


if __name__ == '__main__':
    for path in sorted((ROOT/'engine'/'receipts').glob('synthetic-certificate-m*.json')):
        print(verify(path))
