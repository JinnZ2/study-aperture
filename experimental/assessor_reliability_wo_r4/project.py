"""CC0. WO-R4 projection helper (P3). PROPOSED. Run by run_wo_r4.py with cwd = a throwaway tree
holding the unchanged pilot (28db96f) and the /2 validator files. Imports the pilot's own harness and
comparison modules; edits nothing.

    python3 project.py P1_DEMO_DIR FREEZE_DIR_V2 OUT_JSON

P3h: the projected record through the pilot's unchanged validate_output (frozen /2 method).
P3v: the pilot's transport errors except the literal line "assessment.schema is not study-aperture/1",
     plus /2 check() and incompleteness() on the projected record (PREDECLARED.md, item 2).
Downstream: the pilot's compare_repeats / compare_perturbation on P3v capture copies, with the demo's
selection; the selection is first checked to reproduce P1's own analysis readings.
"""
import copy
import json
import sys
from pathlib import Path

# The pilot modules are imported only when run as a script inside the throwaway tree (cwd = tree), so
# run_wo_r4.py can import readings_from on a checkout without the pilot (main). Dated note 2026-12-03.
harness = compare_perturbation = compare_repeats = None

SCHEMA_LINE = "assessment.schema is not study-aperture/1"


def readings_from(repeats, reports):
    agreement = {"eligible_pair_count": repeats["eligible_pair_count"], "pair_denominator": repeats["pair_denominator"],
                 "fields": {f: {k: d.get(k) for k in (
                     "counts", "exact_agreement_count", "exact_disagreement_count", "material_disagreement_count",
                     "observation_denominator", "eligible_observation_denominator",
                     "present_observation_denominator", "missing_observations", "null_observations",
                     "excluded_observations")} for f, d in sorted(repeats["fields"].items())}}
    perturbation = {}
    for kind, r in sorted(reports.items()):
        perturbation[kind] = {
            "eligible": r["eligible"], "reasons": r["reasons"],
            "field_rule_counts": {f: d["counts"] for f, d in sorted(r["fields"].items())},
            "change_counts": r["change_counts"],
            "changed_fields": sorted(c["field"] for c in r["changed_fields"]),
            "unplanned_change_fields": sorted(c["field"] for c in r["unplanned_changes"])}
    return {"agreement": agreement, "perturbation_sensitivity": perturbation}


def downstream(caps, cases):
    def run(case, suffix):
        return caps["synthetic-" + case["case_id"] + "-" + case["variant_id"] + "-" + suffix]
    rep_case = next(c for c in cases if c["family"] == "repeated_assessment" and c["variant_id"] == "base")
    rep = compare_repeats([run(rep_case, "copy-1"), run(rep_case, "copy-2"), run(rep_case, "copy-3")],
                          rep_case["comparison_spec"]["fields"], rep_case["comparison_spec"]["material_fields"])
    by = {(c["case_id"], c["variant_id"]): c for c in cases}
    reports, inputs = {}, {}
    for case in cases:
        spec = case.get("perturbation")
        if not spec:
            continue
        base_case = by[(spec["base_case_id"], spec["base_variant_id"])]
        reports[spec["kind"]] = compare_perturbation(run(base_case, "copy-1"), run(case, "copy-1"), spec)
        inputs[spec["kind"]] = ["synthetic-" + base_case["case_id"] + "-" + base_case["variant_id"] + "-copy-1",
                                "synthetic-" + case["case_id"] + "-" + case["variant_id"] + "-copy-1"]
    inputs["repeats"] = ["synthetic-" + rep_case["case_id"] + "-base-" + s for s in ("copy-1", "copy-2", "copy-3")]
    return readings_from(rep, reports), inputs


def main():
    p1, freeze, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    v2 = harness._frozen_validator(freeze)
    index = json.loads((p1 / "index.json").read_text())
    cases = json.loads((p1 / "battery/cases.json").read_text())["cases"]
    originals, projected, rows = {}, {}, []
    for item in index["captures"]:
        path = p1 / item["path"]
        cap = harness.read_capture(path)
        originals[cap["run_id"]] = cap
        parsed = copy.deepcopy(cap["parsed"])
        record = parsed["assessment"]
        proj, log = v2.migrate(record)
        parsed["assessment"] = proj
        h = harness.validate_output(copy.deepcopy(parsed), freeze, path.parent)
        errors = [e for e in h["invariant_violations"] if e != SCHEMA_LINE]
        incompleteness = []
        try:
            errors += v2.check(copy.deepcopy(proj), str(path.parent))
            incompleteness = v2.incompleteness(copy.deepcopy(proj), str(path.parent))
        except (KeyError, TypeError, ValueError, AttributeError) as exc:
            errors.append("frozen validator could not process record: " + str(exc))
        vv = {"schema_valid": not errors and not h["missing_fields"], "invariant_violations": errors,
              "missing_fields": list(h["missing_fields"]), "incompleteness": incompleteness,
              "scope": h.get("scope"), "state_transition_check": h.get("state_transition_check")}
        cap2 = copy.deepcopy(cap)
        cap2["parsed"], cap2["validation"] = parsed, vv
        projected[cap["run_id"]] = cap2
        rows.append({"run_id": cap["run_id"], "migrate_log": log,
                     "projected_record_keys": sorted(proj), "projected_claims": proj.get("claims"),
                     "projected_sources": proj.get("sources"),
                     "P3h": {k: h[k] for k in ("schema_valid", "invariant_violations", "missing_fields", "incompleteness")},
                     "P3v": {k: vv[k] for k in ("schema_valid", "invariant_violations", "missing_fields", "incompleteness")},
                     "flags_v2": v2.flags(copy.deepcopy(proj))})
    p1_recomputed, inputs = downstream(originals, cases)
    p3v, _ = downstream(projected, cases)
    result = {"rows": rows, "inputs": inputs, "P1_recomputed_readings": p1_recomputed, "P3v_readings": p3v}
    out.write_text(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    sys.path.insert(0, ".")
    from experimental.assessor_reliability import harness  # noqa: E402,F811
    from experimental.assessor_reliability.comparison import compare_perturbation, compare_repeats  # noqa: E402,F811
    main()
