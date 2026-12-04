# Hashcat v7.1.2 and the R30 step-43 predicate

## Finding

The exact target-conditioned predicate called the step-43 filter in R30 is already implemented in the single-target function `m00000s` of Hashcat v7.1.2. The appropriate manuscript claim is an explicit derivation, a controlled scalar reimplementation, and an audit of the resulting cost. The predicate itself must not be presented as a new cryptanalytic technique.

Primary sources:

- [Pinned kernel](https://github.com/hashcat/hashcat/blob/c75f446c44cd3f0742035a1394416c39bee5ea8f/OpenCL/m00000_a3-optimized.cl).
- [Pinned digest-decoding module](https://github.com/hashcat/hashcat/blob/c75f446c44cd3f0742035a1394416c39bee5ea8f/src/modules/module_00000.c).
- [Official release list](https://hashcat.net/hashcat/).

The tag `v7.1.2` resolves to commit `c75f446c44cd3f0742035a1394416c39bee5ea8f`, dated 23 August 2025. The kernel's Git blob identifier and its independently computed SHA-256 are recorded in `HASHCAT_712_SOURCE_VERIFICATION.json`. The upstream file contains 22,383 bytes and 664 lines. Full source was read through the primary GitHub connector, rather than relying solely on a search snippet or a mirror.

## Convention

Use the paper's one-based step numbering, with \(Q_i\) the updated word at step \(i\). All addition and subtraction below are in \(\mathbb Z/2^{32}\mathbb Z\). Let \(M_0(x)\) be the actual first padded message word. For a four-byte message it is the encoded 32-bit integer \(x\); for a three-byte message it also contains the padding bit. Substituting \(x\) for \(M_0(x)\) without the three-byte qualification would give the wrong correspondence.

Hashcat's `MD5C3f` denotes the constant for one-based step 64; `MD5C30` denotes step 49. This indexing difference is essential when counting the forward operations.

## Exact correspondence

| Upstream operation or location | Mathematical meaning in R30 |
|---|---|
| `src/modules/module_00000.c`, optimized branch, lines 77–82 | Subtract the four IV words from the decoded digest; this removes the feed-forward before kernel reversal. |
| Kernel reverse-step macro, lines 17–24 | Recover the oldest state word by undoing the output addition, rotation, Boolean function, message word and step constant. |
| Kernel calls at lines 302–316 | Reverse the known-message suffix, steps 64 through 50. The resulting state is \((Q_{49},Q_{48},Q_{47},Q_{46})\) in \((a,b,c,d)\) order. |
| Kernel call at line 317, step 49 with message contribution set to zero | Store \(C_{49}(Y)=Q_{45}+M_0\) in `a_rev`. This is a target-dependent sum, not an independently recovered \(Q_{45}\). |
| Kernel line 319 | Store \(B_{48}=q_{47}\mathbin{\oplus}q_{46}\) in `pre_cd`, before the partially reversed registers are overwritten. |
| Partial reverse calls at lines 321–322 | Store \(A_{48}\) in `b_rev` and \(A_{47}\) in `c_rev`, leaving the third-round XOR terms to be evaluated per candidate. |
| Per-candidate lines 336–339 | Compute \(b_{45}=C_{49}-M_0\), \(b_{44}=A_{48}-(b_{45}\oplus B_{48})\), and \(b_{43}=A_{47}-(b_{45}\oplus b_{44}\oplus q_{46})\); `pre_d` remains \(q_{46}\). |
| Forward line 392, constant index `2a` | Finish one-based step 43, whose updated register is `c`. |
| Comparison at line 394 | Reject a candidate unless \(Q_{43}(x)=b_{43}(x;Y)\). |
| Forward lines 396–400 | Continue surviving candidates to step 46 and compare against \(q_{46}\). |

The relation between the paper symbols and the prepared upstream registers is therefore:

\[
a_{\rm rev}=C_{49},\qquad b_{\rm rev}=A_{48},\qquad
c_{\rm rev}=A_{47},\qquad d_{\rm rev}=q_{46},
\]

with `pre_cd` equal to the earlier \(q_{47}\oplus q_{46}\). This identifies the same predicate algebraically; the resemblance is more specific than merely sharing a forward/backward strategy.

## Recommended manuscript wording

> The target-conditioned step-43 predicate has a direct antecedent in Hashcat's optimized single-target MD5 kernel [hashcat712]. We give its derivation in the fixed-length message convention used here and measure a scalar reimplementation against explicit scalar comparators. Our contribution is the auditable formulation, cost accounting, and bounded-family follow-up analysis; we do not claim the early-rejection predicate as new.

Use the paper's real reference format in place of the key in brackets. This paragraph is proposed original wording, not a quotation from Hashcat.

## Limits of the finding

This inspection establishes existence in a public release dated August 2025. It does not establish the first introduction date or the individual inventor. The software citation should credit the project, rather than assign algorithmic invention to the author of the release commit.

The publication task has not benchmarked or executed Hashcat. R30's comparisons among scalar kernels therefore do not measure improvement over Hashcat, GPU or SIMD implementations, or the fastest available implementation. A source-level correspondence and a performance comparison are distinct observations.

The inspected release is pinned for stable citation. The official download page was also observed to list a later release, v8.1.0, dated 30 November 2026; the paper need not discuss that moving current-version fact at all.

