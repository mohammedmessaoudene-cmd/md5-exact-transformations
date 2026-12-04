"""Independent audit of fixed-four-byte MD5 endpoint filters.

This is a correctness oracle, not a performance implementation.  No C source
from the experiment is imported.  Running this file writes a JSON receipt next
to it.  Inputs x denote exactly x.to_bytes(4, 'little').
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import random
import struct
import time

MASK = (1 << 32) - 1
IV = (0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476)
K = tuple(int(abs(math.sin(i + 1)) * (1 << 32)) for i in range(64))
SHIFTS = (7, 12, 17, 22) * 4 + (5, 9, 14, 20) * 4 + (4, 11, 16, 23) * 4 + (6, 10, 15, 21) * 4


def rol(x, s):
    x &= MASK
    return ((x << s) | (x >> (32 - s))) & MASK


def ror(x, s):
    x &= MASK
    return ((x >> s) | (x << (32 - s))) & MASK


def function(i, b, c, d):
    if i < 16:
        return ((b & c) | ((~b) & d)) & MASK
    if i < 32:
        return ((d & b) | ((~d) & c)) & MASK
    if i < 48:
        return b ^ c ^ d
    return (c ^ (b | (~d))) & MASK


def word_index(i):
    if i < 16:
        return i
    if i < 32:
        return (5 * i + 1) % 16
    if i < 48:
        return (3 * i + 5) % 16
    return (7 * i) % 16


def step(state, i, word):
    a, b, c, d = state
    out = (b + rol(a + function(i, b, c, d) + K[i] + word, SHIFTS[i])) & MASK
    return d, out, b, c


def inverse_step(state, i, word):
    aa, bb, cc, dd = state
    a = (ror(bb - cc, SHIFTS[i]) - function(i, cc, dd, aa) - K[i] - word) & MASK
    return a, cc, dd, aa


def words4(x):
    assert 0 <= x <= MASK
    return (x, 0x80) + (0,) * 12 + (32, 0)


def trace4(x):
    words = words4(x)
    states = [IV]
    for i in range(64):
        states.append(step(states[-1], i, words[word_index(i)]))
    digest = struct.pack('<4I', *((u + v) & MASK for u, v in zip(states[-1], IV)))
    return digest, states


def prepare_from_digest(digest):
    assert len(digest) == 16
    state = tuple((u - v) & MASK for u, v in zip(struct.unpack('<4I', digest), IV))
    words = words4(0)
    for i in range(63, 48, -1):
        assert word_index(i) != 0
        state = inverse_step(state, i, words[word_index(i)])
    q46, q49, q48, q47 = state
    constant45 = (ror(q49 - q48, 6) - function(48, q48, q47, q46) - K[48]) & MASK
    return state, constant45


def main():
    start = time.perf_counter()
    rng = random.Random(0x20261204)
    inverse_checks = 0
    for i in range(64):
        for _ in range(64):
            st = tuple(rng.getrandbits(32) for _ in range(4))
            word = rng.getrandbits(32)
            assert inverse_step(step(st, i, word), i, word) == st
            inverse_checks += 1

    values = [0, 1, 0xff, 0x100, 0x80000000, 0xffffffff]
    values += [rng.getrandbits(32) for _ in range(2048)]
    endpoint_checks = 0
    filter45_checks = 0
    filter46_checks = 0
    for x in values:
        digest, states = trace4(x)
        assert digest == hashlib.md5(x.to_bytes(4, 'little')).digest()
        endpoint, constant = prepare_from_digest(digest)
        assert endpoint == states[49]
        endpoint_checks += 1
        assert (states[45][1] + x) & MASK == constant
        filter45_checks += 1
        assert states[46][1] == endpoint[0]
        filter46_checks += 1

    # Exhaustive audit of a restricted domain.  The domain size does not alter
    # the message length: every input still contains exactly four bytes.
    domain_size = 1 << 12
    table = [trace4(x) for x in range(domain_size)]
    targets = [0, 1, 17, 255, 256, 1023, 2048, 4095]
    exhaustive = []
    for source in targets:
        target_digest = hashlib.md5(source.to_bytes(4, 'little')).digest()
        endpoint, constant = prepare_from_digest(target_digest)
        forward_matches, endpoint_matches, filter45, filter46 = [], [], [], []
        for x, (digest, states) in enumerate(table):
            if digest == target_digest:
                forward_matches.append(x)
            if states[49] == endpoint:
                endpoint_matches.append(x)
            if (states[45][1] + x) & MASK == constant:
                filter45.append(x)
            if states[46][1] == endpoint[0]:
                filter46.append(x)
        assert forward_matches == endpoint_matches
        assert set(forward_matches) <= set(filter45)
        assert set(forward_matches) <= set(filter46)
        exhaustive.append({'source': source, 'target': target_digest.hex(),
                           'full_matches': forward_matches,
                           'endpoint_matches': endpoint_matches,
                           'filter45_survivors': filter45,
                           'filter46_survivors': filter46})
    receipt = {
        'status': 'PASS',
        'scope': 'MD5 standard, all 64 steps, exactly four input bytes, x little-endian',
        'independence': 'Independent Python implementation; no experimental C source imported',
        'inverse_step_checks': inverse_checks,
        'hashlib_checks': len(values),
        'state_after49_matches': endpoint_checks,
        'necessary_filter45_matches': filter45_checks,
        'necessary_filter46_matches': filter46_checks,
        'exhaustive_domain_size': domain_size,
        'exhaustive_targets': exhaustive,
        'elapsed_seconds': time.perf_counter() - start,
        'limits': ['Correctness audit, not a speed benchmark',
                   'A necessary 32-bit filter is not a sufficient preimage condition',
                   'Each candidate x still has to be visited by the tested scan',
                   'This does not establish a practical general MD5 inverse']}
    destination = Path(__file__).with_name('independent_reference_receipt.json')
    destination.write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({k: v for k, v in receipt.items() if k != 'exhaustive_targets'}, indent=2))


if __name__ == '__main__':
    main()
