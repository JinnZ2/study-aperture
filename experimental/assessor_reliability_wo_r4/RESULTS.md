Status: PROPOSED. WO-R4 results, 2026-12-03. Constructed fixtures only. Branch only; #27 is not edited and nothing is merged.
Run by: Perplexity Computer, model Claude Opus 5.5. That is the same model as Claude, so this is NOT a cross-model check.
Numbers below are copied from results/results.json (run_wo_r4.py, Python 3.14.8, PYTHONHASHSEED=0). Two independent runs gave byte-identical results/.

# WO-R4: #27 under /1 and /2, per field change

## Item 1: field changes

FIELD_CHANGES.md: 18 changes (CH-01 to CH-18): 7 added, 0 removed, 0 renamed, 1 value change (schema), 9 semantics changes, and 1 non-field change inside the frozen files (CH-18). The mechanical key check is in results/results.json under key_check:
- TEMPLATE.json key paths: 0 removed, 11 added (all under sources, claims[].rests_on, or the two glossary entries).
- Schema docstring keys: 0 removed, 22 added.

## Item 2: the pilot under /1 and under /2

- P1, /1 (validator 40d757d): 30 of 30 captures schema-valid. Unit tests: 114 run, OK. Repeats: 3 of 3 eligible pairs. Perturbation reports: 10 of 10 eligible.
- P2, /2 in-harness (validator e7b0bb5, pilot unchanged): 13 of 30 valid. The 17 graded captures fail with "claim C1: graded (...) without naming the sources and depths it rests on". Unit tests: 114 run, 40 failures. Repeats: 0 of 3 eligible pairs. Perturbation reports: 0 of 10 eligible.
- P3v, /2 by projection (P1 records through e7b0bb5 migrate(), validator e7b0bb5, the pilot's /1 transport line set aside): 30 of 30 valid. Repeats: 3 of 3, every agreement value identical to P1. Perturbation reports: 10 of 10 eligible. 8 are identical to P1; 2 differ (metadata_change, source_substitution), each with 2 extra unplanned FAIL events on assessment.sources and assessment.migrations. Incompleteness: every capture gains "source S0: read depth UNDECLARED" and "claim C1: rests on S0 UNDECLARED", and the list order changes. flags(): 17 of 30 FLAGGED (graded on UNDECLARED depth).
- P3h, /2 by projection through the pilot's unchanged validate_output: 0 of 30 valid, every one with "assessment.schema is not study-aperture/1". The pilot's transport gate stops before the validator.
- The P3 downstream selection was checked first: applied to the unprojected P1 captures, it reproduces P1's own repeats and perturbation readings exactly (projection_selection_reproduces_P1: true).
- These match the earlier drift arms at 52b9af6: P1 = arm A, P2 = arm C, and P3v's perturbation differences = arm B's. Those arms were built differently (arm B patched the harness in a throwaway tree; P3 does not run the harness on /2 records).

## Item 3: per change

TABLE.txt gives YES/NO with the rows. In short:
- Alters a verdict in-harness (P2): CH-09 (85 rows: 17 validity, 17 violation, 1 repeats, 10 perturbation, 40 unit tests) and CH-12 (30 incompleteness orderings, no downstream effect).
- Alters a verdict under projection (P3v): CH-01 and CH-02 (the 2 perturbation reports), CH-12 (30 orderings) and CH-15 (30 incompleteness sets).
- Through the pilot's own gate (P3h): CH-08 meets the pilot's hard-coded /1 check (120 rows).
- NO under every run: CH-03, CH-04, CH-05, CH-06, CH-07, CH-10, CH-11 (as a pilot verdict), CH-13, CH-14, CH-16, CH-17, CH-18. The reason for each NO is in TABLE.txt: the field or trigger is absent from every pilot record, or the code is never called by the pilot.
- Intervention P2-x09 disables the one CH-09 line in a throwaway /2 tree. P2 then equals P1 on VR-1, VR-2, VR-4, VR-5, VR-6 and VR-7. Only the VR-3 ordering (CH-12) is left. So, in-harness, CH-09 alone moves every validity, comparison and unit-test verdict.
- Unattributed rows: 0 in every comparison.

## Run history and deviations (dated notes; PREDECLARED.md not edited)

- 2026-12-03: three trial runs came before the committed results. They were not kept. All three gave the same run outcomes (P1 30 valid / OK; P2 13 valid / 40 failures; P2-x09 30 valid / OK; P3v 30 valid; P3h 0 valid). Only the attribution step changed between them:
  - Trial 1 attributed the P2 perturbation rows to CH-03 as well as CH-09. Cause: assessment.claims is in P1's own changed-field list, and it "disappears" when a P2 report goes ineligible. Fix: field-path attribution counts only paths that newly appear or disappear, and only when the report is eligible in both runs.
  - Trial 1 also left 60 P3h incompleteness rows UNATTRIBUTED. Their incompleteness is empty because the pilot's shape_ok gate skips the frozen validator. Fix (a deviation from the predeclared rule, which did not foresee this case): when the other run's violations contain the pilot's /1 transport line and its incompleteness is empty, the incompleteness difference is attributed to PILOT-TRANSPORT x CH-08.
  - Trial 2 still showed the CH-03 row, until the eligible-in-both condition was added in trial 3.
  - The P2-x09 rule that attributes the one message-less unit test ("False is not true") by intervention was added after trial 1. It implements the predeclared purpose of P2-x09. The message attribution, UNATTRIBUTED, is kept beside it in results.json.
- 2026-12-03: FIELD_CHANGES.md first paragraph said 15a0e92 touches records only. It also adds tool.notes (CH-07). A dated note in that file corrects it. The change list itself did not change.

## What this establishes and what it does not

It establishes, on 30 constructed captures and 114 unit tests, which of the 18 /1 -> /2 changes reach a pilot verdict.
- In-harness, only the graded-claim rests_on rule (CH-09) changes validity and every downstream reading, confirmed by intervention. The block reordering (CH-12) changes only list order.
- Under projection, the new sources and migrations fields (CH-01, CH-02) add unplanned events in two perturbation reports. The new source-depth incompleteness items (CH-15) appear on every capture.

It does not establish any assessor-reliability, semantic-fidelity or reviewer result. A NO does not make a change harmless for live records; it shows only that these fixtures never exercise it. Projection uses the repository's own migrate() with every depth UNDECLARED; declared depths stay untested. Nothing here says which schema is right, or which fix #27 should take. Every earlier #27 drift study and this one were run by the same model (Claude Opus 5.5). An independent reading needs a different model.

Agent: Perplexity Computer / Model: Claude Opus 5.5

## Dated note, 2026-12-03 (move to main)

At the owner's request, these results land on main without the #27 pilot (the earlier draft, #47, was cut from 28db96f and would have carried #27 and its run_checks.sh line into main). The runner already builds its trees from git history (git archive 28db96f), but project.py imported the pilot at module level, so run_wo_r4.py failed on a main checkout. Those imports now happen only when project.py runs as a script inside the throwaway tree. No result changed: a rerun from the main-based branch is byte-identical to results/ (run_stdout.txt is the runner's captured console output and matches it too). Reproducing needs 28db96f in the local object store (it is on origin as the #27 branch, experimental/assessor-reliability-pilot).
