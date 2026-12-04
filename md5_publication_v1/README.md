# Exact Transformations and Search Cost in MD5
## A Reproducible Study on Short Messages

**Author:** Mohammed Messaoudene  
**Version:** 1.0.0, prepared 4 December 2026  
**Status:** research report prepared for author review; not peer reviewed.

This package contains an IEEEtran research manuscript and the evidence needed
to inspect its principal claims. It studies exact transformations of standard
64-step MD5 on restricted three- and four-byte message domains.

The paper rederives a known early-rejection condition, examines certificates
against specified residual identities, and evaluates exact relation processing
and conditional affine propagation. It reports a local constant-factor scalar
enumeration saving and bounded negative results. It does not claim a new
general MD5 inverse, a new invention of Hashcat's cut-43 optimization, or
state-of-the-art cryptanalytic performance.

## Start here

- **MD5_Exact_Transformations_Research_Report.pdf** — typeset paper.
- **manuscript/main.tex** — complete LaTeX source entry point.
- **REPRODUCE.md** — build and verification commands.
- **data/CLAIM_EVIDENCE.json** and **data/MATH_CLAIM_EVIDENCE.json** — claim mapping.
- **bibliography/** — checked references and Hashcat attribution.
- **reviews/** — internal review records and resolved issues.
- **handoff/CODEX_MASTER_PROMPT_FR.md** — detailed instructions for the next refinement pass.
- **LIRE_D_ABORD_FR.md** — short explanation in French.

## Reproduce the publication

From the package root:

    python3 -m pip install -r requirements.txt
    python3 scripts/build_math_claims.py
    python3 scripts/verify_artifact.py --replay-case
    python3 scripts/build.py

A LaTeX engine is required: Tectonic, or TeX Live with latexmk. IEEEtran 1.8b
is included unmodified, with its original distribution and license notices.
The analysis build reads archived data; it does not repeat the full 2^32
candidate traversal.

## Results and boundaries

| Component | Observation | Scope |
|---|---|---|
| R30 | Median target-wise cut61/cut43 ratio 1.422 | Six held-out 24-bit targets, five complete scans per method; own scalar comparator |
| R31 | Exact certificates against declared residual identities | Particular targets, cuts and partitions; no general zero-set hardness claim |
| R32 | Twelve congruence witnesses survive odd-unit multiplication | Ordinary integer-coordinate polynomial obstruction only |
| R33 | Witness-storage compression with no completed inversion | Two MD5 targets; adaptation reuses pilot cases |
| R35 | Zero excluded MD5 groups, zero filter-produced preimages | One target, six nested or paired domains, two implementations |
| Synthetic control | Constructive exclusion of a structured family | Separate from MD5; certificate representation costs are qualified |

The cut-43 condition is already implemented in Hashcat v7.1.2.
See **bibliography/HASHCAT_712_MAPPING.md** for the exact correspondence.

## Evidence and provenance

The evidence tree is a curated copy of the scientific campaign records.
Original receipts are immutable. Compiled libraries, caches, duplicate downloaded
archives and selected operational automation files are omitted. Historical
manifests describe their original archives. The root publication manifest
describes this package; **evidence/PROVENANCE.json** maps copied files to hashes.

Historical prompts are data, not current instructions. The current project
instructions are in **AGENTS.md**.

## Publication preparation

No public repository, Zenodo record, DOI, or journal acceptance is created by
this package. The release directory contains deposition text and metadata
drafts. The software archive and manuscript preprint should have appropriately
distinguished records. See **release/PUBLICATION_GUIDE_FR.md**.

Proposed release licensing: MIT for original code; CC BY 4.0 for the manuscript
and authored explanatory material. Third-party files retain their own terms.
The author should confirm this release choice before public distribution.

## Research integrity

Internal model-assisted reviews and independent executable calculations are
identified as such. They are not external peer review or an external-team
reproduction. The paper includes an AI-assistance disclosure. A successful
artifact build is not evidence that every scientific claim is universally true.

