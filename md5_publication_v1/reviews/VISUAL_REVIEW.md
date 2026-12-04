# Visual review of the compiled publication

**Status:** passed the inspected readability and content-placement checks. The one minor issue found in the initial pass, V01, was corrected and visually rechecked in the final version. No unresolved layout defect was observed in the reviewed pages. This is an internal visual review of specific rendered versions, not a guarantee that the document is error-free or compliant with every journal's submission rules.

## Version and inspection method

- PDF: `MD5_Exact_Transformations_Research_Report.pdf`.
- SHA-256 of the **delivered PDF rechecked**: `b03a67de3f9168088c89c05d7f5b2af30265007abed98ed46a9cacec8c373962`.
- SHA-256 of the intermediate PDF in which bibliography balancing was rechecked: `fc3740a4ad9ecac3c48de9a456470e6a1e0b2330d435992e711b73ac3de5dabb`.
- SHA-256 of the earlier PDF used for the initial complete pass: `ce2b1b34593979310ce1f6f30db9a6286611d269831dea7748b4f6c57933aad6`.
- Pages: **11**, each **612 × 792 points** (US Letter).
- All eleven supplied page images, `build/pages/page_01.png` through `page_11.png`, were opened and viewed in the initial complete pass. After the coordinator's changes, the newly rendered pages **1, 2, 5, 10 and 11** were each opened and viewed again. A last provenance-wording change affected only **page 10**, which was opened and visually inspected once more in the delivered version. These follow-up passes cover the pages identified as changed; they do not claim another full eleven-page inspection.
- The PDF text and page geometry were read as supplementary checks. These did not replace the page-by-page visual inspection.
- The second page was additionally rendered directly from the PDF and viewed. Running-header content was checked against the PDF text and image pixels.
- No manuscript source, figure, evidence file, or benchmark was modified or rerun during this review.

## Pages actually viewed

| Page | Content inspected | Visual finding |
|---|---|---|
| 1 | Title, author, abstract, keywords, opening sections, affiliation and report-status footnotes | Title is centered and fully visible. Abstract is dense but readable in the IEEE format. Footnotes fit within the page and do not collide with the main columns. |
| 2 | Related work, problem definition, equations (1)–(5), start of MD5 derivation | Text and equation numbers remain inside their columns. The long section title wraps cleanly. No clipping or overlap was observed. |
| 3 | Filter derivation, equations (6)–(17), Table I, start of structural certificates | Table I is legible with aligned expressions and attribution. Equations and the transition between sections fit the column widths. |
| 4 | Rectangle certificate proposition and proof, target digest, counterexample, congruence obstruction | The multi-line equations, displayed digest, and cases expression fit. Proposition and proof text remain readable. No mathematical symbol or equation number was visibly clipped. |
| 5 | Exact elimination, affine projection and soundness proof, synthetic construction | Equations (26)–(33), proof ending, and subsection headings are clearly separated. Some justified lines have wider spaces around inline mathematics, but no obstructive spacing defect was observed. |
| 6 | Synthetic proof-cost qualifications, start of experimental section, Table II, environment and R30 protocol | Table II's numerical columns fit and remain legible. Its placement before the accompanying later paragraph is a normal top-of-column float. Long code-style compiler and data-path text fits. |
| 7 | Figure 1, R30 findings, R33 protocol, Table III, R33 and R35 results | Figure 1 retains all six labels, repetition points, median diamonds and legend. Table III fits. Captions and body paragraphs are separated; no figure or table overlaps body text. |
| 8 | Full-width Table IV, R35 findings, validation, interpretation | All seven Table IV columns, small reference timings, pass counts and UNKNOWN outcomes are visible. The full-width table leaves orderly two-column text below. |
| 9 | Full-width Figures 2 and 3, their captions, continuation of limitations | Both figures are readable at their intended width. Log-axis labels, C/filter distinctions, UNKNOWN labels, hatches, the work cap and B/F pass annotations remain visible. Captions do not collide. The body resumes below the figures without clipping. |
| 10 | Limitations, artifact description, conclusion, AI-assistance disclosure, references [1]–[4] | Section spacing is regular. The bibliography begins clearly beneath the disclosure. Long URLs wrap inside the right column; no overlap with the margin or neighboring column was observed. |
| 11 | References [5]–[20] and final-page layout | Initial pass: all references are legible but occupy only the left column. Final pass: references [5]–[12] are on the left and [13]–[20] on the right, with a clean break and reasonably balanced heights. V01 is resolved. |

## Defects and severity

### V01 — Unbalanced final bibliography page — corrected

**Severity: minor presentation issue; no content loss observed.**

In the initial PDF, page 11 placed references [5]–[20] almost to the foot of the left column while the right column was empty. This created a visually unfinished final page. The issue was sent to the coordinator.

**Final disposition:** the coordinator added a break before reference [13]. The new page 11 was actually viewed: references [5]–[12] occupy the left column and [13]–[20] the right. Both columns start at the same height, their bottom edges are reasonably close given different reference lengths, and no reference is split across the forced break. Long URLs stay inside their columns. No new collision or clipping was observed. The finding is closed for the final PDF hash recorded above.

### No other material layout defect observed in this pass

The inspected pages showed no visible text collisions, clipped equation numbers, missing figure content, overflowing table columns, or unresolved cross-reference markers. This describes what was observed at the reviewed rendering and scale; it is not a proof that no typographical or scientific error remains.

## Counts, length, and format

- The PDF contains **three numbered figures**, Fig. 1–3, and **four numbered tables**, Table I–IV.
- The figure directory contains exactly three vector PDF figures. The LaTeX sources contain the corresponding three generated results tables plus the manually authored Hashcat correspondence table.
- `README.md` was read. Its description of the manuscript, raw evidence, claim ledgers, internal review and reconstruction workflow is consistent with the inspected document. It does not currently make an explicit numerical figure/table-count claim; if such a count is added, **3 figures and 4 tables** is the verified inventory.
- PyMuPDF's word-box extraction gives **8,709 tokens** for the delivered 11-page PDF (8,708 in the balanced intermediate version and 8,698 in the initial version), including formula fragments, captions, references and running text. This is compatible with a rough estimate near 8.9 thousand under a different extraction/tokenization method. It is not a prose-only word count, and the specific value 8,913 was not reproduced by this method.
- Eleven Letter pages, a 10-point IEEEtran body, two columns, numbered equations, compact tables and a numbered bibliography are appropriate for the stated research-report presentation. The length is plausible for the amount of mathematics, evidence, figures and references. This review does not assert conformity with a particular venue's page limit, abstract limit, or production requirements.

## Final changed-page recheck

The final pass directly viewed the new page images for the five pages identified by the coordinator:

- **Page 1:** version **1.0.0** appears in the header and report-status footnote. The title, author, abstract and footnotes still fit without overlap.
- **Page 2:** the integer qualifications in the public-domain definition are fully visible, including the set for the allowed values of k. The displayed equation and its number stay inside the left column.
- **Page 5:** the clarified elimination scope and other mathematical qualifications fit in their columns. Proof and synthetic-family equations remain readable.
- **Page 10:** the final text and beginning of the references still fit; no unwanted break was introduced ahead of the bibliography. Version 1.0.0 is visible in the running header.
- **Page 11:** the new two-column bibliography layout resolves V01 as described above. References [5]–[20] remain present and legible.

The intermediate balanced PDF hash was recomputed from its bytes and agreed with the coordinator's supplied hash. It remained an eleven-page document. No new experiment or benchmark was performed.

### Final provenance wording and delivered hash

The coordinator subsequently changed only the Section VIII provenance wording on page 10 to state that compiled libraries, caches, and **“selected operational automation files”** are excluded. The newly rendered page 10 was opened and viewed directly. The revised sentence is complete, readable, and contained within the column. The surrounding artifact description, conclusion, AI-assistance statement and opening references retain clean placement. No new overflow, collision or clipping was observed.

The delivered PDF's SHA-256 was recomputed as `b03a67de3f9168088c89c05d7f5b2af30265007abed98ed46a9cacec8c373962`, matching the coordinator's value. It has 11 pages and 8,709 extracted word tokens under the method recorded above. V01 remains closed; no other page change was identified by the coordinator at this final step, and the existing review coverage is retained without claiming an additional inspection of unchanged pages.

## Handoff

The coordinator owns the final publication package. The three figures and four tables were fully visible in the complete initial pass; the subsequently identified changed pages were rechecked. The final hash and closure of V01 are recorded above. Further source or typesetting changes would require checking the affected pages again; no additional review action is outstanding for the version inspected here.
