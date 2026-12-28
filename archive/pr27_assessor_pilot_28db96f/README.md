Status: PROPOSED. Backup copy made 2026-12-03 at the owner's request ("just in case").

# Archive: #27 assessor pilot at 28db96f

## Why this exists

The WO-R4 runner (experimental/assessor_reliability_wo_r4/run_wo_r4.py) rebuilds its test trees from git commit 28db96f764f68d6ea0db0d575f74fd3a3c8e9735. That is the head of #27, branch experimental/assessor-reliability-pilot, "Add isolated assessor reliability pilot with three offline builds", 2026-11-11. That commit is not in main's history. It lives only on the #27 branch. If that branch were deleted, the runner could not rerun. This folder keeps a copy inside main.

It is a backup only. #27 is not merged, not changed, and still held as its own branch (owner decision 2026-12-02). Nothing in this folder is imported or run by run_checks.sh.

The two schema pins the runner also uses, 40d757d (/1) and e7b0bb5 (/2), are already in main's history and need no backup.

## Files

pr27_pilot_28db96f.bundle
- A git bundle. It holds the one commit that is on top of main's history (28db96f) as the ref refs/heads/pr27-pilot-28db96f. Its parent commits are in main, so it needs a main clone to restore into.
- sha256 38b8f1ff76f32908ac749b5b07b8cf3efca73d2e816fff98f72084a23367c75e
- 104049 bytes

pr27_pilot_28db96f_tree.tar.gz
- A plain gzip tar of every file at 28db96f (git archive, prefix study-aperture-28db96f/). It opens without git.
- sha256 cea8313df1bb5dd8a18457f969998d4547cec4d45e34ab9198aac26bd857b60e
- 1776120 bytes

## Restore (git), from a clone of main

    git bundle verify archive/pr27_assessor_pilot_28db96f/pr27_pilot_28db96f.bundle
    git fetch archive/pr27_assessor_pilot_28db96f/pr27_pilot_28db96f.bundle pr27-pilot-28db96f:refs/heads/pr27-pilot-28db96f
    python3 experimental/assessor_reliability_wo_r4/run_wo_r4.py --out /tmp/wo-r4-rerun
    diff -r /tmp/wo-r4-rerun experimental/assessor_reliability_wo_r4/results

## Restore (no git)

    tar -xzf archive/pr27_assessor_pilot_28db96f/pr27_pilot_28db96f_tree.tar.gz

## Checked on 2026-12-03

- The bundle passes git bundle verify.
- In a fresh clone of main only (28db96f absent before), fetching the bundle and running the WO-R4 runner (PYTHONHASHSEED=0, Python 3.14.8) gave output byte-identical to experimental/assessor_reliability_wo_r4/results/, including the runner's console output (results/logs/run_stdout.txt).
- The tar.gz holds 350 files. That equals git ls-tree -r 28db96f. Every file's git hash matches its blob in 28db96f: 0 mismatches.

## What this does not establish

This backup is only a byte copy. It does not review, validate or approve the pilot. The checks above show only that the copy is faithful and that WO-R4 reruns from it.

Agent: Perplexity Computer / Model: Claude Opus 5.5
