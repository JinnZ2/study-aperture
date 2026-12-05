---
agent: GPT
model_self_reported: GPT-6.2
work_order: WO-GB4
received: 2026-12-03 CST
relayed_by: owner via Muse paste (Muse Spark 1.3) to Claude chat; filed by Claude (Perplexity out of credits)
source: Muse handoff paste, sha256 of whole paste 2c2d230a777d3f7a
body_sha256: ae462a18125b60e171936871cd919c8213887110e947c5d9cc83ea17ba665bb0
original_bytes: UNVERIFIED (GPT states its own SHA256 NOT VERIFIED)
---

RETURN, GPT, WO-GB4, 2026-12-03 CST (exact execution time not independently verified)
GPT model, self-reported: GPT-6.2
ACQUISITION
Card 08 acquired directly through GitHub.
Repository: JinnZ2/study-aperture
Requested revision: 34a7a778
File: cards/08_BOUND.md
Full blob SHA returned by GitHub:
897e2105ef14017cf3ec42e0e48ed5f3d4615059
Source: https://github.com/JinnZ2/study-aperture/blob/34a7a778/cards/08_BOUND.md
Line count: 65 total; 49 non-blank; 16 blank.
Counting method: split acquired UTF-8 text on newline characters. This produces 66 array elements, including the terminal empty element created by the final newline. Excluding that terminal element gives 65 physical lines. Filtering whitespace-only elements gives 49 non-blank lines.
First line:
# Card 08 — Bound and resolution leak
Last line:
- The card does not say which bound leaked, only which ones are untested.
SHA256: NOT VERIFIED.
Reason: GitHub supplied the complete decoded text and Git blob SHA. No independent SHA256 computation over the original file bytes was performed. The Git blob SHA is not a SHA256 digest.
WO-GB2 claims C1–C6 were reacquired directly from:
Repository: JinnZ2/JinnZ2
Branch: claude/dispatch/queue-2026-12-03
File: dispatch/returns/2026-12-03_gpt_WO-GB2_toolkit-run.md
T08 — Card 08, bound and resolution leak
STATUS: RUN, PARTIAL.
Six-row worked-case applicability examination: COMPLETE.
Empirical bound perturbation: NOT_EXECUTED.
Source correction
Card 08 contains one six-row bound table in section 4, explicitly identified as the explorative-math Q12 worked case.
The six rows describe bounds of geometric symmetry instruments.
They are not a universal inventory of bounds for every instrument.
The R01–R30 identifiers do not occur in the acquired Card 08 text. Those identifiers must not be attributed to Card 08.
Card 08 section 2 separately requires an instrument-specific inventory derived from the actual instrument’s code or methods.
This return applies the six worked-case rows individually to C1–C6, as requested. It does not reproduce the earlier R01–R30 derivation.
Actual Card 08 worked-case bounds
	1.	Order range
Value: k in 2..k_max.
Where: rotational_symmetry(k_max=12).
Tested at: 12 against 24.
State in Q12: TESTED.
	2.	Tolerance
Value: relative to the set’s radius.
Where: rel_tol=1e-6.
Tested at: 1e-6 against 1e-9.
State in Q12: TESTED.
	3.	Centre
Value: the centroid.
Where: P.centroid.
State in Q12: NOT_TESTED.
	4.	Plane
Value: coordinates (0,1).
Where: P.rotate(pts, 0, 1, …).
State in Q12: CANNOT_MATTER.
Reason in Q12: the unions are two-dimensional.
	5.	Direction count
Value: rounding to nine decimal places.
Where: compare/cross.py, round(x, 9).
State in Q12: NOT_TESTED.
	6.	Mirror axes
Value: grid of n_axes axes.
Where: mirror_symmetry(n_axes=360).
Tested at: 360 against 720; tolerance 1e-6 against 1e-9; grid against no grid.
State in Q12: TESTED.
These states belong to Q12. They are not transferred to the Bastani instruments.
C1 — “48% improvement in grades for GPT Base”
Evidence: S1, Abstract; Table 1; WO-GB2 C1 instrument declaration.
Instrument: teacher-designed mathematics practice exercises, assigned resources, rubric scoring and adjusted intention-to-treat regression.
Order range: NOT_APPLICABLE. The instrument does not search for rotational symmetry orders.
Tolerance: NOT_APPLICABLE as defined in Q12. No geometric radius-relative tolerance is part of the recorded practice-score instrument. Scoring resolution is a separate, potentially relevant instrument property.
Centre: NOT_APPLICABLE. No geometric centroid is used to establish the practice-score contrast. The control mean is not the centroid operation in Card 08’s worked case.
Plane: NOT_APPLICABLE. The contrast does not depend on rotating points in coordinates (0,1).
Direction count: NOT_APPLICABLE. The claim does not count distinct geometric directions using nine-decimal rounding. Individual rubric increments remain UNDECLARED.
Mirror axes: NOT_APPLICABLE. No reflection-symmetry grid contributes to the reported practice contrast.
Applicable literal worked-case bounds: NONE.
Bounded reading: reported Base-control practice coefficient +0.137, standard error 0.031, control mean 0.284, under the investigated practice conditions and declared scoring and regression instrument.
Original grade: MEASURED_PRESENT — unchanged.
Original support: UNTESTED — unchanged.
Card 08 disposition: BOUNDED STATEMENT. Instrument-specific calibration remains incomplete.
C2 — “127% for GPT Tutor”
Evidence: S1, Abstract; Table 1; WO-GB2 C2 instrument declaration.
Instrument: mathematics practice exercises with the deployed Tutor intervention, rubric scoring and adjusted regression.
Order range: NOT_APPLICABLE. No rotational-order search generates the Tutor-control contrast.
Tolerance: NOT_APPLICABLE as defined in Q12. No radius-relative geometric tolerance is declared. Rubric resolution remains a separate instrument property.
Centre: NOT_APPLICABLE. The practice control mean is not a geometric centroid used for symmetry detection.
Plane: NOT_APPLICABLE. No two-dimensional rotation-plane selection contributes to the reported estimate.
Direction count: NOT_APPLICABLE. No geometric direction count or nine-decimal direction-rounding operation is identified.
Mirror axes: NOT_APPLICABLE. The instrument does not search reflection axes.
Applicable literal worked-case bounds: NONE.
Bounded reading: reported Tutor-control practice coefficient +0.361, standard error 0.032, control mean 0.284, under the deployed Tutor configuration and investigated practice conditions.
Original grade: MEASURED_PRESENT — unchanged.
Original support: UNTESTED — unchanged.
Card 08 disposition: BOUNDED STATEMENT. Instrument-specific calibration remains incomplete.
C3 — “17% reduction in grades for GPT Base”
Evidence: S1, Abstract; Table 1; WO-GB2 C3 instrument declaration.
Instrument: immediate closed-book, closed-laptop mathematics examination, paper submission, rubric scoring and adjusted regression.
Order range: NOT_APPLICABLE. The examination instrument does not enumerate rotational symmetry orders.
Tolerance: NOT_APPLICABLE as defined in Q12. The smallest meaningful competence difference is UNDECLARED, but that is not a radius-relative geometric tolerance.
Centre: NOT_APPLICABLE. The examination control mean is not a geometric centre for symmetry detection.
Plane: NOT_APPLICABLE. No coordinate-plane rotation is involved in the recorded examination measurement.
Direction count: NOT_APPLICABLE. The examination measures scored performance, not distinct geometric directions.
Mirror axes: NOT_APPLICABLE. No reflection-axis search contributes to the examination contrast.
Applicable literal worked-case bounds: NONE.
Bounded reading: reported Base-control examination coefficient −0.054, standard error 0.022, control mean 0.321, for the immediate unassisted examination under the investigated conditions.
Original grade: MEASURED_PRESENT — unchanged.
Original support: UNTESTED — unchanged.
Card 08 disposition: BOUNDED STATEMENT. Extension beyond the examination instrument remains UNDETERMINED.
C4 — “statistically indistinguishable”
Evidence: S1, Main Results; Table 1 and accompanying paragraph; WO-GB2 C4 instrument declaration.
Instrument: common examination and adjusted regression.
Order range: NOT_APPLICABLE. Statistical detection does not enumerate rotational symmetry orders.
Tolerance: NOT_APPLICABLE as defined in Q12. Statistical detection thresholds and equivalence tolerances are potentially relevant, but they are not the radius-relative tolerance in the worked-case table. Equivalence tolerance remains UNDECLARED.
Centre: NOT_APPLICABLE. No geometric centroid is involved in the reported comparison.
Plane: NOT_APPLICABLE. The comparison does not depend on a selected rotation plane.
Direction count: NOT_APPLICABLE. No geometric direction-counting operation contributes to statistical nondetection.
Mirror axes: NOT_APPLICABLE. No reflection-axis grid is used.
Applicable literal worked-case bounds: NONE.
Bounded reading: reported Tutor-control examination coefficient −0.004, standard error 0.013. Statistical nondetection is reported under the publication’s comparison procedure.
Original grade: MEASURED_PRESENT for the reported contrast — unchanged.
Original support: UNTESTED — unchanged.
MEASURED_ABSENT: not assigned.
Card 08 disposition: BOUNDED STATEMENT for the reported comparison. Equivalence and absence of effect remain UNDETERMINED.
C5 — “can harm learning”
Evidence: S1, title; Abstract; Table 1; Experimental Design; WO-GB2 C5 instrument declaration.
Instrument: immediate unassisted examination performance used as a learning proxy.
Order range: NOT_APPLICABLE. The instrument does not enumerate geometric symmetry orders.
Tolerance: NOT_APPLICABLE as defined in Q12. Learning-proxy discrimination and examination-score resolution are separate calibration questions. No radius-relative tolerance is identified.
Centre: NOT_APPLICABLE. The learning proxy does not use a geometric centroid.
Plane: NOT_APPLICABLE. The proxy does not depend on a two-dimensional rotation plane.
Direction count: NOT_APPLICABLE. The instrument does not infer learning from geometric direction counts.
Mirror axes: NOT_APPLICABLE. No reflection-axis measurement contributes to the learning proxy.
Applicable literal worked-case bounds: NONE.
Bounded reading: immediate unassisted mathematics examination performance following the assigned practice conditions.
Original grades:
MEASURED_PRESENT for examination scores — unchanged.
UNMEASURED for durable learning as a broader construct — unchanged.
Original support: UNTESTED — unchanged.
Card 08 disposition: BOUNDED STATEMENT at the examination-performance layer; UNDETERMINED at the unrestricted learning layer.
The two measurement layers remain separate.
C6 — “crutch”
Evidence: S1, Potential Mechanism; S6, CARRIED engagement analysis; WO-GB2 C6 instrument declaration.
Instrument: standardized model queries, conversation classifications and regression analysis.
Order range: NOT_APPLICABLE. The mechanism investigation does not enumerate rotational symmetry orders.
Tolerance: NOT_APPLICABLE as defined in Q12. Classification resolution and causal discrimination may require calibration, but no radius-relative geometric tolerance is identified.
Centre: NOT_APPLICABLE. No geometric centroid is declared as part of the mechanism instrument.
Plane: NOT_APPLICABLE. No selected coordinate-plane rotation contributes to the mechanism claim.
Direction count: NOT_APPLICABLE. Conversation categories are not geometric directions counted by rounding to nine decimals.
Mirror axes: NOT_APPLICABLE. The mechanism investigation does not search reflection axes.
Applicable literal worked-case bounds: NONE.
Bounded reading: model-response errors and classified student-message behavior linked to performance under the deployed intervention configurations.
The isolated causal contribution of answer substitution is not established by the retained instrument description.
Original grade: UNMEASURED for isolated causal mediation — unchanged.
Original support: UNTESTED — unchanged.
Card 08 disposition: UNDETERMINED.
S6 remains CARRIED. No evidence promotion.
Six-row applicability result
Claims examined: 6.
Worked-case bounds examined per claim: 6.
Total claim-bound applicability examinations: 36.
Literal applications established: 0.
NOT_APPLICABLE determinations: 36.
Q12 test states transferred to Bastani: 0.
Empirical bound perturbations executed: 0.
The NOT_APPLICABLE determinations are specific to the six geometric parameters and the acquired WO-GB2 instrument descriptions.
They do not establish that the Bastani instruments have no relevant bounds.
Card 08 procedure completion boundary
Section 2 requires listing every bound of the instrument from its code or methods.
The six-row Q12 table illustrates that procedure; it does not replace it.
The present work order restricts the requested examination to those six rows and excludes repetition of the earlier R01–R30 derivation.
Consequently:
	•	Six-row applicability examination: COMPLETE.
	•	Complete Bastani-specific instrument-bound inventory: NOT ESTABLISHED by this return.
	•	Section 2, step 3, empirical testing: NOT_EXECUTED.
	•	Supplement: NOT ACQUIRED.
	•	Instrument-specific known-answer calibration: NOT_EXECUTED.
Relevant unresolved calibration properties already present in the original WO-GB2 claim declarations include rubric increments, meaningful competence resolution, equivalence tolerance, learning-proxy discrimination and causal-mechanism discrimination.
These are not represented as rows from Card 08.
MISSES
E4_UNCHECKED_OBSERVER remains applicable to the unresolved instrument-specific calibration gaps.
The non-applicability of Q12’s geometric parameters does not resolve these misses.
No resolution leak is established or excluded by the six-row examination.
SUPPORT RESTRICTION
Card 08 section 3 prohibits promoting a claim to SUPPORTED, CONTRADICTED or MEASURED_ABSENT on the strength of a reading whose dependent bounds remain untested.
No C1–C6 claim is promoted.
Original WO-GB2 measurement grades: UNCHANGED.
Original Card 09 support classifications: UNCHANGED.
Other card outputs: UNCHANGED.
Original decisions: UNCHANGED.
T08 FINAL STATUS: RUN, PARTIAL.
The requested six-row applicability examination is complete. The general instrument-specific calibration procedure is not complete.
RETURN ATTESTATION
Card 08 acquisition: COMPLETE.
Card 08 blob SHA: 897e2105ef14017cf3ec42e0e48ed5f3d4615059
Card 08 physical lines: 65.
Non-blank: 49.
Blank: 16.
Full return SHA256: NOT VERIFIED.
Reason: this return has not been serialized into a fixed byte artifact and independently hashed. The acquired card’s Git blob SHA is supplied separately.
GPT model, self-reported: GPT-6.2.
No repository modification.
No posting.
No filing.
No C1 closure authorized or performed.
END RETURN.
