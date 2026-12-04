# Mathematical cross-review R2: assembled manuscript

**Reviewer:** Internal software agent `/root/publication_math`.

**Scope:** `manuscript/main.tex`, sections 01–09, generated tables, and selected archived receipts/source files. This is an internal mathematical and claim-scope review, not human peer review or external replication. The review used existing data and code; no search, benchmark, or expensive experiment was launched. No manuscript file was modified in this pass.

**Reading state:** The reviewed version of section 03 did not yet contain the coordinator's announced initial-state/digest-order addition. That correction is anticipated below and should not be counted as unresolved after it is integrated. Other findings quote identifiable expressions so that they remain actionable during concurrent consolidation.

## Findings requiring correction or explicit disposition

### R2-01 — Define the Q initialization and the digest decoding before reversing it

**Location:** `manuscript/sections/03_filter.tex`, equations `eq:step` and `eq:local_inverse`, and the paragraph beginning “Subtracting the standard initialization vector”.

**Problem:** The recurrence uses Q at indices −3 through 0, but the reviewed snapshot defines Q only for steps 1 through 64. A digest is defined as a 128-bit string in section 02; its interpretation as four words is not yet specified. Applying a single 128-bit subtraction or using the wrong register order would invalidate the backward derivation.

**Required convention:** The proposed addition is correct:

\[
(Q_{-3},Q_{-2},Q_{-1},Q_0)=(A_0,D_0,C_0,B_0).
\]

Decode the digest as four 32-bit **little-endian** words in the usual A, B, C, D order. Then, word by word modulo 2^32,

\[
(Y_A,Y_B,Y_C,Y_D)
=(A_0+Q_{61},\ B_0+Q_{64},\ C_0+Q_{63},\ D_0+Q_{62}).
\]

The initial permutation and final permutation are consistent with the published recurrence. Step 1 uses A0 as the oldest word and F(B0,C0,D0); after step 64, the register order is (Q61,Q64,Q63,Q62). This is a missing-definition correction, not a sign error in the current filter equations.

### R2-02 — b46 is used without a definition

**Location:** `manuscript/sections/04_certificates.tex`, its opening definition with `c in {43,44,45,46}`; compare the three b-definitions in section 03.

**Problem:** Section 03 defines b45, b44, and b43, while section 04 also uses b46. This leaves one of the four certified residuals formally unspecified.

**Minimal correction:** After the three backward formulas, add:

> For the boundary residual, set \(b_{46}(x;Y)=q_{46}\). The target argument is suppressed in the preceding formulas because Y is fixed.

This agrees with `evidence/md5_r31/structure/PROOF_AND_SCOPE.txt` and the boundary condition inherited from the known suffix.

### R2-03 — Supply the parameter bounds for D(p,k)

**Location:** `manuscript/sections/02_model.tex`, `eq:domain`.

**Problem:** “Within the four-byte range” conveys the intended use, but the displayed set does not formally constrain p or k. For arbitrary real or negative parameters the expression does not define the intended aligned Boolean subcube.

**Minimal correction:** State that k is an integer with 0 ≤ k ≤ 32 and p is an integer with 0 ≤ p < 2^(32−k). In the reported pilot, k belongs to {2,8,20}. This makes its size 2^k and its containment in [0,2^32) immediate. No numeric result changes.

### R2-04 — The R33 method needs its elimination/reconstruction rule, not just its counters

**Location:** `manuscript/sections/06_results.tex`, “R33: Exact Elimination and Witness Storage”.

**Problem:** The text calls the elimination exact and discusses joins, projections, installed pivots, and witness compression, but the manuscript does not state what R33 eliminates or what its witness function preserves. Section 05 proves the affine filtering rule, which is a different method. The archived implementation supplies the missing definition, but the central exactness claim should be understandable in the paper itself.

**Suggested short insertion:** For a variable v, join all current factors whose scopes contain v, obtaining J on their union S, and replace that bucket by

\[
P(z_{S\setminus\{v\}})=\exists v\,J(z_S).
\]

For each retained tuple of P, store one allowed value of v; reverse-order replay reconstructs one extension after the remaining factors have been solved. If the chosen witness function is replaced by an affine expression, that expression must agree on **every stored tuple of its domain**; otherwise retain the original table. This preserves the represented existential relation and the ability to reconstruct one solution. A single stored choice does not itself enumerate every original solution.

**Evidence:** `evidence/md5_r33/engine/exact.py`, particularly projection, witness construction, `compress_choice`, and reconstruction; `evidence/md5_r33/PROOF_AND_COST_CONTRACT.txt`. This is a missing method specification, not a finding that the implementation is unsound. It requires a few sentences/equations, not new experiments.

### R2-05 — The R35 caption calls k a prefix, contrary to the model

**Location:** `manuscript/generated/r35_table.tex`, caption: “The prefix $k$ gives the number of free low bits.”

**Problem:** In section 02, p is the prefix value and k is the free-bit width. The caption conflates the two different parameters.

**Correction:** Replace with “The label k gives the number of free low bits” or “The parameter k is the number of free low bits.” Because this file is generated, make the correction in `scripts/build_analysis.py` and regenerate the table rather than hand-editing the output.

### R2-06 — Do not call the unequal R35 timing boundaries a common end-to-end comparison

**Location:** `manuscript/sections/07_discussion.tex`, “Implementation and measurement”: “This is a real end-to-end comparison of the delivered implementations”.

**Problem:** Section 06 and its captions correctly distinguish a cold Python subprocess, including construction, from calls to an already resident C library. The quoted sentence can be read as claiming that both reported times are complete executions with comparable boundaries. They are not. This is especially material for the microsecond native calls.

**Suggested replacement:** “This is an observed comparison of the delivered pipelines under the declared unequal timing boundaries; it cannot isolate algorithmic complexity from implementation and startup overhead.”

The 35.3 ratio may remain as the explicitly qualified observed overhead ratio. It is not a theorem or a measurement of pure algorithmic speed. No additional baseline run is required to correct this interpretation.

### R2-07 — Scope the conclusion's UNKNOWN claim to the proposed pipelines

**Location:** `manuscript/sections/09_conclusion.tex`, “the recorded MD5 cases remain unresolved”.

**Problem:** The proposed relation/affine pipelines return UNKNOWN, but the reference scans and audits solve the stated finite domains. An unqualified assertion that the cases remain unresolved conflicts with the results section. Also, “Their synthetic controls” ambiguously attributes the displayed collective-exclusion family to both R33 and R35, whereas that family is specifically the R35 control.

**Suggested replacement:**

> The R35 synthetic control shows that collective exclusion is logically possible for the specified affine rules. The recorded MD5 cases remain unresolved by the proposed constraint pipelines, although the reference scans and independent audit code resolve the finite domains.

In the following sentence, “where their cost fails to repay the reduction they produce” should identify the reduction as internal representation simplification, since no MD5 input-domain reduction was produced. A precise alternative is “where internal representation reductions fail to yield a measured search advantage.”

## Equations and empirical arithmetic checked without finding a discrepancy

This section records what was actually inspected; it is not a general program-correctness certificate.

- **Local inverse and cut 43:** The subtractions in the inverse step, the fourth-round I function, and the dependencies of b45/b44/b43 are consistent. Step 49 has message index 0 and rotation 6; step 48 has message index 2 and rotation 23; step 47 has message index 15 and rotation 16. The per-candidate right-hand side uses three subtractions and three XOR operations once the target constants and M0 are available.
- **Padding:** For 1 ≤ ell ≤ 3, M0 = x + 2^(8 ell + 7), because the padding byte occupies disjoint higher bits. For ell = 4, M0 = x and M1 contains the padding byte. The manuscript's warning against silently substituting x for M0 at shorter lengths is correct. Reverse steps 50–64 use only known words in these domains.
- **Hashcat mapping:** Under the versioned source excerpt already audited, a_rev = C49, pre_cd = q47 XOR q46, pre_a = b45, pre_b = b44, pre_c = b43, and forward register c after step 43 is Q43. The table is consistent with those identities. This mathematical review does not re-establish the historical release date or bibliographic record.
- **Suffix bit count:** Q46 through Q64 are nineteen words, hence 608 bits. The R33 statement does not mistakenly count fifteen inverse steps as only fifteen known words.
- **R30 sampling and selection:** `frozen_policy.json` selects among cuts 43–46; the other two tested cuts are references. The three pilot domains have 20 free bits. The six confirmation domains and five repetitions agree with the 90-scan count. The 1.422 statistic is the median across targets of ratios of method medians, not a ratio constructed by pooling all times.
- **R33 graph and savings:** The original receipts give 12,956 factors and 19,612 nonconstant variables. The stated savings agree with 113,806 − 2×4,127 = 105,552 and 108,712 − 2×4,116 = 100,480 accounted entries. The text correctly compares storage at the same installed prefix and does not compare peak RSS as if the completed workloads were identical.
- **R35 domain counts:** Six audits total 2(2^2 + 2^8 + 2^20) = 2,097,672 evaluations. The two size-2^20 parents are disjoint and each contains its smaller cubes, so their union has 2,097,152 messages. Opposite cases differ in fixed bit 31, which is outside every free-low-bit range used.
- **R35 statuses:** Archived adaptation outcomes are five fixed points with 11, 5, 4, 4, and 9 completed passes, followed by the empty k=20 case at its 12-pass limit. All remain UNKNOWN. The deleted-row range 77–364 concerns auxiliary supports and is not presented as a count of eliminated input messages.
- **Abstract quantifiers:** The abstract correctly distinguishes the six R30 targets from the single R35 target, identifies cut 43 as known, and limits the non-exclusion/non-preimage statement to the two proposed R35 implementations. No general MD5 lower bound or new general preimage attack is asserted there.

## Remaining review boundary

This pass did not rerun benchmarks, prove the entire circuit encoder against RFC 1321, review every line of the R33/R35 engines, or verify public-source dates. It did inspect the equations, the main scope claims, and the selected source-to-number mappings above. Bibliographic priority, build fidelity, file-manifest completeness, and publication metadata remain separate review responsibilities.

After R2-01 through R2-07 are disposed of, a short final read should check that regenerated tables and the conclusion retain the corrected language. None of the identified issues requires a new cryptanalytic experiment.
