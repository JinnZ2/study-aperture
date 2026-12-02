Status: PROPOSED. Investigation branch for study-aperture #27, which is held as a draft (HELD_AS_BRANCH, WO-P2). Main and run_checks.sh are not touched. Nothing here is a production change.

# Assessor-reliability pilot: schema drift arms

- NULL.md: the null hypothesis, arms, readings and decision rule. Committed first, before any arm code or results.
- arm_b.patch: the only change arm B makes to the pilot. It is applied inside a throwaway repository, never to experimental/assessor_reliability/ on this branch.
- run_arms.py: builds and runs arms A, B and C, then writes results/. Offline and stdlib only. It needs this repository's git history for the pinned revisions 28db96f, 40d757d and e7b0bb5.
- results/: generated output (results.json, per_claim.md, unit_test_failures.md, and the unit-test log for each arm).
- RESULTS.md: the readings A vs B against the predeclared decision rule, with what they do and do not establish.

Reproduce from the repository root:

    python3 experimental/assessor_reliability_drift/run_arms.py --out /tmp/drift-rerun
    diff -r /tmp/drift-rerun experimental/assessor_reliability_drift/results

The runner sets PYTHONHASHSEED=0, because unittest prints set differences in hash order. With that seed fixed, two independent runs produced byte-identical results/ (Python 3.14.8, 2026-12-02).

Agent: Perplexity Computer / Model: Claude Opus 5.5
