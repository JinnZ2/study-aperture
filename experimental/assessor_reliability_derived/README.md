Status: PROPOSED. A separate layer for study-aperture #27 (assessor-reliability pilot). The pilot's perturbation specs and comparison code are not edited.

# Derived-field rule for perturbation reports

Rule, from the owner's work order of 2026-12-02: `assessment.sources` and `assessment.migrations` are DERIVED_FROM `assessment.citation`, per assess.py `migrate()`. An unplanned-change check does not count a derived field that moves together with the citation; that change is recorded as NOT_ASSESSED, DERIVED_WITH_PARENT. A derived field that moves while the citation does not is counted as FAIL, DERIVED_FIELD_MOVED_WITHOUT_PARENT.

Read depths stay UNDECLARED, and the record stays FLAGGED under the current validator. This rule never fills a depth. A derived `assessment.sources` change that carries any depth other than UNDECLARED is counted as FAIL, READ_DEPTH_DECLARED.

Use:

    from experimental.assessor_reliability.comparison import compare_perturbation
    from experimental.assessor_reliability_derived.derived import apply_derived_rule
    ruled = apply_derived_rule(compare_perturbation(base, variant, spec))

`apply_derived_rule` returns a new report and leaves its input unchanged. The new report keeps the original counts under `derived_rule.input_change_counts` and `derived_rule.input_unplanned_fields`.

Evidence for the rule: the drift arms on branch perplexity/assessor-pilot/schema-drift-arms (tip 52b9af6, RESULTS.md). In arm B, metadata_change and source_substitution each gained 2 unplanned-change FAILs on these two fields.

Basis: assess.py at e7b0bb5. `def migrate` is at line 433. Line 450 starts the location list with the record's citation, and that becomes source S0's location.

Tests (experimental/assessor_reliability_derived/tests/test_derived.py) run on real `compare_perturbation` output from constructed captures:
- Derived fields moving with the citation are not counted.
- Falsifier: sources moves while the citation does not, which must FAIL.
- A declared read depth is never excused.
- The input report is not mutated.
- Planned and non-derived changes are left untouched.
- Ineligible reports pass through.
- Input that is not a perturbation report is rejected.

Two mutants were checked by hand, without committing them. Excusing a change regardless of the parent fails the falsifier test. Ignoring declared depths fails the depth test.

Limits:
- Only `assessment.citation` is declared as a parent. `migrate()` also builds sources from claim, tool, design-check and average `source` strings; those parents are not declared.
- An excused change is NOT_ASSESSED, not PASS. The rule records that the field moved with its parent; it does not show the parent caused the move.
- No semantic judgment, score, or model-reliability result.

Agent: Perplexity Computer / Model: Claude Opus 5.5
