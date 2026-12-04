"""Short integration tests of real process, cache and integrity failure modes.

All jobs are synthetic subprocesses in temporary directories. These tests do
not search MD5 preimages and do not treat process completion as science success.
"""
import contextlib
import fcntl
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
DRIVER = HERE.parent / 'controller/closed_loop.py'
spec = importlib.util.spec_from_file_location('tested_controller', DRIVER)
driver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(driver)

JOB = '''from pathlib import Path
import json
p = Path('execution_count.txt')
p.write_text(str(int(p.read_text()) + 1) if p.exists() else '1')
Path('result.json').write_text(json.dumps({'status': 'PASS', 'general_inverse_found': False}))
'''


class Fixture:
    def __init__(self, destination, script=JOB, timeout=2.0):
        self.root = destination
        (destination / 'controller').mkdir(parents=True)
        self.source = destination / 'job.py'
        self.source.write_text(script)
        self.plan_path = destination / 'controller/PLAN.json'
        self.run_dir = destination / 'controller/run'
        self.plan = {'schema': 1, 'mission_id': 'synthetic-controller-audit',
                     'scientific_claim': 'OPEN', 'jobs': [
                         {'id': 'first-name', 'argv': [sys.executable, 'job.py'],
                          'timeout_seconds': timeout,
                          'inputs_sha256': {'job.py': driver.digest(self.source)},
                          'expected_json': {'result.json': {'status': 'PASS', 'general_inverse_found': False}}}]}
        self.save_plan()

    def save_plan(self):
        self.plan_path.write_text(json.dumps(self.plan))

    def run(self):
        with contextlib.redirect_stdout(io.StringIO()):
            value = driver.run(self.plan_path, self.run_dir)
        assert value['scientific_status'] == 'OPEN'
        assert value['general_inverse_found'] is False
        return value

    def state(self):
        value = json.loads((self.run_dir / 'CHECKPOINT.json').read_text())
        assert value['scientific_status'] == 'OPEN'
        assert value['general_inverse_found'] is False
        return value

    def set_state(self, value):
        (self.run_dir / 'CHECKPOINT.json').write_text(json.dumps(value))

    def executions(self):
        p = self.root / 'execution_count.txt'
        return int(p.read_text()) if p.exists() else 0


def rejects(call, error=ValueError):
    try:
        call()
    except error:
        return
    raise AssertionError('operation unexpectedly accepted')


def main():
    start = time.perf_counter()
    cases = []
    with tempfile.TemporaryDirectory(prefix='md5-r32-controller-audit-') as folder:
        base = Path(folder)

        f = Fixture(base / 'deduplication')
        assert f.run()['newly_executed_jobs'] == 1
        assert f.run()['skipped_validated_jobs'] == 1
        f.plan['jobs'][0]['id'] = 'same-computation-new-name'
        f.save_plan()
        assert f.run()['skipped_validated_jobs'] == 1
        assert f.executions() == 1
        cases.append('same computation executes once, including after rename')

        f = Fixture(base / 'changed-output')
        f.run()
        (f.root / 'result.json').write_text('{"status":"PASS","general_inverse_found":false,"changed":true}')
        rejects(f.run)
        assert f.state()['execution_status'] == 'BLOCKED' and f.executions() == 1
        cases.append('modified proof output blocks reuse without rerunning')

        f = Fixture(base / 'changed-receipt')
        f.run()
        entry = next(iter(f.state()['completed'].values()))
        p = f.run_dir / entry['receipt']
        r = json.loads(p.read_text())
        r['elapsed_seconds'] = 0
        p.write_text(json.dumps(r))
        rejects(f.run)
        assert f.state()['execution_status'] == 'BLOCKED' and f.executions() == 1
        cases.append('modified execution receipt blocks reuse')

        f = Fixture(base / 'changed-source')
        f.run()
        f.source.write_text(JOB + '\n# changed code\n')
        rejects(f.run)
        assert f.state()['execution_status'] == 'BLOCKED' and f.executions() == 1
        cases.append('changed registered source blocks reuse')

        f = Fixture(base / 'timeout', JOB + '\nimport time\ntime.sleep(5)\n', 0.1)
        first = f.run()
        state = f.state()
        assert first['newly_executed_jobs'] == 1 and not state['completed']
        entry = next(iter(state['attempted'].values()))
        receipt = json.loads((f.run_dir / entry['receipt']).read_text())
        assert receipt['execution_status'] == 'UNKNOWN'
        executions = f.executions()
        second = f.run()
        assert second['newly_executed_jobs'] == 0 and second['jobs_requiring_review'] == 1
        assert f.executions() == executions
        cases.append('timeout stays UNKNOWN and identical resumption does not relaunch it')

        f = Fixture(base / 'exit-failure', JOB + '\nraise SystemExit(7)\n')
        f.run()
        entry = next(iter(f.state()['attempted'].values()))
        assert json.loads((f.run_dir / entry['receipt']).read_text())['execution_status'] == 'FAILED'
        assert f.run()['jobs_requiring_review'] == 1 and f.executions() == 1
        cases.append('failed process is retained and requires review before retry')

        f = Fixture(base / 'false-success', JOB.replace("'general_inverse_found': False", "'general_inverse_found': True"))
        rejects(f.run)
        state = f.state()
        assert not state['completed'] and state['execution_status'] == 'BLOCKED'
        entry = next(iter(state['attempted'].values()))
        receipt = json.loads((f.run_dir / entry['receipt']).read_text())
        assert receipt['execution_status'] == 'INVALID' and receipt['general_inverse_found'] is False
        assert 'output_error' in receipt
        cases.append('exit zero plus claimed scientific success retains an INVALID receipt')

        f = Fixture(base / 'stale-running')
        f.run()
        state = f.state()
        state.update(execution_status='RUNNING', active_job=None, controller_pid=-999)
        f.set_state(state)
        assert f.run()['skipped_validated_jobs'] == 1 and f.executions() == 1
        assert any(e['event'] == 'RECOVERED_INTERRUPTED_RUN' for e in f.state()['events'])
        cases.append('stale RUNNING recovers without replaying a completed job')

        f = Fixture(base / 'journal-first-crash')
        f.run()
        state = f.state()
        state.update(execution_status='RUNNING', completed={}, attempted={}, active_job=None)
        f.set_state(state)
        assert f.run()['skipped_validated_jobs'] == 1 and f.executions() == 1
        assert any(e['event'] == 'RECOVERED_COMMITTED_RECEIPT' for e in f.state()['events'])
        cases.append('receipt committed before checkpoint is recovered, not replayed')

        f = Fixture(base / 'live-orphan')
        f.run()
        process = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(5)'], start_new_session=True)
        try:
            identity = driver.process_identity(process.pid)
            assert identity and identity['state'] != 'Z'
            state = f.state()
            state.update(execution_status='RUNNING', active_job={**identity, 'job': 'tracked-interrupted-job'})
            f.set_state(state)
            rejects(f.run, RuntimeError)
            rejects(f.run, RuntimeError)
            assert f.executions() == 1
            assert f.state()['execution_status'] == 'BLOCKED'
        finally:
            os.killpg(process.pid, signal.SIGKILL)
            process.wait()
        cases.append('live tracked child blocks repeated resumption until it ends')

        f = Fixture(base / 'parallel-controller')
        f.run_dir.mkdir()
        with (f.run_dir / 'controller.lock').open('a+') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            rejects(f.run, RuntimeError)
        assert f.executions() == 0
        cases.append('concurrent controller cannot enter the same checkpoint')

        f = Fixture(base / 'unsafe-id')
        f.plan['jobs'][0]['id'] = '../outside'
        f.save_plan()
        rejects(f.run)
        assert f.executions() == 0
        cases.append('path traversal in a job identifier is rejected before execution')

    out = {'status': 'PASS', 'cases_passed': len(cases), 'cases': cases,
           'synthetic_jobs_only': True, 'new_md5_preimages_found': 0,
           'automatic_general_success_possible': False,
           'elapsed_seconds': time.perf_counter() - start,
           'controller_sha256': hashlib.sha256(DRIVER.read_bytes()).hexdigest(),
           'tests_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE / 'CONTROLLER_TESTS.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
