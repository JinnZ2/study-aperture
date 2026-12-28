"""CC0. Derived-field rule for assessor-reliability perturbation reports. PROPOSED.

Separate, versioned layer over experimental.assessor_reliability.comparison.compare_perturbation.
The pilot's perturbation specs and its comparison code are NOT edited. This module reads a
finished perturbation report and returns a NEW report; the input report is never mutated.

Rule (owner, 2026-12-02, WO for study-aperture #27; parents corrected the same day):
  assessment.sources and assessment.migrations are DERIVED_FROM five parents, as migrate()
  builds them: assessment.citation and the `source` strings of assessment.claims,
  assessment.tools, assessment.design_checks and assessment.averages.
  An unplanned change in a derived field is not counted when a parent moved in the same
  report. It is counted (FAIL) when it moves WITHOUT any parent moving. For the four
  collections, "moved" means the ordered list of their items' `source` strings differs;
  other edits to those collections do not count as a parent move.

Basis: study-aperture assess.py at e7b0bb5, migrate() (def at line 433; lines 450-455 build
the location list: the record's citation first, which becomes S0's location, then each
distinct `source` string of claims, tools, design_checks and averages; the migrations change
log quotes each location).

Correction, 2026-12-02: version 1 of this rule declared only assessment.citation as parent.
That was too narrow: migrate() lines 451-455 also derive sources from the four collections'
`source` strings, so v1 would have counted a legitimate source-string move as a FAIL.

Correction, 2026-12-02 (v3): v1 and v2 recorded an excused derived move as NOT_ASSESSED. That
was wrong: the derivation check runs, so NOT_ASSESSED would count an executed check as unrun
and break the coverage count (SA-SD-GPT-03). PASS would be wrong too, because it would claim the
field content was judged. An excused move is recorded as its own state, DERIVED_OK. It is
counted in coverage (coverage_count) and kept apart from the PASS totals and from
scorable_denominator (PASS + FAIL).

Read depths stay UNDECLARED. If a derived assessment.sources change carries any source whose
depth is not UNDECLARED on either side, the change is not excused (READ_DEPTH_DECLARED, FAIL):
this rule never fills or accepts filled read depths.

Mechanical only: exact recorded field paths, no semantic judgment, no score.
"""
from copy import deepcopy

RULE_VERSION = "assessor-reliability/derived-fields/3"
SOURCE_COLLECTIONS = ("assessment.claims", "assessment.tools", "assessment.design_checks", "assessment.averages")
PARENTS = ("assessment.citation",) + tuple(c + "[].source" for c in SOURCE_COLLECTIONS)
DERIVED_FROM = {
    "assessment.sources": PARENTS,
    "assessment.migrations": PARENTS,
}
BASIS = ("study-aperture assess.py @ e7b0bb5, migrate(): lines 450-455 build the location list from "
         "the record's citation (S0's location) and then the `source` strings of claims, tools, "
         "design_checks and averages; the migrations log quotes each location.")
CORRECTIONS = [
    {"date": "2026-12-02", "from": "assessor-reliability/derived-fields/1",
     "note": "v1 declared only assessment.citation as parent; too narrow, because migrate() "
             "(e7b0bb5 lines 450-455) also derives sources from the `source` strings of claims, "
             "tools, design_checks and averages. v1 would have counted a legitimate source-string "
             "move as FAIL."},
    {"date": "2026-12-02", "from": "assessor-reliability/derived-fields/2",
     "note": "v1/v2 recorded an excused derived move as NOT_ASSESSED, which counts an executed "
             "derivation check as unrun and breaks coverage (SA-SD-GPT-03); PASS would claim the "
             "field content was judged. v3 records it as DERIVED_OK: counted in coverage, kept "
             "apart from PASS and from scorable_denominator."},
]
LIMITS = [
    "Parents are taken from migrate() at e7b0bb5 only. migrate() declarations (read depths with a "
    "verbatim basis) are not parents: this rule never accepts declared depths.",
    "A derived change excused with its parent is DERIVED_OK: the derivation check ran (counted in "
    "coverage_count), but the field content was not judged, so it is never added to PASS or to "
    "scorable_denominator. Co-movement is recorded, not shown to be caused by the parent.",
    "Read depths are never filled; any declared depth on a derived sources change is counted as FAIL.",
]
OUTCOMES = ("PASS", "FAIL", "UNSCORABLE", "NOT_ASSESSED", "DERIVED_OK")


def _covered(path, rule):
    return path == rule or path.startswith(rule + ".")


def _derived_key(field):
    for key in DERIVED_FROM:
        if _covered(field, key):
            return key
    return None


def _counts(outcomes):
    counts = {name: outcomes.count(name) for name in OUTCOMES}
    # scorable_denominator keeps its pilot meaning (PASS + FAIL, judged outcomes only).
    # coverage_count adds DERIVED_OK: every check that executed, judged or derived.
    return {**counts, "denominator": len(outcomes),
            "scorable_denominator": counts["PASS"] + counts["FAIL"],
            "coverage_count": counts["PASS"] + counts["FAIL"] + counts["DERIVED_OK"]}


def _source_strings(value):
    if not isinstance(value, list):
        return value
    return [item.get("source") if isinstance(item, dict) else None for item in value]


def _moved_parents(changes):
    """Parents that moved: the citation, or a collection whose ordered `source` strings differ."""
    moved = []
    for change in changes:
        field = change["field"]
        if _covered(field, "assessment.citation"):
            moved.append("assessment.citation")
        for collection in SOURCE_COLLECTIONS:
            if _covered(field, collection) and (
                    _source_strings(change.get("left")) != _source_strings(change.get("right"))):
                moved.append(collection + "[].source")
    return sorted(set(moved))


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
    moved_parents = _moved_parents(changes)
    decisions = []
    for change in changes:
        key = _derived_key(change["field"])
        if key is None or change.get("planned"):
            continue
        parents = DERIVED_FROM[key]
        moved_here = [parent for parent in moved_parents if parent in parents]
        parent_moved = bool(moved_here)
        depths = (_declared_depths(change.get("left")) + _declared_depths(change.get("right"))
                  if key == "assessment.sources" else [])
        if depths:
            change["outcome"], change["classification"] = "FAIL", "READ_DEPTH_DECLARED"
        elif parent_moved:
            change["outcome"], change["classification"] = "DERIVED_OK", "DERIVED_WITH_PARENT"
        else:
            change["outcome"], change["classification"] = "FAIL", "DERIVED_FIELD_MOVED_WITHOUT_PARENT"
        change["derived_from"] = list(parents)
        decisions.append({"field": change["field"], "derived_from": list(parents),
                          "parent_moved": parent_moved, "moved_parents": moved_here,
                          "declared_depths": depths,
                          "outcome": change["outcome"], "classification": change["classification"]})
    out["unplanned_changes"] = [c for c in changes if not c.get("planned") and c["outcome"] == "FAIL"]
    out["change_counts"] = _counts([c["outcome"] for c in changes])
    out["derived_rule"] = {"version": RULE_VERSION, "derived_from": {k: list(v) for k, v in DERIVED_FROM.items()},
                           "basis": BASIS, "decisions": decisions, "limits": list(LIMITS),
                           "corrections": [dict(c) for c in CORRECTIONS],
                           "input_change_counts": report.get("change_counts"),
                           "input_unplanned_fields": sorted(c["field"] for c in report.get("unplanned_changes", []))}
    out["status"] = "MECHANICAL_COMPARISON_ONLY_WITH_DERIVED_RULE"
    return out
