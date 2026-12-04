# Addendum: work to be done

Status: open work list, 2026-10-28. Nothing here is implemented unless its state says so. Items are recorded as gaps on purpose; none of them is resolved by being written down.

States used below: **OPEN** (needs work), **OWNER** (needs the owner's decision before any work), **UNDETERMINED** (not inspected yet; no finding either way), **MEASURED** (inspected; the finding is linked, and follow-ups are separate items).

## A. Translation layer: oral reasoning → English → code

```
oral reasoning ──────────► English ──────────► code
relational, held in        linear; context      closed sets; anything not
context, checked by        moves into           named in advance is invalid
practice over time         footnotes            or dropped

loss 1: who, when, how it was checked    loss 2: early commitment to categories
```

Working rules already in use: leave gaps instead of coining words; keep the shape (relations) when labels aren't ready; mark things as not interpretable at the moment rather than forcing a reading.

| # | Item | State |
|---|---|---|
| A1 | **A third missing-value state.** `UNDECLARED` = no one recorded a value. `UNDETERMINED` = evidence in hand can't decide. Neither covers: *the meaning is held, but can't be carried into this language yet.* Open questions: should records represent this at all, and if so, how, without coining a word for it? Deliberately left unnamed here. | OWNER |
| A2 | **Record translation losses instead of patching them.** Some bugs will turn out to be places where English or code cannot hold what the original reasoning holds. These need a place to be recorded as translation losses (what was lost, at which step), so they stay visible instead of being smoothed over. Where that record lives is undecided. | OPEN |
| A3 | **Closed vocabularies force early commitment.** Every value set in `assess.py` must be fixed in advance. The sentinels (`UNDECLARED`, `UNDETERMINED`, `NODATA`) are a partial workaround. First instances recorded in [examples/reproducibility-model](examples/reproducibility-model/FINDINGS.md) (K1-K3): no publication type for a re-analysis of published data, no measurement grade for a figure computed by the paper but not recomputed, no independence route for a calibration reused as a confirmation. One paper; not yet a survey of the sets. **NO_FIT path, step 1 (2026-11-15):** occurrences logged in [no_fit_log.json](no_fit_log.json) before any new value is added: 8 so far (7 in examples/, 1 cross-repository), each with the observed structure, near-fit values and why each misses, the reason none fits, the value forced into the record, and what forcing loses. States NO_FIT (5), INSUFFICIENT_INFORMATION (2) and UNRESOLVED (1) are kept apart as text; no enum in `assess.py` changes (`tests/test_no_fit_log.py`). | OPEN |
| A4 | **Shape as a carrier.** Relations can be kept without labels (diagrams, graphs, the provenance graph tools). Not yet worked out: how a record holds shape-only content that `check` and `report` can carry without forcing it into words. | OPEN |

A dated [Card 02 framing-provenance case](audits/card02-framing-2026-11-11/README.md) preserves one assessment, the user's self-reported relational standpoint/blind spot, and possible assessor blind spots. It records a proposed relational-frame-to-technical-wording translation loss without establishing its historical cause or generalizing it to a culture/model family. A2 remains OPEN: this case archive does not settle a general translation-ledger architecture, run the multi-model framing probe, change Card 02, or name/resolve A1.

## B. Toolkit

| # | Item | State |
|---|---|---|
| B1 | **Other lab outputs have no import path.** `labref` covers integrity-checker reports only. Criterion-to-conclusion mappings and review results have no structured way into a record. | OPEN |
| B2 | **Free-text guard.** Lab status words typed into `tool --output` are not blocked; CLAUDE.md says to use `labref` instead. Blocking it in code would also reject legitimate notes that mention a lab result. | OWNER |
| B3 | **Review history is protected by convention only.** `reviews/<run>/` and `attempt-NN-*` directories are "preserve unchanged" in CLAUDE.md, but nothing checks it. A hash manifest test (like `vendored/SHA256SUMS`) would enforce it. | OPEN |
| B4 | **Methods referenced but not run:** `presignal_ledger`, `rank_detector`, `grounding-layers` (needs NumPy), `frame_probe`, `observer_position_control`. Their cards describe upstream procedures; none is verified by this toolbox. | OPEN |
| B5 | **The report's incompleteness block under-reports.** It lists UNDETERMINED claims and open decisions, but not IMPOSED grades or UNTESTED claims. In [examples/reproducibility-model](examples/reproducibility-model/FINDINGS.md) (K4) the central claim rests on an IMPOSED input and the headline block does not show it. Changing what counts as incompleteness changes every example report. **Done 2026-11-15 at the owner's direction:** `report` lists UNTESTED, UNDETERMINED, IMPOSED, UNDECLARED, UNDERPOWERED, open decisions, claims on unverified inputs and other incompleteness as separate blocks; items touching a claim marked `--central` are flagged; nothing is totalled; every example report regenerated. reproducibility-model C1 is marked central (K4's "central claim", the paper's headline claim; the assessor's reading). | DONE |
| B6 | **Frozen averages.** A statistical average used as a model input is a snapshot of a flow treated as a constant; it is a valid state only at equilibrium (time average = population average). Enforced in `assess.py average` (see Card 02): population, window and stationarity (`ASSESSED` / `ASSUMED` / `UNASSESSED`) are always declared; with none stated the average is `FROZEN` and claims resting on it cannot be graded `MEASURED_*`; frozen, partial, split, fitted and transferred averages print as incompleteness. Not enforced: whether a stated population or window is honest, or whether every average in a paper was recorded (the assessor has to find them). Worked instance: pi and the mean type II error in [examples/reproducibility-model](examples/reproducibility-model/FINDINGS.md). Related upstream: Simulators `moving-mean-tracker/`, `criteria-drift/`, `category-weld/`. | DONE |
| B7 | **Misses classified before repair (glyph E1-E4).** From Simulators `tools/glyph_reasoning.md` (delivered 2026-10-25): E1 dropped variable, E2 stale conditions, E3 defaulted slot, E4 unchecked observer. Enforced in `assess.py`: `--error-type` on `tool` and `design`, accepted only on a RUN tool or CHECKED design check whose text states the miss; the report lists tags per type and prints untagged entries as unclassified, not clean (Card 06 section 4). Not enforced: whether a tag is the right type (it is the assessor's reading), or whether every miss was tagged. Worked instance: [examples/reproducibility-model](examples/reproducibility-model/report.md) tags E1 (confounding), E3 (pi imposed; calibration set's selection), E4 (calibration reused as confirmation). Those four tags are this assessor's PROPOSED readings. | DONE |

## C. Independence and testing

| # | Item | State |
|---|---|---|
| C1 | **One author across all five upstream repositories; no independent run of this toolkit yet.** This is about the whole toolkit, not only Simulators. All five upstream repositories share one author, so by Card 03 the toolkit's own methods are `SHARED_UPSTREAM`: agreement between them is not independent confirmation (and not evidence against). The cheapest route to an independent test: someone else runs `AI_ENTRY_PROMPT.md` on a paper they chose themselves, and the result is recorded with its independence route. (`examples/reproducibility-model` does not count: the assessor chose the paper.) | OPEN |
| C2 | **Within-run n in Simulators.** A claim that rests on a single simulation run or seed would be `UNDERPOWERED`, and simulations can raise n cheaply (more seeds, parameter sweeps). This is distinct from replication count: every new study starts at one, which is a state, not a defect. Measured 2026-10-28 ([audits/simulators-run-count](audits/simulators-run-count/README.md)): 81% of claims in the 43 candidate folders involve no random draw; 87 rest on one draw; re-drawn at 20 other seeds, 32 hold, 35 keep their direction with a moving magnitude, 12 fail at some seeds (verified), 1 doesn't reproduce at its own seed. Read with C2b: the 67 holding verdicts were not re-verified, and the 173 folders outside the candidate set were not measured. | MEASURED |
| C2a | **Returning the C2 findings to Simulators.** Its `READ_ME_THIS_WAY.md` asks for dated notes beside originals, not overwrites; sent as dated notes in [Simulators PR #250](https://github.com/JinnZ2/Simulators/pull/250) (open; merging is the owner's). Includes one new red by its own `KNOWN_RED.md` protocol (`cooperative-substrate-proof/selftest.py`). | OWNER |
| C2b | **The 67 HOLDS / DIRECTION-HOLDS verdicts in C2 were not independently re-verified.** Verification overturned 13 of 25 first-pass failures, all toward false failure; the same scope errors could widen reported magnitude ranges. | OPEN |
| C3 | **Popularity is not a usable signal here.** Stars and citations measure human attention; this toolkit is read mostly by AIs, which leave no such trace. Usage evidence would need a different channel. Whether and how to collect it is undecided. | OWNER |
| C4 | **In situ learning program not run.** [experimental/in_situ_learning](experimental/in_situ_learning/THEORY.md) proposes a learning loop for AI modelled on an in situ DNP study (protocol L1-L8: external objective, full log, reference probe, re-measured recommendation, second-environment transfer, seeds and a random baseline). Only a constructed toy has run. Cheapest real run: adjust an assessment procedure against records with planted defects, then test on a second known-answer set written by someone else. | OPEN |

C1 note, 2026-12-04 (dated note beside the row; the row and its state are not edited): the route the row names has been run once and the record checks VALID. GPT (OpenAI family; different from the toolkit's authoring models) selected the paper itself, Bastani et al. PNAS 2025, not outcome-blind ([WO-GB1](audits/c1-candidates/2026-12-03_gpt_WO-GB1_bastani.md), "SELF-SELECTED"); ran `AI_ENTRY_PROMPT.md` ([WO-GB2](audits/c1-candidates/2026-12-03_gpt_WO-GB2_bastani.md), Card 08 in [WO-GB3 resend](audits/c1-candidates/2026-12-03_gpt_WO-GB3-resend_bastani.md)); Indus transcribed it into `assess.py` commands. [Rebuild](audits/c1-candidates/2026-12-04_c1_rebuild_T08_RUN/) with T08 RUN: `check` VALID; Indus WO-I8 (2026-12-04) reran it at 88896fd and got byte-identical `assessment.json`, `report.md` and `run_output.txt`. By the row's own words this is evidence the route is DONE once. What it does not settle: the record's own D1 ("Admit this as a C1 independent toolkit run") is left UNRESOLVED by its assessor; selection was not outcome-blind; Card 03 I02 records WO-GB1 and WO-GB2 as one selecting and assessing model, so this is one independent run, not two; the transcription step (Indus) adds a second family but did not assess; [gaps.txt](audits/c1-candidates/2026-12-03_indus_WO-I3_cli) lists fields the CLI could not hold. Changing the State cell is the owner's.

## D. Repository housekeeping

| # | Item | State |
|---|---|---|
| D1 | **CI runs twice per pull-request commit** (push + pull_request triggers). Limiting `push` to `main` in `.github/workflows/checks.yml` is a one-line change. | OPEN |
| D2 | **Merged branches remain on GitHub** (`add-claude-md`, `repo-integrity-ci`, `lab-ref`). Delete them from the Branches page, or enable "Automatically delete head branches" in repository settings. | OWNER |
| D3 | **Discoverability.** AIs don't find repositories on their own yet; a human still points a model at the cards. The README's opening is where adoption starts. | OPEN |
