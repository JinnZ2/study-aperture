"""CC0. One-factor-at-a-time arms for the assessor-reliability schema drift (SA-SD-GPT-04). PROPOSED.

Runs the arms predeclared in NULL.md. Each arm runs in its own throwaway git repository: the
pilot tree at PILOT_REV, the pilot CORE_FILES from the arm's validator revision, and two
in-tree edits, both recorded here:
  1. battery.constructed_response ends by passing the /1 record through _factor_transform(),
     which sets the schema identifier (F2), adds sources + rests_on (F3) and migrations (F5)
     exactly as migrate() at TRANSFORM_REV builds them. Depths stay UNDECLARED (F4).
  2. harness.validate_output's schema line accepts the arm's transport schema (F6).
F7 (perturbation-spec revision) is a layer over the finished reports: p1 applies #43's
apply_derived_rule (derived-fields/3, DERIVED_REV). The pilot directory on this branch is never
modified. Offline, stdlib only. Needs this repository's git history for the pinned revisions.

    python3 experimental/assessor_reliability_factors/run_factors.py --out <fresh dir>

Reading extraction (per_claim, readings, run_tests, diff) is copied from
experimental/assessor_reliability_drift/run_arms.py (drift branch 68805b7), so the readings are
the same ones the frozen arms used.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ENV = dict(os.environ, PYTHONHASHSEED="0")
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
PILOT_REV = "28db96f764f68d6ea0db0d575f74fd3a3c8e9735"
V1_REV = "40d757d"
V2_REV = "e7b0bb5b9b8956e629427cebe69f49e28b8bcd19"
TRANSFORM_REV = V2_REV      # migrate() is always taken from here, whatever the validator
DERIVED_REV = "ed9f65fdfa6fe00821265ebd8257f2bd6dde060b"   # #43, derived-fields/3
FROZEN_REV = "52b9af6"      # drift arms A/B/C results
CORE_FILES = ["assess.py", "TEMPLATE.json", "AI_ENTRY_PROMPT.md", "CLAUDE.md"] + [
    "cards/" + n for n in ("00_ROUTING.md", "01_CLAIMS.md", "02_PREMISES.md", "03_INDEPENDENCE.md",
                           "04_EXPLANATIONS.md", "05_POSITION.md", "06_RECORDS.md")]
PILOT = "experimental/assessor_reliability/"

A0 = {"F1": "v1", "F2": "s1", "F3": "src0", "F4": "und", "F5": "mig0", "F6": "t1", "F7": "p0"}
B0 = {"F1": "v2", "F2": "s2", "F3": "src1", "F4": "und", "F5": "mig1", "F6": "t2", "F7": "p0"}
FLIP = {"F1": ("v1", "v2"), "F2": ("s1", "s2"), "F3": ("src0", "src1"), "F4": ("und", "declared"),
        "F5": ("mig0", "mig1"), "F6": ("t1", "t2"), "F7": ("p0", "p1")}
INCOMPATIBLE_BY_RULE = {"F4": "declared read depth: a constructed fixture has no actual read and states no "
                              "depth; migrate() accepts a depth only with a basis quote already in the record, "
                              "so declaring one would fill a missing value. VOID; runnable only on live captures."}


def arms():
    out = {"A0": {"baseline": None, "config": dict(A0)}, "B0": {"baseline": None, "config": dict(B0)}}
    for f in FLIP:
        cfg = dict(A0); cfg[f] = FLIP[f][1]
        out["A+" + f] = {"baseline": "A0", "config": cfg, "moved": f}
    for f in FLIP:
        cfg = dict(B0)
        cfg[f] = FLIP[f][0] if B0[f] == FLIP[f][1] else FLIP[f][1]   # the other level, whichever it is
        out[("B+" if cfg[f] == FLIP[f][1] else "B-") + f] = {"baseline": "B0", "config": cfg, "moved": f}
    return out


TRANSFORM_SRC = '''

def _factor_transform(record):
    """Factor-isolation arm only (assessor_reliability_factors). Depths stay UNDECLARED."""
    import importlib.util, json as _json
    here = Path(__file__).resolve().parent
    cfg = __FACTOR_CONFIG__   # literal written at build time: the fixture reads no file for its config
    spec = importlib.util.spec_from_file_location("_factor_migrate_assess", here / "_factor_migrate_assess.py")
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    migrated, _log = tool.migrate(record)
    # migrate() must change only schema, sources, migrations and claims[].rests_on; else the
    # factors are not separable and the arm fails loudly (recorded as INCOMPATIBLE).
    strip = _json.loads(_json.dumps(migrated))
    strip.pop("sources", None); strip.pop("migrations", None); strip["schema"] = record["schema"]
    for claim in strip.get("claims", []):
        claim.pop("rests_on", None)
    if strip != record:
        raise RuntimeError("migrate() changed fields beyond schema/sources/migrations/rests_on")
    out = _json.loads(_json.dumps(record))
    out["schema"] = cfg["schema"]
    if cfg["sources"]:
        out["sources"] = migrated["sources"]
        for mine, theirs in zip(out["claims"], migrated["claims"]):
            mine["rests_on"] = theirs["rests_on"]
    if cfg["migrations"]:
        out["migrations"] = migrated["migrations"]
    return out
'''


def git(*args, cwd=REPO, data=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, input=data).stdout


def sub_once(text, old, new, where):
    if text.count(old) != 1:
        raise RuntimeError(f"{where}: expected exactly one {old!r}")
    return text.replace(old, new)


def build_tree(cfg, root):
    root.mkdir(parents=True)
    subprocess.run(["tar", "-x", "-C", str(root)], input=git("archive", "--format=tar", PILOT_REV), check=True)
    validator = V1_REV if cfg["F1"] == "v1" else V2_REV
    for rel in CORE_FILES:
        (root / rel).write_bytes(git("show", validator + ":" + rel))
    (root / PILOT / "_factor_migrate_assess.py").write_bytes(git("show", TRANSFORM_REV + ":assess.py"))
    factor_config = {"schema": "study-aperture/1" if cfg["F2"] == "s1" else "study-aperture/2",
                     "sources": cfg["F3"] == "src1", "migrations": cfg["F5"] == "mig1"}
    battery = root / PILOT / "battery.py"
    text = battery.read_text()
    tail = '        envelope["assessment"]["notes"] += " Deliberate WRONG_LOCATION, qualification-loss when applicable, and FABRICATED_SOURCE faults."\n    return envelope\n'
    text = sub_once(text, tail, tail.replace("    return envelope\n",
                    '    envelope["assessment"] = _factor_transform(envelope["assessment"])\n    return envelope\n'), "battery")
    battery.write_text(text + TRANSFORM_SRC.replace("__FACTOR_CONFIG__", repr(factor_config)))
    want = "study-aperture/1" if cfg["F6"] == "t1" else "study-aperture/2"
    harness = root / PILOT / "harness.py"
    harness.write_text(sub_once(harness.read_text(),
        '''        if record.get("schema") != "study-aperture/1":\n            errors.append("assessment.schema is not study-aperture/1")''',
        f'''        if record.get("schema") != "{want}":\n            errors.append("assessment.schema is not {want}")''', "harness"))
    git("init", "-q", cwd=root)
    git("add", "-A", cwd=root)
    git("-c", "user.name=arm", "-c", "user.email=arm@invalid", "commit", "-q", "-m", "arm", cwd=root)
    return validator


FAIL_HEAD = re.compile(r"^(FAIL|ERROR): (\S+) \(([^)]*)\)(?: \((.*)\))?$")


def run_tests(root):
    proc = subprocess.run([sys.executable, "-m", "unittest", "discover", "-v", "-s", PILOT + "tests"],
                          cwd=root, capture_output=True, text=True, env=ENV)
    log = proc.stderr + proc.stdout
    ran = re.search(r"^Ran (\d+) tests?", log, re.M)
    summary = re.search(r"^(OK|FAILED)(?: \((.*)\))?$", log, re.M)
    failures = []
    for block in re.split(r"^={70}$", log, flags=re.M)[1:]:
        lines = block.strip("\n").splitlines()
        m = FAIL_HEAD.match(lines[0]) if lines else None
        if m:
            failures.append({"kind": m.group(1), "id": m.group(3), "subtest": m.group(4)})
    return {"ran": int(ran.group(1)) if ran else None, "summary": summary.group(0) if summary else None,
            "failure_count": len(failures), "failing_ids": sorted({f["id"] for f in failures})}


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def per_claim(out, assess):
    index = json.loads((out / "index.json").read_text())
    rows = []
    for item in index["captures"]:
        cap = json.loads((out / item["path"]).read_text())
        record = (cap.get("parsed") or {}).get("assessment") or {}
        v = cap["validation"]
        flags = assess.flags(record) if hasattr(assess, "flags") and record else "NOT_AVAILABLE"
        for claim in record.get("claims", []):
            rows.append({"run_id": cap["run_id"], "claim_id": claim.get("id"), "schema": record.get("schema"),
                         "support": claim.get("support"), "rests_on": claim.get("rests_on"),
                         "result": "PASS" if v["schema_valid"] else "FAIL",
                         "reason": (v["invariant_violations"] + ["missing: " + m for m in v["missing_fields"]])
                                   or ["no violations"], "flags": flags})
    return rows


def readings(out, reports):
    rep = json.loads((out / "analysis/repeats.json").read_text())
    agreement = {"eligible_pair_count": rep["eligible_pair_count"], "pair_denominator": rep["pair_denominator"],
                 "fields": {f: {k: d.get(k) for k in (
                     "counts", "exact_agreement_count", "exact_disagreement_count", "material_disagreement_count",
                     "observation_denominator", "eligible_observation_denominator",
                     "present_observation_denominator", "missing_observations", "null_observations",
                     "excluded_observations")} for f, d in sorted(rep["fields"].items())}}
    perturbation = {}
    for kind, r in sorted(reports.items()):
        perturbation[kind] = {
            "eligible": r["eligible"], "reasons": r["reasons"],
            "field_rule_counts": {f: d["counts"] for f, d in sorted(r["fields"].items())},
            "change_counts": r["change_counts"],
            "changed_fields": sorted(c["field"] for c in r["changed_fields"]),
            "unplanned_change_fields": sorted(c["field"] for c in r["unplanned_changes"])}
    return {"agreement": agreement, "perturbation_sensitivity": perturbation}


def diff(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            out += diff(a.get(k, "$missing"), b.get(k, "$missing"), path + "." + k if path else k)
        return out
    return [] if a == b else [{"path": path, "baseline": a, "arm": b}]


MISSING = "$missing"


def at(obj, dotted):
    for key in dotted.split("."):
        if not isinstance(obj, dict) or key not in obj:
            return MISSING
        obj = obj[key]
    return obj


def shown(value, ref):
    """The value itself when short; otherwise an evidence reference (path + sha256 of canonical JSON)."""
    if value is MISSING:
        return {"absent": True}
    text = json.dumps(value, sort_keys=True, ensure_ascii=False)
    if len(text) <= 400:
        return {"value": value}
    return {"evidence_ref": ref, "sha256": hashlib.sha256(text.encode()).hexdigest(), "chars": len(text)}


def ledger(arm, out, reports, commits):
    """SA-SD-GPT-01: one row per (perturbation, field path), every selected rule field and every changed field."""
    cases = json.loads((out / "battery/cases.json").read_text())["cases"]
    index = json.loads((out / "index.json").read_text())
    captures = {}
    for item in index["captures"]:
        cap = json.loads((out / item["path"]).read_text())
        if cap["run_id"].endswith("-copy-1"):
            captures[(cap["case_id"], cap["variant_id"])] = (item["path"], cap)
    rows = []
    for case in cases:
        spec = case.get("perturbation")
        if not spec:
            continue
        kind = spec["kind"]
        r = reports[kind]
        base_path, base = captures[(spec["base_case_id"], spec["base_variant_id"])]
        var_path, var = captures[(case["case_id"], case["variant_id"])]
        rules = r["declared_rules"]
        changes = {c["field"]: c for c in r["changed_fields"]}
        for field in list(dict.fromkeys(list(r["fields"]) + list(changes))):
            applicable = [name for name, values in rules.items()
                          if any(field == v or field.startswith(v + ".") for v in values)]
            expected = ("MUST_CHANGE" if "must_change" in applicable else "MAY_CHANGE" if "may_change" in applicable
                        else "MUST_NOT_CHANGE" if "invariant" in applicable else "NONE_DECLARED")
            change = changes.get(field)
            before = at(base.get("parsed"), field)
            after = at(var.get("parsed"), field)
            rows.append({
                "arm": arm, "perturbation_id": kind,
                "base_capture_id": base["run_id"], "perturbed_capture_id": var["run_id"],
                "field_path": field,
                "before": shown(before, base_path + "#parsed." + field),
                "after": shown(after, var_path + "#parsed." + field),
                "applicable_rule": applicable or ["no_declared_rule"],
                "rule_outcome": r["fields"][field]["rule_outcomes"] if field in r["fields"] else None,
                "change_outcome": change["outcome"] if change else None,
                "eligibility": r["eligible"],
                "expected_change": expected,
                "observed_change": change is not None,
                "unplanned_change_classification": (change["classification"] if change and not change.get("planned")
                                                    else "PLANNED" if change else "NO_CHANGE"),
                "source_commit": commits})
    return rows


def coverage(reports):
    rule = {"PASS": 0, "FAIL": 0, "NOT_ASSESSED": 0, "UNSCORABLE": 0}
    for r in reports.values():
        for d in r["fields"].values():
            for outcome in d["rule_outcomes"].values():
                rule[outcome] = rule.get(outcome, 0) + 1
    total = sum(rule.values())
    events = {}
    for r in reports.values():
        for c in r["changed_fields"]:
            events[c["outcome"]] = events.get(c["outcome"], 0) + 1
    return {"field_rule_outcomes": rule, "field_rule_total": total,
            "field_rule_coverage": f"{rule['PASS'] + rule['FAIL']}/{total}",
            "change_event_outcomes": events,
            "change_event_coverage_count": events.get("PASS", 0) + events.get("FAIL", 0) + events.get("DERIVED_OK", 0),
            "note": "NOT_ASSESSED is neither PASS nor FAIL. DERIVED_OK (p1 only) is a change-event state, "
                    "counted in change_event_coverage_count and never in PASS."}


def vector(base, arm):
    if base is None or "readings" not in base or "readings" not in arm:
        return "VOID (no readings on one side)"
    key = lambda row: (row["run_id"], row["claim_id"])
    bs = {key(x): x for x in base["per_claim"]}
    support = sum(1 for x in arm["per_claim"] if key(x) in bs and bs[key(x)]["support"] != x["support"])
    support += len(set(bs) ^ {key(x) for x in arm["per_claim"]})
    results = sum(1 for x in arm["per_claim"] if key(x) in bs and bs[key(x)]["result"] != x["result"])
    bp, ap = base["readings"]["perturbation_sensitivity"], arm["readings"]["perturbation_sensitivity"]
    unplanned = lambda p: sum(len(v["unplanned_change_fields"]) for v in p.values())
    return {"support_classification_change": support,
            "agreement_reading_change": len(diff(base["readings"]["agreement"], arm["readings"]["agreement"])),
            "existing_field_rule_change": len(diff({k: v["field_rule_counts"] for k, v in bp.items()},
                                                   {k: v["field_rule_counts"] for k, v in ap.items()})),
            "additional_unplanned_field_events": unplanned(ap) - unplanned(bp),
            "affected_perturbation_reports": sum(1 for k in set(bp) | set(ap)
                                                 if bp.get(k, {}).get("unplanned_change_fields")
                                                 != ap.get(k, {}).get("unplanned_change_fields")),
            "per_claim_result_change": results,
            "eligibility_change": sum(1 for k in bp if bp[k]["eligible"] != ap.get(k, {}).get("eligible")),
            "live_assessor_reliability_change": "VOID"}


def run_arm(name, spec, tmp, derived):
    cfg = spec["config"]
    for f, why in INCOMPATIBLE_BY_RULE.items():
        if cfg[f] == FLIP[f][1]:
            return {"config": cfg, "status": "INCOMPATIBLE", "basis": "rule", "reason": why}
    root = Path(tmp) / ("arm_" + name.replace("+", "p").replace("-", "m"))
    try:
        validator = build_tree(cfg, root)
    except Exception as exc:   # recorded, not excluded
        return {"config": cfg, "status": "INCOMPATIBLE", "basis": "technical", "reason": "build: " + repr(exc)}
    tests = run_tests(root)
    demo_dir = Path(tmp) / ("demo_" + root.name)
    proc = subprocess.run([sys.executable, "-c", "import sys; from pathlib import Path; "
                           "from experimental.assessor_reliability.demo import run_demo; run_demo(Path(sys.argv[1]))",
                           str(demo_dir)], cwd=root, capture_output=True, text=True, env=ENV)
    entry = {"config": cfg, "validator_rev": validator, "unit_tests": tests, "demo_returncode": proc.returncode}
    if proc.returncode:
        entry.update(status="INCOMPATIBLE", basis="technical",
                     reason="demo raised: " + " | ".join(proc.stderr.replace(str(root), "<arm-root>").splitlines()[-4:]))
        return entry
    index = json.loads((demo_dir / "index.json").read_text())
    reports = {p["kind"]: json.loads((demo_dir / p["report"]).read_text()) for p in index["perturbations"]}
    if cfg["F7"] == "p1":
        reports = {k: derived.apply_derived_rule(v) for k, v in reports.items()}
    commits = {"pilot": PILOT_REV, "validator": validator, "transform_migrate": TRANSFORM_REV,
               "derived_rule": DERIVED_REV if cfg["F7"] == "p1" else None}
    assess = load_module(root / "assess.py", "_factor_assess_" + root.name)
    entry.update(status="RUN", per_claim=per_claim(demo_dir, assess), readings=readings(demo_dir, reports),
                 coverage=coverage(reports), ledger=ledger(name, demo_dir, reports, commits))
    entry["per_claim_summary"] = {"PASS": sum(r["result"] == "PASS" for r in entry["per_claim"]),
                                  "FAIL": sum(r["result"] == "FAIL" for r in entry["per_claim"]),
                                  "reasons": sorted({"; ".join(r["reason"]) for r in entry["per_claim"]})}
    return entry


def frozen(arm):
    data = json.loads(git("show", FROZEN_REV + ":experimental/assessor_reliability_drift/results/results.json"))
    return data["arms"][arm]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    out = Path(ap.parse_args().out)
    out.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory() as tmp:
        dpath = Path(tmp) / "derived.py"
        dpath.write_bytes(git("show", DERIVED_REV + ":experimental/assessor_reliability_derived/derived.py"))
        derived = load_module(dpath, "_factor_derived")
        results = {"schema": "assessor-reliability-factors/results/1", "status": "PROPOSED",
                   "pins": {"pilot": PILOT_REV, "v1": V1_REV, "v2": V2_REV, "transform": TRANSFORM_REV,
                            "derived": DERIVED_REV, "frozen": FROZEN_REV}, "arms": {}}
        plan = arms()
        for name, spec in plan.items():
            results["arms"][name] = run_arm(name, spec, tmp, derived)
            results["arms"][name].update({k: spec[k] for k in ("baseline", "moved") if k in spec})
            print(name, results["arms"][name]["status"], flush=True)
    for name in ("A0", "B0"):
        entry, fz = results["arms"][name], frozen(name[0])
        entry["reproduces_frozen_" + name[0]] = (
            {"readings_identical": not diff(fz["readings"], entry["readings"]),
             "readings_differences": diff(fz["readings"], entry["readings"]),
             "per_claim_identical": [{k: r[k] for k in ("run_id", "claim_id", "result", "reason", "support")}
                                     for r in fz["per_claim"]]
                                    == [{k: r[k] for k in ("run_id", "claim_id", "result", "reason", "support")}
                                        for r in entry["per_claim"]],
             "unit_tests_frozen": fz["unit_tests"]["summary"], "unit_tests_now": entry["unit_tests"]["summary"]}
            if entry.get("status") == "RUN" else "VOID (arm not run)")
    for name, entry in results["arms"].items():
        base = results["arms"].get(entry.get("baseline")) if entry.get("baseline") else None
        if entry.get("status") != "RUN" or base is None or base.get("status") != "RUN":
            continue
        d = {k: diff(base["readings"][k], entry["readings"][k]) for k in base["readings"]}
        d["per_claim"] = diff({f"{r['run_id']}/{r['claim_id']}": [r["result"], r["reason"]] for r in base["per_claim"]},
                              {f"{r['run_id']}/{r['claim_id']}": [r["result"], r["reason"]] for r in entry["per_claim"]})
        d["unit_tests"] = diff(base["unit_tests"], entry["unit_tests"])
        entry["null"] = {k: ("RETAINED" if not v else "REJECTED") for k, v in d.items()}
        entry["differences"] = d
        entry["vector"] = vector(base, entry)
    results["vector_A0_to_B0"] = vector(results["arms"]["A0"], results["arms"]["B0"])
    ledger_rows = [row for e in results["arms"].values() for row in e.pop("ledger", [])]
    with open(out / "ledger.jsonl", "w") as fh:
        for row in ledger_rows:
            fh.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")
    (out / "results.json").write_text(json.dumps(results, indent=2, sort_keys=True, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
