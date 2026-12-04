#!/usr/bin/env python3
"""Rebuild manuscript data, tables and vector figures from preserved receipts.

Run from any directory: python scripts/build_analysis.py [--root PACKAGE_ROOT]
Python >=3.10 and matplotlib >=3.6 are sufficient. No benchmark, C library,
solver, network access, private-source import, or MD5 domain scan is executed.
All timings remain observations from the archived campaigns. The script fails
on disagreements between raw receipts and the corresponding saved summaries.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path

VERSION = "1.0.0"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)


class Evidence:
    def __init__(self, root):
        self.root = root
        self.hashes = {}
        self.claims = []

    def read(self, relative):
        path = self.root / "evidence" / relative
        raw = path.read_bytes()
        self.hashes["evidence/" + relative] = hashlib.sha256(raw).hexdigest()
        return raw.decode("utf-8")

    def json(self, relative):
        return json.loads(self.read(relative))

    def jsonl(self, relative):
        return [json.loads(line) for line in self.read(relative).splitlines() if line.strip()]

    def claim(self, identity, value, sources, transform, unit="count", limits=None):
        self.claims.append({"id": identity, "value": value, "unit": unit,
                            "sources": sources, "transform": transform,
                            "scope_limits": limits or []})


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path, rows):
    require(bool(rows), "Cannot write an empty CSV: " + str(path))
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def reference(relative, selector):
    return {"file": "evidence/" + relative, "selector": selector}


def r30_data(ev, out):
    source = "md5_r30/results/confirmation_raw.jsonl"
    raw = ev.jsonl(source)
    pilot_source = "md5_r30/results/pilot_raw.jsonl"
    pilot = ev.jsonl(pilot_source)
    policy = ev.json("md5_r30/results/frozen_policy.json")
    saved = ev.json("md5_r30/results/confirmation_summary.json")
    environment = ev.json("md5_r30/results/environment.json")
    for relative, digest in policy["source_sha256"].items():
        ev.read("md5_r30/" + relative)
        require(ev.hashes["evidence/md5_r30/" + relative] == digest,
                "R30 frozen source mismatch: " + relative)
    scores = {}
    for cut in (46, 45, 44, 43):
        medians = [statistics.median(r["total_seconds"] for r in pilot
                                    if r["id"] == target and r["cut"] == cut)
                   for target in sorted({r["id"] for r in pilot})]
        scores[cut] = statistics.median(medians)
        require(close(scores[cut], policy["pilot_scores_seconds"][str(cut)]),
                "R30 pilot score mismatch")
    selected = min(scores, key=scores.get)
    require(selected == policy["selected_cut"] == 43, "Unexpected selected cut")
    require(not ({r["target_hex"] for r in pilot} & {r["target_hex"] for r in raw}),
            "R30 pilot and confirmation digests overlap")
    by_key = defaultdict(list)
    for line, row in enumerate(raw, 1):
        require(row["visited"] == row["end"] - row["begin"] == 2**24,
                "R30 confirmation did not traverse the full public interval")
        require(not row["stop_at_first"], "Unexpected early stopping in R30 confirmation")
        require(close(row["total_seconds"], row["prep_seconds"] + row["scan_seconds"]),
                "R30 timing components disagree")
        by_key[(row["id"], row["cut"])].append(row)
        row["source_file"] = "evidence/" + source
        row["source_jsonl_line"] = line
    write_csv(out / "r30_confirmation_runs.csv", raw)
    target_rows, method_rows, ratios = [], [], []
    for index, identity in enumerate(sorted({r["id"] for r in raw}), 1):
        medians = {}
        label = "C" + str(index)
        original = next(r for r in saved if r["id"] == identity)
        for cut in (43, 61, 64):
            values = by_key[(identity, cut)]
            require(len(values) == 5 and {r["repeat"] for r in values} == set(range(5)),
                    "R30 repeat set is incomplete")
            deterministic = ("target_hex", "visited", "stage_survivors", "full_checks", "matches",
                             "first", "checksum", "forward_step_calls", "candidate_backward_word_ops")
            require(len({tuple(r[key] for key in deterministic) for r in values}) == 1,
                    "R30 deterministic repeat counts disagree")
            timings = [r["total_seconds"] for r in values]
            medians[cut] = statistics.median(timings)
            require(close(medians[cut], original["methods"][str(cut)]["median_seconds"]),
                    "R30 archived median differs from raw records")
            for key in ("visited", "stage_survivors", "full_checks", "matches", "first",
                        "forward_step_calls", "candidate_backward_word_ops"):
                require(values[0][key] == original["methods"][str(cut)][key],
                        "R30 archived count differs from raw records: " + key)
            method_rows.append({"target_label": label, "id": identity, "cut": cut,
                                "length_bytes": values[0]["length"], "bits": values[0]["bits"],
                                "repeats": len(values), "median_seconds": medians[cut],
                                "min_seconds": min(timings), "max_seconds": max(timings),
                                "visited_per_repeat": values[0]["visited"],
                                "matches_per_repeat": values[0]["matches"]})
            ev.claim("r30." + label + ".cut" + str(cut) + ".timing_summary",
                     {"median": medians[cut], "minimum": min(timings), "maximum": max(timings), "repeats": len(values)},
                     [reference(source, "id=" + identity + ", cut=" + str(cut))],
                     "Median, minimum and maximum of all five total_seconds values; no observation discarded.",
                     "seconds", ["Within-target repetitions are not new targets.", "Observed range is not a confidence interval."])
        target_row = {"target_label": label, "id": identity, "length_bytes": original["length"],
                      "bits": original["bits"], "target_hex": original["target_hex"],
                      **{"median_cut" + str(c) + "_seconds": medians[c] for c in (43, 61, 64)},
                      "ratio_61_to_43_of_medians": medians[61] / medians[43],
                      "ratio_64_to_43_of_medians": medians[64] / medians[43]}
        target_rows.append(target_row)
        for comparator in (61, 64):
            require(close(target_row["ratio_" + str(comparator) + "_to_43_of_medians"],
                          original["ratio_optimized61_to_selected" if comparator == 61 else "ratio_naive64_to_selected"]),
                    "R30 archived ratio disagrees")
            for repeat in range(5):
                numerator = next(r for r in by_key[(identity, comparator)] if r["repeat"] == repeat)
                denominator = next(r for r in by_key[(identity, 43)] if r["repeat"] == repeat)
                ratio = numerator["total_seconds"] / denominator["total_seconds"]
                ratios.append({"target_label": label, "id": identity, "length_bytes": original["length"],
                               "repeat_block": repeat, "comparator_cut": comparator, "denominator_cut": 43,
                               "ratio": ratio, "numerator_jsonl_line": numerator["source_jsonl_line"],
                               "denominator_jsonl_line": denominator["source_jsonl_line"]})
            ev.claim("r30." + label + ".ratio" + str(comparator), medians[comparator] / medians[43],
                     [reference(source, "id=" + identity + ", cut in {43," + str(comparator) + "}")],
                     "median(total_seconds for comparator) / median(total_seconds for cut43)", "ratio",
                     ["Comparison is within the archived scalar C implementation, not against Hashcat or optimized SIMD/GPU code."])
    write_csv(out / "r30_confirmation_methods.csv", method_rows)
    write_csv(out / "r30_confirmation_targets.csv", target_rows)
    write_csv(out / "r30_confirmation_repeat_ratios.csv", ratios)
    rs = [r["ratio_61_to_43_of_medians"] for r in target_rows]
    global_stats = {"pilot_targets": len({r["id"] for r in pilot}), "pilot_runs": len(pilot),
                    "confirmation_targets": len(target_rows), "confirmation_runs": len(raw),
                    "confirmation_repeats_per_method_and_target": 5, "domain_per_confirmation_run": 2**24,
                    "selected_cut": selected, "ratio61_min": min(rs), "ratio61_max": max(rs),
                    "ratio61_median_across_targets": statistics.median(rs),
                    "all_selected_time_ranges_below_cut61_ranges": all(
                        max(r["total_seconds"] for r in by_key[(t["id"], 43)]) <
                        min(r["total_seconds"] for r in by_key[(t["id"], 61)]) for t in target_rows)}
    ev.claim("r30.confirmation_design_and_range", global_stats,
             [reference(source, "all records"), reference(pilot_source, "all records")],
             "Count distinct target identifiers separately from runs; compute the range and median across six per-target ratios of medians.",
             "mixed", ["No confidence interval or population-level estimate is inferred from the six targets."])

    full_source = "md5_r30/results/full32_results.json"
    full = ev.json(full_source)
    full_saved = ev.json("md5_r30/results/full32_summary.json")
    full_rows, shards = [], []
    for result in full:
        parts = sorted(result["parts"], key=lambda r: r["begin"])
        require(parts[0]["begin"] == 0 and parts[-1]["end"] == 2**32, "R30 full32 bounds wrong")
        require(all(a["end"] == b["begin"] for a, b in zip(parts, parts[1:])), "R30 shard gap or overlap")
        for key in ("visited", "stage_survivors", "full_checks", "matches", "forward_step_calls",
                    "target_suffix_reverse_steps", "candidate_backward_word_ops"):
            require(sum(p[key] for p in parts) == result[key], "R30 full32 total mismatch: " + key)
        require(close(sum(p["total_seconds"] for p in parts), result["sum_worker_total_seconds"]),
                "R30 full32 summed worker elapsed times disagree")
        row = {k: v for k, v in result.items() if k not in ("parts", "cpus", "preimages")}
        row["cpus"] = ",".join(map(str, result["cpus"]))
        row["preimages"] = ",".join(map(str, result["preimages"]))
        full_rows.append(row)
        for part_number, part in enumerate(parts):
            shards.append({"method_cut": result["cut"], "shard": part_number, **part})
        ev.claim("r30.full32.cut" + str(result["cut"]), row,
                 [reference(full_source, "cut=" + str(result["cut"]) + "; parts[]")],
                 "Check contiguous coverage and sum every count over 16 shards. Wall time is a recorded top-level observation; sum_worker_total_seconds is the sum of shard elapsed times.",
                 "mixed", ["One target, one run per method, fixed order 43 then 61.", "Worker elapsed-time sums are not measured CPU time."])
    ratio = next(r for r in full_rows if r["cut"] == 61)["wall_seconds_including_process_pool"] / next(r for r in full_rows if r["cut"] == 43)["wall_seconds_including_process_pool"]
    require(close(ratio, full_saved["single_run_ratio_61_to_selected"]), "R30 full32 ratio mismatch")
    write_csv(out / "r30_full32_methods.csv", full_rows)
    write_csv(out / "r30_full32_shards.csv", shards)
    ev.claim("r30.full32.single_run_ratio", ratio, [reference(full_source, "cut in {43,61}")],
             "Recorded wall_seconds_including_process_pool for cut61 divided by cut43.", "ratio",
             ["Coverage validation and descriptive timing only; not repeated performance evidence."])
    return {"targets": target_rows, "methods": method_rows, "repeat_ratios": ratios,
            "full32": full_rows, "full32_ratio": ratio, "summary": global_stats, "environment": environment}


def r33_data(ev, out):
    saved = ev.json("md5_r33/results/SUMMARY_R33.json")
    protocol = ev.json("md5_r33/engine/PROTOCOL.json")
    rows = []
    for case in ("pilot-1", "pilot-2", "affine-1", "affine-2"):
        source = "md5_r33/engine/receipts/" + case + ".json"
        r = ev.json(source)
        c = r["charged_counters"]
        committed = r["simplified"]["variables"] - c["current_active_variables"]
        saved_entries = c.get("witness_affine_rows_replaced", 0) - 2 * c.get("witness_affine_tables", 0)
        row = {"case": case, "target_number": int(case[-1]), "target_hex": r["target"],
               "mode": "table" if case.startswith("pilot") else "affine_witness",
               "process_seconds": r["wall_seconds_including_subprocess"], "inner_seconds": r["elapsed_seconds"],
               "peak_rss_mib": r["peak_rss_kib"] / 1024, "committed_pivots": committed,
               "completed_projection_operations": c["buckets_completed"], "status": r["status"],
               "outcome": r["outcome"], "fixed_input_bits": r["simplified"]["fixed_input_bits"],
               "fixed_network_bits": r["simplified"]["fixed_network_bits_excluding_constant_nodes"],
               "suffix_word_bits_already_known": r["r30_suffix_comparison"]["known_word_bits"],
               "join_rows_emitted": c["join_emitted_rows"], "joins_completed": c["joins_completed"],
               "peak_table_rows": c["peak_table_rows"], "peak_accounted_entries": c["peak_resident_entries"],
               "trace_accounted_entries": c["current_reconstruction_rows"],
               "trace_uncompressed_equivalent_at_same_prefix": c["current_reconstruction_rows"] + saved_entries,
               "trace_entries_saved_at_same_prefix": saved_entries,
               "affine_witnesses_committed": c.get("witness_affine_tables", 0),
               "witness_rows_replaced": c.get("witness_affine_rows_replaced", 0),
               "charged_work_units": c["operations"], "preimages_found": int(r["reconstructed_message"] is not None)}
        archived = next(x for x in saved["cases"] if x["case"] == case)
        require(committed == archived["committed_pivots"], "R33 committed pivot mismatch")
        require(saved_entries == archived["witness_entries_saved_at_same_committed_prefix"], "R33 compression mismatch")
        require(close(row["process_seconds"], archived["elapsed_seconds_including_process"]), "R33 process time mismatch")
        rows.append(row)
        ev.claim("r33." + case, row, [reference(source, "whole receipt")],
                 "Committed pivots = simplified.variables - charged_counters.current_active_variables. RSS MiB = peak_rss_kib/1024. Entries saved = witness_affine_rows_replaced - 2*witness_affine_tables. Uncompressed equivalent = current_reconstruction_rows + entries saved. Other fields are direct receipt fields.",
                 "mixed", ["Each configuration was run once.", "Affine and baseline variants stop at different contraction prefixes.", "Work units and accounted entries are neither CPU instructions nor exact allocated bytes."])
    write_csv(out / "r33_runs.csv", rows)
    ev.claim("r33.protocol_limits", protocol["pilot"]["limits"],
             [reference("md5_r33/engine/PROTOCOL.json", "pilot.limits")], "Direct transcription.", "mixed")
    ev.claim("r33.initial_graph", {k: ev.json("md5_r33/engine/receipts/pilot-1.json")["original"][k]
                                  for k in ("factors", "variables", "input_bits")},
             [reference("md5_r33/engine/receipts/pilot-1.json", "original")], "Direct transcription.")
    return {"runs": rows, "protocol": protocol}


def union_size(intervals):
    merged = []
    for begin, end in sorted(intervals):
        if merged and begin <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([begin, end])
    return sum(end - begin for begin, end in merged)


def r35_data(ev, out):
    case_source = "md5_r35/engine/receipts/PILOT_CASES.json"
    cases = ev.json(case_source)["cases"]
    protocol = ev.json("md5_r35/engine/PROTOCOL.json")
    adaptation = ev.json("md5_r35/engine/ADAPTATION_PROTOCOL.json")
    archived = ev.json("md5_r35/results/SUMMARY_R35.json")
    audit_report = ev.json("md5_r35/audit/CROSS_REVIEW.json")
    rows, reference_runs, reference_summary = [], [], []
    for case in cases:
        identity = case["case"]
        audit_source = "md5_r35/engine/receipts/" + identity + "-audit.json"
        audit = ev.json(audit_source)
        group_size = 2 ** case["free_low_bits"]
        require(audit["native_full64_audit"]["visited"] == group_size, "R35 coverage mismatch")
        for baseline in audit["baselines"]:
            times = [r["total_seconds"] for r in baseline["runs"]]
            require(len(times) == 3, "Unexpected R35 reference repetition count")
            median = statistics.median(times)
            require(close(median, baseline["median_seconds"]), "R35 reference median mismatch")
            summary = {"case": identity, "free_low_bits": case["free_low_bits"], "cube_size": group_size,
                       "cut": baseline["cut"], "repeats": len(times), "median_seconds": median,
                       "min_seconds": min(times), "max_seconds": max(times),
                       "visited_per_repeat": baseline["runs"][0]["visited"],
                       "matches_per_repeat": baseline["runs"][0]["matches"]}
            reference_summary.append(summary)
            for repeat, run in enumerate(baseline["runs"]):
                require(run["begin"] == case["begin"] and run["end"] == case["begin"] + group_size,
                        "R35 baseline interval differs from filter interval")
                require(run["target_hex"] == case["target"], "R35 baseline target differs")
                reference_runs.append({"case": identity, "repeat_index": repeat, **run})
            ev.claim("r35." + identity + ".reference" + str(baseline["cut"]), summary,
                     [reference(audit_source, "baselines[cut=" + str(baseline["cut"]) + "].runs")],
                     "Median/minimum/maximum of the three total_seconds; no minimum-run selection. Counts are checked against the same public interval.",
                     "mixed", ["The reference stops at the first witness; an empty interval is traversed completely.", "Resident C library; compilation and loading are outside these timing observations."])
        for mode, prefix in (("scalar", ""), ("dag", "dag-")):
            source = "md5_r35/engine/receipts/" + prefix + identity + ".json"
            r = ev.json(source)
            a, s = r["affine"], r["affine"]["stats"]
            require(r["target"] == case["target"] and r["begin"] == case["begin"], "R35 filter domain mismatch")
            require(sum(v for k, v in s.items() if k.startswith("work_") and k != "work_units") == s["work_units"],
                    "R35 work-component sum differs from total")
            row = {"case": identity, "mode": mode, "target_hex": r["target"],
                   "free_low_bits": case["free_low_bits"], "cube_size": group_size,
                   "membership": "contains" if identity.endswith("contains") else "opposite",
                   "audit_matches": audit["native_full64_audit"]["matches"],
                   "process_seconds": r["elapsed_process_seconds"], "inner_seconds": r["elapsed_inner_seconds"],
                   "affine_seconds": a["elapsed_seconds"], "peak_rss_mib": r["peak_rss_kib"] / 1024,
                   "status": r["status"], "stop_reason": a["reason"],
                   "passes_started": s["passes_started"], "passes_completed": s.get("passes_completed", 0),
                   "affine_work_units": s["work_units"],
                   "work_normal_forms": s.get("work_normal_form", 0) + s.get("work_normal_form_dag", 0) + s.get("work_normal_form_cache_write", 0),
                   "work_gaussian_xor": s["work_gaussian_xor"],
                   "support_rows_deleted": s.get("support_rows_deleted"),
                   "initial_affine_rank": s["initial_affine_rank"], "final_affine_rank": a["rank"],
                   "new_independent_equations": a["rank"] - s["initial_affine_rank"],
                   "basis_words": s["basis_storage_words"],
                   "peak_normal_form_cache_words": s.get("peak_normal_form_cache_words", 0),
                   "new_affine_exclusion": r["new_affine_exclusion"],
                   "candidate_found": r["candidate"] is not None,
                   "compact_md5_exclusion_certificate": r["compact_md5_exclusion_certificate"]}
            old = next(x for x in archived["pilot" if mode == "scalar" else "adaptation"] if x["case"] == identity)
            require(close(row["process_seconds"], old["filter_process_seconds"]) and row["status"] == old["status"],
                    "R35 summary and receipt disagree")
            rows.append(row)
            ev.claim("r35." + identity + "." + mode, row, [reference(source, "whole receipt"), reference(audit_source, "native_full64_audit")],
                     "Times, outcomes and counters copied from the individual receipt. RSS MiB = KiB/1024. Missing passes_completed means no completed pass. Normal-form work is work_normal_form (scalar), or work_normal_form_dag + work_normal_form_cache_write (DAG). New equations = final rank - initial rank.",
                     "mixed", ["One observation per filter configuration; same six cases reused by adaptation.", "Work counters are algorithm-specific budget accounting, not comparable CPU instruction counts.", "No MD5 group was excluded."])
    write_csv(out / "r35_filter_runs.csv", rows)
    write_csv(out / "r35_reference_runs.csv", reference_runs)
    write_csv(out / "r35_reference_summary.csv", reference_summary)
    case_stats = {"fresh_targets": len({c["target"] for c in cases}), "public_cubes": len(cases),
                  "filter_configurations": len(rows), "sum_cube_sizes": sum(2**c["free_low_bits"] for c in cases),
                  "unique_messages_in_union": union_size((c["begin"], c["begin"] + 2**c["free_low_bits"]) for c in cases),
                  "scalar_fixed_points": sum(r["status"] == "UNKNOWN_FIXPOINT" for r in rows if r["mode"] == "scalar"),
                  "dag_fixed_points": sum(r["status"] == "UNKNOWN_FIXPOINT" for r in rows if r["mode"] == "dag"),
                  "group_exclusions": sum(bool(r["new_affine_exclusion"]) for r in rows),
                  "proposed_method_preimages": sum(bool(r["candidate_found"]) for r in rows)}
    require(case_stats["unique_messages_in_union"] == audit_report["counts"]["unique_messages"], "R35 union count mismatch")
    ev.claim("r35.design_and_outcomes", case_stats, [reference(case_source, "cases[]"),
             reference("md5_r35/results/SUMMARY_R35.json", "pilot[] and adaptation[]")],
             "Count distinct digests and configurations separately. Sum interval lengths, and merge overlapping public intervals before counting distinct messages. Count outcomes from individual receipts.",
             "count", ["Six cubes are not six independent targets; the three widths are nested within each membership class."])
    ev.claim("r35.protocol_limits", protocol["limits"], [reference("md5_r35/engine/PROTOCOL.json", "limits")], "Direct transcription.", "mixed")
    synthetic_source = "md5_r35/engine/receipts/SYNTHETIC_CONTROLS.json"
    synthetic = ev.json(synthetic_source)
    synthetic_rows = [{"m": r["m"], "excluded_inputs": r["excluded_inputs"],
                       "log2_excluded_inputs": r["excluded_inputs"].bit_length() - 1,
                       "exclusion_status": r["excluded"]["status"],
                       "construction_seconds_excluding_serialization_and_replay": r["excluded"]["elapsed_seconds"]} for r in synthetic]
    write_csv(out / "r35_synthetic_controls.csv", synthetic_rows)
    ev.claim("r35.synthetic_family", synthetic_rows, [reference(synthetic_source, "all entries")],
             "Copy group sizes and construction-only timing. Convert exact powers of two with bit_length()-1.", "mixed",
             ["Synthetic circuits only; not MD5 targets.", "These construction timings omit serialization and verifier replay.", "Stored hexadecimal-mask certificate size is not claimed to be linear in m."])
    ev.claim("r35.recorded_audit_counts", audit_report["counts"], [reference("md5_r35/audit/CROSS_REVIEW.json", "counts")],
             "Direct transcription of preserved audit report; the analysis builder does not rerun the exhaustive audits.", "count",
             ["Internal agent audit, not an external human review or a new independent replication.", "Finite tests do not prove universal implementation correctness."])
    return {"runs": rows, "references": reference_summary, "summary": case_stats, "protocol": protocol,
            "adaptation": adaptation, "synthetic": synthetic_rows, "audit_counts": audit_report["counts"]}


def tex_small_seconds(value):
    if value >= 0.001:
        return f"{value:.5f}"
    exponent = math.floor(math.log10(value))
    return rf"${value / 10**exponent:.3f}\times10^{{{exponent}}}$"


def tables(root, r30, r33, r35):
    out = root / "manuscript" / "generated"
    rows = [rf"{r['target_label']} & {r['length_bytes']} & {r['median_cut43_seconds']:.3f} & {r['median_cut61_seconds']:.3f} & {r['median_cut64_seconds']:.3f} & {r['ratio_61_to_43_of_medians']:.3f} \\" for r in r30["targets"]]
    (out / "r30_confirmation_table.tex").write_text(r"""% Generated by scripts/build_analysis.py; do not edit by hand.
\begin{table}[t]
\caption{R30 confirmation: median elapsed seconds across five full scans per target and method. Each scan visits $2^{24}$ inputs. The final column is the ratio of medians $t_{61}/t_{43}$.}
\label{tab:r30-confirmation}
\centering\footnotesize
\setlength{\tabcolsep}{4pt}
\begin{tabular}{lrrrrr}
\toprule
Target & Bytes & Cut 43 & Cut 61 & Cut 64 & Ratio\\
\midrule
""" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n\\end{table}\n", encoding="utf-8")
    rows = [rf"{r['case']} & {r['process_seconds']:.3f} & {r['peak_rss_mib']:.2f} & {r['committed_pivots']:,} & {'size' if r['status']=='STOP_SIZE' else 'work'} \\" for r in r33["runs"]]
    (out / "r33_table.tex").write_text(r"""% Generated by scripts/build_analysis.py; do not edit by hand.
\begin{table}[t]
\caption{R33: one run per configuration on two targets. Times include child-process startup. All outcomes are UNKNOWN; affine runs reuse the pilot targets. Pivots count installed projections.}
\label{tab:r33}
\centering\footnotesize
\setlength{\tabcolsep}{3.8pt}
\begin{tabular}{lrrrr}
\toprule
Run & Time (s) & RSS (MiB) & Pivots & Limit\\
\midrule
""" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n\\end{table}\n", encoding="utf-8")
    rows = []
    for initial in [r for r in r35["runs"] if r["mode"] == "scalar"]:
        case = initial["case"]
        dag = next(r for r in r35["runs"] if r["case"] == case and r["mode"] == "dag")
        refs = {r["cut"]: r for r in r35["references"] if r["case"] == case}
        outcome = "UNKNOWN (fixed point)" if dag["status"] == "UNKNOWN_FIXPOINT" else "UNKNOWN (pass limit)"
        rows.append(rf"{case} & {initial['process_seconds']:.3f} & {dag['process_seconds']:.3f} & {tex_small_seconds(refs[43]['median_seconds'])} & {tex_small_seconds(refs[61]['median_seconds'])} & {dag['passes_completed']} & {outcome} \\")
    (out / "r35_table.tex").write_text(r"""% Generated by scripts/build_analysis.py; do not edit by hand.
\begin{table*}[t]
\caption{R35: all six cubes share one digest. The parameter $k$ gives the number of free low bits. ``Contains'' includes the source witness; ``opposite'' flips fixed bit 31 and is empty according to exhaustive audits. Filter times include construction, preprocessing, closure and process startup (one run each); C times are medians of three resident-library calls. The C references stop at the first witness, or exhaust an empty cube. All initial filters stop on their work budget.}
\label{tab:r35}
\centering\footnotesize
\setlength{\tabcolsep}{5pt}
\begin{tabular}{lrrrrrl}
\toprule
Cube & Initial (s) & DAG (s) & C cut 43 (s) & C cut 61 (s) & DAG passes & DAG outcome\\
\midrule
""" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n\\end{table*}\n", encoding="utf-8")


def figures(root, r30, r35):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    matplotlib.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                                "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7,
                                "xtick.labelsize": 7, "ytick.labelsize": 7,
                                "pdf.fonttype": 42, "ps.fonttype": 42, "axes.spines.top": False,
                                "axes.spines.right": False, "figure.dpi": 150})
    out = root / "manuscript" / "figures"
    metadata = {"Creator": "build_analysis.py " + VERSION, "CreationDate": None, "ModDate": None}
    fig, ax = plt.subplots(figsize=(3.45, 2.8), layout="constrained")
    for y, row in enumerate(r30["targets"]):
        points = [r["ratio"] for r in r30["repeat_ratios"] if r["id"] == row["id"] and r["comparator_cut"] == 61]
        ax.plot([min(points), max(points)], [y, y], color="0.55", lw=1)
        ax.scatter(points, [y + (i - 2) * 0.045 for i in range(5)], marker="o", s=18,
                   facecolor="white", edgecolor="0.4", linewidth=0.65, zorder=3)
        ax.scatter(row["ratio_61_to_43_of_medians"], y, marker="D", s=24, color="black", zorder=4)
    ax.set_yticks(range(6), [f"{r['target_label']} ({r['length_bytes']} bytes)" for r in r30["targets"]])
    ax.invert_yaxis()
    ax.set_xlabel("Elapsed-time ratio: cut 61 / cut 43")
    ax.grid(axis="x", color="0.88", lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(handles=[Line2D([], [], marker="D", color="black", linestyle="none", markersize=4,
                              label="Ratio of five-run medians"),
                       Line2D([], [], marker="o", markerfacecolor="white", color="0.4", linestyle="none", markersize=4,
                              label="Same-block repetition ratios")], loc="lower right", frameon=False)
    ax.set_ylim(6.15, -0.5)
    fig.savefig(out / "r30_confirmation_ratios.pdf", metadata=metadata)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(7.05, 2.9), sharey=True, layout="constrained")
    styles = {"scalar": dict(color="0.25", marker="s", linestyle="--", markerfacecolor="white"),
              "dag": dict(color="black", marker="D", linestyle="-"),
              43: dict(color="0.35", marker="o", linestyle=":"),
              61: dict(color="black", marker="^", linestyle="--", markerfacecolor="white")}
    for ax, membership in zip(axes, ("contains", "opposite")):
        for mode, label in (("scalar", "Initial filter: UNKNOWN"), ("dag", "DAG filter: UNKNOWN")):
            rr = [r for r in r35["runs"] if r["membership"] == membership and r["mode"] == mode]
            ax.plot([r["free_low_bits"] for r in rr], [r["process_seconds"] for r in rr], label=label,
                    linewidth=1.0, markersize=4, **styles[mode])
        for cut in (43, 61):
            rr = [r for r in r35["references"] if r["case"].endswith(membership) and r["cut"] == cut]
            ax.plot([r["free_low_bits"] for r in rr], [r["median_seconds"] for r in rr], label=f"C cut {cut}: completed",
                    linewidth=1, markersize=4, **styles[cut])
        ax.set_yscale("log")
        ax.set_xticks([2, 8, 20], [r"$2^2$", r"$2^8$", r"$2^{20}$"])
        ax.set_xlabel("Public cube size (inputs)")
        ax.set_title("Contains witness: C stops early" if membership == "contains" else "Empty opposite cube: C exhausts")
        ax.grid(axis="y", which="major", color="0.87", lw=0.6)
        ax.set_axisbelow(True)
        ax.set_ylim(1e-6, 5)
    axes[0].set_ylabel("Recorded elapsed time (s, logarithmic)")
    axes[1].legend(loc="lower right", frameon=False, handlelength=2.5)
    fig.savefig(out / "r35_cost_by_domain.pdf", metadata=metadata)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.05, 2.75), layout="constrained")
    initial_rows = [r for r in r35["runs"] if r["mode"] == "scalar"]
    for group, initial in enumerate(initial_rows):
        dag = next(r for r in r35["runs"] if r["case"] == initial["case"] and r["mode"] == "dag")
        for delta, row in ((-0.19, initial), (0.19, dag)):
            normal = row["work_normal_forms"] / 1e6
            gauss = row["work_gaussian_xor"] / 1e6
            other = row["affine_work_units"] / 1e6 - normal - gauss
            x = group + delta
            ax.bar(x, normal, width=0.33, color="0.3", edgecolor="black", linewidth=0.4)
            ax.bar(x, gauss, bottom=normal, width=0.33, color="0.7", edgecolor="black", linewidth=0.4, hatch="///")
            ax.bar(x, other, bottom=normal+gauss, width=0.33, color="white", edgecolor="black", linewidth=0.4, hatch="...")
            flag = "F" if row["status"] == "UNKNOWN_FIXPOINT" else "B"
            ax.text(x, row["affine_work_units"] / 1e6 + 1.8, f"{flag}/{row['passes_completed']}", ha="center", va="bottom", fontsize=7)
    ax.axhline(80, color="0.25", lw=0.6, linestyle=":", zorder=0)
    ax.set_xticks(range(6), [f"{r['free_low_bits']}" + ("+" if r["membership"] == "contains" else "−") for r in initial_rows])
    ax.set_xlabel("Free bits and membership (+ contains, − opposite); initial / DAG in each pair")
    ax.set_ylabel("Charged affine work (millions)")
    ax.set_ylim(0, 99)
    ax.legend(handles=[Patch(facecolor="0.3", edgecolor="black", label="Normal forms (including DAG cache writes)"),
                       Patch(facecolor="0.7", edgecolor="black", hatch="///", label="Gaussian XORs"),
                       Patch(facecolor="white", edgecolor="black", hatch="...", label="Other charged work")],
              loc="upper center", bbox_to_anchor=(0.5, 1.10), ncol=3, frameon=False,
              columnspacing=1.1, handlelength=1.5, fontsize=6.6)
    fig.savefig(out / "r35_work_diagnostic.pdf", metadata=metadata)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    for relative in ("data", "manuscript/generated", "manuscript/figures"):
        (root / relative).mkdir(parents=True, exist_ok=True)
    ev, out = Evidence(root), root / "data"
    r30 = r30_data(ev, out)
    r33 = r33_data(ev, out)
    r35 = r35_data(ev, out)
    tables(root, r30, r33, r35)
    figures(root, r30, r35)
    empty = next(r for r in r35["runs"] if r["case"] == "k20-opposite" and r["mode"] == "dag")
    empty_reference = next(r for r in r35["references"] if r["case"] == "k20-opposite" and r["cut"] == 43)
    overhead = empty["process_seconds"] / empty_reference["median_seconds"]
    ev.claim("r35.k20_opposite_observed_filter_cost_multiple", overhead,
             [reference("md5_r35/engine/receipts/dag-k20-opposite.json", "elapsed_process_seconds"),
              reference("md5_r35/engine/receipts/k20-opposite-audit.json", "baselines[cut=43].runs[].total_seconds")],
             "DAG process elapsed time / median of three C cut43 total_seconds; filter did not solve the instance.", "ratio",
             ["Different timing boundaries (cold Python process versus resident C library).", "This is an overhead description, not a solver-speedup estimate."])
    summary = {"analysis_version": VERSION, "benchmark_rerun": False, "r30": r30["summary"],
               "r30_full32_ratio": r30["full32_ratio"], "r30_recorded_environment": r30["environment"],
               "r33": {"fresh_targets": len({r["target_hex"] for r in r33["runs"]}), "configurations": len(r33["runs"]),
                       "preimages_found": sum(r["preimages_found"] for r in r33["runs"])},
               "r35": r35["summary"], "r35_empty_2pow20_filter_cost_multiple": overhead,
               "known_metadata_caveat": "R35 adaptation inherits frozen_before_target_generation=true from the initial protocol; same_six_cases=true and independent_confirmation=false govern its interpretation. No fresh-target adaptation confirmation is claimed.",
               "hardware_limits": "Original R30 receipt records OS, compiler and affinity but no CPU model, frequency control or host isolation. Current-host properties are not retroactively substituted."}
    write_json(out / "ANALYSIS_SUMMARY.json", summary)
    write_json(out / "CLAIM_EVIDENCE.json", {"schema_version": VERSION, "artifact_root": ".", "benchmark_rerun": False,
               "source_sha256": ev.hashes, "claims": ev.claims,
               "figure_transforms": {
                   "r30_confirmation_ratios.pdf": "r30_confirmation_repeat_ratios.csv where comparator_cut=61: five same-block ratios and their min-max segment per target. Diamond = ratio_61_to_43_of_medians from r30_confirmation_targets.csv. No confidence interval.",
                   "r35_cost_by_domain.pdf": "r35_filter_runs.csv process_seconds, one observation per configuration; r35_reference_summary.csv median_seconds separately for cut43 and cut61. Logarithmic vertical axis. Filter outcomes are UNKNOWN.",
                   "r35_work_diagnostic.pdf": "r35_filter_runs.csv: stacked work_normal_forms, work_gaussian_xor and affine_work_units minus both; divide by 1e6. Labels show stop class and passes_completed. Workloads differ and counts are not CPU instructions."},
               "table_transforms": {
                   "r30_confirmation_table.tex": "r30_confirmation_targets.csv; seconds and ratio rounded to three decimals.",
                   "r33_table.tex": "r33_runs.csv; process seconds rounded to three decimals; RSS MiB to two; committed pivots as integer.",
                   "r35_table.tex": "r35_filter_runs.csv and r35_reference_summary.csv joined by case; filter times rounded to three decimals; C times shown to four significant digits below 0.001 seconds, otherwise five decimal places."},
               "display_rounding": "Only presentation values are rounded. CSV and JSON retain Python-parsed binary64 precision. Count data remain integers.",
               "interpretation": summary["known_metadata_caveat"]})
    print(json.dumps({"analysis_version": VERSION, "source_files": len(ev.hashes), "claim_records": len(ev.claims),
                      "r30_ratio61_range": [r30["summary"]["ratio61_min"], r30["summary"]["ratio61_max"]],
                      "r35_fresh_targets": r35["summary"]["fresh_targets"], "r35_group_exclusions": r35["summary"]["group_exclusions"],
                      "figures": 3, "benchmark_rerun": False}, indent=2))


if __name__ == "__main__":
    main()
