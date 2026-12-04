"""Machine-readable provenance and anti-repetition register of reports actually read.

This generates a review inventory. It does not rerun historical experiments.
"""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
historical=[
(3,'Exact encoding, arithmetic MD5, primitive synthesis, finite interpolation, linear recurrence and matrix composition','Exact direct function; stated interpolation/fusion classes fail; no new global simplification','REPORT_ONLY'),
(4,'Two-step additive split, rational interpolation, rank/ANF/OBDD, rotation grammars','Local identity has no full-hash speed gain; restricted classes excluded; Q2 noninjectivity already witnessed','REPORT_ONLY'),
(5,'Three-step split by noncontiguous character pairs, difference-cardinality certificate','Three steps reconstructed; four-step additive extension fails; one rotation family excluded; timing gain unconfirmed','REPORT_ONLY'),
(6,'Low-rank rational interaction factors at step4, global output recurrence, masked synthesis','Exact local rank7/10 factors; full-hash timings unfavorable; output recurrences fail reserve','REPORT_ONLY'),
(7,'Finite inverse interpolation, inverse steps, H16, direct/inverse/eliminated SMT','256 prepared inverse pairs; H16 invertible; three tiny full-MD5 targets; no general inverse','REPORT_ONLY'),
(8,'H21 analytic window, fixed-point and boundary formulations, known suffix elimination','Reduced H21 success; four tiny standard preimages; exhaustive baseline faster','REPORT_ONLY'),
(9,'H23/H24 masks, cyclic congruences, reuse CEGAR, carry-save/prefix adders, MILP','Reduced successes; relaxed models fail full rehash; complete new methods inconclusive','REPORT_ONLY'),
(10,'Exact cyclic/report equations and translated-rotation root solver','Local root solver exact with known translations; tiny full-MD5 successes slower than scan','REPORT_ONLY'),
(11,'Common bidirectional word graph and local inverse plugin across seven hashes','Local integration gains only against generic solver; rotation plugin zero activation in full graphs','REPORT_ONLY'),
(12,'Symbolic inverse pivots and redundant inverse constraints with unknown boundaries','Exact symbolic applicability; no confirmed large-domain inversion advantage','REPORT_ONLY'),
(13,'Signed relations, supports, constructive disjunction and conflict minimization','Conditional pairs excluded after n−1 hypotheses; no scalable benefit','REPORT_ONLY'),
(14,'General XOR plus exact dense Boolean polynomials and XL contradictions','1024-message conditional cubes rejected, but cost exceeds enumeration and remains exponential in free bits','REPORT_ONLY'),
(15,'Shared XOR/AND circuit, bounded cuts, UNSAT core generalization','Sparse representation; one cube grows16→256 after120 hypotheses; no cost gain','REPORT_ONLY'),
(16,'Implicit sparse high-degree relations and repeatedly fitted local binary Jacobian','Declared supports full rank; synthetic inverse controls pass; no full-hash preimages','REPORT_ONLY'),
(17,'Learned affine output coordinates, triangular inversion, component-degree certificates','Constructed triangular controls invert; stated affine classes excluded for hashes','REPORT_ONLY'),
(18,'Mixed input-output bilinear/quadratic equations and nonlinear coordinate maps','Finite-field inverse control learned; named MD5/SHA supports full rank; no hash inverse learned','REPORT_ONLY'),
(19,'Target-dependent orbit recurrences, shared and per-bit quadratic recurrences','Constructed periodic controls invert; no MD5/SHA preimages; finite prefix fit is not global law','REPORT_ONLY'),
(20,'Compact multivalued inverse of two translated rotations','Arithmetic progressions compress huge root sets; full MD5 coupling remains unresolved','REPORT_ONLY'),
(21,'Repeated exact boundary projection and Jacobian residual correction','No large-domain preimages; local projection is not a contraction; two256-choice controls only','REPORT_ONLY'),
(22,'Analytic H31 separation, published MITM components and masked carry compatibility','Real reduced-domain elimination32bits; fixed-IV full MD5 not solved','REPORT_ONLY'),
(23,'Common affine and selected quadratic separator keys at every cut','Specified templates/classes excluded exactly; no general separation impossibility','REPORT_ONLY'),
(24,'1000-bit arithmetic, chained-block segmentation, parallelism and Walsh models','Local large-word inverse; blocks stay coupled; no predictive/full-hash inverse from partial spectrum','REPORT_ONLY'),
(25,'Loopy factor messages and exact local region joins up to6bits','Marginals fail to carry useful target information; no large-domain preimage; small exact contractions already tried','REPORT_ONLY'),
(26,'Single-input exact zero equation after state elimination and digest refinement','Exact equation, including multiblock; only three one-byte targets solved; no gain','REPORT_ONLY'),
(27,'SAT translation, join cut choice and2/4-bit input partitions','No reusable advantage; small backdoor condition formulated but not found','REPORT_ONLY'),
(28,'Uniform/adaptive input-bit affine backdoor certificates','MD5 bounds127of128 and999of1000 within precise linearization class; no inverse-hardness theorem','REPORT_ONLY'),
(29,'Exact Boolean existential projection with coefficient solvability/resultants','All selected MD5 pivots unit-coefficient; general nonunit case inactive; no benefit over substitution','REPORT_AND_LOCAL_PROOF_READ'),
(30,'Backward-derived early rejection at Q43 and fair native benchmark','Reported1.422 median constant speedup; candidate exponent unchanged; full32 scan remains enumeration','REPORT_AND_SELECTED_CODE_READ'),
(31,'Residual separation certificates, naive2-adic lifting, exact SMT variants','Scoped exclusions and invalid naive lifting; seven searches unknown; smaller SAT encoding did not solve','REPORT_AND_SELECTED_CODE_READ')]

def report_path(n):
    if n<=15:return next((ROOT/f'R{n}').glob('RAPPORT*'))
    if n<=28:return next((ROOT/f'R{n}_from_archive').glob('RAPPORT*'))
    if n==29:return ROOT/'R29/RAPPORT_R29.md'
    if n==30:return ROOT/'../../md5_r30/RAPPORT_R30.txt'
    return ROOT/'../../md5_r31/BILAN_R31.txt'

def stamp(p):
    data=p.read_bytes()
    return {'path':str(p.resolve()),'sha256':hashlib.sha256(data).hexdigest(),
       'bytes':len(data),'lines':len(data.decode().splitlines())}

rows=[]
for n,family,result,level in historical:
    p=report_path(n)
    source=('local report already present, identified by its title; no Library transfer receipt assumed' if n<=14
       else 'fresh title lookup and official materialization; selected original-thread report' if n in (15,29)
       else 'report extracted from freshly resolved uniquely named archive' if n<=28
       else 'local complete campaign dossier')
    rows.append({'campaign':f'R{n}','source':stamp(p),'review_status':level,
      'historical_results_reproduced_in_this_review':False,'provenance':source,
      'family':family,'reported_conclusion':result})
for title in ['MD5_NUMERIQUE','MD5_FONCTION_GLOBALE_VERIFIEE']:
    rows.append({'campaign':title,'source':stamp(ROOT/title/'RAPPORT.md'),'review_status':'REPORT_ONLY',
      'historical_results_reproduced_in_this_review':False,
      'provenance':'Report from fresh uniquely named archive; these are unnumbered November4/5 annexes, not assumed R1/R2'})
coverage={'date':'2026-12-04','scope':'Reports R3 through R31 plus two unnumbered numerical annexes; current R32 compared separately',
  'numbered_reports_read':29,'unnumbered_reports_read':2,'all_R3_through_R31_reports_read':True,
  'all_historical_attachment_contents_read':False,'all_historical_experiments_reproduced':False,
  'R1_R2':'No report with those labels in the supplied catalog; their existence/content is not inferred.',
  'identity_incident':'Earlier batched report materialization returned a global mismatch;12 unique reports were nevertheless present locally. Missing generic RAPPORT.md IDs were not substituted or retried. Unique archive/title references were refreshed.',
  'rows':rows,
  'current_R32_reviewed':[stamp(ROOT/'../coordinates/PROOF_AND_RESULT.md'),stamp(ROOT/'../zeros/PREUVE_UNITES.md')],
  'current_new_scope_probe':stamp(ROOT/'width_probe/SUMMARY.json'),
  'current_probe_preimage_searches':0,
  'R25_source_reused_for_current_probe':{'compilation':'four-byte full-MD5 factor graph','source_code_inspected':['src/model.py','src/regions.py'],'quick_controls':'three hashlib traces and 38,868 factor memberships','historical_R25_campaign_rerun':False},
  'important_rediscovery':'Q2 noninjectivity was already reported in R4 section7; R32 corrected to call its Q2 witness a recheck.'}
(ROOT/'HISTORY_COVERAGE.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n')
table=['# Matrice de lecture campagne par campagne','',
 'Les résultats ci-dessous sont ceux déclarés dans les rapports effectivement lus. Leur lecture ne constitue pas une réexécution. Les empreintes et niveaux de revue figurent dans HISTORY_COVERAGE.json.','',
 '| Campagne | Famille effectivement examinée | Conclusion du rapport, avec sa portée | Reproduction dans cet audit |',
 '| --- | --- | --- | --- |']
for row in rows:
    if 'family' in row:table.append('| '+row['campaign']+' | '+row['family']+' | '+row['reported_conclusion']+' | Non ; lecture'+(' et inspection ciblée' if row['review_status']!='REPORT_ONLY' else '')+' |')
table+=['','Deux annexes non numérotées ont aussi été lues : MD5_NUMERIQUE (4 novembre : fonction arithmétique, interpolation finie) et MD5_FONCTION_GLOBALE_VERIFIEE (5 novembre : identification instrumentée des sous-étapes, composition et série de Newton). Aucun inverse général n’est déclaré par ces annexes.','']
(ROOT/'CAMPAIGN_MATRIX.md').write_text('\n'.join(table))
print(json.dumps({'numbered_reports':29,'unnumbered_reports':2,'bytes_of_reports':sum(x['source']['bytes'] for x in rows),'historical_reexecutions':0,'new_scope_probe_preimage_searches':0},indent=2))

if __name__=='__main__':pass
