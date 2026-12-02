Status: OPEN gaps. None of them is done. Each one comes from GPT-6.2's independent read (review/GPT-6.2_2026-12-02.txt, section 5), and its wording below is copied from that file, not retyped. Recorded 2026-12-02.

# Open gaps from GPT-6.2's read

- SA-SD-GPT-01: OPEN
- SA-SD-GPT-02: OPEN
- SA-SD-GPT-03: OPEN
- SA-SD-GPT-04: OPEN

Not done here, as GPT-6.2 itself says: "Do not modify the current frozen experiment to obtain a different result." The frozen arm results (52b9af6) are unchanged.

## Section 5 wording (verbatim)

SA-SD-GPT-01 — Per-claim reporting is insufficient to reconstruct the complete decision

OBSERVED: The per-claim table preserves support classification, validation outcome, reason and flags.

It does not preserve the full field-level perturbation outcomes.

DERIVED: A reader restricted to that table can calculate identical support-label responses and identical schema acceptance, yet cannot reconstruct the rejected full perturbation-sensitivity null.

This is a measurement-aperture difference.

PROPOSED: Add a raw per-perturbation evidence ledger containing:

* Perturbation identifier.
* Base capture identifier.
* Perturbed capture identifier.
* Field path.
* Before value or evidence reference.
* After value or evidence reference.
* Applicable rule.
* Rule outcome.
* Eligibility.
* Expected change.
* Observed change.
* Unplanned-change classification.
* Source commit.

This would permit independent reconstruction without requiring access to precomputed conclusions.

⸻

SA-SD-GPT-02 — Separate representation drift from reliability drift

DERIVED: The observed experiment contains at least three distinguishable result channels:

1. Support-classification correspondence: unchanged.
2. Existing field-rule outcomes: unchanged.
3. Newly introduced field-change outcomes: changed.

Calling all three collectively reliability drift would discard the location of the observed difference.

PROPOSED: Preserve the result as a vector rather than reducing it to one scalar:

support_classification_change = 0
agreement_reading_change = 0
existing_field_rule_change = 0
additional_unplanned_field_events = 4
affected_perturbation_reports = 2
live_assessor_reliability_change = VOID

⸻

SA-SD-GPT-03 — Measurement coverage must accompany successful outcomes

DERIVED: Both arms contain:

120 successful scorable field-rule outcomes.

51 NOT_ASSESSED field-rule outcomes.

A statement of 100% scorable success is accurate only with its denominator.

The corresponding measurement coverage is:

120 / 171 = 70.18%.

PROPOSED: Always report outcome correspondence and assessment coverage separately.

Do not treat NOT_ASSESSED as FAIL.

Do not treat NOT_ASSESSED as PASS.

⸻

SA-SD-GPT-04 — Isolate the generating mechanism

PROPOSED: Establish a separate preregistered experiment that varies the following conditions independently where technically compatible:

* Validator revision.
* Schema representation.
* Source declarations.
* Actual read-depth declarations.
* Migration-log presence.
* Harness transport acceptance.
* Perturbation specification revision.

Include both unchanged and deliberately perturbed semantic content.

Incompatible combinations should be recorded as such rather than silently excluded.

This would distinguish structural compatibility, migration-induced field changes and actual assessment behavior.

Do not modify the current frozen experiment to obtain a different result.

Agent: Perplexity Computer / Model: Claude Opus 5.5
