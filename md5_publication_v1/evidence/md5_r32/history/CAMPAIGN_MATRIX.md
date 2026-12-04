# Matrice de lecture campagne par campagne

Les résultats ci-dessous sont ceux déclarés dans les rapports effectivement lus. Leur lecture ne constitue pas une réexécution. Les empreintes et niveaux de revue figurent dans HISTORY_COVERAGE.json.

| Campagne | Famille effectivement examinée | Conclusion du rapport, avec sa portée | Reproduction dans cet audit |
| --- | --- | --- | --- |
| R3 | Exact encoding, arithmetic MD5, primitive synthesis, finite interpolation, linear recurrence and matrix composition | Exact direct function; stated interpolation/fusion classes fail; no new global simplification | Non ; lecture |
| R4 | Two-step additive split, rational interpolation, rank/ANF/OBDD, rotation grammars | Local identity has no full-hash speed gain; restricted classes excluded; Q2 noninjectivity already witnessed | Non ; lecture |
| R5 | Three-step split by noncontiguous character pairs, difference-cardinality certificate | Three steps reconstructed; four-step additive extension fails; one rotation family excluded; timing gain unconfirmed | Non ; lecture |
| R6 | Low-rank rational interaction factors at step4, global output recurrence, masked synthesis | Exact local rank7/10 factors; full-hash timings unfavorable; output recurrences fail reserve | Non ; lecture |
| R7 | Finite inverse interpolation, inverse steps, H16, direct/inverse/eliminated SMT | 256 prepared inverse pairs; H16 invertible; three tiny full-MD5 targets; no general inverse | Non ; lecture |
| R8 | H21 analytic window, fixed-point and boundary formulations, known suffix elimination | Reduced H21 success; four tiny standard preimages; exhaustive baseline faster | Non ; lecture |
| R9 | H23/H24 masks, cyclic congruences, reuse CEGAR, carry-save/prefix adders, MILP | Reduced successes; relaxed models fail full rehash; complete new methods inconclusive | Non ; lecture |
| R10 | Exact cyclic/report equations and translated-rotation root solver | Local root solver exact with known translations; tiny full-MD5 successes slower than scan | Non ; lecture |
| R11 | Common bidirectional word graph and local inverse plugin across seven hashes | Local integration gains only against generic solver; rotation plugin zero activation in full graphs | Non ; lecture |
| R12 | Symbolic inverse pivots and redundant inverse constraints with unknown boundaries | Exact symbolic applicability; no confirmed large-domain inversion advantage | Non ; lecture |
| R13 | Signed relations, supports, constructive disjunction and conflict minimization | Conditional pairs excluded after n−1 hypotheses; no scalable benefit | Non ; lecture |
| R14 | General XOR plus exact dense Boolean polynomials and XL contradictions | 1024-message conditional cubes rejected, but cost exceeds enumeration and remains exponential in free bits | Non ; lecture |
| R15 | Shared XOR/AND circuit, bounded cuts, UNSAT core generalization | Sparse representation; one cube grows16→256 after120 hypotheses; no cost gain | Non ; lecture |
| R16 | Implicit sparse high-degree relations and repeatedly fitted local binary Jacobian | Declared supports full rank; synthetic inverse controls pass; no full-hash preimages | Non ; lecture |
| R17 | Learned affine output coordinates, triangular inversion, component-degree certificates | Constructed triangular controls invert; stated affine classes excluded for hashes | Non ; lecture |
| R18 | Mixed input-output bilinear/quadratic equations and nonlinear coordinate maps | Finite-field inverse control learned; named MD5/SHA supports full rank; no hash inverse learned | Non ; lecture |
| R19 | Target-dependent orbit recurrences, shared and per-bit quadratic recurrences | Constructed periodic controls invert; no MD5/SHA preimages; finite prefix fit is not global law | Non ; lecture |
| R20 | Compact multivalued inverse of two translated rotations | Arithmetic progressions compress huge root sets; full MD5 coupling remains unresolved | Non ; lecture |
| R21 | Repeated exact boundary projection and Jacobian residual correction | No large-domain preimages; local projection is not a contraction; two256-choice controls only | Non ; lecture |
| R22 | Analytic H31 separation, published MITM components and masked carry compatibility | Real reduced-domain elimination32bits; fixed-IV full MD5 not solved | Non ; lecture |
| R23 | Common affine and selected quadratic separator keys at every cut | Specified templates/classes excluded exactly; no general separation impossibility | Non ; lecture |
| R24 | 1000-bit arithmetic, chained-block segmentation, parallelism and Walsh models | Local large-word inverse; blocks stay coupled; no predictive/full-hash inverse from partial spectrum | Non ; lecture |
| R25 | Loopy factor messages and exact local region joins up to6bits | Marginals fail to carry useful target information; no large-domain preimage; small exact contractions already tried | Non ; lecture |
| R26 | Single-input exact zero equation after state elimination and digest refinement | Exact equation, including multiblock; only three one-byte targets solved; no gain | Non ; lecture |
| R27 | SAT translation, join cut choice and2/4-bit input partitions | No reusable advantage; small backdoor condition formulated but not found | Non ; lecture |
| R28 | Uniform/adaptive input-bit affine backdoor certificates | MD5 bounds127of128 and999of1000 within precise linearization class; no inverse-hardness theorem | Non ; lecture |
| R29 | Exact Boolean existential projection with coefficient solvability/resultants | All selected MD5 pivots unit-coefficient; general nonunit case inactive; no benefit over substitution | Non ; lecture et inspection ciblée |
| R30 | Backward-derived early rejection at Q43 and fair native benchmark | Reported1.422 median constant speedup; candidate exponent unchanged; full32 scan remains enumeration | Non ; lecture et inspection ciblée |
| R31 | Residual separation certificates, naive2-adic lifting, exact SMT variants | Scoped exclusions and invalid naive lifting; seven searches unknown; smaller SAT encoding did not solve | Non ; lecture et inspection ciblée |

Deux annexes non numérotées ont aussi été lues : MD5_NUMERIQUE (4 novembre : fonction arithmétique, interpolation finie) et MD5_FONCTION_GLOBALE_VERIFIEE (5 novembre : identification instrumentée des sous-étapes, composition et série de Newton). Aucun inverse général n’est déclaré par ces annexes.
