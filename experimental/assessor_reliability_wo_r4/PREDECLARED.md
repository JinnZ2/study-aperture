Status: PROPOSED. Committed before the runner and before any WO-R4 result. Branch only; #27 (experimental/assessor_reliability/) is not edited, main and run_checks.sh are not touched.

# WO-R4: study-aperture #27 schema drift, per field change

Work order WO-R4, 2026-12-03. Owner decision 2026-12-02: hold #27 as a separate independent branch; let evidence decide.

Run by: Perplexity Computer, model Claude Opus 5.5. The work order notes that this is the same model as Claude, so this is NOT a cross-model check. The earlier drift work on #27 (drift arms 52b9af6, factor isolation 9eee85e, derived-field rule, schema-drift fix) was also done by Claude Opus 5.5. An independent reader would have to be a different model.

## Pinned revisions

- Pilot: 28db96f764f68d6ea0db0d575f74fd3a3c8e9735 (tip of #27). Never edited.
- /1: 40d757d, the parent of 255c040, which introduced study-aperture/2.
- /2: e7b0bb5b9b8956e629427cebe69f49e28b8bcd19 (origin/main on 2026-12-03; unchanged since 2026-12-02).
- "Validator at revision R" means the pilot's CORE_FILES (assess.py, TEMPLATE.json, AI_ENTRY_PROMPT.md, CLAUDE.md, cards 00-06), all taken from R. The pilot freezes those files and calls the frozen assess.py check() and incompleteness().

## Item 1: field changes

FIELD_CHANGES.md lists every change from /1 to /2 as added, removed, renamed or semantics changed, each with its assess.py line at e7b0bb5 (and at 40d757d where something was replaced). It is written from `git diff 40d757d e7b0bb5 -- assess.py TEMPLATE.json` and checked by the runner. The runner compares the TEMPLATE.json key paths and the schema docstring key names at the two revisions, so any removal or rename would show up.

## Item 2: runs

- P1, under /1: pilot as-is, validator at 40d757d, in the pilot's own harness. Demo (30 captures) and unit tests (114).
- P2, under /2 in-harness: pilot as-is, validator at e7b0bb5. Records stay /1-shaped because the pilot builds them that way. Demo and unit tests.
- P3, under /2 by projection: each of P1's 30 captured assessment records is passed through e7b0bb5 assess.py migrate() with no declarations, outside the pilot. migrate() is the repository's own /1 -> /2 path, and it leaves every depth UNDECLARED. The projected record is then evaluated two ways:
  - P3h: the pilot's validate_output, unchanged, with the frozen /2 method. The pilot's transport check requires the literal "study-aperture/1", so this records what the unchanged pilot does with a /2 record.
  - P3v: e7b0bb5 check() and incompleteness() on the projected record. The pilot's transport errors are kept, except the single literal line "assessment.schema is not study-aperture/1". This removes the pilot's own hard-coded /1 gate and nothing else. That line is pilot code, not a /2 schema change, and P3h reports it separately.
  - The P3v captures are copies of the P1 capture objects with parsed.assessment replaced by the projected record and validation replaced by the P3v validation. They go through the pilot's own compare_repeats and compare_perturbation, with the same selection the demo uses. Before using that selection on P3v, the runner checks that, applied to the unprojected P1 captures, it reproduces P1's analysis files exactly. If it does not, P3v downstream readings are reported UNSCORABLE.
  - No unit tests are run under P3: projection does not change the pilot's test code, and the tests build their own records.
- P2-x09 (attribution check, not a schema run): P2 with one line of e7b0bb5 assess.py disabled. That line is the rule "graded claim without rests_on" (FIELD_CHANGES CH-09), and it is changed in the throwaway tree only. The purpose is to test whether CH-09 alone accounts for every P1 -> P2 verdict difference other than incompleteness order.

Each in-harness run uses its own throwaway git repository: the pilot tree at 28db96f with the validator files laid over it, then committed, because freeze() reads committed bytes. PYTHONHASHSEED=0.

## Pilot verdicts (the rows compared)

- VR-1: per capture, validation.schema_valid (30 rows).
- VR-2: per capture, validation.invariant_violations and missing_fields, verbatim (30 rows).
- VR-3: per capture, validation.incompleteness as an ordered list (30 rows).
- VR-4: per capture, validation.incompleteness as a set (30 rows).
- VR-5: repeats (analysis/repeats.json): eligible_pair_count, pair_denominator and, per field, the outcome counts and agreement counts.
- VR-6: per perturbation report (10): eligible, reasons, per-field rule counts, change_counts, changed fields, unplanned-change fields.
- VR-7: per unit test (114): pass, or the failure message.

The /2 flags() output (VALID but FLAGGED) is recorded per capture as a separate channel. It is not a pilot verdict, because the pilot never calls flags().
Excluded as non-verdicts: timestamps, hashes, absolute paths, run directories, environment fingerprints. The instructions/freeze hash values differ between P1 and P2 by construction, because the frozen files differ. That difference is reported under CH-18, not as a verdict.

## Item 3: attribution rule (predeclared)

For each verdict row that differs between P1 and P2, or between P1 and P3v (and, separately, P3h), the difference is attributed to the change whose code emits the differing text. The runner holds a fixed map from message pattern to change id (MESSAGE_MAP). If only the order of identical items differs, the difference is attributed to CH-12 (incompleteness blocks). Downstream rows (VR-5, VR-6) are attributed through the capture rows they depend on (eligibility follows schema_valid), or through the field paths that changed (assessment.sources -> CH-01, assessment.migrations -> CH-02, rests_on inside assessment.claims -> CH-03). A unit-test failure is attributed through its assertion message. Any differing row that matches no rule is reported as UNATTRIBUTED, and is never assigned by judgment.

For each change, the answer is YES if at least one verdict row it is attributed to differs, given separately for P2 (in-harness) and P3 (projection). Otherwise it is NO, with the reason: the field or trigger is absent from every pilot record, or the rule fires identically under both revisions. Every YES lists its rows.

The P2-x09 check: if disabling CH-09 alone makes P2 equal to P1 on VR-1, VR-2, VR-4, VR-5, VR-6 and VR-7, the CH-09 attribution for P2 is confirmed by intervention. Otherwise every remaining difference is listed.

## What this will not establish

Constructed fixtures, one copying assessor, no model: no assessor-reliability result. A NO means only that these 30 records and 114 tests never exercise that change. It does not mean the change is harmless for live records. Message-based attribution is a reading of code paths, confirmed by intervention only for CH-09. No judgment is made about which schema is correct, or about how #27 should be fixed.

Agent: Perplexity Computer / Model: Claude Opus 5.5
