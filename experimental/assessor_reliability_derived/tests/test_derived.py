"""CONSTRUCTED tests for the derived-field rule; not model or reviewer performance evidence."""
import copy
import json
import unittest

from experimental.assessor_reliability.comparison import compare_perturbation
from experimental.assessor_reliability_derived.derived import apply_derived_rule


def capture(run_id, citation, sources, extra=None):
    """Capture-shaped synthetic record with a /2-shaped assessment (as migrate() writes it)."""
    log = ["schema study-aperture/1 -> study-aperture/2"] + [
        "source " + s["id"] + " added: " + s["location"] + " -> depth " + s["depth"] for s in sources]
    return {
        "schema": "assessor-reliability/capture/1", "run_id": run_id,
        "case_id": "CONSTRUCTED-case", "variant_id": "base", "raw_sha256": "a" * 64,
        "parsed": {
            "assessment": {"schema": "study-aperture/2", "citation": citation,
                           "claims": [{"id": "C1", "support": "SUPPORTED",
                                       "rests_on": [{"source": "S0", "depth": sources[0]["depth"]}]}],
                           "decisions": [], "sources": copy.deepcopy(sources),
                           "migrations": [{"from": "study-aperture/1", "to": "study-aperture/2",
                                           "by": "assess.py migrate", "changes": log}],
                           **copy.deepcopy(extra or {})},
            "evidence": [], "findings": {"scope_state": "UNRESOLVED"},
            "provenance": {"assessor_prior": "UNKNOWN_ORIGIN", "unavailable_information": []}},
        "parse_errors": [],
        "validation": {"schema_valid": True, "invariant_violations": [], "missing_fields": [],
                       "incompleteness": ["CONSTRUCTED unknown retained"]},
        "mechanical": {"interpretation": "NOT_ASSESSED"},
        "provenance": {
            "model": {"name": "CONSTRUCTED-NO-MODEL", "version": "fixture/1"},
            "environment": {"adapter": "CONSTRUCTED-offline"},
            "prompt_sha256": "b" * 64, "instructions_sha256": "c" * 64,
            "source_package_sha256": "d" * 64, "freeze_sha256": "e" * 64,
            "execution": {"errors": [], "retries": 0, "truncated": False, "incomplete": False},
            "supplied_material": [{"source_id": "S1", "sha256": "f" * 64}],
            "retrieved_material": [], "tools": [], "assessor_prior": "UNKNOWN_ORIGIN"},
        "constructed": True}


SPEC = {"base_case_id": "CONSTRUCTED-case", "base_variant_id": "base", "kind": "metadata_change",
        "may_change": ["assessment.citation"], "must_change": [], "invariant": ["findings.scope_state"],
        "unresolved_when": ["Whether the version change matters is not established."],
        "justification": ["CONSTRUCTED version label changed."],
        "limits": ["Exact changes are not a test of interpretation."]}


def pair(base_citation, variant_citation, base_sources, variant_sources,
         base_extra=None, variant_extra=None, spec=None):
    base = capture("base-run", base_citation, base_sources, base_extra)
    variant = capture("variant-run", variant_citation, variant_sources, variant_extra)
    variant["variant_id"] = "metadata_change"
    variant["provenance"]["source_package_sha256"] = "1" * 64
    variant["provenance"]["prompt_sha256"] = "2" * 64
    variant["provenance"]["supplied_material"][0]["sha256"] = "3" * 64
    return compare_perturbation(base, variant, spec or SPEC)


def src(location, depth="UNDECLARED"):
    return [{"id": "S0", "location": location, "depth": depth}]


def by_field(report):
    return {c["field"]: c for c in report["changed_fields"]}


class DerivedFieldRuleTests(unittest.TestCase):
    def test_derived_fields_moving_with_citation_are_not_counted(self):
        report = pair("S1@v1", "S1@v2", src("S1@v1"), src("S1@v2"))
        # Precondition: without the rule these two moves are unplanned FAILs (the drift-arm finding).
        self.assertEqual(sorted(c["field"] for c in report["unplanned_changes"]),
                         ["assessment.migrations", "assessment.sources"])
        ruled = apply_derived_rule(report)
        fields = by_field(ruled)
        for field in ("assessment.sources", "assessment.migrations"):
            self.assertEqual(fields[field]["outcome"], "DERIVED_OK")
            self.assertEqual(fields[field]["classification"], "DERIVED_WITH_PARENT")
        self.assertEqual(ruled["unplanned_changes"], [])
        self.assertEqual(ruled["change_counts"]["FAIL"], 0)

    def test_excused_move_reads_derived_ok_and_increments_coverage_not_pass(self):
        # Added 2026-12-02 (v3): an excused derived move is its own state. The derivation check
        # ran, so it counts in coverage; the field content was not judged, so it is not a PASS.
        report = pair("S1@v1", "S1@v2", src("S1@v1"), src("S1@v2"))
        before = report["change_counts"]
        ruled = apply_derived_rule(report)
        after = ruled["change_counts"]
        excused = [c for c in ruled["changed_fields"] if c["outcome"] == "DERIVED_OK"]
        self.assertEqual(sorted(c["field"] for c in excused), ["assessment.migrations", "assessment.sources"])
        self.assertEqual(after["DERIVED_OK"], 2)
        self.assertEqual(after["PASS"], before["PASS"])                  # not added to PASS
        self.assertEqual(after["NOT_ASSESSED"], before["NOT_ASSESSED"])  # not counted as unrun
        self.assertEqual(after["scorable_denominator"], after["PASS"] + after["FAIL"])
        self.assertEqual(after["coverage_count"], after["scorable_denominator"] + 2)
        self.assertEqual(after["denominator"], before["denominator"])
        self.assertEqual(ruled["fields"], report["fields"])               # field-rule totals untouched

    def test_falsifier_sources_moves_without_citation_fails(self):
        report = pair("S1@v1", "S1@v1", src("S1@v1"), src("S1@vX"))
        fields = by_field(report)
        self.assertNotIn("assessment.citation", fields)
        ruled = apply_derived_rule(report)
        change = by_field(ruled)["assessment.sources"]
        self.assertEqual(change["outcome"], "FAIL")
        self.assertEqual(change["classification"], "DERIVED_FIELD_MOVED_WITHOUT_PARENT")
        self.assertIn("assessment.sources", [c["field"] for c in ruled["unplanned_changes"]])
        self.assertGreaterEqual(ruled["change_counts"]["FAIL"], 1)

    def test_collection_source_string_move_without_citation_is_not_counted(self):
        # Added 2026-12-02 with the parent correction: migrate() also builds sources from the
        # `source` strings of claims, tools, design_checks and averages (e7b0bb5 lines 450-455).
        for collection, item in (("claims", {"id": "C2", "text": "t", "support": "UNDETERMINED"}),
                                 ("tools", {"id": "T1", "card": "03", "state": "RUN"}),
                                 ("design_checks", {"check": "confounding", "state": "CHECKED"}),
                                 ("averages", {"id": "A1", "text": "t"})):
            with self.subTest(collection=collection):
                key = "assessment." + collection
                left = {collection: [dict(item, source="https://example.invalid/one")]}
                right = {collection: [dict(item, source="https://example.invalid/two")]}
                if collection == "claims":
                    # Keep C1 from the helper; the extra claim carries the moved source string.
                    base_claims = [{"id": "C1", "support": "SUPPORTED",
                                    "rests_on": [{"source": "S0", "depth": "UNDECLARED"}]}]
                    left = {"claims": base_claims + left["claims"]}
                    right = {"claims": base_claims + right["claims"]}
                spec = dict(SPEC, may_change=["assessment.citation", key])
                report = pair("S1@v1", "S1@v1",
                              src("S1@v1") + [{"id": "S1", "location": "https://example.invalid/one", "depth": "UNDECLARED"}],
                              src("S1@v1") + [{"id": "S1", "location": "https://example.invalid/two", "depth": "UNDECLARED"}],
                              left, right, spec)
                fields = by_field(report)
                self.assertNotIn("assessment.citation", fields)
                self.assertIn("assessment.sources", [c["field"] for c in report["unplanned_changes"]])
                ruled = apply_derived_rule(report)
                change = by_field(ruled)["assessment.sources"]
                self.assertEqual(change["outcome"], "DERIVED_OK")
                self.assertEqual(change["classification"], "DERIVED_WITH_PARENT")
                decision = next(d for d in ruled["derived_rule"]["decisions"] if d["field"] == "assessment.sources")
                self.assertEqual(decision["moved_parents"], [key + "[].source"])
                self.assertEqual(ruled["unplanned_changes"], [])

    def test_falsifier_collection_edit_without_source_string_move_fails(self):
        # A claims edit that leaves every `source` string unchanged is not a parent move.
        left = {"claims": [{"id": "C1", "text": "one", "support": "SUPPORTED", "source": "https://example.invalid/one"}]}
        right = {"claims": [{"id": "C1", "text": "two", "support": "SUPPORTED", "source": "https://example.invalid/one"}]}
        spec = dict(SPEC, may_change=["assessment.citation", "assessment.claims"])
        report = pair("S1@v1", "S1@v1", src("S1@v1"), src("S1@vX"), left, right, spec)
        self.assertIn("assessment.claims", by_field(report))
        change = by_field(apply_derived_rule(report))["assessment.sources"]
        self.assertEqual(change["outcome"], "FAIL")
        self.assertEqual(change["classification"], "DERIVED_FIELD_MOVED_WITHOUT_PARENT")

    def test_declared_read_depth_is_never_excused(self):
        report = pair("S1@v1", "S1@v2", src("S1@v1"), src("S1@v2", depth="FULL_TEXT"))
        change = by_field(apply_derived_rule(report))["assessment.sources"]
        self.assertEqual(change["outcome"], "FAIL")
        self.assertEqual(change["classification"], "READ_DEPTH_DECLARED")

    def test_input_report_is_not_mutated(self):
        report = pair("S1@v1", "S1@v2", src("S1@v1"), src("S1@v2"))
        before = json.dumps(report, sort_keys=True)
        ruled = apply_derived_rule(report)
        self.assertEqual(json.dumps(report, sort_keys=True), before)
        self.assertEqual(ruled["derived_rule"]["input_change_counts"], report["change_counts"])

    def test_planned_and_non_derived_changes_are_untouched(self):
        report = pair("S1@v1", "S1@v2", src("S1@v1"), src("S1@v2"))
        ruled = apply_derived_rule(report)
        before, after = by_field(report), by_field(ruled)
        self.assertEqual(after["assessment.citation"]["outcome"], before["assessment.citation"]["outcome"])
        self.assertEqual(after["assessment.citation"]["classification"], before["assessment.citation"]["classification"])
        self.assertEqual(ruled["fields"], report["fields"])

    def test_ineligible_report_passes_through_without_counting(self):
        base = capture("base-run", "S1@v1", src("S1@v1"))
        variant = capture("variant-run", "S1@v2", src("S1@v2"))
        variant["validation"]["schema_valid"] = False
        report = compare_perturbation(base, variant, SPEC)
        self.assertFalse(report["eligible"])
        ruled = apply_derived_rule(report)
        self.assertEqual(ruled["changed_fields"], [])
        self.assertEqual(ruled["derived_rule"]["decisions"], [])

    def test_rejects_non_perturbation_input(self):
        with self.assertRaises(ValueError):
            apply_derived_rule({"kind": "repeats"})


if __name__ == "__main__":
    unittest.main()
