#!/usr/bin/env python3
"""Map the mathematical section's finite quantitative claims to preserved evidence."""
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parents[1]
E=ROOT/"evidence"
specifications=[
 ("r31.all_pairs","md5_r31/structure/ALL_PARTITIONS_SUMMARY.json",
  ["target","cut","input_bit_pairs","full_rank_pairs","pairs_with_odd_rectangle",
   "trials","forward_evaluations","nontrivial_unordered_bipartitions_covered"],
  "One target, one cut; exact witness scope, not a distributional claim."),
 ("r31.star","md5_r31/structure/COMPACT_STAR_SUMMARY.json",
  ["target","cut","edges","independent_rows","stored_rectangles"],
  "31 separate rank-32 tests, not 992 independent vectors in one space."),
 ("r31.initial","md5_r31/structure/SUMMARY.json",
  ["cases","targets","cuts","partitions"],
  "36 configurations; only three declared partitions on each of three targets."),
 ("r32.odd_units","md5_r32/zeros/SUMMARY.json",
  ["targets","md5_witnesses_replayed","full_md5_root_cross_checks"],
  "Twelve fixed-coordinate witnesses; elementary ring argument, not general hardness."),
]
claims=[]
for identity,relative,fields,scope in specifications:
 p=E/relative;record=json.loads(p.read_text())
 values={field:record[field] for field in fields}
 claims.append({"id":identity,"source":"evidence/"+relative,
                "sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
                "selectors":fields,"values":values,"scope":scope})
assert claims[0]["values"]["input_bit_pairs"]==32*31//2
assert claims[1]["values"]["independent_rows"]==31*32
assert claims[2]["values"]["cases"]==3*4*3
assert claims[0]["values"]["nontrivial_unordered_bipartitions_covered"]==2**31-1
out={"status":"derived_from_preserved_evidence","claims":claims,
     "fresh_replay":"See reproduction/QUICK_VERIFICATION.json for separately executed finite checks."}
(ROOT/"data/MATH_CLAIM_EVIDENCE.json").write_text(json.dumps(out,indent=2)+"\n")
print("Mapped",len(claims),"mathematical evidence families.")

