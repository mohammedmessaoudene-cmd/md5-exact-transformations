"""Replay one preserved experimental case in an isolated temporary directory."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("stage", choices=("baseline", "affine"))
    cli.add_argument("case", type=int, choices=(1, 2))
    args = cli.parse_args()
    targets = json.loads((ROOT / "receipts/PILOT_TARGETS.json").read_text())["cases"]
    target = targets[args.case - 1]["target"]
    source = ROOT / "baseline" if args.stage == "baseline" else ROOT
    with tempfile.TemporaryDirectory(prefix="r33-replay-") as directory:
        isolated = Path(directory)
        for name in ("exact.py", "run.py", "PROTOCOL.json"):
            shutil.copyfile(source / name, isolated / name)
        shutil.copytree(ROOT / "reference", isolated / "reference",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        command = [sys.executable, "-B", str(isolated / "run.py"), "solve", target]
        if args.stage == "affine":
            command += ["--witness-storage", "affine"]
        subprocess.run(command, cwd=isolated, check=True, timeout=20)


if __name__ == "__main__":
    main()
