"""One declared implementation adaptation, with the same frozen public cubes."""
import json
from pathlib import Path
from run import ROOT, PACKAGE, child, sha, write


def main():
    path = ROOT/'receipts/ADAPTATION_SUMMARY.json'
    if path.exists():
        raise FileExistsError('preserve existing adaptation receipts')
    protocol = ROOT/'ADAPTATION_PROTOCOL.json'
    sources = {str(p.relative_to(PACKAGE)):sha(p) for p in
               [ROOT/'affine.py',ROOT/'run.py',Path(__file__),protocol]}
    write(ROOT/'receipts/ADAPTATION_SOURCES.json',sources)
    cases = json.loads((ROOT/'receipts/PILOT_CASES.json').read_text())['cases']
    baselines = {r['case']:r for r in json.loads((ROOT/'receipts/PILOT_SUMMARY.json').read_text())}
    summary=[]
    for original in cases:
        case={**original,'normal_form_mode':'dag'}
        result=child(case,protocol)
        write(ROOT/'receipts'/('dag-'+case['case']+'.json'),result)
        audit=json.loads((ROOT/'receipts'/(case['case']+'-audit.json')).read_text())
        matches=audit['native_full64_audit']['matches']
        if result['status'].startswith('EXCLUDED') and matches:
            raise AssertionError('DAG excluded a previously audited nonempty cube')
        baseline=baselines[case['case']]
        row={'case':case['case'],'cube_size':1<<case['free_low_bits'],
             'status':result['status'],'new_affine_exclusion':result['new_affine_exclusion'],
             'filter_process_seconds':result['elapsed_process_seconds'],
             'direct_best_cut':baseline['direct_best_cut'],
             'direct_median_seconds':baseline['direct_median_seconds'],
             'audit_matches':matches}
        summary.append(row)
        print(json.dumps(row),flush=True)
    write(path,summary)


if __name__=='__main__':
    main()
