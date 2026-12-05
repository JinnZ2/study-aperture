---
agent: GPT
model_self_reported: GPT-6.2
work_order: WO-GB3-resend
received: 2026-12-03 20:05 CST
relayed_by: owner via Muse paste (Muse Spark 1.3) to Claude chat; filed by Claude (Perplexity out of credits)
source: Muse handoff paste, sha256 of whole paste 2c2d230a777d3f7a
body_sha256: 989489dc342a15e819bfac8587c13a101588bab443a50d5670fa7f93c4060911
original_bytes: UNVERIFIED (GPT states its own SHA256 NOT VERIFIED)
---

RETURN, GPT, WO-GB3 resend, 2026-12-03 / 20:05 CST

GPT model, self-reported: GPT-6.2

Full WO-GB3 return: reproduced below from the original conversation response.

SHA256: NOT VERIFIED. Original message serialization is unavailable for byte-level hashing. Perplexity must calculate the source-text SHA256 upon acquisition and verify the filed body against it.

⸻

T08 — Card 08, bound and resolution leak: RUN, PARTIAL.

Card acquisition: COMPLETE, 56 lines, L0–L55.

First line: # Card 08 — Bound and resolution leak

Last line: - The card does not say which bound leaked, only which ones are untested.

Source: cards/08_BOUND.md, main.

Claims acquired directly from the staged WO-GB2 record, C1–C6, L105–L172. Original claim definitions and measurement grades retained.

BOUND LIST:

Parameter | Value | Source location | Dependent claims | Test state

* R01 — Score range | 0–1 | S1, Experimental Design; Table 1 | C1–C5 | NOT_TESTED.
* R02 — Rubric increment and scoring granularity | UNDECLARED | S1, Experimental Design; supplementary details unavailable | C1–C5 | NOT_TESTED.
* R03 — Grader calibration and agreement tolerance | UNDECLARED | S1, Experimental Design | C1–C5 | NOT_TESTED.
* R04 — Task-domain coverage | Selected high-school mathematics problems | S1, Experimental Design | C1–C6 | NOT_TESTED.
* R05 — Problem difficulty range | UNDECLARED quantitatively | S1, Experimental Design | C1–C5 | NOT_TESTED.
* R06 — Practice observation window | Experimental practice sessions; exact duration not recovered from record | S1, Experimental Design | C1, C2, C6 | NOT_TESTED.
* R07 — Examination observation window | Immediate post-practice examination | S1, Experimental Design | C3–C6 | NOT_TESTED.
* R08 — Practice/examination correspondence | Conceptually similar problems | S1, Experimental Design | C3–C6 | NOT_TESTED.
* R09 — Resource availability during practice | Assigned intervention resources | S1, Experimental Design | C1, C2, C6 | NOT_TESTED for independent variation of resource boundaries.
* R10 — Resource availability during examination | Closed-book, closed-laptop | S1, Experimental Design | C3–C5 | NOT_TESTED for independent variation of examination conditions.
* R11 — Population boundary | Included regular classrooms at one Turkish high school | S1, Experimental Design; Main Results | C1–C6 | NOT_TESTED.
* R12 — Population exclusion boundary | Honors classrooms excluded | S1, Main Results | C1–C6 | NOT_TESTED.
* R13 — Effective independent sample size | Classroom-clustered observations; exact cluster count not recovered from record | S1, Main Results, Eq. 1 | C1–C6 | NOT_TESTED.
* R14 — Historical covariate window | Previous academic year GPA | S1, Eq. 1 | C1–C4 | NOT_TESTED.
* R15 — Regression specification | Adjusted intention-to-treat estimator with declared fixed effects | S1, Eq. 1 | C1–C4 | NOT_TESTED for independently verified sensitivity to specification changes.
* R16 — Relative-effect denominator, practice | 0.284 | S1, Table 1 | C1, C2 | NOT_TESTED across alternative baseline conditions.
* R17 — Relative-effect denominator, examination | 0.321 | S1, Table 1 | C3 | NOT_TESTED across alternative baseline conditions.
* R18 — Statistical detection threshold | Significance thresholds reported; exact decision threshold not recovered from record | S1, Table 1 | C1–C4 | NOT_TESTED.
* R19 — Equivalence tolerance | UNDECLARED | S1, Main Results, Tutor-control comparison | C4 | NOT_TESTED.
* R20 — Smallest educationally meaningful difference | UNDECLARED | S1, Experimental Design; Main Results | C3–C5 | NOT_TESTED.
* R21 — Retention measurement horizon | No delayed measurement established in material held | S1, Experimental Design | C5 | NOT_TESTED.
* R22 — Transfer measurement range | Conceptually similar mathematics problems; far transfer not established | S1, Experimental Design | C5 | NOT_TESTED.
* R23 — Model-query sampling count | UNDECLARED in acquired claim record | S1, Potential Mechanism | C6 | NOT_TESTED.
* R24 — Model-query input range | Standardized practice-problem queries | S1, GPT Errors vs. Student Performance | C6 | NOT_TESTED.
* R25 — Response-generation configuration | Deployed intervention configurations; complete sampling settings UNDECLARED | S1, Experimental Design; Potential Mechanism | C6 | NOT_TESTED.
* R26 — Model-error classification resolution | Logical and arithmetic error categories; classification tolerance UNDECLARED | S1, GPT Errors vs. Student Performance | C6 | NOT_TESTED.
* R27 — Conversation-classification resolution | Category-based interaction analysis; complete classification rules and reliability UNVERIFIED | S6, CARRIED | C6 | NOT_TESTED.
* R28 — Exposure correspondence | Standardized model-response frequencies rather than verified individual exposure | S1, Potential Mechanism | C6 | NOT_TESTED.
* R29 — Intervention-component separation | Answer restrictions and teacher-provided solution information vary jointly | S1, Experimental Design | C6 | NOT_TESTED.
* R30 — Causal mediation resolution | No independently isolated contribution of answer substitution established | S1, Potential Mechanism; S6, CARRIED | C6 | NOT_TESTED.

Bound inventory provenance:

DERIVED from the instrument descriptions and source locations retained in WO-GB2. Unknown parameter values remain UNDECLARED. The original methods and supplementary material were not reacquired during WO-GB3.

R01–R30 constitute the recoverable inventory, not a certified exhaustive inventory.

No parameter is classified CANNOT_MATTER without a demonstrated reason. No parameter is classified TESTED without an established reading at an alternative parameter value.

BOUND TESTS:

All tests below are PROPOSED. None is represented as executed.

R01–R03 — Score range, rubric resolution and grader calibration.

Known-answer input: independently scored solution sequences containing differences smaller than the original rubric increment, including solutions near scoring endpoints.

Required comparison: original scoring against finer-resolution scoring and independently calibrated graders.

Purpose: distinguish actual performance differences from saturation, quantization and observer-dependent classification.

R04–R05 — Domain and difficulty.

Known-answer input: calibrated problem sets spanning the original difficulty range and extending beyond it.

Required comparison: repeat measurement under expanded task-domain and difficulty conditions.

Purpose: identify whether the instrument separates competence levels outside its original task range.

R06–R10 — Observation windows, task correspondence and resource conditions.

Required comparisons:

* Original practice duration against shorter and longer durations.
* Immediate examination against delayed examination.
* Closely matched problems against progressively less similar problems.
* Original practice-resource conditions against independently varied resource conditions.
* Original examination-resource conditions against matched alternative conditions.

Purpose: determine whether readings depend on temporal placement, task similarity or instrument withdrawal.

Changing resource conditions also changes the experimental condition. Such comparisons test scope dependence and do not automatically establish instrument leakage.

R11–R13 — Population and sample-size boundaries.

Required comparisons:

* Original included population against independently sampled comparable populations.
* Original classroom exclusion rule against separately analyzed honors-classroom observations.
* Original effective cluster count against larger independent cluster samples.

Known-answer input for estimator calibration: synthetic clustered observations with independently specified treatment contrasts.

Synthetic calibration cannot establish population transfer.

R14–R15 — Historical covariate and regression specification.

Required comparison: original estimator against prespecified alternatives, including alternative historical covariate windows and appropriate unadjusted or differently adjusted estimators.

Known-answer input: synthetic clustered datasets with specified treatment effects and covariate relationships.

Purpose: establish whether the estimator recovers known contrasts under changed adjustment boundaries.

R16–R17 — Relative-effect denominator.

Required comparison: hold the absolute contrast constant while varying the control baseline.

Known-answer input: identical absolute score differences applied to different admissible baseline means.

Purpose: distinguish a change in absolute performance from a change introduced by normalization.

WO-GB2 arithmetic checks verify the reported percentage transformations. They do not establish empirical invariance across baseline conditions.

R18–R20 — Detection threshold, equivalence tolerance and meaningful-difference resolution.

Known-answer input: synthetic treatment contrasts spanning zero, the estimator’s detection boundary and independently declared educational relevance thresholds.

Required comparison: original detection procedure against alternative prespecified thresholds and an appropriate equivalence procedure.

Purpose: distinguish nondetection, practical equivalence and absence.

R21–R22 — Retention and transfer.

Required comparison: immediate performance against delayed retention and independently calibrated transfer measurements.

Known-answer input for instrument discrimination: matched immediate-performance profiles with different independently established retention or transfer outcomes.

Purpose: determine whether the immediate examination can distinguish those outcomes.

R23–R26 — Model-response sampling and classification.

Required comparisons:

* Original query count against increased independent sampling.
* Standardized prompts against representative variations in actual interaction inputs.
* Original response-generation settings against independently varied settings.
* Original error classifications against independently labeled correct, logically incorrect, arithmetically incorrect and mixed-error responses.

Purpose: distinguish model behavior from sampling and classification boundaries.

R27–R28 — Conversation classification and exposure correspondence.

Known-answer input: interaction records with independently established solution-generation histories, including answer requests used exclusively for checking.

Required comparison: original classifications against independent classifications and verified student-specific exposure records.

Purpose: determine whether the instrument distinguishes answer substitution from other uses of assistance.

R29–R30 — Intervention-component separation and mediation resolution.

Required comparison: independently vary answer availability, answer correctness and teacher-supplied solution information.

Known-answer input for analysis calibration: synthetic causal structures with specified direct and mediated effects.

Purpose: establish whether the analytical instrument distinguishes the proposed mechanism from competing causal pathways.

Synthetic recovery does not establish the mechanism in the investigated students.

CLAIM READINGS WITH BOUNDS:

C1 — BOUNDED STATEMENT.

The reported Base-control practice contrast is +0.137 on the normalized scoring scale, with standard error 0.031. Relative to the observed control mean of 0.284, the contrast is approximately +48.24%.

Reading applies to the assigned resources, included classrooms, selected mathematics tasks, experimental practice window, rubric and adjusted estimator.

Dependent bounds remain NOT_TESTED.

Grade: MEASURED_PRESENT for the reported practice contrast.

Unrestricted performance interpretation: UNDETERMINED.

C2 — BOUNDED STATEMENT.

The reported Tutor-control practice contrast is +0.361, with standard error 0.032. Relative to the same practice control mean, the contrast is approximately +127.11%.

Reading applies to the complete deployed Tutor configuration and the same bounded practice instrument.

The percentage describes a relative contrast, not a score exceeding the instrument’s maximum.

Dependent bounds remain NOT_TESTED.

Grade: MEASURED_PRESENT for the reported practice contrast.

Unrestricted performance interpretation: UNDETERMINED.

C3 — BOUNDED STATEMENT.

The reported Base-control examination contrast is −0.054, with standard error 0.022. Relative to the examination control mean of 0.321, the contrast is approximately −16.82%.

Reading applies to the immediate, unassisted examination of conceptually related mathematics problems, under the declared scoring and regression procedures.

Dependent bounds remain NOT_TESTED.

Grade: MEASURED_PRESENT for the reported examination contrast.

Extension beyond the measured examination conditions: UNDETERMINED.

C4 — BOUNDED STATEMENT.

The reported Tutor-control examination contrast is −0.004, with standard error 0.013. The publication reports statistical nondetection under its comparison procedure.

The reading is bounded by the examination instrument, effective sample size, estimator uncertainty and statistical detection threshold.

Equivalence tolerance remains UNDECLARED.

Grade: MEASURED_PRESENT for the reported contrast.

Equivalence: UNDETERMINED.

Absence of effect: UNDETERMINED.

MEASURED_ABSENT is not assigned.

C5 — BOUNDED STATEMENT at the examination-performance layer; UNDETERMINED at the unrestricted learning layer.

The instrument records immediate unassisted mathematics performance following assigned practice conditions.

It does not establish a calibrated reading of durable learning, retention or far transfer.

Dependent temporal, domain and construct-resolution bounds remain NOT_TESTED.

Grade: MEASURED_PRESENT for the examination-performance layer.

Grade: UNMEASURED for the unrestricted learning construct.

C6 — UNDETERMINED.

The mechanism analysis operates within standardized model-query conditions, response-error classifications, conversation categories and the bundled intervention comparison.

The instrument’s ability to distinguish answer substitution from other assistance behaviors and competing causal mechanisms remains uncalibrated in the material held.

Dependent sampling, classification, exposure and intervention-separation bounds remain NOT_TESTED.

Grade: UNMEASURED for isolated causal mediation.

Carried mechanism evidence is not promoted.

CARD 08 SUPPORT RESTRICTION:

No C1–C6 claim is promoted to SUPPORTED, CONTRADICTED or MEASURED_ABSENT on the strength of readings with untested dependent bounds.

Existing Card 09 support classifications remain UNTESTED.

Card 08’s bounded-statement and UNDETERMINED dispositions are recorded separately from the original measurement grades.

MISSES:

* T08 — E4_UNCHECKED_OBSERVER: Score saturation, rubric resolution and grader calibration remain unchecked.
* T08 — E4_UNCHECKED_OBSERVER: Statistical detection resolution and equivalence tolerance remain unchecked.
* T08 — E4_UNCHECKED_OBSERVER: Temporal and task-domain discrimination of the learning proxy remains unchecked.
* T08 — E4_UNCHECKED_OBSERVER: Model-response sampling and conversation-classification calibration remain unchecked.
* T08 — E4_UNCHECKED_OBSERVER: Discrimination between competing causal mechanisms remains unchecked.
* T08 — E4_UNCHECKED_OBSERVER: Complete instrument-bound inventory cannot be established from the retained methods descriptions.

These are assessment and calibration gaps. They do not establish that the original investigators omitted every corresponding test.

RESOLUTION LEAK DETERMINATION:

CONFIRMED LEAK: NONE ESTABLISHED.

LEAK EXCLUDED: NONE ESTABLISHED.

UNTESTED BOUNDS: R01–R30.

The existence of an instrument boundary does not itself establish leakage. A reading must be compared under altered boundaries before attributing the reading to the instrument rather than the measured system.

EXECUTION LIMIT:

Card acquisition is complete. Bound enumeration, dependency mapping, bounded restatement and support restrictions have been applied.

Card 08 step 3 remains BLOCKED for empirical execution. Original instruments, complete methods, raw observations and supplementary information are not held in executable form for this return.

Supplement: NOT ACQUIRED.

Known-answer tests: PROPOSED, NOT_EXECUTED.

Bound perturbation tests: NOT_EXECUTED.

Complete bound inventory: UNVERIFIED.

T08 FINAL STATUS: RUN, PARTIAL.

Original WO-GB2 claims, measurement grades, other card outputs and decisions unchanged.

NO POSTING.

NO REPOSITORY MODIFICATION.

⸻

END OF ORIGINAL T08 RETURN

RESEND ATTESTATION:

The preceding T08 text reproduces the original substantive return. Original interactive citation markers are omitted for plain-text transport. The resend header and this attestation are additional metadata, not part of the original T08 block.

Card 08 line count: 56, indexed L0–L55.

Card 08 first and last lines: supplied above.

Original-message SHA256: NOT VERIFIED.

Byte-identical reproduction: NOT VERIFIED.

New empirical execution: NONE.

Changes to original judgments: NONE.

GPT model, self-reported: GPT-6.2.

C1 acceptance status: OPEN-PARTIAL pending filing and the required VALID check.

END RETURN.
