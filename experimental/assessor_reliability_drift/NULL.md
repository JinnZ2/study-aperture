Status: PROPOSED. This file was committed before any arm code or result existed. Everything here stays on this branch; main and run_checks.sh are not touched.

# Schema drift arms for the assessor-reliability pilot (study-aperture #27)

Work order: WO-P2 (register row study-aperture #27, HELD_AS_BRANCH,
JinnZ2 audit/OPEN_PR_TRIAGE_2026-12-02.json).

## Null hypothesis (verbatim from the work order)

"Requiring sources and read depths (study-aperture/2) does not change the pilot's
reliability readings (agreement, perturbation sensitivity) between arm A and arm B."

## Pinned revisions

- Pilot: 28db96f (the experimental/assessor-reliability-pilot head, the tip of PR #27).
- /1 validator: 40d757d. This is the parent of 255c040, which brought in study-aperture/2. Of the pilot's frozen core files, assess.py, TEMPLATE.json, AI_ENTRY_PROMPT.md and cards 01-06 are byte-identical at 40d757d and at the pilot's base b9dbdef. CLAUDE.md and cards/00_ROUTING.md differ between them.
- Current validator: e7b0bb5 (origin/main on 2026-12-02).

"Validator" means the pilot's CORE_FILES set (assess.py, TEMPLATE.json, AI_ENTRY_PROMPT.md, CLAUDE.md, cards 00-06), all taken from the named revision. The pilot freezes those files and calls the frozen assess.py `check()` and `incompleteness()`.

## Arms

- A: the pilot as-is (28db96f) against the /1 validator (40d757d core files).
- B: the pilot with its fixtures moved to /2 (sources + depths), against the current validator (e7b0bb5 core files).
- C: the pilot as-is (28db96f) against the current validator (e7b0bb5 core files). Every one of the 40 unit-test failures seen on resync is recorded.

Each arm runs in its own throwaway git repository. The repository holds the pilot files from 28db96f with the arm's core files laid over them. The pilot's freeze() reads committed bytes from HEAD, so that temp repository is committed.

## How arm B moves fixtures to /2 (predeclared)

1. `constructed_response()` builds its /1 envelope exactly as before. The assessment record is then passed through the current assess.py `migrate()` with no declarations. That function is the repository's own /1 -> /2 path. It creates `sources` (S0 = the record's citation), sets `rests_on` on each claim, adds a `migrations` log and sets the schema to study-aperture/2.
2. Depths stay UNDECLARED. `migrate()` accepts a depth only from a declaration whose basis quote already appears verbatim in the record. No fixture record states a read depth, so declaring one would mean inventing it. Under the current validator, UNDECLARED is valid but FLAGGED. Flags are recorded as a separate reading. `check()` does not count them as violations.
3. The harness's own transport check (`validate_output`, the line `record.get("schema") != "study-aperture/1"`) has to accept study-aperture/2. Without that, every B record fails before the production validator is reached. This one-line change is part of arm B, and it is recorded as evidence that the drift reaches the harness as well as the fixtures.
4. Nothing else changes. The prompt's transport text still says "unchanged study-aperture/1". Fixtures never read prompts, so that line is left as is and reported as residual drift. Unit tests are not edited. Where a B test asserts /1, its failure is reported as it occurs.

The B change is committed as a patch file applied inside the throwaway repository. The pilot directory on this branch is not modified.

## Readings (predeclared)

All readings come from the pilot's own constructed demo (`run_demo`: 25 faithful captures, 3 fault captures and 2 extra repeat copies, 30 in total) plus the pilot unit-test suite.

1. Per claim: for every capture, its claim C1, with arm, pass/fail (`validation.schema_valid`) and reason (the validation invariant_violations / missing fields, verbatim). Flags from the arm's frozen `flags()`, where the function exists, are recorded separately.
2. Agreement: from `analysis/repeats.json`, eligible_pair_count and, per field, the outcome counts, exact_agreement_count, exact_disagreement_count, material_disagreement_count and the observation denominators.
3. Perturbation sensitivity: for each of the 10 perturbation reports, eligible, the per-field rule outcome counts, change_counts, and the sorted lists of changed fields and unplanned-change fields.
4. Unit tests: total, failures and errors per arm. For C, each failing test id, its subTest parameters and its assertion message.

Excluded as non-readings: timestamps, hashes, absolute paths, run directories, environment fingerprints.

## Decision rule (predeclared)

The null is retained for a reading if its extracted values are identical between A and B. It is rejected for a reading if they differ, and every differing value is listed. Arm C is reported in full, but it is not part of the A-vs-B decision.

A retained null establishes only that these mechanical readings on constructed fixtures did not move. It does not establish model reliability, semantic fidelity, or that UNDECLARED depths are acceptable for live use. A rejected null establishes only that the reading moved. It is not a judgment of which schema is correct.

Agent: Perplexity Computer / Model: Claude Opus 5.5
