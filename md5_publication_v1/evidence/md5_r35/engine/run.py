"""Frozen pilot of sound group exclusion on self-generated MD5 targets."""
import argparse
import hashlib
import importlib.util
import json
import resource
import secrets
import statistics
import subprocess
import sys
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT.parent
sys.path.insert(0, str(PACKAGE / "reference/r33"))
spec = importlib.util.spec_from_file_location("r33_runner", PACKAGE / "reference/r33/run.py")
r33 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r33)
from exact import Budget, BudgetStop, Contradiction
from affine import Limits, affine_refute


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True)+"\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def solve(case, protocol):
    start = perf_counter()
    p = protocol["limits"]
    budget = Budget(time_seconds=p["total_inner_seconds"],
                    max_ops=p["preprocess_work_units"])
    result = {"case": case["case"], "target": case["target"], "begin":case["begin"],
              "free_low_bits":case["free_low_bits"], "cube_size":1<<case["free_low_bits"],
              "status":"UNKNOWN", "new_affine_exclusion":False,
              "candidate":None, "candidate_hash_verified":False,
              "normal_form_mode":case.get("normal_form_mode","scalar"),
              "compact_md5_exclusion_certificate":False,
              "source_message_received":False, "phases_seconds":{}}
    phase = perf_counter()
    try:
        graph, net, outputs, factors = r33.build_md5(budget)
        target = bytes.fromhex(case["target"])
        fixed = r33.target_fixed(net, outputs, target)
        k = case["free_low_bits"]
        if not 0 <= case["begin"] <= (1<<32)-(1<<k) or case["begin"] % (1<<k):
            raise ValueError("cube must be an aligned public uint32 interval")
        for i, variable in enumerate(net.input_bits):
            if i >= k:
                fixed[variable] = (case["begin"] >> i) & 1
        result["phases_seconds"]["build"] = perf_counter()-phase
        phase = perf_counter()
        reduced, assigned, aliases = r33.simplify(factors, fixed, budget)
        known = r33.propagated_fixed(assigned, aliases)
        result["phases_seconds"]["preprocess"] = perf_counter()-phase
        result["preprocess_status"] = "CONSISTENT"
        result["preprocess_metrics"] = dict(budget.metrics)
        result["reduced"] = r33.describe(reduced)
        result["input_bits_known_after_preprocess"] = len(set(net.input_bits)&set(known))
        if all(v in known for v in net.input_bits):
            value = sum(known[v] << i for i,v in enumerate(net.input_bits))
            if hashlib.md5(value.to_bytes(4,"little")).digest() != target:
                raise AssertionError("fully fixed input does not match complete digest")
            result.update(status="RESTRICTED_CANDIDATE", candidate=value,
                          candidate_hash_verified=True)
        else:
            remaining = max(0.0, p["total_inner_seconds"]-(perf_counter()-start))
            phase = perf_counter()
            analysis = affine_refute(reduced, {}, Limits(
                seconds=remaining, work=p["affine_work_units"], passes=p["affine_passes"],
                basis_words=p["basis_words_64bit"],
                normal_form_mode=case.get("normal_form_mode","scalar")))
            result["phases_seconds"]["affine"] = perf_counter()-phase
            result["affine"] = analysis
            if analysis["status"] == "EXCLUDED":
                result.update(status="EXCLUDED_AFFINE", new_affine_exclusion=True)
            else:
                result["status"] = analysis["status"]
    except Contradiction as exc:
        result.update(status="EXCLUDED_PREPROCESS", preprocess_status="CONTRADICTION",
                      reason=str(exc), preprocess_metrics=dict(budget.metrics))
        result["phases_seconds"]["preprocess_incomplete"] = perf_counter()-phase
    except BudgetStop as exc:
        result.update(status="UNKNOWN_PREPROCESS_BUDGET", reason=exc.status,
                      stopped_phase=exc.phase, preprocess_metrics=dict(budget.metrics))
    except MemoryError:
        result.update(status="UNKNOWN_MEMORY", reason="address-space limit")
    result["elapsed_inner_seconds"] = perf_counter()-start
    result["peak_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return result


def child(case, protocol_path):
    protocol = json.loads(protocol_path.read_text())
    start = perf_counter()
    command = [sys.executable, "-B", str(ROOT/"run.py"), "solve",
               "--case-json", json.dumps(case), "--protocol", str(protocol_path.resolve())]
    try:
        done = subprocess.run(command, capture_output=True, text=True, check=False,
                              timeout=protocol["limits"]["hard_subprocess_seconds"])
    except subprocess.TimeoutExpired:
        return {**case,"status":"UNKNOWN_HARD_TIME","new_affine_exclusion":False,
                "candidate":None,"elapsed_process_seconds":perf_counter()-start}
    if done.returncode:
        raise RuntimeError(done.stderr)
    result = json.loads(done.stdout)
    result["elapsed_process_seconds"] = perf_counter()-start
    return result


def pilot(protocol_path):
    protocol = json.loads(protocol_path.read_text())
    paths = ROOT/"receipts"
    if (paths/"PILOT_CASES.json").exists():
        raise FileExistsError("preserved experiment; replay individual public case")
    paths.mkdir(exist_ok=True)
    source = int.from_bytes(secrets.token_bytes(4),"little")
    target = hashlib.md5(source.to_bytes(4,"little")).hexdigest()
    cases = []
    audit_expectation = {}
    for k in protocol["pilot"]["free_low_bits"]:
        base = source & ~((1<<k)-1)
        for variant,begin in (("contains",base),("opposite",base^(1<<31))):
            name = f"k{k}-{variant}"
            cases.append({"case":name,"free_low_bits":k,"begin":begin,"target":target})
            audit_expectation[name] = variant == "contains"
    private = ROOT/"private_control/SOURCE.json"
    write(private,{"source_integer":source,"target":target,"known_contains":audit_expectation})
    write(paths/"PILOT_CASES.json",{"cases":cases,"protocol_sha256":sha(protocol_path),
          "source_file_sha256":sha(private),"source_metadata_is_public_domain_information":True})
    execution_sources = {str(p.relative_to(PACKAGE)):sha(p)
                         for p in sorted(PACKAGE.rglob('*.py')) if '__pycache__' not in p.parts}
    write(paths/"EXECUTION_SOURCES.json",execution_sources)
    # Compiled reference is prepared before any solver result is inspected.
    sys.path.insert(0,str(PACKAGE/"reference/r30/src"))
    import engine as native
    for value in (0,1,source,source^(1<<31)):
        assert native.c_digest(value,4)==hashlib.md5(value.to_bytes(4,"little")).digest()
    receipts = []
    for case in cases:
        result = child(case,protocol_path)
        write(paths/(case["case"]+".json"), result)
        if audit_expectation[case['case']] and result['status'].startswith('EXCLUDED'):
            raise AssertionError("excluded a cube containing the known witness")
        begin,end=case['begin'],case['begin']+(1<<case['free_low_bits'])
        full=native.run(target,4,32,64,False,begin,end)
        baseline=[]
        for cut in (43,61):
            repeats=[native.run(target,4,32,cut,True,begin,end) for _ in range(3)]
            assert all((r['matches']>0)==(full['matches']>0) for r in repeats)
            baseline.append({'cut':cut,'median_seconds':statistics.median(r['total_seconds'] for r in repeats),
                             'runs':repeats})
        if result['status'].startswith('EXCLUDED'):
            assert full['matches']==0,"false negative exclusion"
        if result.get('candidate') is not None:
            value=result['candidate']
            assert begin<=value<end and hashlib.md5(value.to_bytes(4,'little')).hexdigest()==target
        independent=None
        if case['free_low_bits']<=8:
            hits=[value for value in range(begin,end)
                  if hashlib.md5(value.to_bytes(4,'little')).hexdigest()==target]
            assert len(hits)==full['matches'] and (hits[0] if hits else None)==full['first']
            independent={'hashlib_values_tested':end-begin,'hits':hits}
        audit={'case':case['case'],'native_full64_audit':full,'baselines':baseline,
               'hashlib_exhaustive_audit':independent,
               'source_containment_check':audit_expectation[case['case']],
               'complete_source_not_given_to_solver':True}
        write(paths/(case['case']+'-audit.json'),audit)
        best=min(baseline,key=lambda x:x['median_seconds'])
        receipts.append({'case':case['case'],'cube_size':end-begin,'status':result['status'],
                         'new_affine_exclusion':result['new_affine_exclusion'],
                         'filter_process_seconds':result['elapsed_process_seconds'],
                         'direct_best_cut':best['cut'],'direct_median_seconds':best['median_seconds'],
                         'audit_matches':full['matches']})
        print(json.dumps(receipts[-1]),flush=True)
    write(paths/"PILOT_SUMMARY.json",receipts)
    return receipts


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('command',choices=('solve','pilot'))
    cli.add_argument('--case-json')
    cli.add_argument('--protocol',type=Path,default=ROOT/'PROTOCOL.json')
    args=cli.parse_args()
    if args.command=='solve':
        protocol=json.loads(args.protocol.read_text())
        cap=protocol['limits']['address_space_bytes']
        resource.setrlimit(resource.RLIMIT_AS,(cap,cap))
        print(json.dumps(solve(json.loads(args.case_json),protocol),indent=2))
    else:
        pilot(args.protocol)


if __name__=='__main__':
    main()
