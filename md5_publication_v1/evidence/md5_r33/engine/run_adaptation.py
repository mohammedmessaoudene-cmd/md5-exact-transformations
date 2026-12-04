"""One predeclared diagnostic change on the preserved pilot targets."""
import hashlib
import json
from pathlib import Path

from run import ROOT, start_worker, write_json


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    destination = ROOT / "receipts/ADAPTATION_SUMMARY.json"
    if destination.exists():
        raise FileExistsError("preserve the existing adaptation receipt")
    protocol = ROOT / "PROTOCOL.json"
    manifest = {
        "protocol_sha256": sha(protocol),
        "adaptation_protocol_sha256": sha(ROOT / "ADAPTATION_PROTOCOL.json"),
        "exact_py_sha256": sha(ROOT / "exact.py"),
        "run_py_sha256": sha(ROOT / "run.py"),
        "runner_sha256": sha(Path(__file__)),
        "fresh_independent_confirmation": False,
    }
    write_json(ROOT / "receipts/ADAPTATION_EXECUTION_SOURCES.json", manifest)
    cases = json.loads((ROOT / "receipts/PILOT_TARGETS.json").read_text())["cases"]
    rows = []
    for case in cases:
        name = case["case"].replace("pilot", "affine")
        receipt = start_worker(case["target"], protocol, ("--witness-storage", "affine"))
        receipt.update(case=name, **manifest)
        write_json(ROOT / "receipts" / (name + ".json"), receipt)
        if receipt["outcome"] == "UNSAT":
            raise AssertionError("a generated satisfiable target cannot be UNSAT")
        rows.append({"case": name, "target": case["target"], "status": receipt["status"],
                     "outcome": receipt["outcome"],
                     "elapsed_seconds": receipt["wall_seconds_including_subprocess"]})
    write_json(destination, rows)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
