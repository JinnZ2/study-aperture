"""CC0. Schema-drift arms for the assessor-reliability pilot (study-aperture #27). PROPOSED.

Runs arms A, B and C as predeclared in NULL.md. Each arm runs in its own throwaway git
repository: the pilot tree at PILOT_REV with the pilot's CORE_FILES taken from the arm's
validator revision. Arm B also has arm_b.patch applied. The pilot on this branch is never
modified. Offline, stdlib only. Needs this repository's git history (the pinned revisions).

    python3 experimental/assessor_reliability_drift/run_arms.py --out <fresh dir>

Writes readings per arm, per-claim records, unit-test outcomes and the A-vs-B comparison.
Readings exclude timestamps, hashes, absolute paths and environment fingerprints.
"""
import argparse
import os
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# Fixed hash seed: unittest prints set differences in hash order.
ENV = dict(os.environ, PYTHONHASHSEED="0")
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
PILOT_REV = "28db96f764f68d6ea0db0d575f74fd3a3c8e9735"
V1_REV = "40d757d"   # parent of 255c040 (study-aperture/2 introduced)
V2_REV = "e7b0bb5b9b8956e629427cebe69f49e28b8bcd19"   # origin/main, 2026-12-02
CORE_FILES = ["assess.py", "TEMPLATE.json", "AI_ENTRY_PROMPT.md", "CLAUDE.md"] + [
    "cards/" + n for n in ("00_ROUTING.md", "01_CLAIMS.md", "02_PREMISES.md", "03_INDEPENDENCE.md",
                           "04_EXPLANATIONS.md", "05_POSITION.md", "06_RECORDS.md")]
ARMS = {
    "A": {"validator": V1_REV, "patch": None, "label": "pilot as-is vs /1 validator"},
    "B": {"validator": V2_REV, "patch": HERE / "arm_b.patch", "label": "fixtures moved to /2 vs current validator"},
    "C": {"validator": V2_REV, "patch": None, "label": "pilot as-is vs current validator"},
}


def git(*args, cwd=REPO, data=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True,
                          input=data).stdout


def build_tree(arm, root):
    spec = ARMS[arm]
    root.mkdir(parents=True)
    archive = git("archive", "--format=tar", PILOT_REV)
    subprocess.run(["tar", "-x", "-C", str(root)], input=archive, check=True)
    for rel in CORE_FILES:
        (root / rel).write_bytes(git("show", spec["validator"] + ":" + rel))
    git("init", "-q", cwd=root)
    if spec["patch"]:
        git("apply", str(spec["patch"]), cwd=root)
    git("add", "-A", cwd=root)
    git("-c", "user.name=arm", "-c", "user.email=arm@invalid", "commit", "-q", "-m", "arm " + arm, cwd=root)


FAIL_HEAD = re.compile(r"^(FAIL|ERROR): (\S+) \(([^)]*)\)(?: \((.*)\))?$")


def run_tests(root):
    proc = subprocess.run([sys.executable, "-m", "unittest", "discover", "-v", "-s",
                           "experimental/assessor_reliability/tests"],
                          cwd=root, capture_output=True, text=True, env=ENV)
    log = proc.stderr + proc.stdout
    ran = re.search(r"^Ran (\d+) tests?", log, re.M)
    summary = re.search(r"^(OK|FAILED)(?: \((.*)\))?$", log, re.M)
    failures = []
    blocks = re.split(r"^={70}$", log, flags=re.M)[1:]
    for block in blocks:
        lines = block.strip("\n").splitlines()
        m = FAIL_HEAD.match(lines[0]) if lines else None
        if not m:
            continue
        start = next((i for i, l in enumerate(lines) if re.match(r"^\w*(Error|Exception)\b", l)), None)
        tail = [] if start is None else lines[start:]
        tail = [l for l in tail if l.strip() and not re.match(r"^-{70}$", l)
                and not re.match(r"^(Ran \d+ tests?|OK|FAILED)\b", l)]
        message = " | ".join(tail)
        failures.append({"kind": m.group(1), "test": m.group(2), "id": m.group(3),
                         "subtest": m.group(4), "message": message})
    return {"returncode": proc.returncode, "ran": int(ran.group(1)) if ran else None,
            "summary": summary.group(0) if summary else None, "failures": failures}, log


def load_assess(root):
    spec = importlib.util.spec_from_file_location("_arm_assess_" + str(abs(hash(str(root)))), root / "assess.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_demo(root, out):
    code = ("import sys; from pathlib import Path; "
            "from experimental.assessor_reliability.demo import run_demo; "
            "run_demo(Path(sys.argv[1]))")
    proc = subprocess.run([sys.executable, "-c", code, str(out)], cwd=root, capture_output=True, text=True, env=ENV)
    return proc


def per_claim(arm, out, assess):
    index = json.loads((out / "index.json").read_text())
    rows = []
    for item in index["captures"]:
        cap = json.loads((out / item["path"]).read_text())
        parsed = cap.get("parsed") or {}
        record = parsed.get("assessment") or {}
        v = cap["validation"]
        flags = assess.flags(record) if hasattr(assess, "flags") and record else None
        for claim in record.get("claims", []):
            rows.append({"arm": arm, "run_id": cap["run_id"], "claim_id": claim.get("id"),
                         "schema": record.get("schema"), "support": claim.get("support"),
                         "rests_on": claim.get("rests_on"),
                         "result": "PASS" if v["schema_valid"] else "FAIL",
                         "reason": (v["invariant_violations"] + ["missing: " + m for m in v["missing_fields"]])
                                   or ["no violations"],
                         "flags": flags if flags is not None else "NOT_AVAILABLE (validator has no flags())"})
    return rows


def readings(out):
    rep = json.loads((out / "analysis/repeats.json").read_text())
    agreement = {"eligible_pair_count": rep["eligible_pair_count"], "pair_denominator": rep["pair_denominator"],
                 "fields": {f: {k: d.get(k) for k in (
                     "counts", "exact_agreement_count", "exact_disagreement_count", "material_disagreement_count",
                     "observation_denominator", "eligible_observation_denominator",
                     "present_observation_denominator", "missing_observations", "null_observations",
                     "excluded_observations")} for f, d in sorted(rep["fields"].items())}}
    index = json.loads((out / "index.json").read_text())
    perturbation = {}
    for p in sorted(index["perturbations"], key=lambda x: x["kind"]):
        r = json.loads((out / p["report"]).read_text())
        perturbation[p["kind"]] = {
            "eligible": r["eligible"], "reasons": r["reasons"],
            "field_rule_counts": {f: d["counts"] for f, d in sorted(r["fields"].items())},
            "change_counts": r["change_counts"],
            "changed_fields": sorted(c["field"] for c in r["changed_fields"]),
            "unplanned_change_fields": sorted(c["field"] for c in r["unplanned_changes"])}
    return {"agreement": agreement, "perturbation_sensitivity": perturbation}


def diff(a, b, path="", la="A", lb="B"):
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            out += diff(a.get(k, "$missing"), b.get(k, "$missing"), path + "." + k if path else k, la, lb)
        return out
    return [] if a == b else [{"path": path, la: a, lb: b}]


def write_report(results, out):
    """Generated plain-text views of results.json (lists, no tables)."""
    lines = ["Status: PROPOSED. Generated by run_arms.py from results.json; constructed fixtures only.", "",
             "# Per-claim results", ""]
    for arm, entry in results["arms"].items():
        lines += ["## Arm " + arm + ": " + entry["label"], ""]
        for row in entry.get("per_claim", []):
            flags = row["flags"] if isinstance(row["flags"], str) else ("; ".join(row["flags"]) or "none")
            lines.append("- " + " / ".join([
                "arm " + arm, row["run_id"], "claim " + str(row["claim_id"]), str(row["schema"]),
                "support " + str(row["support"]), row["result"], "reason: " + "; ".join(row["reason"]),
                "flags: " + flags]))
        lines.append("")
    (out / "per_claim.md").write_text("\n".join(lines))
    lines = ["Status: PROPOSED. Generated by run_arms.py from results.json.", "",
             "# Unit-test failures per arm", ""]
    for arm, entry in results["arms"].items():
        t = entry["unit_tests"]
        lines += ["## Arm " + arm + ": " + str(t["ran"]) + " tests, " + str(t["summary"]), ""]
        for i, f in enumerate(t["failures"], 1):
            lines.append(str(i) + ". " + f["kind"] + " " + f["id"] + (" [" + f["subtest"] + "]" if f["subtest"] else "")
                         + " -- " + f["message"])
        lines.append("")
    (out / "unit_test_failures.md").write_text("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=False)
    results = {"schema": "assessor-reliability-drift/results/1", "status": "PROPOSED",
               "pilot_rev": PILOT_REV, "v1_rev": V1_REV, "v2_rev": V2_REV, "arms": {}}
    with tempfile.TemporaryDirectory() as tmp:
        for arm, spec in ARMS.items():
            root = Path(tmp) / ("arm_" + arm)
            build_tree(arm, root)
            tests, log = run_tests(root)
            (out / ("arm_" + arm + "_unittest.log")).write_text(
                re.sub(r"Ran (\d+) tests? in [\d.]+s", r"Ran \1 tests", log.replace(str(root), "<arm-root>")))
            demo_dir = Path(tmp) / ("demo_" + arm)
            proc = run_demo(root, demo_dir)
            entry = {"label": spec["label"], "validator_rev": spec["validator"],
                     "patch": spec["patch"].name if spec["patch"] else None, "unit_tests": tests,
                     "demo_returncode": proc.returncode,
                     "demo_stderr_tail": proc.stderr.replace(str(root), "<arm-root>").splitlines()[-5:]}
            if proc.returncode == 0:
                assess = load_assess(root)
                entry["per_claim"] = per_claim(arm, demo_dir, assess)
                entry["readings"] = readings(demo_dir)
            results["arms"][arm] = entry
    a, b = results["arms"]["A"].get("readings"), results["arms"]["B"].get("readings")
    if a is not None and b is not None:
        differences = {k: diff(a[k], b[k]) for k in a}
        results["a_vs_b"] = {k: {"null": "RETAINED" if not d else "REJECTED", "differences": d}
                             for k, d in differences.items()}
    c = results["arms"]["C"].get("readings")
    if a is not None and c is not None:
        # Supplementary only; not part of the predeclared A-vs-B decision.
        results["a_vs_c_supplementary"] = {k: {"identical": not diff(a[k], c[k]),
                                               "differences": diff(a[k], c[k], la="A", lb="C")}
                                           for k in a}
    else:
        results["a_vs_b"] = "UNSCORABLE: a demo run failed; see demo_stderr_tail"
    write_report(results, out)
    (out / "results.json").write_text(json.dumps(results, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    print(json.dumps({k: {"tests": v["unit_tests"]["summary"], "demo": v["demo_returncode"]}
                      for k, v in results["arms"].items()}))
    print(json.dumps(results["a_vs_b"] if isinstance(results["a_vs_b"], str)
                     else {k: v["null"] for k, v in results["a_vs_b"].items()}))


if __name__ == "__main__":
    main()
