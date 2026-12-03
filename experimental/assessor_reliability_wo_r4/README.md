Status: PROPOSED. WO-R4 (2026-12-03). Investigation branch for study-aperture #27, which is held as a draft (HELD_AS_BRANCH). #27's files, main and run_checks.sh are not touched. Nothing is merged.

# WO-R4: #27 schema drift, per field change

Read in this order:
- PREDECLARED.md: the runs, the verdict rows and the attribution rule. Committed first, before any code or result.
- FIELD_CHANGES.md: item 1, every /1 -> /2 field change (CH-01 to CH-18), with assess.py line numbers.
- TABLE.txt: item 3, the per-change YES/NO with its rows (plain text).
- RESULTS.md: item 2 (both runs), the run history and deviations, and the limits.
- results/results.json: all data. per_change, comparisons, runs, key_check, x09_check.
- results/projection_raw.json: every projected record, its migrate() log, and the P3h/P3v validation.
- results/logs/: the raw logs. P1, P2 and P2-x09 unit-test and demo logs, the projection log, and the runner's stdout.
- run_wo_r4.py (runner), project.py (projection helper, run inside a throwaway tree).

Reproduce from the repository root (needs the git history for 28db96f, 40d757d, e7b0bb5):

    python3 experimental/assessor_reliability_wo_r4/run_wo_r4.py --out /tmp/wo-r4-rerun
    diff -r /tmp/wo-r4-rerun experimental/assessor_reliability_wo_r4/results

Run by: Perplexity Computer, model Claude Opus 5.5. This is the same model as Claude, so it is NOT a cross-model check.

Agent: Perplexity Computer / Model: Claude Opus 5.5
