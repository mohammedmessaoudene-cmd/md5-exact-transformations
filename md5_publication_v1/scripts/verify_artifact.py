#!/usr/bin/env python3
"""Finite publication checks, using archived certificates and independent computations.

Does not repeat the 2^32 benchmark. Original evidence is read-only. A requested
single-case replay uses the preserved R35 temporary-directory runner.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import random
import re
import struct
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT/"evidence"
sys.dont_write_bytecode=True
MASK=(1<<32)-1

def read(relative):
    return json.loads((EVIDENCE/relative).read_text())

def load_module(name, relative):
    spec=importlib.util.spec_from_file_location(name,EVIDENCE/relative)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def check(condition,message):
    if not condition: raise AssertionError(message)

def gf2_rank(rows):
    pivots={}
    for value in rows:
        value=int(value)
        while value:
            bit=value.bit_length()-1
            if bit in pivots:value^=pivots[bit]
            else:
                pivots[bit]=value
                break
    return len(pivots)

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--replay-case",action="store_true")
    args=cli.parse_args()
    started=time.perf_counter()
    checks={}
    provenance=json.loads((EVIDENCE/"PROVENANCE.json").read_text())
    for entry in provenance["files"]:
        path=ROOT/entry["path"]
        check(path.is_file(),"Missing evidence "+entry["path"])
        check(hashlib.sha256(path.read_bytes()).hexdigest()==entry["sha256"],
              "Altered evidence "+entry["path"])
    checks["evidence_files_unchanged"]=len(provenance["files"])

    model=load_module("publication_md5_model","md5_r30/src/md5_model.py")
    independent=load_module("publication_independent_md5",
                  "md5_r31/structure/reference/independent_reference.py")
    check(tuple(model.K)==tuple(independent.K),"MD5 constants differ between implementations")
    rng=random.Random(0x20261204)
    digest_checks=0
    necessary_checks=0
    for length in (1,2,3,4):
        values=[0,1,(1<<(8*length))-1]+[rng.getrandbits(8*length) for _ in range(64)]
        for value in values:
            data=value.to_bytes(length,"little")
            target=hashlib.md5(data).digest()
            check(model.digest(data)==target,"Model/hashlib disagreement")
            words=struct.unpack("<16I",model.pad(data))
            _,q=model.compression(words)
            context=model.reverse_known_suffix(target,length)
            for cut in (43,44,45,46):
                check(q[cut]==model.necessary_value(value,length,cut,context),
                      "Necessary filter rejects a true message")
                necessary_checks+=1
            digest_checks+=1
    for data in (b"",b"a",b"abc",b"message digest",b"abcdefghijklmnopqrstuvwxyz",
                 bytes(range(55)),bytes(range(56)),bytes(range(64)),bytes(range(128))):
        check(model.digest(data)==hashlib.md5(data).digest(),"MD5 boundary case")
        digest_checks+=1
    checks["model_hashlib_checks"]=digest_checks
    checks["necessary_filter_checks"]=necessary_checks

    cert=read("md5_r31/structure/COMPACT_STAR_CERTIFICATE.json")
    target=bytes.fromhex(cert["target"])
    h=struct.unpack("<4I",target)
    final=tuple((a-b)&MASK for a,b in zip(h,independent.IV))
    cache={}
    def literal_values(value,cut):
        key=(value,cut)
        if key not in cache:
            digest,states=independent.trace4(value)
            check(digest==hashlib.md5(value.to_bytes(4,"little")).digest(),"Independent MD5 mismatch")
            state=final
            words=independent.words4(value)
            for index in range(63,cut-1,-1):
                state=independent.inverse_step(state,index,words[independent.word_index(index)])
            cache[key]=(states[cut][1],state[1])
        return cache[key]
    check(len(cert["cases"])==31,"Star edge count")
    check({(r["i"],r["j"]) for r in cert["cases"]}=={(0,j) for j in range(1,32)},
          "Star is not the declared connected graph")
    witness_count=0
    for edge in cert["cases"]:
        differences=[]
        odd=False
        for w in edge["witnesses"]:
            base=w["base"]
            expected=[base,base^(1<<edge["i"]),base^(1<<edge["j"]),
                      base^(1<<edge["i"])^(1<<edge["j"])]
            check(w["x"]==expected,"Rectangle coordinates")
            pairs=[literal_values(value,cert["cut"]) for value in expected]
            qs=[pair[0] for pair in pairs];bs=[pair[1] for pair in pairs]
            check(qs==w["q"] and bs==w["b"],"Archived words disagree with literal computation")
            rx=[q^b for q,b in pairs]
            ra=[(q-b)&MASK for q,b in pairs]
            dx=rx[0]^rx[1]^rx[2]^rx[3]
            da=(ra[0]-ra[1]-ra[2]+ra[3])&MASK
            check(rx==w["residual_xor"] and ra==w["residual_add"],"Residual mismatch")
            check(dx==w["difference_xor"] and da==w["difference_add"],"Difference mismatch")
            differences.append(dx);odd|=bool(da&1);witness_count+=1
        check(gf2_rank(differences)==32,"Rank certificate")
        check(odd,"Odd rectangle missing")
    checks["star_edges_verified"]=31
    checks["star_witness_rectangles_verified"]=witness_count
    checks["star_distinct_prefixes_recomputed"]=len(cache)

    def easy_residual(u,v):
        if u==v:return 0
        if 1<=u<=32 and v==u+32:return 1<<(u-1)
        return 1
    rows=[];additive=[]
    for i in range(32):
        values=[easy_residual(0,0),easy_residual(i+1,0),
                easy_residual(0,i+33),easy_residual(i+1,i+33)]
        rows.append(values[0]^values[1]^values[2]^values[3])
        additive.append((values[0]-values[1]-values[2]+values[3])&MASK)
    check(gf2_rank(rows)==32 and (additive[0]&1),"Easy-zero counterexample")
    checks["easy_zero_counterexample_rank"]=32

    unit_cases=read("md5_r32/zeros/INPUT_WITNESSES.json")
    for case in unit_cases:
        y=bytes.fromhex(case["target_hex"])
        def residual(value):
            _,states=independent.trace4(value)
            state=tuple((a-b)&MASK for a,b in zip(struct.unpack("<4I",y),independent.IV))
            words=independent.words4(value)
            for index in range(63,case["cut"]-1,-1):
                state=independent.inverse_step(state,index,words[independent.word_index(index)])
            return (states[case["cut"]][1]-state[1])&MASK
        check(hashlib.md5(case["true_root"].to_bytes(4,"little")).digest()==y,
              "Unit-control source does not hash to target")
        check(residual(case["true_root"])==0,"Root residual")
        mask=(1<<case["k"])-1
        check(case["truncated_prefix"]==(case["true_root"]&mask),"Low prefix")
        low=residual(case["truncated_prefix"])&mask
        check(low==case["residual_low_k_bits"] and low!=0,"Congruence counterexample")
    checks["unit_witnesses_verified"]=len(unit_cases)

    synthetic=load_module("publication_synthetic_checker","md5_r35/audit/synthetic_cert_checks.py")
    synthetic_results=[]
    for path in sorted((EVIDENCE/"md5_r35/engine/receipts").glob("synthetic-certificate-m*.json")):
        synthetic_results.append(synthetic.verify(path))
    check(len(synthetic_results)==3,"Three synthetic certificates expected")
    checks["synthetic_certificates"]=synthetic_results

    texfiles=[ROOT/"manuscript/main.tex"]+sorted((ROOT/"manuscript/sections").glob("*.tex"))
    text="\n".join(p.read_text() for p in texfiles)
    bib=(ROOT/"manuscript/references.bib").read_text()
    keys=set(re.findall(r"@\w+\s*\{\s*([^,\s]+)",bib))
    cited={key.strip() for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}",text)
           for key in group.split(",")}
    check(not(cited-keys),"Missing bibliography keys "+str(cited-keys))
    checks["unique_bibliography_entries"]=len(keys)
    checks["unique_cited_entries"]=len(cited)

    if args.replay_case:
        command=[sys.executable,"-B",str(EVIDENCE/"md5_r35/engine/replay.py"),"dag","k2-opposite"]
        result=subprocess.run(command,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                              timeout=30,check=True)
        replay=json.loads(result.stdout)
        check(replay["status"]=="UNKNOWN_FIXPOINT", "Unexpected preserved-case status")
        check(replay["new_affine_exclusion"] is False and replay["candidate"] is None,
              "Preserved unresolved case changed its logical outcome")
        checks["one_preserved_case_replayed"]={"case":"k2-opposite","mode":"dag",
                   "stdout":result.stdout,"stderr":result.stderr,
                   "meaning":"Same archived target/domain; not a new confirmation sample."}
    else:
        checks["one_preserved_case_replayed"]="not_requested"
    result={"status":"PASS","finite_checks_only":True,"new_general_attack":False,
            "reran_2_to_32_benchmark":False,"elapsed_seconds":time.perf_counter()-started,
            "checks":checks}
    out=ROOT/"reproduction/QUICK_VERIFICATION.json";out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="checks"},indent=2))
    print(json.dumps({k:v for k,v in checks.items() if k!="one_preserved_case_replayed"},indent=2))

if __name__=="__main__":
    main()

