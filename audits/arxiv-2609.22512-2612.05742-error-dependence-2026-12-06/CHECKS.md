# Checks: what the two error-dependence papers measured, and where the measurement can drift

Status: reasoning on CARRIED extracts (a fetch tool's model reading of each paper, 2026-12-06;
quotes not byte-verified). Every check is tagged OBSERVED (in the extract), DERIVED (follows,
reasoning shown) or PROPOSED. Co-authored, CC0. **Not established:** any verdict on either paper.
Nothing here rises above UNTESTED until the bytes are held and each quote matches them.

## M1. What "error" is, and what it is measured against

```text
paper              measurand                                   reference ("truth")
2609.22512 (A)     binary: judge vote != reference label       benchmark labels; producer NOT_STATED (OBSERVED)
2612.05742 (B)     score residual after calibration;           the human record: mean human rating for LLMs,
                   decision != official outcome;               leave-two-out human mean for humans; the
                   human-raised weakness missed                venue's decision; an LLM judge matching weaknesses
```

DERIVED: in both papers an "error" is a disagreement with a reference. A shared disagreement
has two readings that the measure cannot separate:
- the judges share a mistake, or
- the reference is wrong on that item, and the judges share being right.

A names the second ("structured label bias could still distort the dependence estimate", sec. 6).
B names its version ("Peer review has no ground truth", sec. 2). Neither extract shows a
separation of the two. **Measured error correlation is an upper bound on shared mistake, mixed
with reference error.** PROPOSED test: re-label the items where every judge "erred" with
independent annotators. The share that flips is reference error.

## M2. One reference for one arm, another for the other (B)

OBSERVED (App. B, D): an LLM residual is taken against the mean of all humans on a paper. A human
residual is taken against a leave-two-out mean of the other humans, so it averages over fewer
raters.

DERIVED: the noise in a reference mean enters every residual computed against it, with the same
sign. That noise term is shared, so it raises the pairwise correlation of residuals, in both
arms. The human arm's reference averages fewer raters, so it is noisier, which would RAISE the
human correlation. That works against B's finding, not for it. So this is not a flaw shown, but
an unmeasured term: the "2-4x" ratio mixes model dependence with two different reference-noise
terms. PROPOSED: compute both arms against one held-out reference of equal size.

## M3. A within-provider comparison with one provider (A)

OBSERVED: sec. 1 says "Judges from different providers are about as correlated as judges from the
same provider." It rests on cross-provider 0.42 [0.33, 0.51] (Table 8) against Gemini (three
judges) 0.42 [0.32, 0.51] (Table 7). App. M.2: "Within-provider frontier dependence can therefore
be estimated directly only for the Gemini judges."

DERIVED: "same provider" is one provider. The sentence generalizes from n = 1 provider. Two
numbers also sit under the name "frontier judges from different providers": 0.56 (GPT + Claude +
Grok, Table 1) and 0.42 (cross-provider frontier, Table 8). The headline uses the first and the
comparison uses the second.

## M4. Exchangeable correlation behind n_eff (A)

OBSERVED: Eq. 2, n_eff = n / (1 + (n - 1) ρ̄). An eigen-effective rank is also reported.

DERIVED: this form assumes one correlation shared by every pair. It is the same as Kish's design
effect [pointer, NC]. With unequal pairs (one near-duplicate pair among independent judges), the
mean hides the structure. The eigen rank is the authors' check on that. Recomputed: the stated
numbers obey Eq. 2 within rounding (recompute.py).

Instrument note, Claude's own (OBSERVED): the first recompute flagged n_eff 1.41 as a MISMATCH.
That was the recompute's error: it took 0.56 as exact. Read as a rounded value [0.555, 0.565],
the stated 1.41 is inside the computed range [1.4085, 1.4218]. The first run's bound was the
instrument's, not the paper's.

## M5. Base rates set by design (A and B)

OBSERVED: A's 28% is "In 28% of panels": resampled 100-pair panels, drawn with overlap from 250
and 233 pairs. The abstract says "up to 28% of our comparisons." B's sample "balance[s] accepted
and rejected papers."

DERIVED: both rates belong to a constructed mix. A's share would move with panel size. B's 11.2%
unanimous error and 86% false accepts are at a 50/50 accept mix. Venues accept fewer than half,
which would change both. A says so in general ("controlled interventions that do not establish
natural prevalence", sec. 6). B's extract does not.

## M6. Shared upstream not separated from judgment (B, A)

OBSERVED (B, App. C): models recognized accepted papers; recognized ICLR 2022 papers scored 0.86
points above humans; excluding them dropped decision AUROC 0.86 → 0.79. Memorization was "roughly
twice as prevalent on ICLR 2021 and rare on 2023–2025 venues".

DERIVED: memorized public reviews are a shared upstream. Models that read the same reviews will
"err" together and agree with humans for a reason other than judgment. It inflates dependence on
the older venues. B's Table 11 does show its highest LLM correlation on ICLR 2021 (0.62).
The same holds for A wherever benchmark items are public [PROPOSED; not checked].

## M7. Families confounded with capability (B)

OBSERVED: App. F, "The two panels differ in model capability as well as in family diversity."
App. G.2, "More families do not reduce the mistakes models share." Table 16: the strongest four
models are more correlated than the weakest four.

DERIVED: the family result is not separated from capability. Strong models converging on the same
answers is expected when the answers are right. Being right together is not dependence; being wrong
together is. Whether Table 16's correlation is on errors only is not visible in the extract.

## M8. Sampling noise inside one model (B)

OBSERVED: temperature 1.0 (Table 5). No repeated draws per model are visible in the extract.

DERIVED: a single draw mixes a model's own sampling noise into its "error". Noise that is
independent across models LOWERS measured correlation. Correlations at temperature 0 could be
higher. Direction known, size unmeasured.

## What this means for measuring JinnZ2's own families (PROPOSED)

```text
our setting                      the papers' setting                 carry over?
deterministic checks (hashes,    not studied                         no; a program decides
reruns, fixtures)
verdicts against a sealed key    A: benchmark labels                 yes, M1 applies: our keys are written by
(X6-X9)                                                              Claude, so key error looks like shared error
findings (no key)                B: no ground truth                  B's warning applies most here
same relay, same order text      shared prompt                       a shared upstream (M6): every family
                                                                     reads Claude's wording
```

To measure it on our returns: per item, a 0/1 error vector per family against the key (X6-X9);
pairwise phi with bootstrap over items; n_eff by Eq. 2 and by eigen rank; then M1 applied: every
item that all families "missed", re-checked against the source to see whether the key was wrong.
WO-X9 Z01 is one: the key said FALSE, GPT matched, the three others did not.
