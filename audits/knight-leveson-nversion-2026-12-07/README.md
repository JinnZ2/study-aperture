<!-- SPDX-License-Identifier: CC0-1.0 -->
# Knight & Leveson: why independently written versions failed together

Status: first pass, 2026-12-07, Claude (Opus 5.5). All four sources CARRIED (fetch-tool summaries); the TSE paper
and the Brilliant-Knight-Leveson fault analysis not read. Record VALID and INCOMPLETE (every claim UNTESTED).
Co-authored, CC0.

Owner, voice 2026-12-07: "Was it a frame? Was everybody trained the same way? What was the causing of the ...
convergence and the failure?"

```text
what the authors found      hard special cases in the INPUT made different, unrelated faults fail on the same inputs
                            ("various different and apparently unrelated faults were triggered by the same special
                            situation in the input"); "None of the faults ... attributable to any aspect of the
                            development environment"
not shown                   same training (all students, two universities; conceded, not measured)
not reported                spec ambiguity as the cause (their spec was "pure requirements"). Claude said otherwise by
                            voice earlier today, without a source: corrected here
open in the method          the oracle (a converted program) was not shown equivalent: a wrong reference makes correct
                            versions fail together, the same trap as our own keys
models                      Eckhardt & Lee 1985: inputs differ in difficulty for everyone, so independent authors still
                            fail together; Littlewood & Miller 1989: vary the METHOD, not just the author
for us (PROPOSED)           three levers to vary separately: (1) the reference (two-family keys, sealed), (2) item
                            difficulty (recorded per item), (3) the method each family uses (forced diversity); plus the
                            owner's fourth: the wording of the order (three phrasings, order of exposure counterbalanced)
```

After WO-X16 (GPT, Indus, Grok read this record at bb28c01):

```text
S2 confirmed         GPT reached the NASA report's page (PDF p.9, printed p.6, Sec. IV): 45 faults in 27 programs; unlike
                     faults triggered by the same special inputs; no fault attributed to the development environment,
                     scoped to this application. The quotes match in substance
S1 limit             the oracle's unshown equivalence does not establish that the oracle was wrong (GPT)
follow-up located    Brilliant, Knight & Leveson, Analysis of Faults in an N-Version Software Experiment, IEEE TSE 16(2),
                     1990, 238-247 (Grok, CARRIED): both logically equivalent errors in hard parts of the problem and
                     apparently different faults that still failed together on special inputs; a formal model; minor
                     differences in environment would not much reduce correlated faults. Not read by Claude
"spec ambiguity"     "not reported as a cause" upheld for the sources held (Grok, GPT)
```

After Kimi's WO-X16 read (same record; CARRIED, not read by Claude):

```text
build gate           build.sh ended its check with "|| true": a violation could not fail the build. Removed;
                     check exits 1 only on violations, so INCOMPLETE still passes and INVALID now stops it
Brilliant 1990       abstract close: "minor differences in the software development environment would not have a
                     major impact in reducing the incidence of faults that cause correlated failures". It is this
                     audit's own named falsifier (the fault-by-fault analysis not read); read at abstract level only
                     (IEEE paywall)
fault groups         8 similar-fault groups; widest fault shared by 4 of 27 versions (Adelard/Bishop tabulation,
                     secondary)
replication          arXiv 2606.20158, "N-Version Programming with Coding Agents" (KTH, 2026): the same spec, 48
                     agent-written versions; 429 coincident failures against 115.36 expected under independence
                     (z = 29.20); failures gather on LIC 9/14 and LIC 3/10, where the spec is ambiguous under
                     REALCOMPARE. In the replication, spec ambiguity does show as a cause. "Not reported in the
                     sources read" stays right for 1986; "does not happen" would be wrong
for us (PROPOSED)    candidate evidence for family_dependence: shared misses gather where the spec (our key) is hard
                     or ambiguous
```

After WO-X17 (GPT, Kimi, Indus, Grok read the corrections; CARRIED, not read by Claude):

```text
gate                 all four: "|| true" is gone and an invalid record stops the build (GPT, Kimi, Indus each
                     injected one). Indus: an over-graded claim was only FLAGGED; build.sh now checks with --strict,
                     so FLAGGED stops it too
spec ambiguity       GPT: the direct 1986 source, UVA TR-86-20 printed pp.11-13 (Brilliant, Knight & Leveson), names
                     incomplete prescription of REALCOMPARE's operands as one contributor to floating-point
                     difficulties. "Not reported in the sources read" stays true of Claude's sources and is now set
                     beside it in the record; it was a read the earlier README left out
failure definition   GPT: a failure is a discrepancy in the 241 Boolean outputs OR a fatal exception (TR-86-20 p.4)
generator scope      Kimi: build.sh regenerates the record before checking, so it catches generation errors, not
                     corruption of a stored file
```

Run: `bash audits/knight-leveson-nversion-2026-12-07/build.sh` from the repository root.

Sources: [KTH summary](https://www.kth.se/social/files/564df871f2765419e306178d/KnightLeveson.pdf) ·
[NASA NAG-1-605 report](https://ntrs.nasa.gov/api/citations/19870002808/downloads/19870002808.pdf) ·
[Reply to critics](https://www.cs.washington.edu/homes/leveson/critics.pdf) ·
[Baudry & Monperrus survey](https://arxiv.org/pdf/1409.7324) ·
[KTH 2026 replication](https://arxiv.org/abs/2606.20158) ·
[UVA TR-86-20, via GPT](https://libraopen.library.virginia.edu/bitstreams/d8555996-531c-43f9-b9a7-b1c660091082/download)
