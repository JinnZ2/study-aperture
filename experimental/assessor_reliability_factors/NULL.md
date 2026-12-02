Agent: Perplexity Computer / Model: Claude Opus 5.5
Status: PROPOSED. This file was committed before any arm code or result existed. Everything here stays on this branch. Main, run_checks.sh, #27 (experimental/assessor-reliability-pilot), #43 and #44 are not touched.

# Factor isolation for the assessor-reliability schema drift (SA-SD-GPT-04)

Work order: WO-P1b, issued by claude (claude-opus-5-5) at the owner's request, JinnZ2/JinnZ2 audit/work-orders/2026-12-02/WO-P1b_factor-isolation.md (branch claude/work-orders/2026-12-02-dispatch, 681726b).

Origin: GPT-6.2's read, filed verbatim at study-aperture perplexity/assessor-pilot/schema-drift-arms, experimental/assessor_reliability_drift/review/ (OPEN_GAPS.md, SA-SD-GPT-04). Its wording: "vary the following conditions independently where technically compatible ... Include both unchanged and deliberately perturbed semantic content. Incompatible combinations should be recorded as such rather than silently excluded. ... Do not modify the current frozen experiment to obtain a different result."

The frozen drift experiment (52b9af6, arms A, B, C) is not changed. This is a new experiment, on a new branch from 28db96f.

## Pinned revisions

- Pilot: 28db96f764f68d6ea0db0d575f74fd3a3c8e9735 (the tip of #27).
- /1 validator: 40d757d (the parent of 255c040, which brought in study-aperture/2).
- /2 validator: e7b0bb5b9b8956e629427cebe69f49e28b8bcd19 (main, 2026-12-02).
- Record transform tool: migrate() from assess.py at e7b0bb5. It is always taken from e7b0bb5, whichever validator an arm uses, so that the record transform is not confounded with the validator under test.
- Derived-field rule: experimental/assessor_reliability_derived/derived.py at ed9f65f (#43, rule assessor-reliability/derived-fields/3).

## Fixed conditions (not varied)

- The pilot's frozen CORE_FILES set (assess.py, TEMPLATE.json, AI_ENTRY_PROMPT.md, CLAUDE.md, cards 00-06), all taken from the arm's validator revision. Cards 07-10 are not added. That would be an eighth factor, outside GPT's list.
- The prompt transport text, which still says "unchanged study-aperture/1". Fixtures never read prompts.
- The demo (run_demo) and the pilot unit tests are run unmodified. Test failures are readings, not repaired.

## Factors and levels

F1 validator revision: v1 = 40d757d core files; v2 = e7b0bb5 core files.

F2 schema representation: the record's `schema` identifier. s1 = "study-aperture/1"; s2 = "study-aperture/2".

F3 source declarations: the `sources` list and each claim's `rests_on`, exactly as migrate() builds them. src0 = absent; src1 = present.

F4 read-depth declarations: und = every depth UNDECLARED (migrate() with no declarations). The level "declared" is INCOMPATIBLE, by rule rather than technically. migrate() accepts a depth only with a basis quote that already appears verbatim in the record. A constructed fixture has no actual read and no stated depth, so a declared depth would be a filled value. It stays VOID and is runnable only on live assessor captures.

F5 migration-log presence: the record's `migrations` list, as migrate() builds it. mig0 = absent; mig1 = present.

F6 harness transport acceptance: the line in harness.validate_output that checks the record schema. t1 = accepts only "study-aperture/1" (as at 28db96f); t2 = accepts only "study-aperture/2" (the arm B patch line).

F7 perturbation-spec revision: p0 = the pilot's compare_perturbation reports as produced; p1 = the same reports passed through #43's apply_derived_rule (derived-fields/3). The pilot's own specs are not edited. p1 is a separate layer, as #43 is.

## Baselines and arms (one factor moved at a time)

Baseline A0: v1, s1, src0, und, mig0, t1, p0. Its readings must equal frozen arm A at 52b9af6.
Baseline B0: v2, s2, src1, und, mig1, t2, p0. Its readings must equal frozen arm B at 52b9af6.
Reproduction check: if A0 or B0 differs from the frozen arm on any reading, the factor split does not reproduce. That is reported first, and the other arms are still reported.

Forward from A0, each arm moves exactly one factor:
- A+F1: v2
- A+F2: s2
- A+F3: src1
- A+F4: declared depth. INCOMPATIBLE (rule; see F4). Not run.
- A+F5: mig1
- A+F6: t2
- A+F7: p1

Reverse from B0, each arm moves exactly one factor back:
- B-F1: v1
- B-F2: s1
- B-F3: src0
- B-F4: declared depth. INCOMPATIBLE (rule; see F4). Not run.
- B-F5: mig0
- B-F6: t1
- B-F7: p1. This moves F7 forward, because p0 is common to both baselines.

A combination counts as technically INCOMPATIBLE only if the arm cannot be built, or if the demo cannot produce readings (an exception). In that case the arm is recorded as INCOMPATIBLE, with the error tail; it is not excluded. A record that is built but rejected by the harness or the validator is a reading (FAIL), not an incompatibility.

Semantic content: the demo already includes unchanged content (25 faithful captures and 2 extra repeat copies) and deliberately perturbed content (3 fault captures and 10 source perturbations). Both are present in every arm.

## Readings (the same in every arm)

1. Per capture and claim: result (validation.schema_valid), reason (violations and missing fields, verbatim), and flags from the arm's validator flags() where it exists.
2. Agreement: analysis/repeats.json, extracted exactly as in the frozen run_arms.py.
3. Perturbation field-rule outcomes: per report, eligible, per-field rule outcome counts, change_counts, changed fields and unplanned-change fields.
4. Unit tests: ran, failures, errors, and failing test ids.
5. Per-perturbation evidence ledger, with GPT's SA-SD-GPT-01 fields, one row per (perturbation, field path) for every selected rule field and every changed field:
   - perturbation identifier
   - base capture identifier
   - perturbed capture identifier
   - field path
   - before value or evidence reference
   - after value or evidence reference
   - applicable rule
   - rule outcome
   - eligibility
   - expected change
   - observed change
   - unplanned-change classification
   - source commit
6. GPT's result vector (SA-SD-GPT-02), against the arm's own baseline:
   - support_classification_change
   - agreement_reading_change
   - existing_field_rule_change
   - additional_unplanned_field_events
   - affected_perturbation_reports
   - live_assessor_reliability_change = VOID (always; there is no live assessor).
7. Coverage (SA-SD-GPT-03), reported apart from outcomes: scorable field-rule outcomes (PASS + FAIL), NOT_ASSESSED, UNSCORABLE, DERIVED_OK (p1 only), and coverage = (PASS + FAIL + DERIVED_OK) / total. NOT_ASSESSED is neither PASS nor FAIL.

Excluded as non-readings: timestamps, hashes, absolute paths, run directories and environment fingerprints.

## Null, per factor

H0-Fk: moving only factor k from its baseline leaves readings 1-4 identical to that baseline's. It is retained per reading if the extracted values are identical, and rejected if they differ, with every differing value listed. Readings 5-7 are reported in full; they are derived views, not separate decisions.

A retained null shows only that these mechanical readings on constructed fixtures did not move when that one factor moved. A rejected null shows only that they moved. Neither is a judgment of which schema is correct, nor of live assessor reliability.

## What I expect if only that factor moves (PROPOSED, written before running)

These are expectations, not results. Where I have not read the code path that decides the outcome, the expectation is VOID.

- A+F1 (v2): the same as frozen arm C, 17 FAIL and 13 PASS. The graded claims fail on the missing rests_on, and there are 40 unit-test failures. Basis: arm C was this configuration.
- A+F2 (s2 on a record with no sources): the harness transport (t1) rejects every record before the validator, so 30/30 FAIL. Perturbation reports become ineligible, and their rule outcomes UNSCORABLE. Basis: the harness line requires "study-aperture/1".
- A+F3 (sources and rests_on on a /1 record): per-claim result under v1 is VOID; I have not read whether the v1 check() rejects unknown keys. If the records validate: +2 unplanned FAIL events on assessment.sources, in metadata_change and source_substitution (the citation moves, and S0's location is the citation), and possibly assessment.claims events from rests_on. Otherwise zero.
- A+F4: INCOMPATIBLE (rule).
- A+F5 (migrations on a /1 record): per-claim result under v1 is VOID. If the records validate: +2 unplanned FAIL events on assessment.migrations, in the same two reports.
- A+F6 (t2 with /1 records): 30/30 FAIL at transport, as in A+F2.
- A+F7 (p1 at A): no change. A records have no sources or migrations fields, so the derived rule has nothing to excuse.
- B-F1 (v1 with /2 records): VOID. I have not read how the v1 check() treats a /2 schema or unknown keys.
- B-F2 (s1 with sources and migrations, t2): 30/30 FAIL at transport.
- B-F3 (no sources or rests_on, /2 identifier, v2): VOID for the exact reason. I expect the graded claims to FAIL (/2 requires sources and rests_on), and the 2 assessment.sources events disappear.
- B-F4: INCOMPATIBLE (rule).
- B-F5 (no migrations log, v2): per-claim results unchanged (I expect v2 not to require migrations; not read, so thin). The 2 assessment.migrations events disappear, leaving 2 unplanned events.
- B-F6 (t1 with /2 records): 30/30 FAIL at transport.
- B-F7 (p1 at B): the 4 unplanned FAIL events become DERIVED_OK, because the citation, a parent, moves in both reports. Field-rule PASS totals do not change. Coverage counts DERIVED_OK; the scorable denominator does not.

## Falsifiers for the design

- A0 or B0 fails to reproduce frozen arm A or B: the factor split is not faithful to the bundle it claims to split.
- A forward and its reverse arm both show no change for a factor, while A0 and B0 differ only in that factor's events: the attribution is wrong.
- Two factors cannot be moved separately without editing pilot code beyond the battery fixture transform and the one harness line. If that happens, the arm is recorded as INCOMPATIBLE, with the reason.
