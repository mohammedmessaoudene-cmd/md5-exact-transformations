# Literature and prior-art review — R1

**Date:** 4 December 2026.  
**Reviewer role:** software-agent bibliographic and source-code audit within the same model-assisted project. This is not external human peer review.

## Outcome

The defensible contribution is an auditable study of exact reformulations, restricted certificates and measured implementation costs. It is not a new general MD5 inversion method, a new step-43 rejection predicate, or a new theory of affine inference.

A curated bibliography of 20 references is supplied in `manuscript/references.bib`. `bibliography/VERIFIED_REFERENCES.json` records primary metadata, relevant claims and limits. Entries need not all be cited: select the references that support statements actually made.

## Main findings and decisions

### R1-01 — Exact Hashcat antecedent: resolved by explicit attribution

Hashcat v7.1.2 contains the same backward preparation and candidate-dependent step-43 predicate in its optimized single-target MD5 kernel. Primary source was recovered through the GitHub connector, including the tag-to-commit mapping and the host module that subtracts the IV. The returned file's Git blob identifier was independently reproduced and its SHA-256 was computed.

The version is pinned to commit `c75f446c44cd3f0742035a1394416c39bee5ea8f`, dated 23 August 2025. See `bibliography/HASHCAT_712_MAPPING.md` and `HASHCAT_712_SOURCE_VERIFICATION.json`. This is sufficient to defeat a novelty claim for the predicate. It does not establish the earliest historical invention or compare runtime with Hashcat.

The mapping uses the padded word \(M_0(x)\). For three-byte messages, the padding bit is part of that word; it cannot be replaced by the numeric message value alone.

### R1-02 — Current preimage context: 2009 is historical

[Sasaki and Aoki, EUROCRYPT 2009](https://link.springer.com/chapter/10.1007/978-3-642-01001-9_8) is a historical full-MD5 preimage result. [Guo et al., EUROCRYPT 2026](https://link.springer.com/chapter/10.1007/978-3-032-25333-0_5) supplies a later theoretical improvement and must prevent any statement that the 2009 bound is the current record.

The 2026 authors are Jian Guo, **Haoran Li**, Meicheng Liu, Shichang Wang and Tianyu Zhang. The final publication is LNCS 16546, pp. 121–151; DOI 10.1007/978-3-032-25333-0_5. The ePrint record is 2026/353 and labels its extended manuscript a major revision of the published work.

The main article can state the improvement qualitatively. R30 records a discrepancy between 2^122.4 in the extended manuscript's opening table and 2^122.5 in its MD5 appendix. The appendix's Table 26 value 2^122.5 was found again in the indexed primary paper; the full ePrint PDF was not directly retrievable by the web opener in this audit. The abstract and bibliographic metadata were verified directly. Do not silently collapse version-specific numbers or describe the external attack as reproduced here.

### R1-03 — SAT lineage and a current comparison

The early hash-SAT work is not correctly described by “De, Kumar and Saha.” The verified 2007 paper is by **Debapratim De, Abishek Kumarasubramanian and Ramarathnam Venkatesan**, titled [Inversion Attacks on Secure Hash Functions Using SAT Solvers](https://link.springer.com/chapter/10.1007/978-3-540-72788-0_36). The internal citation key `de2007logical` is retained for draft compatibility only.

Massacci and Marraro supply the earlier logical-cryptanalysis lineage; Jovanović and Janičić specifically address hash functions in 2005. These are useful contextual references, but need not all be inserted if the section remains compact.

[Soos, Nohl and Castelluccia](https://link.springer.com/chapter/10.1007/978-3-642-02777-2_24) explicitly discuss native XOR constraints and Gaussian elimination. Their experiments concern stream ciphers, so the reference must not be made to support an MD5 recovery result.

A directly relevant contemporary source is [Zaikin, Constraints, 2026](https://link.springer.com/article/10.1007/s10601-025-09383-0). It reports parameterized SAT and Cube-and-Conquer experiments on the **29-step MD5 compression function**. This is materially different from retaining 64-step MD5 while restricting the message domain. It supports a short current-work paragraph, not a numerical comparison with R31. No final volume or pages were invented for its online publication.

### R1-04 — Exact affine consequences have established antecedents

Karr and Cousot–Cousot establish important conceptual lineage, but the most specific references are:

- [Zanuttini, ECAI 2002](https://frontiersinai.com/ecai/ecai2002/pdf/p0287.pdf): affine formulas over \(\mathbb F_2\) and the least affine upper bound of an explicitly represented relation.
- [Henshall et al., arXiv:0804.0066v1](https://arxiv.org/html/0804.0066v1): Boolean affine envelopes and projection properties with a BDD representation.
- [King and Søndergaard, CAV 2008](https://link.springer.com/chapter/10.1007/978-3-540-70545-1_26): propositional semantics combined with inferred congruence equations.

Use these to situate the operations in Section V. The project's soundness invariant and explicit table-processing schedule remain separately specified and proved. No reference implies that a consistent affine relaxation is an exact solution of the nonlinear circuit.

Polynomial complexity in the number of rows of an **explicit** relation must not become a claim of polynomial inversion for a succinct circuit. The draft's emphasis on charged work and exact tables is appropriate.

### R1-05 — Smaller representations are not enough

[Biere, Järvisalo and Kiesl](https://fmv.jku.at/papers/BiereJarvisaloKiesl-SAT-Handbook-2021-Preprocessing-Chapter-Manuscript.pdf), Section 9.1, explicitly explain that a smaller formula does not necessarily solve faster. This is a precise reference for the distinction motivating the report.

[Dechter](https://www.sciencedirect.com/science/article/pii/S0004370299000594) gives the corresponding structural perspective for elimination. Observed scopes for an ordering cannot be promoted to an optimal-width result or a lower bound for all algorithms.

### R1-06 — Reproducibility and format are separate claims

The [ACM artifact policy, version 1.1](https://www.acm.org/publications/policies/artifact-review-and-badging-current) distinguishes same-project repeatability from results reproduced by another team and from independent-artifact replication. The current policy's indexed primary CMS copy was inspected. Software-agent reviews and alternative implementations in the same project must remain explicitly internal. No badge has been awarded.

[IEEEtran documentation](https://www.ewh.ieee.org/conf/holm/res/IEEEtran_HOWTO.pdf) supports the formatting choice. It supplies no publication or acceptance status. The citation key is `shell2015ieeetran`.

## Metadata issues avoided

1. Guo's given name is Haoran Li in the primary sources; a secondary ePrint index used Hao Li.
2. The De et al. authors and title are corrected as above.
3. The Biere chapter's author order is Biere, Järvisalo, Kiesl, as on the paper and publisher list; one university catalogue had another order.
4. The King–Søndergaard publisher title uses “Using SAT” and pages 281–293. An older author webpage has conflicting wording and pagination.
5. Henshall's verified 2008 arXiv title is **Binary Decision Diagrams for Affine Approximation**. It is not silently merged with the 2009 proceedings title **Boolean Affine Approximation with Binary Decision Diagrams**, for which inspected records disagreed on pages.
6. A missing verified DOI is represented as absent, not invented.
7. Hashcat v7.1.2 is a historical pinned reference. The moving website's current release number is irrelevant to the prior-art claim.

## Handoff for the next review

The second pass should check every citation in the assembled manuscript, especially the new affine references and the location of the ACM policy citation. The source inventory supports a rigorous case-study positioning. It cannot guarantee publishability, an exhaustive literature search, a new algorithmic contribution, or external validation.

