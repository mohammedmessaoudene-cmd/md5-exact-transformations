"""Reproduce a preserved case without overwriting evidence files."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PACKAGE=ROOT.parent


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('stage',choices=('scalar','dag'))
    cli.add_argument('case',choices=('k2-contains','k2-opposite','k8-contains','k8-opposite','k20-contains','k20-opposite'))
    args=cli.parse_args()
    public=json.loads((ROOT/'receipts/PILOT_CASES.json').read_text())['cases']
    case=next(c for c in public if c['case']==args.case)
    source=ROOT/'baseline' if args.stage=='scalar' else ROOT
    protocol=ROOT/'PROTOCOL.json' if args.stage=='scalar' else ROOT/'ADAPTATION_PROTOCOL.json'
    if args.stage=='dag':case={**case,'normal_form_mode':'dag'}
    with tempfile.TemporaryDirectory(prefix='r35-replay-') as directory:
        target=Path(directory);(target/'engine').mkdir()
        for name in ('affine.py','run.py'):
            shutil.copyfile(source/name,target/'engine'/name)
        shutil.copyfile(protocol,target/'engine/PROTOCOL.json')
        shutil.copytree(PACKAGE/'reference/r33',target/'reference/r33',
                        ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        command=[sys.executable,'-B',str(target/'engine/run.py'),'solve',
                 '--case-json',json.dumps(case),'--protocol',str(target/'engine/PROTOCOL.json')]
        subprocess.run(command,check=True,timeout=20)


if __name__=='__main__':main()
