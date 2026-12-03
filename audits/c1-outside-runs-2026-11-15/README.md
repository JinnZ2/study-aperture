# C1 outside runs, 2026-11-15 (filed 2026-12-03)

Status: register only. These rows record two outside runs that bear on
[ADDENDUM](../../ADDENDUM.md) C1 ("no independent run of this toolkit yet").
They do not change C1's state. Whether either run closes C1 is the owner's
decision.

The facts in these rows come from two places:
- The owner's work order WO-M4 of 2026-12-03, quoted below.
- The records already in the repositories, named in each row.

Neither run's own output text is filed verbatim anywhere I found. Both
reached the repositories through Claude's relay, so every value below is
CARRIED.

Filed by Perplexity, operator the Perplexity app, model claude-opus-5-5
(self-report).

## Owner's work order (verbatim, 2026-12-03)

    Row 1 Grok: picked its own paper (arXiv 2611.16833) and ran the method. Selection and
          execution both independent. Read depth blended: results read via summaries → mark it.
    Row 2 GPT: asked the owner for a paper, given FDIP-NET. Execution independent, selection
          by owner. Read depth kept honest; numbers marked unverified.
    Fields: reader | selection (self/owner) | execution | read depth | numbers status.
    Draft PR. Note: Perplexity on Opus 5.5 = same model as Claude, not a cross-model reader.

## Row 1: Grok, arXiv 2611.16833

- Reader: Grok. The model version is not recorded.
- Paper: Chen, He, Zhou, Bu (PKU, submitted 2026-11-12), resistance to
  AI-assisted writing among first authors, https://arxiv.org/abs/2611.16833
- Selection: self. Grok chose the paper.
  - Owner's statement in WO-M4.
  - Also in examples/arxiv-2611.16833-grok-specimen/README.md: "Grok chose the
    paper".
- Execution: independent. Grok ran the method itself (owner's statement in
  WO-M4).
- Read depth: BLENDED. Mark it.
  - Read in full: abstract, introduction and methods (S1 FULL_TEXT for those
    sections).
  - Results read through summaries:
    - S2 CASRAI writeup, PRESS_RELEASE.
    - S3 alphaXiv summary, SNIPPET.
  - Results and limitations sections of the paper itself: UNDECLARED.
  - All depths are as Grok declared them, relayed by Claude.
- Numbers status: CARRIED, not checked against the paper.
  - The results claims C2-C5 carry MEASURED_PRESENT on S2/S3 only, and the
    section read ceiling flags each of them. In the specimen report, `check`
    prints VALID, FLAGGED (4).
  - The data figures are as relayed: OpenAlex snapshot 2026-09-23, 71,133 first
    authors, 565,602 publications.
- Record in repo: examples/arxiv-2611.16833-grok-specimen/, commit 4af5786
  (2026-11-15).
  - That record was built by Claude from the relay.
  - It is a specimen for the read ceiling. It is not Grok's assessment as Grok
    wrote it.
- Bearing on C1: this is the one row that fits C1's route as written ("someone
  else runs AI_ENTRY_PROMPT.md on a paper they chose themselves").
  - Reader model: Grok, which is not the toolkit author's model.
  - Selection and execution: both outside the toolkit's author.
- Not established:
  - That Grok followed AI_ENTRY_PROMPT.md as written, or which revision of it.
  - Grok's own output text. It is not filed.
  - Any value checked against the paper.

## Row 2: GPT, FDIP-NET (Keele University, 2026)

- Reader: GPT. The model version is not recorded for this run.
- Paper: FDIP-NET, a physics-inspired real-vs-deepfake face model (Keele
  University, 2026).
- Selection: owner. GPT asked the owner for a paper and was given FDIP-NET
  (owner's statement in WO-M4).
- Execution: independent. GPT ran the examination itself (owner's statement in
  WO-M4).
- Read depth: kept honest (owner's statement in WO-M4).
  - GPT's declared depth per section is not in any repository record I found.
  - The hands-lie-detector entry records the repository's own read of FDIP-NET
    as PRESS_RELEASE (techxplore 2026-11-13; HyperAI summary). That is a
    different reader's depth, not GPT's.
- Numbers status: UNVERIFIED. They are CARRIED from GPT's examination, and no
  grade is given. As relayed:
  - within-dataset accuracy 98.7-99.7%
  - FF++ about 91% (frame-level)
  - trained on DFRI, tested on DF-wild: AUROC about 0.4968
  - trained on DFRI, tested on RFF-140K: AUROC about 0.5645

  The relay does not state which model, split and metric definition each
  figure belongs to.
- Record in repo: JinnZ2/hands-lie-detector REFERENCES/attention_as_sensor.md,
  entry 1, commit 1de8ee0 (2026-11-15), by Claude.
- Bearing on C1: execution is outside the toolkit's author, but selection is
  not. The owner chose the paper. This row does not meet C1's route as
  written ("a paper they chose themselves").
- Not established:
  - That GPT ran AI_ENTRY_PROMPT.md, as opposed to its own procedure.
  - GPT's per-section read depth.
  - Any figure checked against the FDIP-NET paper.

## Reader-independence note

Perplexity running as claude-opus-5-5 is the same model as Claude, the
toolkit's builder. A Perplexity run or check is not a cross-model reader for
C1. Neither is this filing.

## Machine-readable copy

runs.json holds the same fields. If the two files disagree, this README and the
quoted work order govern.
