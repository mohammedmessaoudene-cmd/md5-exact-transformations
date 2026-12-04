"""R32: exact zero-set normalizations by units; self-contained replay.

No candidate scan is used. MD5 witnesses were already known from R31 and
are used only to certify algebraic obstructions, not to claim inversion.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import random
import struct
import time

HERE = Path(__file__).resolve().parent
MASK = (1 << 32) - 1
MOD = 1 << 32


def load_reference():
    path = HERE / 'reference' / 'independent_reference.py'
    spec = importlib.util.spec_from_file_location('independent_md5_reference', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def valuation(x: int, n: int = 32) -> int:
    x &= (1 << n) - 1
    return n if x == 0 else (x & -x).bit_length() - 1


def direct_residual(ref, x: int, target: bytes, cut: int) -> int:
    """Forward MD5 versus literal backwards steps; no R30 shortcut formulas."""
    _, states = ref.trace4(x)
    backwards = tuple((a - b) & MASK for a, b in
                      zip(struct.unpack('<4I', target), ref.IV))
    words = ref.words4(x)
    # After reversing step cut+4, a-register contains Q_cut.
    for i in range(63, cut + 2, -1):
        backwards = ref.inverse_step(backwards, i, words[ref.word_index(i)])
    return (states[cut][1] - backwards[0]) & MASK


def odd_multiplier(x: int) -> int:
    rotate = ((x << 9) | (x >> 23)) & MASK
    return (2 * ((x >> 17) ^ rotate) + 1) & MASK


def main():
    started = time.perf_counter()
    rng = random.Random(0x523332554e495453)
    ref = load_reference()
    witnesses = json.loads((HERE / 'INPUT_WITNESSES.json').read_text())
    replay = []
    unit_checks = 0
    for witness in witnesses:
        x = witness['true_root']
        prefix = witness['truncated_prefix']
        k = witness['k']
        lowmask = (1 << k) - 1
        target = bytes.fromhex(witness['target_hex'])
        cut = witness['cut']
        assert prefix == (x & lowmask)
        digest, _ = ref.trace4(x)
        assert digest == target == hashlib.md5(x.to_bytes(4, 'little')).digest()
        root_residual = direct_residual(ref, x, target, cut)
        prefix_residual = direct_residual(ref, prefix, target, cut)
        assert root_residual == 0
        assert (prefix_residual & lowmask) == witness['residual_low_k_bits'] != 0
        multipliers = [1, 3, 5, MASK, odd_multiplier(prefix)]
        multipliers += [rng.getrandbits(32) | 1 for _ in range(123)]
        for u in multipliers:
            transformed = (u * prefix_residual) & MASK
            assert (transformed & lowmask) != 0
            assert valuation(transformed) == valuation(prefix_residual)
            unit_checks += 1
        replay.append({**witness, 'root_residual': root_residual,
                       'prefix_residual_full32': prefix_residual,
                       'prefix_valuation': valuation(prefix_residual),
                       'tested_odd_multipliers': len(multipliers),
                       'all_unit_transforms_keep_invalid_true_prefix': True,
                       'no_ordinary_integer_polynomial_obtainable_by_any_odd_multiplier': True})

    exhaustive_pairs = 0
    exhaustive_zero_tests = 0
    exhaustive_by_width = []
    for n in range(1, 9):
        m = 1 << n
        pairs = 0
        tests = 0
        for r in range(m):
            for u in range(1, m, 2):
                g = u * r % m
                assert valuation(g, n) == valuation(r, n)
                for k in range(1, n + 1):
                    low = (1 << k) - 1
                    assert (g & low == 0) == (r & low == 0)
                    tests += 1
                pairs += 1
        exhaustive_by_width.append({'width': n, 'pairs': pairs, 'divisibility_tests': tests})
        exhaustive_pairs += pairs
        exhaustive_zero_tests += tests

    positives = []
    for _ in range(128):
        a = rng.getrandbits(32) | 1
        b = rng.getrandbits(32)
        y = rng.getrandbits(32)
        root = ((y - b) * pow(a, -1, MOD)) & MASK
        residual = (odd_multiplier(root) * ((a * root + b - y) & MASK)) & MASK
        assert residual == 0
        positives.append({'a': a, 'b': b, 'y': y, 'root': root, 'residual': residual,
                          'candidates_enumerated': 0,
                          'method': 'inverse of known odd affine coefficient'})

    canonical_checks = 0
    for r in [0, 1, MASK, 1 << 31, 1 << 16] + [rng.getrandbits(32) for _ in range(1024)]:
        v = valuation(r)
        if r == 0:
            u, normal = 1, 0
        else:
            u, normal = pow(r >> v, -1, MOD), 1 << v
        assert u & 1
        assert u * r & MASK == normal == (r & -r)
        canonical_checks += 1

    mutants = [{'transformation': 'multiply by 2', 'nonzero_input': 1 << 31,
                'output': (2 * (1 << 31)) & MASK},
               {'transformation': 'square', 'nonzero_input': 1 << 16,
                'output': ((1 << 16) ** 2) & MASK}]
    assert all(m['nonzero_input'] != 0 and m['output'] == 0 for m in mutants)

    files = [HERE / 'INPUT_WITNESSES.json', HERE / 'reference' / 'independent_reference.py',
             Path(__file__)]
    summary = {
        'status': 'PASS',
        'mathematical_result': 'Odd multiplication preserves every modulo-2^k zero test, not only full zeros.',
        'md5_scope': 'Standard complete MD5; 4-byte little-endian integer input; necessary scalar residuals cuts 43..46.',
        'targets': len(set(w['target_hex'] for w in witnesses)),
        'md5_witnesses_replayed': len(replay),
        'full_md5_root_cross_checks': len(replay),
        'odd_multiplier_md5_witness_checks': unit_checks,
        'exhaustive_small_width_pairs': exhaustive_pairs,
        'exhaustive_small_width_divisibility_tests': exhaustive_zero_tests,
        'exhaustive_by_width': exhaustive_by_width,
        'synthetic_factorization_direct_root_controls': len(positives),
        'canonical_normalization_checks': canonical_checks,
        'counterexamples_to_nonunit_transforms': mutants,
        'new_md5_preimages_found': 0,
        'general_md5_inversion': 'NOT_ACHIEVED',
        'root_generation_caveat': 'Known R31 roots are only replayed as certificates; positive direct roots belong to a synthetic factored family.',
        'sha256': {str(p.relative_to(HERE)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
        'elapsed_seconds': time.perf_counter() - started,
    }
    (HERE / 'MD5_UNIT_WITNESSES.json').write_text(json.dumps(replay, indent=2) + '\n')
    (HERE / 'POSITIVE_FACTORIZATION_CONTROLS.json').write_text(json.dumps(positives, indent=2) + '\n')
    (HERE / 'SUMMARY.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
