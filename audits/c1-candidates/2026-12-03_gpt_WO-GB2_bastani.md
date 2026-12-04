---
agent: GPT
model_self_reported: GPT-6.2
date: 2026-12-03 (received 17:42 CST, per source header)
work_order: WO-GB2 (toolkit run; named WO-G2 before the 2026-12-03 rename)
source: JinnZ2/JinnZ2 claude/dispatch/queue-2026-12-03 @aaafc04 dispatch/returns/2026-12-03_gpt_WO-GB2_toolkit-run.md, lines 10 to end
body_sha256: 732db03e5750ee160edfd72f0167c220ffaff3ea36f11d041297159f065fce0d (lines 10 to end of this file, no trailing newline)
---

PUBLICATION: Generative AI without guardrails can harm learning: Evidence from high school mathematics | TYPE: EMPIRICAL | MATERIAL HELD: Published main article, regression tables, experimental design and mechanism analysis; supplementary information NOT ACQUIRED | DECISION CONTEXT: Independent study-aperture C1 candidate run, assessing the toolkit’s applicability and recording behavior rather than making an educational policy decision.

WORK ORDER: WO-GB2
DATE: 2026-12-03
EXECUTOR: GPT
MODEL: GPT-6.2, self-reported
LICENSE: CC0 for this assessment record
REPOSITORY: JinnZ2/study-aperture
BRANCH: main
ENTRY FILE: AI_ENTRY_PROMPT.md
ENTRY FILE BLOB: 8e9b4cc3011b9604f4463521938e0149248f87b1

INDEPENDENCE ROUTE:
Paper selected by GPT.
Assessment executed by GPT.
Selection was not outcome-blind.
The selecting and executing model are the same.
Independent of the toolkit’s originating author, not independent of GPT’s earlier reading of this publication.

PREDECESSOR: WO-GB1, completed reading record. Retained separately. Its analytical method is not substituted for the toolkit procedure.

IDENTIFIER CORRECTION: WO-G1 and WO-G2 were initially used for these Bastani orders. The corrected identifiers are WO-GB1 and WO-GB2. The existing 2026-12-02 WO-G1 design record remains undisturbed.

POSTING: NONE.

SOURCES:

* S1 https://www.pnas.org/doi/10.1073/pnas.2422633122 | depth: FULL_TEXT (Significance, Abstract, Introduction, Experimental Design, Main Results, Table 1, Problem-Level Specification, Student Perception, Heterogeneity, Grade Dispersion, Robustness Checks, Potential Mechanism; remaining mechanism and discussion details carried separately where not reacquired during this run).
* S2 https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/ | depth: UNDECLARED | Acquisition blocked by browser challenge. No substantive claim rests on this route.
* S3 https://www.pnas.org/doi/suppl/10.1073/pnas.2422633122/suppl_file/pnas.2422633122.sapp.pdf | depth: UNDECLARED | NOT ACQUIRED. Supplement-dependent claims remain unverified.
* S4 https://github.com/obastani/GenAICanHarmLearning | depth: CARRIED (WO-GB1 data availability and repository documentation reading). Raw observations and executable analysis not independently reproduced.
* S5 https://aspredicted.org/4DL_Q3J | depth: UNDECLARED | Registration identified but not independently inspected.
* S6 WO-GB1, 2026-12-03 | depth: CARRIED (earlier GPT reading record, including mechanism regression, engagement analysis and discussion). Not independent evidence. No support promotion from this source.
* S7 https://github.com/JinnZ2/study-aperture/blob/main/AI_ENTRY_PROMPT.md | depth: FULL_TEXT (complete prompt and CLI handoff). Method source, not empirical evidence.
* S8 https://github.com/JinnZ2/study-aperture/tree/main/cards | depth: FULL_TEXT for retrieved complete card text; UNDECLARED for portions lost through retrieval-output truncation. Method source only.
* S9 https://github.com/JinnZ2/study-aperture/blob/main/README.md | depth: FULL_TEXT (workflow, routing, vocabulary, limitations, file map).
* S10 https://github.com/JinnZ2/study-aperture/blob/main/READING_PROTOCOL.md | depth: FULL_TEXT.
* S11 https://github.com/JinnZ2/study-aperture/blob/main/READING_NOTES.md | depth: partial retrieval; UNDECLARED for complete-file coverage. C1 interpretation and visible misread entries inspected.

DESIGN CHECKS:

Executed before applying the substantive method cards.

CONFOUNDING — CHECKED.

Classroom-level randomized assignment, previous GPA adjustment and session, grader, grade-level and teacher fixed effects are reported. Classroom clustering is used for uncertainty estimation.

The Tutor intervention simultaneously changes instructional restrictions and access to teacher-generated solutions. Randomization supports comparison of complete interventions, not isolation of these components.

Source: S1, Experimental Design; Main Results, Eq. 1.

Residual confounding, allocation implementation and covariate balance remain incompletely verified.

SELECTION — CHECKED.

Single Turkish high school. Regular classrooms included in principal analysis; honors classrooms excluded because their student allocation differs.

Exclusion rule is declared. Population representativeness beyond the school is not established.

Source: S1, Experimental Design; Main Results.

MEASUREMENT VALIDITY — CHECKED.

Paper-based practice and examination answers were assessed by independent graders using teacher-designed rubrics.

The examination measures immediate unassisted performance on problems conceptually similar to the practice problems.

Learning as a broader construct, durable retention and far transfer are not directly established by this instrument.

Source: S1, Experimental Design, parts 2 and 3.

Grader agreement and detailed rubric verification: NOT_CHECKED; supplement unavailable.

UNCERTAINTY — CHECKED.

Table 1 reports classroom-clustered robust standard errors. Treatment coefficients, control means and significance thresholds are available.

Small-cluster sensitivity, randomization inference and equivalence testing are not independently established.

Source: S1, Main Results, Table 1.

MULTIPLICITY — NOT_CHECKED.

A primary examination outcome is declared. The publication additionally analyzes practice outcomes, perceptions, heterogeneity, dispersion and mechanisms.

A complete multiplicity-control procedure was not established from the acquired material.

Source: S1, Experimental Design and Main Results subsections.

MISSING DATA — CHECKED, PARTIAL.

The authors report intention-to-treat analysis, implementation deviations and no detected differential attendance attrition.

Exact missing-data handling and participant-flow reconstruction remain unverified.

Source: S1, Robustness Checks; supplementary Appendix B.1 and B.6 referenced but not acquired.

PREREGISTRATION — CHECKED, PARTIAL.

The publication reports preregistration of examination comparisons and describes a simpler preregistered analysis.

Actual registration contents and correspondence with the final analysis remain NOT_CHECKED.

Source: S1, Experimental Design; Main Results, reference to supplementary Appendix A.6.

CLAIMS:

Extraction boundary: principal claims, with short verbatim fragments. Complete verbatim extraction of every substantive statement is not supplied. Remaining claims are retained as an unextracted inventory rather than reconstructed quotations.

* C1 [DERIVED] “48% improvement in grades for GPT Base” | evidence: S1, Abstract; Table 1 | grade: MEASURED_PRESENT | support: UNTESTED under Card 09’s strict method-control requirement | rests on: S1 (FULL_TEXT, Abstract and Main Results) | falsifiers: absence or reversal of the reported practice contrast under the declared analysis; ordinary treatment comparison reported, independent null-input calibration not established.

Layer declaration:
Measurand: normalized practice score.
Range: included school population and experimental sessions.
Instrument: paper-based teacher-designed practice exercises, assigned resources, rubric scoring, adjusted intention-to-treat regression.
Grade: MEASURED_PRESENT.
Resolution: normalized score scale from zero to one; individual rubric increments UNDECLARED.
Conditional form: If assigned Base under these experimental conditions, the estimated average practice score exceeds control.
Reported coefficient: +0.137.
Reported standard error: 0.031.
Control mean: 0.284.
Numerical provenance: COPIED from Table 1.

* C2 [DERIVED] “127% for GPT Tutor” | evidence: S1, Abstract; Table 1 | grade: MEASURED_PRESENT | support: UNTESTED under Card 09 | rests on: S1 (FULL_TEXT, Abstract and Main Results) | falsifiers: absence or reversal of the Tutor practice contrast under the declared analysis; ordinary treatment comparison reported, independent null-input calibration not established.

Layer declaration:
Measurand: normalized practice score.
Range: same study population and practice window as C1.
Instrument: paper-based exercises with Tutor intervention, rubric scoring and adjusted regression.
Grade: MEASURED_PRESENT.
Resolution: normalized score scale; individual scoring increments UNDECLARED.
Conditional form: If assigned Tutor under these conditions, estimated average practice performance exceeds control.
Reported coefficient: +0.361.
Reported standard error: 0.032.
Control mean: 0.284.
Numerical provenance: COPIED from Table 1.

* C3 [DERIVED] “17% reduction in grades for GPT Base” | evidence: S1, Abstract; Table 1 | grade: MEASURED_PRESENT | support: UNTESTED under Card 09 | rests on: S1 (FULL_TEXT, Abstract and Main Results) | falsifiers: no negative examination contrast or a reversed contrast under the declared conditions; ordinary randomized treatment comparison reported, independent method-null calibration not established.

CENTRAL CLAIM.

Layer declaration:
Measurand: normalized unassisted examination score.
Range: immediate examination following experimental practice.
Instrument: closed-book, closed-laptop mathematics problems conceptually similar to preceding practice problems; paper submission, rubric scoring and adjusted regression.
Grade: MEASURED_PRESENT.
Resolution: normalized score scale; smallest meaningful competence difference UNDECLARED.
Conditional form: If assigned Base during practice, under this study’s conditions, estimated subsequent unassisted performance is lower than control.
Reported coefficient: −0.054.
Reported standard error: 0.022.
Control mean: 0.321.
Numerical provenance: COPIED from Table 1.

* C4 [DERIVED] “statistically indistinguishable” | evidence: S1, Main Results, Table 1 and accompanying paragraph | grade: MEASURED_PRESENT | support: UNTESTED under Card 09 | rests on: S1 (FULL_TEXT, Main Results) | falsifiers: a statistically detectable Tutor-control difference under the specified test; reported comparison does not detect such a difference.

Layer declaration:
Measurand: Tutor-control examination contrast.
Range: same examination window as C3.
Instrument: common examination and adjusted regression.
Grade: MEASURED_PRESENT.
Resolution: coefficient and standard error reported; equivalence tolerance UNDECLARED.
Reported coefficient: −0.004.
Reported standard error: 0.013.
Numerical provenance: COPIED from Table 1.

MEASURED_ABSENT is not assigned. Statistical nondetection is not measured absence of an effect.

* C5 [DERIVED] “can harm learning” | evidence: S1, title; Abstract; Table 1 | grade: UNMEASURED for the unrestricted learning construct | support: UNTESTED | rests on: S1 (FULL_TEXT, Abstract, Experimental Design and Main Results) | falsifiers: discriminating observations showing that the examination difference does not correspond to reduced learning under the specified definition; direct construct-level discrimination not established.

CENTRAL CLAIM.

Layer declaration:
Measurand: immediate unassisted examination performance used as a learning proxy.
Range: reviewed mathematics material in the investigated school.
Instrument: same examination instrument as C3.
Grade: MEASURED_PRESENT for examination scores; UNMEASURED for durable learning as a broader construct.
Resolution: examination-score scale, not a calibrated learning-process scale.

The two measurement grades apply to distinct layers and must not be collapsed.

* C6 [DERIVED] “crutch” | evidence: S1, Potential Mechanism; S6, carried engagement analysis | grade: UNMEASURED for causal mediation | support: UNTESTED | rests on: S1 (FULL_TEXT, mechanism introduction and error-query procedure), S6 (CARRIED) | falsifiers: experimentally separating answer availability from correctness and other intervention differences and finding that answer substitution does not account for the examination effect; not established as tested.

Layer declaration:
Measurand: model-response errors and student-message behavior, linked to performance.
Range: deployed Base and Tutor interfaces.
Instrument: standardized model queries, conversation classifications and regression analysis.
Grade: UNMEASURED for the isolated causal mechanism.
Resolution: causal contribution of answer substitution UNDECLARED.

Additional claim inventory, retained without invented verbatim text:

C7 — Student perception versus assessed performance. Main Results, Student Perception; supplementary Appendix B.3. Verbatim extraction incomplete. Support UNTESTED. Grade UNDECLARED.

C8 — Limited detected heterogeneity. Main Results, Heterogeneity; supplementary Appendix B.4. Detailed interaction estimates not acquired. Support UNTESTED. Grade UNDECLARED.

C9 — Assisted grade dispersion changes. Main Results, Grade Dispersion; supplementary Appendix B.5. Exact index implementation not acquired. Support UNTESTED. Grade UNDECLARED.

C10 — Robustness to implementation deviations and attendance differences. Main Results, Robustness Checks; supplementary Appendix B.1, B.2 and B.6. Support UNTESTED. Grade UNDECLARED.

C11 — Model mathematical error rates. Potential Mechanism, GPT Errors vs. Student Performance; Figure 2. Main-text procedure and aggregate values acquired. Detailed coding and counts not independently checked. Support UNTESTED. Grade MEASURED_PRESENT for the reported response classifications.

C12 — Error-rate interactions and examination performance. Mechanism regression; carried from WO-GB1. Support UNTESTED. Grade UNDECLARED pending direct reacquisition of the relevant table.

C13 — Differences in student-message categories. Student Engagement; carried from WO-GB1. Support UNTESTED. Grade UNDECLARED pending direct reacquisition and classification verification.

C7–C13 are incomplete extraction entries, not fully compliant claim records.

INPUT AVERAGES:

* A1 “Control practice score mean” = 0.284 | population: included control-arm student-session observations | window: experimental practice sessions | stationarity: UNASSESSED | claims: C1, C2 | fitted to / split of / estimated from: empirical control-arm mean used as relative-effect denominator; not fitted to reproduce a target effect | source: S1, Table 1.
* A2 “Control examination score mean” = 0.321 | population: included control-arm student-session observations | window: immediate post-practice examinations | stationarity: UNASSESSED | claims: C3, C4 | fitted to / split of / estimated from: empirical control-arm mean, distinct outcome window from A1 | source: S1, Table 1.
* A3 “Previous-year normalized GPA” = individual-specific values, NODATA for the complete distribution | population: included students | window: preceding academic year | stationarity: UNASSESSED | claims: C1–C4 | fitted to / split of / estimated from: historical performance covariate used in current-session regression; regression coefficient fitted, not a universal fixed GPA value | source: S1, Eq. 1.
* A4 “Logical-error frequency by practice problem” = problem-specific values, NODATA for full vector | population: repeated Base responses to each practice problem | window: standardized query experiment | stationarity: UNASSESSED | claims: C6, C11, C12 | fitted to / split of / estimated from: separately sampled model responses used as explanatory inputs for student outcomes | source: S1, GPT Errors vs. Student Performance.
* A5 “Arithmetic-error frequency by practice problem” = problem-specific values, NODATA for full vector | population: same standardized response-generation experiment | window: same query experiment | stationarity: UNASSESSED | claims: C6, C11, C12 | fitted to / split of / estimated from: separately sampled responses, not observed individual student exposure | source: S1, GPT Errors vs. Student Performance.

A1–A5: PARTIAL declarations. None is classified FROZEN because population and window information are available.

The error-rate inputs A4 and A5 are estimated from a standardized response population different from actual student conversation trajectories. Transfer between these populations is an unresolved join.

Numerical checks:

A1 and C1: 0.137 / 0.284 = approximately 48.24%.

A1 and C2: 0.361 / 0.284 = approximately 127.11%.

A2 and C3: −0.054 / 0.321 = approximately −16.82%.

These calculations are DERIVED arithmetic checks. They are not regression replications.

INDEPENDENCE:

T03 — Card 03: RUN, PARTIAL.

I01 — Abstract versus Table 1:
SHARED_UPSTREAM.
Specific upstream: Bastani et al.‘s Turkish-school randomized classroom experiment and associated normalized student-session outcomes.
The abstract’s percentages are transformations of the reported treatment estimates and control means, not independent observations.

I02 — WO-GB1 versus WO-GB2:
SHARED_UPSTREAM.
Specific upstream: same PNAS article, same selecting and assessing model, overlapping acquired text.
The two assessment procedures remain separate records. Their agreement cannot be counted as independent replication.

I03 — Main regression versus problem-level regression:
SHARED_UPSTREAM.
Specific upstream: same school experiment and underlying practice/examination answers, differently aggregated.
Alternative specifications can provide sensitivity information without independent data lineage.

I04 — Practice and examination results:
Shared participant and intervention lineage. Different outcome instruments.
Neither outcome independently replicates the other.

I05 — Article’s productivity comparison with references 7–9:
UNDERDETERMINED.
The article cites prior productivity studies as consistent with its practice-performance findings.
Primary datasets and instruments of those studies not independently acquired. No independent-convergence classification assigned.

I06 — Article’s perceived-learning comparison with references 20–21:
UNDERDETERMINED.
Original measurement instruments and population definitions not independently acquired.

I07 — Article’s grade-dispersion comparison with references 7–9:
UNDERDETERMINED.
Whether the referenced skill-gap measures are commensurable with this publication’s HHI analysis remains unverified.

I08 — Toolkit provenance:
SHARED_UPSTREAM for the originating method families, as declared by the repository.
The C1 route adds an external selecting/executing assessor. It does not change the upstream lineage of the methods.

Full cited-study pairwise matrix: BLOCKED by incomplete primary-source acquisition.

No unaffected empirical finding is removed merely because its rendering shares upstream data.

OPEN BRANCHES:

T04 — Card 04: RUN, PARTIAL.

B1 — Answer substitution reduces independent practice.
Author-preferred explanation.
Cheapest discriminator: compare matched correctness conditions with and without direct answer availability; independently measure student-generated intermediate steps.
Study ran: interaction analysis and bundled Tutor comparison.
Isolated discriminator: NOT ESTABLISHED.
State: OPEN.

B2 — Incorrect AI feedback impairs later performance.
Author-discussed alternative.
Cheapest discriminator: link actual incorrect responses received by individual students to their later answers on corresponding problems.
Study ran: standardized model-error queries and corresponding-problem regression.
Actual exposure-linked causal discriminator: NOT ESTABLISHED.
State: OPEN.

B3 — Immediate feedback raises practice scores without increasing competence.
Source: S1, Main Results discussion following Table 1.
Cheapest discriminator: provide equivalent answer-checking feedback to a non-AI arm.
Study ran: differing feedback availability is described; isolated comparison not established.
State: OPEN.

B4 — Time allocation changes between arms.
Assessor-proposed explanation.
Cheapest discriminator: compare time spent generating independent solution steps, requesting assistance and reviewing feedback.
Study ran: conversation collection; full time-allocation evidence not established.
State: OPEN.

B5 — Intervention-specific strategy changes affect performance when the instrument is withdrawn.
Assessor-proposed explanation.
Cheapest discriminator: compare performance across assisted, immediately withdrawn and delayed independent conditions using matched tasks.
Study ran: assisted and immediate unassisted conditions.
Delayed discriminator: NOT ESTABLISHED.
State: OPEN.

B6 — Differences in teacher-provided problem knowledge explain Tutor outcomes.
Source: S1, Experimental Design.
Cheapest discriminator: factorial separation of teacher-supplied solution information from answer-withholding instructions.
Study ran: bundled intervention comparison.
Factorial discriminator: NOT ESTABLISHED.
State: OPEN.

B7 — Examination difference reflects reduced reinforcement rather than loss of existing competence.
Assessor-proposed explanation.
Cheapest discriminator: matched pre-intervention competence measurement and subsequent independent measurement.
Study ran: previous GPA adjustment; matched immediate pre/post competence instrument not established.
State: OPEN.

No mechanism branch is recorded as eliminated.

ASSUMED STABILITIES:

T05 — Card 05: RUN, PARTIAL.

* Classroom assignment: ASSESSED at the level of reported design; detailed balance unverified. S1, Experimental Design.
* Attendance comparability: ASSESSED by authors’ reported analysis; underlying results unverified. S1, Robustness Checks.
* Common lecture and examination conditions: ASSUMED from declared protocol. S1, Experimental Design.
* Grading comparability: ASSUMED from grader allocation and common rubric; calibration evidence not acquired. S1, Experimental Design.
* Practice-to-examination conceptual correspondence: ASSUMED from teacher-designed problem pairing; independent equivalence assessment not acquired. S1, Experimental Design.
* Historical GPA as current performance covariate: UNASSESSED for temporal stationarity. S1, Eq. 1.
* Model response distribution across standardized queries and real student interactions: UNASSESSED. S1, mechanism query protocol.
* Model configuration stability outside the experiment: UNASSESSED.
* Durability of examination differences: UNASSESSED.
* Cross-school and cross-domain transfer: UNASSESSED.
* Student versus researcher classification of assistance behavior: UNASSESSED.

Observer-position hypothesis:

PROPOSED: A student may classify requesting a solution as checking, completing an assigned task or managing limited time, while an external classifier may categorize the same interaction as insufficient engagement.

This is a candidate observer-position difference, not an established cultural or psychological finding.

Required discriminator: blind classification of matched interaction records by students and external assessors, with behavior, task conditions and classification rules held fixed.

Observer-position null sequence: BLOCKED; required coded corpus not held.

Frame probes: BLOCKED; no independently authored probe library available.

Lower-layer grounding:
NOT_APPLICABLE for quantitative thermodynamic or biomechanical scoring of the educational outcome. No explicit lower-layer violation identified in the inspected claims. This is not a physical-validity certification.

Additional card outputs:

T00 — Card 00, routing: RUN.
EMPIRICAL. Default routing includes Cards 00–10. No out-of-default card added. Ordinary design checks recorded before substantive card assessment.

T01 — Card 01, claims: RUN, PARTIAL.

Conditional rigidity:
The measured Base examination contrast retains its experimental antecedent. Generalizing it to all AI use would drop that antecedent.

Term drift:

Learning:
REFERENT_DRIFTED when the immediate examination indicator is expanded to durable skill acquisition or long-term productivity without a bridging measurement.

Performance:
REFERENT_HELD within the same declared outcome instrument.
UNJOINED between assisted practice and unassisted examination when treated as one undifferentiated outcome.

Engagement:
CANNOT_TELL_WITH_MATERIAL_IN_HAND for equivalence between conversation classifications and cognitive engagement.

Guardrails:
REFERENT_HELD for the complete deployed Tutor configuration.
REFERENT_DRIFTED if interpreted as answer-withholding instructions alone.

Source: S1, Abstract, Experimental Design, Main Results and mechanism introduction.

Executable conditional-claim comparison: NOT_RUN.

T02 — Card 02, premises: RUN, PARTIAL.

Join results:

C1–C2: COMMENSURABLE for comparison of normalized assisted practice outcomes within the study. A direct contrast still requires its own uncertainty estimate.

C3–C4: COMMENSURABLE for comparison of immediate unassisted examination outcomes. Nondetection in C4 is not an equivalence result.

C1–C3: UNJOINED(measurand). Assisted practice and unassisted examination differ in instrument and conditions.

C3–C5: UNJOINED(measurand). Immediate examination performance and durable learning require a bridging measurement.

C6–C11: UNJOINED(measurand). Model-response error frequencies do not directly measure causal displacement of student reasoning.

A4/A5–actual student exposure: INCOMMENSURABLE(range) unless transfer from standardized queries to actual interaction conditions is established.

MEASURED_DISCARDED:
Honors classrooms excluded by a declared allocation-based rule. Their outcomes are not silently merged into the principal sample.
Other discard rules: UNDECLARED where supplementary detail is required.

IMPOSED:
No unrestricted learning value is assigned as a measured quantity.
Any equivalence or durable-learning assertion without a corresponding instrument would require separate declaration and justification.

T06 — Card 06, records: RUN, PARTIAL.

TARGET:
Determine how AI-assisted practice affects learning and how tool configuration changes that effect.

RENDERING:
Practice scores, immediate unassisted examination scores, treatment coefficients, conversation classifications and model-error analyses.

Removing or changing a rendering does not close the target.

OBSERVED:
Published instrument descriptions and reported numerical entries.

DERIVED:
Relative changes, conditional joins, read-ceiling assessments and scope boundaries.

PROPOSED:
Additional mechanism discriminators, observer-position test and method-control experiments.

No decision surface silently resolved.

T07 — Card 07, read ceiling: RUN.

S1 permits assessment of directly reacquired sections.
S6 is CARRIED and cannot independently support grades above UNTESTED or MEASURED_* grades.
S3 and S5 remain unavailable for substantive grading.
No override applied.
No supplementary result reconstructed.
No claim is promoted solely because WO-GB1 previously reported it.

T08 — Card 08, instrument bounds: BLOCKED for complete procedure.

The retrieved card output was not available in full after tool-output truncation. Exact full-card execution is not claimed.

Visible instrument boundaries retained for subsequent testing:

* Score bounds.
* Rubric resolution.
* Task-domain restriction.
* Immediate examination timing.
* Practice/examination correspondence.
* Treatment duration.
* Model-query sampling.
* Conversation-classification resolution.
* Classroom-level assignment and clustering.

These are candidate bound declarations, not a completed Card 08 result.

T09 — Card 09, control: RUN.

The publication includes a conventional-practice randomized control arm. This is an actual experimental comparator.

The card additionally requires a method-null or wrong-rule control on which the detection procedure should not report the finding.

These control functions are not assumed interchangeable.

C1–C4:
Finding method: adjusted treatment-effect regression.
Proposed null control: rerun the complete estimator under valid classroom-level randomized reassignment or another independently specified null-input procedure.
Expected result: calibrated false-detection behavior under the declared null, rather than systematic recovery of the observed treatment effect.
Reported method-null control: NODATA.
Control state: not established from material held.
Support ceiling applied: UNTESTED.

C6:
Finding method: mechanism interpretation using model-error and interaction analysis.
Proposed wrong-rule control: matched interaction records containing independently verified reasoning, including answer requests used only for checking.
Expected result: the classifier does not systematically treat verified independent reasoning as answer substitution.
Reported control: NODATA.
Support: UNTESTED.

C11:
Finding method: manual model-response error classification.
Proposed known-answer control: independently prepared correct, logically incorrect and arithmetically incorrect responses.
Expected result: correct responses not categorized as errors; distinct error classes recovered.
Reported calibration control: NODATA.
Support: UNTESTED.

Control selection provenance:
GPT selected these proposed controls after seeing the main results. They are not outcome-blind or executed controls.

Important distinction:
UNTESTED here is a toolkit support classification under the strict Card 09 requirement. It does not mean the publication lacked randomized treatment comparisons or statistical hypothesis tests.

Whether the ordinary randomized comparator satisfies Card 09 for these empirical treatment claims is retained as a toolkit interpretation decision rather than silently resolved.

T10 — Card 10, objective: RUN.

The paper compares intervention performance and discusses improved educational outcomes. No universal optimum is established.

Measure A:
Normalized assisted practice performance.
Direction: higher.
Range: included experimental practice sessions.

Point-estimate ordering:
Tutor > Base > Control.

Measure B:
Normalized immediate unassisted examination performance.
Direction: higher.
Range: included experimental examinations.

Point-estimate ordering:
Control > Tutor > Base.

Source: S1, Table 1.

Both rankings are DERIVED from reported adjusted coefficients relative to control.

Optimum agreement: NO.
Remaining-order agreement: NO.

The examination ordering is not a claim that all pairwise differences are statistically distinguishable.

Measure C:
Long-term retention.
Ordering: NODATA.

Measure D:
Performance of the continuously coupled student-AI system outside the experimental sessions.
Ordering: NODATA.

Measure E:
Implementation cost, including teacher preparation.
Ordering: NODATA.

No combined objective function, weighting or preferred intervention is imposed.

MISSES:

* T01 / T02 — E1_DROPPED_VARIABLE: The broad learning rendering lacks a measured temporal retention dimension. Source: S1, Experimental Design and Main Results.
* T02 — E3_DEFAULTED_SLOT: Transfer from standardized model-error frequencies to actual student-specific exposure is not established. Source: S1, GPT Errors vs. Student Performance.
* T04 — E1_DROPPED_VARIABLE: Separate causal contributions of answer restrictions and teacher-supplied solution information are not identified by the bundled treatment contrast. Source: S1, Experimental Design.
* T05 — E4_UNCHECKED_OBSERVER: Observer-position effects on interpretation of student interaction categories remain untested in material held.
* Design check, measurement validity — E4_UNCHECKED_OBSERVER: Independent verification of grader calibration is unavailable. This is an assessment gap, not evidence that calibration was absent from the study.
* T09 — UNCLASSIFIED: Independent method-null calibration was not established from acquired material.
* T08 — UNCLASSIFIED: Complete bound-card execution blocked by retrieval-output truncation.
* Source acquisition — UNCLASSIFIED: Supplement unavailable.

No E2_STALE_CONDITIONS finding assigned. Historical conditions are bounded, but no demonstrated use of a stale value outside its valid conditions was established.

DECLINED:

* Scientific validity verdict: outside toolkit purpose.
* Universal educational quality score: outside toolkit purpose.
* Supplement-dependent scoring: BLOCKED by acquisition.
* Preregistration correspondence: NOT_CHECKED.
* Raw-data regression reproduction: NOT_RUN.
* Complete cited-study independence matrix: BLOCKED by source coverage.
* Executable conditional-claim comparison: NOT_RUN.
* Observer-position executable: BLOCKED by missing inputs.
* Frame-probe executable: BLOCKED by missing independently authored probes.
* Complete Card 08 execution: BLOCKED by incomplete card text.
* Complete verbatim claim extraction: limited to short excerpts; remaining claims explicitly inventoried as incomplete.
* assess.py CLI handoff, check and report: NOT_EXECUTED.

The AI entry prompt’s reasoning route was used. No machine-generated VALID status or machine-generated report is claimed.

DECISIONS:

* D1 Admit this as a C1 independent toolkit run [UNRESOLVED] — external selection and execution are recorded, but completeness and CLI verification remain open.
* D2 Treat immediate unassisted examination scores as the relevant learning indicator [UNRESOLVED] — depends on the actual educational decision and its required measurement window.
* D3 Extend the result to durable skill acquisition [DEFERRED] — missing bridging measurement.
* D4 Attribute the treatment difference specifically to answer-withholding guardrails [UNRESOLVED] — bundled intervention components remain unseparated.
* D5 Treat Tutor and control as equivalent [UNRESOLVED] — no equivalence tolerance or appropriate test established.
* D6 Treat the randomized conventional-practice comparator as sufficient under Card 09 [UNRESOLVED] — distinction between experimental comparison and independent method-null calibration requires clarification.
* D7 Select a preferred intervention [NOT_APPLICABLE] — this work order supplies no deployment decision or objective weighting.
* D8 Resolve supplementary-dependent claims [DEFERRED] — supplement NOT ACQUIRED.
* D9 Establish independent convergence with prior studies [DEFERRED] — primary-source lineage incomplete.
* D10 Accept the structured record as CLI-valid [UNRESOLVED] — assess.py check not executed.

INCOMPLETENESS:

HEADLINE: PARTIAL C1 CANDIDATE RUN. NOT A COMPLETE OR MACHINE-VALIDATED TOOLKIT REPORT.

CENTRAL CLAIMS AFFECTED:
C3 and C5.

UNTESTED:
Independent method-null calibration.
Isolated causal mechanism.
Observer-position hypothesis.
Transfer to durable learning.

UNDETERMINED:
Complete cited-study independence.
Equivalence between Tutor and control.
Supplement-dependent analysis details.

UNDECLARED:
Exact rubric resolution.
Complete error-rate input vectors.
Detailed classification reliability.
Full Card 08 execution.

PARTIAL INPUT AVERAGES:
A1–A5 retain unassessed stationarity.
A4–A5 additionally retain a population-transfer gap.

UNVERIFIED INPUTS:
Supplementary information.
Preregistration correspondence.
Raw datasets and statistical execution.
Carried WO-GB1 mechanism details not directly reacquired.

OPEN DECISIONS:
D1–D6 and D8–D10.

PROCEDURAL LIMITS:
The exact AI entry prompt was retrieved and used as the governing procedure. However, the requested full execution was not completed.

Some retrieved method-card text was truncated before full inspection. Claim extraction is incomplete. The CLI handoff was not executed.

The incompleteness inventory above is manually declared, not generated by assess.py. This is a deviation from the prompt’s final CLI instructions and must remain visible.

No VALID or VALID — FLAGGED result is asserted.

INDEPENDENCE LIMIT:
Same GPT model selected the publication, performed WO-GB1 and performed WO-GB2. This satisfies the recorded external-selection route but does not establish independent replication between the two assessments.

NO POSTING.
NO REPOSITORY MODIFICATION.
NO C1 CLOSURE CLAIM.

END RECORD — WO-GB2