---
agent: GPT
model_self_reported: GPT-6.2
date: 2026-12-03 (received 17:32 CST, per source header)
work_order: WO-GB1 (named WO-G1 in the body; renamed 2026-12-03 to avoid an ID collision in JinnZ2)
source: JinnZ2/JinnZ2 claude/dispatch/queue-2026-12-03 @dbb1feeb dispatch/returns/2026-12-03_gpt_WO-GB1_bastani-reading.md, lines 10 to end
body_sha256: bdd37326327b3fff8d7eabaa16f5df4c6f1f6999195e08089eabd9e97c240cfe (lines 10 to end of this file, no trailing newline)
---

STUDY-APERTURE — C1 CANDIDATE READING RECORD

WORK ORDER: WO-G1
DATE: 2026-12-03
READER: GPT
MODEL: GPT-6.2, self-reported
STATUS: MAIN TEXT READ / SUPPLEMENT BLOCKED / REPLICATION NOT PERFORMED
POSTING: NOT AUTHORIZED — NOT POSTED

A. Study identification and selection provenance

Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., and Mariman, R.

Generative AI without guardrails can harm learning: Evidence from high school mathematics.

PNAS 122(26), e2422633122 (2025).

DOI: 10.1073/pnas.2422633122
PMC: PMC12232635

Bibliographic numbers above are copied identifiers, not calculated quantities.

SELECTION DISCLOSURE: I selected this study on 2026-12-03. Selection was not outcome-blind.

The study offers a useful reading-method test because its headline construct, learning, is distinguishable from its operational measurement, examination performance. It also permits investigation of causal attribution, statistical transformations, intervention composition and extrapolation.

The study is not treated as representative of the entire literature on AI-assisted learning.

B. Numerical provenance convention

[C] — COPIED: numerical value transcribed from the published text or table. Not independently reproduced from underlying observations.

[R] — RECOMPUTED: arithmetic independently calculated from published values. Does not constitute replication of the statistical model.

[NC] — NOT CHECKED: underlying numerical result not independently established.

Section labels, source locators, dates and identifiers are metadata rather than measured quantities.

C. Acquisition and reading depth

Primary source:
https://www.pnas.org/doi/10.1073/pnas.2422633122

Alternative source:
https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/

Data and code:
https://github.com/obastani/GenAICanHarmLearning

READ DEPTH BY SECTION:

* Significance statement: FULL TEXT READ.
* Abstract: FULL TEXT READ.
* Introduction: FULL TEXT READ.
* Experimental Design: FULL TEXT READ.
* Main Results: FULL TEXT READ.
* Student-level regression specification: EQUATION AND VARIABLE DEFINITIONS READ.
* Main regression table: NUMERICAL ENTRIES AND NOTES READ.
* Problem-level specification: EQUATION READ.
* Student Perception: FULL TEXT READ.
* Heterogeneity: FULL TEXT READ.
* Grade Dispersion: FULL TEXT READ.
* Robustness Checks: FULL TEXT READ.
* Potential Mechanism: FULL TEXT READ.
* GPT Errors vs. Student Performance: FULL TEXT AND REGRESSION TABLE READ.
* Student Engagement: FULL TEXT READ.
* Discussion: FULL TEXT READ.
* Limitations: FULL TEXT READ, including final discussion paragraphs and relevant footnotes.
* Figures: CAPTIONS AND ACCOMPANYING TEXT READ; graphical details not independently extracted.
* Data availability: READ.
* Author contributions and competing interests: READ.
* References: BIBLIOGRAPHIC INVENTORY READ; cited studies not independently assessed.
* Article footnotes: READ.
* Correction: publisher’s change-history description read; separate correction notice not independently examined.
* Supplementary Information: BLOCKED.
* Preregistration: link identified; underlying registration not independently compared against published analysis.
* Data repository: README and data dictionary read.
* Raw observations: NOT ANALYZED.
* Statistical scripts: NOT EXECUTED.

The PMC article initially returned a browser challenge. The publisher supplied the main article.

Supplement acquisition attempts through both PNAS and PMC failed.

Supplement filename:
pnas.2422633122.sapp.pdf

No claim of complete supplementary reading is made.

D. Common experimental conditions

Source: Experimental Design; regression specification; assignment footnote.

Location: a Turkish secondary school.

Period: autumn semester, academic year 2023–2024 [C].

Population: approximately 1,000 students [C], across approximately 50 classrooms [C], in grades 9–11 [C].

Exposure: four sessions [C], each lasting 90 minutes [C].

Curricular coverage: approximately 15% [C] of the semester’s mathematics material.

The material had previously been taught. The experiment therefore concerns review, reinforcement and subsequent application, rather than exclusively first acquisition of unfamiliar concepts.

Treatment assignment operated at classroom level, with an optimization procedure incorporating observable characteristics and scheduling constraints.

Regular classrooms were populated through random student assignment. Honors classrooms were excluded from the principal analysis.

Treatment conditions:

CONTROL: conventional study resources.

BASE: GPT-4 conversational assistance during practice.

TUTOR: the same underlying model, supplemented with teacher-supplied solutions, anticipated errors and instructional constraints.

Each condition included a common instructional component, a differentiated practice component and a subsequent examination without assistance.

The treatment contrast includes the complete implemented intervention, not merely the presence or absence of an abstract property called AI.

E. Main claim decomposition

CLAIM A — GPT Base increases assisted practice performance

SOURCE: Main Results, Table 1.

MEASURED VARIABLE: Rubric-scored mathematics practice answers.

CONSTRUCT: Task performance with assistance available.

CONDITIONS: Base assignment compared with conventional study resources during the practice period.

TRANSFORMATIONS: Normalized scores; covariate-adjusted regression with classroom-clustered uncertainty estimates.

STATISTICAL RESULT: Coefficient +0.137 [C]; SE 0.031 [C]; control mean 0.284 [C]; reported relative improvement 48% [C]; P below 0.01 [C].

INTERPRETATION: Access to the Base intervention increased assessed practice performance.

EXTRAPOLATION BOUNDARY: Does not establish increased independent competence, retention or learning.

CLAIM B — GPT Tutor increases assisted practice performance

SOURCE: Main Results, Table 1.

MEASURED VARIABLE: Rubric-scored mathematics practice answers.

CONSTRUCT: Task performance under structured assistance.

CONDITIONS: Tutor assignment compared with conventional study resources.

TRANSFORMATIONS: Same normalized outcome and regression structure as Claim A.

STATISTICAL RESULT: Coefficient +0.361 [C]; SE 0.032 [C]; control mean 0.284 [C]; reported relative improvement 127% [C]; P below 0.01 [C].

INTERPRETATION: The complete Tutor intervention improved assisted task performance.

EXTRAPOLATION BOUNDARY: The effect cannot be assigned exclusively to hint restrictions because the intervention also supplied additional problem-specific knowledge.

CLAIM C — GPT Base reduces subsequent unassisted examination performance

SOURCE: Main Results, Table 1; designated primary outcome.

MEASURED VARIABLE: Scores on unassisted mathematics examination problems.

CONSTRUCT: Short-term independent application of reviewed material, used as a proxy for learning.

CONDITIONS: Examination following the Base practice intervention; no AI available during the examination.

TRANSFORMATIONS: Normalized examination scores and adjusted intention-to-treat regression.

STATISTICAL RESULT: Coefficient −0.054 [C]; SE 0.022 [C]; control mean 0.321 [C]; reported relative reduction 17% [C]; P below 0.05 [C].

INTERPRETATION: Assignment to the Base intervention produced poorer subsequent independent examination performance relative to control.

EXTRAPOLATION BOUNDARY: Does not demonstrate permanent skill loss, deterioration relative to each student’s initial ability, or a general reduction in learning across domains.

CLAIM D — GPT Tutor mitigates the negative examination outcome

SOURCE: Main Results, Table 1.

MEASURED VARIABLE: Unassisted examination scores.

CONSTRUCT: Short-term independent mathematical performance after structured assistance.

CONDITIONS: Tutor practice assignment followed by the common unassisted examination.

TRANSFORMATIONS: Adjusted intention-to-treat comparison with control.

STATISTICAL RESULT: Coefficient −0.004 [C]; SE 0.013 [C]; statistically nonsignificant.

INTERPRETATION: The Tutor estimate is closer to the control condition than the Base estimate.

EXTRAPOLATION BOUNDARY: Nonsignificance does not establish equivalence, absence of harm, or improved learning. A direct Base-versus-Tutor contrast requires its own uncertainty estimate [NC].

CLAIM E — Student perceptions diverge from assessed outcomes

SOURCE: Student Perception subsection.

MEASURED VARIABLE: Questionnaire responses and examination scores.

CONSTRUCT: Perceived learning and perceived performance versus assessed performance.

CONDITIONS: Post-session reporting under the assigned interventions.

TRANSFORMATIONS: Survey-response coding and statistical comparison; detailed coding in inaccessible supplement [NC].

STATISTICAL RESULT: Authors report optimistic perceptions relative to observed outcomes; coefficients and uncertainty estimates [NC].

INTERPRETATION: Subjective assessments may fail to track examination performance.

EXTRAPOLATION BOUNDARY: Does not establish that participants generally lack metacognitive competence or cannot evaluate other benefits of assistance.

CLAIM F — Limited detected treatment heterogeneity

SOURCE: Heterogeneity subsection.

MEASURED VARIABLE: Outcome variation associated with student characteristics.

CONSTRUCT: Conditional variation in treatment response.

CONDITIONS: Prespecified characteristics concerning ability, resources and effort.

TRANSFORMATIONS: Subgroup or interaction analyses; detailed specification [NC].

STATISTICAL RESULT: Authors report limited statistically significant heterogeneity, particularly for examinations; individual estimates [NC].

INTERPRETATION: The reported analysis detects little systematic variation across the examined characteristics.

EXTRAPOLATION BOUNDARY: Failure to detect heterogeneous effects does not establish homogeneous effects.

CLAIM G — Assisted grade dispersion decreases

SOURCE: Grade Dispersion subsection.

MEASURED VARIABLE: Distribution of student scores.

CONSTRUCT: Dispersion in assessed performance.

CONDITIONS: Assisted practice and subsequent unassisted examination considered separately.

TRANSFORMATIONS: Herfindahl–Hirschman index; exact implementation and normalization [NC].

STATISTICAL RESULT: Authors report reduced assisted dispersion but no significant examination effect; coefficients [NC].

INTERPRETATION: The measured distributional benefit was not established after assistance was removed.

EXTRAPOLATION BOUNDARY: Score concentration is not interchangeable with equality of competence or educational opportunity.

CLAIM H — GPT Base generates mathematical errors

SOURCE: Potential Mechanism, GPT Errors vs. Student Performance.

MEASURED VARIABLE: Correctness and categorized errors in generated answers.

CONSTRUCT: Model reliability under a standardized query protocol.

CONDITIONS: 57 practice problems [C], queried 10 times each [C], with resets between queries.

TRANSFORMATIONS: Manual classification into correct responses, logical errors and arithmetic errors.

STATISTICAL RESULT: Correct 51% [C]; logical errors 42% [C]; arithmetic errors 8% [C].

INTERPRETATION: The tested Base configuration was unreliable for this query and problem population.

EXTRAPOLATION BOUNDARY: Does not establish error frequencies for all actual student interactions, alternative prompts or subsequent model versions.

CLAIM I — Model errors affect assisted performance

SOURCE: Mechanism regression, Table 2.

MEASURED VARIABLE: Problem-level scores and separately estimated model error rates.

CONSTRUCT: Association between model reliability and intervention effectiveness.

CONDITIONS: Corresponding practice and examination problems.

TRANSFORMATIONS: Treatment-by-error-rate regression interactions.

STATISTICAL RESULT: Base logical-error interaction during practice −0.448 [C], SE 0.036 [C]; arithmetic-error interaction −0.492 [C], SE 0.117 [C]; both P below 0.01 [C].

INTERPRETATION: Estimated Base benefits were smaller on problems where the model was less reliable.

EXTRAPOLATION BOUNDARY: Error rates were not independently randomized. The analysis does not isolate the causal effect of receiving a particular erroneous response.

CLAIM J — Error-related examination effects are not detected

SOURCE: Mechanism regression, Table 2.

MEASURED VARIABLE: Unassisted scores on problems corresponding to the practice problems.

CONSTRUCT: Persistence of effects associated with model errors.

CONDITIONS: Examination after the assisted intervention.

TRANSFORMATIONS: Corresponding-problem error-rate interactions.

STATISTICAL RESULT: Base logical-error interaction −0.029 [C], SE 0.040 [C]; arithmetic-error interaction −0.099 [C], SE 0.056 [C]; neither marked significant.

INTERPRETATION: The analysis does not establish persistence of these error-related associations into examination performance.

EXTRAPOLATION BOUNDARY: Nondetection does not eliminate misleading feedback as a possible contributing mechanism.

CLAIM K — Interaction behaviour differs between tools

SOURCE: Student Engagement subsection and Figure 3 caption.

MEASURED VARIABLE: Student message frequency and categorized message content.

CONSTRUCT: Interaction style, interpreted by authors as engagement.

CONDITIONS: Base and Tutor interfaces during practice.

TRANSFORMATIONS: NLP clustering, manual cluster naming and aggregation of conversation categories.

STATISTICAL RESULT: Initial answer-request or question-repetition rates were 56% [C] for Base and 42% [C] for Tutor. Across first interactions with individual problems in the initial session, rates were 67% [C] and 37% [C], respectively.

INTERPRETATION: Interaction patterns differed between the deployed tools.

EXTRAPOLATION BOUNDARY: Message categories do not directly measure comprehension, cognitive effort, copying or independent reasoning.

The two reported percentages for each arm have different aggregation populations. They must not be represented as a directly measured longitudinal change within the same observations.

CLAIM L — Answer substitution is the principal mechanism

SOURCE: Potential Mechanism and Discussion.

MEASURED VARIABLE: Message classifications, message frequency, model error rates and student scores.

CONSTRUCT: Displacement of independent problem-solving activity by generated solutions.

CONDITIONS: The deployed Base and Tutor interventions.

TRANSFORMATIONS: Combination of observational interaction analysis and treatment/error-rate regression.

STATISTICAL RESULT: Supporting results appear in Claims H–K; an independently identified causal mediation coefficient [NC].

INTERPRETATION: Answer substitution is a plausible explanation consistent with the reported observations.

EXTRAPOLATION BOUNDARY: The experiment does not uniquely identify this mechanism or quantify its contribution relative to competing mechanisms.

F. Independent numerical checks

These are arithmetic checks, not raw-data replication.

BASE PRACTICE:

0.137 [C] divided by 0.284 [C] gives 48.24% [R].

Consistent with the published 48% [C].

TUTOR PRACTICE:

0.361 [C] divided by 0.284 [C] gives 127.11% [R].

Consistent with the published 127% [C].

BASE EXAMINATION:

−0.054 [C] divided by 0.321 [C] gives −16.82% [R].

Consistent with the published −17% [C].

TUTOR EXAMINATION:

−0.004 [C] divided by 0.321 [C] gives −1.25% [R].

This is a point-estimate transformation, not a demonstrated negative treatment effect.

ABSOLUTE VERSUS RELATIVE CHANGE:

Base practice: +13.7 percentage points [R] on the normalized scale.

Tutor practice: +36.1 percentage points [R].

Base examination: −5.4 percentage points [R].

Tutor examination: −0.4 percentage points [R].

The headline percentages are relative to control means. They are not percentage-point changes.

ERROR CATEGORY TOTAL:

51% [C] + 42% [C] + 8% [C] = 101% [R].

This is compatible with independently rounded categories. Exact category counts and exclusivity were not checked.

QUERY COUNT:

57 [C] × 10 [C] = 570 scheduled response-generation trials [R].

Actual completed and classified trial count [NC].

OBSERVATION UNIT:

Main regression observations: 2,848 [C] per outcome.

These are student-session observations, not an independent sample of 2,848 distinct students.

The classroom is the reported clustering unit.

G. Measurement and inference boundaries

The following are independent reader observations, not additional experimental findings.

G-A — Construct substitution

Learning is a latent process. Examination scores are observable outcomes influenced by that process and other conditions.

The article provides a defensible operational indicator of short-term learning, but the indicator is not identical to the full construct.

G-B — Counterfactual versus temporal decline

The Base examination coefficient compares assigned groups.

It does not establish that individual students became less capable than they were before the intervention.

A reduced benefit from practice and an actual loss of previously acquired competence are distinct possibilities.

G-C — Compound intervention

Tutor differs from Base in multiple coupled dimensions:

* Access to teacher-generated solutions.
* Hint restrictions.
* Anticipated mistake information.
* Feedback structure.
* Suggested interaction prompts.

Consequently, the effect of the entire configuration is identifiable more readily than the separate contribution of each component.

G-D — Absence versus equivalence

The nonsignificant Tutor examination coefficient cannot be translated into proof of equivalence to control.

An equivalence claim requires a defined tolerance and an appropriate statistical test.

G-E — Mechanism identification

Randomization of tool assignment does not automatically randomize the subsequent behaviours induced by the tool.

Copying, checking, requesting assistance and time allocation may all participate in the observed effect.

The mechanism analysis supports a candidate explanation without uniquely identifying it.

G-F — Classification dependence

The authors classify a conversation as superficial when it contains any message in the designated superficial categories.

This creates a strict aggregation rule: a conversation containing substantial reasoning can still receive that classification.

The resulting variable measures compliance with the classification rule, not the total amount of reasoning in the conversation.

G-G — Statistical denominator

The relative improvement estimates depend on the control mean.

A large relative increase does not imply a corresponding absolute increase in general competence.

G-H — Instrument withdrawal

The examination deliberately removes access to the assisting instrument.

This is appropriate for measuring independent task execution.

It does not measure sustained performance of the coupled student-tool system, nor does it establish that independent execution is the only relevant educational objective.

G-I — Model specificity

The intervention used GPT-4 in its historical deployment context.

The evidence cannot automatically be transferred to later model configurations, different prompts or different interaction protocols.

H. Robustness and unresolved verification

The authors report five class-session implementation deviations [C].

The principal analysis retains assignment status through intention-to-treat estimation.

The article reports qualitatively similar results under alternative specifications and no detected differential attendance attrition.

Independent verification of those statements remains incomplete.

Outstanding checks:

* Exact participant counts by arm.
* Exact classroom allocation and randomization procedure.
* Covariate balance.
* Missing-data handling.
* Grader agreement and rubric implementation.
* Supplementary regression estimates.
* Preregistered versus final specification correspondence.
* Direct Base-versus-Tutor contrast.
* Multiple-testing treatment.
* Cluster-level sensitivity.
* Survey-response coding.
* NLP clustering and classification stability.
* Dispersion-index implementation.
* Exact model-response category counts.
* Raw-data and code reproducibility.

STATUS: NOT CHECKED unless explicitly established elsewhere in this record.

I. Author-declared limitations

The published discussion restricts the experiment to its school, mathematical subject matter, historical model deployment and immediate outcome window.

The authors explicitly acknowledge that longer-term outcomes and more controlled mechanism experiments remain necessary.

This matters because the title’s general language is broader than the experimentally observed population.

The word “can” in the title is important: a demonstrated possibility under specified conditions is not equivalent to a universal claim.

J. C1 candidate assessment

The study is suitable as a candidate for testing whether a reading method preserves distinctions among:

* Observation and construct.
* Measurement and interpretation.
* Intervention assignment and actual use.
* Relative and absolute change.
* Statistical nondetection and equivalence.
* Causal treatment effect and candidate mechanism.
* Independent performance and coupled-system performance.
* Experimental conditions and extrapolated claims.

This suitability assessment is not a methodological certification of the study.

The study’s principal outcome is sufficiently explicit to support a constrained reading exercise.

The supplementary acquisition failure prevents closure of the complete evidence chain.

K. Minimum defensible claim

Under the investigated classroom conditions, assignment to the Base AI-assisted practice intervention increased assisted mathematics scores but reduced subsequent unassisted examination scores relative to conventional practice.

The Tutor intervention increased assisted scores, while its subsequent examination estimate was statistically indistinguishable from control.

These results support a condition-specific distinction between assisted performance and subsequent independent performance.

They do not independently establish long-term learning loss, universal AI-related harm or a uniquely identified causal mechanism.

L. Source register

Published article:
https://www.pnas.org/doi/10.1073/pnas.2422633122

Principal numerical results:
Main Results, Table 1.

Mechanism regression:
Potential Mechanism, Table 2.

Interaction analysis:
Student Engagement, Figure 3 and associated text.

Author limitations:
Final paragraphs of Discussion.

Preregistration:
https://aspredicted.org/4DL_Q3J

Supplement:
https://www.pnas.org/doi/suppl/10.1073/pnas.2422633122/suppl_file/pnas.2422633122.sapp.pdf

Data and code:
https://github.com/obastani/GenAICanHarmLearning

M. Completion attestation

Main article prose: READ.

Principal numerical tables: READ.

Headline arithmetic: RECOMPUTED.

Supplement: NOT ACQUIRED.

Preregistration correspondence: NOT CHECKED.

Statistical replication: NOT PERFORMED.

Selection: SELF-SELECTED, NOT OUTCOME-BLIND.

Claim grouping: Reader-selected analytical decomposition; not an author-supplied taxonomy.

Repository modification: NONE.

C1 admission decision: NOT MADE.

FINAL STATUS: CANDIDATE READING RECORD — PARTIAL EVIDENCE CLOSURE.

END RECORD