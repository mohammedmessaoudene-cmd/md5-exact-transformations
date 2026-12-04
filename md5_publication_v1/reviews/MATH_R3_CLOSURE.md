# Mathematical review R3: targeted closure

**Reviewer:** Internal software agent `/root/publication_math`.

**Scope:** Targeted rereading of the seven R2 corrections, the added R33 method paragraph, the abstract and conclusion, the generated R35 caption and its generator, and the coordinator's saved quick-verification receipt. No core file was edited. No new experiment, timing measurement, search, or full-domain traversal was run by this reviewer.

**Final disposition:** All seven R2 findings are closed following direct rereading of the final qualifiers in sections 02, 05, and 09. No mathematical correction remains open from this targeted review.

## Disposition of the seven R2 findings

| Finding | Disposition in the inspected text | Evidence |
|---|---|---|
| R2-01: state initialization and digest order | **Closed.** | Section 03 gives (Q−3,Q−2,Q−1,Q0) = (A0,D0,C0,B0), decodes four little-endian digest words, and identifies the post-subtraction tuple as (q61,q64,q63,q62). These conventions are algebraically consistent with the recurrence and the feed-forward. |
| R2-02: undefined b46 | **Closed.** | Section 03 explicitly sets b46(x;Y) = q46 and explains suppression of the fixed target argument. |
| R2-03: bounds for D(p,k) | **Closed.** | Section 02 now specifies k ∈ {0,…,32}, integer p with 0 ≤ p < 2^(32−k), and z ∈ Z with 0 ≤ z < 2^k. The displayed set is an aligned finite domain of exactly 2^k four-byte inputs. |
| R2-04: R33 exact elimination and witnesses | **Closed.** | Section 05 introduces J(v,w), P(w) = ∃v J(v,w), reverse-order witness reconstruction, and whole-support verification of an affine replacement. It explicitly joins **all current relation tables whose scopes contain v**. This includes every current occurrence needed for exact elimination of v from the whole system. |
| R2-05: parameter k mislabeled as a prefix | **Closed.** | Both `scripts/build_analysis.py` and `manuscript/generated/r35_table.tex` now say “The parameter k gives the number of free low bits.” |
| R2-06: unequal timing boundaries called a common end-to-end comparison | **Closed.** | Section 07 now calls this a comparison under the declared timing boundaries and explicitly says it cannot isolate algorithmic complexity from implementation overhead. The false implication of matched end-to-end boundaries has been removed. |
| R2-07: conclusion's unresolved-case scope | **Closed.** | The conclusion limits UNKNOWN to the proposed pipelines and states that reference searches/audits establish ground truth. It names **“The R35 synthetic control”** and identifies the unsuccessful reductions as **internal representation reductions**. |

The final qualifiers were directly reread after consolidation. They change neither the filter equations nor any experimental result, and their verification required no further experiment.

## Check of the added R33 paragraph

The projection formula and the witness-compression condition are correct under the complete-bucket qualification above. If J contains every current factor involving v, replacing that bucket by ∃v J preserves the assignments to the remaining variables that admit an extension. Retaining one admissible choice for each surviving tuple supports reconstruction of one solution in reverse elimination order; it does not promise enumeration of all extensions. An affine expression agreeing on every tuple in the stored witness domain preserves that selected choice exactly. The paragraph does not conflate this representation saving with a decrease in the number of complete input messages.

This matches the archived `eliminate_bucket`, `compress_choice`, and `reconstruct` functions examined in R2. No claim of faster generic elimination follows from the paragraph.

## Abstract and conclusion

The abstract retains the required quantifiers: six R30 confirmation targets with 24 free bits, a declared scalar cut-61 comparator, a known cut-43 optimization, and one R35 digest reused across six nested or paired domains. Its no-preimage/no-exclusion statement refers to the proposed propagation implementations. It does not claim a new general MD5 attack or a lower bound from the residual certificates.

The corrected conclusion separates UNKNOWN outcomes of those pipelines from ground truth established by the reference scans and audits. It explicitly attributes the displayed synthetic exclusion to R35 and distinguishes internal representation reductions from measured search advantage. The conclusion's first paragraph remains restricted to the studied domains and calls the early-rejection filter known.

## Saved quick verification inspected

**Receipt:** `reproduction/QUICK_VERIFICATION.json`.

**Verifier source inspected:** `scripts/verify_artifact.py`.

The receipt was produced by the coordinator; this reviewer read it and the corresponding verifier logic, rather than rerunning it. Its status is `PASS`, with `finite_checks_only=true`, `new_general_attack=false`, and `reran_2_to_32_benchmark=false`.

| Recorded check | Count / outcome |
|---|---:|
| Preserved evidence files checked unchanged | 434 |
| MD5 model comparisons with hashlib | 277 |
| Necessary-filter checks on genuine messages | 1,072 |
| Replayed star edges | 31 |
| Replayed witness rectangles | 992 |
| Distinct prefix/cut evaluations recomputed | 3,968 |
| Easy-zero counterexample rank | 32 |
| Replayed congruence witnesses | 12 |
| Synthetic certificates | 3 valid, at m = 3, 8, 32 |
| Preserved R35 case | DAG, k2-opposite: UNKNOWN_FIXPOINT |

For the star certificates, the verifier recomputes message traces and target-conditioned backward states using literal inverse steps before recomputing the XOR and additive differences. It then checks each edge's rank and odd additive witness. The count 3,968 is the size of the cache of distinct input/cut pairs in this replay, not a count of new cryptanalytic targets.

For the twelve congruence witnesses, the verifier checks the genuine source digest, the zero residual at the known source, the low-bit prefix, and its nonzero residual reduction. For the synthetic certificates, the checker reconstructs the cyclic equations and checks the complete majority support. It does not enumerate 2^99 inputs.

The repeated R35 case uses the same archived digest and domain. Its receipt has `new_affine_exclusion=false` and `candidate=null`; it is a reproducibility check, not independent confirmation on a fresh target. None of these finite checks proves universal encoder or program correctness.

## Closure boundary

No new algebraic discrepancy was identified in this targeted pass, and all seven R2 findings are closed in the inspected final text. This closes the recorded mathematical revision requests; it is not a claim of universal program correctness, external peer review, or publication acceptance. Bibliographic priority, PDF rendering, package manifests, licensing, and repository/deposition metadata are outside this mathematical closure pass.
