Status: two assessment records (assess.py, VALID), one arithmetic recompute (passes), and eight measurement checks, on two arXiv preprints about correlated errors across LLM judges. Read depth: CARRIED. The papers were read through a fetch tool that returns a summarizing model's answers, so every quote is unverified against the bytes and every claim stays UNTESTED. Co-authored, CC0. Not established: any verdict on either paper; that the quotes are verbatim; anything from the parts not read (B: last 53,249 characters, Appendices I and K).

# Audit: error dependence across LLM judges (arXiv 2609.22512, 2612.05742)

Owner, voice 2026-12-06 14:02: "Let's dig into those papers, into the metrology of it. Let's run it
through our whole audit tool set and let's find what they are talking about, where they say
there's deviation, or what they have actually done across models."

| File | Role |
|---|---|
| `build.sh` | rebuilds both records and reports from the CLI (run from the repo root) |
| `assessment_2609.22512.json`, `report_2609.22512.md` | Hossain, Yousefi, Lim: "Agreement Overstates Evidence" |
| `assessment_2612.05742.json`, `report_2612.05742.md` | Wei, Ruan, Jiang, Lan, Mueller: "Second Opinions or Echoes?" |
| `recompute.py`, `recompute_output.txt` | the papers' stated numbers recomputed against their own formulas (rounding as intervals) |
| `CHECKS.md` | M1-M8: what "error" is measured against, reference asymmetry, the one-provider comparison, n_eff's assumption, design-set base rates, contamination, family vs capability, sampling noise; what carries over to JinnZ2's work orders |

## Boundaries

- No bytes held. Raising any claim above UNTESTED needs the PDF/HTML bytes, a sha256, and each
  quote matched verbatim (the method of `audits/arxiv-2611.05459-...`). The shell here cannot reach
  arXiv; a family with web access can capture them.
- Two extraction passes on paper A disagreed. One returned the 0.56 and 28% sentences as
  NOT_STATED, and a string search found them. Recorded in each record's Card 07 run, as data on the
  instrument.
- A summary relayed earlier in the conversation said paper B found that more families made errors
  more correlated. The targeted extract does not support that. B's record carries the correction.
