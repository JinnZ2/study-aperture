Agent: Perplexity Computer / Model: Claude Opus 5.5
Status: PROPOSED. These are results on constructed fixtures only. They stay on this branch. Recorded 2026-12-02.

# Factor isolation results (SA-SD-GPT-04, WO-P1b)

Null and predictions: NULL.md (b49912f), committed before the runner (second commit) and before these results (this commit).
Data: results/results.json, results/ledger.jsonl (1978 rows, the SA-SD-GPT-01 fields).
Reproduce: python3 experimental/assessor_reliability_factors/run_factors.py --out <fresh dir>
Rebuild from the ledger alone: python3 experimental/assessor_reliability_factors/reconstruct.py

## Reproduction check

- OBSERVED: A0 (v1, s1, src0, und, mig0, t1, p0) reproduces frozen drift arm A at 52b9af6: readings identical, per-claim results identical, unit tests OK in both.
- OBSERVED: B0 (v2, s2, src1, und, mig1, t2, p0) reproduces frozen drift arm B: readings identical, per-claim results identical, 52 unit-test failures in both.
- DERIVED: the seven-factor split is faithful to the bundle it splits, as far as these readings go.
- OBSERVED, run history: two trial runs came before the committed results, and neither was kept. The first had a toggle bug: the reverse F4 arm equalled B0. That was fixed in the runner commit, before any result. The second showed one extra unit-test failure in each baseline (test_fixture_never_reads_source_or_interprets_it_as_code), because my fixture transform read its config file. It now gets the config as a literal written at build time. The committed results come from the third run.

## The A0 to B0 vector (SA-SD-GPT-02)

OBSERVED:
- support_classification_change = 0
- agreement_reading_change = 0
- existing_field_rule_change = 0
- additional_unplanned_field_events = 4
- affected_perturbation_reports = 2
- per_claim_result_change = 0
- eligibility_change = 0
- live_assessor_reliability_change = VOID

This matches GPT-6.2's vector.

## One factor at a time

Each line gives the arm, what moved, and what was observed. "Per claim" is PASS/FAIL out of 30 claims. "Coverage" is field-rule PASS+FAIL over 171 field-rule outcomes. "Events" are unplanned change events.

Forward from A0:
- A+F1 (validator v2): per claim 13 PASS / 17 FAIL; the graded claims fail with "graded ... without naming the sources and depths it rests on". All 10 perturbations are ineligible (captures fail validation). Coverage 0/171 (171 UNSCORABLE). 40 unit-test failures. This equals frozen arm C, as predicted.
- A+F2 (schema identifier /2): 0 PASS / 30 FAIL, "assessment.schema is not study-aperture/1" (harness transport). All 10 perturbations ineligible; coverage 0/171. As predicted.
- A+F3 (sources + rests_on on a /1 record): 30 PASS. The v1 validator accepts the extra keys; the prediction was VOID. Coverage 120/171. Events +2: assessment.sources in metadata_change and source_substitution. No events on assessment.claims from rests_on.
- A+F4 (declared read depth): INCOMPATIBLE by rule, not run. A constructed fixture has no actual read and states no depth, so a declared depth would be a filled value.
- A+F5 (migrations log on a /1 record): 30 PASS; the v1 validator accepts it (prediction VOID). Coverage 120/171. Events +2: assessment.migrations in the same two reports.
- A+F6 (transport accepts only /2): 0 PASS / 30 FAIL, "assessment.schema is not study-aperture/2". All 10 perturbations ineligible; coverage 0/171. As predicted.
- A+F7 (derived-fields/3 rule): nothing to reclassify. Counts unchanged; coverage 120/171. The perturbation reading is formally REJECTED only because the rule adds two count keys (DERIVED_OK = 0, coverage_count) to each change_counts. No outcome moved.

Reverse from B0:
- B-F1 (validator back to v1): no reading changed (all four nulls RETAINED). The v1 validator accepts /2 records with sources, rests_on and migrations. Events stay at 4. The prediction was VOID.
- B-F2 (schema identifier back to /1): 0 PASS / 30 FAIL at transport (t2 wants /2). All 10 perturbations ineligible; coverage 0/171. As predicted.
- B-F3 (sources + rests_on removed): 13 PASS / 17 FAIL; the graded claims fail as in A+F1. All 10 perturbations ineligible, so all 4 events disappear and coverage is 0/171. I predicted that only the 2 sources events would disappear; I did not anticipate that failing captures make every perturbation ineligible. That part of the prediction was wrong.
- B+F4 (declared read depth): INCOMPATIBLE by rule, not run.
- B-F5 (migrations log removed): 30 PASS; coverage 120/171. Events 4 -> 2: the 2 assessment.migrations events disappear and the 2 assessment.sources events stay. As predicted; the prediction was marked thin.
- B-F6 (transport back to /1 only): 0 PASS / 30 FAIL at transport. All 10 perturbations ineligible; coverage 0/171. As predicted.
- B+F7 (derived-fields/3 rule): the 4 FAIL events become DERIVED_OK (DERIVED_WITH_PARENT). Field-rule PASS stays 120, and coverage stays 120/171. The change-event coverage count rises by 4 through DERIVED_OK, never through PASS. As predicted.

## What the factors do (DERIVED from the arms above)

- The 4 additional unplanned field events come from two factors, each contributing 2 in the same two reports (metadata_change, source_substitution):
  - F3 (sources) -> 2 events on assessment.sources;
  - F5 (migration log) -> 2 events on assessment.migrations.
  This is shown in both directions: adding the factor at A adds them, and removing it at B removes them.
- F1 (validator revision) contributes no events. Its only effect is that v2 requires sources and rests_on on graded claims: it rejects records without F3 (A+F1), and accepts records with F3 under either revision (B-F1).
- F2 (schema identifier) and F6 (transport acceptance) contribute no events. They act together: when they disagree, every record fails at the harness before the validator. Moving either alone, in either direction, gives 30/30 FAIL and 0/171 coverage.
- F4 is untested: INCOMPATIBLE by rule in both directions. Whether declared depths would change any reading stays VOID.
- F7 changes classification only. It moves the 4 F3/F5 events from FAIL to DERIVED_OK, and changes no field-rule outcome.
- Support classification never changed in any arm (0 in every vector).
- Agreement changed only in arms where captures fail validation, so the repeats comparison sees invalid captures. That happens in A+F1, A+F2, A+F6, B-F2, B-F3 and B-F6. It is a validity effect, not a change in what the fixtures assert.

## What this does not establish

- The fixtures are constructed: one copying assessor, no model. live_assessor_reliability_change is VOID in every arm.
- Interactions are seen only along the two one-factor paths, from A0 and from B0. No full factorial was run. F2 x F6 is visibly an interaction, and others may exist off these paths.
- No judgment is made about which schema, validator or rule is correct.
- The pilot's frozen CORE_FILES (cards 00-06) were held fixed. Cards 07-10, which are on main, were not varied.

## Deviations from NULL.md (dated notes, NULL.md not edited)

- 2026-12-02: NULL.md calls the reverse F4 arm "B-F4". The runner names it B+F4, because it moves toward "declared". It is the same arm, and it is INCOMPATIBLE by rule.
- 2026-12-02: NULL.md reading 7 writes coverage as (PASS + FAIL + DERIVED_OK) / total. In the data, DERIVED_OK is a change-event outcome, not a field-rule outcome. So results.json reports field-rule coverage (PASS + FAIL over the 171 field-rule outcomes) and a separate change_event_coverage_count (PASS + FAIL + DERIVED_OK over change events). DERIVED_OK is never added to PASS.
