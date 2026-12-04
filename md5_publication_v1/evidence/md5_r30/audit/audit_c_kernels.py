"""Audit experimental C kernels against the separate state implementation.

All expected MD5 values use hashlib.  The filter oracle reverses literal
steps, rather than using the author's simplified expressions for cuts 43..46.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import random
import struct
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import engine
from independent_reference import IV, MASK, step, inverse_step, word_index


def trace(x, length):
    msg = x.to_bytes(length, 'little')
    padded = msg + b'\x80' + b'\0' * (55 - length) + struct.pack('<Q', 8 * length)
    words = struct.unpack('<16I', padded)
    states = [IV]
    for i in range(64):
        states.append(step(states[-1], i, words[word_index(i)]))
    return words, states


def target_state49(target, length):
    words, _ = trace(0, length)
    final = tuple((v - u) & MASK for v, u in zip(struct.unpack('<4I', target), IV))
    state = final
    for i in range(63, 48, -1):
        state = inverse_step(state, i, words[word_index(i)])
    return final, state


def filter_oracle(x, length, cut, final, state49):
    words, states = trace(x, length)
    if cut == 61:
        return states[61][1] == final[0]
    state = state49
    for i in range(48, cut + 2, -1):
        state = inverse_step(state, i, words[word_index(i)])
    return states[cut][1] == state[0]


def main():
    started = time.perf_counter()
    rng = random.Random(0xC0FFEE30)
    digest_checks = 0
    for length in range(1, 5):
        xs = [0, 1, (1 << (8 * length)) - 1, 1 << (8 * length - 1)]
        xs += list(range(256)) if length == 1 else [rng.randrange(1 << (8 * length)) for _ in range(256)]
        for x in xs:
            assert engine.c_digest(x, length) == hashlib.md5(x.to_bytes(length, 'little')).digest()
            digest_checks += 1

    cases = []
    for length in range(1, 5):
        bound = 1 << (8 * length)
        windows = [(0, 256)] if length == 1 else [(0, 256), (bound - 256, bound)]
        for begin, end in windows:
            # Both a present target and one absent from this small scan window.
            present = begin + 173
            absent = (present + bound // 2) % bound
            for source in [present, absent]:
                target = hashlib.md5(source.to_bytes(length, 'little')).digest()
                final, s49 = target_state49(target, length)
                full = [x for x in range(begin, end) if hashlib.md5(x.to_bytes(length, 'little')).digest() == target]
                for cut in [43, 44, 45, 46, 61, 64]:
                    passing = full if cut == 64 else [x for x in range(begin, end) if filter_oracle(x, length, cut, final, s49)]
                    for stop in (False, True):
                        result = engine.run(target.hex(), length, 8 * length, cut, stop, begin, end)
                        examined_end = full[0] + 1 if stop and full else end
                        expected_matches = full[:1] if stop else full
                        expected_pass = [x for x in passing if x < examined_end]
                        assert result['visited'] == examined_end - begin, result
                        assert result['matches'] == len(expected_matches), result
                        assert result['first'] == (expected_matches[0] if expected_matches else None), result
                        assert result['checksum'] == sum(expected_matches), result
                        assert result['stage_survivors'] == len(expected_pass), result
                        assert result['full_checks'] == (examined_end - begin if cut == 64 else len(expected_pass)), result
                        cases.append({'length': length, 'begin': begin, 'end': end, 'cut': cut,
                                      'stop': stop, 'target': target.hex(),
                                      'visited': result['visited'], 'matches': result['matches'],
                                      'stage_survivors': result['stage_survivors']})

    # Check that an empty interval and an all-ones input preserve uint64 bounds.
    target = hashlib.md5((2**32 - 1).to_bytes(4, 'little')).hexdigest()
    for cut in [43, 44, 45, 46, 61, 64]:
        result = engine.run(target, 4, 32, cut, False, 2**32, 2**32)
        assert result['visited'] == result['matches'] == result['full_checks'] == 0
        assert result['first'] is None
        result = engine.run(target, 4, 32, cut, False, 2**32 - 1, 2**32)
        assert result['visited'] == result['matches'] == 1
        assert result['first'] == 2**32 - 1
    checked = [ROOT / 'src' / n for n in ('md5_model.py', 'generate_c.py', 'kernels.c', 'kernels.so', 'engine.py')]
    receipt = {'status': 'PASS', 'digest_checks': digest_checks,
               'scan_counter_checks': len(cases), 'edge_interval_checks': 12,
               'elapsed_seconds': time.perf_counter() - started,
               'code_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in checked},
               'oracle': 'Independent Python step reversal, hashlib final digest; no author simplified formula used in filter expectations',
               'timings': 'Not audited by this script; all scans here are correctness checks only',
               'cases': cases}
    dst = Path(__file__).with_name('c_kernel_audit_receipt.json')
    dst.write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({k:v for k,v in receipt.items() if k != 'cases'}, indent=2))


if __name__ == '__main__':
    main()
