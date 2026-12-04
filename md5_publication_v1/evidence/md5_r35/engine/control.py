"""Positive and negative synthetic controls; no cryptographic conclusion."""
import json
from itertools import product
from pathlib import Path
from time import perf_counter
from affine import Factor, Limits, affine_refute


def parity(scope, rhs=0):
    return Factor(tuple(scope), frozenset(r for r in range(1 << len(scope))
                                         if r.bit_count() % 2 == rhs))


def build(m):
    assert m >= 3
    a, b, c, s = range(3*m, 3*m+4)
    factors = []
    for i in range(m):
        scope = [i, (i+1) % m, m+i]
        if i == 0:
            scope += [a, s]
        factors.append(parity(scope))
    for i in range(m):
        factors.append(parity((m+i, 2*m+i, 2*m+(i+1) % m)))
    factors += [parity((a, b, c)), Factor((a, b, c), frozenset((0, 1, 2, 4)))]
    return factors, s


def manual_certificate(m):
    start = perf_counter()
    factors, s = build(m)
    a, b, c = range(3*m, 3*m+3)
    accumulator = 0
    nodes = []
    for i in range(m):
        left = sum(1 << v for v in factors[i].scope)
        right = sum(1 << v for v in factors[m+i].scope)
        accumulator ^= left ^ right
        nodes.append({"left_factor": i, "right_factor": m+i,
                      "sum_mask_hex": hex(accumulator)})
    assert accumulator == ((1 << a) | (1 << s))
    certificate = {"m": m, "cube_fixed": {str(s): 1}, "pair_sums": nodes,
                   "derived_a": 1, "derived_b_xor_c": 1,
                   "majority_zero_rows": [0, 1, 2, 4],
                   "excluded_inputs": 1 << (3*m+3),
                   "independent_zero_witness_at_s_zero": True}
    certificate["construction_seconds"] = perf_counter()-start
    return certificate


def main():
    root = Path(__file__).resolve().parent
    (root / "receipts").mkdir(exist_ok=True)
    receipts = []
    for m in (3, 8, 32):
        factors, s = build(m)
        excluded = affine_refute(factors, {s: 1}, Limits(seconds=10))
        retained = affine_refute(factors, {s: 0}, Limits(seconds=10))
        assert excluded["status"] == "EXCLUDED"
        assert retained["status"] != "EXCLUDED"
        certificate = manual_certificate(m)
        (root / "receipts" / f"synthetic-certificate-m{m}.json").write_text(
            json.dumps(certificate, indent=2)+"\n")
        receipts.append({"m":m,"excluded":excluded,"retained":retained,
                         "excluded_inputs":certificate["excluded_inputs"]})
    (root / "receipts/SYNTHETIC_CONTROLS.json").write_text(json.dumps(receipts,indent=2)+"\n")
    print(json.dumps([{ "m":r['m'],"excluded_inputs":r['excluded_inputs'],
                      "status":r['excluded']['status'],"seconds":r['excluded']['elapsed_seconds']}
                     for r in receipts],indent=2))


if __name__ == '__main__':
    main()
