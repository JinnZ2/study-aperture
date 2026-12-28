# Portable Instrument Activation and Scientific Continuation Contract

Status: EXPERIMENTAL working specification, v0.3 (2026-11-29). License: CC0 1.0, the same as this repo.

`CONTRACT_v0.3.txt` is the contract exactly as the user pasted it on 2026-11-29. It has not been edited.

- SHA-256: `18941419aba05f82ca0b4e34025902e756236a7feefc337a7f733fee2753490d`
- Size: 758 lines, 23,839 bytes.
- The first line, "Add to repo?", was the user's question to Perplexity and was pasted together with the contract. The title follows it on the same line. The line is kept so that the file stays byte-identical to what was supplied.
- Who drafted the text, and with which system, is not recorded here.
- **Note, 2026-11-29 (from the user):** the draft was written by GPT (OpenAI) in a conversation the user worked through with it, then supplied here. The model version and the transcript are not recorded.
- **Note, 2026-11-29 (from the user):** the A01 denominator work will be developed together with the user. The direction given is that denominators trace down to energy as the common base, with any layer above it declaring its grade. This is a design direction, not yet an instrument.

The contract tells participating AI models when to activate instruments. It points to Study Aperture, Method Layer and Simulators for the instruments themselves. It is not wired into `assess.py`, the cards or `AI_ENTRY_PROMPT.md`, and it does not change any of them. Changes to the contract go in as new versions or dated amendments beside v0.3, as its own §15 requires.

## Resource check, 2026-11-29 (Perplexity, at the user's request)

The contract's §15 applies its instruments to the contract itself. This section is the A07/A16-style check of whether the resources it cites exist. It does not show that any instrument works.

| field | value |
|---|---|
| RETRIEVAL_STATUS | READ (file listings and card headers) |
| APPLICATION_MODE | INSPECTED_ONLY; no instrument code was run |
| RESOURCE_VERSION | study-aperture `7ba3290`, method-layer `4636166`, Simulators `b40dfde` |

| contract reference | what exists | status |
|---|---|---|
| §4 registry URLs (Study Aperture, Method Layer, Simulators, `instrument-index`, `grounding-layers`) | all five resolve at the commits above | present |
| A01 "Study Aperture Cards 02 and 10" | Card 02 "Premise traceability" (it includes the frozen-state check for averages); Card 10 "Objective: 'best' names its measure" | present. Neither card uses the word "denominator" |
| A01 "denominator sensor" | nothing has this name in any of the three repos. The closest match is `experimental/playground/audits/denominator_process.py` here (status IMPLEMENTED, a constructed finite-cohort audit with no observed data) | **UNRESOLVED reference** |
| A01 "Method Layer ranking instruments" | `preference_free_rank.py`, `rank_detector.py` | present |
| A02 "Cards 01 and 02" | Card 01 "Claims, conditionals, and term drift"; Card 02 | present |
| A03 "Card 05; Method Layer frame probes" | Card 05 "Position, frame, and scope guards" (optional card); `frame_probe.py`. Card 05 notes that probes must be authored by humans and that no probe library ships | present, with that condition |
| A04 "independence procedures" | Card 03 (`03_INDEPENDENCE.md`) and the vendored `provenance_graph`, `false_agree` | present (mapping inferred, not named in the contract) |
| A05 "explanation procedures; Method Layer BranchSet" | Card 04 (`04_EXPLANATIONS.md`); `branch_set.py` (file header says `STATUS: DERIVED`) | present (Card 04 mapping inferred) |
| A06 "Simulators grounding-layers" | `grounding-layers/` (Card 05 notes that it needs NumPy) | present |
| A07 "Card 00; Simulators instrument-index" | Card 00 "Routing and the applicability gate"; `instrument-index/INSTRUMENT-INDEX.tsv` | present |
| A13 "Card 02, including frozen-state procedures" | Card 02 §"Averages used as inputs (frozen state)" | present |
| A08–A12, A14–A18 | no resource cited | consistent with §16: "Not all instruments have executable implementations" |

Other observations (OBSERVED in the text; these are not corrections):

- §16 says "No repository files have been modified." That was true when the text was written. Committing this folder does not change the contract's text, and the sentence is left as written.
- A04 and A05 point to "procedures" without naming the card. The card mappings in the table above are Perplexity's inference.
- §13 metrics need the eligible-event denominator to be fixed independently ahead of time (§12, "Independently establish expected activation events"). No fixture in §14 has that ground truth recorded yet, so activation sensitivity is UNDEFINED until it is.

## Next available actions (PROPOSED)

- Fix the A01 reference, either by naming `denominator_process.py` or by recording that the sensor is still to be built. This would go in v0.3.1 or as an amendment, not as an edit to v0.3.
- Write the expected activation events for Fixtures 01–11 before any trial (§12), so that §13 sensitivity has a denominator.
- Run C0–C3 (§12) on Fixtures 06, 08 and 09 first. These three have known answers: the supplied "three," the sum 43, and a deliberately missing path.

## Amendment A01-1, 2026-11-29 (PROPOSED; does not edit v0.3)

A01 cites a "denominator sensor" that does not exist under that name (see the resource check above). Proposed resolution: point A01 at the Denominator Root Trace (DRT v0.1), `docs/denominator_trace_v0.1.md` and `core/denominator_trace.py` in [thermodynamic-accountability-framework PR #93](https://github.com/JinnZ2/thermodynamic-accountability-framework/pull/93). That PR is not merged; until it is, this amendment stays PROPOSED and the A01 reference stays UNRESOLVED.

DRT traces each denominator to an ENERGY root or a MEASUREMENT root (the study actually run, within its studied scope). It grades every link, takes the weakest link as the chain's tier, and flags MIXED denominators and undeclared transfers outside the studied scope. Study Aperture's `denominator_process.py` remains the separate instrument for population-selection policy (per enrolled vs per survivor); DRT's fixture F3 carries that case.
