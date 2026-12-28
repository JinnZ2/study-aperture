#!/usr/bin/env bash
# Rebuild both assessment records and reports for this audit from the CLI. CC0, co-authored.
# Every paper value below is CARRIED: read on 2026-12-06 through a fetch tool whose answers are a
# summarizing model's reading of the arXiv page, not the bytes. Quotes are as that tool returned
# them and are NOT verified verbatim. So every source is CARRIED and every claim stays UNTESTED
# (Card 07 ceiling). Run from the repository root:
#     bash audits/arxiv-2609.22512-2612.05742-error-dependence-2026-12-06/build.sh
set -eu
D=audits/arxiv-2609.22512-2612.05742-error-dependence-2026-12-06
A="python3 assess.py"
VIA="CARRIED: WebFetch extraction 2026-12-06 (a summarizing model's reading; quotes not byte-verified)"

# ============================ arXiv 2609.22512 =====================================
F=$D/assessment_2609.22512.json
U=https://arxiv.org/pdf/2609.22512
rm -f "$F"
$A init --file $F --title "Hossain, Yousefi, Lim (Univ. of Central Florida), Agreement Overstates Evidence: Error Dependence in LLM Judge Consensus (arXiv 2609.22512v1, 18 Sep 2026)" \
  --type EMPIRICAL --citation "arXiv:2609.22512v1, $U" \
  --materials "$VIA. Three extraction passes over the PDF text (chars 0-100000 twice, 100000-152078 once). The fetch service's stored copy is dated 2026-10-31. No PDF bytes held; no sha256." \
  --context "Owner, voice 2026-12-06 14:02: dig into the metrology of the papers behind 'model families' errors are correlated' before measuring the same thing on JinnZ2's own cross-family work orders. Not a verdict on the paper."
$A source --file $F --id S1 --location "$U" --depth CARRIED \
  --detail "WebFetch extraction (summarizing model) of the arXiv PDF text, three passes, 2026-12-06" \
  --basis "the fetch tool returns a model's answer about the page, not the page"

$A design --file $F --check measurement_validity --state CHECKED --source "$U" --error-type E4_UNCHECKED_OBSERVER \
  --finding "An error is e_ij = 1[v_ij != y*_j] against reference labels; who produced the labels is NOT_STATED beyond 'reference labels' (sec. 3). An item whose reference label is wrong makes every judge that answers it correctly count as wrong together, which raises measured error correlation. The authors name the risk: 'structured label bias could still distort the dependence estimate' (sec. 6). Not separated in the extracted text."
$A design --file $F --check uncertainty --state CHECKED --source "$U" \
  --finding "Percentile 95% CIs from 2,000 pair-bootstrap resamples (Table 1, App. C.4). Frontier three-provider rho = 0.56 [0.42, 0.68]: the interval is wide; its lower end equals the cross-provider point estimate 0.42."
$A design --file $F --check preregistration --state CHECKED --source "$U" --error-type E3_DEFAULTED_SLOT \
  --finding "'preregistered' is used (App. I.3, App. J; and a hypothesis that within-family correlation would exceed across-family) with no registry name, link or date in the extracted text: the claim of preregistration cannot be checked."
$A design --file $F --check missing_data --state CHECKED --source "$U" \
  --finding "1,195 RewardBench v2 pairs calibrated; 1,133 answered by every judge in the main bank (62 dropped); UltraFeedback 1,885 of 2,000; PKU-SafeRLHF 635 of 800. How unanswered items were handled in the correlation is NOT_STATED in the extract."
$A design --file $F --check selection --state CHECKED --source "$U" \
  --finding "A stratified subset of RewardBench v2; strata NOT_STATED in the extract. Frontier model versions and access dates NOT_STATED; App. M.2: 'Proprietary models may change over time, making exact replication less controlled.'"
$A design --file $F --check multiplicity --state CHECKED --source "$U" \
  --finding "No multiple-comparison correction found in the extract (NOT_STATED); many banks x benchmarks x prompt styles are compared."
$A design --file $F --check confounding --state CHECKED --source "$U" \
  --finding "Position bias is 'the only shared vulnerability evaluated in depth' (sec. 6). Shared training data, shared label error and item difficulty are not separated from 'error dependence' in the extract."

$A claim --file $F --id C1 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "Three frontier judges from different providers achieve 91–93% accuracy, yet their average error correlation is ρ¯ = 0.56" \
  --evidence "sec. 1; sec. 4.2 Table 1 row GPT+Claude+Grok (RewardBench) 0.56 [0.42, 0.68]; App. E.1 n_eff = 1.41" \
  --measurand "mean off-diagonal of a Ledoit-Wolf-shrunk correlation matrix of per-item binary error indicators (estimator not named in the extract) for GPT-5.6-sol, Claude Opus 5, Grok 4.5 on a 1,195-pair RewardBench v2 subset" \
  --falsifiers "re-labelling RewardBench items by independent annotators and recomputing: if the shared errors sit on mislabelled items, rho falls; another benchmark or date (the authors say estimates may not transfer)"
$A claim --file $F --id C2 --label DERIVED --support UNTESTED --grade UNDECLARED --source "$U" --central \
  --text "Judges from different providers are about as correlated as judges from the same provider." \
  --evidence "sec. 1; rests on Table 8 cross-provider frontier 0.42 [0.33, 0.51] vs Table 7 Gemini (3) 0.42 [0.32, 0.51]" \
  --measurand "difference between cross-provider and within-provider mean error correlation" \
  --falsifiers "within-provider banks for providers other than Google; App. M.2: 'Within-provider frontier dependence can therefore be estimated directly only for the Gemini judges.'"
$A claim --file $F --id C3 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "the ten judges only provide roughly as much statistical information as 3.5 independent judges" \
  --evidence "abstract; sec. 4.1 (3.51); Eq. 2 n_eff = n / (1 + (n - 1) ρ¯)" \
  --measurand "variance-effective number of judges under one shared (mean) pairwise correlation"
$A claim --file $F --id C4 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "In up to 28% of our comparisons, ignoring shared errors leads to the conclusion that one system is significantly" \
  --evidence "abstract (truncated in the extract); sec. 4.1: 'In 28% of panels, therefore, the pooled test reports significance while the pair-based test does not.'; Fig. 2A: 5,000 resampled 100-pair panels drawn with overlap from 250 Focus and 233 Factuality pairs" \
  --measurand "share of resampled panels where a test treating all votes as independent is significant and a pair-level test is not" \
  --falsifiers "the share depends on the chosen panel size and pool; a different panel size gives a different share"

$A average --file $F --id A1 --text "mean pairwise error correlation, three-provider frontier bank" --value 0.56 \
  --population "GPT-5.6-sol, Claude Opus 5, Grok 4.5 on a 1,195-pair stratified RewardBench v2 subset" \
  --window "one evaluation; access dates NOT_STATED" --stationarity UNASSESSED \
  --claim C1 --source "$U"
$A average --file $F --id A2 --text "mean pairwise error correlation, cross-provider frontier vs Gemini within-provider" --value 0.42 \
  --population "cross-provider frontier judges vs three Gemini judges, RewardBench" \
  --window "one evaluation; access dates NOT_STATED" --stationarity UNASSESSED \
  --claim C2 --source "$U"

$A tool --file $F --id T1 --card 03 --state RUN --source "$U" --error-type E3_DEFAULTED_SLOT \
  --output "C2 compares cross-provider dependence with within-provider dependence, but the within-provider side is one provider (Gemini, three judges; App. M.2). 'Same provider' in sec. 1 generalizes from one provider. Route: UNDERDETERMINED for providers other than Google."
$A tool --file $F --id T2 --card 07 --state RUN --source "$U" \
  --output "Read depth CARRIED for every claim: the extract is a summarizing model's reading. Two passes disagreed: the first pass on chars 100000-152078 returned 0.56 and the 28% sentence as NOT_STATED; a string search over chars 0-100000 found both in sec. 1, sec. 4.1 and Table 1. Nothing above UNTESTED until the PDF bytes are held and quotes match."
$A tool --file $F --id T3 --card 05 --state RUN --source "$U" \
  --output "Arithmetic recomputed from the carried numbers (recompute.py): n_eff = 1.41 for n = 3, rho = 0.56 is consistent within rounding; n_eff 3.51 for n = 10 implies rho = 0.205; 3.83 for n = 11 implies rho = 0.187. Consistency of the numbers with Eq. 2, not of the measurement."

$A decide --file $F --id D1 --state UNRESOLVED \
  --text "Can agreement among Indus, Kimi, GPT, Grok and Claude on a JinnZ2 work-order item be counted as independent evidence?"
$A decide --file $F --id D2 --state UNRESOLVED \
  --text "Is a shared deviation from a reference an error shared by the judges, or an error in the reference?"

$A check --file $F
$A report --file $F > $D/report_2609.22512.md

# ============================ arXiv 2612.05742 =====================================
F=$D/assessment_2612.05742.json
U=https://arxiv.org/html/2612.05742v1
rm -f "$F"
$A init --file $F --title "Wei, Ruan, Jiang, Lan, Mueller (Georgia Tech, Handshake AI, U. Washington, UTHealth Houston), Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages (arXiv 2612.05742v1, 3 Dec 2026)" \
  --type EMPIRICAL --citation "arXiv:2612.05742v1, $U" \
  --materials "$VIA. Two extraction passes over the HTML (chars 0-100000, 100000-200000); chars 200000-253249 not read. Appendices I and K (judge agreement, prompts) not reached. No bytes held; no sha256." \
  --context "Owner, voice 2026-12-06 14:02: dig into the metrology before measuring JinnZ2's own cross-family error dependence. Not a verdict on the paper."
$A source --file $F --id S1 --location "$U" --depth CARRIED \
  --detail "WebFetch extraction (summarizing model) of the arXiv HTML, two passes, 2026-12-06; last 53,249 characters not read" \
  --basis "the fetch tool returns a model's answer about the page, not the page"

$A design --file $F --check measurement_validity --state CHECKED --source "$U" --error-type E4_UNCHECKED_OBSERVER \
  --finding "'Peer review has no ground truth, so we evaluate the panel as a predictor of the recorded human process' (sec. 2). An 'error' is a deviation from human ratings (scores) or from the venue's decision. A shared deviation can be a shared mistake or a shared reading that the humans did not make; the measure cannot tell them apart. LLM error: residual of s_mp = a_m + b_m*h_p + e_mp against the mean human rating; human error: residual against a leave-two-out mean of the other humans (App. B, D). The reference differs between the two arms."
$A design --file $F --check confounding --state CHECKED --source "$U" --error-type E1_DROPPED_VARIABLE \
  --finding "Training-data contamination: 'Reviews and decisions of the earlier venues are likely in the models' training data' (sec. 2); App. C: recognized ICLR 2022 papers scored 0.86 points above humans, and excluding them dropped decision AUROC 0.86 -> 0.79. Memorized reviews would make models agree with each other and with humans for a reason that is not judgment. Families vs capability: 'The two panels differ in model capability as well as in family diversity' (App. F)."
$A design --file $F --check selection --state CHECKED --source "$U" --error-type E3_DEFAULTED_SLOT \
  --finding "'Submissions balance accepted and rejected papers' (sec. 2). Real acceptance rates are lower than one half, so the unanimous-error rates (11.2% panel, 5.8% human) and the 86% false-accept share are rates at a balanced mix, not at a venue's actual mix. Sampling method within strata NOT_STATED."
$A design --file $F --check uncertainty --state CHECKED --source "$U" \
  --finding "Paper-level bootstrap 95% intervals (Figs. 4, 5); human pairs averaged over 100 random pairs. Single draws at temperature 1.0 (Table 5): within-model sampling noise is not separated from between-model error in the extract."
$A design --file $F --check multiplicity --state CHECKED --source "$U" \
  --finding "Table 1 marks p < 0.05; no correction for many comparisons (venues x stages x remedies) found in the extract (NOT_STATED)."
$A design --file $F --check preregistration --state CHECKED --source "$U" \
  --finding "No preregistration found in the extract (NOT_STATED). Code and data promised: 'release our review traces, code, and human annotations'; project page yuxiangwei0808.github.io/llm-review-panels."
$A design --file $F --check missing_data --state CHECKED --source "$U" \
  --finding "'pre-discussion ratings exist only in unofficial snapshots of two venues' (limitations); App. C: the snapshots 'are not official records and may contain errors or biases.'"

$A claim --file $F --id C1 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" --central \
  --text "pairwise error correlation between LLMs is two to four times higher than between human reviewers (Table 11)" \
  --evidence "App. D, Table 11: ICLR 2021 0.62 vs 0.22; ICLR 2022 0.48 vs 0.23; NeurIPS 2022 0.59 vs 0.15; NeurIPS 2023 0.53 vs 0.15; ICLR 2025 0.48 vs 0.21; ICML 2025 0.36 vs 0.16" \
  --measurand "mean pairwise Pearson correlation of calibrated residuals; LLM residuals against the mean human rating, human residuals against a leave-two-out human mean" \
  --falsifiers "computing both arms against the same reference; separating sampling noise (temperature 1.0) and memorized items"
$A claim --file $F --id C2 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "eight LLMs provide the effective scoring power of only 3.0 humans on earlier venues and 2.4 on recent venues" \
  --evidence "Fig. 1; conversion procedure NOT_STATED in the extract; Table 10 gain ratio 59% / 85%" \
  --measurand "gain in Pearson correlation with a held-out human rating, converted to a number of humans (procedure not seen)"
$A claim --file $F --id C3 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "Sourcing models across distinct families or providers does not guarantee evaluative independence." \
  --evidence "conclusion; App. G.2: 'More families do not reduce the mistakes models share.' error covariance within 9% of the four-family panel; Table 16: strongest four models more correlated than weakest four" \
  --measurand "error covariance of panels with more vs fewer model families" \
  --falsifiers "a family comparison at equal capability (App. F says the panels differ in capability too)"
$A claim --file $F --id C4 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$U" \
  --text "all nine LLM area chairs reach the same wrong decision on 11.2% of papers with panel reviews, 5.8% with human reviews; 86% of the panel-review unanimous errors are false accepts" \
  --evidence "sec. 2 definition; sec. 3.3 (paraphrase assembled from the extract, not one verbatim sentence)" \
  --measurand "share of papers where nine LLM area chairs unanimously disagree with the official decision, on an accept/reject-balanced sample"

$A average --file $F --id A1 --text "unanimous wrong-decision rate" --value 11.2 \
  --population "1,404 submissions, six venues, balanced accepted/rejected" --window "venues 2021-2025; one model run" \
  --stationarity UNASSESSED --claim C4 --source "$U"

$A tool --file $F --id T1 --card 03 --state RUN --source "$U" --error-type E1_DROPPED_VARIABLE \
  --output "C3 'families' and model capability are not varied separately (App. F). Contamination (App. C) is a shared upstream: models that read the same public reviews share them. Route for 'family diversity -> independence': UNDERDETERMINED."
$A tool --file $F --id T2 --card 07 --state RUN --source "$U" \
  --output "Read depth CARRIED for every claim. One earlier summary relayed in conversation said adding families made errors more correlated; the targeted extract says 'More families do not reduce the mistakes models share' and gives no such increase. The earlier summary was wrong on that point."
$A tool --file $F --id T3 --card 05 --state RUN --source "$U" \
  --output "Table 11 ratios recomputed (recompute.py): 2.82, 2.09, 3.93, 3.53, 2.29, 2.25; the range 2.09-3.93 matches 'two to four times'. Consistency of the stated numbers, not of the measurement."

$A decide --file $F --id D1 --state UNRESOLVED \
  --text "Does a panel's shared deviation from humans show shared error, or a shared reading the humans did not make?"

$A check --file $F
$A report --file $F > $D/report_2612.05742.md
