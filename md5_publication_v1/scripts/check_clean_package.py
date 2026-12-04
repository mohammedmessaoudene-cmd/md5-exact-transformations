#!/usr/bin/env python3
"""Check the delivered archive by rebuilding it in a separate extraction."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import sys
import tempfile
import time
import zipfile

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_ROOT = "md5_publication_v1"
PAPER = "MD5_Exact_Transformations_Research_Report.pdf"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def pdf_content(path):
    pdf = PdfReader(path)
    return len(pdf.pages), [" ".join((p.extract_text() or "").split()) for p in pdf.pages]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path,
                        default=ROOT.parent / "MD5_Article_IEEE_Codex_Complete.zip")
    args = parser.parse_args()
    archive_path = args.archive.resolve()
    started = time.perf_counter()
    records = []
    with tempfile.TemporaryDirectory(prefix="md5-publication-clean-") as tmp:
        temporary = Path(tmp)
        with zipfile.ZipFile(archive_path) as archive:
            names = archive.namelist()
            if len(names) != len(set(names)):
                raise ValueError("Duplicate archive paths")
            for item in archive.infolist():
                path = PurePosixPath(item.filename)
                if path.is_absolute() or ".." in path.parts or path.parts[0] != ARCHIVE_ROOT:
                    raise ValueError("Unsafe archive path")
                if stat.S_ISLNK(item.external_attr >> 16):
                    raise ValueError("Unexpected symlink")
            manifest = archive.read(ARCHIVE_ROOT + "/MANIFEST.sha256").decode("utf-8")
            expected = set()
            for line in manifest.splitlines():
                checksum, relative = line.split("  ", 1)
                name = ARCHIVE_ROOT + "/" + relative
                if name in expected or digest(archive.read(name)) != checksum:
                    raise ValueError("Manifest mismatch: " + relative)
                expected.add(name)
            if set(names) != expected | {ARCHIVE_ROOT + "/MANIFEST.sha256"}:
                raise ValueError("Unmanifested files")
            archive.extractall(temporary)
        extracted = temporary / ARCHIVE_ROOT
        stable = sorted((extracted / "data").glob("*.json"))
        stable += sorted((extracted / "data").glob("*.csv"))
        stable += sorted((extracted / "manuscript/generated").glob("*.tex"))
        before = {p.relative_to(extracted).as_posix(): p.read_bytes() for p in stable}
        paper_before = pdf_content(extracted / PAPER)
        commands = [
            [sys.executable, "scripts/build_analysis.py"],
            [sys.executable, "scripts/build_math_claims.py"],
            [sys.executable, "scripts/verify_artifact.py", "--replay-case"],
            [sys.executable, "scripts/build.py", "--skip-analysis"],
        ]
        environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        for command in commands:
            began = time.perf_counter()
            result = subprocess.run(command, cwd=extracted, env=environment,
                                    text=True, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, timeout=180)
            record = {"command": ["python3"] + command[1:], "exit_code": result.returncode,
                      "elapsed_seconds": time.perf_counter() - began,
                      "output": result.stdout.replace(str(temporary), "<temporary-extraction>")}
            records.append(record)
            if result.returncode:
                raise RuntimeError(json.dumps(record, indent=2))
        for relative, raw in before.items():
            if (extracted / relative).read_bytes() != raw:
                raise ValueError("Derived content changed: " + relative)
        paper_after = pdf_content(extracted / PAPER)
        if paper_after != paper_before:
            raise ValueError("Rebuilt PDF page count or extracted text changed")
        quick = json.loads((extracted / "reproduction/QUICK_VERIFICATION.json").read_text())
        if quick["status"] != "PASS":
            raise ValueError("Finite verification did not pass")
        result = {
            "status": "PASS",
            "checked_archive": archive_path.name,
            "checked_archive_sha256": digest(archive_path.read_bytes()),
            "archive_manifest_verified": True,
            "manifest_entries": len(expected),
            "derived_files_byte_equal": len(before),
            "pdf_page_count_and_extracted_text_equal": True,
            "pdf_pages": paper_after[0],
            "finite_verification_status": quick["status"],
            "same_host_and_dependencies": True,
            "external_team_reproduction": False,
            "full_historical_benchmarks_rerun": False,
            "scope_note": "The tested payload predates inclusion of this receipt. The final archive is separately byte-verified by package_release.py.",
            "elapsed_seconds": time.perf_counter() - started,
            "commands": records,
        }
    destination = ROOT / "reproduction/CLEAN_PACKAGE_CHECK.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "commands"}, indent=2))


if __name__ == "__main__":
    main()
