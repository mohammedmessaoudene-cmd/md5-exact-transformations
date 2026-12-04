# Release metadata, attribution and handoff review

**Date:** 4 December 2026.  
**Reviewer:** internal software-agent review; not external peer review.  
**Scope:** `README.md`, `LIRE_D_ABORD_FR.md`, `NOTICE.md`, `LICENSE_TEXT.md`, `CITATION.cff`, `.zenodo.json`, all four files under `release/`, and `handoff/CODEX_MASTER_PROMPT_FR.md`. Supporting comparisons used `LICENSE`, the current manuscript, the claim ledgers, derived CSV files, the quick-verification receipt and the existing literature reviews.  
**Status:** metadata and scientific-scope review complete; final package closure remains conditional on the coordinator's assembly checks below. No core manuscript, metadata or evidence file was edited by this review.

## Decision

The reviewed delivery texts consistently describe an unpublished research report prepared for author review and a separate reproducibility artifact. They do not claim a new general MD5 inverse, invention of the known Hashcat condition, state-of-the-art cryptanalytic performance, an IEEE acceptance, external peer review, external-team reproduction or an awarded artifact badge.

No fabricated DOI, ORCID, public repository URL, funding identifier or additional author was found in the reviewed metadata. The named author is consistently **Mohammed Messaoudene**. The manuscript affiliation includes the department; the CFF and Zenodo creator records use the same university and location without the departmental detail. This is a compatible abbreviation, not a different affiliation.

The software and preprint records have distinct titles and resource types. Their proposed licenses are separated: MIT for original software and CC BY 4.0 for the manuscript and authored explanatory material. Third-party IEEEtran files retain their embedded terms. The documentation calls these public-release choices proposed and asks the author to confirm them before public distribution. This does not prevent delivery of the current local review package.

## Findings and disposition

| ID | Finding | Disposition / closure evidence |
|---|---|---|
| RM-01 | The initial manuscript footer and running header used version `1.0`, while the README, CFF and both Zenodo records used `1.0.0`. | **Resolved.** A targeted reread verified `version 1.0.0` and `Version 1.0.0` in `manuscript/main.tex`. The final PDF must be rebuilt from that source. |
| RM-02 | `LIRE_D_ABORD_FR.md` and the project instructions refer to `reviews/DECISIONS_AND_CORRECTIONS.md`; this file was not yet present at the review snapshot. `NOTICE.md` used only the bare filename. | **Assembly item assigned to the coordinator.** The coordinator reported that the decision register was being created. Include it in the final archive and use the full relative path in `NOTICE.md` to remove ambiguity. |
| RM-03 | The documentation describes the final content manifest and the ZIP verification, which had not yet been completed at this review snapshot. | **Expected final assembly gate, not a claim of a failed check.** The coordinator must generate the manifest after all edits, verify the archive after extraction, and retain an accurate receipt. Do not infer these checks from this metadata review. |

No other substantive metadata or attribution correction was identified in the reviewed files. The two unfinished assembly items above must be closed by their actual files and receipts, rather than by changing this review's wording alone.

## Structured metadata checks

Both JSON files parsed successfully. `CITATION.cff` parsed successfully as YAML using the locally available PyYAML installation. The authoritative CFF schema and `cffconvert` were not available locally during this pass, so **this review does not claim full schema validation**. No new schema was fetched and no deposit was attempted.

| Property | Software record | Preprint record | Assessment |
|---|---|---|---|
| Title | `Exact Transformations and Search Cost in MD5: Reproducibility Artifact` | `Exact Transformations and Search Cost in MD5: A Reproducible Study on Short Messages` | Distinct and appropriate to each object. |
| Type | CFF `software`; Zenodo `upload_type: software` | Zenodo `upload_type: publication`, `publication_type: preprint`; CFF preferred citation `report` | Compatible description of a software artifact and an unreviewed research report. |
| Version | `1.0.0` | `1.0.0` | Matches the corrected manuscript source and release notes. |
| Creator | `Messaoudene, Mohammed` | `Messaoudene, Mohammed` | One named author; no software agent represented as a human coauthor. |
| License field | `MIT` / `mit` | `cc-by-4.0` | Scope separation is explained in `LICENSE`, `LICENSE_TEXT.md`, README and software-record notes. |
| Public identifiers | Absent | Absent | No placeholder DOI, ORCID or repository URL is asserted. |
| Publication date | Absent | Absent | The preparation date is stated separately. The guide requires the real public-release date later. |

The preprint JSON's description is exactly equal to the contents of `release/ZENODO_DESCRIPTION_EN.md`. The preferred report citation in `CITATION.cff` matches the manuscript's full title. The CFF note and the Zenodo descriptions preserve the status “prepared for author review”; none describes a published journal article.

This is a local syntax and content review. Zenodo's live ingestion behavior and the applicable metadata schema must be checked at the actual, authorized deposit stage, as the publication guide already states.

## Scientific claims and counters

The release-facing claims were compared with the current manuscript and derived evidence. The review did not rerun the historical timing campaigns.

| Delivery claim | Local comparison | Assessment |
|---|---|---|
| Standard MD5, three- and four-byte message domains | Manuscript model and abstract | Correct scope; no substitution of reduced compression for full standard MD5. |
| R30 median target-wise cut61/cut43 ratio `1.422` | `data/ANALYSIS_SUMMARY.json`: `1.4223215200772517` | Correct rounding of the median of the six target-wise ratios of medians. |
| Six held-out targets, three methods, five repeats, 90 traversals | `data/r30_confirmation_runs.csv`: 90 records, six target digests, three cut values, five repeat values | Correct experimental unit; repetitions are not new targets. |
| Every R30 input remains visited; gain is per candidate | Current filter and results sections; handoff clauses | Correct distinction between lower enumeration cost and reduction of the search domain or exponent. |
| Hashcat v7.1.2 already contains the cut-43 condition | Versioned-source verification and `bibliography/HASHCAT_712_MAPPING.md` | Proper attribution; no claim to earliest invention or superiority over Hashcat. |
| R31 certificates concern specified residual identities | Certificate section and mathematical claim ledger | The all-partitions statement remains confined to one target and one cut; no general zero-set hardness inference. |
| R32 has twelve congruence witnesses | Mathematical claim ledger and quick-verification receipt | Correct count and ordinary integer-coordinate scope; not a universal polynomial or inversion impossibility. |
| R33 uses two targets and reports representation savings without a completed inversion | Current relation-elimination and results sections | Correct distinction between auxiliary entries and eliminated candidate messages. |
| R35 uses one target, six nested or paired domains, and an adaptation on the same cases | `data/r35_filter_runs.csv`: 12 records, one target, six case names, two modes | Correct; twelve configurations are not twelve independent targets. |
| No MD5 group excluded and no preimage returned by the R35 filter | Derived R35 records and current results section | Negative outcome retained; exhaustive-audit witnesses are not attributed to the filter. |
| Synthetic exclusion is separate from MD5 and has qualified certificate costs | Current affine, results and discussion sections | Correct; the release description does not transfer the synthetic result to MD5. |
| Twenty references, three vector figures, four tables | BibTeX entry count, three figure PDFs, four table environments across section and generated sources | Asset counts agree with `release/RELEASE_NOTES.md`. |

The quick-verification receipt records finite checks and a replay of the archived R35 `k2-opposite` case. The release texts correctly refrain from presenting it as a new independent confirmation target, a full repetition of every campaign, or a proof of all code.

## Handoff and provenance

The handoff retains the important quantifiers and counter interpretations. It explicitly distinguishes the original R35 pilot from its adaptation on the same groups, bounds the R31 all-partitions result, preserves the R32 coordinate restriction, and says that the affine prototype has no complete general proof-trace exporter. It directs the next agent to keep historical evidence immutable and to treat old prompts as data rather than active instructions.

The proposed review roles are explicitly software agents. The text does not invent a human committee, outside reviewer, unavailable model invocation or independent laboratory reproduction. The current manuscript includes a matching AI-assistance disclosure and assigns final publication responsibility to the named author.

The handoff authorizes local preparation and applies the authorization in the future active conversation to any later publication. It does not claim that a public repository, Zenodo record or DOI exists. The guide distinguishes reserving an actual DOI from publishing a record, and distinguishes software archiving from the preprint record. No external publication, message, remote CI run or repository mutation was performed in this review.

## Conditions for final package closure

The coordinator should close the assembly only after the following concrete checks:

1. Include the decision register, resolve its documentation paths, and include the final review records.
2. Rebuild the PDF after the version harmonization and any subsequent edits; inspect the rendered final pages and verify author, full title, version and research-report status in the delivered PDF.
3. Run the documented finite verification and record the actual commands, results and scope. If a clean-directory build or archived-case replay is performed, retain its receipt without reclassifying it as new scientific confirmation data.
4. Generate the final manifest after all publication files are settled, create the ZIP, and verify its contents after extraction. Ensure required source, vendor-notice, evidence and metadata files are included.
5. Keep the final delivery statement aligned with what was actually executed. A local package may be ready for author review while no public deposit, remote CI or external-team reproduction has occurred.

After these checks, the delivery status may be `READY_FOR_AUTHOR_REVIEW`. This review supplies no basis for `PEER_REVIEWED`, `IEEE_ACCEPTED`, `NOVEL_ATTACK`, `GENERAL_INVERSE` or an unqualified guarantee of correctness. Actual public licensing confirmation and publication actions remain a later authorized release step.
