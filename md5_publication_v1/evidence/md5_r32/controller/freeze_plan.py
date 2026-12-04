"""Freeze the reviewed validation jobs for this already executed campaign."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def job(name, script, files, expected):
    inputs = {str(p): hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
              for p in sorted(set([script] + files))}
    return {'id': name, 'kind': 'independent_validation',
            'argv': ['python3', script], 'timeout_seconds': 30,
            'inputs_sha256': inputs, 'expected_json': expected}


def main():
    model = 'coordinates/reference/md5_model.py'
    jobs = [
        job('false-success-gate', 'audit/evidence_gate.py', [],
            {'audit/EVIDENCE_GATE_TESTS.json': {'status': 'PASS', 'not_a_general_inverse_verifier': True}}),
        job('cross-review', 'audit/cross_review.py', [model,
            'zeros/MD5_UNIT_WITNESSES.json', 'coordinates/INTERNAL_NONBIJECTIONS.json',
            'coordinates/PROOF_AND_RESULT.md', 'zeros/PREUVE_UNITES.md',
            'history/R4/RAPPORT_R4.md'],
            {'audit/CROSS_REVIEW.json': {'status': 'PASS', 'general_success': False}}),
        job('full-equation', 'coordinates/exact_equation.py', [model,
            'coordinates/nonlinear_coordinates.py', 'coordinates/reference/native_z3.py',
            'coordinates/PRIVATE_SOURCES.json'],
            {'coordinates/EQUATION_AUDIT.json': {'status': 'PASS', 'equation_is_a_solver': False}}),
        job('independent-certificate-replay', 'coordinates/verify_certificates.py', [
            'coordinates/reference/independent_reference.py',
            'coordinates/CERTIFICATES.json', 'coordinates/INTERNAL_NONBIJECTIONS.json'],
            {'coordinates/INDEPENDENT_AUDIT.json': {'status': 'PASS'}}),
    ]
    plan = {'schema': 1, 'mission_id': 'MD5_PREIMAGE_R32', 'scientific_claim': 'OPEN',
            'purpose': 'Validate and checkpoint two completed mathematical investigations; not a new inverse search.',
            'jobs': jobs}
    path = ROOT / 'controller/PLAN.json'
    path.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'plan': str(path), 'jobs': len(jobs),
                      'plan_sha256': hashlib.sha256(path.read_bytes()).hexdigest()}))


if __name__ == '__main__':
    main()
