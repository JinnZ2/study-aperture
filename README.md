> Read first: [READING_PROTOCOL.md](READING_PROTOCOL.md) (how to read this repo).
> Map, not prescription. Errors are data. Check it. Built for the need, revisable.

# study-aperture

A ready-to-use toolbox for AI-assisted assessment of any study or publication — reasoning tools, a record format, and a report generator that keeps incompleteness visible.

In plain words: when you (or an AI) read a paper, this toolbox makes the record say what was read, how deeply, what each claim rests on, and which numbers were measured versus assumed. `assess.py` refuses to write a record that skips those declarations, and the report prints what is missing before what is supported. It gives no quality score and no verdict on whether the paper is right.

Try it (Python 3, nothing to install):

```sh
python3 assess.py selftest
./run_checks.sh                                              # every check; ends ALL CHECKS PASSED
python3 assess.py report --file examples/power-pose/assessment.json
```

Before relying on a summary of this repository, read [READING_NOTES.md](READING_NOTES.md): it lists misreads a careful outside reader has already made, and a short glossary.

Built from five CC0 repositories by JinnZ2, distilled into one portable layer:

- [Simulators](https://github.com/JinnZ2/Simulators) (`0655e8b`) — grounding layers, agreement-independence tools, conditional claims, term-drift
- [method-layer](https://github.com/JinnZ2/method-layer) (`365669b`) — branch sets, preference-free ranking, the register map
- [drift-archive-audit](https://github.com/JinnZ2/drift-archive-audit) (`3d403a1`) — target/rendering split, the DECLINED register
- [decision-aperture](https://github.com/JinnZ2/decision-aperture) (`5f8d316`) — assessment frames, the decision ledger
- [chain-position-detectability](https://github.com/JinnZ2/chain-position-detectability) (`86cfb2b`) — OBSERVED/DERIVED/PROPOSED labeling, assumed stabilities

## What this is

- A set of **method cards** (reasoning tools), each with provenance, procedure, outputs, and limits
- A **record format + validator + report generator** (`assess.py`, Python 3 stdlib only, no dependencies, no network)
- Three **vendored upstream tools** from Simulators (`0655e8b`, SHA-256 pinned) with their selftests intact, plus one toolbox-written adapter, `safe_provenance.py`. The other four upstream repositories are pinned by commit above, not vendored or hashed
- A **worked example** on a real contested literature, plus failure-mode examples
- An **AI entry prompt** so the toolbox works with any LLM, no Python needed

## What this is not

- Not a judge of scientific validity. It routes, records, and keeps incompleteness visible.
- Not a universal quality score. Confidence in claims stays separate from whether claims justify action.
- Not a replacement for ordinary study-design checks — confounding, selection, measurement validity, uncertainty, multiplicity, missing data, preregistration. Cards run **on top of** those, not instead of them.

## Quick start

```sh
python3 assess.py init --file s.json --title "Carney et al. 2010" --type EMPIRICAL
python3 assess.py source --file s.json --id S1 --location "<url>" --depth FULL_TEXT --detail "Methods, Results"   # every source carries its read depth (Card 07)
python3 assess.py design --file s.json --check preregistration --state CHECKED --finding "none" --source "<url>"
python3 assess.py claim --file s.json --id C1 --text "..." --evidence "p. 1365, Fig. 1" --support UNDETERMINED \
    --label OBSERVED --grade MEASURED_PRESENT --falsifiers "null at adequate power" --source "<url>"
python3 assess.py tool --file s.json --id T1 --card 03 --state RUN --output "SHARED_UPSTREAM" --source "<url>"
python3 assess.py decide --file s.json --id D1 --text "Rely on this for training decisions?" --state UNRESOLVED
python3 assess.py check --file s.json     # exit 1 on violations
python3 assess.py report --file s.json    # markdown; incompleteness printed first
python3 assess.py average --file s.json --id A1 --text "effect prevalence" --value 0.25 \
    --population UNDECLARED --window UNDECLARED --stationarity UNDECLARED --claim C1   # an input average; all three unstated = FROZEN.
    # REJECTED here, file unchanged, on purpose: C1 above is graded MEASURED_PRESENT, and a claim resting on a FROZEN average cannot carry a MEASURED_* grade (Card 02). Grade C1 IMPOSED or UNDECLARED, or state the three, and it records.
python3 assess.py labref --file s.json --id L1 --lab-report integrity-report.json --claim C1   # optional: lab evidence; needs a real checker report, e.g. examples/lab-link/integrity-report.json
python3 assess.py selftest
```

## The workflow

1. **Route** (Card 00): publication type, materials in hand, decision context. Cards that don't apply return `NOT_APPLICABLE` — a legal output.
2. **Extract claims** (Card 01): verbatim text + evidence location + conditional form + falsifiers. A claim without an evidence location is not yet a claim.
3. **Declare premises** (Card 02): each claim as a layer with measurand, range, instrument, grade, resolution. Watch for `MEASURED_DISCARDED` without a discard rule. Any average used as an input declares population, window and stationarity; with none stated it is FROZEN, and a claim resting on it cannot be graded as measured.
4. **Check the evidence base** (Card 03): is agreement independent convergence, one source echoed, or definitional false agreement?
5. **Keep alternatives alive** (Card 04): candidate explanations, cheapest discriminator first; each elimination is a result.
6. **Position and scope** (Card 05): optional; observer position, term frames, grounding layers, assumed stabilities.
7. **Record and decide** (Card 06): OBSERVED/DERIVED/PROPOSED labels, target vs. rendering, decision ledger with no silent resolution.

## File map

| Path | Contents |
|---|---|
| `cards/00_ROUTING.md` … `cards/06_RECORDS.md` | the seven method cards |
| `cards/07_READ_CEILING.md` | read depth per source (SNIPPET / PRESS_RELEASE / ABSTRACT / FULL_TEXT / CARRIED) and the read-ceiling declaration; the depth field and the ceiling table (§4a) are enforced by `assess.py` (above the ceiling of every source rested on = FLAGGED; `check --strict` exits 3); the rest of the ceiling is a reviewer check |
| `cards/08_BOUND.md` | bound and resolution leak: list every bound of an instrument and test each, not only the suspected one (convention) |
| `cards/09_CONTROL.md` | control: a wrong-rule or random run that should fail; no control → result UNTESTED (convention) |
| `cards/10_OBJECTIVE.md` | objective: "best" names its measure; rank under each measure the data supports (convention) |
| `assess.py` | record validator + report generator (stdlib) |
| `TEMPLATE.json` | skeleton record showing where measurement declarations, design checks, falsifiers, epistemic labels, and per-finding sources live |
| `vendored/` | `provenance_graph.py`, `false_agree.py`, `conditional_claims.py` (upstream), `safe_provenance.py` (scoped adapter) — selftests intact + `PROVENANCE.md` |
| `AI_ENTRY_PROMPT.md` | copy-paste prompt for using the cards with any LLM |
| `examples/power-pose/` | worked example: real contested literature — record, machine report, `FINDINGS.md` narrative with inline source citations, `false_agree.json`, two provenance graphs |
| `examples/incomplete-input/` | failure mode: incomplete material stays visibly incomplete |
| `examples/nonempirical-note/` | routing check: commentary returns `NOT_APPLICABLE` for quantitative cards |
| `examples/reproducibility-model/` | run on a 2026 preprint arguing the OSC 2015 replication rate is a power artifact: record, report, `FINDINGS.md`, and `recompute.py` (stdlib recomputation of the paper's arithmetic, pinned) |
| `examples/arxiv-2611.16833-grok-specimen/` | specimen for the section-level read ceiling: results claims carried from a press writeup and a snippet are flagged; the methods claim, read in full, is not. All values CARRIED from Grok's assessment |
| `examples/lab-link/` | synthetic: a Scope Audit Lab integrity report linked to a claim with `labref`; support unchanged, gaps listed as incompleteness |
| `audits/gemini-assessment-records-2026-11-11/` | preserved user-supplied assessment specimens: two attempts, four publication records, separate source review and capture hashes; not a model benchmark or a source-authentication implementation |
| `experimental/publication_provenance/` | offline publication/claim capture-binding audit: separate identity declarations, access, byte integrity, location and rendering; no automatic support promotion or publisher authentication |

## Vocabulary (the short version)

- **Publication types:** EMPIRICAL, REVIEW, THEORETICAL, SIMULATION, COMMENTARY, UNDECLARED
- **Claim support:** SUPPORTED, PARTIALLY_SUPPORTED, UNSUPPORTED, CONTRADICTED, UNTESTED, UNDETERMINED
- **Measurement grades:** MEASURED_PRESENT, MEASURED_ABSENT, MEASURED_DISCARDED, UNMEASURED, UNDERPOWERED, IMPOSED
- **Epistemic labels:** OBSERVED, DERIVED, PROPOSED
- **Tool states:** RUN, DECLINED, BLOCKED, NOT_APPLICABLE
- **Decision states:** DETECTED, UNRESOLVED, RESOLVED, DEFERRED, NOT_APPLICABLE
- **Design check states:** CHECKED, NOT_CHECKED, NOT_APPLICABLE
- **Stationarity states:** ASSESSED, ASSUMED, UNASSESSED (for an average used as a model input; see Card 02)
- **Error types:** E1_DROPPED_VARIABLE, E2_STALE_CONDITIONS, E3_DEFAULTED_SLOT, E4_UNCHECKED_OBSERVER (classify a stated miss before repairing it; see Card 06 section 4)
- **Read depths:** SNIPPET, PRESS_RELEASE, ABSTRACT, FULL_TEXT, CARRIED (one per source; FULL_TEXT names the sections read, CARRIED names what it was carried from; see Card 07)
- **Lab report statuses:** NO_GAPS_DETECTED_WITHIN_CHECKED_SCOPE, INTEGRITY_GAPS_RECORDED (the lab checker's own words; not claim support)

`UNDECLARED`, `NODATA`, `NOTFOUND` are values, not errors. A zero is a property of the measurement, not of the world.

## Verification state

- `assess.py` and all four vendored tools pass their selftests. At initial release (2026-10-28) the README quick-start commands and the three example records then present were re-run from a fresh extracted copy; the quick-start `average` line, added later with the frozen-average check (`a0bd2b7`, 2026-10-28), is rejected as written, which the README did not say until 2026-11-16. Since then `tests/test_readme_claims.py` re-runs the quick start and checks concrete README sentences against `assess.py` on every `./run_checks.sh`; `python3 tests/test_readme_claims.py --hunt` lists README lines not yet checked.
- `./run_checks.sh` runs every selftest and test suite in one pass; GitHub Actions runs it on each push and pull request. `tests/test_repo_integrity.py` checks that vendored files still match their recorded upstream hashes (`vendored/SHA256SUMS`), that example reports regenerate byte-identically from their records, and that the vocabulary above matches `assess.py`.
- Upstream repositories' own reading guidance (`READ_ME_THIS_WAY.md` where present) was read before adapting methods; per that guidance, mismatches and odd names upstream are data, not defects, and are not "fixed" here.
- The upstream `method-layer` test suite runs 208 tests with 3 failures, all in an unrelated fitness-bin module (Python 3.14 environment); the modules this toolbox draws on (register map, branch set, ranking) pass.
- Methods referenced but **not run** by this toolbox: `presignal_ledger` (prognostic-claims tool, upstream only), `rank_detector`, `grounding-layers` (needs NumPy), `frame_probe`, `observer_position_control`. Their cards describe documented upstream procedures; they are marked optional or NOT_APPLICABLE rather than presented as verified.

## Experimental proposals

[Scope Audit Lab](experimental/scope_audit_lab/README.md) contains draft evidence schemas, scoped physics reference anchors, and a narrow standard-library-only [offline integrity checker](experimental/scope_audit_lab/docs/offline-integrity-checker.md) for local references, exact version bindings, anchor-condition coverage, and explicit assessment-subject links. Scoped synthetic tests and inspectable reports are included; semantic criterion-to-verdict justification, mathematical/empirical validation, full requirements conformance, prototype compatibility, and live voice instrumentation are not established.

The lab also includes [draft criterion-to-conclusion mappings](experimental/scope_audit_lab/docs/criterion-conclusion-mappings.md) and a [worked study published October 27, 2026](experimental/scope_audit_lab/reviews/tolman-vi-2026-10-27/README.md). This bounded run keeps exact algebra, sampled numerical comparisons, a candidate internal discrepancy, and unresolved physical/empirical questions separate; it does not validate an entire publication.

A separate [phase-to-probability follow-up](experimental/scope_audit_lab/reviews/tolman-vi-phase-trace-0.1/README.md) traces whole-phase versus partial-phase sign changes, retained quartic terms, mixing-angle-dependent phase averaging, and the need for an explicit response kernel. It preserves the earlier study run unchanged and does not select a corrected physical prediction.

[Playground](experimental/playground/README.md): an experimental determination laboratory organized around experimental questions rather than equation families. Implemented layers include diagnostic infrastructure with three separate failure axes (physical / instrument / determination), L0 closure, known-answer and null harnesses, evidence bindings that do not promote claims, return/misclosure and continuity tests, and sensitivity-qualified absence with UNKNOWN expiry. These are experimental recording and diagnostic tools, not physical validation. Gated arithmetic and finite-graph bond adapters now exercise that infrastructure. Offline, Python 3 stdlib only; run `python3 -m playground.self_check` from `experimental/`, or `./run_checks.sh` at the repo root.

The playground's [context-dependent applicability mapper](experimental/playground/applicability/README.md)
records property-specific scope membership separately from explicit evidence
assessments, retaining selection provenance, uncertainty, dependencies, and
conditions requiring reassessment. Overlapping descriptions remain separate
map entries with no universal ranking or inferred support outside tested
contexts; the example and adversarial tests are synthetic, not physical
validation. The combined diagnostic, system-track, determination-track, and
applicability checks run with `./run_checks.sh`.

The [equation-substitution layer](experimental/playground/equations/README.md)
now runs versioned arithmetic adapters through fresh boundary, applicability,
known-answer, and null checks. A replacement retains the fixed experiment's
measurement/design failures but cannot inherit the previous equation's
certificates or physical support. The example and bypass tests are constructed;
successful computation is not physical validation.

The [constructed denominator-change audit](experimental/playground/audits/denominator-README.md)
traces initial-enrollment and surviving-member normalization to explicit member
IDs and equation inputs. Coincident values and shared false declarations cannot
substitute for that procedure check. Missing membership, zero denominators and
inconsistent source records remain distinct; no empirical support is promoted.

The [distribution-to-mean substitution test](experimental/playground/audits/distribution-mean-README.md)
examines whether a mean-only representation preserves a selected finite-sum
target. Constructed linear controls and second-moment counterexamples keep
arithmetic correctness separate from purpose-specific information loss,
without inferring stationarity, ergodicity, equilibrium or physical adequacy.

The [cross-audit regression pass](experimental/playground/audits/cross-regression-README.md)
checks denominator changes, mean substitutions and missing scope in a shared
constructed context. It preserves separate findings, lineage and instrument
certificates without asserting a joint physical population or a new estimator.

The first [finite-graph bond percolation family](experimental/playground/equations/PERCOLATION.md)
uses that same diagnostic path for a selected graph, declared boundary sets,
component results, and exhaustive independent-bond ensemble metrics.
Finite-grid probability brackets are not universal critical thresholds;
disconnection is not physical absence.

The separate [finite-generation branching family](experimental/playground/equations/BRANCHING.md)
uses anchored founder cohorts and explicit offspring laws to compute full
finite population distributions. Oversized support is rejected rather than
truncated; exact internal ratios are checked before float export. Conditional
variance is not determination uncertainty, finite survival is not permanent
organization, and model extinction is not physical absence. The same diagnostic
runner qualifies every calculation without ranking branching above percolation.

[ROTL specs](experimental/rotl_specs/README.md): two experiment specifications from Kimi, filed verbatim. EXP-002 (reversible translation, behavioural, PROPOSED) and an organizational-mode linear probe (PARKED, needs compute and a corpus that does not exist yet). Frame labels pending source-holder confirmation. Nothing built or run.

## In situ learning (experimental)

[In situ learning](experimental/in_situ_learning/README.md) — gap analysis of an in situ machine-learning DNP study (Jensen et al., arXiv:2603.19448), a stdlib toy of the learning loop (in situ vs in silico, transfer between instruments, best-observed overstatement, single-run comparisons, mean vs worst case), and a proposed learning program for AI. The toy is constructed; the program has not been run.

## Protocols

Docs only; nothing here is enforced by `assess.py`.

| Path | Contents |
|---|---|
| `protocols/explain_then_do.md` | Explain-then-do (PROPOSED): a model explains its plan, does the task, and the two are diffed; the gap is the question list. No runs yet; all measure slots VOID |
| `protocols/design_note_2026-11-16.md` | design note filed with it (PROPOSED): a DEGRADED state, self-reference as a slot fill, slot shapes per class, Lojban gaps (from memory, VERIFY), and a discarded causal story kept as a record |

## Audits

[audits/simulators-run-count](audits/simulators-run-count/README.md) — which stated results in JinnZ2/Simulators rest on a single random draw, and whether they survive re-drawing at 20 other seeds (ADDENDUM C2). Measures within-run n only; says nothing about whether a claim is true.

[arXiv 2611.05459 extract and checks](audits/arxiv-2611.05459-llm-review-benchmark-2026-11-14/README.md) quotes, verified verbatim and located to PDF pages, on the tools, insight scoring, graders, benchmark construction, access conditions, error categories and stated limitations of an LLM literature-review benchmark study, with four tagged checks (constraint, practitioner, cyclical baseline, denominator) and a frame note. Voids stay UNKNOWN; no validity verdict on the paper or the tools.

[Card 02 framing provenance](audits/card02-framing-2026-11-11/README.md) preserves a read-only assessment, the user's self-described relational standpoint and blind spot, the assistant's response, and candidate assessor blind spots. Cultural descriptions remain self-report and model/framing explanations remain hypotheses; no multi-model probe, new core card or physical-validity certification is claimed.

[Kimi frontier sweep](audits/kimi-frontier-sweep-2026-11-11/README.md) preserves one model's literature sweep (probes, representational geometry, epistemic-justice literature, neuro-symbolic verification) verbatim, with a citation ledger: three sources located, their figures unchecked, the rest not checked. Four pilots proposed; none built or run.

[Suleyman / model-welfare evidence audit (external, 2026-11-29)](https://github.com/JinnZ2/curly-octo-happiness/blob/70e2d1c73af6103b248f36e7d011b5113cd2f063/experiments/evidence-audits/2026-11-29-suleyman-model-welfare.md) traces the studies cited in Microsoft AI's draft Code of Conduct and the "model welfare" essay (Palisade shutdown resistance, DeepMind's instruction-ambiguity replication, METR's incident report, alignment faking, biological-naturalism sources) back to their primary sources: dropped words, numerators that change between studies, and claim status at the source. It is kept in JinnZ2/curly-octo-happiness beside the [SRC experiment designs](https://github.com/JinnZ2/curly-octo-happiness/blob/70e2d1c73af6103b248f36e7d011b5113cd2f063/experiments/shutdown-resistance-self-preservation-and-ai-consciousness-claims.md) built from its gaps (all PROPOSED). No validity verdict on any study or position.

[Frozen frog records](audits/frozen-frog-records-2026-12-28/README.md) (PROPOSED, version 2, corrected after looks by Grok and Vibe; version 2 not reviewed yet): is there a written record of a fox, bobcat, dog or weasel digging up a frozen or thawing frog and leaving it? A record search rather than an assessment, so no `assessment.json`. One refusal found, by a fisher, read from tracks; none by a fox, bobcat or dog. A missing record is not evidence against field sightings. Parked here with 20 marked gaps until another AI family's review of it comes back clean, then it moves to Living-Intelligence-Database.

## Work to be done

[ADDENDUM.md](ADDENDUM.md) lists open work, each item with a state: the translation layer (oral reasoning → English → code), remaining toolkit gaps, independence and testing, and repository housekeeping.

## License

CC0-1.0. The vendored files are CC0 from their upstream repositories; see `vendored/PROVENANCE.md` for exact provenance (repo, path, commit).


<!-- independent-audit-project-v0.1 -->
## Independent audit project

Note 2026-12-01: This repository is linked to the [Independent Code Audit, Anchor Resilience and Historical Precedence Protocol v0.1](https://github.com/JinnZ2/JinnZ2/blob/main/AUDIT_PROTOCOL.md) — **PROPOSED**. See the [oldest-first progress list](https://github.com/JinnZ2/JinnZ2/blob/main/audit/REPOSITORY_STATUS.md) and [this repository’s current state](audit/PROJECT_STATUS.json). Publication is not audit completion or independent verification; original artifacts and registered baseline history remain intact.
<!-- /independent-audit-project-v0.1 -->
