"""Verify retained historical source bytes, without claiming re-execution."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parent
COVERAGE = PROJECT / 'md5_r32/history/HISTORY_COVERAGE.json'


def main():
    snapshot = ROOT / 'history/snapshot'
    index_path = snapshot / 'SNAPSHOT_INDEX.json'
    local_index = json.loads(index_path.read_text()) if index_path.exists() else None
    coverage_path = snapshot / 'HISTORY_COVERAGE.json' if local_index else COVERAGE
    coverage = json.loads(coverage_path.read_text())
    checks = []
    for index, entry in enumerate(coverage['rows']):
        source = entry['source']
        path = snapshot / local_index['rows'][index]['path'] if local_index else Path(source['path'])
        if not path.exists():
            # The saved original path may belong to a previous workspace.
            parts = path.parts
            if 'md5_r32' in parts:
                path = PROJECT.joinpath(*parts[parts.index('md5_r32'):])
            elif 'md5_r30' in parts:
                path = PROJECT / 'md5_r32/history/R30/RAPPORT_R30.txt'
            elif 'md5_r31' in parts:
                path = PROJECT / 'md5_r32/history/R31/BILAN_R31.txt'
        actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        checks.append({'campaign': entry['campaign'], 'expected_sha256': source['sha256'],
                       'actual_sha256': actual, 'unchanged': actual == source['sha256']})
    result = {'status': 'PASS' if all(c['unchanged'] for c in checks) else 'INCOMPLETE_OR_CHANGED',
              'historical_reports': len(checks), 'unchanged_reports': sum(c['unchanged'] for c in checks),
              'historical_experiments_reexecuted_by_this_check': False,
              'history_coverage_sha256': hashlib.sha256(coverage_path.read_bytes()).hexdigest(),
              'checks': checks}
    (ROOT / 'history/HISTORY_INTEGRITY.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'checks'}, indent=2))
    if result['status'] != 'PASS':
        raise SystemExit(1)


if __name__ == '__main__':
    main()
