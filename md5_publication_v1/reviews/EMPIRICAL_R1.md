# Empirical review R1 — archival data reconstruction

**Status:** suitable for a carefully limited results section after the checks below; this is an internal agent review, not external peer review. No new search or full-domain benchmark was executed. Original campaign directories were read only.

## Data and reconstruction

`scripts/build_analysis.py` version 1.0.0 reads the copied `evidence/` tree. It uses Python's standard library for analysis and Matplotlib for three vector PDF figures. It never imports a solver or native MD5 library. Its default root is the script's parent package, so the command works outside the original workspace. The generated data retain the original timing precision; rounding occurs only in LaTeX presentation.

The builder independently recomputes the R30 pilot choice, all 18 confirmation medians, all per-target timing ratios, full32 shard counts and interval coverage, R33 installed-pivot counts and same-prefix compression savings, both R35 reference medians for every case, R35 work-component sums, and the union of the public R35 domains. It rejects disagreement with the original summaries. `data/CLAIM_EVIDENCE.json` records every input file's SHA-256, selectors, numerical transformations, and scope limitations.

## Findings supported by the receipts

1. **R30 repeated scalar comparison.** Six post-selection confirmation targets, three methods and five repetitions produce 90 scans. All visit their complete public domains of 2^24 inputs. The cut61/cut43 ratios of five-run medians range from **1.3694150126875702 to 1.4590973227214392**; the median of those six ratios is **1.4223215200772517**. This is a constant-factor observation against the archived scalar cut61 comparator. It is not an improvement over Hashcat or a new suffix-reversal technique. Cut43 visits every candidate.
2. **R30 full32 validation.** One additional fresh target, one run per method, four workers, sixteen shards, fixed order cut43 then cut61. Both methods visit all **4,294,967,296** candidates and return the same sole matching message. Wall times including the process pool are **59.799700005999966** and **83.90213989099993** seconds. The **1.403052856161179** ratio is descriptive; no interval or independent performance confirmation is inferred from it. Summed worker elapsed times are not CPU times.
3. **R33 actual elimination.** Two digests, reused in the adaptation; four configurations. Exact representation and witness work is instrumented. Installed pivot counts come directly from `simplified.variables - charged_counters.current_active_variables`, correcting the raw projection counts when an affine fit was interrupted. Savings are `witness_affine_rows_replaced - 2*witness_affine_tables`: **105,552** and **100,480** accounted entries at the same committed prefixes. Lower adapted RSS is observed at shorter contractions. No successful inverse or inversion benefit follows.
4. **R35 no candidate exclusion.** One digest, six nested/control cubes, then six adapted configurations on the same cases. All results are UNKNOWN. Five DAG cases reach a fixed point; one reaches the 12-pass cap. The six domains have total cardinality **2,097,672** and union cardinality **2,097,152**. Neither number is a target count. No group was excluded and no candidate was returned.
5. **R35 cost.** Both C reference cuts appear separately in tables and figures, with all three runs retained in CSV. Their medians are recomputed; no best individual run or retrospectively selected-cut curve is used. For the empty 2^20 cube, the DAG filter costs **1.886490880000565** seconds without deciding the instance; cut43's median is **0.053437627000676** seconds. This observed overhead is not a hardware-independent algorithm comparison.

## Timing and selection limitations retained in the manuscript

- R30 times include target preparation, the C scan, and survivor verification within C. Compilation, library loading, and Python/hashlib oracle checks are outside timing. Sequential kernels use the same scalar compiler settings, including disabled auto-vectorization. The source records CPU affinity but no CPU model or frequency control, and explicitly states that the host is not isolated.
- R33/R35 Python-process times include process startup, circuit construction and preprocessing. R35 C calls use an already compiled and loaded library. This boundary difference is disclosed, rather than silently removed or treated as an intrinsic algorithmic cost.
- R30 sources and the selected cut were frozen before six fresh confirmation targets. The full32 run is separate, fixed-order and unreplicated. R33 and R35 have no fresh confirmation following adaptation.
- R35's containing prefixes were chosen using source membership to construct controls; those fixed bits are public domain information supplied equally to the reference. Opposite cubes are checked, not presumed collision-free.
- The initial R35 protocol legitimately precedes target generation. `ADAPTATION_PROTOCOL.json` inherits `frozen_before_target_generation: true` from that initial protocol, while its own adaptation metadata states `same_six_cases: true` and `independent_confirmation: false`. The manuscript does not treat the inherited field as evidence that the adapted method was frozen before those cases were known. Original evidence is preserved without editing.
- R33's 5,440 and 5,452 fixed network bits include the 128 imposed target bits. They should not be described as that many newly discovered internal bits. No input bit was fixed in the reported preprocessing.

## Figure review criteria

1. `r30_confirmation_ratios.pdf`: six target labels, five same-block repeat ratios each, and a distinct ratio-of-medians diamond. The observed min-max segment is not a confidence interval. Same block does not mean simultaneous paired timing.
2. `r35_cost_by_domain.pdf`: separate containing and empty controls; logarithmic time axis; both reference cuts shown; all filter outcomes explicitly UNKNOWN. Curves join observations and do not imply a fitted scaling law. One filter timing per case provides no variability estimate.
3. `r35_work_diagnostic.pdf`: the work budget is displayed together with completed passes and stop class. Scalar and DAG runs stop at different progress states. The figure diagnoses use of the accounting budget; it does not claim instruction-count or end-to-end speedup equivalence.

All figures use grayscale, distinguishable markers/line styles or hatches, embedded vector text, and dimensions intended for IEEE one- or two-column placement. No invented error bars are included.

## Audit interpretation

Separate agents and different oracle implementations provide useful internal checking. They are not a human committee, trusted external timestamp, external replication, or peer review. Thousands of small-system checks are correctness tests, not thousands of independent MD5 targets. The source counts in `CROSS_REVIEW.json` are transcribed as recorded audit results; the analysis script does not claim to rerun them.

The synthetic control certifies exclusion on a constructed family. Its O(m) sparse proof description and the stored hexadecimal-mask representation must remain distinct; the latter can require O(m^2) bits. Construction timings exclude serialization and verifier replay. No performance transfer to MD5 is supported.

## Remaining publication limitations

The artifact does not establish novelty relative to the full solver literature, competitiveness against tuned SAT/XOR/SMT or optimized password-search engines, population-level failure rates, or lower bounds on other representations. A fresh prospective comparison and outside reproduction would strengthen an empirical paper. Additional experimentation must be explicitly distinguished from this archival reconstruction.

## Cross-review handoff

The results section is `manuscript/sections/06_results.tex`. It requires the main document to load `graphicx` and `booktabs` and to compile with the manuscript directory as its working directory. It includes three generated tables and three figures. A complete-manuscript cross-review should check that the title, abstract, contributions, conclusions, and reproducibility statements preserve the same numerical scope and do not upgrade this internal audit into external validation.

## Assembled-manuscript cross-review

The first assembled `main.tex` and sections 01–09 were read after delivery. The title, abstract, introductory contribution statement, discussion, conclusion, and AI-assistance statement consistently restrict the empirical conclusions. The abstract's 1.422 value is the median of six target-wise ratios of medians and agrees with the raw reconstruction. Full MD5 computation is distinguished from full 128-bit target-preimage security. Prior art for the step-43 optimization is acknowledged rather than presented as an experimental discovery of a new attack. UNKNOWN outcomes and the one-target R35 sample survive the framing sections.

Two integration comments were sent to the coordinator:

- The R30/R33/R35 claim ledger created here does not cover the R31/R32 structural counts in Section IV. Those counts need a separate source mapping or an explicitly scoped description of the empirical ledger. The mathematical reviewer is responsible for their direct-source verification.
- In the discussion, “real end-to-end comparison” is best narrowed to “comparison under the declared timing boundaries” because the R35 C library is resident while the Python process is started afresh. The detailed results section already states both boundaries correctly.

All three vector figures were rasterized for visual inspection. Axes, markers, legends, stop labels, grayscale distinctions, and the number of plotted observations were checked. No clipped or missing plot content was observed. The section contains approximately 1,384 prose words, or 1,593 including its figure captions (excluding generated table captions). Final page layout and bibliography validation remain the coordinator's integration checks.
