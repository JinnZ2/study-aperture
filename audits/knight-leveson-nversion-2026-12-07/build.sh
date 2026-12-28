#!/usr/bin/env bash
# Knight & Leveson N-version independence experiment, through study-aperture. CC0, co-authored.
# Owner, voice 2026-12-07: "can we look into that study into the metrology of it and find exactly what was going
# wrong Was it a frame? Was everybody trained the same way? What was the causing of the ... convergence and the failure?"
# All sources CARRIED (fetch-tool summaries, 2026-12-07; quotes not byte-verified). Run from the repo root.
set -eu
D=audits/knight-leveson-nversion-2026-12-07
A="python3 assess.py"
F=$D/assessment_knight_leveson_1986.json
rm -f "$F"
P1="https://www.kth.se/social/files/564df871f2765419e306178d/KnightLeveson.pdf"
P2="https://ntrs.nasa.gov/api/citations/19870002808/downloads/19870002808.pdf"
P3="https://www.cs.washington.edu/homes/leveson/critics.pdf"
P4="https://arxiv.org/pdf/1409.7324"
P5="https://libraopen.library.virginia.edu/bitstreams/d8555996-531c-43f9-b9a7-b1c660091082/download"
$A init --file $F --title "Knight & Leveson, An Experimental Evaluation of the Assumption of Independence in Multiversion Programming (IEEE TSE, 1986)" \
  --type EMPIRICAL --citation "IEEE Transactions on Software Engineering SE-12(1), 1986, 96-109" \
  --materials "CARRIED: WebFetch summaries of a third-party summary page (P1), the authors' NASA progress report UVA/528243/CS87/101 (P2, scanned, garbled in places), the authors' reply to critics (P3), and a survey (P4). The TSE paper itself and Brilliant, Knight, Leveson (fault analysis) not read." \
  --context "Owner: what made independently written versions fail together: frame, training, spec, or something else? Bears on the families' decorrelation test (JinnZ2 tools/family_dependence) and the sealed build (tools/sealed_build)."
$A source --file $F --id S1 --location "$P1" --depth CARRIED --detail "third-party summary with a critique section" --basis "fetch-tool summary"
$A source --file $F --id S2 --location "$P2" --depth CARRIED --detail "authors' progress report, Sec. I-VIII" --basis "fetch-tool summary of a scanned PDF"
$A source --file $F --id S3 --location "$P3" --depth CARRIED --detail "authors' reply to critics" --basis "fetch-tool summary"
$A source --file $F --id S4 --location "$P4" --depth CARRIED --detail "Sec. 3.1, 5.1" --basis "fetch-tool summary"
$A source --file $F --id S5 --location "$P5" --depth CARRIED --detail "Brilliant, Knight & Leveson, UVA TR-86-20 (1986), printed pp.4, 11-13" --basis "read by GPT (WO-X16, WO-X17), not by Claude; listed as its own source on GPT's WO-X18 finding"

$A claim --file $F --id C1 --label OBSERVED --support UNTESTED --grade UNDECLARED --source "$P1" --central \
  --text "27 versions of a program were prepared independently from the same specification" \
  --evidence "Abstract; 27 senior and graduate students (9 UVA, 18 UCI), 0 to 10+ years experience; one million random tests; failure = a discrepancy from an oracle in the 241 Boolean outputs, or a fatal exception (TR-86-20 p.4, GPT WO-X16 E2 and WO-X17, CARRIED)" \
  --measurand "coincident failures across versions on the same input, against an independence model"
$A claim --file $F --id C2 --label DERIVED --support UNTESTED --grade UNDECLARED --source "$P1" \
  --text "versions will not fail independently (null of independence rejected)" \
  --evidence "Experimental Results: alpha 0.01, z = 100.55; two versions failed together on one input 551 times; eight together, twice" \
  --measurand "observed vs expected count of jointly failing inputs"
$A claim --file $F --id C3 --label DERIVED --support UNTESTED --grade UNDECLARED --source "$P2" \
  --text "it is sensitivity to special cases in the input that causes coincident failures" \
  --evidence "Sec. IV p.6: 45 faults in 27 programs; 'various different and apparently unrelated faults were triggered by the same special situation in the input'; 'None of the faults that we observed was attributable to any aspect of the development environment'" \
  --measurand "which inputs trigger the jointly failing faults, and whether the faults are alike in code" \
  --falsifiers "a fault-by-fault analysis showing the shared failures trace to one spec ambiguity or one taught method"
$A claim --file $F --id C4 --label DERIVED --support UNTESTED --grade UNDECLARED --source "$P3" \
  --text "the relationship is in the functions computed by the paths taken for that input" \
  --evidence "reply: the faults behind coincident failures are 'seemingly unrelated on the surface, sometimes occurring in totally unrelated parts of the programs'" \
  --measurand "a property of the problem (hard inputs), not of the authors"

$A design --file $F --check reference --state CHECKED --source "$P1" --error-type E4_UNCHECKED_OBSERVER \
  --finding "The oracle is an existing FORTRAN program converted to Pascal; its equivalence check is not described in the summary. A wrong oracle on an input makes every correct version 'fail' together there: the same shared-key failure found in the families' measurement (JinnZ2 family_dependence, CHECKS M1)."
$A design --file $F --check population --state CHECKED --source "$P3" \
  --finding "All authors were students from two universities; the authors concede it and answer 'it is not intuitively obvious that fewer coincident failures would be the result'. Training similarity was not measured, so 'same training' is neither shown nor excluded as a cause."
$A design --file $F --check specification --state CHECKED --source "$P3" \
  --finding "One shared specification, which the authors call 'a pure requirements specification' with no algorithms. Spec ambiguity as a cause is not reported in the sources Claude read. GPT (WO-X16, WO-X17; CARRIED, not read by Claude): Brilliant, Knight & Leveson, UVA TR-86-20 (1986), printed pp.11-13, name incomplete prescription of the operands to REALCOMPARE (left open on purpose to allow diverse methods) and programmer misunderstanding as two contributors to floating-point difficulties; a specification choice that can make comparisons differ, not shown to cause all coincident failures. The 2026 agent replication (arXiv 2606.20158, CARRIED) also finds failures where the spec is ambiguous."
$A design --file $F --check method_diversity --state CHECKED --source "$P1" \
  --finding "Students were free to use any technique; method was neither controlled nor varied on purpose. Littlewood & Miller 1989 (via S4 Sec. 5.1) model forced diversity of development methods as the lever."

$A tool --file $F --id T1 --card 03 --state RUN --source "$P4" \
  --output "Eckhardt & Lee 1985 (via S3, S4): if some inputs are harder for everyone, independently written versions still fail together on them; independence of authors does not give independence of failures. Littlewood & Miller 1989: diversity of method, not just of authors, can lower it. Both models CARRIED, not read."

$A decide --file $F --id D1 --state UNRESOLVED \
  --text "For the families' decorrelation test: are shared misses from hard items (Eckhardt-Lee), from a shared key or spec (the oracle risk), or from shared training? The design must vary each separately to tell them apart."
$A check --file $F --strict   # exit 1 on violations, 3 on FLAGGED (an over-graded claim stops the build: Indus, WO-X17 A5-f1); INCOMPLETE passes. "|| true" removed (Kimi, WO-X16 E5)
$A report --file $F > $D/report.md
