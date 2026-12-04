"""Package reviewed artifacts without unrelated search results or transfers."""
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parent / 'MD5_R32_BOUCLE_AUDITEE.zip'


def included(path):
    rel = path.relative_to(ROOT)
    if any(x.startswith('.') or x == '__pycache__' for x in rel.parts):
        return False
    if path.suffix in ('.pyc', '.zip', '.lock') or path.name in ('MANIFEST_SHA256.json', 'PACKAGE_RECEIPT.json'):
        return False
    if rel.parts[0] == 'history':
        if 'refreshed' in rel.parts or path.name.startswith(('search_', 'download_', 'materialize_')):
            return False
        if len(rel.parts) == 2:
            return path.name in ('AUDIT_HISTORIQUE.md', 'CAMPAIGN_MATRIX.md',
                                 'HISTORY_COVERAGE.json', 'ARCHIVE_PROVENANCE.json', 'REVIEW_MANIFEST.json')
        return path.suffix in ('.md', '.txt', '.json', '.py')
    return path.suffix in ('.txt', '.md', '.json', '.py', '.smt2', '.out', '.err')


def main():
    required = [
        'PROMPTS_ADAPTES_MD5.txt', 'RAPPORT_R32.txt', 'MISSION_MD5_AUTONOME.json',
        'AUTOMATION_RECEIPT.json', 'audit/CONTROLLER_TESTS.json', 'audit/CONTROLLER_REVIEW.txt',
        'audit/CROSS_REVIEW.json', 'audit/WIDTH_REVIEW.json',
        'controller/PLAN.json', 'controller/run/CHECKPOINT.json',
        'history/HISTORY_COVERAGE.json', 'history/width_probe_extension/SUMMARY.json',
    ]
    assert all((ROOT / name).is_file() for name in required)
    for name in ['audit/CONTROLLER_TESTS.json', 'audit/CROSS_REVIEW.json', 'audit/WIDTH_REVIEW.json']:
        assert json.loads((ROOT / name).read_text())['status'] == 'PASS'
    assert json.loads((ROOT / 'results/DECISION.json').read_text())['general_inverse_found'] is False
    files = sorted(p for p in ROOT.rglob('*') if p.is_file() and included(p))
    manifest = {str(p.relative_to(ROOT)): {'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
                                          'bytes': p.stat().st_size} for p in files}
    manifest_path = ROOT / 'MANIFEST_SHA256.json'
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    with zipfile.ZipFile(OUTPUT, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for p in files + [manifest_path]:
            archive.write(p, str(Path('md5_r32') / p.relative_to(ROOT)))
    with zipfile.ZipFile(OUTPUT) as archive:
        assert archive.testzip() is None
        for name, item in manifest.items():
            assert hashlib.sha256(archive.read('md5_r32/' + name)).hexdigest() == item['sha256']
    result = {'file': str(OUTPUT), 'bytes': OUTPUT.stat().st_size, 'members': len(files) + 1,
              'sha256': hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
              'archive_integrity': 'PASS', 'general_inverse_found': False,
              'historical_archives_omitted': 'Already durable originals; extracted reports and provenance are included.',
              'search_and_transfer_payloads_omitted': True}
    (ROOT / 'PACKAGE_RECEIPT.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
