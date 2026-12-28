"""CC0. WO-R4 runner: #27 pilot under /1 and /2, and per-field-change attribution. PROPOSED.

    python3 experimental/assessor_reliability_wo_r4/run_wo_r4.py --out <fresh dir>

Predeclared in PREDECLARED.md (committed first). Offline, stdlib only. Needs this repository's git
history for the pinned revisions. The pilot (experimental/assessor_reliability/) is never edited: each
run uses a throwaway git repository with the pilot tree at 28db96f and the validator files laid over it.
"""
import argparse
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
CORE_FILES = ["assess.py", "TEMPLATE.json", "AI_ENTRY_PROMPT.md", "CLAUDE.md"] + [
    "cards/" + n for n in ("00_ROUTING.md", "01_CLAIMS.md", "02_PREMISES.md", "03_INDEPENDENCE.md",
                           "04_EXPLANATIONS.md", "05_POSITION.md", "06_RECORDS.md")]
# P2-x09: the single line of v2 assess.py that implements CH-09, disabled in the throwaway tree only.
X09_OLD = "        if is_graded(c) and not rests:\n"
X09_NEW = "        if False:  # WO-R4 P2-x09: CH-09 disabled in this throwaway tree only\n"
TREES = {"P1": (V1_REV, False), "P2": (V2_REV, False), "P2-x09": (V2_REV, True)}

# Fixed map, message pattern -> change id (PREDECLARED.md, item 3). First match wins.
MESSAGE_MAP = [
    (r"without naming the sources and depths it rests on", "CH-09"),
    (r"is not a listed source; list it", "CH-10"),
    (r"but does not rest on it", "CH-10"),
    (r"^source \S+: read depth UNDECLARED$", "CH-15"),
    (r"^claim \S+: rests on ", "CH-15"),
    (r"^claim \S+: support UNDECLARED$", "CH-13"),
    (r"support UNTESTED|grade IMPOSED|measurement grade UNDECLARED|grade UNDERPOWERED|IMPOSED input", "CH-14"),
    (r"^source ", "CH-01"),
    (r"rests on .*not a listed source|rests_on must be a list|rests on \S+ at depth|rests on section|quoted value", "CH-03"),
    (r"ceiling_override", "CH-05"),
    (r"a downgrade needs", "CH-06"),
    (r"a note needs|notes must be", "CH-07"),
    (r"resting on UNDECLARED read depth|exceeds the read-depth ceiling|stale override", "CH-11"),
    (r"^assessment\.schema is not study-aperture/1$", "PILOT-TRANSPORT x CH-08"),
]
FIELD_MAP = {"assessment.sources": "CH-01", "assessment.migrations": "CH-02", "assessment.claims": "CH-03"}
CHANGES = ["CH-%02d" % i for i in range(1, 19)]
TRANSPORT_LINE = "assessment.schema is not study-aperture/1"


def git(*args, cwd=REPO, data=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, input=data).stdout


def build_tree(rev, ablate, root):
    root.mkdir(parents=True)
    subprocess.run(["tar", "-x", "-C", str(root)], input=git("archive", "--format=tar", PILOT_REV), check=True)
    for rel in CORE_FILES:
        (root / rel).write_bytes(git("show", rev + ":" + rel))
    if ablate:
        text = (root / "assess.py").read_text()
        assert text.count(X09_OLD) == 1, "CH-09 line not found exactly once"
        (root / "assess.py").write_text(text.replace(X09_OLD, X09_NEW))
    git("init", "-q", cwd=root)
    git("add", "-A", cwd=root)
    git("-c", "user.name=wo-r4", "-c", "user.email=wo-r4@invalid", "commit", "-q", "-m", "wo-r4 tree", cwd=root)


FAIL_HEAD = re.compile(r"^(FAIL|ERROR): (\S+) \(([^)]*)\)(?: \((.*)\))?$")


def run_tests(root):
    proc = subprocess.run([sys.executable, "-m", "unittest", "discover", "-v", "-s",
                           "experimental/assessor_reliability/tests"], cwd=root, capture_output=True, text=True, env=ENV)
    log = proc.stderr + proc.stdout
    ran = re.search(r"^Ran (\d+) tests?", log, re.M)
    summary = re.search(r"^(OK|FAILED)(?: \((.*)\))?$", log, re.M)
    failures = []
    for block in re.split(r"^={70}$", log, flags=re.M)[1:]:
        lines = block.strip("\n").splitlines()
        m = FAIL_HEAD.match(lines[0]) if lines else None
        if not m:
            continue
        start = next((i for i, l in enumerate(lines) if re.match(r"^\w*(Error|Exception)\b", l)), None)
        tail = [] if start is None else lines[start:]
        tail = [l for l in tail if l.strip() and not re.match(r"^-{70}$", l)
                and not re.match(r"^(Ran \d+ tests?|OK|FAILED)\b", l)]
        failures.append({"kind": m.group(1), "test": m.group(2), "id": m.group(3), "subtest": m.group(4),
                         "message": " | ".join(tail)})
    tests = sorted(set(re.findall(r"^(\S+) \(([^)]*)\)", log, re.M)))
    return {"returncode": proc.returncode, "ran": int(ran.group(1)) if ran else None,
            "summary": summary.group(0) if summary else None, "failures": failures}, log


def run_demo(root, out):
    code = ("import sys; from pathlib import Path; from experimental.assessor_reliability.demo import run_demo; "
            "run_demo(Path(sys.argv[1]))")
    return subprocess.run([sys.executable, "-c", code, str(out)], cwd=root, capture_output=True, text=True, env=ENV)


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def capture_rows(demo, assess):
    index = json.loads((demo / "index.json").read_text())
    rows = {}
    for item in index["captures"]:
        cap = json.loads((demo / item["path"]).read_text())
        v = cap["validation"]
        record = (cap.get("parsed") or {}).get("assessment") or {}
        rows[cap["run_id"]] = {
            "schema_valid": v["schema_valid"], "invariant_violations": v["invariant_violations"],
            "missing_fields": v["missing_fields"], "incompleteness": v["incompleteness"],
            "support": [c.get("support") for c in record.get("claims", [])],
            "flags_v2": assess.flags(record) if hasattr(assess, "flags") and record else "NOT_AVAILABLE (no flags() at this revision)"}
    return rows


def readings(demo):
    sys.path.insert(0, str(HERE))
    from project import readings_from  # same extraction as the projection
    sys.path.pop(0)
    index = json.loads((demo / "index.json").read_text())
    reports = {p["kind"]: json.loads((demo / p["report"]).read_text()) for p in index["perturbations"]}
    return readings_from(json.loads((demo / "analysis/repeats.json").read_text()), reports)


def diff(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            out += diff(a.get(k, "$missing"), b.get(k, "$missing"), path + "." + k if path else k)
        return out
    return [] if a == b else [{"path": path, "P1": a, "other": b}]


def attribute(text):
    for pattern, ch in MESSAGE_MAP:
        if re.search(pattern, text):
            return ch
    return "UNATTRIBUTED"


def key_check():
    def paths(x, p=""):
        out = set()
        if isinstance(x, dict):
            for k, v in x.items():
                out.add(p + k)
                out |= paths(v, p + k + ".")
        elif isinstance(x, list):
            for v in x:
                out |= paths(v, p + "[].")
        return out
    t1 = paths(json.loads(git("show", V1_REV + ":TEMPLATE.json")))
    t2 = paths(json.loads(git("show", V2_REV + ":TEMPLATE.json")))

    def doc_keys(rev):
        text = git("show", rev + ":assess.py").decode()
        block = text[text.index("Schema (study-aperture/"):text.index("Commands:")]
        block = re.sub(r"#.*", "", block)
        return set(re.findall(r'"([a-z_]+)"\s*:', block)) | set(re.findall(r"\b([a-z_]+)\??\s*:", block)) | \
            set(re.findall(r"[{,]\s*([a-z_]+)\??(?=[,}\s])", block))
    d1, d2 = doc_keys(V1_REV), doc_keys(V2_REV)
    return {"template_paths_removed": sorted(t1 - t2), "template_paths_added": sorted(t2 - t1),
            "docstring_keys_removed": sorted(d1 - d2), "docstring_keys_added": sorted(d2 - d1)}


def compare_captures(p1, other):
    """Per capture: VR-1..VR-4 differences between P1 and another run, with attributions."""
    out = []
    for rid in sorted(p1):
        a, b = p1[rid], other[rid]
        rows = []
        va = a["invariant_violations"] + ["missing: " + m for m in a["missing_fields"]]
        vb = b["invariant_violations"] + ["missing: " + m for m in b["missing_fields"]]
        added, removed = [x for x in vb if x not in va], [x for x in va if x not in vb]
        vcause = sorted({attribute(x) for x in added + removed})
        if a["schema_valid"] != b["schema_valid"]:
            rows.append({"verdict": "VR-1", "P1": a["schema_valid"], "other": b["schema_valid"], "changes": vcause})
        if va != vb:
            rows.append({"verdict": "VR-2", "added": added, "removed": removed, "changes": vcause})
        ia, ib = a["incompleteness"], b["incompleteness"]
        # The pilot's transport gate sets shape_ok False, so the frozen validator is never called and
        # incompleteness stays []. Dated deviation (2026-12-03), see RESULTS.md.
        gate = TRANSPORT_LINE in b["invariant_violations"] and not ib and ia
        if set(ia) != set(ib):
            plus, minus = [x for x in ib if x not in ia], [x for x in ia if x not in ib]
            rows.append({"verdict": "VR-4", "added": plus, "removed": minus,
                         "changes": ["PILOT-TRANSPORT x CH-08"] if gate else sorted({attribute(x) for x in plus + minus})})
        if ia != ib:
            common_a, common_b = [x for x in ia if x in ib], [x for x in ib if x in ia]
            ch = sorted({attribute(x) for x in ib if x not in ia} | {attribute(x) for x in ia if x not in ib}
                        | ({"CH-12"} if common_a != common_b else set()))
            rows.append({"verdict": "VR-3", "P1": ia, "other": ib, "changes": ["PILOT-TRANSPORT x CH-08"] if gate else ch})
        if rows:
            out.append({"run_id": rid, "rows": rows})
    return out


def compare_downstream(r1, r2, inputs, cap_diffs):
    vr1 = {d["run_id"]: [x for row in d["rows"] if row["verdict"] == "VR-1" for x in row["changes"]] for d in cap_diffs}
    out = []
    groups = [("VR-5", "repeats", r1["agreement"], r2["agreement"])] + [
        ("VR-6", k, r1["perturbation_sensitivity"][k], r2["perturbation_sensitivity"][k])
        for k in sorted(r1["perturbation_sensitivity"])]
    for verdict, name, a, b in groups:
        d = diff(a, b)
        if not d:
            continue
        via = sorted({c for rid in inputs.get(name, []) for c in vr1.get(rid, [])})
        # Field paths that newly appear (or disappear) in the changed / unplanned field lists. A path
        # listed in both runs is not a schema effect (P1 already lists assessment.claims, for example).
        # Only when the report is eligible in both runs; an ineligible report empties its lists.
        both = a.get("eligible", True) is True and b.get("eligible", True) is True
        fields = sorted({FIELD_MAP[f] for x in d if both and x["path"] in ("changed_fields", "unplanned_change_fields")
                         for f in set(x["other"] if isinstance(x["other"], list) else []) ^
                         set(x["P1"] if isinstance(x["P1"], list) else []) if f in FIELD_MAP})
        ch = sorted(set(via) | set(fields)) or ["UNATTRIBUTED"]
        out.append({"verdict": verdict, "report": name, "differences": d, "changes": ch,
                    "basis": ("eligibility via VR-1 of inputs " + ", ".join(inputs.get(name, [])) if via else "")
                    + ("; " if via and fields else "") + ("changed field paths" if fields else "")})
    return out


def compare_tests(t1, t2):
    k = lambda f: (f["id"], f["subtest"])
    f1, f2 = {k(f): f for f in t1["failures"]}, {k(f): f for f in t2["failures"]}
    out = []
    for key in sorted(set(f1) ^ set(f2), key=str):
        f = f2.get(key) or f1.get(key)
        out.append({"verdict": "VR-7", "test": key[0], "subtest": key[1], "P1": "FAIL" if key in f1 else "PASS",
                    "other": "FAIL" if key in f2 else "PASS", "message": f["message"],
                    "changes": [attribute(f["message"])]})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    out = Path(ap.parse_args().out)
    out.mkdir(parents=True, exist_ok=False)
    (out / "logs").mkdir()
    res = {"schema": "wo-r4/results/1", "status": "PROPOSED", "agent": "Perplexity Computer / Claude Opus 5.5",
           "pilot_rev": PILOT_REV, "v1_rev": V1_REV, "v2_rev": V2_REV, "python": sys.version.split()[0],
           "key_check": key_check(), "runs": {}}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        demos = {}
        for name, (rev, ablate) in TREES.items():
            root = tmp / ("tree_" + name)
            build_tree(rev, ablate, root)
            tests, log = run_tests(root)
            (out / "logs" / (name + "_unittest.log")).write_text(
                re.sub(r"Ran (\d+) tests? in [\d.]+s", r"Ran \1 tests", log.replace(str(root), "<tree>")))
            demo = tmp / ("demo_" + name)
            proc = run_demo(root, demo)
            (out / "logs" / (name + "_demo.log")).write_text(
                "returncode " + str(proc.returncode) + "\n" + (proc.stdout + proc.stderr).replace(str(tmp), "<tmp>"))
            entry = {"validator_rev": rev, "ablation": "CH-09 line disabled" if ablate else None,
                     "unit_tests": tests, "demo_returncode": proc.returncode}
            if proc.returncode == 0:
                assess = load_module(root / "assess.py", "_wo_r4_" + name.replace("-", "_"))
                entry["captures"] = capture_rows(demo, assess)
                entry["readings"] = readings(demo)
            res["runs"][name] = entry
            demos[name] = (root, demo)
        root2, demo2 = demos["P2"]
        proj_json = tmp / "projection.json"
        proc = subprocess.run([sys.executable, str(HERE / "project.py"), str(demos["P1"][1]), str(demo2 / "freeze"),
                               str(proj_json)], cwd=root2, capture_output=True, text=True, env=ENV)
        (out / "logs" / "P3_projection.log").write_text(
            "returncode " + str(proc.returncode) + "\n" + (proc.stdout + proc.stderr).replace(str(tmp), "<tmp>"))
        proj = json.loads(proj_json.read_text())
    (out / "projection_raw.json").write_text(json.dumps(proj, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    p1 = res["runs"]["P1"]
    reproduced = proj["P1_recomputed_readings"] == p1["readings"]
    for name in ("P3h", "P3v"):
        caps = {r["run_id"]: dict(r[name], support=[c.get("support") for c in r["projected_claims"]],
                                  flags_v2=r["flags_v2"]) for r in proj["rows"]}
        res["runs"][name] = {"captures": caps}
    res["runs"]["P3v"]["readings"] = proj["P3v_readings"] if reproduced else "UNSCORABLE: selection did not reproduce P1"
    res["projection_selection_reproduces_P1"] = reproduced
    inputs = proj["inputs"]
    comps = {}
    for other in ("P2", "P2-x09", "P3h", "P3v"):
        o = res["runs"][other]
        cd = compare_captures(p1["captures"], o["captures"])
        dd = compare_downstream(p1["readings"], o["readings"], inputs, cd) if isinstance(o.get("readings"), dict) else []
        td = compare_tests(p1["unit_tests"], o["unit_tests"]) if "unit_tests" in o else []
        comps["P1_vs_" + other] = {"captures": cd, "downstream": dd, "unit_tests": td,
                                   "downstream_scored": isinstance(o.get("readings"), dict),
                                   "unit_tests_scored": "unit_tests" in o}
    # P2-x09 (predeclared): does disabling CH-09 alone make P2 equal P1 on VR-1, VR-2, VR-4..VR-7?
    x = comps["P1_vs_P2-x09"]
    left = [dict(r, run_id=d["run_id"]) for d in x["captures"] for r in d["rows"] if r["verdict"] != "VR-3"] \
        + x["downstream"] + x["unit_tests"]
    res["x09_check"] = {"confirms_CH-09_sole_cause_outside_VR-3": not left, "remaining_differences": left,
                        "VR-3_rows_remaining": sum(1 for d in x["captures"] for r in d["rows"] if r["verdict"] == "VR-3")}
    # A P2 row UNATTRIBUTED by message whose difference disappears in P2-x09 is attributed to CH-09 by
    # intervention; the message attribution is kept beside it.
    gone = {(r["test"], r["subtest"]) for r in comps["P1_vs_P2"]["unit_tests"]} - \
        {(r["test"], r["subtest"]) for r in x["unit_tests"]}
    for r in comps["P1_vs_P2"]["unit_tests"]:
        if r["changes"] == ["UNATTRIBUTED"] and (r["test"], r["subtest"]) in gone:
            r["changes"] = ["CH-09 (by intervention P2-x09; by message: UNATTRIBUTED)"]
    res["comparisons"] = comps
    table = {}
    for ch in CHANGES:
        table[ch] = {}
        for other in ("P2", "P3v", "P3h"):
            c = comps["P1_vs_" + other]
            rows = []
            for d in c["captures"]:
                rows += [dict(r, run_id=d["run_id"]) for r in d["rows"] if any(ch in x for x in r["changes"])]
            rows += [r for r in c["downstream"] if any(ch in x for x in r["changes"])]
            rows += [r for r in c["unit_tests"] if any(ch in x for x in r["changes"])]
            table[ch][other] = {"alters_verdict": "YES" if rows else "NO", "rows": rows}
    unatt = {k: [r for d in v["captures"] for r in d["rows"] if "UNATTRIBUTED" in r["changes"]]
             + [r for r in v["downstream"] + v["unit_tests"] if "UNATTRIBUTED" in r["changes"]] for k, v in comps.items()}
    res["per_change"] = table
    res["unattributed"] = unatt
    (out / "results.json").write_text(json.dumps(res, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    print(json.dumps({k: {"tests": v.get("unit_tests", {}).get("summary"),
                          "valid": sum(1 for c in v["captures"].values() if c["schema_valid"]) if "captures" in v else None}
                      for k, v in res["runs"].items()}))
    print("selection reproduces P1:", reproduced)
    print(json.dumps({ch: {o: t["alters_verdict"] for o, t in v.items()} for ch, v in table.items()}))
    print("unattributed:", {k: len(v) for k, v in unatt.items()})


if __name__ == "__main__":
    main()
