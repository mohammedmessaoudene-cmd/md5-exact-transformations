"""Cross-review of R32 claims using a different residual implementation.

The zero-set experiment uses literal reverse state transitions. This audit
replays its witnesses with R30's closed-form necessary word expressions.
It does not run a new preimage search or certify general inversion.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import struct

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
model_path = ROOT / 'coordinates/reference/md5_model.py'
spec = importlib.util.spec_from_file_location('r32_cross_model', model_path)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def main():
    receipts = json.loads((ROOT / 'zeros/MD5_UNIT_WITNESSES.json').read_text())
    checked = []
    for rec in receipts:
        target = bytes.fromhex(rec['target_hex'])
        source = rec['true_root']
        assert hashlib.md5(source.to_bytes(4, 'little')).digest() == target
        ctx = model.reverse_known_suffix(target, 4)
        residuals = []
        for x in (source, rec['truncated_prefix']):
            words = struct.unpack('<16I', model.pad(x.to_bytes(4, 'little')))
            _, qs = model.compression(words)
            backward_word = model.necessary_value(x, 4, rec['cut'], ctx)
            residuals.append((qs[rec['cut']] - backward_word) & model.MASK)
        assert residuals == [0, rec['prefix_residual_full32']]
        assert residuals[1] % (1 << rec['k']) == rec['residual_low_k_bits'] != 0
        checked.append({'target': rec['target_hex'], 'cut': rec['cut'],
                        'source': source, 'prefix': rec['truncated_prefix'],
                        'prefix_residual': residuals[1], 'k': rec['k']})

    a, b, c, d = model.IV
    assert model.phi(0, b, c, d) == c
    assert (a + c + model.K[0]) & model.MASK == 0xd76aa477
    internal_checks = []
    for record in json.loads((ROOT / 'coordinates/INTERNAL_NONBIJECTIONS.json').read_text()):
        if record['status'] != 'SAT':
            continue
        vals, hashes = [], []
        for x in (record['x'], record['x_prime']):
            words = struct.unpack('<16I', model.pad(x.to_bytes(4, 'little')))
            _, qs = model.compression(words)
            vals.append(qs[record['step']])
            hashes.append(hashlib.md5(x.to_bytes(4, 'little')).hexdigest())
        assert vals[0] == vals[1] == record['internal_word']
        assert hashes == [record['message_md5'], record['other_message_md5']]
        assert hashes[0] != hashes[1]
        internal_checks.append(record['step'])

    historical_q2 = []
    for message in (b'qE^8', b'Og<Z'):
        words = struct.unpack('<16I', model.pad(message))
        _, qs = model.compression(words)
        assert qs[2] == 29772783
        historical_q2.append({'message_hex': message.hex(), 'Q2': qs[2],
                              'full_md5': hashlib.md5(message).hexdigest()})
    assert historical_q2[0]['full_md5'] != historical_q2[1]['full_md5']

    files = [model_path, ROOT / 'zeros/MD5_UNIT_WITNESSES.json',
             ROOT / 'coordinates/INTERNAL_NONBIJECTIONS.json',
             ROOT / 'coordinates/PROOF_AND_RESULT.md', ROOT / 'zeros/PREUVE_UNITES.md',
             ROOT / 'history/R4/RAPPORT_R4.md']
    out = {
        'status': 'PASS',
        'md5_unit_witnesses_cross_checked_with_closed_form_model': checked,
        'Q1_constant_algebra_checked': True,
        'internal_noninjectivity_cross_checked': internal_checks,
        'R4_existing_Q2_counterexample_checked_in_current_model': historical_q2,
        'scope_review': {
            'coordinate_equation': 'Exact equivalence of four state words; not a root solver.',
            'coordinate_separation': 'Specific residual identities after four named coordinates, two targets.',
            'odd_units': 'All odd multipliers preserve every modulo-2^k zero test.',
            'integer_polynomial_barrier': 'Fixed certified residuals, integer coefficients, original input coordinate.',
            'no_general_impossibility_inference': True,
            'no_new_full_md5_preimage_claim': True,
            'no_new_inversion_speedup_claim': True,
            'Q2_noninjectivity_not_new_in_this_project': True,
        },
        'general_success': False,
        'sha256': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
    }
    (HERE / 'CROSS_REVIEW.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k not in ('sha256', 'md5_unit_witnesses_cross_checked_with_closed_form_model')}, indent=2))


if __name__ == '__main__':
    main()
