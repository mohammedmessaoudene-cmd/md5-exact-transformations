# Empirical review R2 — assembled manuscript and figures

**Scope:** internal cross-review of the first assembled `manuscript/main.tex` and all nine sections, after the R30/R33/R35 analysis and results section were delivered. This is an internal agent review, not external human peer review or laboratory replication.

**Actions actually performed:** read the complete assembled manuscript; compare its framing and central quantitative claims with the receipt-derived tables and `data/CLAIM_EVIDENCE.json`; rasterize all three vector PDF figures and inspect the resulting images; run the analysis builder successfully from `/tmp` using its absolute script path, confirming independence from the original working directory. No benchmark or domain search was rerun.

## Manuscript findings

The title, abstract, contribution statement, discussion, conclusion, and AI-assistance disclosure preserve the limited empirical scope. In particular:

- The abstract's **1.422** is the correctly rounded median of six target-wise cut61/cut43 ratios of medians. The underlying value is **1.4223215200772517**. It is not a pooled 90-run ratio, a best-run comparison, or a comparison against Hashcat.
- The manuscript attributes the step-43 optimization to prior implementation and separates rederivation from novelty. The experimental claims are confined to the archived scalar C kernels under their declared compilation settings.
- Standard 64-step MD5 computation is separated from an unrestricted 128-bit preimage task. Three-byte and four-byte encodings are distinguished. The full32 run still scans every candidate.
- Six R30 post-selection targets, two R33 targets, and one R35 target retain their actual sample counts. Repetitions, nested cubes, auxiliary equations, and audit cases are not promoted to independent cryptanalytic targets.
- R33 representation savings do not become an inversion gain; lower RSS at a shorter contraction prefix is qualified. R35 fixed points and budget stops remain UNKNOWN. No excluded MD5 cube, proposed-method preimage, or global inversion gain is claimed.
- Internal agents and oracle code are distinguished from external review and outside reproduction. The thousands of small control systems support finite correctness checking rather than statistical claims about MD5 target populations.

## Integration comments and agreed disposition

| Comment | Required disposition |
|---|---|
| The empirical ledger covers R30/R33/R35, while Section IV contains R31/R32 counts such as 496, 992, 16,706, 66,823, 36, and 12. | The coordinator will add `data/MATH_CLAIM_EVIDENCE.json` and scope the Section VI statement to quantities displayed in that section. |
| Section VII called R35 a “real end-to-end comparison,” despite cold Python-process timing and resident C-library timing. | The coordinator will describe it as a comparison under the declared timing boundaries. Section VI and the figure/table captions already disclose both boundaries. |
| R35 adaptation metadata retains an inherited `frozen_before_target_generation: true` while explicitly reusing the same six cases. | The manuscript correctly says that the initial protocol preceded target generation, while the adaptation protocol preceded adapted execution. No fresh confirmation claim is made. The original evidence remains unmodified. |

The first two items are integration edits, not contradictory numerical findings. Their final resolution should be checked in the final PDF/package review.

## Visual review actually completed

Each generated PDF was opened with PyMuPDF, rendered at twice its point resolution, and the raster preview was viewed. The vector originals were not replaced by the previews.

### R30 target-wise ratios

`manuscript/figures/r30_confirmation_ratios.pdf` has six correctly labeled targets and five open-circle repetition ratios for each. Black diamonds distinguish ratios of five-run medians. Observed min-max segments are visible and are described as ranges rather than confidence intervals. Three-byte versus four-byte encodings are labeled. Axes and legend are legible at the intended one-column size; no data, ticks, or legend text are clipped.

### R35 cost by cube size

`manuscript/figures/r35_cost_by_domain.pdf` has separate containing-witness and verified-empty panels. Its logarithmic vertical axis is labeled. Both C cuts are shown separately, while both filter curves explicitly say UNKNOWN. Line styles and marker shapes remain distinguishable without color. The plot correctly distinguishes early C stopping in containing cubes from complete traversal of empty cubes. There are only three domain-size observations per curve, with no error bars or fitted scaling claim. All labels and the legend are visible at two-column width.

### R35 charged-work diagnostic

`manuscript/figures/r35_work_diagnostic.pdf` displays six initial/DAG pairs, the 80-million-unit budget line, stop classes, and completed-pass counts. All scalar labels are B/0; the DAG labels are F/11, F/5, F/4, F/4, F/9, and B/12. Stacks include the DAG cache-write charge in normal-form work. Gray fills and hatches distinguish components. The caption states that these counters are implementation-specific and that workloads finish at different progress states. Labels and the long horizontal legend are readable at two-column width; no plot content is clipped.

## Rebuild observations

The successful portable invocation was:

```text
python /absolute/path/to/md5_publication_v1/scripts/build_analysis.py
```

run from a different working directory. It read **42 evidence files**, created **69 claim records**, and generated **three vector figures**. It checked the R30 frozen source hashes and deterministic repeat counters; recomputed medians and full32 totals; reconciled R33 committed pivots and witness savings; verified R35 reference medians, accounting sums, and public-domain union cardinality. It reported no discrepancy. The rebuild remains an analysis of historical receipts, not fresh timing evidence.

## Remaining final checks

The coordinator's final integration should inspect the complete typeset PDF for column overflow, equation and table fit, float placement, bibliography resolution, and missing references. The release should include the mathematical claim mapping, final provenance/manifest files, executable build instructions, and accurate limitations about excluded binaries and optional expensive reruns. No unresolved substantive empirical contradiction was found in the assembled manuscript inspected here.
