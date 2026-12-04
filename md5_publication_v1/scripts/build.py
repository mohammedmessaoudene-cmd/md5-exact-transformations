#!/usr/bin/env python3
"""Rebuild the analysis and IEEEtran manuscript without editing archived evidence."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"
FINAL = ROOT / "MD5_Exact_Transformations_Research_Report.pdf"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", choices=("auto", "tectonic", "latexmk"), default="auto")
    parser.add_argument("--skip-analysis", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    if not args.skip_analysis:
        subprocess.run([sys.executable, str(ROOT/"scripts/build_analysis.py")], check=True)
    engine = args.engine
    if engine == "auto":
        engine = "tectonic" if shutil.which("tectonic") else "latexmk"
    if not shutil.which(engine):
        raise SystemExit("Install Tectonic or a TeX Live distribution with latexmk; see REPRODUCE.md.")
    if engine == "tectonic":
        command = ["tectonic", "main.tex", "--outdir", str(OUT),
                   "--keep-logs", "--keep-intermediates", "--untrusted"]
    else:
        command = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
                   "-file-line-error", "-outdir="+str(OUT), "main.tex"]
    result = subprocess.run(command, cwd=ROOT/"manuscript", text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (OUT/"build_console.txt").write_text(result.stdout)
    if result.returncode:
        print(result.stdout)
        raise SystemExit(result.returncode)
    pdf=OUT/"main.pdf"
    if not pdf.exists() or not pdf.read_bytes().startswith(b"%PDF-"):
        raise SystemExit("The engine did not produce a PDF.")
    shutil.copy2(pdf, FINAL)
    log=(OUT/"main.log").read_text(errors="replace")
    warnings=[line.strip() for line in log.splitlines()
              if "Overfull" in line or "undefined" in line.lower()
              or "Missing character:" in line or "Citation " in line]
    record={"engine":engine,"command":command,"pdf":FINAL.name,
            "sha256":hashlib.sha256(FINAL.read_bytes()).hexdigest(),
            "bytes":FINAL.stat().st_size,"review_flags":warnings,
            "external_peer_review":False}
    try:
        from pypdf import PdfReader
        reader=PdfReader(FINAL)
        record["pages"]=len(reader.pages)
        record["extracted_words"]=sum(len((p.extract_text() or "").split()) for p in reader.pages)
    except ImportError:
        record["page_count"]="not_checked_pypdf_unavailable"
    (OUT/"BUILD_RECEIPT.json").write_text(json.dumps(record,indent=2)+"\n")
    (ROOT/"reproduction/BUILD_RECEIPT.json").write_text(json.dumps(record,indent=2)+"\n")
    shutil.copy2(OUT/"main.log", ROOT/"reproduction/LATEX_BUILD.log")
    print(json.dumps(record,indent=2))
    if warnings:
        raise SystemExit("PDF built, but review flags must be resolved before a release.")

if __name__=="__main__":
    main()

