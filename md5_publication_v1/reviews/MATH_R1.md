# Mathematical review R1

**Status:** Two sections drafted and manually checked against the supplied proofs and implementation. Ready for a second cross-review after the complete manuscript is assembled.

**Reviewer:** Internal software agent `/root/publication_math`. This is not external peer review, a human committee opinion, or an acceptance decision.

**Scope of work:** Read-only examination of existing R31, R32, and R35 evidence; algebraic verification of the stated arguments; writing the two assigned manuscript sections. No new preimage search, benchmark, or costly experiment was run. This review does not assert independent execution of the archived test suites.

## Files delivered and integration requirements

- `manuscript/sections/04_certificates.tex`: restricted XOR/additive identities, connected-graph and star coverage, exact finite target scope, explicit easy-zero counterexample, and optional odd-unit/congruence subsection.
- `manuscript/sections/05_affine.tex`: exact supports, affine projection, soundness invariant, UNKNOWN semantics, synthetic circuit and explicit proof, certificate-size qualifications, and implementation/replay limitations.
- `reviews/MATH_R1.md`: this review.

Both sections use standard `amsmath`/`amssymb` notation and environments `proposition` and `proof`; the parent should define these once in the preamble (for example using `amsthm`). No bibliography keys were invented or inserted. Main labels are `sec:certificates` and `sec:affine`. Proposition labels are `prop:rectangle-certificates` and `prop:affine-soundness`. The final subsection of section 04 is explicitly marked as optional appendix material and may be moved during integration.

## Source register

The following paths are relative to `/workspace/scratch/c17db004cd0b`. They identify the existing evidence inspected, not newly generated results.

| Source | Use in the manuscript |
|---|---|
| `md5_r31/structure/PROOF_AND_SCOPE.txt` | Rectangle arguments; 36-case scope; one-target all-partitions extension; 31-edge compact star; witness counts. |
| `md5_r31/audit/COST_AND_SCOPE.txt` | Residual-identity versus zero-set distinction; explicit counterexample; fair-cost and logical-status restrictions. |
| `md5_r32/zeros/PREUVE_UNITES.md` | Unit preservation modulo powers of two; polynomial obstruction; twelve-witness scope and excluded interpretations. |
| `md5_r35/theory/HYPOTHESE_R35.md` | Affine-projection proof; soundness invariant; synthetic circuit; theoretical sparse proof size and model of operations. |
| `md5_r35/engine/affine.py` | Current support preservation; frozen-basis passes; scalar/shared normal forms; rank-based fixed point; budget and memory statuses; lack of general compact proof trace. |
| `md5_r35/engine/control.py` | Exact synthetic factor construction and separately generated constructive certificate. |
| `md5_r35/audit/synthetic_cert_checks.py` | Separate reconstruction of cyclic sums and complete majority support; no trust in the producing function. |
| `md5_r35/engine/receipts/synthetic-certificate-m32.json` | Actual hexadecimal cumulative-mask representation and `2^99` cardinality. |
| `md5_r35/engine/receipts/SYNTHETIC_CONTROLS.json` | Synthetic controls at m = 3, 8, 32 and non-exclusion of the satisfiable neighbour. |
| `md5_r35/audit/CRITERES_EXCLUSION.md` | Exact meaning of exclusion; encoding trust boundary; sound over-approximation; cost and overlapping-cube restrictions. |
| `md5_r35/audit/CROSS_REVIEW.json` | Finite audit scope; no compact MD5 certificate; limitations of counters, target count, and adaptation. |
| `md5_r35/RAPPORT_R35.md` | No MD5 excluded group; finite pilot/adaptation distinction; recorded correction to certificate complexity. |

## Algebra checked

1. **XOR rectangles.** The four occurrences of A/B cancel in pairs. A full-rank family of 32-bit differences has zero orthogonal complement, excluding every nonzero output parity. A nonzero output matrix has a nonzero row, so the corresponding matrix version follows. An output affine constant also cancels.
2. **Additive rectangles.** For an identity alpha R = A + B modulo 2^32, the alternating difference is alpha D = 0. Odd D is a unit, including after reduction modulo any 2^k. The conclusion concerns scalar multiplication in this ring, not arbitrary output maps.
3. **Connected-graph coverage.** Every nontrivial partition of a connected vertex set cuts an edge. Each such edge's pair-flip rectangles are valid rectangles for the partition. A star on positions 0,...,31 therefore covers every nontrivial bit partition with 31 edge certificates. The factor 31 × 32 = 992 counts separate witness rows, not global vector rank.
4. **Easy-zero counterexample.** The exceptional branch never yields zero; hence zeros are exactly u = v. The listed rectangle has values 0, 1, 1, 2^i. Its XOR difference is 2^i and its additive difference is 2^i − 2; at i = 0 the latter is −1, which is odd. Thus full XOR rank and an odd additive difference coexist with easily parameterized zeros.
5. **Odd-unit obstruction.** Unit multiplication preserves divisibility at every level. Every polynomial in Z[x] respects congruence classes. The supplied witness therefore prohibits equality with such a polynomial after an everywhere-odd multiplication. The argument does not extend to arbitrary Boolean multivariate or integer-valued rational polynomials.
6. **Affine projection.** If Az = b is consistent, Sol(E) = z0 + ker(A). A local linear form is constant on its projection precisely when its zero extension belongs to row(A). This is the complete affine description of the projection; a subset is a safe relaxation.
7. **Soundness.** An exact model survives every local intersection because it satisfies both the original support and all sound global consequences. Affine-hull equations remain necessary for every survivor. Induction justifies empty-support and 0 = 1 refutations.
8. **Synthetic contradiction.** Summing all Fi + Gi cancels every x/u/v coordinate twice and leaves a + s = 0. At s = 1, a = 1 and b + c = 1. The exact majority-zero support is {000,100,010,001}, which has no such row. The zero assignment is a witness in the s = 0 neighbour.
9. **Initial-relaxation control.** Majority-zero has full affine hull because it contains 0 and the three basis vectors. The assignment a = b = s = 1, c = 0, x = u = v = 0 satisfies every initial affine equation but not the majority table. This checks the role of returning global equations to exact nonlinear support.
10. **Synthetic size.** There are 3m + 4 input bits, with exactly s fixed in the test cube, hence 2^(3m+3) inputs. For m = 3, 8, 32 these are 2^12, 2^27, 2^99. A cyclic sparse proof keeps a bounded number of active indices, but storing every cumulative dense mask can take quadratic bits.

## Defects and limits that must remain visible

| ID | Risk | Required clause / disposition |
|---|---|---|
| M01 | Calling elementary cancellation, units, or affine relaxation newly discovered mathematics. | Sections explicitly call the tools elementary/classical. Novelty of an application or artifact requires a separate literature argument. |
| M02 | Excluding all meet-in-the-middle or all efficiently searchable zero sets. | Retain the explicit function-identity scope and the easy-zero counterexample. No general complexity lower bound follows. |
| M03 | Extending the all-partitions certificate to every target or every cut. | It is one displayed digest at cut 43. The three other targets cover only three specified partitions at four cuts. |
| M04 | Treating billions of partitions or hundreds of witness vectors as billions of experiments or a rank above 32. | Coverage follows from graph connectivity; 992 rows form 31 separate rank tests. |
| M05 | Treating a scalar residual zero as a complete preimage. | Each residual is necessary only; complete 128-bit digest validation remains mandatory. |
| M06 | Treating odd-unit multiplication as ruling out every equivalent polynomial or coordinate representation. | Limit to a single ordinary integer polynomial in the original integer coordinate, after an everywhere-odd multiplier. Preserve the explicit exceptions. |
| M07 | Calling a consistent affine fixed point SAT or a budget stop a refutation. | Both are UNKNOWN. A witness must be reconstructed and independently verified. |
| M08 | Claiming exact projection while implementing only some sound projected equations. | Full consequences yield equality; a subset yields a safe over-approximation. Distinguish these cases. |
| M09 | Ignoring the dependence on an exact circuit encoding. | State this hypothesis in the proposition and separate encoding audit from algebraic proof replay. |
| M10 | Claiming majority-zero is irreducibly ternary or stronger than all binary methods. | It is equivalent to three binary clauses. The proved comparison is only unary propagation and equality/negation substitution in the declared factor encoding. |
| M11 | Claiming O(m) bits or generic engine runtime from the synthetic construction. | Sparse explicit proof: O(m) operations on indices, O(m log m) bits. Actual dense hexadecimal cumulative masks can take O(m^2) bits; generic discovery cost is not bounded by that construction. |
| M12 | Equating a large excluded synthetic cardinality with a measured MD5 gain. | No MD5 group was excluded. Synthetic proof and MD5 outcomes are separate. |
| M13 | Calling the prototype a complete certificate-producing MD5 solver. | Current `affine_refute` reports `compact_proof_trace_produced=False`. A general DAG exporter is a design possibility, not delivered functionality; the synthetic certificate is separately constructed. |
| M14 | Treating internal software cross-checks as formal verification or external human replication. | Describe them as finite implementation checks by internal software agents. Retain precise audit scope and no-acceptance statement. |
| M15 | Treating finite affine rank growth as a linear runtime guarantee. | Rank has at most N independent additions; projection, redundant rows, dense masks, and proof bookkeeping have separate costs. |
| M16 | Using synthetic construction timings as end-to-end certification timings. | They exclude serialization and replay. No end-to-end performance claim should use them alone. |

## Bibliography and integration suggestions

No new reference was looked up in this task, and no unverified bibliographic entry should be generated from this list. The parent should connect already verified references in the introduction/related-work section to the following statements:

- Classical abstract interpretation and sound over-approximation: the R35 report points to Cousot and Cousot, POPL 1977, at `https://www.di.ens.fr/~cousot/COUSOTpapers/POPL77.shtml`. Use the parent team's verified bibliographic record/key; do not imply that this specific prototype is an original formulation of abstract interpretation.
- Prior work on Boolean polynomial derivatives, affine dependencies, XOR-aware constraint solving, and relational consistency: only cite precise primary references that the literature reviewer has actually checked. These topics are context, not evidence that this exact artifact already exists or is novel.
- MD5 standard, short-message reverse filtering, and Hashcat priority are handled in the preceding sections. The mathematical sections intentionally do not reassert novelty for cut 43.
- Quantitative archive claims should point to the repository/archival artifact record once its final structure and identifier are known. A Zenodo DOI must remain absent or explicitly pending until actually assigned; never fabricate it.

## Second-pass review checklist

Review the assembled abstract, contribution list, results, discussion, conclusion, table captions, README, and Zenodo description for M01–M16. In particular, none should advertise a new MD5 attack, a general lower bound, an independently human-reviewed result, or a certified practical gain from R35. Check proposition numbering and labels after integration, verify typesetting in two columns, and ensure full-rank, target-specific, and exact-support qualifications survive editing.
