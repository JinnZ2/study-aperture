# Can a detector tell which way a process ran?

Study Aperture • experimental note • 2026-12-30 • CC0-1.0

**OPEN.** Can a detector flag a broken physical relationship as it unfolds, before anyone identifies the suspect variable? A second question is whether it can locate the cause. Keep those scores separate. A correct alarm can coexist with insufficient evidence for attribution.

## OBSERVED in the literature

[Internò et al., GEOPHYS](https://arxiv.org/pdf/2606.20707), §4.2, Tables 1 and 17, and limitations on p. 10. Selected full-text reading. The reported ensemble ranks matched clips at 92.2% on LikePhys and 90.1% on IntPhys2. A separate LikePhys test classifies individual completed clips at 86.8%, fitting normalization and a threshold on eleven scenarios and testing the twelfth in rotation. These are different tasks. Neither accuracy gives an alarm rate per hour.

The authors describe their signals as time-symmetric. They also test recording disturbances in Appendix I. Strong flicker applied only to the physically valid clip can upset the ranking. A change in the observation channel deserves its own control.

Two adjacent studies help locate the measurement boundary. Read depth for both is abstract plus indexed summaries. Their scores are not pooled.

- [SeeWorld](https://arxiv.org/abs/2612.14728) reports 96.4% on paper and 25.6% on real video for one model. Recovering quantities from sampled observations adds work. The gap alone cannot locate the error. Supply event times and measured states in separate conditions.
- [World Models’ Last Exam in Physics](https://arxiv.org/abs/2610.08791) reports a top overall score of 57.76/100 for generation. An observability screen and physical measurements both enter the evaluation. Preserve the screen result, measurement failures and physical residuals separately.

No model runs or benchmark scores were reproduced here. These studies concern different instruments. None of the figures above measures continuous, uncued detection.

## DERIVED • A path can conserve its total in either direction

Take two equal stores in a closed system. At each equal time interval, transfer one quarter of the signed difference from A to B. This is a stipulated passive exchange model. There is no pump, external supply or other path.

| Sample | A | B | Total | A − B |
|---|---:|---:|---:|---:|
| 0 | 6 | 2 | 8 | 4 |
| 1 | 5 | 3 | 8 | 2 |
| 2 | 4.5 | 3.5 | 8 | 1 |
| 3 | 4.25 | 3.75 | 8 | 0.5 |

Read upward. The same points are visited and the total still holds. The difference now doubles instead of halving. An observer checking only conservation would accept both directions. Under the declared rule the first reversed transition already fails.

For an exact reversal R, any score satisfying S(x) = S(Rx) ties the pair. If the pair has exactly one valid member and order is randomized, a decision based only on that score gets 50% expected accuracy with random tie breaking. This conditional result concerns a whole-clip scalar. A sequence of prefix scores can retain information that the whole-clip score loses.

### Reproduce the arithmetic

Python 3, standard library only. The squared steps below are a transparent toy statistic. They do not implement GEOPHYS.

```python
from fractions import Fraction as F

forward = [(4 + 2 * F(1, 2)**i, 4 - 2 * F(1, 2)**i) for i in range(4)]

def check(states):
    steps, failures = [], 0
    for (a, b), (c, d) in zip(states, states[1:]):
        assert a + b == c + d == 8
        steps.append((c - a)**2 + (d - b)**2)
        failures += (c - d != (a - b) / 2)
    return sorted(steps), failures

assert check(forward) == ([F(1, 8), F(1, 2), F(2)], 0)
assert check(forward[::-1]) == (check(forward)[0], 3)
print("Same unordered steps. Forward failures 0/3. Reverse failures 3/3.")
```

## PROPOSED • Isolated tests, unrun

1. **Test the score itself.** Freeze the implementation, preprocessing and sampling. Reverse already decoded frames exactly. Compare raw forward and reverse scores against a tolerance fixed from repeat runs before seeing labels. Separately test re-encoded clips, camera changes and dropped frames. Randomize presentation order and strip metadata. Log ties. Compare with the signed exchange residual and a random baseline.
2. **Test the physical conditions.** Include passive equalization, equilibrium and lawful abrupt forcing. Include uniform motion in both directions with no preferred direction. Supply boundary conditions equally. Hide them in a separate arm where a pump could explain increasing separation. Credit uncertainty when the evidence permits both. Hold out whole histories and render styles. Match endpoint distributions across classes where possible and report first-frame and last-frame baselines.
3. **Test continuous recognition.** Stream all channels together. Score only information available through the current sample. Freeze the alarm threshold on separate valid histories. Permit a time-stamped flag before any explanation. Count misses, false alarms per valid hour, warning latency from the first observable discrepancy and attribution accuracy separately. Record event and alarm windows before evaluation. Compare against completed-clip results on the same histories.
4. **Separate process, observer and supplied rule.** In a separate transport example, give only departure and arrival traces. Match an increased transit delay to an equal receiving-clock offset so the displayed traces coincide. Withhold independent timing, then restore a synchronized clock reference. In another arm leave the observations intact and supply an incorrect zero-delay rule. Ask what disagrees and which explanations remain possible. Identical inputs with different hidden causes cannot identify those causes unaided.

Treat the independently generated history as the sampling unit. Keep all renderings, reversals and prefixes of a history in one split. Report paired differences with uncertainty resampled by history. Set sample size, error tolerances and acceptable false-alarm rates before a confirmatory run. Those values remain open.

## Falsifiers and limits

- A reproducible difference beyond repeat noise on exact reversed frames challenges reversal invariance for that implementation. Check preprocessing and endpoint treatment before attributing it to physics.
- Success on endpoint-only controls weakens any inference that a model used the evolving relationship. Failure on reversible controls exposes an overgeneralized direction rule.
- If matched clock and transit cases are distinguished before the independent reference arrives, audit leakage first.
- The toy establishes a distinction between two checks. It gives no model performance estimate and makes no claim about internal experience. No deployment decision follows.
