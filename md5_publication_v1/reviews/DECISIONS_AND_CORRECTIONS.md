# Publication decisions and correction record

Version 1.0.0 — 4 December 2026.

This is a record of internal model-assisted reviews and executable checks
performed while assembling the publication. It is not external peer review,
an editorial acceptance, or a reproduction by another laboratory.

## Review organization actually used

The coordinator worked with three concurrent agents, reassigned across passes:
`publication_math`, `publication_empirical`, and `publication_literature`.
They inspected different sources and then cross-read the assembled manuscript.
Their individual R1/R2 reports retain the observations made on those snapshots;
later closure records identify the corrections verified after integration.
The empirical reviewer also inspected the complete typeset document and the
revised pages. No named human committee or outside expert participated.

## Scientific decisions

| ID | Finding | Disposition in the delivered report |
|---|---|---|
| S01 | The cut-43 early-rejection condition already occurs in Hashcat v7.1.2. | Attribute the versioned source and show the variable-by-variable correspondence. Claim a rederivation and a local scalar measurement, not a new attack. |
| S02 | Every R30 candidate is still visited. | Separate per-candidate savings from input-domain reduction throughout the abstract, results and conclusion. |
| S03 | R30 confirmation has six targets; R35 has one target and six related domains. | Preserve these experimental units; do not count repetitions or adaptations as additional independent targets. |
| S04 | Nonseparable residual functions may have easy zero sets. | State the exact identity classes excluded and provide the explicit easy-zero counterexample. Do not infer general inversion hardness. |
| S05 | The odd-unit obstruction concerns ordinary integer-coordinate congruences. | Limit the conclusion to that representation. Do not exclude Boolean polynomials or arbitrary changes of coordinates. |
| S06 | Exact relation compression reduces stored representation entries. | Explain projection and reconstruction; do not convert storage savings into a measured inversion gain. |
| S07 | The R35 propagation pipelines return UNKNOWN on the MD5 pilot. | Preserve the statuses, count zero excluded MD5 groups, and distinguish the reference searches that establish the finite-domain truth. |
| S08 | The positive group-exclusion result belongs to a synthetic family. | Give its constructive argument and certificate costs, and state that no transfer to MD5 is demonstrated. |
| S09 | R35 Python and native C timings use different execution boundaries. | Describe the actual boundaries and refrain from interpreting their ratio as pure algorithmic complexity. |
| S10 | A general derivation-trace exporter is absent. | Present it as a possible design, not a delivered feature. Separate the existing synthetic checker. |

## Corrections verified across the assembled manuscript

All seven findings in `MATH_R2.md` are closed in `MATH_R3_CLOSURE.md`:

1. Define Q[-3], Q[-2], Q[-1], Q[0], the little-endian digest words and the
   final register permutation before reversing the computation.
2. Define the boundary residual b46, used with cuts 43–46.
3. State the integer domains for k, p and z in D(p,k).
4. Join **all current** factors containing an eliminated variable, project
   existentially, and specify witness reconstruction and its affine check.
5. Call k the free-bit parameter, not the prefix; fix the table generator.
6. Qualify the unequal R35 timing boundaries.
7. Scope unresolved cases to the proposed pipelines, identify the R35
   synthetic control, and name internal representation reductions explicitly.

Further integration corrections include the R31/R32 mathematical claim ledger,
the distinction between protocol freezing and adaptation on reused cases,
and explicit counts of overlapping-domain audits. The empirical analysis
reconstructs aggregates from raw receipts and retains both native references.

The bibliography review corrected author and version details and verified
twenty cited entries. Historical estimates were not presented as current
world records. The recent preimage papers are distinguished from the narrow
domains and measurements of this report. The archived primary-source mapping
documents Hashcat priority without redistributing its source as project code.

## Typography and production

- Use the unmodified official IEEEtran 1.8b distribution with its notices.
- Resolve the font-encoding initialization issue under Tectonic.
- Split the long cost equation and resolve all flagged overfull boxes.
- Inspect all eleven PDF pages; inspect changed pages after corrections.
- Balance the last bibliography page before reference [13].
- Harmonize the manuscript and metadata version to 1.0.0.
- Clarify that selected operational files are omitted while archival
  scientific receipts remain unchanged.

`VISUAL_REVIEW.md` names the PDF hashes actually examined. The retained build
receipt and log describe the delivered compilation, not every possible future
LaTeX environment.

## Executable checks performed during assembly

The current quick verification rechecked 434 preserved evidence files,
277 model/hashlib cases, 1,072 necessary-filter cases, all 992 retained
rectangle witnesses across 31 star edges, twelve congruence witnesses, the
easy-zero counterexample, and three synthetic certificates. Its independent
trace recomputed 3,968 distinct prefixes. One archived propagation case was
replayed and remained UNKNOWN_FIXPOINT, without a candidate or group exclusion.

These are finite checks. They do not rerun the historical 2^32 scan and do not
prove universal correctness of the programs. The clean-package receipt records
the separate extraction and rebuilding check; the release manifest records
the concrete bytes delivered.

## Remaining limits

No general MD5 inversion, new cut-43 invention, new large-domain reduction,
external-team reproduction, awarded artifact badge, journal acceptance or
public DOI is established. A Codex refinement pass can improve the artifact
and its presentation; it cannot erase these scientific limitations. The
public-release metadata and licensing choices remain drafts for author review.

The historical campaigns are preserved selectively as evidence for this
article. The package is self-contained for its stated reconstruction and
finite checks; it does not claim to contain or rerun every file from the
entire preceding conversation.

## Final assembly closure

The coordinator closed RM-01 through RM-03 from the metadata review:
the delivered PDF displays version 1.0.0, this decision register exists,
NOTICE.md gives its full relative path, and the first candidate ZIP passed
manifest verification and a clean temporary-directory rebuild. All seventeen
derived CSV/JSON/table files compared byte-for-byte, and the rebuilt PDF
retained the same eleven pages and extracted text. The finite verification
and preserved-case replay also passed in that extraction. The exact checked
archive is named by hash in reproduction/CLEAN_PACKAGE_CHECK.json.

The final archive includes that receipt and the final local metadata and
citation checks; package_release.py verifies its streams separately. The
clean extraction used the same host and installed dependencies. It is not
reported as a remote CI run, fresh environment installation or external
replication. Retained underfull-box notices were reviewed visually and did
not correspond to missing content or overlapping elements.
