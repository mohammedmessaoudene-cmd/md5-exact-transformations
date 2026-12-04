#!/usr/bin/env python3
"""Create and byte-verify the publication ZIP, excluding build intermediates."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_ROOT = "md5_publication_v1"
MANIFEST = "MANIFEST.sha256"
INVENTORY = "release/PACKAGE_INVENTORY.json"
EXCLUDED_COMPONENTS = {"__pycache__", ".pytest_cache", ".git", ".venv"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".o", ".so"}


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def payload_files():
    result = []
    for path in ROOT.rglob("*"):
        rel = path.relative_to(ROOT)
        if rel.parts[0] == "build" or any(p in EXCLUDED_COMPONENTS for p in rel.parts):
            continue
        if path.is_symlink():
            raise ValueError("Symlinks must be resolved explicitly: " + str(rel))
        if path.is_file() and path.suffix not in EXCLUDED_SUFFIXES and str(rel) != MANIFEST:
            if "\n" in rel.as_posix() or "\r" in rel.as_posix():
                raise ValueError("Unsupported newline in filename")
            result.append((rel.as_posix(), path))
    return sorted(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=ROOT.parent / "MD5_Article_IEEE_Codex_Complete.zip")
    args = parser.parse_args()
    output = args.output.expanduser().resolve()
    if output == ROOT or ROOT in output.parents:
        raise SystemExit("Write the ZIP outside the project to avoid self-inclusion.")
    output.parent.mkdir(parents=True, exist_ok=True)

    required = ["README.md", "AGENTS.md", "REPRODUCE.md", "manuscript/main.tex",
                "MD5_Exact_Transformations_Research_Report.pdf",
                "handoff/CODEX_MASTER_PROMPT_FR.md", "evidence/PROVENANCE.json",
                "reviews/DECISIONS_AND_CORRECTIONS.md", "reproduction/BUILD_RECEIPT.json"]
    for name in required:
        if not (ROOT / name).is_file():
            raise FileNotFoundError(name)

    preliminary = [(name, path) for name, path in payload_files() if name != INVENTORY]
    inventory = {
        "version": "1.0.0",
        "archive_root": ARCHIVE_ROOT,
        "payload_files_excluding_manifest_and_inventory": len(preliminary),
        "payload_bytes_excluding_manifest_and_inventory": sum(p.stat().st_size for _, p in preliminary),
        "preserved_evidence_files": len(json.loads((ROOT / "evidence/PROVENANCE.json").read_text())["files"]),
        "paper_sha256": sha256((ROOT / required[4]).read_bytes()),
        "excluded": ["build/", "__pycache__/", ".pytest_cache/", ".git/", ".venv/",
                     "*.pyc", "*.pyo", "*.o", "*.so"],
        "meaning": "Integrity inventory; not a certificate of scientific truth.",
    }
    (ROOT / INVENTORY).write_text(json.dumps(inventory, indent=2) + "\n")

    files = payload_files()
    records = [(name, sha256(path.read_bytes()), path.stat().st_size) for name, path in files]
    manifest_text = "".join(digest + "  " + name + "\n" for name, digest, _ in records)
    (ROOT / MANIFEST).write_bytes(manifest_text.encode("utf-8"))

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, path in files:
            archive.write(path, ARCHIVE_ROOT + "/" + name)
        archive.write(ROOT / MANIFEST, ARCHIVE_ROOT + "/" + MANIFEST)

    with zipfile.ZipFile(output) as archive:
        expected = {ARCHIVE_ROOT + "/" + name for name, _, _ in records}
        expected.add(ARCHIVE_ROOT + "/" + MANIFEST)
        names = archive.namelist()
        if set(names) != expected or len(names) != len(expected):
            raise ValueError("ZIP inventory mismatch or duplicate names")
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or ".." in path.parts or path.parts[0] != ARCHIVE_ROOT:
                raise ValueError("Unsafe archive path: " + name)
        if archive.read(ARCHIVE_ROOT + "/" + MANIFEST).decode("utf-8") != manifest_text:
            raise ValueError("Manifest mismatch")
        for name, digest, size in records:
            raw = archive.read(ARCHIVE_ROOT + "/" + name)
            if len(raw) != size or sha256(raw) != digest:
                raise ValueError("Archive bytes differ: " + name)
        if archive.testzip() is not None:
            raise ValueError("ZIP CRC verification failed")

    receipt = {
        "status": "PASS", "zip": output.name,
        "sha256": sha256(output.read_bytes()), "bytes": output.stat().st_size,
        "archived_files_including_manifest": len(records) + 1,
        "uncompressed_bytes": sum(size for _, _, size in records) + len(manifest_text.encode()),
        "manifest_sha256": sha256((ROOT / MANIFEST).read_bytes()),
        "each_payload_stream_verified": True, "duplicate_paths": False,
        "traversal_paths": False, "publicly_published": False,
    }
    receipt_path = output.with_suffix(".receipt.json")
    receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
