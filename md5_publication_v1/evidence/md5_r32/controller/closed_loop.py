"""Resume a frozen, reviewed scientific work plan; never invent a discovery.

The LLM supervisor supplies hypotheses, proofs and a reviewed plan. This local
driver executes registered jobs, checks their inputs and records checkpoints.
It has intentionally no automatic GENERAL_SUCCESS transition.
"""
import argparse
import datetime
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess
import time


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def atomic(path, value):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + '.tmp')
    with tmp.open('w') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def within(root, name):
    p = (root / name).resolve()
    if not p.is_relative_to(root):
        raise ValueError('Plan path escapes its project root')
    return p


def fingerprint(job):
    # A display identifier does not change the reviewed computation.
    contents = {k: v for k, v in job.items() if k != 'id'}
    return hashlib.sha256(json.dumps(contents, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def verify_files(root, entries):
    for name, expected in entries.items():
        if digest(within(root, name)) != expected:
            raise ValueError('Changed or missing evidence: ' + name)


def process_identity(pid):
    """Linux process birth identifier; avoids mistaking PID reuse for a job."""
    try:
        fields = Path(f'/proc/{int(pid)}/stat').read_text().rsplit(')', 1)[1].split()
        return {'pid': int(pid), 'start_time': fields[19], 'state': fields[0]}
    except (OSError, ValueError, IndexError, TypeError):
        return None


def validate_receipt(root, run_dir, path, key, expected_outputs, expected_hash=None):
    if expected_hash is not None and digest(path) != expected_hash:
        raise ValueError('Stored receipt changed: ' + path.name)
    receipt = json.loads(path.read_text())
    if receipt.get('fingerprint') != key or receipt.get('general_inverse_found') is not False:
        raise ValueError('Invalid receipt identity or scientific claim: ' + path.name)
    status = receipt.get('execution_status')
    if status not in ('COMPLETED', 'UNKNOWN', 'FAILED', 'INVALID', 'INTERRUPTED'):
        raise ValueError('Invalid execution status in receipt: ' + path.name)
    if status == 'COMPLETED':
        if receipt.get('return_code') != 0 or set(receipt['outputs_sha256']) != set(expected_outputs):
            raise ValueError('Incomplete successful receipt: ' + path.name)
        for name, required_fields in expected_outputs.items():
            value = json.loads(within(root, name).read_text())
            if any(value.get(k) != v for k, v in required_fields.items()):
                raise ValueError('Changed scientific output: ' + name)
    verify_files(root, receipt['outputs_sha256'])
    verify_files(run_dir, {receipt['stdout_file']: receipt['stdout_sha256'],
                           receipt['stderr_file']: receipt['stderr_sha256']})
    return receipt


def run(plan_path, run_dir):
    plan_path = Path(plan_path).resolve()
    root = plan_path.parent.parent.resolve()
    run_dir = Path(run_dir).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    with (run_dir / 'controller.lock').open('a+') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError('Another controller or its live job holds this checkpoint')
        plan = json.loads(plan_path.read_text())
        if plan.get('schema') != 1 or plan.get('scientific_claim') != 'OPEN':
            raise ValueError('This driver supports only an OPEN research mission')
        jobs = plan['jobs']
        ids = [job['id'] for job in jobs]
        if len(ids) != len(set(ids)):
            raise ValueError('Duplicate job identifiers')
        for job in jobs:
            if not isinstance(job['id'], str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', job['id']):
                raise ValueError('Job identifier must be a simple filename component')
            command = job['argv']
            if not isinstance(command, list) or not command or not all(isinstance(x, str) for x in command):
                raise ValueError('argv must be a nonempty reviewed list, not a shell string')
            timeout = float(job['timeout_seconds'])
            if not math.isfinite(timeout) or not 0 < timeout <= 60:
                raise ValueError('Use bounded jobs of at most sixty seconds')
        state_path = run_dir / 'CHECKPOINT.json'
        if state_path.exists():
            state = json.loads(state_path.read_text())
            if state.get('mission_id') != plan['mission_id']:
                raise ValueError('Checkpoint belongs to a different mission')
            if state.get('scientific_status') != 'OPEN':
                raise ValueError('Scientific review is outside this driver')
            if state.get('general_inverse_found', False) is not False:
                raise ValueError('This driver cannot accept a self-declared general success')
        else:
            state = {'schema': 1, 'mission_id': plan['mission_id'],
                     'scientific_status': 'OPEN', 'execution_status': 'READY',
                     'general_inverse_found': False, 'completed': {}, 'attempted': {}, 'events': []}
        state.setdefault('attempted', {})
        active = state.get('active_job') or {}
        observed = process_identity(active.get('pid'))
        if (observed and observed['state'] != 'Z'
                and observed['start_time'] == active.get('start_time')):
            state.update(execution_status='BLOCKED', updated_at=stamp())
            state['events'].append({'at': stamp(), 'event': 'ORPHAN_JOB_STILL_RUNNING',
                                    'job': active.get('job'), 'pid': observed['pid']})
            atomic(state_path, state)
            raise RuntimeError('An interrupted job is still alive; review it before resuming')
        if state.get('execution_status') == 'RUNNING':
            state['events'].append({'at': stamp(), 'event': 'RECOVERED_INTERRUPTED_RUN'})
        state.update(execution_status='RUNNING', controller_pid=os.getpid(),
                     plan_sha256=digest(plan_path), updated_at=stamp(),
                     general_inverse_found=False, active_job=None)
        atomic(state_path, state)
        newly_executed = 0
        skipped = 0
        review_required = 0
        try:
            for job in jobs:
                key = fingerprint(job)
                verify_files(root, job['inputs_sha256'])
                canonical_receipt = run_dir / (key + '.json')
                if key not in state['attempted'] and key not in state['completed'] and canonical_receipt.exists():
                    # Recover the journal-first commit if the controller stopped
                    # after writing its receipt but before updating the checkpoint.
                    recovered = validate_receipt(root, run_dir, canonical_receipt, key, job['expected_json'])
                    entry = {'job': job['id'], 'receipt': canonical_receipt.name,
                             'receipt_sha256': digest(canonical_receipt)}
                    state['attempted'][key] = entry
                    if recovered['execution_status'] == 'COMPLETED':
                        state['completed'][key] = entry
                    state['events'].append({'at': stamp(), 'event': 'RECOVERED_COMMITTED_RECEIPT', 'job': job['id']})
                    atomic(state_path, state)
                if key in state['completed']:
                    old = state['completed'][key]
                    receipt_path = within(run_dir, old['receipt'])
                    receipt = validate_receipt(root, run_dir, receipt_path, key,
                                               job['expected_json'], old['receipt_sha256'])
                    if receipt['execution_status'] != 'COMPLETED':
                        raise ValueError('An unfinished receipt cannot be a completed job')
                    skipped += 1
                    continue
                if key in state['attempted']:
                    old = state['attempted'][key]
                    receipt = validate_receipt(root, run_dir, within(run_dir, old['receipt']), key,
                                               job['expected_json'], old['receipt_sha256'])
                    state['events'].append({'at': stamp(), 'event': 'REVIEW_REQUIRED_BEFORE_RETRY',
                                            'job': job['id'], 'previous_status': receipt['execution_status']})
                    state['execution_status'] = 'CHECKPOINT'
                    review_required += 1
                    break
                command = job['argv']
                timeout = float(job['timeout_seconds'])
                started = time.perf_counter()
                base = job['id'] + '-' + key[:12]
                stdout_path, stderr_path = run_dir / (base + '.out'), run_dir / (base + '.err')
                state['active_job'] = {'job': job['id'], 'fingerprint': key, 'phase': 'STARTING'}
                atomic(state_path, state)
                with stdout_path.open('w') as out, stderr_path.open('w') as err:
                    process = subprocess.Popen(command, cwd=root, stdout=out, stderr=err,
                                               start_new_session=True, pass_fds=(lock.fileno(),))
                    identity = process_identity(process.pid) or {'pid': process.pid}
                    state['active_job'].update(identity, phase='RUNNING')
                    atomic(state_path, state)
                    try:
                        code = process.wait(timeout=timeout)
                        status = 'COMPLETED' if code == 0 else 'FAILED'
                    except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
                        try:
                            os.killpg(process.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                        process.wait()
                        code = process.returncode
                        status = 'UNKNOWN' if isinstance(exc, subprocess.TimeoutExpired) else 'INTERRUPTED'
                state['active_job'] = None
                receipt = {'job_id': job['id'], 'fingerprint': key, 'at': stamp(),
                           'execution_status': status, 'return_code': code,
                           'elapsed_seconds': time.perf_counter() - started,
                           'inputs_sha256': job['inputs_sha256'], 'outputs_sha256': {},
                           'stdout_file': stdout_path.name, 'stderr_file': stderr_path.name,
                           'stdout_sha256': digest(stdout_path), 'stderr_sha256': digest(stderr_path),
                           'general_inverse_found': False}
                if code == 0:
                    try:
                        for name, required_fields in job['expected_json'].items():
                            path = within(root, name)
                            value = json.loads(path.read_text())
                            if any(value.get(k) != v for k, v in required_fields.items()):
                                raise ValueError('Unexpected scientific receipt: ' + name)
                            receipt['outputs_sha256'][name] = digest(path)
                    except (OSError, ValueError, TypeError, AttributeError) as exc:
                        receipt.update(execution_status='INVALID', output_error=str(exc))
                receipt_path = canonical_receipt
                atomic(receipt_path, receipt)
                newly_executed += 1
                entry = {'job': job['id'], 'receipt': receipt_path.name,
                         'receipt_sha256': digest(receipt_path)}
                state['attempted'][key] = entry
                if receipt['execution_status'] != 'COMPLETED':
                    state['events'].append({'at': stamp(), 'event': receipt['execution_status'], 'job': job['id']})
                    state['execution_status'] = 'CHECKPOINT'
                    atomic(state_path, state)
                    if receipt['execution_status'] == 'INVALID':
                        raise ValueError('Invalid output; diagnostic receipt retained: ' + receipt_path.name)
                    break
                state['completed'][key] = entry
                state['events'].append({'at': stamp(), 'event': 'RECEIPT_RECORDED', 'job': job['id']})
                atomic(state_path, state)
            else:
                state['execution_status'] = 'CHECKPOINT'
                state['events'].append({'at': stamp(), 'event': 'REGISTERED_PLAN_COMPLETED',
                                        'meaning': 'Research remains OPEN; no general success inferred'})
        except Exception as exc:
            state['execution_status'] = 'BLOCKED'
            state['events'].append({'at': stamp(), 'event': 'INTEGRITY_OR_EXECUTION_ERROR', 'detail': str(exc)})
            raise
        finally:
            state.update(updated_at=stamp(), scientific_status='OPEN', general_inverse_found=False)
            atomic(state_path, state)
        answer = {'scientific_status': state['scientific_status'],
                  'execution_status': state['execution_status'],
                  'newly_executed_jobs': newly_executed, 'skipped_validated_jobs': skipped,
                  'jobs_requiring_review': review_required,
                  'registered_jobs': len(jobs), 'general_inverse_found': False,
                  'checkpoint': str(state_path)}
        print(json.dumps(answer, ensure_ascii=False, indent=2))
        return answer


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--plan', type=Path, default=Path(__file__).with_name('PLAN.json'))
    parser.add_argument('--run-dir', type=Path, default=Path(__file__).with_name('run'))
    args = parser.parse_args()
    run(args.plan, args.run_dir)
