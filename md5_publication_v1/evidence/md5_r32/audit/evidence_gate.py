"""Independent rejection gate for research receipts.

This checks witnesses and basic cost accounting. It never certifies a general
MD5 inverse: a general claim always requires a separate mathematical review.
Synthetic tests below exercise false-positive risks, not a candidate algorithm.
"""
import copy
import hashlib
import json
import math
from pathlib import Path


def is_time(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and value >= 0


def check(receipt):
    errors = []
    if receipt.get('status') != 'VERIFIED':
        return {'decision': 'NO_PREIMAGE_EVIDENCE', 'errors': ['status is not VERIFIED'], 'general_success': False}
    target = receipt.get('target_hex', '')
    try:
        target_bytes = bytes.fromhex(target)
        if len(target_bytes) != 16 or len(target) != 32:
            raise ValueError('digest must contain exactly 128 bits')
        message = bytes.fromhex(receipt['message_hex'])
    except (ValueError, TypeError, KeyError):
        return {'decision': 'INVALID', 'errors': ['invalid full digest or message encoding'], 'general_success': False}
    if hashlib.md5(message).digest() != target_bytes:
        errors.append('witness is not a preimage of the full MD5 digest')
    domain = receipt.get('domain', {})
    if domain.get('encoding') != 'fixed_length_little_endian':
        errors.append('domain encoding not explicit or unsupported by this gate')
    if domain.get('length_bytes') != len(message):
        errors.append('witness outside the declared byte length')
    bits = domain.get('free_low_bits')
    if not isinstance(bits, int) or isinstance(bits, bool) or bits < 1 or bits > 8 * len(message):
        errors.append('invalid numeric domain')
    elif int.from_bytes(message, 'little') >= 1 << bits:
        errors.append('witness outside the declared integer domain')
    if errors:
        return {'decision': 'INVALID', 'errors': errors, 'general_success': False}

    cost = receipt.get('cost', {})
    fields = ['preparation_seconds', 'search_seconds', 'verification_seconds', 'precomputation_seconds', 'total_charged_seconds']
    for field in fields:
        if not is_time(cost.get(field)):
            errors.append(f'missing or invalid cost: {field}')
    if not errors:
        minimum = sum(cost[field] for field in fields[:-1])
        if cost['total_charged_seconds'] + 1e-12 < minimum:
            errors.append('total omits declared work')
    baseline = receipt.get('baseline', {})
    if receipt.get('stop_rule') not in ('first_preimage', 'whole_domain'):
        errors.append('missing or unsupported stopping rule')
    if baseline.get('target_hex') != target:
        errors.append('baseline target differs')
    if baseline.get('domain') != domain:
        errors.append('baseline domain differs')
    if baseline.get('stop_rule') != receipt.get('stop_rule'):
        errors.append('baseline stopping rule differs')
    if not is_time(baseline.get('total_charged_seconds')):
        errors.append('missing or invalid baseline time')
    for flag in ['precomputation_accounted', 'memory_accounted', 'fresh_targets_after_freeze', 'independent_reproduction']:
        if receipt.get(flag) is not True:
            errors.append(f'additional evidence required: {flag}')
    if errors:
        return {'decision': 'WITNESS_ONLY', 'errors': errors, 'general_success': False}
    if cost['total_charged_seconds'] >= baseline['total_charged_seconds']:
        return {'decision': 'NO_COST_BENEFIT', 'errors': [], 'general_success': False}
    # A true declaration is not a proof of its generality. No automatic success.
    return {'decision': 'GENERAL_REVIEW_REQUIRED' if receipt.get('general_claim') else 'LOCAL_BENEFIT_CANDIDATE',
            'errors': [], 'general_success': False,
            'limit': 'metadata declarations need provenance checks; finite timings do not establish a general inverse'}


def main():
    # Synthetic receipt: the numbers are deliberately invented test fixtures,
    # never experimental performance measurements.
    message = bytes([7, 0, 0, 0])
    target = hashlib.md5(message).hexdigest()
    domain = {'encoding': 'fixed_length_little_endian', 'length_bytes': 4, 'free_low_bits': 8}
    good = {'status': 'VERIFIED', 'target_hex': target, 'message_hex': message.hex(), 'domain': domain,
            'stop_rule': 'first_preimage', 'general_claim': False,
            'cost': {'preparation_seconds': 1, 'search_seconds': 1, 'verification_seconds': 1,
                     'precomputation_seconds': 1, 'total_charged_seconds': 4},
            'baseline': {'target_hex': target, 'domain': copy.deepcopy(domain),
                         'stop_rule': 'first_preimage', 'total_charged_seconds': 5},
            'precomputation_accounted': True, 'memory_accounted': True,
            'fresh_targets_after_freeze': True, 'independent_reproduction': True}
    cases = []
    def case(name, edit, expected):
        r = copy.deepcopy(good)
        edit(r)
        answer = check(r)
        assert answer['decision'] == expected, (name, answer)
        assert answer['general_success'] is False
        cases.append({'name': name, 'expected': expected, 'actual': answer})
    case('local receipt has no general scope', lambda r: None, 'LOCAL_BENEFIT_CANDIDATE')
    case('self-claimed generality never auto-passes', lambda r: r.update(general_claim=True), 'GENERAL_REVIEW_REQUIRED')
    case('known witness cannot convert timeout to success', lambda r: r.update(status='UNKNOWN'), 'NO_PREIMAGE_EVIDENCE')
    case('wrong witness', lambda r: r.update(message_hex='08000000'), 'INVALID')
    case('truncated digest', lambda r: r.update(target_hex=target[:8]), 'INVALID')
    case('wrong length', lambda r: r['domain'].update(length_bytes=3), 'INVALID')
    case('wrong numeric domain', lambda r: r['domain'].update(free_low_bits=2), 'INVALID')
    case('unaccounted preprocessing', lambda r: r['cost'].update(precomputation_seconds=10), 'WITNESS_ONLY')
    case('unfair stop criterion', lambda r: r['baseline'].update(stop_rule='whole_domain'), 'WITNESS_ONLY')
    case('missing stop criterion on both sides', lambda r: (r.pop('stop_rule'), r['baseline'].pop('stop_rule')), 'WITNESS_ONLY')
    case('wrong baseline target', lambda r: r['baseline'].update(target_hex='00'*16), 'WITNESS_ONLY')
    case('wrong baseline domain', lambda r: r['baseline']['domain'].update(free_low_bits=24), 'WITNESS_ONLY')
    case('NaN time', lambda r: r['cost'].update(total_charged_seconds=float('nan')), 'WITNESS_ONLY')
    case('negative time', lambda r: r['cost'].update(search_seconds=-1), 'WITNESS_ONLY')
    case('missing memory evidence', lambda r: r.update(memory_accounted=False), 'WITNESS_ONLY')
    case('training target reused', lambda r: r.update(fresh_targets_after_freeze=False), 'WITNESS_ONLY')
    case('no independent reproduction', lambda r: r.update(independent_reproduction=False), 'WITNESS_ONLY')
    case('correct but slower', lambda r: r['cost'].update(total_charged_seconds=6), 'NO_COST_BENEFIT')
    result = {'status': 'PASS', 'checks': len(cases), 'synthetic_fixtures_only': True,
              'not_a_general_inverse_verifier': True, 'cases': cases}
    Path(__file__).with_name('EVIDENCE_GATE_TESTS.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'cases'}, indent=2))


if __name__ == '__main__':
    main()
