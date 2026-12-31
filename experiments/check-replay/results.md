# E-089 · Replaying one check over the repository's history

`python3 tools/check.py --replay` ran the four content checks (description length, stated card counts, every lookup lists its cards, every cited source has a link) on each of the 221 commits that touched a SKILL.md, cards, the README or a lookup.py, from a `git archive` of that commit. Full output: replay.txt.

**Prediction, stated before the replay (Card 250).** R-197's commit 8c0b9cc fails the count check; E-078's d8ad20b passes everything. Both held: 8c0b9cc fails with "memory-brain/SKILL.md says Twenty-five cards; there are 32", and d8ad20b is not flagged. R-199's 2186c42 is flagged too (seven sources cited without a link).

**What the 173 flagged commits were.**

| Check and place | Commits | When | What it means |
|---|---|---|---|
| descriptions over 1,400 characters (system design, company, coding) | 42 | commits 1-42, all before 2c01950 (4 December), which introduced the limit | a rule applied before it existed; no over-long description was committed after it |
| crafter/SKILL.md card counts (system design, company, coding styles) | about 150 | commits 11-166 | the crafter stated stale counts for weeks; real, unnoticed, low harm |
| coding-styles-brain/SKILL.md card count | 48 | commits 39-86 | stale count; real, unnoticed |
| crafter/SKILL.md "Three brains" | 5 | commits 187-191, after the diagrams brain was added | real slip |
| memory-brain/SKILL.md "Twenty-five cards" | 1 | 8c0b9cc (R-197) | the predicted slip |
| writing-brain cited sources with no link | 1 | 2186c42 (R-199) | the slip found by hand in E-085 |
| README's skill table | 0 | | always matched |

**Reading.** A content check catches content that contradicts itself (a count, a link), not work that was forgotten: E-078's commit, which lacked its records, contradicts nothing a check reads, so chaining each step to the commit stays necessary. Hand-kept counts drift whenever cards are added one at a time, so the check now has `--fix`, which rewrites every stated count to the real one; the hook's message points to it.
