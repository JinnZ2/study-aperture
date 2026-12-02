"""CC0. Derived-field rule for assessor-reliability perturbation reports. PROPOSED.

Separate, versioned layer over experimental.assessor_reliability.comparison.compare_perturbation.
The pilot's perturbation specs and its comparison code are NOT edited. This module reads a
finished perturbation report and returns a NEW report; the input report is never mutated.

Rule (owner, 2026-12-02, WO for study-aperture #27):
  assessment.sources and assessment.migrations are DERIVED_FROM assessment.citation.
  An unplanned change in a derived field is not counted when its parent field also
  changed in the same report. It is counted (FAIL) when it moves WITHOUT the parent moving.

Basis: study-aperture assess.py at e7b0bb5, migrate() (def at line 433; line 450 builds the
location list starting from the record's citation, which becomes source S0's location; the
migrations change log quotes each location). The rule declares only that parent, as given.

Read depths stay UNDECLARED. If a derived assessment.sources change carries any source whose
depth is not UNDECLARED on either side, the change is not excused (READ_DEPTH_DECLARED, FAIL):
this rule never fills or accepts filled read depths.

Mechanical only: exact recorded field paths, no semantic judgment, no score.
"""
from copy import deepcopy

RULE_VERSION = "assessor-reliability/derived-fields/1"
DERIVED_FROM = {
    "assessment.sources": ("assessment.citation",),
    "assessment.migrations": ("assessment.citation",),
}
BASIS = ("study-aperture assess.py @ e7b0bb5, migrate(): line 450 starts the location list with "
         "the record's citation, which becomes S0's location; the migrations log quotes it.")
LIMITS = [
    "Declares only assessment.citation as parent, as given by the owner. migrate() also builds "
    "sources from claim/tool/design-check/average `source` strings; those parents are not declared here.",
    "A derived change excused with its parent is NOT_ASSESSED, not PASS: co-movement is not shown to be "
    "caused by the parent, only recorded alongside it.",
    "Read depths are never filled; any declared depth on a derived sources change is counted as FAIL.",
]
OUTCOMES = ("PASS", "FAIL", "UNSCORABLE", "NOT_ASSESSED")


def _covered(path, rule):
    return path == rule or path.startswith(rule + ".")


def _derived_key(field):
    for key in DERIVED_FROM:
        if _covered(field, key):
            return key
    return None


def _counts(outcomes):
    counts = {name: outcomes.count(name) for name in OUTCOMES}
    return {**counts, "denominator": len(outcomes), "scorable_denominator": counts["PASS"] + counts["FAIL"]}


def _declared_depths(value):
    if not isinstance(value, list):
        return []
    return [s.get("depth") for s in value if isinstance(s, dict) and s.get("depth") != "UNDECLARED"]


def apply_derived_rule(report):
    """Return a new report with the derived-field rule applied. `report` is not changed."""
    if not isinstance(report, dict) or report.get("kind") != "perturbation":
        raise ValueError("apply_derived_rule expects a compare_perturbation report")
    out = deepcopy(report)
    changes = out.get("changed_fields", [])
    moved = [c["field"] for c in changes]
    decisions = []
    for change in changes:
        key = _derived_key(change["field"])
        if key is None or change.get("planned"):
            continue
        parents = DERIVED_FROM[key]
        parent_moved = any(_covered(field, parent) for field in moved for parent in parents)
        depths = (_declared_depths(change.get("left")) + _declared_depths(change.get("right"))
                  if key == "assessment.sources" else [])
        if depths:
            change["outcome"], change["classification"] = "FAIL", "READ_DEPTH_DECLARED"
        elif parent_moved:
            change["outcome"], change["classification"] = "NOT_ASSESSED", "DERIVED_WITH_PARENT"
        else:
            change["outcome"], change["classification"] = "FAIL", "DERIVED_FIELD_MOVED_WITHOUT_PARENT"
        change["derived_from"] = list(parents)
        decisions.append({"field": change["field"], "derived_from": list(parents),
                          "parent_moved": parent_moved, "declared_depths": depths,
                          "outcome": change["outcome"], "classification": change["classification"]})
    out["unplanned_changes"] = [c for c in changes if not c.get("planned") and c["outcome"] == "FAIL"]
    out["change_counts"] = _counts([c["outcome"] for c in changes])
    out["derived_rule"] = {"version": RULE_VERSION, "derived_from": {k: list(v) for k, v in DERIVED_FROM.items()},
                           "basis": BASIS, "decisions": decisions, "limits": list(LIMITS),
                           "input_change_counts": report.get("change_counts"),
                           "input_unplanned_fields": sorted(c["field"] for c in report.get("unplanned_changes", []))}
    out["status"] = "MECHANICAL_COMPARISON_ONLY_WITH_DERIVED_RULE"
    return out
