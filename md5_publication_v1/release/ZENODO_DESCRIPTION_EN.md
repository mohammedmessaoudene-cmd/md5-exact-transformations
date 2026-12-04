This research report examines the cost of exact transformations in standard
64-step MD5 on restricted short-message domains. It includes a derivation
and local scalar benchmark of a known early-rejection condition, finite
certificates against specified residual decompositions, and evaluations of
exact relation elimination and conditional affine propagation.

The cut-43 condition is attributed to the earlier Hashcat v7.1.2
implementation. Across six held-out 24-bit targets, the recorded median
target-wise speed ratio against the project's declared cut-61 scalar
comparator is 1.422. All candidate inputs are still visited. The
constraint-processing experiments do not establish an MD5 inversion
advantage. In particular, the R35 pilot uses one target and six nested or
paired domains; its proposed filter excludes no MD5 domain and returns
no preimage. Constructive exclusions on a separate synthetic family are
reported with their own scope and certificate-cost qualifications.

The accompanying artifact contains LaTeX and BibTeX sources, raw evidence,
derived data, vector figures, analysis and verification scripts, and internal
review records. It distinguishes mathematical statements, finite checks and
timing observations. AI assistance is disclosed. No external peer review,
general MD5 inversion, new Hashcat optimization, or state-of-the-art
performance claim is made.

Version 1.0.0 was prepared on 4 December 2026. This description is a
deposition draft. The public publication date, repository URL and DOI must
reflect the actual release.

