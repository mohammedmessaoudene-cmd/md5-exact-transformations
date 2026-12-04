# Literature, citation support and prior art — R2

**Date:** 4 December 2026.  
**Scope:** `manuscript/main.tex`, all nine `manuscript/sections/*.tex` files, and `manuscript/references.bib`.  
**Reviewer:** internal software-agent review, not external human peer review.  
**Final status:** closed after targeted inspection of the revised passages; no outstanding literature or citation finding in this review.
**Snapshots:** final per-file SHA-256 values and citation contexts are recorded in `bibliography/CITATION_AUDIT_R2.json`; the initial snapshot is retained as `CITATION_AUDIT_R2_INITIAL.json`.

## Decision

The assembled manuscript gives a defensible account of prior art and does not assert an invented cryptanalytic novelty, a new general inversion algorithm, a current performance record, or external replication. The Hashcat antecedent is acknowledged in the abstract, introduction and filter section. The finite-domain and reduced-compression distinctions are maintained.

At the initial snapshot, one citation was attached to the wrong claim and three focused literature additions remained to be integrated. All four changes have now been inspected in the saved manuscript and are resolved. They required no change in the experiments or the mathematical claims.

Mechanical checks found **20 unique BibTeX entries, 20 matching metadata records, no duplicate keys, no unresolved citation keys, and no missing local evidence paths in the claim map**. The earlier undefined `ieeetran` key has been corrected.

## Resolved correction

### R2-01 — Move the ACM policy citation away from the IEEEtran claim

**Status: resolved.** The final text cites IEEEtran alone for typesetting and cites ACM beside the distinction between internal repeatability and another team's reproduction. It disclaims external reproduction and an awarded artifact badge.

**Location:** Section VIII, final paragraph.

**Observed text:**

~~~tex
uses IEEEtran for typesetting~\cite{shell2015ieeetran,acm2020artifacts}
~~~

The ACM artifact policy does not describe IEEEtran. This placement suggests support for the wrong statement.

**Correction:**

~~~tex
uses IEEEtran for typesetting~\cite{shell2015ieeetran}
~~~

Then place the ACM citation with a statement about the review categories, for example:

~~~tex
Using the ACM terminology~\cite{acm2020artifacts}, the checks reported here
support internal repeatability; they are not a claim of results reproduced
or replicated by an independent team.
~~~

This also gives the policy a substantive purpose in the paper. Do not add an ACM badge or imply the artifact has passed an external artifact evaluation.

## Focused additions agreed with the coordinator

### R2-02 — Cite the most specific affine antecedents in Section V

**Status: resolved.** The saved affine-feedback subsection cites Zanuttini, Henshall et al. and King–Søndergaard on the appropriate claims. The explicit-table and exact-support qualifications are retained.

**Location:** the opening paragraph of Section V or immediately before the first affine-hull definition.

Karr and Cousot–Cousot already supply the broad program-analysis lineage. The actual operation in this section—forming the strongest affine consequences of an explicit Boolean support—has more specific antecedents.

**Suggested insertion:**

~~~tex
Affine envelopes of explicit Boolean relations are established
abstractions~\cite{zanuttini2002affine,henshall2008affine}.
Combining propositional semantics with inferred congruence equations also
has prior formulations~\cite{king2008congruence}.
~~~

These citations support the lineage, not a claim that one of those papers implements the exact MD5 prototype. Retain the local soundness proof and the statement that the evaluated object is the specified feedback with exact tables.

The finite-support assumption is material. Do not turn a polynomial algorithm on an explicit table into a polynomial algorithm on the succinct MD5 circuit.

### R2-03 — Add the contemporary reduced-MD5 SAT result

**Status: resolved.** Section I now cites Zaikin for a 29-step MD5 compression instance and immediately distinguishes this setting from standard 64-step MD5. Massacci–Marraro and Jovanović–Janičić are also cited for their respective historical lineage.

**Location:** the SAT paragraph in Section I-C.

**Suggested insertion:**

~~~tex
More recently, Zaikin studied parameterized SAT and Cube-and-Conquer
inversion of reduced compression functions, including 29-step
MD5~\cite{zaikin2026preimage}. This is a different task from preserving all
64 steps on a short fixed-length message domain.
~~~

The primary publisher abstract and the author's manuscript both support the 29-step claim. The paper is by Oleg Zaikin alone, in \emph{Constraints}, published online on 23 January 2026. Its DOI contains “025”, which does not change the publication year to 2025.

This update prevents the discussion from treating 2007 experiments as a contemporary account of the best available SAT methods. The draft already correctly avoids treating R31 timeouts as a general solver limit.

### R2-04 — Attribute the actual SMT implementation

**Status: resolved.** Section VII now identifies Z3 with its original solver citation and retains the limits of the archived timeouts.

**Location:** Section VII-B, paragraph beginning “The retained SMT observations”.

If Z3 is named in the prose, attach `\cite{demoura2008z3}` there. The original Z3 paper supports attribution to the solver, not the installed version, options, budgets, or the outcome of this experiment. Those remain artifact facts.

A compact replacement is:

~~~tex
The retained SMT observations use Z3~\cite{demoura2008z3} and have a
narrower role.
~~~

This is a source-attribution improvement; it should not enlarge the solver experiment's claimed scope.

## Citation-by-citation support assessment

| Location / key | Claim supported by the verified primary source | Assessment |
|---|---|---|
| I, `rivest1992md5` | Standard MD5 operations, schedule, padding, IV and feed-forward. | Correct. The article uses the specification as an algorithm definition, not as current security evidence. |
| I and III, `hashcat712` | The inspected optimized single-target kernel implements the same step-43 predicate. | Correct and unusually specific. The pinned source, host-side IV subtraction and algebraic mapping were inspected. |
| I-C, `sasaki2009preimages` | Historical full-MD5 pseudo-preimage/preimage construction using meet-in-the-middle techniques. | Correct. Indexed primary-paper Sections 3 and 5 corroborate the method description; the publisher verifies the full-MD5 result. |
| I-C, `guo2026dual` | Dual-syncopation framework and later theoretical improvement including full-step MD5. | Correct. No unverified current-record claim or numerical exponent is asserted. |
| I-C, `turner2011md5` | Historical security context. | Correctly limited to historical context. |
| I-C, `de2007logical` | Established SAT inversion work on hash functions. | Correct title and authors in the bibliography. The citation key is only an internal compatibility name. |
| I-C, `soos2009sat` | Native XOR constraints and Gaussian elimination in cryptographic SAT solving. | Correct. Both are explicit sections of the primary paper. |
| I-C, `biere2021preprocessing` | Preprocessing, including reasoning with XOR constraints, and the distinction between formula size and solving efficiency. | Correct. The chapter's Sections 9.1 and the XOR discussion directly support these claims. |
| I-C, `dechter1999bucket` | Elimination cost depends on intermediate scopes / induced width. | Correct. The manuscript does not turn an observed ordering into an optimal-width result. |
| I-C, `karr1976affine` | Historical affine program analysis. | Correct as broad lineage. |
| I-C, `cousot1977abstract` | Sound approximation and fixed-point analysis. | Correct as broad lineage; the local implementation is separately proved. |
| VIII, `shell2015ieeetran` | IEEEtran typesetting. | Correct. |
| VIII, `acm2020artifacts` | Artifact/reproducibility categories. | Correct after the verified R2-01 repair; it is now attached to the terminology claim. |

The additional keys in R2-02 through R2-04 have been checked against their actual revised sentences. The historical entries `massacci2000logical` and `jovanovic2005logical` now support a specific historical statement. All 20 inventory entries are cited for identifiable purposes; no `\nocite{*}` is used or needed.

## Review of the non-citation claims and novelty boundaries

### Abstract and Section I

The abstract identifies the step-43 condition as known and states the scalar comparator. It distinguishes exhaustive candidate visitation from per-candidate savings. The phrase “full MD5” is explicitly defined by the computation, with at most 32 unknown message bits. These safeguards are adequate.

The article does not characterize its model-assisted search as a result obtained by a human research committee. The final assistance statement is consistent with the actual project.

### Sections II and III

The encoding treats bytes rather than decimal characters. The cost contract separates preparation, remaining search and validation. The three-byte padding qualification is present. The Hashcat correspondence is a mathematical identification of the predicate, and the prose explicitly declines a performance comparison with Hashcat, GPUs or SIMD.

The citation establishes existence in the pinned August 2025 release. The draft does not assign an earliest invention date or claim that v7.1.2 is the current release. This is the correct evidentiary scope.

### Section IV

The rectangle arguments are presented as elementary facts with proofs. The target, cut, output transformations and bit partitions are quantified. The connected-graph argument is not advertised as a new general lower bound. The easy-zero-set counterexample prevents the residual identity obstruction from becoming a claim of inversion hardness. No additional literature citation is needed to conceal or replace these local proofs.

The phrase “implementation diversity provides a reproducibility check” is qualified immediately by the absence of external replication. “Internal cross-check” would be still clearer under ACM terminology, but the existing sentence does not misrepresent the reviewers as an external team.

### Section V

The affine relaxation is expressly one-sided and a consistent fixed point remains UNKNOWN. The source of possible speedup is not confused with a general algorithmic novelty. Exact supports remain available; the text does not claim that replacing nonlinear relations by their hull is exact.

The synthetic family is treated as a control. Sparse theoretical proof size and stored hexadecimal-mask size are separated. Generic discovery cost is not inferred from the constructive example. The missing general trace exporter is disclosed.

### Section VI

The empirical quantities are attributed to local receipts and the claim ledger rather than to unrelated literature. Citing the literature does not validate these measurements; the empirical audit is the appropriate authority for their arithmetic. The prose retains target counts, nested domains, shared-host limits, stopping rules and implementation boundaries. It does not pool unlike methods into a state-of-the-art ranking.

### Sections VII–IX

The discussion preserves the distinction between formula reduction and input exclusion, and between a failed lifting representation and general inversion hardness. Its proposals for stronger future evidence are stated as requirements, not achieved results.

The conclusion maintains the same scope as the abstract. The word “reproducible” describes the supplied artifact and instructions; it must not be accompanied by a claim of independent reproduction that has not happened.

## Bibliographic metadata audit

The 20-entry inventory is appropriately sized and contains no invented author, DOI or venue. Specific ambiguity resolutions are documented in `LITERATURE_R1.md` and `VERIFIED_REFERENCES.json`:

- Guo's 2026 conference publication and extended ePrint are linked without merging their numerical details.
- The 2008 Henshall preprint is cited under its actual title and version; conflicting 2009 proceedings pagination is not imported.
- King–Søndergaard uses the publisher's title and pages.
- The Biere chapter preserves the primary author order.
- Zaikin's online publication has no invented volume or pagination.
- Hashcat is credited to the developer project, with a pinned commit.
- The RFC DOI values and full author names were checked against RFC Editor content.

## Optional editorial improvement

The opening “A hash function is already a mathematical function” sounds like an answer to a preceding pedagogical discussion. An article can lead directly with the scientific problem:

> Exact reformulations of a cryptographic computation may expose inexpensive necessary conditions without reducing the cost of locating a preimage. Distinguishing these effects requires both semantic equivalence and an end-to-end cost model.

This is original suggested wording. The change is optional and does not affect the technical findings.

## Final targeted verification

The four revised passages were read after the coordinator saved the changes. The added R33 subsection was also inspected: it cites Dechter for the standard natural-join, existential-projection and witness-reconstruction pattern, and assigns only implementation-specific storage accounting and verified affine witness fitting to this project. It makes no new-framework claim.

The final citation inventory again reports 20 unique bibliography entries, matching metadata, zero missing citation keys, zero duplicate keys and zero missing claim-map evidence paths. The introductory opening was revised to state the scientific problem directly.

**R2 is closed.** No further literature expansion or citation correction is requested by this review.

## Scope of closure

This review supports accurate attribution and claim boundaries for the inspected draft. It does not certify global novelty, external reproduction, or acceptance by an IEEE venue. Later edits that introduce new factual claims or move citations should be checked against the same source map.

