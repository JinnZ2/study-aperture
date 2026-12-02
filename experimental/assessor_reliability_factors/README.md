Agent: Perplexity Computer / Model: Claude Opus 5.5
Status: PROPOSED. Branch-only experiment (WO-P1b, SA-SD-GPT-04). Main, run_checks.sh, #27, #43 and #44 are not touched.

# assessor_reliability_factors

This directory takes apart the seven factors that drift arms A and B bundled together, moving one factor at a time from each side.

Read in this order:
1. NULL.md: factors, levels, arms and predictions, committed first (b49912f).
2. run_factors.py: the runner (offline, stdlib, needs this repository's git history).
3. results/results.json: per-arm readings, nulls, vectors (SA-SD-GPT-02) and coverage (SA-SD-GPT-03).
4. results/ledger.jsonl: the raw per-perturbation evidence ledger (SA-SD-GPT-01 fields), one row per arm, perturbation and field path.
5. reconstruct.py: rebuilds coverage and unplanned events from the ledger alone.
6. RESULTS.md: what was observed, what follows, and what it does not establish.

Pins:
- pilot 28db96f
- validators 40d757d (/1) and e7b0bb5 (/2)
- migrate() from e7b0bb5 for every arm
- derived rule ed9f65f (#43, derived-fields/3)
- frozen comparison 52b9af6
