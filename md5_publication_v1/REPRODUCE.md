# Reproduction guide

## Environment

The publication assembly was checked with Python 3.12.16 and Tectonic 0.17.0.
The tested Python package versions are in requirements.txt and
reproduction/PUBLICATION_ENVIRONMENT.json. Existing campaign timing
environments are preserved separately under evidence/.

Use Python 3.10 or newer for the publication scripts; the preserved R35 replay
was exercised with Python 3.12. A clean Python 3.12 environment is recommended.

## 1. Rebuild data and plots

    python3 -m pip install -r requirements.txt
    python3 scripts/build_analysis.py
    python3 scripts/build_math_claims.py

These commands read original receipts and write publication-level CSV, JSON,
LaTeX tables, and three vector PDF figures. They do not execute a new MD5
search. Data extraction fails if an expected raw/summary agreement is broken.

## 2. Finite correctness and integrity checks

    python3 scripts/verify_artifact.py
    python3 scripts/verify_artifact.py --replay-case

The optional replay runs the archived DAG implementation on the preserved
k2-opposite case using a temporary directory. It is the same target and public
domain, not an additional independent confirmation case.

The checks include:

- all files listed in evidence/PROVENANCE.json;
- MD5/hashlib comparisons on fixed-byte and padding-boundary cases;
- the necessary filters at cuts 43, 44, 45 and 46;
- all 992 retained rectangle witnesses in the 31-edge star;
- direct zero/congruence checks for the twelve R32 witnesses;
- the easy-zero counterexample's rank;
- three synthetic constructive certificates;
- correspondence between cited keys and BibTeX entries.

They are finite checks, not a formal proof of all programs.

## 3. Build the paper

Install either Tectonic or TeX Live with latexmk and the standard LaTeX
packages used in manuscript/main.tex. IEEEtran itself is vendored.

    python3 scripts/build.py

Optional choices:

    python3 scripts/build.py --engine tectonic
    python3 scripts/build.py --engine latexmk
    python3 scripts/build.py --skip-analysis

The output is MD5_Exact_Transformations_Research_Report.pdf. Build logs and a
receipt are written to build/, with the retained receipt and LaTeX log also
copied to reproduction/. The script treats unresolved references,
missing glyphs, or overfull boxes as review flags. Underfull-box notices
still require visual interpretation and are documented when retained.

Tectonic may fetch its standard support files on first use; subsequent builds
can use its cache. The vendored IEEEtran class and bibliography style are
copied in manuscript/ for ordinary LaTeX tools.

## 4. Visual inspection

Render every PDF page at a readable resolution and inspect equations,
captions, figure labels, tables, and references. Programmatic text extraction
does not establish layout quality. The delivered visual-review receipt records
the pages inspected in the assembly session.

Optional local rendering:

    pdftoppm -r 120 -png MD5_Exact_Transformations_Research_Report.pdf build/page

## 5. Original experimental campaigns

The archived R30 programs can repeat the original enumeration experiments;
they may perform billions of MD5 candidate visits. R31 also includes historical
native-Z3 interfaces. R33 and R35 retain their original bounds and source code.
These are archival research entry points, not requirements for rebuilding the
publication. Run them in a separate copy after reading their original README
and protocol. Do not overwrite evidence/.

For a native R35 reference build in a working copy:

    python3 evidence/md5_r35/engine/build_reference.py

That command compiles a shared C library; it does not create a new scientific
result. The publication's quick checks do not require it.

## 6. Package and verify the release

    python3 scripts/package_release.py
    python3 scripts/check_clean_package.py

The script writes a content manifest and a ZIP outside this project directory,
then verifies each archived byte stream against the manifest. The archive
excludes interpreter caches, temporary rendered pages and build intermediates,
while retaining the paper, the build receipt, evidence and source files.

The second command extracts that archive into a temporary directory, checks
every manifest entry, rebuilds the tables and figures, reruns the finite
verification and preserved case, and recompiles the manuscript. It compares
the derived CSV/JSON/tables and the extracted PDF text with the archived
version. The test uses the current host and installed dependencies; it is not
an external reproduction or a fresh dependency installation. Its receipt is
written to reproduction/CLEAN_PACKAGE_CHECK.json in the working project.
Run package_release.py again to include a newly produced check receipt.

Rebuilding the paper can change its PDF creation timestamp. An integrity
manifest identifies one concrete release, not every possible future rebuild.

## What has not been established

No remote CI execution, full re-execution of all historic campaigns, external
laboratory reproduction, or journal review is implied by these commands.
Recorded runtime differences apply to their stated implementations and
measurement boundaries.

