# Bibliographic provenance

The bibliography was checked against primary sources on 4 December 2026. The collection contains 20 entries; the manuscript should cite only those needed for its actual claims.

## Files

| File | Purpose |
|---|---|
| `../manuscript/references.bib` | LaTeX/BibTeX entries with verified authors, titles, years and identifiers. |
| `VERIFIED_REFERENCES.json` | Machine-readable metadata, primary URLs and source-specific claim limits. |
| `CLAIM_SOURCE_MAP.json` | Mapping from manuscript claims to literature or local experimental evidence. |
| `HASHCAT_712_MAPPING.md` | Exact mathematical correspondence between R30 and the upstream optimized MD5 kernel. |
| `HASHCAT_712_SOURCE_VERIFICATION.json` | Pinned commit, source identifiers and independently computed file hashes. |
| `../reviews/LITERATURE_R1.md` | First-pass source and prior-art review. |
| `CITATION_AUDIT_R2.json` | Exact manuscript source hashes, citation contexts and consistency checks for the second pass. |
| `CITATION_AUDIT_R2_INITIAL.json` | Preserved source snapshot before the second-pass citation corrections. |
| `../reviews/LITERATURE_R2.md` | Second-pass review of every manuscript section and citation placement. |

## Citation policy

Use RFC 1321 for the MD5 specification and RFC 6151 for historical security context. Use the 2026 Guo et al. result to avoid treating the 2009 preimage bound as current. Distinguish full-step computation on a restricted message domain from an unrestricted preimage attack, and distinguish a reduced compression-function result from either one.

The step-43 filter is attributed to a source-code antecedent in a pinned Hashcat release. Its rederivation and scalar measurement are the subjects of the present study. Neither a priority claim nor a runtime comparison with Hashcat is asserted.

All third-party research papers and upstream source files remain linked. This directory does not redistribute their full text. DOI fields are omitted when no DOI was verified. Inaccessible direct opens are recorded where they affect the strength of a numerical claim; bibliographic fields are not completed by guesswork.

The literature review was performed by software agents within this project. It is not an external human review or an awarded artifact evaluation.
