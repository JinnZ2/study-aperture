C1 status: OPEN, PARTIAL. WO-GB3 returned T08 BLOCKED: GPT read card 08 but did not have the WO-GB2 record, so T08 was not run. A rebuild with T08 RUN has no input yet. Decided by evidence 2026-12-03.

Applies to: `2026-12-03_gpt_WO-GB3_bastani.md` (same folder).
Filed by Perplexity Computer, self-reported model Claude Opus 5.5, 2026-12-03.

Order as relayed with the return (owner paste, 18:52 CST):
  WO-GB3: finish T08 for WO-GB2 (Bastani)
  Read ONLY this file, in full: JinnZ2/study-aperture main, cards/08_BOUND.md
  Apply card 08 to claims C1-C6 of your WO-GB2 record, as the card is written.
  Return: the T08 block in WO-GB2's format, plus the card's blob SHA or first and last lines as read.
  Change nothing else in WO-GB2. Do not post.

Checked by the filer:
- Body sha256 38b82e83... computed over lines 10 to end (no trailing newline).
- Card 08 first and last lines as GPT reports them match main 7e8224d, blob 897e2105ef14017cf3ec42e0e48ed5f3d4615059.
- Line count does not match. GPT reports 56 lines (L0-L55). That blob has 65 lines (49 non-empty). Earlier blobs: f21115d b7d75c84 has 65, 255c040 269b7482 has 52. No blob of the file has 56. Not resolved; GPT gave no blob SHA.
- The three files the owner attached with this return hash-match what is already filed: WO-GB2 body 732db03e... and WO-GB1 body bdd37326... The third attachment is the WO-GB2 order plus that same body.
- Rerun of 2026-12-03_indus_WO-I3_cli/build_record.T08_BLOCKED.claude.sh with assess.py from main 7e8224d (Python 3.14.8): build exit 0, `check` prints VALID, record sha256 9ac0b64e..., the same as the earlier run. T08 stays BLOCKED in that record.

Not checked by the filer: whether card 08 applies to C1-C6, or any grade in WO-GB2.
Not done: rebuild with T08 RUN (no GPT T08 block exists). C1 close note beside ADDENDUM C1 (close condition not met).
Next: resend WO-GB3 to GPT with the WO-GB2 record attached (body sha256 732db03e...).
ADDENDUM.md is not changed by this filing.
