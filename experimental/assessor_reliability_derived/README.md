Status: PROPOSED. A separate layer for study-aperture #27 (assessor-reliability pilot). The pilot's perturbation specs and comparison code are not edited.

# Derived-field rule for perturbation reports

Rule v1 (too narrow; see the correction dated 2026-12-02 below), from the owner's work order of 2026-12-02: `assessment.sources` and `assessment.migrations` are DERIVED_FROM `assessment.citation`, per assess.py `migrate()`. An unplanned-change check does not count a derived field that moves together with the citation; that change is recorded as NOT_ASSESSED, DERIVED_WITH_PARENT. A derived field that moves while the citation does not is counted as FAIL, DERIVED_FIELD_MOVED_WITHOUT_PARENT.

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

## Correction, 2026-12-02 (rule v2)

Version 1 declared only `assessment.citation` as a parent, and that was too narrow. In assess.py at e7b0bb5, `migrate()` (lines 450-455) builds the location list from the citation and then from every distinct `source` string of claims, tools, design_checks and averages. `assessment.sources` and its `migrations` log therefore move when any of those strings moves. Under v1, a legitimate source-string move with an unchanged citation would have been counted as an unplanned FAIL. The v1 limit above already named this gap. Claude raised the correction (relayed by the user) on 2026-12-02.

Version 2 (`assessor-reliability/derived-fields/2`) declares five parents for both derived fields:
- `assessment.citation`
- `assessment.claims[].source`
- `assessment.tools[].source`
- `assessment.design_checks[].source`
- `assessment.averages[].source`

For the four collections, a parent counts as moved only when the ordered list of the items' `source` strings differs. Any other edit to a collection is not a parent move. Each decision records which parents moved. Read depths still stay UNDECLARED and are never filled.

Tests added in v2:
- A `source` string moves in each of the four collections while the citation does not, and the change is NOT counted (NOT_ASSESSED, DERIVED_WITH_PARENT).
- Falsifier: a claims edit leaves every `source` string unchanged while sources moves, so it is FAIL.
- The original falsifier stays: sources moves with no parent moving, so it is FAIL.

Checked by hand, without committing either version: the v1 module fails the new collection test in all 4 subtests, and a v2 mutant that treats any collection edit as a parent move fails the new falsifier.

The v1 limit "Declares only assessment.citation as parent ..." is replaced in code by the v2 limits. v1 stays in the PR history (commit 28af8d7).

## Correction, 2026-12-02 (rule v3): DERIVED_OK

Versions 1 and 2 recorded an excused derived move (a derived field that moved with a parent) as NOT_ASSESSED. That was wrong, and so was PASS:
- NOT_ASSESSED counts an executed check as unrun. The derivation check does run, so NOT_ASSESSED would break the coverage count that SA-SD-GPT-03 asks for.
- PASS would claim the field content was judged, and it was not.

Version 3 (`assessor-reliability/derived-fields/3`) records an excused move as its own state, DERIVED_OK. Claude made this call (relayed by the user) on 2026-12-02. In `change_counts`:
- `DERIVED_OK` counts the excused moves.
- `coverage_count` is PASS + FAIL + DERIVED_OK, meaning every check that executed.
- `scorable_denominator` keeps its pilot meaning, PASS + FAIL, so DERIVED_OK stays out of the PASS totals.
- The field-rule outcomes in `fields` are not touched.

The earlier text in this README that says "NOT_ASSESSED, DERIVED_WITH_PARENT" describes v1 and v2. In v3 the classification is still DERIVED_WITH_PARENT, and the outcome is DERIVED_OK.

Test added: `test_excused_move_reads_derived_ok_and_increments_coverage_not_pass`. It checks five things:
- The two excused moves read DERIVED_OK.
- PASS and NOT_ASSESSED are unchanged from the input report.
- `coverage_count` equals `scorable_denominator` + 2.
- The denominator is unchanged.
- The field-rule outcomes are unchanged.

Checked by hand, without committing either version: recording an excused move as NOT_ASSESSED, or as PASS, fails this test and the existing move-with-parent tests (6 failures each).

Agent: Perplexity Computer / Model: Claude Opus 5.5
