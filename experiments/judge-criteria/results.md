# E-074 · Results (run 2026-12-06)

**Run.** 16 judgments ($0.91), one at a time; design and `run.py` hashed in `frozen.sha256` and pushed (c8c8921) before any call, checked again before writing this. Verdicts are local (`runs/`, gitignored).

**One verdict read by hand.** Sonnet's first judgment of co5 R vs P returned a JSON object followed by "Correction to the JSON above" and a second object. The parser in `run.py` failed on the two objects and counted the verdict as "not R", which on co5 counts as agreeing with the user. Both objects pick X, which was R. The counts below use R for it; `run.py --score` as frozen prints co5 R vs P as 3 of 4 and agreement 9 of 16.

| | before (E-060/E-061) | after (+ readability clause) | the user (E-067) |
|---|---|---|---|
| co5: R picked over P | 4 of 4 | 4 of 4 | no |
| co5: R picked over C | 4 of 4 | 4 of 4 | no |
| co9: R picked over P | 4 of 4 | 4 of 4 | yes |
| co9: R picked over C | 4 of 4 | 4 of 4 | yes |
| agreement with the user | 8 of 16 | **8 of 16** | |

**Predictions.**
1. **co5: it does not.** R lost in 0 of the 8 new judgments (bar for "moves toward this reader": 4).
2. **co9: holds.** R won 8 of 8; the clause did not penalise the round trip across the board.
3. Agreement: 8 of 16, unchanged.

**What the judges said.** The clause was read: the co5 verdict above notes that the plain design's "by-hand/bought/built diagram is easier to scan", and still picks the round trip for its order of work and its stop rule. Told what the user values, the judges named it and outweighed it with the content the criteria list first.

**What follows** (as frozen). The clause does not join the judge prompt. Claude judges did not track this reader even when told what the reader values; the person's rating stays the check for readability (E-067, E-073).

**Plain sentence.** Told to weigh whether a design is easy to read, Opus and Sonnet still preferred the round-trip design for the company where the user preferred the others for being easier to read, in 8 of 8 judgments, as before; their agreement with the user stayed at 8 of 16.

**Limits.** One reader's ratings as the reference; two companies; one wording of the clause, which paraphrases the user's complaint.
