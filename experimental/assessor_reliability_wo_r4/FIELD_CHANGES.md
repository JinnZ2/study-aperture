Status: PROPOSED. WO-R4 item 1. Written from `git diff 40d757d e7b0bb5 -- assess.py TEMPLATE.json` (the commits are 255c040, f21115d, ab21d36, 15a0e92 and bab47ef; 15a0e92 touches records only, not the schema). Line numbers refer to assess.py at e7b0bb5 ("v2") and at 40d757d ("v1"). The runner re-checks the added, removed and renamed key lists mechanically (results/key_check.json).

# study-aperture/1 -> study-aperture/2: every field change

## Removed

None. Every key in the /1 schema docstring and in TEMPLATE.json at 40d757d is still present at e7b0bb5. Checked mechanically (results/key_check.json).

## Renamed

None. No /1 key disappears and reappears under another name. Checked mechanically (results/key_check.json).

## Added

- CH-01. record.sources: a list of {id, location, depth, detail?, basis?, abstract_text?, sections?, section_depths?}. depth takes one of READ_DEPTHS: SNIPPET, PRESS_RELEASE, ABSTRACT, FULL_TEXT, CARRIED, UNDECLARED. Docstring v2:61, vocabulary v2:210, validated in _check_sources v2:494-544, load() default [] at v2:306. TEMPLATE.json adds three example sources and a source.depth glossary entry.
- CH-02. record.migrations: a list of {from, to, by, changes}, "written by `migrate` only". Docstring v2:87, written at v2:489. check() does not validate it.
- CH-03. claim.rests_on: a list of {source, depth, section?, quoted?}. The depth must equal the named source's depth, a section is allowed only on FULL_TEXT, and quoted only on ABSTRACT with stored abstract_text. Docstring v2:69, validated at v2:545-588. TEMPLATE.json adds rests_on to the example claim and a claim.rests_on glossary entry.
- CH-04. claim.central (true). Docstring v2:70. Read only by incompleteness_blocks, through central_claims (v2:870), and by report(). Not validated.
- CH-05. claim.ceiling_override: {reason, by}. Docstring v2:71. Validated (reason and by both required), and read by flags().
- CH-06. claim.downgrades: a list of {from, to, reason, by}. Docstring v2:72. Validated: from, reason and by are required.
- CH-07. tool.notes: a list of {date YYYY-MM-DD, note}. Docstring v2:76, validated at v2:707-718.

## Value changed

- CH-08. schema: "study-aperture/1" -> "study-aperture/2" (v1:84, v2:127). /1 becomes LEGACY_SCHEMAS (v2:128). load() reads a /1 file through migrate() in memory and marks it _read_from (v2:292-306). save() and every mutating command refuse such a record until `migrate` has run (v2:314). check() and incompleteness() do not read the schema field in either revision.

## Semantics changed (same field names, new rule or new meaning)

- CH-09. claim.support and claim.grade: a graded claim (support in LOCATED_SUPPORT = SUPPORTED, PARTIALLY_SUPPORTED, UNSUPPORTED, CONTRADICTED, or a MEASURED_* grade; v2:221, v2:240) must name a non-empty rests_on. Without one it is a violation: "claim C1: graded (...) without naming the sources and depths it rests on" (v2:595-596). In /1 these values carried no such requirement.
- CH-10. The source string on a claim, tool, design check or average: in /1 it was free "recorded provenance". In /2 every non-sentinel source string must equal some sources[].location (violation at v2:543), and a claim that names its own source must rest on it (violation at v2:568).
- CH-11. A new validity tier, VALID but FLAGGED, from flags() (v2:651). It covers a graded claim resting on UNDECLARED read depth, a claim above the read-depth ceiling (CEILING, v2:228) of every source it rests on, and a stale ceiling override. check() does not count flags as violations. The pilot never calls flags().
- CH-12. incompleteness(): now built from incompleteness_blocks (v2:874), with a fixed block order, INCOMPLETENESS_BLOCKS (v2:866): UNTESTED, UNDETERMINED, IMPOSED, UNDECLARED, UNDERPOWERED, open decisions, claims on unverified inputs, other. The /1 items now sit in "other" or in their block, so the flattened list order changes. In /1 they were in code order (v1:408-476).
- CH-13. incompleteness(): support UNDECLARED. In /1 it was reported as "claim X: support UNDETERMINED" (v1:425-426). In /2 it is "claim X: support UNDECLARED" (v2:918).
- CH-14. incompleteness(): items new in /2, from fields that already existed: "support UNTESTED" (v2:908), "grade IMPOSED" (v2:912), "rests on frozen average ... (IMPOSED input)", "measurement grade UNDECLARED" (v2:920) and "grade UNDERPOWERED" (v2:922).
- CH-15. incompleteness(): items new in /2, from the new source fields: "source Sx: read depth UNDECLARED" (v2:903), and "claim X: rests on ..." under "claims on unverified inputs" (v2:924-933). The second fires for a claim resting on SNIPPET, PRESS_RELEASE, CARRIED or UNDECLARED depth (UNVERIFIED_DEPTHS, v2:865), and also gathers frozen-average and lab-ref integrity-gap reasons per claim.
- CH-16. pub_type routing (ROUTER): cards 07-10 are added to the routes (v1:123-130, v2:167-174). Read only by report().
- CH-17. CLI `claim --support`: the default UNDETERMINED is removed (v1:646, v2:1183). This affects the CLI only.

## Not a field change, but inside the pilot's frozen files

- CH-18. Byte changes in CORE_FILES other than assess.py: AI_ENTRY_PROMPT.md, CLAUDE.md, TEMPLATE.json, cards/00_ROUTING.md. (Cards 01-06 are byte-identical. Cards 07-10 are on main but not in the pilot's freeze set.) These change the frozen method's hashes and the governing prompt text the pilot builds. They are listed so that every difference between the two frozen method sets is accounted for.

## Pilot code that encodes /1 (not a schema change, recorded for item 2)

- harness.py validate_output: `record.get("schema") != "study-aperture/1"`, giving the error "assessment.schema is not study-aperture/1".
- battery.py constructed_response: it emits "schema": "study-aperture/1" and no sources, rests_on or migrations.
- harness.py prompt text: "assessment (unchanged study-aperture/1)".

## Dated notes

2026-12-03 (Perplexity Computer, Claude Opus 5.5): correction to the first paragraph. 15a0e92 does change assess.py: it adds tool.notes (CH-07, validation v2:707-718) and the `annotate` command. The first paragraph's statement that "15a0e92 touches records only, not the schema" is wrong. It is kept as written. The change list itself (CH-01 to CH-18) was already built from the whole 40d757d..e7b0bb5 diff, so it does not change.

Agent: Perplexity Computer / Model: Claude Opus 5.5
